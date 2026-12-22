print("\n--- Radix Sort ---\n")

"""
Funktionsweise:
- Sortiere Ziffer für Ziffer, von der niedrigstwertigen (Einer) zur höchstwertigen (Hunderter) -> LSD
- Verwendet bei jedem Zifferndurchlauf einen stabilen Counting Sort
- Nach allen Durchläufen ist das Array vollständig sortiert
- Funktioniert (in dieser Standardimplementierung) nur mit nicht-negativen Ganzzahlen
- Keine Elementvergleiche, verwendet die Ziffernposition als Eimer-Index (Bucket-Index)
"""

"""
Komplexität
| Fall    | Zeit           | Zusatzspeicher |
|---------|----------------|----------------|
| Best    | O(d * (n + k)) | O(n + k)       |
| Average | O(d * (n + k)) | O(n + k)       |
| Worst   | O(d * (n + k)) | O(n + k)       |

n = Anzahl der Elemente, d = Anzahl der Ziffern im Maximalwert, k = Basis (10)

Alle Fälle sind identisch: Verarbeitet immer jede Ziffer jedes Elements.
Am besten, wenn d klein ist z. B. beim Sortieren von Telefonnummern (alle gleich lang) oder Postleitzahlen.
Am schlechtesten, wenn d im Verhältnis zu n groß ist z. B. beim Sortieren von 5 Zahlen, von denen eine 20 Ziffern hat.
"""

def counting_sort_by_digit(arr, exp):
    n = len(arr)

    # ── Setup: Ausgabearray & 10 Ziffern-Buckets ──────────────────────────
    # output = [0, 0, 0, 0, 0, 0, 0, 0]   (Länge n = 8)
    # count  = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]  (Indizes 0..9)
    output = [0] * n

    count = [0] * 10

    # ── Schritt 1: Strichliste für die isolierte Ziffer ────────────────────
    # Beispiel (Pass 1, exp = 1, arr = [170, 45, 75, 90, 802, 24, 2, 66]):
    #   170 -> 0   45 -> 5   75 -> 5   90 -> 0
    #   802 -> 2   24 -> 4    2 -> 2   66 -> 6
    #
    # Ziffer:  0  1  2  3  4  5  6  7  8  9
    # count:  [2, 0, 2, 0, 1, 2, 1, 0, 0, 0]
    for num in arr:
        index = (num // exp) % 10
        count[index] += 1

    # ── Schritt 2: Kumulative Summe (Endpositionen) ────────────────────────
    # Addiert die Zählungen von links nach rechts:
    #
    # Ziffer:  0  1  2  3  4  5  6  7  8  9
    # count:  [2, 2, 4, 4, 5, 7, 8, 8, 8, 8]
    #          ▲     ▲     ▲  ▲     ▲
    #          │     │     │  │     └─ 5..6 landen bei Index 5, 6
    #          │     │     │  └─ 4 landet bei Index 4
    #          │     │     └─ (keine 3)
    #          │     └─ 2er landen bei Index 2, 3
    #          └─ 0er landen bei Index 0, 1
    for i in range(1, 10):
        count[i] += count[i - 1]

    # ── Schritt 3: output rückwärts füllen (STABILITÄT!) ────────────────────
    # Wir laufen von rechts nach links durch arr, damit gleiche Ziffern
    # ihre alte Reihenfolge behalten (z. B. 170 vor 90, 45 vor 75):
    #
    #   i=7 (66): digit=6 -> count[6]=7 -> output[7] = 66
    #   i=6 (2):  digit=2 -> count[2]=3 -> output[3] = 2
    #   i=5 (24): digit=4 -> count[4]=4 -> output[4] = 24
    #   i=4 (802):digit=2 -> count[2]=2 -> output[2] = 802
    #   i=3 (90): digit=0 -> count[0]=1 -> output[1] = 90
    #   i=2 (75): digit=5 -> count[5]=6 -> output[6] = 75
    #   i=1 (45): digit=5 -> count[5]=5 -> output[5] = 45
    #   i=0 (170):digit=0 -> count[0]=0 -> output[0] = 170
    #
    # output: [170, 90, 802, 2, 24, 45, 75, 66]
    for i in range(n - 1, -1, -1):
        index = (arr[i] // exp) % 10

        count[index] -= 1

        output[count[index]] = arr[i]

    return output

def radix_sort(arr):
    if not arr:
        return []

    # ── Schritt 1: Max-Wert & Start-Exponent ───────────────────────────────
    # arr = [170, 45, 75, 90, 802, 24, 2, 66]

    # max_val = 802 (3 Stellen  ──►  maximal 3 Durchläufe: exp = 1, 10, 100)
    # exp = 1 (Einerstelle)
    max_val = max(arr)
    exp = 1

    result = arr.copy()

    # ── Schritt 2: Schleife über alle Ziffernstellen (LSD -> MSD) ──────────
    # Start:   [170,  45,  75,  90, 802,  24,   2,  66]
    # 
    # exp=1:   [170,  90, 802,   2,  24,  45,  75,  66]  (Einer)
    #           ▲    ▲    ▲    ▲    ▲    ▲    ▲    ▲
    # exp=10:  [802,   2,  24,  45,  66, 170,  75,  90]  (Zehner)
    #            ▲    ▲    ▲    ▲    ▲    ▲    ▲    ▲
    # exp=100: [  2,  24,  45,  66,  75,  90, 170, 802]  (Hunderter)
    #
    # Stopp bei exp=1000: 802 // 1000 == 0

    # Die Schleife läuft so lange, wie die größte Zahl noch Ziffern hat.
    # Beispiel bei max_val = 802:
    # 1. Runde: 802 // 1 = 802 (Größer 0? Ja! -> Einer sortieren)
    # 2. Runde: 802 // 10 = 80 (Größer 0? Ja! -> Zehner sortieren)
    # 3. Runde: 802 // 100 = 8 (Größer 0? Ja! -> Hunderter sortieren)
    # 4. Runde: 802 // 1000 = 0 (Größer 0? Nein! -> Stopp, Liste ist fertig!)
    while max_val // exp > 0:
        result = counting_sort_by_digit(result, exp)

        exp *= 10

    return result

numbers = [170, 45, 75, 90, 802, 24, 2, 66]
print("numbers:", radix_sort(numbers))