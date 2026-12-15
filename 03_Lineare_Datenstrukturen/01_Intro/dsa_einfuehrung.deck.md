---
theme: catppuccin-mocha
---
# Datenstrukturen & Algorithmen

Eine Einführung: Warum DSA, und was ist Big O?

---


## Warum DSA?

---

## Ein Buch finden

- **A:** 10.000 Bücher auf einem Haufen
- **B:** 10.000 Bücher alphabetisch im Regal


---

> Bei 10 Elementen ist es egal. Bei 10 Millionen entscheidet es alles.


---

## Datenstrukturen

---

## Was ist eine Datenstruktur?

Eine Art, Daten **zu ordnen**.

Wir kennen schon  `list` · `tuple` · `dict` · `set`


---

## Linear vs. nicht-linear

| | Alltag | Beispiele |
|---|---|---|
| **Linear** | Warteschlange, Tellerstapel | Array, Stack, Queue |
| **Nicht-linear** | Stammbaum, U-Bahn-Netz | Tree, Graph |


---

## Kontakte als Liste

```python
kontakte_liste = [
    ("Anna", "0151-111"),
    ("Ben", "0151-222"),
    ("Carla", "0151-333"),
]

for name, nummer in kontakte_liste:
    if name == "Carla":
        print("Liste:", nummer)
        break
```



---

## Kontakte als Dictionary

```python
kontakte_dict = {
    "Anna": "0151-111",
    "Ben": "0151-222",
    "Carla": "0151-333",
}

print("Dict: ", kontakte_dict["Carla"])
```



---

## Algorithmen

---

## Was ist ein Algorithmus?

```mermaid
graph LR
    A[Input] --> B[Schritt 1] --> C[Schritt 2] --> D[Schritt 3] --> E[Output]
```



---

## Linear Search

```python
def linear_search(werte, gesucht):
    for index in range(len(werte)):
        if werte[index] == gesucht:
            return index
    return -1


einkaufsliste = ["Milch", "Brot", "Eier", "Käse"]
print(linear_search(einkaufsliste, "Eier"))
print(linear_search(einkaufsliste, "Butter"))
```



---

## Liste vs. Set: Wer ist auf der Party?

```python
import time

gaeste_liste = [f"Gast {i}" for i in range(1_000_000)]
gaeste_set = set(gaeste_liste)
gesucht = "Gast 999999"

start = time.perf_counter()
gesucht in gaeste_liste
dauer_liste = time.perf_counter() - start

start = time.perf_counter()
gesucht in gaeste_set
dauer_set = time.perf_counter() - start

print(f"list: {dauer_liste * 1000:.3f} ms")
print(f"set:  {dauer_set * 1000:.3f} ms")
```



---

## Ergebnis

- `list`: ca. **10 ms**
- `set`: ca. **0,002 ms**



---

## Big O Notation

---

> Wie stark wächst der Aufwand, wenn die Eingabe größer wird?



---

## Zeit und Speicher

- **Time Complexity:** Wie viele Schritte?
- **Space Complexity:** Wie viel Speicher?



---

## Die wichtigsten Komplexitäten

| Big O | Alltag |
|---|---|
| $O(1)$ | Buch auf Seite 42 aufschlagen |
| $O(\log n)$ | Zahlenraten mit „höher/tiefer“ |
| $O(n)$ | Jede Jackentasche nach dem Schlüssel absuchen |
| $O(n^2)$ | Jeder Gast gibt jedem die Hand |
| $O(2^n)$ | Alle Codes eines Zahlenschlosses probieren |



---

## $O(1)$ — Constant Time

```python
def erstes_element(werte):
    return werte[0]


print(erstes_element([7, 3, 9]))
print(erstes_element(list(range(3_000_000))))
```



---

## $O(n)$ — Linear Time

```python
def summe(werte):
    ergebnis = 0
    schritte = 0
    for wert in werte:
        ergebnis += wert
        schritte += 1
    return ergebnis, schritte


for n in [10, 100, 1000]:
    _, schritte = summe(list(range(n)))
    print(f"n = {n:>5} -> {schritte:>5} Schritte")
```



---

## $O(n^2)$ — Quadratic Time

```python
def haendeschuetteln(gaeste):
    schritte = 0
    for gast in gaeste:
        for anderer in gaeste:
            if gast != anderer:
                schritte += 1
    return schritte


for n in [10, 100, 1000]:
    print(f"n = {n:>5} -> {haendeschuetteln(range(n)):>7} Schritte")
```



