"""Prüft Übungssätze und Probeprüfungen: Aufbau, Ergebnisse, Rechenketten, Schreibweise, Verweise.

Die Module `rechnung_*.py` lesen die Angaben aus dem Aufgabenblatt und rechnen jede Teilaufgabe
selbst. Hier werden ihre Werte samt Bedeutung mit den sichtbaren Ergebniszeilen der Lösungsblätter
verglichen, in beide Richtungen. Das Lösungsblatt sehen die Module nicht.
"""
import importlib
import re
from collections import Counter
from pathlib import Path

import pytest
import sympy as sp

import blatt as bl
from latex_werte import Naeherung, definitionen, gleich, kettenfehler, loesungsfehler, saeubern, sym, teile_oben, werte
from rechnen import BLAETTER, Als, Aussage, Begruendung, Gerundet, Grenzfall

PAARE = bl.blattpaare()
IMPORTFEHLER = {}
for modul in sorted(Path(__file__).parent.glob("rechnung_*.py")):
    try:
        importlib.import_module(modul.stem)
    except Exception as fehler:  # ein defektes Skript macht test_import rot und sperrt die anderen Blätter nicht
        IMPORTFEHLER[modul.stem] = repr(fehler)

EINTRAEGE = [(name, loes, s) for name, auf, loes in PAARE for a in bl.aufgaben(auf) for s in a.schluessel]
blaetter = pytest.mark.parametrize("name,auf,loes", PAARE, ids=[p[0] for p in PAARE])
BEDEUTUNG = re.compile(r"Hochpunkt|Tiefpunkt|maxim|minim|steig|fallend|gekrümmt|größte|kleinste|höchste|niedrigste", re.I)
STELLE = re.compile(r"[a-z]\s*\\to\s*((?:[^{}$]|\{[^{}]*\})+)")


def _flach(w):
    if isinstance(w, (list, set)):
        return [e for teil in w for e in _flach(teil)]
    return [w]


def _angaben(zeile: str) -> list[tuple]:
    """(Wert, Text davor samt Formel, Text danach, Grenzstelle) für jede Aussage der Ergebniszeile."""
    treffer = list(bl.MATHE.finditer(zeile))
    aus = []
    for i, m in enumerate(treffer):
        formel = m.group(1) or m.group(2)
        davor = zeile[treffer[i - 1].end() if i else 0:m.start()]
        danach = zeile[m.end():treffer[i + 1].start() if i + 1 < len(treffer) else len(zeile)]
        stelle = s.group(1) if (s := re.search(r"\\lim_\{(.*?)\}(?=\s*[a-zA-Z(\\])", formel)) and (s := STELLE.search(s.group(1))) else None
        if stelle is None and r"\to" in formel and danach.strip() == "für" and i + 1 < len(treffer):
            naechste = STELLE.fullmatch((treffer[i + 1].group(2) or "").strip())
            stelle = naechste.group(1) if naechste else None
        aus += [(w, davor + formel, danach, stelle, formel) for w in werte(formel)]
    return aus


def _stelle(s: str) -> str:
    return re.sub(r"[\s{}]", "", s)


def _passt(erwartet, angabe) -> bool:
    w, davor, danach, stelle, formel = angabe
    if isinstance(erwartet, Als):
        return (bool(re.search(erwartet.davor, davor)) and not (erwartet.nicht and re.search(erwartet.nicht, davor))
                and bool(re.search(erwartet.danach, danach)) and _passt_wert(erwartet.wert, w))
    if isinstance(erwartet, Grenzfall):
        striche = max(map(len, re.findall(r"[a-zA-Z](?:_\w|_\{\w+\})?('+)", formel)), default=0)
        return striche == erwartet.ordnung and stelle is not None and _stelle(stelle) == _stelle(erwartet.stelle) and _passt_wert(erwartet.wert, w)
    return stelle is None and not BEDEUTUNG.search(davor) and _passt_wert(erwartet, w)


def _nur_gerundet(erwartet, angaben) -> bool:
    """Der exakte Wert fehlt, nur eine Näherung steht da."""
    e = erwartet.wert if isinstance(erwartet, (Als, Grenzfall)) else erwartet
    return not isinstance(e, (Gerundet, tuple)) and all(isinstance(w[0], Naeherung) for w in angaben if _passt(erwartet, w))


