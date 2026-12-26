# Mathe-Nachhilfe: Abitur Bayern (eA, Schwerpunkt Analysis)

Materialien zur Abiturvorbereitung im Fach Mathematik (Bayern, erhöhtes
Anforderungsniveau, erstes G9-Abitur 2026). Schwerpunkt Analysis, ergänzt um
Stochastik-Grundlagen.

## Aufbau

| Ordner / Datei | Inhalt |
|--------|--------|
| `abitur_info.md` | Prüfungsformat, LehrplanPLUS-Inhalte, Themenhäufigkeit |
| `rezepte/` | Schritt-für-Schritt-Rezepte (00–18) zu allen Analysis-Aufgabentypen |
| `cheatsheets/` | Kompakte Übersichten: Analysis, Grundfunktionen, Stochastik |
| `lernplan.md` | Plan über 8 oder 4 Wochen: Rezepte, Übungssätze, Probeprüfungen |
| `aufgaben/` | Übungssatz zu jedem Rezept in drei Stufen, Lösungsblätter, Prüfskripte (siehe `aufgaben/README.md`) |
| `druck/` | Bau der Druckfassungen |
| `sitzung_01/` … `sitzung_08/` | Material pro Sitzung: Leitfaden, Aufgaben, Notebooks, Manim, Tests |
| `pruefungen/` | Altprüfungen (ISB, IQB, IlluPA) + eigene Musterlösungen, drei eigene Probeprüfungen in `probe/`, siehe `pruefungen/README.md` |
| `utils/` | Gemeinsamer Python-Code für Manim-Szenen |

### Sitzungsthemen

| Sitzung | Thema |
|--------|--------|
| 1 | Diagnose + Ableitungen |
| 2 | Kurvendiskussion komplett |
| 3 | Tangente, Funktionsscharen & Graphentransformationen |
| 4 | Wurzel-/Umkehrfunktionen & Extremwertprobleme |
| 5 | Stammfunktionen & bestimmtes Integral |
| 6 | Flächen, Rotationsvolumen & Sachkontext |
| 7 | Hilfsmittelfreier Teil (Teil A) üben |
| 8 | Probeklausur & Auswertung |

## Setup

```bash
# Virtuelle Umgebung aktivieren (immer zuerst!)
source .venv/bin/activate
```

### Jupyter-Notebooks starten
```bash
jupyter lab sitzung_XX/notebook.ipynb
```

### Manim-Animationen rendern
```bash
# Vorschau (480p, schnell)
manim -pql sitzung_XX/manim/scene.py ClassName

# Hohe Qualität (1080p60)
manim -pqh sitzung_XX/manim/scene.py ClassName
```

### Übungssätze prüfen und drucken
```bash
just verify    # rechnet alle Aufgaben nach
just pdf       # Druckfassungen nach dist/ (braucht pandoc und pdflatex)
just bilder    # Abbildungen neu zeichnen
```
Die Rezepte holen ihre Python-Pakete über `uv`, die virtuelle Umgebung ist dafür nicht nötig.

### Tests ausführen
```bash
python -m pytest -q
```

## Voraussetzungen

- Python 3.12+ mit venv (`.venv/`)
- System-Pakete: `libpango1.0-dev`, `libcairo2-dev`, `pkg-config`, `ffmpeg`
- Python-Pakete: `manim`, `matplotlib`, `plotly`, `jupyterlab`, `ipywidgets`, `sympy`, `pytest`

## Privatsphäre

Im Repo liegen nur anonyme, wiederverwendbare Materialien. Alles
Schülerspezifische bleibt lokal in `privat/` (gitignored) — Details in
`CLAUDE.md`.
