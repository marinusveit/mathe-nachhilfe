"""Rechnungen zu pruefungen/probe/probepruefung_1.md, allein aus dem Aufgabentext."""
from pathlib import Path

from rechnen import *

blatt = Blatt("probepruefung_1")

FA1, FA4, FB = (blatt.gegeben(nr, "f") for nr in ("A1", "A4", "B1"))
FK = blatt.gegeben("A2", "f_k")
FA = blatt.gegeben("B1j", "f_a")
STAMM = blatt.gegeben("B1c", "F")


def definitionsbereich(bedingung):
    m_ = sp.solve_univariate_inequality(bedingung, x, relational=False)
    return intervall(m_.start, m_.end, not m_.left_open, not m_.right_open)


@blatt("A1a")
def _():
    (argument,) = [g.args[0] for g in FA1.atoms(sp.log)]
    d = definitionsbereich(argument > 0)
    stellen = nullstellen(FA1, x, d.teile[0].links + R(1, 1000), 50)
    assert len(stellen) == 1 and argument.subs(x, stellen[0]) > 0
    return [d, stellen]


@blatt("A1b")
def _():
    (stelle,) = nullstellen(FA1, x, R(1501, 1000), 50)
    return tangente(FA1, stelle)


@blatt("A2a")
def _():
    blatt.enthaelt("A2", "$k > 0$")
    lsg = sp.solve(FK, x)
    assert len(lsg) == 2 and all(nullstellen(FK.subs(k, w)) == sorted(s.subs(k, w) for s in lsg) for w in (1, 3))
    return lsg


@blatt("A2b")
def _():
    blatt.enthaelt("A2b", "Inhalt $36$")
    bilanz = integral(FK, 0, k)
    assert all(flaeche(FK.subs(k, w), 0, w) == -bilanz.subs(k, w) for w in (1, 3))  # Graph unterhalb der x-Achse
    lsg = [w for w in nullstellen(-bilanz - 36, k) if w > 0]
    assert len(lsg) == 1 and flaeche(FK.subs(k, lsg[0]), 0, lsg[0]) == 36
    return lsg


def _ungerade():
    """Punktsymmetrische Funktion mit freien Koeffizienten und dem gegebenen Integral."""
    blatt.enthaelt("A3", "symmetrisch bezüglich des Koordinatenursprungs", r"\int_0^3 f(x)\,\mathrm{d}x = 4")
    c1, c3, c5 = sp.symbols("c1 c3 c5", real=True)
    f = c1 * x + c3 * x**3 + c5 * x**5
    (lsg,) = sp.solve(integral(f, 0, 3) - 4, c1)
    return f.subs(c1, lsg)


@blatt("A3a")
def _():
    blatt.enthaelt("A3a", r"\int_{-3}^{3} f(x)", r"\int_{-3}^{0} f(x)")
    f = _ungerade()
    ganz, links = integral(f, -3, 3), integral(f, -3, 0)
    assert not ganz.free_symbols and not links.free_symbols
    return [Als(ganz, r"_\{-3\}\^\{3\}"), Als(links, r"_\{-3\}\^\{0\}")]


@blatt("A3b")
def _():
    blatt.enthaelt("A3b", r"J(x) = \int_0^x f(t)\,\mathrm{d}t", "symmetrisch bezüglich der $y$-Achse")
    j = integral(_ungerade().subs(x, t), 0, x, t)
    # allgemein: J(x) - J(-x) hat die Ableitung f(x) + f(-x) = 0 und bei 0 den Wert 0
    f = _ungerade()
    assert sp.expand(f + f.subs(x, -x)) == 0 and j.subs(x, 0) == 0
    return Aussage(sp.expand(j - j.subs(x, -x)) == 0)


@blatt("A4a")
def _():
    blatt.enthaelt("A4", r"$x \in [0;4]$", r"um die $x$-Achse")
    assert nullstellen(FA4, x, 0, 4) == [4] and FA4.subs(x, 0) > 0
    return pi * integral(FA4**2, 0, 4)


@blatt("A4b")
def _():
    blatt.enthaelt("A4b", r"$(c \mid 0)$", "$0 < c < 4$", "gleichem Volumen")
    links, rechts = (pi * integral(FA4**2, *g) for g in ((0, c), (c, 4)))
    lsg = [w for w in nullstellen(links - rechts, c) if 0 < w < 4]
    assert len(lsg) == 1
    return lsg


