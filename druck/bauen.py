"""Baut die Druckfassungen nach dist/ (pandoc und pdflatex). Aufruf: python druck/bauen.py [Name ...]"""
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]
ZIEL = WURZEL / "dist"


def saetze(ordner: str) -> list[Path]:
    return [p for p in sorted((WURZEL / ordner).glob("[0-9][0-9]_*.md")) if "_drill" not in p.stem]


def proben(muster: str) -> list[Path]:
    return sorted((WURZEL / "pruefungen/probe").glob(muster))


BAENDE = {
    "aufgaben": ("Aufgaben", lambda: saetze("aufgaben")),
    "loesungen": ("Lösungen", lambda: saetze("aufgaben/loesungen")),
    "probepruefungen": ("Probeprüfungen Analysis", lambda: proben("probepruefung_[0-9].md")),
    "erwartungshorizonte": ("Erwartungshorizonte", lambda: proben("probepruefung_[0-9]_erwartungshorizont.md")),
    "lernplan": ("Lernplan", lambda: [WURZEL / "lernplan.md"]),
}


def kasten(text: str, anfang: str, umgebung: str) -> str:
    """Rahmt Absätze, die mit `anfang` beginnen."""
    return re.sub(rf"^(\*\*{anfang}.*?)(?=\n\s*\n|\Z)",
                  lambda m: f"```{{=latex}}\n\\begin{{{umgebung}}}\n```\n\n{m.group(1)}\n\n```{{=latex}}\n\\end{{{umgebung}}}\n```",
                  text, flags=re.M | re.S)


def fuer_druck(pfad: Path) -> str:
    text = pfad.read_text(encoding="utf-8")
    bilder = text.count("![")
    text = re.sub(r"(?<!!)\[([^\[\]\n]+)\]\((?!https?:)[^)]*\)", r"\1", text)
    text = re.sub(r"(!\[[^\]]*\]\()([^)]+)", lambda m: m.group(1) + str((pfad.parent / m.group(2)).resolve()), text)
    if len(re.findall(r"!\[[^\]]*\]\(/[^)]+\)", text)) != bilder:
        raise SystemExit(f"{pfad}: Abbildung beim Umwandeln verloren")
    text = re.sub(r"\s*\*\((\d+) BE\)\*", r"`\\be{\1}`{=latex}", text)
    text = text.replace(r"]-\infty", r"]{-\infty}")  # sonst setzt TeX das Minus als Rechenzeichen
    text = kasten(kasten(text, "Ergebnis", "ergebnis"), "Typischer Fehler", "fehler")
    return text + "\n"


def bauen(name: str) -> None:
    titel, quellen = BAENDE[name]
    dateien = quellen()
    if not dateien:
        raise SystemExit(f"{name}: keine Quelldateien")
    start = time.monotonic()
    with tempfile.TemporaryDirectory() as tmp:
        quelle = Path(tmp) / "band.md"
        quelle.write_text("\n\n".join(map(fuer_druck, dateien)), encoding="utf-8")
        kopf = Path(tmp) / "kopf.tex"
        kopf.write_text((WURZEL / "druck/kopf.tex").read_text(encoding="utf-8") + f"\n\\newcommand{{\\drucktitel}}{{{titel}}}\n", encoding="utf-8")
        aufruf = ["pandoc", str(quelle), "-f", "markdown-implicit_figures-fancy_lists+lists_without_preceding_blankline", "-s", "-o", str(ZIEL / f"{name}.pdf"),
                  "--pdf-engine=pdflatex", "--top-level-division=chapter", "-H", str(kopf), "-V", "documentclass=scrreprt",
                  "-V", "classoption=oneside", "-V", "papersize=a4", "-V", "fontsize=11pt", "-V", "lang=de",
                  "-V", "geometry:top=22mm,bottom=20mm,left=22mm,right=20mm", "-V", "colorlinks=false"]
        if len(dateien) > 1:
            aufruf += ["--toc", "--toc-depth=1", "-M", f"title={titel}", "-M", "subtitle=Mathematik Abitur Bayern, erhöhtes Anforderungsniveau, Analysis"]
        lauf = subprocess.run(aufruf, capture_output=True, text=True, timeout=600)
    if lauf.returncode or "Missing character" in lauf.stderr:
        raise SystemExit(f"{name}: Bau fehlgeschlagen\n{lauf.stderr[-3000:]}")
    if lauf.stderr.strip():
        print(lauf.stderr.strip()[-1500:])
    print(f"{name}.pdf: {len(dateien)} Quelldateien, {(ZIEL / f'{name}.pdf').stat().st_size // 1024} KiB, {time.monotonic() - start:.1f} s")


if __name__ == "__main__":
    ZIEL.mkdir(exist_ok=True)
    unbekannt = set(sys.argv[1:]) - set(BAENDE)
    if unbekannt:
        raise SystemExit(f"unbekannt: {unbekannt}, möglich: {', '.join(BAENDE)}")
    with ThreadPoolExecutor(max_workers=2) as pool:  # jeder Bau ist ein eigener Prozess; mehr belastet den Rechner
        list(pool.map(bauen, sys.argv[1:] or BAENDE))
