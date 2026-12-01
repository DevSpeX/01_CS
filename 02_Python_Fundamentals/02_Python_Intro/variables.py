print("Variablen")


# Expression / Ausdruck: liefert einen Wert (hier 10) -> kann man z.B. in ein print() setzen.
# Allein in einer Zeile passiert damit nichts, der Wert wird nirgends gespeichert.
5 + 5

# Hier wird der Ausdruck 5 + 5 erst ausgewertet, dann das Ergebnis ausgegeben
print(5 + 5)


# Zuweisung: der Wert rechts vom = wird unter dem Namen links gespeichert.
test_var = 12
# Statement / Anweisung: eine Zeile, die etwas tut (hier: Variable initialisieren und Wert darin speichern), aber selbst keinen Wert liefert
my_variable = 42  # snake_case: Konvention in Python (klein, Wörter mit _ getrennt)
# Neue Zuweisung überschreibt den alten Wert
my_variable = 43
# Eine Variable kann sogar einen Wert mit anderem Datentyp bekommen (int -> str)
my_variable = "Hello"

my_Variable = 999  # Groß/Kleinschreibung beachten | case sensitive -> das ist eine _andere_ Variable als my_variable


# float = Kommazahl, mit Punkt statt Komma geschrieben
my_float = 4.2

# type() verrät den Datentyp eines Werts
print(type(my_float))
print(my_float)
print(
    "Type von my_variable", type(my_variable)
)  # str, weil zuletzt "Hello" zugewiesen wurde
print("Type von test_var", type(test_var))  # int = ganze Zahl

# print(my_variable)


# Fehler: Eine Zuweisung ist ein Statement, kein Ausdruck -> kann nicht in print() stehen
# print(my_variable=42)


# Erlaubt, aber camelCase ist in Python unüblich
myVariable = 42
# Erlaubt: Namen dürfen mit _ beginnen
_var = 13

# sep = Trennzeichen zwischen den Werten, end = was am Ende statt des Zeilenumbruchs kommt
print(my_variable, _var, my_float, sep="---", end="<--\n")


# Fehler: Reservierte Schlüsselwörter (if, for, while, ...) sind als Namen verboten
# if = 52

# Fehler: Namen dürfen nicht mit einer Ziffer beginnen
# 2variable = 3


# Das ist ein Zeilenkommentar und beginnt mit #
"""
Das ist
ein
Kommentar über
mehrere Zeilen.
"""


# Aussagekräftige Namen: man sieht sofort, was gespeichert ist
user_password = "passw0rd"


# Im Laufe der Ausführung des Programmes kann der Wert einer Variable überschrieben werden
# Es wird nur im Arbeitspeicher hinterlegt und ist nicht mehr abrufbar, nachdem das Programm beendet wurde.
user_password = "!dfghegtrnwljjhofgihfg"


# Variablennamen sollten den Inhalt klar bezeichnen
greeting = "Hello World"

current_temperature = -2.4
