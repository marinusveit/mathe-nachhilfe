"""Rechnungen zu aufgaben/18_wertebereich.md, allein aus Aufgabentext und gezeichneter Kurve."""
from ablesen import *
from rechnen import *

blatt = Blatt("18_wertebereich")
REELL = sp.Interval(-oo, oo)

F5, F6, F7, F11 = (blatt.gegeben(nr, "f") for nr in ("5", "6", "7", "11"))
V8 = blatt.gegeben("8", "v")


def bereich(f, d=REELL, var=x):
    return als_menge(wertemenge(f, d, var))


@blatt("1a")
def _():
    return bereich(blatt.gegeben("1a", "f"))


@blatt("1b")
def _():
    return bereich(blatt.gegeben("1b", "g"))


@blatt("1c")
def _():
    f = blatt.gegeben("1c", "h")
    assert identisch(f.subs(x, x + 2 * pi), f)  # eine Periode genügt
    return bereich(f, sp.Interval(0, 2 * pi))


@blatt("1d")
def _():
    return bereich(blatt.gegeben("1d", "k"), sp.Interval.open(0, oo))


def _f2():
    blatt.enthaelt("2", "$]-3;3]$", r"$(-3 \mid 5)$ gehört nicht", r"$(3 \mid -1)$ gehört dazu", r"$(1 \mid -3)$")
    f, (lo, hi) = kurven("18")["2_f"], bildkonstante("18", "D_2")
    assert (lo, hi) == (-3, 3) and wert(f, -3) == 5 and wert(f, 3) == -1 and tiefpunkte(f) == [(1, -3)]
    return f, sp.Interval.Lopen(lo, hi)


@blatt("2a")
def _():
    return bereich(*_f2())


@blatt("2b")
def _():
    blatt.enthaelt("2b", "$f(x) = c$", "genau zwei Lösungen")
    f, d = _f2()
    ((_, tief1),) = extrema(f)
    links = wertemenge(f, sp.Interval.open(d.start, tief1[0]))
    rechts = wertemenge(f, sp.Interval.Lopen(tief1[0], d.end))
    beide = links.intersect(rechts)  # auf beiden Ästen streng monoton, der Tiefpunkt zählt nur einmal
    anzahl = lambda w: len([s for s in sp.solveset(f - w, x, S.Reals) if s in d])
    assert [anzahl(w) for w in (-4, -3, -2, -1, R(-1, 2), 4, 5)] == [0, 1, 2, 2, 1, 1, 0]
    return als_menge(beide)


@blatt("3a")
def _():
    f = blatt.gegeben("3a", "f")
    blatt.enthaelt("3a", "$[-4;4]$")
    assert identisch(f, aus_text(blatt, "3", "x^3 - 3x^2 - 9x + 5"))
    return bereich(f, sp.Interval(-4, 4))


@blatt("3b")
def _():
    return bereich(blatt.gegeben("3b", "g"))


@blatt("4a")
def _():
    return bereich(blatt.gegeben("4a", "f"))


@blatt("4b")
def _():
    blatt.enthaelt("4b", "[-3;3]")
    g = blatt.gegeben("4b", "g")
    assert sp.solveset(sp.expand(g**2) >= 0, x, S.Reals) == sp.Interval(-3, 3)
    return bereich(g, sp.Interval(-3, 3))


@blatt("4c")
def _():
    return bereich(blatt.gegeben("4c", "h"))


@blatt("5a")
def _():
    return bereich(F5)


@blatt("5b")
def _():
    blatt.enthaelt("5b", "$f(x) = c$")
    ((art, p),) = extrema(F5)
    rechts = grenzwert(F5, oo)
    assert art == "H" and grenzwert(F5, -oo) == -oo and rechts < p[1]
    anzahl = lambda w: len(vorzeichenwechsel(F5 - w, x, -30.0, 60.0))
    mitte = (rechts + p[1]) / 2
    assert [anzahl(w) for w in (rechts - 2, rechts, mitte, p[1] + 1)] == [1, 1, 2, 0]
    eine = lambda w: Als(w, "genau eine |und für", "keine|zwei")
    return [Als(offen(p[1], oo), "keine"), eine(p[1]), eine(intervall(-oo, rechts, False, True)), Als(offen(rechts, p[1]), "genau zwei ")]


@blatt("6a")
def _():
    blatt.enthaelt("6", r"$\mathbb{R} \setminus \{1\}$")
    assert sp.singularities(F6, x) == {1}
    (h1,), (t1,) = hochpunkte(F6), tiefpunkte(F6)
    return [hoch(h1), tief(t1)]


