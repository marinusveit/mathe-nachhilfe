"""Zerlegt Aufgaben- und Lösungsblätter in ihre Teilaufgaben."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[2]
KOPF = re.compile(r"^### Aufgabe ([A-Z]?\d+)(?:: (.+?))? \((\d+) BE, (ohne Hilfsmittel|mit Hilfsmitteln)\)\s*$", re.M)
KOPF_LOESUNG = re.compile(r"^### Aufgabe ([A-Z]?\d+)\b.*$", re.M)
TEIL = re.compile(r"^\*\*([a-z])\)\*\* ", re.M)
BE = re.compile(r"\*\((\d+) BE\)\*")
ERGEBNIS = re.compile(r"^\*\*Ergebnis(?: ([a-z])\))?:\*\*(.*(?:\n(?!\n|\*\*|#).*)*)", re.M)
MATHE = re.compile(r"\$\$(.+?)\$\$|(?<![\\$])\$([^$]+?)\$", re.S)


@dataclass
class Aufgabe:
    nummer: str
    be: int
    text: str
    teile: dict[str, int] = field(default_factory=dict)

    @property
    def schluessel(self) -> list[str]:
        return [self.nummer + t for t in self.teile] or [self.nummer]


def abschnitte(text: str, kopf: re.Pattern) -> list[tuple[re.Match, str]]:
    treffer = list(kopf.finditer(text))
    aus = []
    for i, m in enumerate(treffer):
        ende = treffer[i + 1].start() if i + 1 < len(treffer) else len(text)
        rumpf = text[m.end():ende]
        aus.append((m, re.split(r"^## ", rumpf, maxsplit=1, flags=re.M)[0]))
    return aus


def aufgaben(pfad: Path) -> list[Aufgabe]:
    aus = []
    for m, rumpf in abschnitte(pfad.read_text(encoding="utf-8"), KOPF):
        a = Aufgabe(m.group(1), int(m.group(3)), rumpf)
        marken = list(TEIL.finditer(rumpf))
        for i, t in enumerate(marken):
            ende = marken[i + 1].start() if i + 1 < len(marken) else len(rumpf)
            punkte = [int(b) for b in BE.findall(rumpf[t.start():ende])]
            a.teile[t.group(1)] = sum(punkte)
        aus.append(a)
    return aus


def formeln(text: str) -> list[str]:
    return [a or b for a, b in MATHE.findall(text)]


def loesungen(pfad: Path) -> dict[str, str]:
    """Nummer der Aufgabe -> Lösungstext."""
    return {m.group(1): rumpf for m, rumpf in abschnitte(pfad.read_text(encoding="utf-8"), KOPF_LOESUNG)}


def ergebnisliste(pfad: Path) -> list[tuple[str, str]]:
    """(Schlüssel wie '3b', Text der Ergebniszeile) in der Reihenfolge des Blatts, Doppelte bleiben sichtbar."""
    return [(m.group(1) + (t or ""), text.strip())
            for m, rumpf in abschnitte(pfad.read_text(encoding="utf-8"), KOPF_LOESUNG) for t, text in ERGEBNIS.findall(rumpf)]


def ergebnisse(pfad: Path) -> dict[str, str]:
    return dict(ergebnisliste(pfad))


def koepfe(pfad: Path) -> list[str]:
    return re.findall(r"^### .*$", pfad.read_text(encoding="utf-8"), re.M)


def vorspann(a: Aufgabe) -> str:
    """Aufgabentext vor der ersten Teilaufgabe."""
    m = TEIL.search(a.text)
    return a.text[:m.start()] if m else a.text


def teiltext(text: str, teil: str) -> str:
    """Text einer Teilaufgabe in einem Aufgaben- oder Lösungsrumpf."""
    marken = list(TEIL.finditer(text))
    for i, m in enumerate(marken):
        if m.group(1) == teil:
            return text[m.start():marken[i + 1].start() if i + 1 < len(marken) else len(text)]
    raise KeyError(teil)


def blattpaare() -> list[tuple[str, Path, Path]]:
    """(Kurzname, Aufgabenblatt, Lösungsblatt) für Übungssätze und Probeprüfungen."""
    paare = [(p.stem, p, WURZEL / "aufgaben/loesungen" / p.name)
             for p in sorted((WURZEL / "aufgaben").glob("[0-9][0-9]_*.md")) if "_drill" not in p.stem]
    paare += [(p.stem, p, p.with_name(f"{p.stem}_erwartungshorizont.md"))
              for p in sorted((WURZEL / "pruefungen/probe").glob("probepruefung_[0-9].md"))]
    return paare
