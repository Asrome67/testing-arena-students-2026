# Testplan für die Wetterfunktionen

| Funktion | Fall | Erwartung | Grund |
|---|---|---|---|
| parse_time | 00:00 und 23:59 | 0 und 1439 Minuten | Beide Tagesgrenzen sind gültig. |
| parse_time | 9:5 | 545 Minuten | Führende Nullen sind optional. |
| parse_time | 24:00, 12:60, -1:00, 12:-1 | ValueError | Jede Grenze einzeln überschreiten. |
| parse_time | 12, 12:00:00, x:05, 09: | ValueError | Genau zwei numerische Teile sind erforderlich. |

## Weitere Testideen

- parse_measurement: Leerzeichen entfernen, leere Stadt ablehnen.
- filter_by_temperature: Beide Grenzen einschließen, Reihenfolge und Duplikate erhalten, Eingabe unverändert lassen.
- average_temperature: Köln und köln getrennt auswerten, fehlende Stadt ablehnen.
- hottest_measurement: Bei gleicher Temperatur die frühere Uhrzeit wählen, bei gleicher Uhrzeit und Temperatur die erste Messung.
