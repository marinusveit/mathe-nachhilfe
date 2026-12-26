"""Rechenhelfer für die Prüfskripte: exakt mit SymPy, dazu eine numerische Gegenprobe.

Ein Prüfskript liest die Angaben aus dem Aufgabenblatt (`gegeben`, `enthaelt`), rechnet selbst und
gibt die gefragten Ergebnisse zurück. Es enthält keine Ergebnisse aus dem Lösungsblatt.
"""
from __future__ import annotations

import functools
import re
from dataclasses import dataclass

import mpmath
import sympy as sp

import blatt as bl
from latex_werte import (Menge, Naeherung, abgeschlossen, definitionen, gleich, intervall, offen,  # noqa: F401
                         reell_ohne, saeubern, sym, term, werte)

x, t, k, a, b, c, u, v, r, h, m, n, q, z = map(sym, "x t k a b c u v r h m n q z".split())
pi, E, oo = sp.pi, sp.E, sp.oo
sqrt, exp, ln, sin, cos, R, S = sp.sqrt, sp.exp, sp.ln, sp.sin, sp.cos, sp.Rational, sp.S


# --------------------------------------------------------------------------- erwartete Ergebnisse

@dataclass(frozen=True)
class Als:
    """Wert mit Bedeutung: `davor` muss zwischen der vorigen Formel und dem Wert (oder in der Formel
    selbst) stehen, `danach` direkt hinter der Formel, `nicht` darf davor nicht stehen (Muster)."""

    wert: object
    davor: str = ""
    nicht: str = ""
    danach: str = ""


@dataclass(frozen=True)
class Grenzfall:
    """Grenzwert mit Stelle in LaTeX: Grenzfall(r"-\\infty", 0), Grenzfall("0^+", oo), Grenzfall("2", 5).

    `ordnung` ist die Zahl der Ableitungsstriche an der Funktion: Grenzfall("0^+", oo, 1) für f'."""

    stelle: str
    wert: object
    ordnung: int = 0


@dataclass(frozen=True)
class Gerundet:
    """Näherungswert mit genau so vielen Nachkommastellen, wie die Aufgabe verlangt."""

    wert: object
    stellen: int


@dataclass(frozen=True)
class Aussage:
    """Urteil über eine Behauptung: die Ergebniszeile muss „wahr" oder „falsch" sagen."""

    wahr: bool


@dataclass(frozen=True)
class Begruendung:
    """Reiner Text. Das Skript prüft nur die Fakten dahinter, den Wortlaut prüft ein Mensch."""


def _art(davor: str, nicht: str):
    return lambda wert, danach="": Als(wert, davor, nicht, danach)


_H, _T = r"Hochpunkt|(?<![a-zA-Z])H(?![a-zA-Z])", r"Tiefpunkt|(?<![a-zA-Z])T(?![a-zA-Z])"
hoch, tief = _art(_H, _T), _art(_T, _H)
wende = _art(r"Wende|Terrassen|(?<![a-zA-Z])W(?![a-zA-Z])", f"{_H}|{_T}")
steigt, faellt = _art("steig", "fall|fäll"), _art("fall|fäll", "steig")
linksgekruemmt, rechtsgekruemmt = _art("linksgekrümmt", "rechtsgekrümmt"), _art("rechtsgekrümmt", "linksgekrümmt")
maximum, minimum = _art("Maxim|maxim|größte|höchste", "Minim|minim|kleinste|niedrigste"), _art("Minim|minim|kleinste|niedrigste|tiefste", "Maxim|maxim|größte|höchste")


# --------------------------------------------------------------------------- Zugriff auf das Aufgabenblatt

BLAETTER: dict[str, "Blatt"] = {}


def _steht_in(stueck: str, text: str) -> bool:
    """Teiltext, der keine Zahl anschneidet: „f(x) = 1" steht nicht in „f(x) = 10" oder „f(x) = 1{,}5"."""
    vorn = r"(?<!\d)(?<!\d\{,\})" if stueck[:1].isdigit() else ""
    hinten = r"(?!\d|\{,\}\d)" if stueck[-1:].isdigit() else ""
    return bool(re.search(vorn + re.escape(stueck) + hinten, text))


