
# Bedienungsanleitung Pick-by-Light

## Hardware-Aufbau

- 8 LCDs, jeweils mit einem GND / VCC / SDA / SCL-Anschluss  
- 8 Touchsensoren, jeweils mit VCC / GND / IO-Anschluss  
- 1 LED-Streifen, mit GND / VCC / IO-Anschluss  

<img src="Bilder/Raspberry-Pi-5-Pinout--1210x642.jpg" width="30%" />

---

## Anschluss der Stromversorgung an das Breadboard

Zur ordentlichen Versorgung aller Hardware-Komponenten werden zwei verschiedene Spannungslevel benötigt. Diese sollten über das Breadboard eingerichtet werden:

1. **3V-Versorgung (Touchsensoren):**  
   Verwende zwei Jumperkabel und verbinde den 3V-Pin (Pin 1) sowie einen beliebigen GND-Pin des Raspberry Pi 5 mit den Plus- und Minusschienen des Breadboards.  
   → Die **Touchsensoren** werden später an diese Spannungsschiene angeschlossen.

2. **5V-Versorgung (Displays & LED-Streifen):**  
   Verwende zwei weitere Jumperkabel, um dein Netzteil mit der zweiten Plus- und Minusschiene des Breadboards zu verbinden.  
   → Diese 5V-Schiene versorgt den **LED-Streifen** und die **LCDs**.

**Tipp:** Verbinde beide GND-Schienen des Breadboards mit einem weiteren Jumperkabel, um einen *"Common Ground"* zwischen allen Komponenten herzustellen.

---

## Anschluss der Displays an den Raspberry Pi 5

<img src="Bilder/lcd-display-to-arduino-wiring.png" width="30%" />

### Stromanschluss

- Die **GND-Kabel** der I²C-Backpacks **müssen** mit der GND-Schiene des Breadboards verbunden werden.
- Die **VCC-Kabel** **müssen** mit der **5V-Schiene** verbunden werden.  
  → Falsche Spannungsversorgung (z. B. 3V) oder falsche Polarität können zur **Zerstörung** des I²C-Backpacks und des LCDs führen.

> **Warnung:** Werden die Chips der I²C-Backpacks heiß, **sofort Strom trennen**!

### I²C-Verbindung

- Die GPIOs 2 und 3 (physische Pins 3 und 5) des Raspberry Pi dienen als **SDA** und **SCL**.
- Lege diese über Jumperkabel in die mittleren Reihen des Breadboards.
- Pro Breadboard-Zeile können 3–4 Displays untergebracht werden. Bei mehr Displays erweitere die I²C-Leitung mit weiteren Jumperkabeln.
- Schließe SDA/SCL der Displays entsprechend an die vorbereiteten I²C-Schienen an.

**Überprüfung:**  
Verwende folgenden Befehl, um die angeschlossenen I²C-Geräte zu überprüfen:

```bash
i2cdetect -y 1
```

---

## Anschluss des LED-Streifens

- Der LED-Streifen benötigt eine stabile **5V-Stromversorgung** (wie oben beschrieben).
- Achte auch hier auf **korrekte Polarität**, um Schäden zu vermeiden.
- Der **IO-Anschluss** (Datenleitung) kann direkt oder über das Breadboard mit einem GPIO-Pin verbunden werden.

In unserem Programm ist GPIO **18** vorgesehen:

```python
# Datei: led_controller.py
# Klasse: LEDStrip

def __init__(self, num_pixels=150, brightness=0.3, pin=board.D18):
    self.num_pixels = num_pixels
    self.pixels = neopixel.NeoPixel(pin, num_pixels, brightness=brightness, auto_write=False)
```

---

## Anschluss der Touchsensoren

- Die Touchsensoren werden mit der **3V-Schiene** des Breadboards verbunden.
- Der IO-Anschluss jedes Sensors kann frei an beliebige GPIOs angeschlossen werden.

### Vordefinierte Pins im Code:

```python
# Datei: system_controller.py
# Klasse: Microcontroller

self.touch_sensors = {
    1: TouchSensor(board.D4),
    2: TouchSensor(board.D17),
    # 3: TouchSensor(board.D27),
    # 4: TouchSensor(board.D22),
    # 5: TouchSensor(board.D10),
    # 6: TouchSensor(board.D5),
    # 7: TouchSensor(board.D0),
    # 8: TouchSensor(board.D6),
}
```

> **Hinweis:** Die verwendeten `board.DXX`-Bezeichner beziehen sich auf **GPIO-Nummern**, nicht auf die physischen Pin-Nummern des Raspberry Pi.

---

## Starten des Programms

Die Software besteht aus zwei getrennt laufenden Komponenten, daher werden zum Start **zwei Konsolen-Fenster** benötigt. Beide müssen innerhalb der **virtuellen Umgebung `pickby`** ausgeführt werden.

