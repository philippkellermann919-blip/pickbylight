# Pick by Light Projekt Fortschrittsbericht

### Wöchentliches Update: 8. – 15. April 2025

---

## Django-Projekt – Member Management

- Backend-Logik entwickelt: einfache View-Funktionen erstellt, die Daten aus dem Datenbankmodell abrufen und an Templates weitergeben. Dabei wurde das Zusammenspiel zwischen Model, View und Template klarer.
- Frontend mit Templates gebaut: eine Übersicht aller Mitglieder als HTML-Seite umgesetzt. Zusätzlich wurde eine Detailansicht für einzelne Member eingebaut, die auf Basis der ID aufgerufen wird.
- Routing gelernt und angewendet: URLs definiert, inklusive der Übergabe dynamischer Parameter wie `id`. Fehlermeldungen wie 404 analysiert und behoben.
- Admin Panel eingerichtet: das Django-Admin-Interface genutzt, um Modelle zu registrieren. Ein Superuser wurde erstellt, um Zugriff auf das Panel zu bekommen. Erste Daten manuell über das Interface angelegt.
- Mit SQL gearbeitet: grundlegende Kenntnisse zu Datenbankabfragen, Migrationen und dem Umgang mit `makemigrations` und `migrate` gesammelt. Daten aus der SQLite-Datenbank abgerufen und geprüft.
- Virtuelle Umgebung genutzt: Code wurde in einer isolierten Umgebung ausgeführt, um externe Abhängigkeiten zu verwalten und das Projekt sauber zu halten. (Pip Befehle)

--- 
![Mitgliederliste](Bilder/DjangoServer.png)
![MitgliederDetails](Bilder/DjangoServerDetails.png)
![Adminpnael](Bilder/Djangoadmin.png)


---

## Sonstige Projektarbeit

### Präsentation
- Teile der Slides für unsere Projektpräsentation erstellt (Aufbau, Idee, Screenshots)
- Inhalte rund um Setup und erste Umsetzung dokumentiert
- Organisation der Präsentation

### Projektmanagement
- Aufgaben aufgeteilt und organisiert
- Todo-Liste gepflegt und neue Aufgaben erstellt
- Prioritäten besprochen und nächste Schritte geplant

---

### Wöchentliches Update: 15. – 22. April 2025

---

## Neues Django-Projekt – Auftragsmanagement mit Lageranbindung

- **Neues Projekt gestartet:** Die bisherige Demo-Logik wurde durch ein vollständiges Django-Projekt mit realer Auftrags- und Lagerstruktur ersetzt. Ziel ist es, echte Pickprozesse im Rahmen des Pick-by-Light-Systems abzubilden.

- **Zentrale Datenmodelle implementiert:**
  - `Box`: Repräsentiert einzelne Lagerboxen mit Position (1–9), Form, Farbe und aktuellem Bestand (`stock`).
  - `Order`: Ein Auftrag mit Erstellungsdatum und Status (`is_completed`).
  - `OrderItem`: Verknüpft Boxen mit einem Auftrag, inklusive benötigter Stückzahl (`quantity`).

- **Frontend für Auftragsverwaltung umgesetzt:**
  - Alle offenen Aufträge werden auf einer Übersichtsseite angezeigt.
  - Bei Klick auf einen Auftrag öffnet sich die Detailseite mit allen benötigten Positionen (Boxen und Mengen).
  - Die Benutzer*innen können den Auftrag abschließen – dabei prüft das System, ob genug Bestand vorhanden ist.

- **Backend-Logik für Lagerentnahme:**
  - Bei Bestätigung des Auftrags wird für jede Position geprüft, ob genug Material in der Box liegt.
  - Wenn ja, wird der Bestand automatisch reduziert und der Auftrag als abgeschlossen markiert.
  - Fehler- und Erfolgsmeldungen werden über das Django `messages`-Framework eingeblendet.

- **Admin-Oberfläche erweitert:** Die Modelle `Box`, `Order` und `OrderItem` wurden im Admin registriert, um schnelle Eingabe und Pflege von Daten zu ermöglichen.

- **Templates angepasst:** Es wurden zwei zentrale Templates erstellt:
  - `all_orders.html` für die Auftragsliste
  - `order_detail.html` für die Detailansicht eines Auftrags

- **Benutzerinteraktion optimiert:** Die Aktion zur Bestätigung des Auftrags erfolgt über ein einfaches Formular mit POST-Methode. Fehler (z. B. bei zu wenig Bestand) werden abgefangen und direkt im Frontend angezeigt.

### Wöchentliches Update: 22. – 29. April 2025

---

## Architekturentscheidungen & erste Hardwareanbindung

- **Systemarchitektur analysiert:** In dieser Woche wurde die grundlegende Entscheidung vorbereitet, ob alle Komponenten (Webserver, Datenbank und Hardwaresteuerung) direkt auf dem Raspberry Pi ausgeführt werden sollen, oder ob eine saubere Trennung (z. B. per MQTT zwischen Backend und Pi) langfristig sinnvoller ist. Dabei wurden Vor- und Nachteile (Latenz, Stabilität, Wartbarkeit) der jeweiligen Varianten abgewogen.

- **Pragmatischer Start mit All-in-One-Architektur:** Für die erste funktionierende Version wurde entschieden, das Django-Backend und die Hardwaresteuerung gemeinsam auf dem Raspberry Pi laufen zu lassen. Dies ermöglicht eine schnelle Umsetzung ohne zusätzliches Messaging-System, was in der frühen Phase von Vorteil ist.

- **Erster Verbindungstest erfolgreich umgesetzt:** Die bestehende Django-Logik wurde mit einem Hardwarecontroller verbunden. Ein Microcontroller-Modul mit LCD-Anbindung wurde aus einer View heraus aufgerufen. Dadurch ist es nun möglich, direkt aus der Django-Logik einen Hardwareprozess (z. B. Anzeige auf dem LCD oder Ansteuerung von LEDs) zu starten.

