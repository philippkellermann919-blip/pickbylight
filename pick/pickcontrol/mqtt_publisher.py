import json
import paho.mqtt.publish as publish

MQTT_BROKER = 'localhost'
MQTT_PORT = 1883
MQTT_TOPIC = 'hardware/orders'

MQTT_USERNAME = 'your_username'
MQTT_PASSWORD = 'your_password'
MQTT_CLIENT_ID = 'django_publisher'

def send_order_command(payload: dict):
    message = json.dumps(payload)
    publish.single(
        topic=MQTT_TOPIC,
        payload=message,
        hostname=MQTT_BROKER,
        port=MQTT_PORT,
        auth={
            'username': 'mqttuser',
            'password': 'x1234',
        },
        client_id=MQTT_CLIENT_ID
    )
