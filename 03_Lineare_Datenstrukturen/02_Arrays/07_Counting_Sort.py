print("--- Counting Sort ---\n")

"""
Funktionsweise:
- Zähle, wie oft jeder Wert vorkommt (keine Element-zu-Element-Vergleiche nötig)
- Rekonstruiere das sortierte Array direkt aus den Zählungen
- Funktioniert dank min_val-Offset mit nicht-negativen UND negativen Ganzzahlen (Integers)
- Zwei Versionen: einfach (nicht stabil) und stabil (erforderlich für Radix Sort)
"""

"""
Komplexität (Stabile Version)
| Fall    | Zeit     | Speicher       |
|---------|----------|----------------|
| Best    | O(n + k) | O(n + k)       |
| Average | O(n + k) | O(n + k)       |
| Worst   | O(n + k) | O(n + k)       |
(Einfache Version: O(k) Zusatzspeicher für count, bzw. O(n + k) inkl. Rückgabe-Liste; nicht stabil)

n = Anzahl der Elemente, k = Wertebereich (max - min + 1)

Alle Fälle sind identisch: Zählt immer jedes Element und durchläuft den gesamten Bereich.
Am besten, wenn k im Verhältnis zu n klein ist z. B. beim Sortieren von 10.000 Prüfungsergebnissen mit einem Bereich von 0-100.
Am schlechtesten, wenn k im Verhältnis zu n groß ist z. B. erstellt [1, 2, 1000000] ein Count-Array mit einer Million Plätzen für nur 3 Werte.
"""

def counting_sort(arr):
    # Hinweis: Diese einfache Variante rekonstruiert direkt die Zahlenwerte.
    # Sie ist ideal für reine Zahlen, aber NICHT stabil (die stabile Variante
    # mit kumulativer Summe findest du unten in der Schnellreferenz).

    # Sicherheitsabfrage (Guard Clause):
    # Wenn die Liste komplett leer ist, können wir sie direkt zurückgeben.
    if not arr:
        return []

    # ── Schritt 1: Bereich ermitteln ────────────────────────────────────────
    # Beispiel-Eingabe: arr = [4, 2, 2, 8, 3, 3, 1]
    #
    #   [ 4,  2,  2,  8,  3,  3,  1 ]
    #                             ▲
    #                      min_val = 1
    #                 ▲
    #            max_val = 8

    # Schritt 1: Bereich ermitteln
    # Wir suchen die kleinste und größte Zahl.
    # Das min_val ist unser "Anker". Es rettet uns in zwei Situationen:
    # 1. Bei negativen Zahlen (wir können keine Zahl auf Index -5 ablegen).
    # 2. Bei großen Zahlen (bei [1000, 1001] brauchen wir kein Array mit 1002 Plätzen,
    #    sondern nur eins mit 2 Plätzen).
    min_val = min(arr)
    max_val = max(arr)

    # ── Schritt 2: Zähl-Array (Count Array) anlegen ───────────────────────
    # Größe: max_val - min_val + 1 = 8 - 1 + 1 = 8
    #
    # Index (i):   0    1    2    3    4    5    6    7
    # Wert (i+1):  1    2    3    4    5    6    7    8
    # count:     [ 0,   0,   0,   0,   0,   0,   0,   0 ]

    # Schritt 2: Das Zähl-Array (Count Array) vorbereiten
    # Wir berechnen die nötige Größe. Das '+ 1' ist wichtig, da der Bereich
    # inklusiv ist (von 3 bis 5 sind es z.B. 3 Zahlen: 3, 4 und 5).
    # Wir erstellen eine Liste voller Nullen.
    count = [0] * (max_val - min_val + 1)

    # ── Schritt 3: Zählen (Offset-Trick) ───────────────────────────────────
    # Formel: idx = num - min_val  (hier: num - 1)
    #
    # Nach arr = [4, 2, 2, 8, 3, 3, 1]:
    #   num=4 -> idx=3 -> count[3]=1
    #   num=2 -> idx=1 -> count[1]=1, dann 2
    #   num=8 -> idx=7 -> count[7]=1
    #   num=3 -> idx=2 -> count[2]=1, dann 2
    #   num=1 -> idx=0 -> count[0]=1
    #
    # Index (i):   0    1    2    3    4    5    6    7
    # Wert (i+1):  1    2    3    4    5    6    7    8
    # count:     [ 1,   2,   2,   1,   0,   0,   0,   1 ]

    # Schritt 3: Das Zählen (Die Strichliste)
    for num in arr:
        # DER OFFSET-TRICK:
        # Wir ziehen min_val ab, um den Wert auf einen 0-basierten Index zu "verschieben".
        # Beispiel: min_val ist 10. Die aktuelle Zahl (num) ist 12.
        # Rechnung: 12 - 10 = 2. Die Zahl 12 bekommt also den Index 2.
        # Genau an diesem berechneten Index erhöhen wir den Zähler um 1.
        count[num - min_val] += 1

    result = []

    # ── Schritt 4: Rekonstruieren ──────────────────────────────────────────
    # Formel: wert = i + min_val, dann result.extend([wert] * freq)
    #
    # i=0 (wert=1, freq=1) -> result = [1]
    # i=1 (wert=2, freq=2) -> result = [1, 2, 2]
    # i=2 (wert=3, freq=2) -> result = [1, 2, 2, 3, 3]
    # i=3 (wert=4, freq=1) -> result = [1, 2, 2, 3, 3, 4]
    # i=4..6 (freq=0)      -> unverändert
    # i=7 (wert=8, freq=1) -> result = [1, 2, 2, 3, 3, 4, 8]

    # Schritt 4: Das sortierte Array rekonstruieren
    # 'enumerate' durchläuft das Count-Array und gibt uns in jedem Schritt zwei Werte:
    # 'i' = Der aktuelle Index (also unsere verschobene Originalzahl).
    # 'freq' = Die Häufigkeit (wie oft diese Zahl im Original-Array vorkam).
    for i, freq in enumerate(count):

        # OFFSET RÜCKGÄNGIG MACHEN:
        # Wir rechnen 'i + min_val', um aus dem Listen-Index wieder die echte Zahl zu machen.
        # Die Schreibweise [Zahl] * freq erstellt eine Liste, in der die Zahl freq-mal steht.
        # Beispiel: Wenn die 12 drei Mal vorkam, erzeugt das [12, 12, 12].
        # Mit .extend() kleben wir diese Elemente hinten an unser 'result' dran.
        # (Ist freq = 0, fügt Python einfach nichts hinzu).
        result.extend([i + min_val] * freq)

    # Rückgabe: [1, 2, 2, 3, 3, 4, 8]
    return result

numbers = [4, 2, 2, 8, 3, 3, 1]
print("numbers:", counting_sort(numbers))