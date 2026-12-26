"""Prüft Übungssätze und Probeprüfungen: Aufbau, Ergebnisse, Rechenketten, Schreibweise, Verweise.

Die Module `rechnung_*.py` rechnen jede Teilaufgabe allein aus dem Aufgabentext. Hier werden ihre
Werte mit den sichtbaren Ergebniszeilen der Lösungsblätter verglichen, in beide Richtungen.
"""
import importlib
import re
from pathlib import Path

import pytest

import blatt as bl
from latex_werte import Unlesbar, gleich, kettenfehler, werte
from rechnen import LOESUNGEN

PAARE = bl.blattpaare()
for modul in sorted(Path(__file__).parent.glob("rechnung_*.py")):
    importlib.import_module(modul.stem)

EINTRAEGE = [(name, auf, loes, s) for name, auf, loes in PAARE for a in bl.aufgaben(auf) for s in a.schluessel]
blaetter = pytest.mark.parametrize("name,auf,loes", PAARE, ids=[p[0] for p in PAARE])


def _flach(w):
    if isinstance(w, (list, set)):
        return [e for teil in w for e in _flach(teil)]
    return [] if w is None else [w]


@pytest.mark.parametrize("name,auf,loes,schluessel", EINTRAEGE, ids=[f"{e[0]}-{e[3]}" for e in EINTRAEGE])
def test_ergebnis(name, auf, loes, schluessel):
    rechnung = LOESUNGEN.get(name, {}).get(schluessel)
    assert rechnung, f"keine Rechnung zu {name} {schluessel}"
    zeile = bl.ergebnisse(loes).get(schluessel)
    assert zeile, f"keine Ergebniszeile zu {name} {schluessel}"
    erwartet = _flach(rechnung())
    angegeben = [w for f in bl.formeln(zeile) for w in werte(f)]
    fehlt = [e for e in erwartet if not any(gleich(e, w) for w in angegeben)]
    zuviel = [w for w in angegeben if not any(gleich(e, w) for e in erwartet)]
    assert not fehlt and not zuviel, f"\nberechnet, aber nicht angegeben: {fehlt}\nangegeben, aber nicht berechnet: {zuviel}\nZeile: {zeile}"


@blaetter
def test_aufbau(name, auf, loes):
    aufgaben = bl.aufgaben(auf)
    text = auf.read_text(encoding="utf-8")
    assert len(aufgaben) == len(re.findall(r"^### ", text, re.M)), "Aufgabenkopf in falscher Form"
    for a in aufgaben:
        assert not a.teile or (all(a.teile.values()) and sum(a.teile.values()) == a.be), f"Aufgabe {a.nummer}: BE {a.teile} ergeben nicht {a.be}"
    loesungen = bl.loesungen(loes)
    assert set(loesungen) == {a.nummer for a in aufgaben}
    assert set(bl.ergebnisse(loes)) == {s for a in aufgaben for s in a.schluessel}
    assert set(LOESUNGEN.get(name, {})) == {s for a in aufgaben for s in a.schluessel}
    if "probe" in auf.parts:
        return
    assert 8 <= len(aufgaben) <= 12, f"{len(aufgaben)} Aufgaben"
    assert re.findall(r"^## (Stufe \d: .+)$", text, re.M) == ["Stufe 1: Grundlagen", "Stufe 2: Abiturniveau", "Stufe 3: Knifflig"]
    ohne = [nr for nr, rumpf in loesungen.items() if "**Typischer Fehler:**" not in rumpf]
    assert not ohne, f"kein typischer Fehler bei {ohne}"


@blaetter
def test_rechenketten(name, auf, loes):
    fehler, anzahl = [], 0
    for formel in bl.formeln(re.sub(r"^\*\*Typischer Fehler:\*\*.*(?:\n(?!\n).*)*", "", loes.read_text(encoding="utf-8"), flags=re.M)):
        n, f = kettenfehler(formel)
        anzahl += n
        fehler += f
    assert not fehler, "\n".join(fehler)
    print(f"{name}: {anzahl} Umformungen geprüft")


def _texte():
    w = bl.WURZEL
    return [p for _, a, l in PAARE for p in (a, l)] + [p for p in (w / "aufgaben/README.md", w / "lernplan.md") if p.exists()]


@pytest.mark.parametrize("pfad", _texte(), ids=lambda p: str(p.relative_to(bl.WURZEL)))
def test_schreibweise(pfad):
    text = pfad.read_text(encoding="utf-8")
    ohne_verweise = re.sub(r"\]\([^)]*\)|`[^`]*`", "]", text)
    schlecht = re.findall(r".*[—–²³√≠∞≤≥≈·×∫π±ℝ].*", ohne_verweise)
    schlecht += re.findall(r".*\b(?:fuer|ueber|Flaeche|Loesung|koennen|moeglich|groesser|naechste|waehle|pruefe)\w*.*", ohne_verweise)
    assert not schlecht, "\n".join(schlecht)
    assert text.count("$$") % 2 == 0
    for zeile in re.sub(r"\$\$.*?\$\$", "", text, flags=re.S).splitlines():
        assert zeile.count("$") % 2 == 0, f"ungerade Zahl an $: {zeile}"
    for formel in bl.formeln(text):
        assert not re.search(r"\d,\d", formel), f"Dezimalkomma ohne geschweifte Klammern: {formel}"
        assert not re.search(r"(?<![a-zA-Z\\])e\^", formel), f"Eulersche Zahl als \\mathrm{{e}} setzen: {formel}"


@pytest.mark.parametrize("pfad", _texte(), ids=lambda p: str(p.relative_to(bl.WURZEL)))
def test_verweise(pfad):
    for ziel in re.findall(r"\]\((?!https?:)([^)#]+)", pfad.read_text(encoding="utf-8")):
        assert (pfad.parent / ziel).exists(), f"Verweis ins Leere: {ziel}"
