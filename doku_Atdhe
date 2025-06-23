# Pick by Light Projekt Fortschrittsbericht
## Wöchentliches Update: 8. - 15. April 2025



Hardware und Vorführprogramm
Integrierte Komponenten

In unserem aktuellen Testaufbau (noch ohne Breadboard) wurden folgende Bauteile erfolgreich verbunden und getestet:
LCD-Display

    Funktion: Anschluss und Einrichtung eines der vorhandenen Displays abgeschlossen.

    Benötigte GPIO-Pins:

        SCL → Pin 5 (GPIO 3)

        SDA → Pin 3 (GPIO 2)

        VCC → Pin 4 (5V)

        GND → Pin 14 (GND)

Touchsensor

    Status: Der Touchsensor ist korrekt verbunden und einsatzbereit.

    Verkabelung:

        VCC → Pin 1 (3V)

        I/O → Pin 7 (GPIO 4)

        GND → Pin 8 (GND)

LED-Streifen

    Anmerkung: Der bereits vorbereitete LED-Streifen funktioniert weiterhin einwandfrei.

    Anschlüsse:

        Steuerleitung → Pin 12 (GPIO 18)

        Stromversorgung → Pin 2 (5V)

        Masse → Pin 6 (GND)

Software-Setup

Das Vorführprogramm wurde in einer angepassten Python-Umgebung implementiert und nutzt eine Kombination aus Kern- und Hilfsbibliotheken.
Kernbibliotheken:

    Adafruit-Blinka 8.56.0

    Adafruit-Blinka-Raspberry-Pi5-Neopixel 1.0.0rc2

    adafruit-circuitpython-74hc595 1.4.6

    adafruit-circuitpython-busdevice 5.2.11

    adafruit-circuitpython-charlcd 3.5.1

    adafruit-circuitpython-connectionmanager 3.1.3

    adafruit-circuitpython-mcp230xx 2.5.16

    adafruit-circuitpython-neopixel 6.3.15

    adafruit-circuitpython-pcf8574 1.0.12

    adafruit-circuitpython-pixelbuf 2.0.7

    adafruit-circuitpython-requests 4.1.10

    adafruit-circuitpython-typing 1.11.2

    Adafruit-PlatformDetect 3.77.0

    Adafruit-PureIO 1.1.11

    adafruit-python-shell 1.9.1

Weitere genutzte Tools und Hilfsbibliotheken:

    args 0.1.0

    binho-host-adapter 0.1.6

    clint 0.5.1

    lgpio 0.2.2.0

    pip 25.0.1

    pyftdi 0.56.0

    pyserial 3.5

    pyusb 1.3.1

    RPi.GPIO 0.7.1

    rpi-lgpio 0.6

    rpi_ws281x 5.0.0

    setuptools 78.1.0

    sysv_ipc 1.1.0

    typing_extensions 4.13.1

Für den Einsatz des aktuell angeschlossenen LCD-Displays sind alle erforderlichen Bibliotheken bereits vorhanden. Sollte alternativ der heute neu zugewiesene LED-Bildschirm verwendet werden, müssten zusätzliche Pakete – beispielsweise Adafruit CircuitPython TM1637 – installiert werden.

Unser Testskript sorgt derzeit dafür, dass auf dem LCD eine Textnachricht angezeigt und gleichzeitig eine Animation auf dem LED-Streifen abgespielt wird. Bei einer Berührung des Touchsensors wird die Animation gestoppt und eine andere Nachricht angezeigt.


Code für Vorführprogramm:



```
import time
import math
import board
import digitalio
import neopixel


from adafruit_pcf8574 import PCF8574
from adafruit_character_lcd.character_lcd import Character_LCD_Mono
import busio


TOUCH_PIN = board.D14     # TTP223 OUT → GPIO17
LED_PIN = board.D18       # NeoPixel DIN → GPIO18
NUM_PIXELS = 150
BRIGHTNESS = 0.3
WAVE_SPEED = 0.05

i2c = busio.I2C(board.SCL, board.SDA)
pcf = PCF8574(i2c, address=0x27)
time.sleep(0.5)

rs = pcf.get_pin(0)
en = pcf.get_pin(2)
d4 = pcf.get_pin(4)
d5 = pcf.get_pin(5)
d6 = pcf.get_pin(6)
d7 = pcf.get_pin(7)
backlight = pcf.get_pin(3)
backlight.switch_to_output(value=True)

lcd_columns = 16
lcd_rows = 2
lcd = Character_LCD_Mono(rs, en, d4, d5, d6, d7, columns=lcd_columns, lines=lcd_rows)


touch = digitalio.DigitalInOut(TOUCH_PIN)
touch.direction = digitalio.Direction.INPUT
touch.pull = digitalio.Pull.DOWN  # TTP223 idles LOW, goes HIGH on touch


pixels = neopixel.NeoPixel(LED_PIN, NUM_PIXELS, brightness=BRIGHTNESS, auto_write=False)


def wave_animation():
    t = time.monotonic()
    for i in range(NUM_PIXELS):
        brightness = (math.sin((i / 5.0) + t * 3) + 1) / 2  # Range 0–1
        r = int(255 * brightness)
        g = int(64 * brightness)
        b = int(255 * (1 - brightness))
        pixels[i] = (r, g, b)
    pixels.show()

print("Running. Touch the sensor to stop the animation.")

try:
    lcd.clear()
    lcd.message = "Follow lights to\npick up item"

    last_touch_state = False

    while True:
        if touch.value:
            if not last_touch_state:
                lcd.clear()
                lcd.message = "Waiting for next\nactivation..."
                last_touch_state = True

            pixels.fill((0, 0, 0))
            pixels.show()
            time.sleep(0.1)
        else:
            if last_touch_state:
                lcd.clear()
                lcd.message = "Follow lights to\npick up item"
                last_touch_state = False

            wave_animation()
            time.sleep(WAVE_SPEED)

except KeyboardInterrupt:
    pixels.fill((0, 0, 0))
    pixels.show()
    lcd.clear()
    lcd.message = "Stopped by user"
    print("\nStopped.")
```

Änderungsvorschläge für den Code von Julian: 

Die Animation soll so angepasst werden, dass LED nur an einer bestimmten Stelle leuchten. Da wo die Boxen erwaret werden.



Powerpoint Präsentation:
_________________________

Abgegeben im googleChat und Whatsapp am Sonntag den 13.04.25

-Folien erstellt: 

 Titelbild: Seite 1,
 Agenda: Seite 2,
 Hardware: Seite 3,4,5,
 Vorführprogramm: Seite 6,7,
 Abschluss: Seite 12, 13 
   
 und an Killian und Stephen übergeben für ihre Folien für Software, welche noch eingefügt worden sind vor der Präsentation.
 

 Grund:
 Ursprüglich hatte unser Teamleiter vor 2 Präsentation zu machen. Für Hardware und Vorführprogramm sind Phillip und ich verantwortlich gewesen.
 Für Software sind Killian und Steffen verantwortlich.
 Am Montag wurde entschieden, dass wir nur eine Präsentation machen und ich hab die Präsentation Killian zur Verfügung gestellt für ihren Teil Software. 	

-keine Vorführung des Projekts am Präsentationtag, weil der Button Knopf nicht gelötet war und es somit schwer vorzuführen war in nur 8 Minuten.



## Wöchentliches Update: 16. - 22. April 2025



neuer Python Code:

Tipp nach ersten Meilenstein von Julian:

noch nicht getestet.

Anforderungen für die 9 Boxen hinzugefügt.
Licht leuchtet gelb an entsprechender Box:

	
import time
import board
import digitalio
import neopixel
import math
import busio
import adafruit_minimqtt.adafruit_minimqtt as MQTT

from adafruit_pcf8574 import PCF8574
from adafruit_character_lcd.character_lcd import Character_LCD_Mono

# === Konfiguration ===
NUM_BOXES = 9
LED_PIN = board.D18
NUM_PIXELS = NUM_BOXES
BRIGHTNESS = 0.3
MQTT_BROKER = "192.168.1.100"  # ← IP deines MQTT-Brokers

# === Box-Daten ===
box_stock = [10 for _ in range(NUM_BOXES)]  # Startbestand: 10 Teile je Box

# === I2C LCD Setup ===
i2c = busio.I2C(board.SCL, board.SDA)
pcf = PCF8574(i2c, address=0x27)
time.sleep(0.5)

rs = pcf.get_pin(0)
en = pcf.get_pin(2)
d4 = pcf.get_pin(4)
d5 = pcf.get_pin(5)
d6 = pcf.get_pin(6)
d7 = pcf.get_pin(7)
backlight = pcf.get_pin(3)
backlight.switch_to_output(value=True)

lcd_columns = 16
lcd_rows = 2
lcd = Character_LCD_Mono(rs, en, d4, d5, d6, d7, columns=lcd_columns, lines=lcd_rows)