@blatt("B1a")
def _():
    return [nullstellen(FB), Grenzfall(r"-\infty", grenzwert(FB, -oo)), Grenzfall(r"\infty", grenzwert(FB, oo))]


@blatt("B1b")
def _():
    ((art, punkt),) = extrema(FB)
    assert art == "H"
    return hoch(punkt)


@blatt("B1c")
def _():
    blatt.enthaelt("B1c", "zwei Dezimalen")
    assert identisch(STAMM.diff(x), FB)
    (links,) = nullstellen(FB)
    assert links < 0 < FB.subs(x, 0)
    inhalt = flaeche(FB, links, 0)
    assert gleich(inhalt, STAMM.subs(x, 0) - STAMM.subs(x, links))
    return Gerundet(inhalt, 2)


@blatt("B1d")
def _():
    blatt.enthaelt("B1d", r"$x \geq -1$")
    assert nullstellen(FB) == [-1] and FB.subs(x, 0) > 0  # rechts von -1 oberhalb der x-Achse
    inhalt = integral(FB, -1, oo)
    assert inhalt.is_finite
    return inhalt


@blatt("B1e")
def _():
    blatt.enthaelt("B1e", "Stelle $3$")
    ((stelle, _),) = wendepunkte(FB)
    assert stelle == 3
    return wende(stelle)


@blatt("B1f")
def _():
    blatt.enthaelt("B1", r"$0 \leq x \leq 12$", "Kubikmetern pro Stunde", "Zeit in Stunden")
    ((_, (stelle, hoechst)),) = extrema(FB, x, 0, 12)
    assert hoechst > FB.subs(x, 0) and hoechst > FB.subs(x, 12)
    return [Als(FB.subs(x, 0), danach="^ Kubikmeter pro Stunde"), Als(stelle, danach="^ Stunde"), Als(Gerundet(hoechst, 2), danach="^ Kubikmetern pro Stunde am größten")]


@blatt("B1g")
def _():
    blatt.enthaelt("B1g", "auf Stunden genau", "kleiner als $1$ Kubikmeter")
    blatt.enthaelt("B1", "probe1_b1.png")
    zeichnung = (Path(__file__).parents[1] / "assets/bilder_probe.py").read_text(encoding="utf-8")
    assert identisch(sp.sympify("4 * (x + 1) * exp(-0.5 * x)", locals={"x": x}), FB) and "4 * (x + 1) * np.exp(-0.5 * x)" in zeichnung
    (stelle,) = vorzeichenwechsel(FB - 1, x, 0.0, 12.0)
    assert FB.subs(x, 0) > 1 > FB.subs(x, 12)
    return Als(Gerundet(sp.Float(stelle), 0), danach="^ Stunden")


@blatt("B1h")
def _():
    blatt.enthaelt("B1h", "eine Dezimale", "ersten sechs Stunden")
    return Als(Gerundet(integral(FB, 0, 6), 1), danach="^ Kubikmeter(?! pro)")


@blatt("B1i")
def _():
    blatt.enthaelt("B1i", "konstant $2$ Kubikmeter", "$x > 1$", "$f(x) = 2$", "$g(x) = f(x) - 2$", "ersten Schritt", "Startwert $5$", "zwei Dezimalen")
    g = FB - 2
    (stelle,) = vorzeichenwechsel(g, x, 0.0, 12.0)  # Volumen steigt bis dahin und fällt danach
    assert stelle > 1 and g.subs(x, 0) > 0 > g.subs(x, 12)
    schritt = 5 - wert(g, 5) / wert(g.diff(x), 5)
    assert abs(float(schritt) - stelle) < 0.005
    return Als(Gerundet(schritt, 2), "x_1")


@blatt("B1j")
def _():
    (stelle,) = sp.solve(FA.diff(x), x)
    for w in (-2, 0, 1, 3):
        assert hochpunkte(FA.subs(a, w)) == [(stelle.subs(a, w), wert(FA.subs(a, w), stelle.subs(a, w)))]
        assert len(extrema(FA.subs(a, w))) == 1
    (parameter,) = sp.solve(x - stelle, a)
    return sp.simplify(FA.subs(a, parameter))
