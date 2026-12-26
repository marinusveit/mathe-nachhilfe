"""Hilfen für mehrere Rechnungen: Definitionsbereiche, Wertemengen, vorgegebene Terme, Abbildungen."""
from __future__ import annotations

import importlib
import sys

from rechnen import *
from rechnen import _funktion

VIELE = [R(-617, 11) + R(i * 1009, 997) for i in range(112)] + [R(i * 211, 1999) for i in range(-90, 91)]


def als_menge(s) -> Menge:
    """SymPy-Menge aus Intervallen als Menge des Prüfgerüsts."""
    if s == S.Reals:
        return offen(-oo, oo)
    teile = sorted(s.args if isinstance(s, sp.Union) else (s,), key=lambda i: float(i.start))
    assert all(isinstance(i, sp.Interval) for i in teile), f"kein Intervall: {s}"
    aus = None
    for i in teile:
        stueck = intervall(i.start, i.end, not i.left_open, not i.right_open)
        aus = stueck if aus is None else aus | stueck
    return aus


def loesungsmenge(*bedingungen, var=x):
    """Schnitt der Lösungsmengen von Ungleichungen (auch sp.Ne) in einer Variablen."""
    menge = S.Reals
    for bed in bedingungen:
        if isinstance(bed, sp.Ne):
            menge = menge - sp.solveset(bed.lhs - bed.rhs, var, S.Reals)
        elif bed is not S.true:
            assert bed is not S.false, "Bedingung nie erfüllt"
            menge = menge & sp.solve_univariate_inequality(bed, var, relational=False)
    return menge


def definitionsmenge(f, *bedingungen, var=x):
    """Definitionsmenge aus den Bedingungen; an vielen Stellen verglichen, wo der Term reell ist."""
    menge, y = loesungsmenge(*bedingungen, var=var), _funktion(f, var)
    for p in VIELE:
        assert (y(p) is not None) == bool(menge.contains(p)), f"{f} bei {p}: Definitionsmenge {menge} passt nicht"
    return menge


def monotonie(f, menge, var=x) -> int:
    """1 oder -1, wenn f auf dem Intervall streng monoton ist (f' ohne Vorzeichenwechsel), sonst Fehler."""
    abl = sp.diff(f, var)
    null = sp.solveset(abl, var, menge)
    assert null is S.EmptySet or isinstance(null, sp.FiniteSet), f"Nullstellen von {abl}: {null}"
    zeichen = {sp.sign(sp.N(abl.subs(var, p))) for p in VIELE if menge.interior.contains(p) == True and p not in null}
    assert len(zeichen) == 1 and zeichen <= {1, -1}, f"{f} ist auf {menge} nicht streng monoton: {zeichen}"
    return int(zeichen.pop())


def wertemenge(f, menge, var=x):
    """Wertemenge einer auf dem Intervall stetigen, streng monotonen Funktion aus den Randwerten."""
    richtung = monotonie(f, menge, var)
    links = grenzwert(f, menge.start, var, "+")
    rechts = grenzwert(f, menge.end, var, "-")
    if richtung > 0:
        return sp.Interval(links, rechts, menge.left_open, menge.right_open)
    return sp.Interval(rechts, links, menge.right_open, menge.left_open)


def umkehrung(f, menge, var=x):
    """(Term, Definitionsmenge) der Umkehrfunktion, in derselben Variablen; beide Verkettungen geprüft."""
    werte_, y = wertemenge(f, menge, var), sym("y")
    proben = [p for p in VIELE if menge.interior.contains(p) == True][:12]
    passend = [g for g in sp.solve(sp.Eq(f, y), var)
               if all(abs(sp.N(g.subs(y, f.subs(var, p)) - p, 30)) < 1e-9 for p in proben)]
    assert len(passend) == 1 and len(proben) >= 3, f"Umkehrung von {f}: {passend}"
    g = passend[0].subs(y, var)
    im_bild = [p for p in VIELE if werte_.interior.contains(p) == True][:12]
    assert all(abs(sp.N(f.subs(var, g.subs(var, p)) - p, 30)) < 1e-9 for p in im_bild)
    return g, werte_


def vorgabe(blatt, stelle: str, links: str, var="x", bekannt=None):
    """Term der Formel `links = Term` aus dem Aufgabentext, auch für f'(x) = ... ."""
    formeln = [f for f in bl.formeln(blatt.text(stelle)) if f.startswith(links + " = ")]
    assert len(formeln) == 1, f"{links} in {stelle}: {formeln}"
    blatt.enthaelt(stelle, f"${formeln[0]}$")
    return term(formeln[0].split(" = ", 1)[1], var, bekannt)


def gezeichnet(nummer: str) -> dict:
    """{Bildname: Figure} aus assets/bilder_NN.py, ohne die Bilddateien neu zu schreiben."""
    ordner = str(bl.WURZEL / "aufgaben/assets")
    if ordner not in sys.path:
        sys.path.append(ordner)
    modul = importlib.import_module(f"bilder_{nummer}")
    import matplotlib.pyplot as plt
    bilder, echt = {}, modul.speichern
    modul.speichern = lambda fig, name: (bilder.__setitem__(name, fig), plt.close(fig))
    try:
        modul.zeichne()
    finally:
        modul.speichern = echt
    return bilder