class Blatt:
    """Rechnungen zu einem Blatt: `@blatt("3b")` vor einer Funktion, die die Ergebnisse liefert."""

    def __init__(self, name: str):
        assert name not in BLAETTER, f"{name} doppelt"
        BLAETTER[name] = self
        pfad = {n: auf for n, auf, _ in bl.blattpaare()}[name]
        self.aufgaben = {a.nummer: a for a in bl.aufgaben(pfad)}
        self.eintraege: dict[str, object] = {}
        self.gelesen: dict[str, set[str]] = {nr: set() for nr in self.aufgaben}

    def __call__(self, schluessel: str):
        def merken(fn):
            assert schluessel not in self.eintraege, f"{schluessel} doppelt"
            self.eintraege[schluessel] = functools.cache(fn)
            return fn
        return merken

    def _nummer(self, stelle: str) -> tuple[str, str]:
        m = re.fullmatch(r"([A-Z]?\d+)([a-z]?)", stelle)
        return m.group(1), m.group(2)

    def text(self, stelle: str) -> str:
        nr, teil = self._nummer(stelle)
        aufgabe = self.aufgaben[nr]
        return bl.teiltext(aufgabe.text, teil) if teil else aufgabe.text

    def gegeben(self, stelle: str, name: str):
        """Funktionsterm aus dem Aufgabentext, etwa gegeben("5", "f") oder gegeben("9", "f_a")."""
        nr, _ = self._nummer(stelle)
        for formel in bl.formeln(self.text(stelle)):
            gefunden = definitionen([formel])
            if name in gefunden:
                self.gelesen[nr].add(formel)
                return gefunden[name][1]
        raise AssertionError(f"kein Term {name} in Aufgabe {stelle}")

    def enthaelt(self, stelle: str, *stuecke: str) -> None:
        """Stellt sicher, dass die Angaben, mit denen gerechnet wird, so im Aufgabentext stehen."""
        nr, _ = self._nummer(stelle)
        text = self.text(stelle)
        for stueck in stuecke:
            assert _steht_in(stueck, text), f"Aufgabe {stelle} enthält nicht mehr {stueck!r}"
            teile = bl.formeln(stueck) or [stueck]
            self.gelesen[nr] |= {f for f in bl.formeln(text) if any(_steht_in(teil, f) for teil in teile)}

    def ungelesen(self) -> list[str]:
        """Formeln mit Zahlen oder Gleichungen, die keine Rechnung gelesen hat."""
        return [f"{nr}: {f}" for nr, aufgabe in self.aufgaben.items() for f in bl.formeln(aufgabe.text)
                if re.search(r"\d|=", re.sub(r"_\{?\w+\}?", "", f)) and f not in self.gelesen[nr]]


# --------------------------------------------------------------------------- Rechnen

def wert(f, stelle, var=x):
    return sp.simplify(sp.sympify(f).subs(var, stelle))


def _funktion(f, var):
    fn = sp.lambdify(var, f, "mpmath")

    def y(p):
        try:
            w = fn(mpmath.mpf(p))
        except (ZeroDivisionError, ValueError):
            return None
        return None if abs(mpmath.im(w)) > 1e-12 else mpmath.re(w)
    return y


def vorzeichenwechsel(f, var, links, rechts, schritte=4000) -> list[float]:
    """Stellen mit Vorzeichenwechsel, rein numerisch durch Halbieren; Polstellen zählen nicht."""
    y, breite, stellen, vorher = _funktion(f, var), (rechts - links) / schritte, [], None
    for i in range(schritte + 1):
        p = links + i * breite + breite * 0.01234567
        yp = y(p) if p < rechts else None
        if yp is not None and vorher is not None and yp * vorher[1] < 0:
            l, r_ = mpmath.mpf(vorher[0]), mpmath.mpf(p)
            for _ in range(45):
                mitte = (l + r_) / 2
                ym = y(mitte)
                if ym is None or ym == 0:
                    break
                l, r_ = (mitte, r_) if ym * vorher[1] > 0 else (l, mitte)
            ym = y(mitte)
            if ym is not None and abs(ym) <= max(abs(yp), abs(vorher[1])):
                stellen.append(float(mitte))
        vorher = (p, yp) if yp else None
    return stellen


def nullstellen(f, var=x, links=None, rechts=None) -> list:
    """Alle reellen Nullstellen, sortiert und numerisch gegengeprüft.

    Ohne Grenzen auf ganz R (die numerische Probe läuft dann auf [-60;60]); periodische Terme
    brauchen Grenzen. Grenzen gehören dazu.
    """
    bereich = S.Reals if links is None and rechts is None else sp.Interval(-oo if links is None else links, oo if rechts is None else rechts)
    menge = sp.solveset(sp.sympify(f), var, bereich)
    if not isinstance(menge, sp.FiniteSet) and menge is not S.EmptySet:
        raise AssertionError(f"nicht exakt lösbar, von Hand rechnen: {f} -> {menge}")
    loesungen = sorted(menge, key=lambda w: float(w))
    lo = -60.0 if links in (None, -oo) else float(links)
    ro = 60.0 if rechts in (None, oo) else float(rechts)
    for p in vorzeichenwechsel(f, var, lo, ro):
        assert any(abs(float(w) - p) < 1e-6 * max(1, abs(p)) for w in loesungen), f"Vorzeichenwechsel bei {p} fehlt in {loesungen}"
    return loesungen


