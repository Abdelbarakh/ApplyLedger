# ApplyLedger

In Entwicklung · Archivstand

Bewerbungsmails über Gmail mit Lesezugriff oder MBOX importieren, lokal in SQLite erfassen und als Excel-Bericht exportieren.

## Problem
Bewerbungsrückmeldungen gehen in langen E-Mail-Verläufen und mehreren Postfächern leicht unter.

## Lösung
Regelbasierte Klassifikation und Deduplizierung bilden die Grundlage des Excel-Berichts. Keine Cloud-Datenbank für Postfächer.

## Validierung
7 ursprüngliche Tests bestanden; synthetischer Excel-Export erfolgreich. Gmail und Windows sind nicht verifiziert.

## Lokale Kurzanleitung
Abhängigkeiten installieren und die Demo mit synthetischen Daten starten. Keine echten E-Mails erforderlich.

`python -m pip install -r requirements.txt`

`python tracker.py demo`

## Grenzen und Ausblick
Neueren lokalen Stand wiederherstellen; OAuth, Windows und Klassifikation validieren. Keine Produktionsreife behauptet.
