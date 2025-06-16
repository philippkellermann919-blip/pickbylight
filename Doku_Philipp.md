# Pick by Light Projekt Fortschrittsbericht
## Wöchentliches Update: 8. - 15. April 2025

Entwicklungsfortschritt
In dieser Woche habe ich in Zusammenarbeit mit Adthe Shabani den Testaufbau der Hardware eingerichtet und die virtuelle Umgebung der Python-Laufzeit für den Mikrocontroller eingerichtet.

Hardware-Integration
Die folgenden Komponenten wurden erfolgreich in unseren Entwicklungsaufbau eingebaut derzeit noch ohne Breadbord:

- **LCD-Display**: Einer der uns zugeteilten LCD-Bildschirme wurde angeschlossen und konfiguriert
  - Diese LCD Display benötigt 4 Anschluss GPIO pins:
    - SCL angebunden an Pin NR 5 welcher ein GPIO 3 pin ist.
    - SDA angebunden an Pin NR 3 welcher ein GPIO 2 pin ist.
    - VCC angebunden an Pin NR 4 welcher ein 5V pin ist.
    - GND Angebunden an Pin NR 14 welcher ein Grundungs pin ist.
- **Touchsensor**: Erfolgreiche Integration eines uns zugewiesenen Touchsensors
  - Diese Hardware einheit benötigt 3 pins:
    - VCC angebunden an Pin NR 1 welcher ein 3V pin ist.
    - I/O angebunden an Pin NR 7 welcher ein GPIO4 pin ist.
    - GND angebunden an Pin NR 8 welcher ein erdungs pin ist
- **LED-Streifen**: Aufbauend auf meiner Arbeit aus der letzten Woche bleibt der LED-Streifen funktionsfähig
  - Diese Hardware einheit benötigt 3 pins:
    - Jeweils wieder ein I/o pin Gebunden an Pin NR 8 welcher GPIO18 enspricht.
    - Ein Strom pin Gebunden an Pin NR 2 ein 5V pin.
    - Ein Erdungs pin in diesem fall NR 6.

## Software-Umgebung

#### Unser Testprogramm zur Steuerung der Hardware-Komponenten läuft in einer Python-Umgebung mit den folgenden wichtigen Bibliotheken:
 - Adafruit-Blinka                          8.56.0
 - Adafruit-Blinka-Raspberry-Pi5-Neopixel   1.0.0rc2
 - adafruit-circuitpython-74hc595           1.4.6
 - adafruit-circuitpython-busdevice         5.2.11
 - adafruit-circuitpython-charlcd           3.5.1
 - adafruit-circuitpython-connectionmanager 3.1.3
 - adafruit-circuitpython-mcp230xx          2.5.16
 - adafruit-circuitpython-neopixel          6.3.15
 - adafruit-circuitpython-pcf8574           1.0.12
 - adafruit-circuitpython-pixelbuf          2.0.7
 - adafruit-circuitpython-requests          4.1.10
 - adafruit-circuitpython-typing            1.11.2
 - Adafruit-PlatformDetect                  3.77.0
 - Adafruit-PureIO                          1.1.11
 - adafruit-python-shell                    1.9.1

#### Und den folgenden Tool- und Hilfsbibliotheken:
 - args                                     0.1.0
 - binho-host-adapter                       0.1.6
 - clint                                    0.5.1
 - lgpio                                    0.2.2.0
 - pip                                      25.0.1
 - pyftdi                                   0.56.0
 - pyserial                                 3.5
 - pyusb                                    1.3.1
 - RPi.GPIO                                 0.7.1
 - rpi-lgpio                                0.6
 - rpi_ws281x                               5.0.0
 - setuptools                               78.1.0
 - sysv_ipc                                 1.1.0
 - typing_extensions                        4.13.1

Sollten wir uns für die Nutzung des LCD-Bildschirms entscheiden, müssten die Dependencies ausreichen. Falls wir uns stattdessen für den LED-Bildschirm entscheiden, der uns heute zugeteilt wurde, müssten weitere Bibliotheken der Laufzeit hinzugefügt werden, wie z.B.:

Adafruit CircuitPython TM1637

Das von uns erstellte Testprogramm lässt eine LED-Animation laufen und gibt eine Nachricht auf dem LCD-Bildschirm aus. Nachdem der Touchsensor berührt wird, wird die Animation unterbrochen und eine andere Nachricht ausgegeben.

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

# Pick by Light – Projekt Fortschrittsbericht

## Wöchentliches Update: 15. – 22. April 2025

