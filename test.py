import paho.mqtt.client as mqtt
import time

def on_connect(client, userdata, flags, rc):
    print("Connected with result code", rc)

def on_disconnect(client, userdata, rc):
    print("Disconnected with result code", rc)

def on_log(client, userdata, level, buf):
    print("LOG:", buf)

client = mqtt.Client(protocol=mqtt.MQTTv311)
client.on_connect = on_connect
client.on_disconnect = on_disconnect
client.on_log = on_log  # <-- This gives useful debug info

client.connect("127.0.0.1", 1883, 60)
client.loop_start()

time.sleep(5)
client.loop_stop()
