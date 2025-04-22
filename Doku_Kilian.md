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