### Entwicklungsfortschritt
Diese Woche habe ich den zuvor erwähnten LED-Bildschirm ausprobiert, war jedoch nicht in der Lage, ein kompatibles Framework zu finden. Grund dafür sind Unterschiede in der Art, wie der Raspberry Pi 5 mit GPIO-Signalen und Chips umgeht – insbesondere im Vergleich zu älteren Pi-Modellen. Aufgrund dieser Inkompatibilität bleibt es bei der Nutzung des LCD-Bildschirms.

Des Weiteren habe ich erfolgreich die Django-Umgebung lokal bei mir eingerichtet, an der Kilian Ruh gearbeitet hat. Diese läuft jetzt auf meinem Setup stabil und ist einsatzbereit für kommende Software-Implementationen.

### Hardware-Integration

#### Netzteil und Stromversorgung
Zur Entlastung des Raspberry Pi 5 wurde ein uns mitgegebenes externes Netzteil angeschlossen. Der Anschluss erfolgte über zwei Male/Male-Kabel, die das Netzteil mit dem Breadboard verbinden.

Besonderes Augenmerk lag auf einer sauberen Stromverteilung und dem **Common Ground**: Alle Komponenten teilen sich eine gemeinsame Masseverbindung, um Schwankungen und unerwartetes Verhalten im Stromkreis zu vermeiden.

#### Anschlussreihenfolge
Die Reihenfolge beim Aufbau wurde wie folgt eingehalten:

1. **Raspberry Pi 5** – wurde als erstes korrekt mit Strom und Netzwerk verbunden.  
2. **Bauteile** – LCD, Touchsensor und LED-Streifen wurden daraufhin einzeln verbunden.  
3. **Netzteil** – wurde zuletzt angeschlossen, um Spannungsspitzen beim Einstecken zu vermeiden.  

### Zusammenfassung
- LED-Bildschirm wird aufgrund GPIO-Inkompatibilität nicht weiter verfolgt.
- LCD-Bildschirm bleibt im Einsatz und funktioniert weiterhin zuverlässig.
- Die Django-Umgebung wurde erfolgreich bei mir eingerichtet.
- Externes Netzteil sorgt nun für stabilere Spannungsversorgung.
- Aufbau erfolgt strukturiert und unter Beachtung von Stromfluss und Erdung.


# Pick by Light – Projekt Fortschrittsbericht

# Wöchentliches Update: 22. – 29. April 2025

## Verkabelungsstrategie

Nach dem aktuellen Plan wird **ein einziges GND-Kabel** vom Breadboard über die gesamte Länge der Aufbaustruktur verlegt. An dieses Kabel werden alle Grundungen der **LCD-Displays** und **Touchsensoren** angeschlossen.

### Touchsensoren

- Jeder der **9 Touchsensoren** benötigt:
  - Einen **eigenen GPIO-Pin** für den **I/O-Anschluss**.
  - Einen **separaten VCC-Anschluss**.
- GND wird gemeinsam über das zentrale GND-Kabel geführt.

### LCD-Displays

- Die LCDs nutzen das **I2C-Protokoll**. Das bedeutet:
  - **Ein einziges SDA-Kabel** und **ein einziges SCL-Kabel** werden über die gesamte Länge des Systems verlegt und mit allen Displays verbunden.
- Der **VCC-Anschluss** wird ebenfalls **parallel geschaltet**, also ein Kabel mit mehreren Abzweigungen.
- Auch hier wird GND über das gemeinsame GND-Kabel angeschlossen.

## Gesamtkabellänge

Die berechnete Gesamtlänge des benötigten Kupferkabels beläuft sich auf **mindestens 26,4 Meter**, unter der Annahme, dass **20 cm Jumperkabel** verwendet werden.

### Aktueller Bestand

Derzeit sind lediglich **10 Meter Kupferkabel** vorhanden, was auf ein Versäumnis meinerseits zurückzuführen ist. Eine Nachbestellung ist dringend erforderlich, um den Aufbau wie geplant realisieren zu können.

# Pick by Light – Projekt Fortschrittsbericht

## Wöchentliches Update: 29. April – 6. Mai 2025

### Entwicklungsfortschritt

Diese Woche habe ich das Hochschul-VPN auf meiner **openSUSE Linux-Distribution** eingerichtet, um Daten vom Raspberry Pi 5 über einen Zwischenschritt ins Git-Repository hochladen zu können. Da sich der Pi nicht direkt mit dem VPN verbinden konnte, habe ich einen **USB-Stick mit ext4-Formatierung** eingerichtet, über den ich Projektdateien auf meinen Laptop übertrage und dann ins Repository pushe.