- Die Grundlage für weitere Hardwareintegration ist damit geschaffen – z. B. für LED-Controller, Button-Controller und automatische Display-Updates.

- Zudem habe ich noch ein Diagramm mit Miro erstellt, welches alle Komponenten zur Übersichtlichkeit zeigt. Die Logik ist dabei noch nicht final. 
---

![Komponenten](Bilder/Komponenten.png)

### Wöchentliches Update: 29. April – 06. Mai 2025

---

## Hardwarecontroller mit Django integriert (gemeinsam mit Phillip)

Gemeinsam mit Phillip habe ich die Controller-Logik für die Hardware-Ansteuerung direkt in das bestehende Django-Projekt integriert. Die Verbindung zwischen Software und Hardware bestand bereits zuvor – neu ist die saubere Umsetzung einzelner Hardware-Komponenten in modularen Python-Klassen, die im Django-Workflow verwendet werden.

Folgende Controller wurden umgesetzt:

- **`led_controller.py`**  
  Steuert die LED-Streifen gezielt an. Für jede Pickposition wird eine bestimmte LED oder ein Bereich aktiv geschaltet, basierend auf der Box-Position im Auftrag.

- **`display_controller.py`**  
  Steuert das LCD-Display. Zeigt Benutzeranweisungen an, z. B. welche Box als Nächstes zu picken ist. Wird im Ablauf dynamisch aktualisiert.

- **`button_controller.py`**  
  Überwacht einen Touchsensor, der als physischer Bestätigungsbutton fungiert. Der Django-View wartet auf Eingabe, bevor der Auftrag abgeschlossen wird.

- **`system_controller.py`**  
  Zentrale Steuerungsklasse (`Microcontroller`), die die drei oben genannten Komponenten kombiniert. Sie wird beim Abschicken eines Auftrags in der View eingebunden und übernimmt:
  - LED- und Display-Aktivierung je Pickposition
  - Warten auf Nutzereingabe (Touch)
  - Aufräumen aller Anzeigen und Leuchten nach Abschluss oder Fehler

Diese Controller sind nun vollständig in die Django-View-Logik integriert und steuern reale Hardware im Ablauf eines Auftrags.

## Update: Mehrere Displays & Touchsensoren – 06. Mai bis 20. Mai 

In diesem Zeitraum wurden mehrere zentrale Erweiterungen für das Pick-by-Light-System im Django-Projekt umgesetzt. Änderungen an views und system_controller wurden mit Steffen zusammen umgesetzt und getestet.

---

### Organisatorische und konzeptionelle Fortschritte

- In **Miro** wurde ein **Softwarearchitektur-Diagramm** erstellt, das die Beziehung zwischen Backend, Views und den Hardwarekomponenten übersichtlich darstellt.
- Die **Meilenstein-Präsentation** wurde vorbereitet.

---

### Änderungen an `system_controller.py`

- Die Klasse `Microcontroller` verwaltet nun zwei Displays:
  - `lcd1` (Adresse `0x26`) für Box 1
  - `lcd2` (Adresse `0x27`) für Box 2
- Die Methode `initial()` zeigt für beide Boxen den aktuellen Bestand auf dem zugehörigen Display an.
- In `excecuteOrder()` werden beide Displays und die LED-Leiste nach Abschluss eines Auftrags zurückgesetzt.
- Das Attribut `touch_sensors` enthält die GPIO-Zuweisungen für die Touchsensoren:
  - z. B. `board.D4` für Box 1 und `board.D5` für Box 2
- Die Methode `wait_for_box_touch()` wartet gezielt auf eine Eingabe für eine bestimmte Boxposition.

Diese Struktur erlaubt die einfache Erweiterung auf bis zu neun Boxen durch Ergänzung weiterer Displays und Sensoren.

---

### Änderungen in `views.py`

- In der `order_detail`-View werden alle Boxen des jeweiligen Auftrags identifiziert.
- Für jede Box:
  - wird der zuständige LED-Bereich rot aktiviert,
  - der aktuelle Bestand auf dem zugehörigen Display angezeigt.
- Die Bestätigung erfolgt isoliert pro Box:
  - Jede Box wartet auf ihren eigenen Tastendruck.
  - Nur bei korrekter Eingabe wird der Bestand reduziert.
  - LEDs und Displayausgabe der jeweiligen Box werden danach gelöscht.
- Der Auftrag wird erst dann abgeschlossen, wenn alle beteiligten Boxen bestätigt wurden.
- Nicht benötigte Tasten lösen keine Aktionen aus und beeinflussen den Ablauf nicht.

---

### Ergebnis

Durch diese Änderungen wird die Kommissionierlogik deutlich robuster und praxisnäher:

- Zielgerichtete Anzeige pro Pickposition
- Einzelne Bestätigungsschritte pro Box
- Trennung von Hardwaresteuerung und Anwendungslogik
- Vollständig in Django-Views integriert
- Erweiterbar auf bis zu neun Boxen mit individueller Anzeige und Eingabe

### Wöchentliches Update: 20. – 27. Mai 2025

_(Hier Inhalt ergänzen)_

---

### Wöchentliches Update: 27. Mai – 03. Juni 2025

_(Hier Inhalt ergänzen)_

---

### Wöchentliches Update: 03. – 10. Juni 2025

_(Hier Inhalt ergänzen)_

---

### Wöchentliches Update: 10. – 17. Juni 2025

_(Hier Inhalt ergänzen)_

---

### Wöchentliches Update: 17. – 24. Juni 2025

_(Hier Inhalt ergänzen)_