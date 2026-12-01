# Jupyter Notebooks in VS Code

Mit dieser Anleitung richtest du deinen Computer so ein, dass du `.ipynb`-Notebook-Dateien in VS Code öffnen und ausführen kannst.

Du brauchst drei Dinge:

- **Python**, auf deinem Computer installiert.
- **VS Code** mit zwei Erweiterungen: _Python_ und _Jupyter_.
- Ein kleines Python-Paket namens **`ipykernel`**. Es sorgt dafür, dass VS Code den Code in deinen Notebook-Zellen ausführen kann.

Du installierst `ipykernel` in eine **virtuelle Umgebung**. Das ist ein Ordner (wir nennen ihn `.venv`) in deinem Kursordner, der die Python-Pakete für diesen Kurs enthält. So bleiben die Kurspakete vom Rest deines Computers getrennt, und die Installation eines Pakets kann nichts anderes kaputt machen.

---

## Schritt 1: Python-Installation prüfen

### macOS

Öffne die App **Terminal** und führe aus:

```bash
python3 --version
```

### Windows

Führe in der **PowerShell** aus:

```powershell
py --version
```

Du solltest etwas wie `Python 3.13.1` sehen. Jede Version ab 3.10 ist in Ordnung.

---

## Schritt 2: VS Code und die Erweiterungen installieren

1. Öffne VS Code und klicke in der linken Seitenleiste auf das Symbol **Extensions** (vier kleine Quadrate) oder drücke Cmd+Shift+X (Mac) / Strg+Shift+X (Windows).
2. Suche und installiere diese zwei Erweiterungen. Achte darauf, dass der Herausgeber **Microsoft** ist:
   - **Python** (`ms-python.python`)
   - **Jupyter** (`ms-toolsai.jupyter`)

---

## Schritt 3: Den Kursordner öffnen

Lege einen Ordner für den Kurs an, zum Beispiel `~/coding/wbs/02_python`.

Wähle in VS Code **File → Open Folder…** und öffne diesen Ordner. Öffne immer den **Ordner**, nicht eine einzelne Datei. VS Code merkt sich deine Einstellungen und deine virtuelle Umgebung pro Ordner.

---

## Schritt 4: Die virtuelle Umgebung anlegen und `ipykernel` installieren

Öffne das Terminal in VS Code über **Terminal → New Terminal**. Es erscheint unten und startet in deinem Kursordner.

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install ipykernel
```

### Windows

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install ipykernel
```

Wenn die zweite Zeile mit einer roten Fehlermeldung wie _"running scripts is disabled on this system"_ abbricht, führe einmalig diesen Befehl aus und wiederhole danach die zweite Zeile:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Was diese Zeilen tun (beide Systeme)

1. Die erste Zeile legt die virtuelle Umgebung an, einen neuen Ordner namens `.venv` in deinem Kursordner.
2. Die zweite Zeile **aktiviert** sie. Deine Eingabezeile im Terminal beginnt jetzt mit `(.venv)`. Solange das dort steht, verwenden `python` und `pip` die Kursumgebung.
3. Die dritte Zeile installiert `ipykernel` in diese Umgebung.

> **Lieber klicken?** Statt die Befehle einzutippen, drücke Cmd+Shift+P (Mac) / Strg+Shift+P (Windows), führe **Python: Create Environment** aus und wähle **Venv** und deine Python-Version. VS Code legt `.venv` dann für dich an. Die Installation von `ipykernel` bietet dir VS Code später in Schritt 5 an.

---

## Schritt 5: Den Kernel auswählen und die Zelle ausführen

Lege eine neue Datei an und gib ihr einen Namen, der auf `.ipynb` endet, zum Beispiel `hello.ipynb`. VS Code öffnet sie als Notebook mit einer leeren Zelle. Schreib in die Zelle:

```python
print("Hello, notebook!")
```

Der **Kernel** ist das Python, das dein Notebook ausführt. Du musst VS Code sagen, dass es das Python aus `.venv` verwenden soll.

1. Klicke oben rechts im Notebook auf **Select Kernel**.
2. Wähle **Python Environments…**.
3. Wähle den Eintrag, in dem **`.venv`** vorkommt. Er ist meist als _Recommended_ markiert.

Klicke jetzt in die Zelle und drücke **Shift+Enter**. Unter der Zelle erscheint die Ausgabe `Hello, notebook!`.

Falls VS Code fragt, ob `ipykernel` installiert werden soll, klicke auf **Install**. Das passiert, wenn du den letzten Befehl aus Schritt 4 ausgelassen hast, und es ist völlig in Ordnung, VS Code das erledigen zu lassen.

Fertig. 🎉

---

## Im Alltag

- **Neue Notebooks** im selben Ordner: Datei anlegen und ausführen. VS Code merkt sich den Kernel, deshalb brauchst du Schritt 5 meist nicht noch einmal. Falls doch gefragt wird, wähle wieder `.venv`.
- **Pakete installieren**, zum Beispiel `pandas`: Öffne das Terminal in VS Code, prüfe, dass die Eingabezeile mit `(.venv)` beginnt, und führe `python -m pip install pandas` aus. Steht dort kein `(.venv)`, führe zuerst die Aktivierungszeile aus Schritt 4 aus.
- **Neu starten**, wenn etwas hängt: Klicke oben in der Notebook-Werkzeugleiste auf **Restart**. Dein Code bleibt erhalten, nur die Variablen werden gelöscht.

---

## Fehlerbehebung

**`ModuleNotFoundError: No module named 'pandas'` (oder ein anderes Paket), obwohl du es installiert hast.**
Das Paket ist in einem anderen Python gelandet als dem, das dein Notebook verwendet. Prüfe, dass oben rechts als Kernel `.venv` angezeigt wird. Installiere das Paket dann noch einmal in einem Terminal, dessen Eingabezeile mit `(.venv)` beginnt.

**`.venv` taucht in der Kernel-Liste nicht auf.**
Drücke Cmd+Shift+P / Strg+Shift+P und führe **Developer: Reload Window** aus. Versuche danach Schritt 5 noch einmal. Prüfe außerdem, dass du den Kurs**ordner** geöffnet hast (Schritt 3) und nicht nur die einzelne Datei.

**Windows: `python` öffnet den Microsoft Store oder wird nicht gefunden.**
Verwende zum Anlegen der Umgebung `py` statt `python` (Schritt 4). Innerhalb einer aktivierten Umgebung funktioniert `python`.

**macOS: `error: externally-managed-environment` bei `pip install`.**
Du installierst außerhalb der virtuellen Umgebung. Aktiviere sie zuerst mit `source .venv/bin/activate` und führe den Installationsbefehl dann noch einmal aus.