#### Einrichtung des Cisco Secure Clients

Ich habe den **Cisco Secure Client für Linux** unter openSUSE installiert, um Zugang zum HSO-VPN zu erhalten. Nach der erfolgreichen Grundinstallation trat jedoch ein Fehler beim Verbindungsaufbau auf.

- Der Verbindungsversuch scheiterte an einer **nicht geladenen 2FA-Webkomponente**.
- Die Lösung war die manuelle Installation der fehlenden Bibliothek `libwebkit2gtk-4_0-37`, die für die Darstellung des 2FA-Portals benötigt wird.
- Nach der Installation funktionierte die Verbindung **stabil und vollständig**.

Ein vorheriger Ansatz, das Problem durch Anlegen einer eigenen `vpnagentd.service`-Datei zu lösen, stellte sich als **Fehleinschätzung** heraus. Die Ursache war nicht ein fehlender Systemdienst, sondern die nicht installierte Bibliothek. Nach dem Zurücksetzen auf den Ursprungszustand lief der Client problemlos.

Ein späterer Austausch mit dem IT-Service der Hochschule bestätigte:
- Die Nutzung des Cisco-Clients unter Linux wird **nur eingeschränkt unterstützt**.
- Die vorgenommenen Änderungen sind **nicht sicherheitskritisch**.
- Verbindungsabbrüche traten nach Korrektur der Bibliothek **nicht mehr auf**.

### Zusammenarbeit & Integration

Gemeinsam mit meinem Teamkollegen **Kilian Ruh** haben wir den Server so weit eingerichtet, dass:

- **Aufträge an den Hardware-Controller** geschickt werden können.
- **Lagerbestände auf dem LCD-Display** angezeigt werden.
- **Touchsensoren zur Bestätigung von Aufträgen** verwendet werden können.

Diese Funktionen wurden am **5. Mai 2025** erfolgreich unserem **Teamleiter** präsentiert. Die Kommunikation zwischen Server und Hardware läuft nun **stabil und interaktiv**.

### Zusammenfassung

- Cisco Secure Client unter openSUSE erfolgreich zum Laufen gebracht.
- Fehlerursache war ausschließlich die fehlende Bibliothek `libwebkit2gtk-4_0-37`.
- Systemdienst `vpnagentd` funktionierte nach Wiederherstellung des Ursprungszustands.
- VPN-Verbindung nun stabil nutzbar.
- Hardwarecontroller empfängt nun Aufträge, Statusanzeige und Rückmeldung per Touchsensor sind aktiv.
- Erfolgreiche Teampräsentation am 5. Mai.

# Pick by Light – Projektfortschrittsbericht

## Wöchentliches Update: 27. Mai – 03. Juni 2025

Aufbau der Hardware und Verkabelung als Großes Projekt 6 LCDs und 6 Knöpfe sowie led Streifen Identifizierung von 2 Fehlerhaften LCDs zur erneuten verlötung.
Nachbestellung eines weiteren LCDs.



# Pick by Light – Projektfortschrittsbericht

## Wöchentliches Update: 03. – 10. Juni 2025

Weitere verlötung und bearbeitung der I^2c Backpacks der LCDs.




# Pick by Light – Projektfortschrittsbericht

## Wöchentliches Update: 10. – 17. Juni 2025

---

### Motivation für das Redesign

Das bisherige Systemdesign koppelte den Django-Webserver und den Hardwarecontroller eng miteinander: Beide liefen innerhalb desselben Ausführungskontexts und griffen direkt auf gemeinsame Datenstrukturen und Prozesse zu. Diese enge Kopplung führte zu mehreren Problemen:

- **Fehlende Modularität**: Änderungen an einer Komponente (z. B. am Hardwarecontroller) erforderten oft Anpassungen im gesamten Serverprozess.
- **Keine parallele Auftragsverarbeitung**: Durch den blockierenden Touchsensor-Polling-Loop konnte immer nur ein Auftrag gleichzeitig verarbeitet werden.
- **Erschwerte Erweiterbarkeit**: Neue Anforderungen – wie etwa das automatische Aktualisieren peripherer LCD-Displays bei Eingaben – ließen sich nur schwer integrieren.

Ein konkreter Auslöser für das Redesign war der Wunsch, dass **LCD-Displays automatisch aktualisiert werden**, sobald der ihnen zugeordnete **Touchsensor einen Auftrag bestätigt**. Diese Art der ereignisbasierten Reaktion war in der bisherigen monolithischen Struktur nicht sinnvoll abbildbar.

---

### Neuorganisation und Redesign der Softwarearchitektur

