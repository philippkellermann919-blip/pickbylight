from django.shortcuts import render, get_object_or_404, redirect
from .models import Order, OrderItem
from django.contrib import messages
from .controllers.system_controller import Microcontroller
import time

controller = Microcontroller()

def run_single_task(request):
    controller.excecuteTask(controller.lcd1, 80, controller.led_strip)
    return redirect('/orders')

def orders(request):
    controller.initial()
    orders = Order.objects.filter(is_completed=False).order_by('created_at')
    return render(request, 'all_orders.html', {'orders': orders})

def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    if request.method == 'POST':
        if 'cancel_order' in request.POST:
            messages.warning(request, "Der Auftrag wurde abgebrochen.")
            controller.led_strip.clear()
            controller.lcd1.clear()
            controller.lcd2.clear()
            return redirect('orders')

        # 1. Sammle alle eindeutigen Boxen aus den OrderItems
        involved_boxes = []
        for item in order.items.all():
            if item.box not in involved_boxes:
                involved_boxes.append(item.box)

        # 2. Aktiviere LEDs & zeige Infos auf LCDs
        for box in involved_boxes:
            start_led = (box.position - 1) * 6
            end_led = start_led + 5
            controller.led_strip.set_pixel(start_led, end_led, (255, 0, 0))

            message = f"{box.form} {box.color}\nStock: {box.stock}"
            if box.position == 1:
                controller.lcd1.display_message(message)
            elif box.position == 2:
                controller.lcd2.display_message(message)

        # 3. Box-by-box confirmation with isolation
        confirmed_boxes = {box.id: False for box in involved_boxes}
        box_id_to_box = {box.id: box for box in involved_boxes}
        order_items = list(order.items.all())

        while not all(confirmed_boxes.values()):
            for box_id, confirmed in confirmed_boxes.items():
                if confirmed:
                    continue  # already confirmed

                box = box_id_to_box[box_id]

                # Only react if this box has a configured button
                if box.position not in controller.touch_sensors:
                    continue

                sensor = controller.touch_sensors[box.position]
                if not sensor.check_state():
                    continue  # No press

                # Find matching order item
                item = next((i for i in order_items if i.box.id == box_id), None)
                if not item:
                    continue

                # Prüfe Bestand
                if item.quantity > box.stock:
                    messages.error(request, f"Nicht genug Teile für {box.form} {box.color} in Box {box.position}")
                    controller.led_strip.clear()
                    controller.lcd1.clear()
                    controller.lcd2.clear()
                    return render(request, 'order_detail.html', {'order': order})

                # Bestand reduzieren
                box.stock -= item.quantity
                box.save()

                # LEDs ausschalten
                start_led = (box.position - 1) * 6
                end_led = start_led + 5
                controller.led_strip.set_pixel(start_led, end_led, (0, 0, 0))

                # LCD ausschalten
                if box.position == 1:
                    controller.lcd1.clear()
                elif box.position == 2:
                    controller.lcd2.clear()

                confirmed_boxes[box_id] = True
                print(f"[OK] Box {box.position} bestätigt.")

                time.sleep(0.3)  # debounce

            time.sleep(0.1)

        # 4. Auftrag abschließen
        order.is_completed = True
        order.save()

        # 5. Abschlussaktion
        controller.excecuteOrder(order)

        messages.success(request, "Auftrag wurde erfolgreich abgeschlossen.")
        return redirect('orders')

    return render(request, 'order_detail.html', {'order': order})
