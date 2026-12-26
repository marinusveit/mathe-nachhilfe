"""Misst, ob die Prüfung Fehler findet: verändert je eine Ziffer oder Beschriftung und erwartet Rot.

Kein Teil von `just verify`. Aufruf: just mutation 01 [Anteil in Prozent]
Geprüft werden Ergebniszeilen und Rechenwege der Lösungsblätter; Überlebende sind Stellen, an denen
das Skript einen Fehler nicht bemerken würde. Es arbeitet auf Kopien im Temp-Ordner.
"""
import random
import re
import sys
import tempfile
from pathlib import Path

import blatt as bl
import test_blaetter as tb

TAUSCH = [("Hochpunkt", "Tiefpunkt"), ("steigend", "fallend"), ("linksgekrümmt", "rechtsgekrümmt"), ("wahr", "falsch"), ("Maximum", "Minimum")]


def rot(name: str, auf: Path, loes: Path, nummer: str, schluessel: list[str]) -> bool:
    try:
        for s in schluessel:
            tb.test_ergebnis(name, loes, s)
        return bool(tb.ketten(auf, loes, nummer)[1])
    except Exception:  # silent-except: jede Ausnahme bedeutet, dass die Mutation bemerkt wurde
        return True


def mutanten(text: str):
    for m in bl.MATHE.finditer(text):
        for d in re.finditer(r"(?<!_)(?<!_\{)\d", m.group(0)):
            stelle = m.start() + d.start()
            yield stelle, text[:stelle] + str((int(d.group()) + 1) % 10) + text[stelle + 1:]
    for zeile in bl.ERGEBNIS.finditer(text):
        for paar in (*TAUSCH, *[(b, a) for a, b in TAUSCH]):
            for w in re.finditer(rf"\b{paar[0]}", zeile.group(0)):
                stelle = zeile.start() + w.start()
                yield stelle, text[:stelle] + paar[1] + text[stelle + len(paar[0]):]


if __name__ == "__main__":
    vorsilbe, anteil = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 100
    zufall = random.Random(1)
    for name, auf, loes in bl.blattpaare():
        if not name.startswith(vorsilbe):
            continue
        text = loes.read_text(encoding="utf-8")
        ohne_fehlerabsatz = [m.span() for m in re.finditer(r"^\*\*Typischer Fehler:\*\*.*(?:\n(?!\n).*)*", text, re.M)]
        alle = ueberlebt = 0
        with tempfile.TemporaryDirectory() as tmp:
            kopie = Path(tmp) / loes.name
            for stelle, neu in mutanten(text):
                if any(a <= stelle < b for a, b in ohne_fehlerabsatz) or zufall.randrange(100) >= anteil:
                    continue
                alle += 1
                kopie.write_text(neu, encoding="utf-8")
                koepfe = bl.KOPF_LOESUNG.findall(text[:stelle])
                eigene = [s for s in tb.BLAETTER[name].eintraege if koepfe and re.fullmatch(koepfe[-1] + "[a-z]?", s)]
                if koepfe and not rot(name, auf, kopie, koepfe[-1], eigene):
                    ueberlebt += 1
                    zeile = text.count("\n", 0, stelle) + 1
                    anfang = text.rfind("\n", 0, stelle) + 1
                    print(f"  Zeile {zeile}: {neu[anfang:neu.find(chr(10), stelle)][:150]}")
        print(f"{name}: {alle} Veränderungen, {ueberlebt} unbemerkt")