#### 1. Technische Entkopplung von Django und Hardwarecontroller

Im Zuge des Redesigns wurden Webserver (Django) und Hardwarecontroller **als weitgehend unabhängige Einheiten entkoppelt**:

- Beide Komponenten werden nun **eigenständig ausgeführt und kompiliert**.
- Die Kommunikation erfolgt primär über definierte Schnittstellen:
  - **MQTT (Message Queue Telemetry Transport)**: Django sendet Aufträge als MQTT-Nachrichten an den Hardwarecontroller.
  - **Asynchrone WebSocket-Verbindung**: Der Hardwarecontroller sendet Statusupdates (z. B. Bestätigungen, Fehler oder Fortschritte) zurück an Django.
- In Ausnahmefällen erfolgt ein direkter **Zugriff auf Django-Models** durch den Controller – etwa bei Datenbankoperationen oder Modellabfragen.

Diese Architektur erhöht die **Wartbarkeit**, ermöglicht **asynchrone und nicht-blockierende Kommunikation** und schafft die Grundlage für zukünftige Erweiterungen wie ein zentrales Auftragsrouting.

#### 2. Keine vollständige Trennung geplant

Trotz der strukturellen Entkopplung bleibt der **Hardwarecontroller weiterhin innerhalb des Django-Kontexts eingebettet**. Er hat direkten Zugriff auf Models und Datenbankverbindungen. Eine vollständige Trennung (z. B. durch Containerisierung oder als eigenständiger Microservice) ist **nicht vorgesehen** und aus praktischen Gründen auch **nicht notwendig**. Diese Entscheidung erlaubt eine einfache Synchronisierung und reduziert Overhead bei Datenzugriffen.

---

### Umsetzung: LCD-Refresh nach Touch-Bestätigung

Ein zentrales Ziel des Redesigns wurde bereits umgesetzt:  
Sobald ein Benutzer eine Aktion über einen **Touchsensor bestätigt**, wird das zugehörige **LCD-Display automatisch aktualisiert**.

- Die Zuordnung von Touchsensoren zu Displays erfolgt über die bestehende Box- und Slot-Logik im Hardwarecontroller.
- Nach Erkennung einer Eingabe triggert der Controller einen LCD-Refresh im entsprechenden Thread.
- Das ermöglicht eine sofortige und ortsnahe Rückmeldung, etwa durch Anzeige von Bestätigungen, Lagerständen oder Anweisungen – **ohne Verzögerung durch serverseitige Interaktion**.

---

### Parallele Auftragsverarbeitung

Ein bedeutender Vorteil der neuen Architektur liegt in der **parallelen Verarbeitung mehrerer Aufträge**:

- Der Hardwarecontroller enthält jetzt einen **MQTT-Consumer**, der für jeden eingehenden Auftrag einen **eigenen Thread** startet.
- Diese Threads laufen unabhängig voneinander, wodurch die Systemleistung verbessert und die Flexibilität gesteigert wird.
- Der vormals blockierende Touchsensor-Polling-Loop in der Django-View wurde vollständig in diese Threads ausgelagert.

#### Einschränkung:

Aufträge mit **überlappenden Boxenzuweisungen** können nicht gleichzeitig ausgeführt werden. Beispiel:

- Auftrag A betrifft Boxen 1 und 2  
- Auftrag B betrifft Boxen 2 und 3  
→ Eine gleichzeitige Ausführung ist nicht möglich, da beide Threads auf dieselbe Hardwarekomponente (Box 2) zugreifen.

Eine **ressourcenbasierte Koordination** über z. B. Mutexes oder Locks wäre denkbar, ist aber aktuell **nicht Teil des Systementwurfs**, da sie zusätzlichen Implementierungsaufwand und komplexe Synchronisationslogik erfordern würde.

---

### Anbindung an das Hochschul-MQTT-System

Ein weiteres neues Feature ist die Möglichkeit, nach Abschluss eines Auftrags eine **Benachrichtigung an den zentralen MQTT-Broker der Hochschule** zu senden. Dieses Feature wurde von **Steffan Held** vollständig umgesetzt.

- Bei Abschluss eines Auftrags wird eine MQTT-Nachricht mit folgendem Payload-Format versendet:

```json
{
  "id": orderID,                         // ID des abgeschlossenen Auftrags
  "Comissions Befehl": order,           // JSON-Repräsentation des Auftrags
  "lagerstand": lagerstand,             // JSON-Repräsentation des gesamten Lagerbestands
  "timestamp": "2025-06-17T12:34:56Z"   // ISO-Zeitstempel
}