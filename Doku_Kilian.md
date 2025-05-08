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

