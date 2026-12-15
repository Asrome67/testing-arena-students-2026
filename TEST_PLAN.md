# Testplan

- Uhrzeit: 00:00 ergibt 0 Minuten, 23:59 ergibt 1439 Minuten. Bei 24:00 muss ein ValueError auftreten.
- Messung: Aus „ Köln “ wird „Köln“.
- Filter: Bei 10 bis 20 Grad zählen beide Grenzen mit. Die ursprüngliche Liste bleibt gleich.
- Durchschnitt: Für Köln darf die Temperatur von Bonn nicht mitzählen.
- Höchste Temperatur: Bei einer leeren Liste erwarte ich einen ValueError.
