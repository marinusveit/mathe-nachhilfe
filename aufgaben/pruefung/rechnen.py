"""Rechenhelfer für die Prüfskripte: exakt mit SymPy, dazu eine numerische Gegenprobe."""
from __future__ import annotations

import mpmath
import sympy as sp

from latex_werte import Menge, Naeherung, abgeschlossen, gleich, intervall, offen, reell_ohne, sym  # noqa: F401

x, t, k, a, b, c, u, r, h, m, n, q, z = map(sym, "x t k a b c u r h m n q z".split())
pi, E, oo = sp.pi, sp.E, sp.oo
sqrt, exp, ln, sin, cos, R = sp.sqrt, sp.exp, sp.ln, sp.sin, sp.cos, sp.Rational

LOESUNGEN: dict[str, dict[str, object]] = {}


class Blatt:
    """Sammelt die Rechnungen eines Blatts: `@blatt("3b")` vor einer Funktion, die die Werte liefert."""

    def __init__(self, name: str):
        self.eintraege = LOESUNGEN.setdefault(name, {})

    def __call__(self, schluessel: str):
        def merken(fn):
            assert schluessel not in self.eintraege, f"{schluessel} doppelt"
            self.eintraege[schluessel] = fn
            return fn
        return merken


def wert(f, stelle, var=x):
    return sp.simplify(sp.sympify(f).subs(var, stelle))


def _probe(f, var, links, rechts, schritte=4000) -> list[float]:
    """Stellen mit Vorzeichenwechsel, rein numerisch."""
    fn = sp.lambdify(var, f, "mpmath")
    breite, stellen, vorher = (rechts - links) / schritte, [], None
    for i in range(schritte + 1):
        p = links + i * breite + 1.234567e-7
        try:
            y = fn(mpmath.mpf(p))
            y = None if isinstance(y, mpmath.mpc) and abs(y.imag) > 1e-12 else mpmath.re(y)
        except (ZeroDivisionError, ValueError):
            y = None
        if y is not None and vorher is not None and y * vorher[1] < 0 and abs(y - vorher[1]) < 1e3:
            stellen.append((p + vorher[0]) / 2)
        vorher = (p, y) if y is not None and y != 0 else None
    return stellen


def nullstellen(f, var=x, links=-20, rechts=20, offen_=True) -> list:
    """Alle reellen Nullstellen in [links; rechts], sortiert, gegen einen numerischen Lauf geprüft."""
    menge = sp.solveset(sp.sympify(f), var, sp.Interval(links, rechts))
    assert isinstance(menge, sp.FiniteSet) or menge is sp.S.EmptySet, f"nicht exakt lösbar: {f} -> {menge}"
    loesungen = sorted(menge, key=lambda w: float(w))
    for p in _probe(f, var, float(links), float(rechts)):
        assert any(abs(float(w) - p) < 0.02 for w in loesungen), f"Vorzeichenwechsel bei {p} fehlt in {loesungen}"
    return loesungen


def _wechsel(f, stelle, var, d=1e-4) -> tuple[int, int]:
    fn = sp.lambdify(var, f, "mpmath")
    s = mpmath.mpf(str(sp.N(stelle, 30)))
    zeichen = lambda y: 1 if mpmath.re(y) > 0 else -1 if mpmath.re(y) < 0 else 0
    return zeichen(fn(s - d)), zeichen(fn(s + d))


def extrema(f, var=x, links=-20, rechts=20) -> list[tuple[str, tuple]]:
    """[('H'|'T', (x, y)), ...] über den Vorzeichenwechsel von f'."""
    aus, abl = [], sp.diff(f, var)
    for s in nullstellen(abl, var, links, rechts):
        art = {(1, -1): "H", (-1, 1): "T"}.get(_wechsel(abl, s, var))
        if art:
            aus.append((art, (s, wert(f, s, var))))
    return aus


def hochpunkte(f, *args, **kw) -> list:
    return [p for art, p in extrema(f, *args, **kw) if art == "H"]


def tiefpunkte(f, *args, **kw) -> list:
    return [p for art, p in extrema(f, *args, **kw) if art == "T"]


def wendepunkte(f, var=x, links=-20, rechts=20) -> list:
    abl = sp.diff(f, var, 2)
    return [(s, wert(f, s, var)) for s in nullstellen(abl, var, links, rechts)
            if _wechsel(abl, s, var) in ((1, -1), (-1, 1))]


def tangente(f, stelle, var=x):
    return sp.expand(wert(sp.diff(f, var), stelle, var) * (var - stelle) + wert(f, stelle, var))


def normale(f, stelle, var=x):
    return sp.expand(-(var - stelle) / wert(sp.diff(f, var), stelle, var) + wert(f, stelle, var))


def integral(f, unten, oben, var=x):
    """Bestimmtes Integral, exakt und numerisch verglichen (Parameter: nur exakt)."""
    exakt = sp.simplify(sp.integrate(f, (var, unten, oben)))
    if not (sp.sympify(f).free_symbols - {var}) and not exakt.free_symbols and exakt.is_finite:
        num = mpmath.quad(sp.lambdify(var, f, "mpmath"), [mpmath.mpf(str(sp.N(g, 20))) if g not in (oo, -oo) else g * mpmath.inf if g == oo else -mpmath.inf for g in (unten, oben)])
        assert abs(num - mpmath.mpf(str(sp.N(exakt, 20)))) < 1e-5 * max(1, abs(num)), f"{f}: {exakt} gegen {num}"
    return exakt


def flaeche(f, unten, oben, var=x):
    """Flächeninhalt zwischen Graph und x-Achse, an Vorzeichenwechseln geteilt."""
    grenzen = [sp.sympify(unten), *[s for s in nullstellen(f, var, unten, oben) if unten < s < oben], sp.sympify(oben)]
    return sp.simplify(sum(sp.Abs(integral(f, p, q_, var)) for p, q_ in zip(grenzen, grenzen[1:])))


def grenzwert(f, stelle, var=x, seite="+"):
    return sp.limit(f, var, stelle) if stelle in (oo, -oo) else sp.limit(f, var, stelle, seite)


def identisch(f, g) -> bool:
    return gleich(f, g)
