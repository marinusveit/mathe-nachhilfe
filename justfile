python := "uv run --no-project --with-requirements aufgaben/pruefung/requirements.txt python"

# Alle Aufgaben, Lösungen und Probeprüfungen nachrechnen (vier Prozesse, mehr belastet den Rechner)
verify *args:
    {{python}} -m pytest -q -n 4 --dist worksteal aufgaben/pruefung {{args}}

# Druckfassungen nach dist/ bauen (braucht pandoc und pdflatex)
pdf *baende:
    {{python}} druck/bauen.py {{baende}}

# Abbildungen der Übungssätze und Probeprüfungen neu zeichnen
bilder:
    {{python}} aufgaben/assets/zeichnen.py

# Prüft die Prüfung: verändert Lösungsblätter und meldet, was nicht auffällt
mutation blatt anteil="100":
    {{python}} aufgaben/pruefung/mutation.py {{blatt}} {{anteil}}