---

## Ergebnis

| Gäste | Schritte |
|---|---|
| 10 | 90 |
| 100 | 9.900 |
| 1.000 | 999.000 |

**10× Gäste → 100× Schritte**



---

## $O(log n)$ — Zahlenraten

```python
def zahl_raten(n, geheimzahl):
    unten, oben = 1, n
    versuche = 0
    while True:
        versuche += 1
        # immer die Mitte raten
        tipp = (unten + oben) // 2
        if tipp == geheimzahl:
            return versuche
        elif tipp < geheimzahl:
            unten = tipp + 1
        else:
            oben = tipp - 1
```



---

## Ergebnis

| Zahlen | Versuche |
|---|---|
| 100 | 6 |
| 1.000 | 9 |
| 1 Million | 19 |
| 1 Milliarde | 29 |



---

## Wie schnell wächst das?

| n | $O(\log n)$ | $O(n)$ | $O(n^2)$ |
|---|---|---|---|
| 10 | 4 | 10 | 100 |
| 1.000 | 10 | 1.000 | 1.000.000 |
| 1 Mio. | 20 | 1 Mio. | 1 Billion |


---
## Vereinfachen
---

## Größte Zahl: langsam

```python
def groesste_zahl_langsam(zahlen):
    schritte = 0
    for kandidat in zahlen:
        ist_groesste = True
        for andere in zahlen:
            schritte += 1
            if andere > kandidat:
                ist_groesste = False
                break
        if ist_groesste:
            return kandidat, schritte
```



---

## Größte Zahl: schnell

```python
def groesste_zahl_schnell(zahlen):
    schritte = 0
    bisher_groesste = zahlen[0]
    for zahl in zahlen:
        schritte += 1
        if zahl > bisher_groesste:
            bisher_groesste = zahl
    return bisher_groesste, schritte
```



---

## Ergebnis bei 1.000 Zahlen

| | Schritte | Big O |
|---|---|---|
| langsam | 501.499 | $O(n^2)$ |
| schnell | 1.000 | $O(n)$ |



Gemessen mit `list(range(1000))`. Die größte Zahl steht ganz hinten, das ist der ungünstigste Fall für die langsame Variante.

Beide Varianten haben Space Complexity $O(1)$, denn sie brauchen nur ein paar Variablen.

---
---

## Vereinfachen

- $n^2 + 3n + 2$ → $O(n^2)$
- $5n$ → $O(n)$



Zwei Regeln:

1. Nur der am schnellsten wachsende Term zählt.
2. Konstante Faktoren fallen weg.


Big O interessiert sich nur dafür, was bei sehr großen `n` passiert. Wenn ein Algorithmus aus mehreren Teilen besteht, bestimmt der langsamste Teil das Ergebnis.

---

## Warum darf man das?

| n | $\frac{n^2 + 3n + 2}{n^2}$ |
|---|---|
| 10 | 1,32 |
| 100 | 1,03 |
| 1.000 | 1,003 |
| 1 Mio. | 1,000003 |


Wir vergleichen den genauen Wert mit $n^2$ allein. Je größer `n` wird, desto näher rückt das Verhältnis an 1. Die Terme $3n$ und $2$ spielen am Ende keine Rolle mehr.

In der Mathematik nennt man das **asymptotisches Verhalten**: Uns interessiert nur, was passiert, wenn `n` gegen unendlich geht.


## Quiz (1/2)

```python
# a)
def letztes_element(werte):
    return werte[-1]

# b)
def zaehle_gerade(werte):
    anzahl = 0
    for wert in werte:
        if wert % 2 == 0:
            anzahl += 1
    return anzahl
```


---

## Quiz (2/2)

```python
# c)
def hat_duplikat(werte):
    for i in range(len(werte)):
        for j in range(i + 1, len(werte)):
            if werte[i] == werte[j]:
                return True
    return False

# d)
def drei_schleifen(werte):
    for wert in werte:
        print(wert)
    for wert in werte:
        print(wert * 2)
    for wert in werte:
        print(wert * 3)
```



---

## Lösung

- **a)** $O(1)$
- **b)** $O(n)$
- **c)** $O(n^2)$
- **d)** $O(n)$

---

## Zusammenfassung

- **Datenstruktur:** wie Daten geordnet sind
- **Algorithmus:** Schritt-für-Schritt-Anleitung
- **Big O:** wie der Aufwand wächst

$O(1) < O(\log n) < O(n) < O(n \log n) < O(n^2) < O(2^n)$