def namensfehler(zeile: str) -> list[str]:
    """Ein Name mit zwei verschiedenen Werten ($x_1 = 0$, $x_1 = 3$) oder ein Name, der von sich selbst abhängt ($x = 2x$)."""
    aus, belegt = [], {}
    for formel in bl.formeln(zeile):
        for _, stueck in teile_oben(saeubern(formel), [","]):
            m = re.fullmatch(r"\s*([a-zA-Z](?:_(?:\w|\{\w+\}))?)\s*(?:=|\\approx)(.+)", stueck, re.S)
            if not m or r"\pm" in stueck:
                continue
            name, exakt = m.group(1), [w for w in werte(stueck) if isinstance(w, sp.Expr)]
            if any(sym(re.sub(r"[{}]", "", name)) in w.free_symbols for w in exakt):
                aus.append(f"{name} steht auf beiden Seiten: {stueck}")
            if "_" in name and exakt and any(not gleich(exakt[0], w) for w in belegt.setdefault(name, exakt)):
                aus.append(f"{name} hat zwei Werte: {stueck}")
    return aus


def _passt_wert(erwartet, w) -> bool:
    if isinstance(erwartet, Gerundet):
        return isinstance(w, Naeherung) and w.halbe_stelle == 0.5 * 10 ** -erwartet.stellen and gleich(erwartet.wert, w)
    if isinstance(erwartet, tuple):
        return isinstance(w, tuple) and len(w) == len(erwartet) and all(map(_passt_wert, erwartet, w))
    return gleich(erwartet, w)


@pytest.mark.parametrize("modul", sorted(p.stem for p in Path(__file__).parent.glob("rechnung_*.py")))
def test_import(modul):
    assert modul not in IMPORTFEHLER, IMPORTFEHLER[modul]


@pytest.mark.parametrize("name,loes,schluessel", EINTRAEGE, ids=[f"{e[0]}-{e[2]}" for e in EINTRAEGE])
def test_ergebnis(name, loes, schluessel):
    assert name in BLAETTER and schluessel in BLAETTER[name].eintraege, f"keine Rechnung zu {name} {schluessel}"
    zeile = bl.ergebnisse(loes).get(schluessel)
    assert zeile, f"keine Ergebniszeile zu {name} {schluessel}"
    erwartet = _flach(BLAETTER[name].eintraege[schluessel]())
    assert None not in erwartet and erwartet, "die Rechnung liefert nichts zurück (Begruendung() bei reinem Text)"
    for urteil in [e for e in erwartet if isinstance(e, Aussage)]:
        assert not re.search(r"\b(?:nicht|kein\w*|weder|un)\s*(?:wahr|falsch)", zeile), f"verneintes Urteil: {zeile}"
        assert re.findall(r"\b(wahr|falsch)\b", zeile) == ["wahr" if urteil.wahr else "falsch"], f"Urteil stimmt nicht: {zeile}"
    erwartet = [e for e in erwartet if not isinstance(e, (Aussage, Begruendung))]
    assert not (doppelt := namensfehler(zeile)), f"{doppelt}\nZeile: {zeile}"
    angaben = _angaben(zeile)
    fehlt = [e for e in erwartet if not any(_passt(e, w) for w in angaben)]
    gerundet = [e for e in erwartet if e not in fehlt and _nur_gerundet(e, angaben)]
    assert not gerundet, f"\nnur als Näherung angegeben, erwartet ist der exakte Wert oder Gerundet(...): {gerundet}\nZeile: {zeile}"
    # Ein exakter Wert darf zusätzlich gerundet dastehen (und umgekehrt), alles andere ist zu viel.
    werte_ohne_rundung = [e.wert if isinstance(e, Gerundet) else e for e in _werte(erwartet)]
    zuviel = [w[0] for w in angaben if not any(_passt(e, w) for e in erwartet) and not (w[3] is None and any(gleich(e, w[0]) for e in werte_ohne_rundung if not isinstance(e, tuple)))]
    assert not fehlt and not zuviel, f"\nberechnet, aber nicht so angegeben: {fehlt}\nangegeben, aber nicht berechnet: {zuviel}\nZeile: {zeile}"


def _werte(erwartet: list) -> list:
    return [e.wert if isinstance(e, (Als, Grenzfall)) else e for e in erwartet]


