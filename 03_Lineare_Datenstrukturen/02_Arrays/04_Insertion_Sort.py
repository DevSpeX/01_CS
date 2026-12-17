# ==========================================
#               INSERTION SORT
# ==========================================

print("--- Insertion Sort ---\n")

"""
Funktionsweise:
- Baue einen sortierten Bereich von links nach rechts auf, ein Element nach dem anderen
- Nimm das nächste unsortierte Element und verschiebe größere Elemente nach rechts, um Platz zu machen
- Füge das Element an seiner korrekten Position im sortierten Bereich ein
- Bester Fall O(n) — wenn bereits sortiert, bleibt jedes Element einfach an seinem Platz
"""

"""
Komplexität
| Fall    | Zeit | Speicher |
|---------|------|----------|
| Best    | O(n) | O(1)     |
| Average | O(n²)| O(1)     |
| Worst   | O(n²)| O(1)     |

Bester Fall (Best Case): Array ist bereits sortiert — jedes Element ist bereits an seinem Platz, keine Verschiebungen nötig
Schlechtester Fall (Worst Case): Array ist umgekehrt sortiert — jedes Element muss den ganzen Weg nach vorne verschoben werden
"""

unsorted_array = [5, 1, 4, 2, 8]
print("original:", unsorted_array)


def insertion_sort(array):

    # Wir starten die Schleife bei Index 1 (dem zweiten Element), nicht bei 0.
    # Warum? Weil ein einzelnes Element (Index 0) für sich allein betrachtet
    # bereits als "sortiert" gilt. Wir fügen also ab dem 2. Element alles links davon ein.
    for i in range(1, len(array)):

        # Das ist das Element, das wir aktuell in die richtige Position bringen wollen.
        # Wir "heben es quasi aus der Liste heraus" und speichern seinen Wert,
        # damit er beim Verschieben (Shiften) anderer Elemente nicht überschrieben wird.
        current = array[i]

        # 'j' ist der Index des Elements direkt links von unserem 'current' Element.
        # Von hier aus wandern wir nach links durch den bereits sortierten Bereich.
        j = i - 1

        # Die while-Schleife macht Platz für unser 'current' Element.
        # Sie läuft so lange, wie ZWEI Bedingungen erfüllt sind:
        # 1. j >= 0: Wir sind noch nicht über den linken Rand der Liste hinausgeschossen.
        # 2. array[j] > current: Das Element links ist GRÖSSER als unser aktuelles Element
        #    (es steht also im Weg und muss nach rechts weichen).
        while j >= 0 and array[j] > current:

            # Kopiere das größere Element um eine Position nach rechts.
            # (Achtung: Dies ist kein Tausch/Swap, sondern ein Überschreiben/Shift!)
            array[j + 1] = array[j]

            # Gehe einen Schritt weiter nach links, um das nächste Element zu prüfen.
            j -= 1

        # Wenn die while-Schleife abbricht, haben wir die richtige Lücke gefunden!
        # Der Index 'j' zeigt nun auf ein Element, das KLEINER ist als 'current'
        # (oder j ist -1, wenn wir ganz vorne angekommen sind).
        # Die korrekte Einfügeposition ist daher exakt EINEN Platz rechts von j (also j + 1).
        array[j + 1] = current

    return array


sorted_array = insertion_sort(unsorted_array.copy())
print("\nsorted:", sorted_array)

"""
unsorted_array = [5, 1, 4, 2, 8]

Durchlauf 1 (Pass 1)
i = 1 | current = 1 | j startet bei 0
Vergleiche current (1) mit arr[j] (5) → 5 ist größer, verschiebe 5 nach rechts. j wird -1.
Stopp, da j < 0 ist.
Füge 1 an Index j + 1 (also -1 + 1 = Index 0) ein.
(Zustand: [1, 5, 4, 2, 8])

Durchlauf 2 (Pass 2)
i = 2 | current = 4 | j startet bei 1
Vergleiche current (4) mit arr[j] (5) → 5 ist größer, verschiebe 5 nach rechts. j wird 0.
Vergleiche current (4) mit arr[j] (1) → 1 ist kleiner, Stopp.
Füge 4 an Index j + 1 (also 0 + 1 = Index 1) ein.
(Zustand: [1, 4, 5, 2, 8])

Durchlauf 3 (Pass 3)
i = 3 | current = 2 | j startet bei 2
Vergleiche current (2) mit arr[j] (5) → 5 ist größer, verschiebe 5 nach rechts. j wird 1.
Vergleiche current (2) mit arr[j] (4) → 4 ist größer, verschiebe 4 nach rechts. j wird 0.
Vergleiche current (2) mit arr[j] (1) → 1 ist kleiner, Stopp.
Füge 2 an Index j + 1 (also 0 + 1 = Index 1) ein.
(Zustand: [1, 2, 4, 5, 8])

Durchlauf 4 (Pass 4)
i = 4 | current = 8 | j startet bei 3
Vergleiche current (8) mit arr[j] (5) → 5 ist kleiner, Stopp.
Füge 8 an Index j + 1 (also 3 + 1 = Index 4) ein (bleibt an ihrer Position).
(Zustand: [1, 2, 4, 5, 8])
"""

"""
| **Algorithmus** | **Best** | **Average** | **Worst** | **Speicher** | **Stabil** | **Stärke**           |
| --------------- | -------- | ----------- | --------- | ------------ | ---------- | -------------------- |
| Bubble          | O(n)     | O(n²)       | O(n²)     | O(1)         | Ja         | Einfach              |
| Selection       | O(n²)    | O(n²)       | O(n²)     | O(1)         | Nein       | Wenigste Swaps       |
| Insertion       | O(n)     | O(n²)       | O(n²)     | O(1)         | Ja         | Fast sortierte Daten |
"""