# === NeoPixel Setup ===
pixels = neopixel.NeoPixel(LED_PIN, NUM_PIXELS, brightness=BRIGHTNESS, auto_write=False)

# === Button Setup ===
buttons = []
button_pins = [board.D14, board.D15, board.D4, board.D17, board.D27, board.D22, board.D10, board.D9, board.D11]

for pin in button_pins:
    btn = digitalio.DigitalInOut(pin)
    btn.direction = digitalio.Direction.INPUT
    btn.pull = digitalio.Pull.DOWN
    buttons.append(btn)

# === MQTT Setup ===
def connect(client, userdata, flags, rc):
    print("MQTT verbunden!")

def disconnected(client, userdata, rc):
    print("MQTT getrennt!")

def publish(client, userdata, topic, pid):
    print("MQTT Nachricht gesendet:", topic, pid)

mqtt_client = MQTT.MQTT(
    broker=MQTT_BROKER,
    port=1883,
    client_id="kommissionierer"
)
mqtt_client.on_connect = connect
mqtt_client.on_disconnect = disconnected
mqtt_client.on_publish = publish

mqtt_client.connect()

# === Funktionen ===
def update_lcd():
    lcd.clear()
    for i in range(NUM_BOXES):
        if i < 2:
            lcd.set_cursor(0, i)
            lcd.message += f"B{i+1}:{box_stock[i]:>2} B{i+2}:{box_stock[i+1]:>2}"
    print("LCD aktualisiert")

def signal_boxes(box_ids):
    pixels.fill((0, 0, 0))
    for i in box_ids:
        pixels[i] = (0, 255, 0)
    pixels.show()

def complete_pick(box_id):
    if box_stock[box_id] > 0:
        box_stock[box_id] -= 1
    pixels[box_id] = (0, 0, 0)
    pixels.show()
    mqtt_client.publish(f"lager/box{box_id+1}", f"bestand:{box_stock[box_id]}")
    update_lcd()

# === Hauptlogik ===
auftrag_boxen = [0, 3, 5]  # Simulierter Auftrag: Box 1, 4, 6
signal_boxes(auftrag_boxen)
update_lcd()

print("Bereit zum Kommissionieren...")

try:
    while True:
        for i, btn in enumerate(buttons):
            if btn.value:
                if i in auftrag_boxen and box_stock[i] > 0:
                    complete_pick(i)
                    auftrag_boxen.remove(i)
                    print(f"Box {i+1} bestätigt")

                    if not auftrag_boxen:
                        lcd.clear()
                        lcd.message = "Auftrag\nabgeschlossen"
                        mqtt_client.publish("lager/auftrag", "beendet")
                        pixels.fill((0, 0, 0))
                        pixels.show()
                        break

        mqtt_client.loop()
        time.sleep(0.1)

except KeyboardInterrupt:
    pixels.fill((0, 0, 0))
    pixels.show()
    lcd.clear()
    lcd.message = "Gestoppt"
    print("Manuell beendet.")









## Wöchentliches Update: 23. - 29. April 2025

Terminvereinbarung am Mittwoch den 30.04.25 mit Herrn Hog zum Löten der Buttons.
Information eingeholt zum Löten der Buttons.

## Wöchentliches Update: 30.April - 7. Mai 2025
Treffpunkt 11.30 Uhr und Herrn Hog an Hochschule Offenburg.


30.April: 2 Buttons gelötet(Länge 160,140)
2.Mai: 3 Buttons gelötet (Länge 120,100,80)

## Wöchentliches Update: 8.Mai - 14. Mai 2025

9.Mai: restlichen Buttons gelötet

11.Mai:Backend: Logik der Verarbeit von Auftägen:

zusätlichen Abbruch Button für falsche Auftäge implementiert.

Dazu die views.py und order_details.html angepasst:

views.py:
    ...
    if request.method == 'POST':
        if 'cancel_order' in request.POST:
            # Autor Atdhe: Neuer Zweig für Abbrechen-Button hinzugefügt
            messages.warning(request, "Der Auftrag wurde abgebrochen.")
            controller.led_strip.clear()
            controller.lcd1.clear()
            return redirect('orders')
    ...


order_details.html:
    ...
  <form method="POST">
    {% csrf_token %}
    <!-- Autor Atdhe Shabani: Zwei Buttons statt nur einem, mit klarer Zuordnung für Bestätigen und Abbrechen -->
    <button type="submit" name="confirm_order">✅ Auftrag bestätigen</button>
    <button type="submit" name="cancel_order" style="background-color:red; color:white;">❌ Auftrag abbrechen</button>
  </form>
    ...



