@blaetter
def test_aufgabentext_gelesen(name, auf, loes):
    """Jede Angabe im Aufgabentext geht in eine Rechnung ein, sonst fiele eine Änderung nicht auf."""
    for rechnung in BLAETTER[name].eintraege.values():
        rechnung()
    assert not BLAETTER[name].ungelesen(), "nicht gelesen:\n" + "\n".join(BLAETTER[name].ungelesen())


@blaetter
def test_aufbau(name, auf, loes):
    aufgaben = bl.aufgaben(auf)
    text = auf.read_text(encoding="utf-8")
    assert bl.koepfe(auf) == bl.koepfe(loes), "Aufgabenköpfe unterscheiden sich"
    assert len(aufgaben) == len(bl.koepfe(auf)), "Aufgabenkopf in falscher Form"
    alle = [s for a in aufgaben for s in a.schluessel]
    assert not [s for s, zahl in Counter(alle).items() if zahl > 1]
    for a in aufgaben:
        assert not a.teile or (all(a.teile.values()) and sum(a.teile.values()) == a.be), f"Aufgabe {a.nummer}: BE {a.teile} ergeben nicht {a.be}"
    assert [s for s, _ in bl.ergebnisliste(loes)] == alle, "Ergebniszeilen fehlen, sind doppelt oder vertauscht"
    assert set(BLAETTER[name].eintraege) == set(alle)
    if "probe" in auf.parts:
        assert [a.be for a in aufgaben] == [5, 5, 5, 5, 30]
        loesungen = bl.loesungen(loes)
        for a in aufgaben:
            for teil, be in a.teile.items():
                assert sum(map(int, bl.BE.findall(bl.teiltext(loesungen[a.nummer], teil)))) == be, f"BE der Schritte in {a.nummer}{teil}"
        return
    assert 8 <= len(aufgaben) <= 12, f"{len(aufgaben)} Aufgaben"
    assert re.findall(r"^## (.+)$", text, re.M) == ["Stufe 1: Grundlagen", "Stufe 2: Abiturniveau", "Stufe 3: Knifflig"]
    ohne = [nr for nr, rumpf in bl.loesungen(loes).items() if rumpf.count("**Typischer Fehler:**") != 1]
    assert not ohne, f"kein typischer Fehler bei {ohne}"


def ketten(auf: Path, loes: Path, nur: str | None = None) -> tuple[int, list[str], list[str]]:
    """Alle Gleichungen des Lösungsblatts mit den Funktionstermen aus Aufgabe und Lösung geprüft."""
    geprueft, fehler, offen = 0, [], []
    loesungen = bl.loesungen(loes)
    for a in bl.aufgaben(auf):
        if nur not in (None, a.nummer):
            continue
        rumpf = re.sub(r"^\*\*Typischer Fehler:\*\*.*(?:\n(?!\n).*)*", "", loesungen[a.nummer], flags=re.M)
        allgemein = definitionen(bl.formeln(bl.vorspann(a)))
        for teil in a.teile or [""]:
            aufgabentext = bl.teiltext(a.text, teil) if teil else a.text
            loesungstext = bl.teiltext(rumpf, teil) if teil else rumpf
            formeln = bl.formeln(loesungstext)
            eigene = definitionen(bl.formeln(aufgabentext))
            bekannt = definitionen(formeln, {**allgemein, **eigene})
            for formel in formeln:
                n, f, o = kettenfehler(formel, bekannt)
                geprueft += n
                fehler += [f"{a.nummer}{teil}: {z}" for z in f]
                offen += [f"{a.nummer}{teil}: {z}" for z in o]
            for satz in re.split(r"(?<=[.:])\s+(?=[A-ZÄÖÜ*])|\n\s*\n", loesungstext):
                n, f = loesungsfehler(bl.formeln(satz), bekannt)
                geprueft += n
                fehler += [f"{a.nummer}{teil}: {z}" for z in f]
            # Funktionen aus einer früheren Teilaufgabe gelten weiter, wenn der Name eindeutig bleibt.
            allgemein = {**{k: w for k, w in bekannt.items() if k not in eigene or k in allgemein}, **allgemein}
    return geprueft, fehler, offen


@blaetter
def test_rechenketten(name, auf, loes):
    geprueft, fehler, offen = ketten(auf, loes)
    print(f"{name}: {geprueft} Umformungen geprüft, {len(offen)} nicht lesbar", *offen, sep="\n  ")
    assert not fehler, "\n".join(fehler)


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
