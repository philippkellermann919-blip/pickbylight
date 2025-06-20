15.04.2025

Diese Woche habe ich mich weiter intensiv mit dem Thema MQTT beschäftigt.
Im Rahmen dessen habe ich ein eigenes Python-Skript entwickelt, um die Verbindung zu einem Broker zu testen.
Leider lief der Test nicht wie geplant, und es kam zu einem Fehler. Dennoch konnte ich wertvolle Erkenntnisse gewinnen, 
woran es hakte, und habe begonnen, gezielt nach Lösungen zu suchen.

22.04.25

Diese Woche habe ich am übergeordneten Thema Projektmanagement sowie an Scrum-Tools gearbeitet.
Das Thema Projektmanagement läuft sehr gut – aktuell fehlen nur noch einige Grafiken, um das Ganze vollständig abzurunden.

Im Bereich der Scrum-Tools habe ich mich nach intensiver Recherche für Flying Donut entschieden, da 
es besonders einfach zu bedienen ist und das Hinzufügen neuer Mitglieder unkompliziert funktioniert.
Allerdings werden einige Grafiken aktuell falsch dargestellt, da sie sich am aktuellen Datum orientieren und 
wir erst jetzt ein Scrum-Tool eingeführt haben.
Ich werde versuchen, diese Darstellungen noch entsprechend anzupassen.

Trotzdem werden wir Flying Donut sowohl für die aktuelle als auch für die kommende Projektphase nutzen.

29.04.25

Diese Woche wurden die wie im Projektmanagement Dokument beschrieben das Backup erstellt und unser 
Scrum Tool aktualisiert.

06.05.25

Zurzeit habe Ich etwas weniger zu tun da nur eine Person mit dem Pi arbeiten kann und den Code testen kann. 
Deshalb unterstütze ich etwas die anderen wenn sie irgendetwas benötigen und frage auch regelmäßig nach. 
Wahrscheinlich werde Ich dann bald mit dem löten beginnen.

13.05.25

In dieser Woche habe Ich die Jumperkabel zerschnitten und mit einer gewissen Länge wieder 
zusammengelötet und mit Isolierband versehen. Insgesamt waren das 16 Kabel. Leider sind uns die 
Jumperkabel und die Kupferkabel ausgegangen. Jumperkabel wurden von mir 
nachbestellt da es bei der Hochschule immer ein bisschen mehr Zeit benötigt.
Die normalen Kupferkabel wurden bei Julain angefragt. 
Es wurden Killian und Ich haben uns dann noch bei mir getroffen um die 
Kabel zu testen, am Programmcode zu schreiben und die Buttons zu testen. Dabei ist uns aufgefallen das 
ein Button nicht funktioniert hat wie er sollte.

19.05.2025

Die Button Fehlerbehebung hat leider einiges an Zeit gekostet und zum Schluss nicht funktioniert. Die restlichen Verlängerungen der Kabel wurden gelötet.
Außerdem kamen die restlichen Displays an die Ich mit Philipp zusammen in B136 verlötet habe. Diese wurden dann zeitnah bei Ihm getestet woraufhin wir festgestellt 
hatten das es einige leichte Fehler hatten. Bei folgenden Displays(hier nach Ihren Adressen eingeteilt) gab es Probleme:

21(Display hatte keine Standardanzeige)
22(Selbes Problem wie 21)
24(Falsche Adresse wird erkannt, nicht das was wir gelötet hatten)
25(Wackelkontakt)

3.06.2025

Mit Philipp zusammen wurden noch einige Displays korrigiert verlötet und getestet. 
Nach der Präsentation am Dienstag dem 03.06.2025 gab es noch zwei Displays die von mir repariert worden sind. 
Danach haben wir uns alle bei einem groben Aufbauversuch beteiligt und die nächsten Schritte besprochen. 
Da natürlich manche in den Pfingstferien weniger Zeit an manchen Tagen hatte wurde besprochen wer wann eigentlich gut erreichbar ist.
Als nächstes folgt für mich der MQTT Client. Dieser soll die Bestandsveränderungen an den MQTTBroker senden. 
Das Python Programm soll in eine schon vorher gefertigte JSON Datei die Bestandsdaten reinschreiben und danach senden.


10.06.2025

Der MQTT Client wurde erstellt und stellt erfolgreich eine Verbindung mit dem MQTTRabbit eine Verbindung her. 
Am Anfang gab es ein paar Komplikationen wegen der Version von MQTT und paho. 
Diese wurden aber behoben. Des weiteren wurde die Verbidnung und der Datenversand getestet und anhand der Graphen überprüft.
Das Programm wurde mit Kommentaren für die Verständlichkeit verbessert.
