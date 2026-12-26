"""Prüft die Rezepte: Gleichungsketten, Verweise und die Rechenbeispiele, die sich nachrechnen lassen.

Merkregeln und Fließtext prüft das Skript nicht, die liest ein Mensch.
"""
import re

import pytest
import sympy as sp

import blatt as bl
from latex_werte import kettenfehler
from rechnen import R, extrema, integral, nullstellen, tangente, wert, x

REZEPTE = sorted((bl.WURZEL / "rezepte").glob("*.md"))
TEXTE = [*REZEPTE, bl.WURZEL / "cheatsheets/analysis.md"]
alle = pytest.mark.parametrize("pfad", TEXTE, ids=lambda p: p.stem)


def _rezept(nummer: str) -> str:
    (pfad,) = [p for p in REZEPTE if p.name.startswith(nummer + "_")]
    return pfad.read_text(encoding="utf-8")


def _formeln(text: str) -> list[str]:
    """Formeln in der Schreibweise der Aufgabenblätter (Rezepte setzen e und dx kursiv)."""
    aus = []
    for formel in bl.formeln(text):
        for stueck in re.split(r"\\q?quad|\\;", formel):
            if r"\%" in stueck or "^{-1}(" in stueck:  # Prozentwerte und Umkehrfunktionen liest der Termleser nicht
                continue
            stueck = re.sub(r"(?<![a-zA-Z\\])e(?=\^)", r"\\mathrm{e}", stueck)
            aus.append(re.sub(r"\\,d([xyt])", r"\\,\\mathrm{d}\1", stueck))
    return aus


@alle
def test_rechenketten(pfad):
    fehler = [f for formel in _formeln(pfad.read_text(encoding="utf-8")) for f in kettenfehler(formel)[1]]
    assert not fehler, "\n".join(fehler)


@alle
def test_verweise(pfad):
    for ziel in re.findall(r"\]\((?!https?:)([^)#]+)", pfad.read_text(encoding="utf-8")):
        assert (pfad.parent / ziel).exists(), f"Verweis ins Leere: {ziel}"


def test_falsche_kette_faellt_auf():
    assert kettenfehler(_formeln(r"$A = \left[4x - \tfrac{1}{3}x^3\right]_{-2}^2 = \tfrac{31}{3}$")[0])[1]


def test_beispiel_04_reihenfolge():
    text = _rezept("04")
    assert r"$f(2x - 6) = f(2 \cdot (x - 3))$" in text and sp.expand(2 * (x - 3) - (2 * x - 6)) == 0
    stelle = sp.solve(2 * x - 6 - 4, x)  # wohin wandert der Punkt mit x_0 = 4?
    assert stelle == [5] and r"$\tfrac{4 + 6}{2} = 5$" in text


def test_beispiel_06_gemeinsamer_punkt():
    k1, k2 = sp.symbols("k1 k2", real=True)
    schar = lambda k: x**2 - k * x + k
    assert r"f_k(x) = x^2 - kx + k" in _rezept("06") and r"$(1 \mid 1)$" in _rezept("06")
    assert sp.expand(schar(k1) - schar(k2) - (k1 - k2) * (1 - x)) == 0 and wert(schar(k1), 1) == 1


def test_beispiele_08_parameter_und_integralfunktion():
    text = _rezept("08")
    assert integral(4 - x**2, -2, 2) == R(32, 3) and r"k = \tfrac{3}{4}" in text and R(32, 3) * R(3, 4) == 8
    f = 2 * x - 4
    J = sp.integrate(f, x) - sp.integrate(f, x).subs(x, 1)
    assert "= x^2 - 4x + 3$" in text and sp.expand(J - (x**2 - 4 * x + 3)) == 0
    assert nullstellen(J) == [1, 3] and [(a, p[0]) for a, p in extrema(J)] == [("T", 2)]


def test_beispiel_10_tangente_trifft_graphen_erneut():
    f = x**3 - x**2
    assert "$f(x) = x^3 - x^2$" in _rezept("10")
    assert tangente(f, 0) == 0 and nullstellen(f) == [0, 1]


def test_beispiele_13_umkehrfunktion():
    text, f = _rezept("13"), x**3 + x
    assert "$f(x) = x^3 + x$" in text and wert(f, 1) == 2
    assert 1 / wert(f.diff(x), 1) == R(1, 4) and r"'(2) = \tfrac{1}{4}$" in text
    assert nullstellen(x**2 - x) == [0, 1]
    assert (3 - x).subs(x, 3 - x) == x  # f(x) = 3 - x ist ihre eigene Umkehrfunktion


def test_beispiel_14_musterabitur():
    y = sp.Symbol("y", positive=True)
    (radius,) = [s for s in sp.solve(x**2 / 4 - y, x) if s.is_positive]
    assert sp.simplify(radius**2) == 4 * y and sp.pi * sp.integrate(radius**2, (y, 0, 1)) == 2 * sp.pi
    assert r"\left[2y^2\right]_0^1 = 2\pi" in _rezept("14")


def test_regel_15_unendlich_und_polstelle():
    for p in (R(1, 2), 1, 2):
        assert (integral(x**-p, 1, sp.oo) != sp.oo) == (p > 1)
        assert (sp.limit(sp.integrate(x**-p, x), x, 0, "+") not in (sp.oo, -sp.oo)) == (p < 1)


def test_regel_16_einfache_verkettung():
    g = sp.exp(x) * x**3
    assert sp.expand(g.subs(x, 2 * x).diff(x, 2) - 4 * g.diff(x, 2).subs(x, 2 * x)) == 0


def test_beispiel_19_newton():
    text, f = _rezept("19"), x**3 + x - 1
    schritt = lambda s: s - wert(f, s) / wert(f.diff(x), s)
    x1 = schritt(sp.Integer(1))
    x2 = schritt(x1)
    assert x1 == R(3, 4) and f"{float(x2):.3f}".replace(".", "{,}") in text
    assert abs(float(f.subs(x, R(686, 1000))) - 0.009) < 5e-4 and r"$f(0{,}686) \approx 0{,}009$" in text
