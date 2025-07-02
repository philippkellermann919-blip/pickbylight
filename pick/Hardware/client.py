import os
import json
import time
from datetime import datetime
import paho.mqtt.client as mqtt
import ssl

#Um das hier zu verwenden muss man paho auch installiert haben. Version 1.6.1 funktioniert. 

#Für unsere Main Klasse: set_data() für den Aufruf, disconnect() für das trennen der Verbindung

#Die Verbindung bleibt bisher so lange bestehen wie man es nicht abbricht. Ist zurzeit besser um zu überprüfen ob alles funktioniert





# === MQTT-Client-Klasse ===
class MQTTClientHandler:
    def __init__(self, broker, port, username, password, topic):
        self.topic = topic
        self.json_path = os.path.join(os.path.expanduser("~/Downloads"), "event.json") #Pfad zur Datei und Dateiname, gegebenenfalls ändern
        self.last_payload = None

        # MQTT-Client mit Version 3.1.1 (Mit der 5er Version die ich auch mal probiert habe gab es Probleme im Zusammenhang mit paho)
        self.client = mqtt.Client(client_id="json-sender", protocol=mqtt.MQTTv311)
        self.client.username_pw_set(username, password)
        self.client.on_connect = self.on_connect
        self.client.on_disconnect = self.on_disconnect

        # TLS 
        self.client.tls_set()
        print("TLS aktiviert")

        # Verbindung starten
        print("Verbinde mit {broker}:{port} ...")
        self.client.connect(broker, port, keepalive=60)
        self.client.loop_start()

    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            print("Verbunden mit MQTT-Broker.")
        else:
            print("Verbindungsfehler (Code {rc})")

    def on_disconnect(self, client, userdata, rc):
        print("Verbindung getrennt (Code {rc})")

    def set_data(self, orderID,order, lagerstand):# Hier ist das Grundgerüst der Daten die wir versenden. Muss wahrscheinlich noch besprochen werden was genau hierhin soll. 
                                            # Bisher kommen aufjedenfall Daten an den MQTT Server an
        new_data = {
            "id": orderID,
            "Comissions Befehl": order,
            "lagerstand": lagerstand,
            "timestamp": datetime.now().isoformat()
        }

        compare_data = {k: new_data[k] for k in new_data if k != "timestamp"}
        payload_for_compare = json.dumps(compare_data, sort_keys=True)

        if payload_for_compare != self.last_payload:
            with open(self.json_path, "w") as file:
                json.dump(new_data, file, indent=4)

            full_payload = json.dumps(new_data)
            self.client.publish(self.topic, full_payload)
            print("Gesendet:", full_payload)

            self.last_payload = payload_for_compare
        else:
            print("Keine Änderung – nichts gesendet.")

    def disconnect(self):
        self.client.loop_stop()
        self.client.disconnect()
        print("MQTT-Client getrennt.")


#Hauptteil mit allen relevanten Daten für die Verbindung
if __name__ == "__main__":
    mqtt_client = MQTTClientHandler(
        broker="dev.dsc.hs-offenburg.de",
        port=8883,
        username="pick_by_light",
        password="Pick123",
        topic="pickbylight"
    )

    input("Verbindung steht. Drücke Enter zum Beenden...\n")

    mqtt_client.disconnect()