@blatt("6b")
def _():
    menge = sp.Union(wertemenge(F6, sp.Interval.open(-oo, 1)), wertemenge(F6, sp.Interval.open(1, oo)))
    return [Grenzfall(r"-\infty", grenzwert(F6, -oo)), Grenzfall(r"\infty", grenzwert(F6, oo)),
            Grenzfall("1^-", grenzwert(F6, 1, seite="-")), Grenzfall("1^+", grenzwert(F6, 1)), als_menge(menge)]


@blatt("7a")
def _():
    blatt.enthaelt("7a", r"$[1;\mathrm{e}]$", r"$[1;\mathrm{e} + 1]$")
    assert wertemenge(F7, sp.Interval(1, E)) == sp.Interval(1, E + 1)
    assert sp.solveset(F7.diff(x) > 0, x, sp.Interval.open(0, oo)) == sp.Interval.open(0, oo)
    assert "streng monoton steigend" in wortlaut("18_wertebereich", "7a")
    return Begruendung()


@blatt("7b")
def _():
    return bereich(F7, sp.Interval.open(0, oo))


@blatt("8a")
def _():
    blatt.enthaelt("8", r"$t \geq 0$", "Metern pro Sekunde")
    assert V8.diff(t).is_positive
    return bereich(V8, sp.Interval(0, oo), t)


@blatt("8b")
def _():
    blatt.enthaelt("8b", r"$50\,\frac{\mathrm{m}}{\mathrm{s}}$", "irgendwann genau")
    assert (50 - V8).simplify().is_positive and grenzwert(V8, oo, t) == 50
    return Aussage(False)


@blatt("8c")
def _():
    blatt.enthaelt("8c", "$15$ Sekunden", r"$0 \leq t \leq 15$", "exakten Grenzen", "eine Dezimale")
    menge = wertemenge(V8, sp.Interval(0, 15), t)
    return [maximum(Gerundet(menge.end, 1)), als_menge(menge)]  # Menge zuletzt: latex_werte.gleich verträgt Menge gegen Näherung nicht


def _scheitel9():
    fa = blatt.gegeben("9", "f_a")
    (stelle,) = sp.solve(fa.diff(x), x)
    assert fa.diff(x, 2) > 0
    return sp.expand(fa.subs(x, stelle))


@blatt("9a")
def _():
    return intervall(_scheitel9(), oo, True, False)


@blatt("9b")
def _():
    blatt.enthaelt("9b", r"$[2;\infty[$")
    return nullstellen(_scheitel9() - 2, a)


@blatt("9c")
def _():
    blatt.enthaelt("9c", r"$[3;\infty[$")
    assert not nullstellen(_scheitel9() - 3, a) and hochpunkte(_scheitel9(), a)[0][1] < 3
    return Begruendung()


@blatt("10a")
def _():
    blatt.enthaelt("10a", "$[0;1]$", "$s(x) = f(x) + g(x)$", "$[0;2]$")
    f, g = sin(x)**2, cos(x)**2
    periode = sp.Interval(0, pi)
    assert wertemenge(f, periode) == wertemenge(g, periode) == sp.Interval(0, 1) and sp.simplify(f + g) == 1
    return Aussage(False)


@blatt("10b")
def _():
    blatt.enthaelt("10b", "$[-2;3]$", r"$b(x) = \lvert f(x) \rvert$", "$[0;3]$")
    # der Betrag bildet alle Werte aus [-2;3] ab, die Funktion selbst spielt keine Rolle
    negativ, positiv = sp.Interval(-2, 0), sp.Interval(0, 3)
    gespiegelt_ = sp.Interval(-negativ.end, -negativ.start)
    assert sp.Union(gespiegelt_, positiv) == sp.Interval(0, 3)
    return Aussage(True)


@blatt("11a")
def _():
    blatt.enthaelt("11a", r"$f'(x) = -(x - 1)^2 \cdot \mathrm{e}^{-x}$")
    assert identisch(F11.diff(x), term(r"-(x - 1)^2 \cdot \mathrm{e}^{-x}"))
    return bereich(sp.factor(F11.diff(x)))


@blatt("11b")
def _():
    blatt.enthaelt("11b", r"$f''(x) = (x - 1) \cdot (x - 3) \cdot \mathrm{e}^{-x}$", "genau drei Stellen")
    assert identisch(F11.diff(x, 2), term(r"(x - 1) \cdot (x - 3) \cdot \mathrm{e}^{-x}"))
    f1 = sp.factor(F11.diff(x))
    (h1,), (t1,) = hochpunkte(f1), tiefpunkte(f1)
    assert grenzwert(f1, -oo) == -oo and grenzwert(f1, oo) == 0 == h1[1]
    anzahl = lambda w: len(vorzeichenwechsel(f1 - w, x, -10.0, 60.0))
    assert [anzahl(w) for w in (2 * t1[1], t1[1] / 2, h1[1] + 1)] == [1, 3, 0]
    return offen(t1[1], h1[1])
