# Terminal-Einführung – Befehle aus der Live-Demo (25.11.2026)

# --- Shells ---
zsh                     # zsh starten (Standard-Shell auf macOS)
bash                    # bash starten (Standard-Shell auf vielen Linux-Systemen)

# --- Hilfe finden ---
man ed                  # vollständiges Handbuch; beenden mit q
ls --help               # Kurzhilfe direkt vom Befehl
man ls
man sed
man rm
tldr ed                 # Kurzbeispiele zu einem Befehl (muss installiert sein)
ed                      # ältester Unix-Editor – zeigt, warum es Hilfe braucht; beenden mit q  xD

# --- Navigieren ---
pwd                     # aktuellen Pfad anzeigen ("print working directory")
cd coding/              # in Ordner wechseln (relativer Pfad)
cd                      # ohne Argument: zurück ins Home-Verzeichnis (~)
cd ..                   # eine Ebene nach oben
clear                   # Bildschirm leeren (oder Strg+L; Mac: control+L oder cmd+K)

# --- Ordner und Dateien anlegen ---
mkdir demo              # Ordner anlegen
cd demo/
touch neue_datei.txt    # leere Datei anlegen
touch datei_2.txt datei_3.md datei_3.py   # mehrere Dateien auf einmal
touch .versteckt        # Punkt am Anfang = versteckte Datei

# --- Inhalte anzeigen ---
ls                      # Ordnerinhalt auflisten
ls -l                   # lange Liste: Rechte, Besitzer, Größe, Datum
ls -lh                  # menschenlesbare Größen; wirkt erst zusammen mit -l
ls -a                   # auch versteckte Dateien zeigen
ls ../g-seai-12         # Inhalt eines anderen Ordners (relativer Pfad)
ls /home/stephan/coding/demo/   # dasselbe mit absolutem Pfad
ls temp/
cat neue_datei.txt      # Dateiinhalt ausgeben

# --- Text ausgeben und in Dateien schreiben ---
echo hallo                                  # Text ausgeben
echo "dies sind meherere worte"             # Anführungszeichen halten Wörter zusammen
echo "ein wenig text" > neue_datei.txt      # > überschreibt die Datei
echo "neuer text" > neue_datei.txt          # ... der alte Inhalt ist weg
echo "eine neue zeile" >> neue_datei.txt    # >> hängt an
sed -i '2d' neue_datei.txt                  # Zeile 2 direkt in der Datei löschen

# --- Verschieben, umbenennen, kopieren ---
mkdir temp
mv neue_datei.txt temp/                     # verschieben
mv temp/neue_datei.txt ./                   # zurück in den aktuellen Ordner (.)
mv neue_datei.txt umbenannt.txt             # mv benennt auch um
cp umbenannt.txt temp/kopie-umbenannt.txt   # kopieren (mit neuem Namen)

# --- Löschen (ohne Papierkorb!) ---
rm datei_3.py           # Datei löschen
mkdir leerer-ordner
rmdir leerer-ordner/    # leeren Ordner löschen
rmdir temp/             # Fehler: Ordner ist nicht leer
rm temp                 # Fehler: rm löscht ohne Option keine Ordner
rm -r temp/             # -> Ordner samt Inhalt rekursiv löschen

# --- Editoren im Terminal ---
# Mac: Strg ist hier die control-Taste (⌃), nicht cmd (⌘) – cmd fängt das Terminal-Programm selbst ab.
nano datei_2.txt        # einfacher Editor; Speichern Strg+O, Beenden Strg+X (Mac: control+O, control+X)
micro datei_2.txt       # moderner Editor mit gewohnten Kürzeln (Strg+S, Strg+Q; Mac: control+S, control+Q)
                        # muss installiert werden, z.B. mit brew

# --- Programme installieren mit Homebrew ---
brew search micro       # Paket suchen
brew info micro         # Infos zu einem Paket
brew install cmatrix    # Paket installieren
cmatrix                 # just for fun; beenden mit q
brew uninstall cmatrix  # Paket wieder entfernen
brew info tealdeer      # tldr, schöne, moderne Kurzvariante zu man
tldr mv                 # Kurzbeispiele zu mv

# --- Aus dem Terminal weiterarbeiten ---
code .                  # aktuellen Ordner in VS Code öffnen (. = hier)
                        # code command muss auf dem mac registriert werden ->
                        # https://code.visualstudio.com/docs/setup/mac

# --- Ein Git-Repository holen: bashcrawl, ein Lernspiel fürs Terminal ---
git clone https://gitlab.com/slackermedia/bashcrawl.git   # Repository herunterladen
cd bashcrawl/
ls
cat README.md           # Spielanleitung lesen