### 1. Virtuelle Umgebung aktivieren

In beiden Fenstern muss zuerst im Projekt-Basisordner die virtuelle Umgebung aktiviert werden:

```bash
source pickby/bin/activate
```

---

### 2. Start des Django-Servers

Wechsle in das Verzeichnis `pick-by-light` und starte den Server wie folgt:

```bash
cd pick-by-light
daphne config.asgi:application
```

💡 Alternativ kann der Server auch mit folgendem Befehl gestartet werden:

```bash
python3 manage.py runserver
```

> ⚠️ Hinweis: Bei dieser Methode ist keine asynchrone Kommunikation mit der Hardware möglich, wodurch die UI nicht dynamisch aktualisiert wird. Es kann jedoch ratsam sein, den Server einmal initial auf diese Weise zu starten, um sich bei der Admin-Konsole zu autorisieren.

---

### 3. Start der MQTT-Komponente

Im zweiten Konsolenfenster:

1. Stelle sicher, dass auch hier die virtuelle Umgebung aktiviert ist.
2. Navigiere in das `Hardware`-Verzeichnis.
3. Starte den MQTT-Dienst mit:

```bash
cd Hardware
python3 mqtt_service.py
```

---

### 4. Mosquitto MQTT-Broker

Stelle sicher, dass auf dem ausführenden Gerät der **Mosquitto MQTT-Broker installiert und gestartet** ist.  
Du kannst ihn z. B. unter Debian/Ubuntu mit folgendem Befehl installieren:

```bash
sudo apt install mosquitto mosquitto-clients
sudo systemctl enable --now mosquitto
```

> Ohne laufenden Mosquitto-Dienst kann keine Kommunikation zwischen Backend und Hardware stattfinden.



---

## Anlegen von Kommissionierungsaufträgen

Unter Aufruf des Pfades `127.0.0.1:8000/admin/` kann unsere Admin-Konsole aufgerufen werden.  
Über diese können neue Aufträge angelegt, die Bestände der Boxen eingerichtet oder die Boxen komplett neu konfiguriert werden.  
Weiterhin können die mit den Aufträgen verbundenen Order-Items eingerichtet werden.

---

## Ausführen von Aufträgen

Unter Aufruf des Pfades `127.0.0.1:8000/orders/` können die Aufträge betrachtet und ausgeführt werden.  
Durch Auswahl eines Auftrags in der Liste und durch Bestätigung des Buttons kann ein Auftrag ausgeführt werden.  

> **Wichtig:** Es können mehrere Aufträge parallel ausgeführt werden, **sofern sie keine gemeinsamen Lagerboxen verwenden**.  
Das gleichzeitige Beenden mehrerer Aufträge kann zu schwerwiegenden Fehlern führen. Daher wird empfohlen:

1. Nach Beendigung eines Auftrags zum Bildschirm zurückzukehren.
2. Den Abschluss über die Alert-Meldung zu bestätigen.
3. Erst danach einen weiteren Auftrag wie zuvor abzuschließen.

---

## Bekannte Bugs und deren Lösung

<br>

### Fehlerhafte Nachrichten auf den LCD'S
<br>
<img src="Bilder/8fe6c52ef1f6ea6e241c8fc2296893d7373c6728_2_666x500.jpeg" width="30%" />
<br>
Sollten die Bildschirme anfangen, fehlerhafte Nachrichten oder unlesbare Zeichen darzustellen, wie z. B.:



dann empfiehlt es sich, folgende Schritte durchzuführen:

1. Die Stromverbindung zur **5V-Schiene** des Breadboards kurzzeitig trennen.
2. Den `mqtt_service`, welcher die Hardware kontrolliert, herunterfahren und neu starten.
3. **3–5 Sekunden** warten, um die Displays vollständig zurückzusetzen.
4. Die Hardware-Komponenten und den `mqtt_service` neu starten.
5. Den Auftrag erneut ausführen.
---
<br>

### 2. Adminkonsole lädt nur als unformatierte HTML-Seite

Wenn die Admin-Konsole unter `http://127.0.0.1:8000/admin/` nicht korrekt formatiert geladen wird (z. B. ohne CSS/JS), dann:

1. Stoppe den laufenden Django-Server mit `CTRL+C`.
2. Starte den Server erneut mit:
   ```bash
   python manage.py runserver
   ```
3. Melde dich als Superuser an.
4. Beende den Server erneut mit `CTRL+C`.
5. Starte ihn korrekt **asynchron** mit:
   ```bash
   daphne config.asgi:application
   ```

> 💡 **Tipp:** Der Fehler tritt meist dann auf, wenn der Server zuerst mit Daphne gestartet wird, ohne dass zuvor ein Zugriff mit einem autorisierten User erfolgt ist.

