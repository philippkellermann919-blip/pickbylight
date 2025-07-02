# mqtt_worker.py
import os
import django
import json
import threading
import time
import sys
from client import MQTTClientHandler
# Django setup
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()
from pickcontrol.models import Order, OrderItem, Box as Stock
import paho.mqtt.client as mqtt
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from controllers.system_controller import Microcontroller


active_threads = {}
cancel_events = {}
box_ownership = {}
# Channel layer
channel_layer = get_channel_layer()

# Microcontroller interface
controller = Microcontroller()

# Thread control
polling_thread = None

def handle_order_start(order_id, boxes):
    global active_threads, cancel_events
    conflict = any(box["id"] in box_ownership for box in boxes)
    if conflict:
        print(f"[Worker] Order {order_id} cannot start due to box conflicts")
        return
    if order_id in active_threads and active_threads[order_id].is_alive():
        print(f"[Worker] Order {order_id} is already being processed")
        return
    cancel_event = threading.Event()
    cancel_events[order_id] = cancel_event
    cancel_event.clear()  # Reset cancel flag

    def box_confirmation_worker():
        confirmed = set()

        # Light up all box zones
        controller.ledSet(boxes, color=(0, 255, 0))

        while not cancel_event.is_set() and len(confirmed) < len(boxes):
            for box in boxes:
                pos = box["position"]
                box_id = box["id"]

                if cancel_event.is_set():
                    break
                if box_id in confirmed:
                    continue

                sensor = controller.touch_sensors.get(pos)
                if sensor and sensor.check_state():
                    print(f"[Confirm] Box {pos} confirmed")
                    confirmed.add(box_id)

                    # Clear LEDs and display
                    controller.clear_led_for_box(pos)
                    lcd = controller.lcds.get(pos)
                    lcd.clear()
                    
                    abzug = box.get("quantity", 0)
                    controller.writeTempMessage(lcd,abzug,pos)
            time.sleep(0.2)

        if cancel_event.is_set():
            print("[Worker] Order was cancelled")
            async_to_sync(channel_layer.group_send)(
                "hardware_events",
                {
                    "type": "hardware_event",
                    "data": {
                        "performedaction": "cancelled",
                        "order_id": order_id
                    }
                }
            )
            controller.initial()
        else:
            print(f"[Worker] Order {order_id} confirmed")
            try:
                order = Order.objects.get(id=order_id)
                for box in boxes:
                    box_id = box["id"]
                    picked_quantity = box.get("quantity", 0)
                    try:
                        order_item = OrderItem.objects.get(order=order, box_id=box_id)
                        box_obj = order_item.box
                        box_obj.stock = max(0, box_obj.stock - picked_quantity)  # Prevent negative stock
                        box_obj.save()
                        print(f"[DB] Updated Box {box_id} stock: -{picked_quantity} => {box_obj.stock}")
                    except OrderItem.DoesNotExist:
                        print(f"[Warning] OrderItem not found for box ID {box_id} in order {order_id}")
            except Order.DoesNotExist:
                print(f"[Error] Order {order_id} not found")
            async_to_sync(channel_layer.group_send)(
                "hardware_events",
                {
                    "type": "hardware_event",
                    "data": {
                        "performedaction": "start/successful",
                        "order_id": order_id,
                        "boxes": boxes
                    }
                }
            )
            order.is_completed = True
            order.save()
            boxen_array = list(Stock.objects.values('position', 'form', 'color', 'stock'))
            print("sending to HSO")
            mqtt_client = MQTTClientHandler(
                broker="dev.dsc.hs-offenburg.de",
                port=8883,
                username="pick_by_light",
                password="Pick123",
                topic="pickbylight"
            )
            order_dict = {
                "id": order.id,
                "is_completed": order.is_completed,
                "created_at": order.created_at.isoformat(),
                # ggf. mehr Felder
            }
            mqtt_client.set_data(order_id, order_dict, boxen_array)            
            controller.initial()
        for box in boxes:
            if box_ownership.get(box["id"]) == order_id:
                
                box_ownership.pop(box["id"])
                active_threads.pop(order_id, None)
                cancel_events.pop(order_id, None)
    # Start thread
    polling_thread = threading.Thread(target=box_confirmation_worker)
    polling_thread.start()
    for box in boxes:
        box_ownership[box["id"]] = order_id
        active_threads[order_id] = polling_thread

def handle_order_cancel(order_id, boxes):
    print(f"[MQTT] Cancel signal received — halting order {order_id}")
    event = cancel_events.get(order_id)
    if event:
        event.set()
        controller.clear_led_for_boxes(boxes)
        # Optional cleanup:
        active_threads.pop(order_id, None)
        cancel_events.pop(order_id, None)
        for box in boxes:
            if box_ownership.get(box["id"]) == order_id:
                box_ownership.pop(box["id"])
                controller.led_strip.set_pixel((box["position"] - 1) * 8, box["position"] * 8, (0, 0, 0))
    else:
        print(f"[MQTT] No active thread found for order {order_id}")

    # Optional: notify front end
    # async_to_sync(channel_layer.group_send)(
    #     "hardware_events",
    #     {"type": "hardware_event", "data": {"status": "cancelled"}}
    # )

def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT broker")
    client.subscribe("hardware/orders")

def on_message(client, userdata, msg):
    print(f"[MQTT] {msg.topic}: {msg.payload.decode()}")

    if msg.topic == "hardware/orders":
        try:
            data = json.loads(msg.payload.decode())
            command = data.get("command")
            if command == "start":
                handle_order_start(data.get("order_id"), data.get("boxes", []))
            elif command == "initial":
                controller.initial()
            elif command == "cancel":
                boxes = data.get("boxes", [])
                order_id = data.get("order_id")
                if order_id is not None:
                    handle_order_cancel(order_id, boxes)
                else:
                    print("[MQTT] Cancel command missing order_id")
        except Exception as e:
            print(f"[Worker] JSON decode or handler error: {e}")

# MQTT client setup
client = mqtt.Client(protocol=mqtt.MQTTv311)
client.username_pw_set("mqttuser", "x1234")
client.on_connect = on_connect
client.on_message = on_message
client.connect("localhost", 1883, 60)
client.loop_forever()
