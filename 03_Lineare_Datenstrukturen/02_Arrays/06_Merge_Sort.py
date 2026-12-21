print("--- Merge Sort ---\n")

"""
Funktionsweise:

- Teile das Array immer wieder in zwei Hälften.
- Sortiere beide Hälften rekursiv.
- Füge die beiden bereits sortierten Hälften mit merge() zusammen.
- Der Basisfall ist erreicht, wenn das Array 0 oder 1 Element enthält.
- Merge Sort teilt immer ungefähr in der Mitte.
  Dadurch entsteht unabhängig von der Eingabe eine Laufzeit von O(n log n).
"""

"""
Komplexität

| Fall    | Zeit       | Speicher |
| ------- | ---------- | -------- |
| Best    | O(n log n) | O(n)     |
| Average | O(n log n) | O(n)     |
| Worst   | O(n log n) | O(n)     |

Bester Fall (Best Case):
Auch wenn das Array bereits sortiert ist, muss Merge Sort die Daten
weiterhin teilen und anschließend zusammenführen.
→ O(n log n)

Durchschnittlicher Fall (Average Case):
Das Array wird immer in Hälften geteilt und anschließend zusammengeführt.
→ O(n log n)

Schlechtester Fall (Worst Case):
Auch bei einer ungünstigen Eingabereihenfolge bleibt die Aufteilung
ausgeglichen.
Deshalb gibt es keinen O(n²)-Worst-Case wie bei Quick Sort.
→ O(n log n)

Speicher:
Beim Merging werden zusätzliche Listen erstellt.
Daher benötigt diese Implementierung O(n) zusätzlichen Speicher auf dem Heap.

Zusätzlich benötigt die Rekursion O(log n) Stack-Speicher.
Der dominante zusätzliche Speicherbedarf bleibt jedoch O(n).
"""

unsorted_array = [38, 27, 43, 3, 9, 82, 10]

print("original:", unsorted_array)

def merge(left, right):
    """
    Führt zwei Teil-Listen (left und right) zu einer einzigen, 
    vollständig sortierten Liste zusammen. Das ist der "Reißverschluss".
    """
    result = []

    # Wir verwenden zwei "Zeiger" (Pointer) i und j.
    # i merkt sich unsere aktuelle Position in der linken Liste,
    # j merkt sich die Position in der rechten Liste.
    # Wir starten bei beiden Listen ganz vorne (Index 0).
    i = 0
    j = 0

    # Solange wir in BEIDEN Listen noch Elemente haben, die wir vergleichen können:
    while i < len(left) and j < len(right):

        # Wir vergleichen die aktuell vordersten (noch nicht in 'result' eingefügten) Elemente.
        # Das <= (kleiner gleich) ist hier extrem wichtig für die STABILITÄT!
        # Es garantiert, dass bei gleichen Werten das Element aus der linken Liste
        # zuerst eingefügt wird. Die ursprüngliche Reihenfolge bleibt also erhalten.
        if left[i] <= right[j]:
            result.append(left[i])  # Das linke Element ist kleiner (oder gleich), ab ins Ergebnis
            i += 1                  # Zeiger der linken Liste einen Schritt weiter schieben
        else:
            result.append(right[j]) # Das rechte Element ist kleiner, ab ins Ergebnis
            j += 1                  # Zeiger der rechten Liste einen Schritt weiter schieben

    # Wenn die while-Schleife endet, bedeutet das: Eine der beiden Listen ist
    # komplett leergeräumt. In der ANDEREN Liste sind aber vielleicht noch Elemente übrig.
    # Da diese Liste in sich bereits sortiert ist und alle darin verbliebenen Elemente
    # garantiert größer sind als alles im 'result', können wir den Rest einfach als
    # großen Block hinten anhängen.
    # (Wenn eine Liste bereits abgearbeitet ist, ist der Bereich z.B. left[i:]
    # einfach leer, und Python ignoriert es elegant).
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(array):
    """
    Teilt das Array rekursiv in immer kleinere Hälften, bis nur noch Einzelelemente
    übrig sind, und fügt sie dann sortiert wieder zusammen.
    """

    # Basisfall (Base Case) der Rekursion:
    # Wenn das Array so weit aufgeteilt wurde, dass es nur noch aus einem (oder 0)
    # Elementen besteht, stoppen wir. Ein einzelnes Element ist von Natur aus sortiert!
    if len(array) <= 1:
        return array

    # Finde die genaue Mitte des Arrays.
    # Der // Operator erzwingt eine Ganzzahldivision (Integer Division), da Listen-Indizes
    # keine Kommazahlen sein dürfen (Beispiel: 7 // 2 = 3).
    mid = len(array) // 2

    # 'Divide' (Teile):
    # Wir zerschneiden das Array mental in zwei Hälften und rufen merge_sort()
    # für jede Hälfte erneut auf. Das passiert immer und immer wieder (Rekursion),
    # bis wir beim Basisfall (1 Element pro Array) ankommen.
    left = merge_sort(array[:mid])
    right = merge_sort(array[mid:])

    # 'Conquer' (Sortieren / Zusammenfügen):
    # Auf dem Weg zurück haben wir nun zwei Hälften (left und right),
    # die in sich aufgeräumt und sortiert sind.
    # Jetzt rufen wir unsere Hilfsfunktion 'merge' auf, um diese beiden
    # Hälften wie einen Reißverschluss zu einer großen sortierten Liste zu verknüpfen.
    return merge(left, right)

sorted_array = merge_sort(unsorted_array)

print("\nsorted:", sorted_array)

# Merge Sort Schritt für Schritt

# Ausgangsarray:

# [38, 27, 43, 3, 9, 82, 10]

# Zuerst wird das Array immer weiter geteilt.

# Aufteilung 1

# [38, 27, 43]       [3, 9, 82, 10]

# Aufteilung 2

# [38] [27, 43]       [3, 9] [82, 10]

# Aufteilung 3

# [38] [27] [43]      [3] [9] [82] [10]

# Jetzt bestehen alle Teilarrays nur noch aus einem Element.

# Ein einzelnes Element ist automatisch sortiert.

# Nun beginnt das Merging.

# Merge 1

# [27] + [43]

# 27 < 43

# → [27, 43]

# Merge 2

# [38] + [27, 43]

# 38 > 27 → 27
# 38 < 43 → 38
# Rest → 43

# → [27, 38, 43]

# Auf der rechten Seite:

# Merge 3

# [3] + [9]

# → [3, 9]

# Merge 4

# [82] + [10]

# 82 > 10 → 10
# Rest → 82

# → [10, 82]

# Letztes Merge

# Jetzt werden die beiden sortierten Hälften zusammengeführt:

# [27, 38, 43] + [3, 9, 10, 82]

# Vergleiche jeweils die ersten noch nicht verwendeten Elemente:

# 27 vs 3   → 3
# 27 vs 9   → 9
# 27 vs 10  → 10
# 27 vs 82  → 27
# 38 vs 82  → 38
# 43 vs 82  → 43
# Rest      → 82

# Endergebnis:

# [3, 9, 10, 27, 38, 43, 82]
# Merksatz für Merge Sort

# Teilen → rekursiv sortieren → sortierte Hälften zusammenführen.