def _wechsel(f, stelle, var, nachbarn) -> tuple[int, int]:
    y = _funktion(f, var)
    s = mpmath.mpf(str(sp.N(stelle, 30)))
    d = min([mpmath.mpf("1e-3"), *[abs(s - mpmath.mpf(str(sp.N(g, 30)))) / 3 for g in nachbarn if g != stelle]])
    zeichen = lambda w: 0 if w is None or w == 0 else 1 if w > 0 else -1
    return zeichen(y(s - d)), zeichen(y(s + d))


def extrema(f, var=x, links=None, rechts=None) -> list[tuple[str, tuple]]:
    """[('H'|'T', (x, y)), ...] über den Vorzeichenwechsel von f'; Randpunkte zählen nicht."""
    aus, abl = [], sp.diff(f, var)
    stellen = nullstellen(abl, var, links, rechts)
    for s in stellen:
        if s in (links, rechts):
            continue
        art = {(1, -1): "H", (-1, 1): "T"}.get(_wechsel(abl, s, var, stellen))
        if art:
            aus.append((art, (s, wert(f, s, var))))
    return aus


def hochpunkte(f, *args, **kw) -> list:
    return [p for art, p in extrema(f, *args, **kw) if art == "H"]


def tiefpunkte(f, *args, **kw) -> list:
    return [p for art, p in extrema(f, *args, **kw) if art == "T"]


def wendepunkte(f, var=x, links=None, rechts=None) -> list:
    abl = sp.diff(f, var, 2)
    stellen = nullstellen(abl, var, links, rechts)
    return [(s, wert(f, s, var)) for s in stellen if _wechsel(abl, s, var, stellen) in ((1, -1), (-1, 1))]


def tangente(f, stelle, var=x):
    return sp.expand(wert(sp.diff(f, var), stelle, var) * (var - stelle) + wert(f, stelle, var))


def normale(f, stelle, var=x):
    return sp.expand(-(var - stelle) / wert(sp.diff(f, var), stelle, var) + wert(f, stelle, var))


def integral(f, unten, oben, var=x):
    """Bestimmtes oder uneigentliches Integral, exakt und numerisch verglichen (Parameter: nur exakt).

    Divergente Integrale liefern oo oder -oo."""
    f = sp.sympify(f)
    exakt = sp.simplify(sp.integrate(f, (var, unten, oben)))
    assert not exakt.has(sp.nan, sp.zoo, sp.Integral), f"Integral von {f} nicht bestimmbar: {exakt}"
    if (f.free_symbols - {var}) or exakt.free_symbols or exakt in (oo, -oo):
        return exakt
    zahl = lambda g: mpmath.inf if g == oo else -mpmath.inf if g == -oo else mpmath.mpf(str(sp.N(g, 20)))
    lo, ro = zahl(unten), zahl(oben)
    knicke = sorted({mpmath.mpf(p) for g in (f, sp.diff(f, var)) for p in vorzeichenwechsel(g, var, max(float(lo), -60.0), min(float(ro), 60.0), 400)})
    num = mpmath.quad(sp.lambdify(var, f, "mpmath"), [lo, *knicke, ro])
    assert abs(num - zahl(exakt)) < 1e-5 * max(1, abs(num)), f"{f}: {exakt} gegen {num}"
    return exakt


def flaeche(f, unten, oben, var=x):
    """Flächeninhalt zwischen Graph und x-Achse, an Vorzeichenwechseln geteilt (f stetig)."""
    assert float(unten) < float(oben), "Grenzen vertauscht"
    grenzen = [sp.sympify(unten), *[s for s in nullstellen(f, var, unten, oben) if unten < s < oben], sp.sympify(oben)]
    return sp.simplify(sum(sp.Abs(integral(f, p, q_, var)) for p, q_ in zip(grenzen, grenzen[1:])))


def grenzwert(f, stelle, var=x, seite="+"):
    return sp.limit(f, var, stelle) if stelle in (oo, -oo) else sp.limit(f, var, stelle, seite)


def identisch(f, g) -> bool:
    """Gleiche Terme: an Zufallsstellen und, wenn SymPy es schafft, auch symbolisch."""
    return gleich(f, g) and sp.simplify(sp.sympify(f) - g).equals(0) is not False
