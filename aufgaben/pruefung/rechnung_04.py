"""Rechnungen zu aufgaben/04_graphentransformationen.md, allein aus Aufgabentext und gezeichneten Kurven."""
from ablesen import *
from rechnen import *

NAME = "04_graphentransformationen"
blatt = Blatt(NAME)
K = kurven("04")
SCHIEB = "schieb|schob"


def _bild(stelle, name, punkt):
    kx, dx, ky, dy = abbildung(blatt, stelle, name)
    return (kx * punkt[0] + dx, ky * punkt[1] + dy), ky


def _extrempunkt(stelle, name, art, punkt):
    p, ky = _bild(stelle, name, punkt)
    return hoch(p) if (art == "H") == (ky > 0) else tief(p)


def _aufgabe1(teil, name):
    blatt.enthaelt("1", r"Hochpunkt $H(4 \mid 6)$")
    return _extrempunkt(f"1{teil}", name, "H", (4, 6))


@blatt("1a")
def _():
    return _aufgabe1("a", "g")


@blatt("1b")
def _():
    return _aufgabe1("b", "h")


@blatt("1c")
def _():
    return _aufgabe1("c", "k")


def _wurzel(teil, name):
    """Term, Definitionsbereich und Transformation (kx, dx, ky, dy) aus der Wurzelfunktion."""
    f = blatt.gegeben("2", "f")
    blatt.enthaelt("2", r"$[0;\infty[$")
    g = blatt.gegeben(f"2{teil}", name)
    (wurzel,) = [p for p in g.atoms(sp.Pow) if p.exp == R(1, 2)]
    d = sp.solveset(wurzel.base >= 0, x, S.Reals)
    kx = 1 / wurzel.base.coeff(x)
    dx = -wurzel.base.subs(x, 0) * kx
    ky = g.coeff(wurzel)
    dy = sp.expand(g - ky * wurzel)
    assert identisch(g, ky * f.subs(x, (x - dx) / kx) + dy) and not dy.free_symbols
    return d, (kx, dx, ky, dy)


@blatt("2a")
def _():
    d, (kx, dx, ky, dy) = _wurzel("a", "g")
    assert kx == ky == 1
    zeile = wortlaut(NAME, "2a")
    verschoben(zeile, "x", dx)
    verschoben(zeile, "y", dy)
    gespiegelt(zeile, None)
    return [Als(abs(dx), SCHIEB, danach="links"), Als(abs(dy), danach="unten"), als_menge(d)]


@blatt("2b")
def _():
    _, (kx, dx, ky, dy) = _wurzel("b", "h")
    assert kx == 1 and dx == dy == 0 and ky < 0
    gespiegelt(wortlaut(NAME, "2b"), "x")
    gestreckt(wortlaut(NAME, "2b"), "y")
    return Als(abs(ky), "Faktor")


@blatt("2c")
def _():
    d, trafo = _wurzel("c", "k")
    assert trafo == (-1, 0, 1, 0)
    gespiegelt(wortlaut(NAME, "2c"), "y")
    return als_menge(d)


def _g3():
    blatt.enthaelt("3", r"$S(2 \mid 3)$", r"$(3 \mid 1)$", "gestrichelt", "durchgezogen")
    f = blatt.gegeben("3", "f")
    ansatz = a * f.subs(x, x - 2) + 3
    (faktor,) = sp.solve(ansatz.subs(x, 3) - 1, a)
    g = ansatz.subs(a, faktor)
    assert identisch(f, K["3_f"]) and identisch(g, K["3_g"]) and extrema(g)[0][1] == (2, 3)
    return faktor, g


@blatt("3a")
def _():
    blatt.enthaelt("3a", "Scheitelpunktform")
    return _g3()[1]


@blatt("3b")
def _():
    faktor, _ = _g3()
    zeile = wortlaut(NAME, "3b")
    gespiegelt(zeile, "x" if faktor < 0 else None)
    verschoben(zeile, "x", 2)
    verschoben(zeile, "y", 3)
    gestreckt(zeile, "y")
    return [Als(abs(faktor), "Faktor"), Als(S(2), SCHIEB, danach="rechts"), Als(S(3), danach="oben")]


@blatt("4a")
def _():
    blatt.enthaelt("4", r"$P(6 \mid 5)$")
    return [Als(_bild("4", "g", (6, 5))[0], "Q"), Als(_bild("4", "h", (6, 5))[0], "R")]


@blatt("4b")
def _():
    kx, dx, ky, dy = abbildung(blatt, "4", "g")
    assert 0 < kx < 1 and ky == 1 and dy == 0
    verschoben(wortlaut(NAME, "4b"), "x", dx)
    return abs(dx)


def _mit5(stelle, latex):
    """Wert des Integrals für zwei verschiedene Funktionen f mit den gegebenen Eigenschaften."""
    blatt.enthaelt("5", r"$f(x) \geq 0$", r"$0 \leq x \leq 4$", r"$\int_0^4 f(x)\,\mathrm{d}x = 6$")
    aus = set()
    for f in (S(3) / 2 + 0 * x, 3 * x / 4, 9 * x**2 / 32):
        assert sp.integrate(f, (x, 0, 4)) == 6
        blatt.enthaelt(stelle, latex)
        aus.add(sp.simplify(term(latex, "x", {"f": (x, f)}).doit()))
    (w,) = aus
    return w


@blatt("5a")
def _():
    return _mit5("5a", r"\int_3^7 f(x - 3)\,\mathrm{d}x")


@blatt("5b")
def _():
    return _mit5("5b", r"\int_0^4 (1 - 2 \cdot f(x))\,\mathrm{d}x")


@blatt("5c")
def _():
    blatt.enthaelt("5c", r"$\int_0^2 f(2x)\,\mathrm{d}x = 3$")
    assert _mit5("5c", r"\int_0^2 f(2x)\,\mathrm{d}x") == 3
    return Begruendung()


def _f6():
    blatt.enthaelt("6", r"$H(-2 \mid 3)$", r"$T(2 \mid -1)$", r"$W(0 \mid 1)$", r"$-\frac{3}{2}$", "dritten Grades")
    f = K["6_f"]
    assert hochpunkte(f) == [(-2, 3)] and tiefpunkte(f) == [(2, -1)] and wendepunkte(f) == [(0, 1)]
    assert wert(f.diff(x), 0) == R(-3, 2)
    return f


@blatt("6a")
def _():
    aus = [_extrempunkt("6", "g", art, p) for art, p in extrema(_f6())]
    g = verkettet(blatt, "6", "g", _f6())
    assert {("H", e.wert) for e in map(hoch, hochpunkte(g))} | {("T", p) for p in tiefpunkte(g)} == {
        ("H" if e.davor == hoch(0).davor else "T", e.wert) for e in aus}
    return aus


@blatt("6b")
def _():
    g = verkettet(blatt, "6", "g", _f6())
    ((stelle, _),) = wendepunkte(g)
    return tangente(g, stelle)


@blatt("6c")
def _():
    blatt.enthaelt("6c", "genau zwei gemeinsame Punkte")
    f = _f6()
    werte_d = sorted(-p[1] for _, p in extrema(f))
    anzahl = lambda d: len(set(sp.Poly(f + d, x).real_roots()))
    assert [anzahl(d) for d in (werte_d[0] - 1, werte_d[0], S(0), werte_d[1], werte_d[1] + 1)] == [1, 2, 3, 2, 1]
    return werte_d


def _h7():
    return sp.expand(verkettet(blatt, "7", "h", blatt.gegeben("7", "f")))


@blatt("7a")
def _():
    assert identisch(_h7(), blatt.gegeben("7a", "h"))
    return Begruendung()


@blatt("7b")
def _():
    h7, f = _h7(), blatt.gegeben("7", "f")
    assert identisch(h7.subs(x, -x), -h7)
    _, dx, _, dy = abbildung(blatt, "7", "h")
    zentrum = (0 - dx, 0 - dy)  # Ursprung zurückverschoben
    assert identisch(f.subs(x, zentrum[0] + x) + f.subs(x, zentrum[0] - x), 2 * zentrum[1])
    return zentrum


@blatt("7c")
def _():
    _, dx, _, _ = abbildung(blatt, "7", "h")
    stellen = [s - dx for s in nullstellen(_h7())]
    assert sorted(map(float, stellen)) == sorted(float(s) for s in nullstellen(blatt.gegeben("7", "f")))
    return stellen


def _l8():
    """L und die Transformation (kx, dx, ky, dy) aus der Sinusfunktion."""
    blatt.enthaelt("8", r"$0 \leq t \leq 365$", "in Tagen", "in Stunden")
    blatt.enthaelt("8a", r"$s(t) = \sin(t)$")
    l8 = blatt.gegeben("8", "L")
    (sinus,) = l8.atoms(sin)
    kx = 1 / sinus.args[0].diff(t)
    (dx,) = sp.solve(sinus.args[0], t)
    dy = l8.subs(t, dx)
    ky = sp.simplify((l8 - dy) / sinus)
    assert identisch(l8, ky * sin((t - dx) / kx) + dy)
    return l8, (kx, dx, ky, dy)


@blatt("8a")
def _():
    _, (kx, dx, ky, dy) = _l8()
    zeile = wortlaut(NAME, "8a")
    verschoben(zeile, "x", dx)
    verschoben(zeile, "y", dy)
    gespiegelt(zeile, None)
    gestreckt(zeile, "xy")
    faktoren = re.findall(r"([xy])-Richtung mit dem Faktor (.+?)(?=, Verschiebung)", zeile)
    assert [(achse, gleich(term(wert_), {"x": kx, "y": ky}[achse])) for achse, wert_ in faktoren] == [("x", True), ("y", True)], zeile
    return [Als(kx, "Faktor"), Als(ky, "Faktor"), Als(dx, SCHIEB, danach="rechts"), Als(dy, SCHIEB, danach="oben")]


def _maximum8():
    l8, _ = _l8()
    ((_, p),) = [e for e in extrema(l8, t, 0, 365) if e[0] == "H"]
    assert p[1] > max(l8.subs(t, 0).evalf(), l8.subs(t, 365).evalf())
    return p


@blatt("8b")
def _():
    blatt.enthaelt("8b", "gerundet auf ganze Tage")
    p = _maximum8()
    return [maximum(p[1]), Als(Gerundet(p[0], 0))]


@blatt("8c")
def _():
    blatt.enthaelt("8c", "zwischen $10$ und $14$ Stunden")
    _, (kx, dx, ky, dy) = _l8()
    m8 = R(14 - 10, 2) * sin((t - dx) / kx) + R(14 + 10, 2)
    assert _maximum8()[0] == [p for art, p in extrema(m8, t, 0, 365) if art == "H"][0][0]
    return m8


@blatt("8d")
def _():
    blatt.enthaelt("8d", "$t = 80$", "in Minuten pro Tag", "eine Dezimale")
    return Gerundet(60 * wert(_l8()[0].diff(t), 80, t), 1)


@blatt("9a")
def _():
    f = blatt.gegeben("9a", "f")
    blatt.enthaelt("9a", "Faktor $5$", "in $y$-Richtung")
    (weite,) = sp.solve(sp.expand_log(ln(5 * f), force=True) - (x - b), b)  # 5 f(x) = f(x - b)
    assert identisch(5 * f, f.subs(x, x - weite))
    verschoben(wortlaut(NAME, "9a"), "x", weite)
    return abs(weite)


@blatt("9b")
def _():
    g = blatt.gegeben("9b", "g")
    blatt.enthaelt("9b", r"Faktor $\frac{1}{4}$", "in $x$-Richtung")
    gestaucht = g.subs(x, x / R(1, 4))
    weite = sp.simplify(sp.expand_log(gestaucht - g, force=True))
    assert not weite.free_symbols
    verschoben(wortlaut(NAME, "9b"), "y", weite)
    return weite


@blatt("9c")
def _():
    blatt.enthaelt("9c", "Faktor $2$", "Für jede in $", "nicht konstante")
    f = x**2  # jede Verschiebung lässt die zweite Ableitung 2 unverändert, die Streckung verdoppelt sie
    verschiebung = f.subs(x, x - u) + v
    assert verschiebung.diff(x, 2) == 2 and (2 * f).diff(x, 2) == 4
    return Aussage(False)


@blatt("10a")
def _():
    kx, dx, ky, dy = abbildung(blatt, "10", "g")
    assert (kx, ky, dy) == (-1, 1, 0)
    zeile = wortlaut(NAME, "10a")
    gespiegelt(zeile, "y")
    verschoben(zeile, "x", dx)
    return Als(abs(dx), SCHIEB)


@blatt("10b")
def _():
    blatt.enthaelt("10b", "$x = 3$")
    kx, dx, ky, dy = abbildung(blatt, "10", "g")
    bild = (kx * u + dx, ky * v + dy)
    assert sp.expand((u + bild[0]) / 2) == 3 and bild[1] == v  # Mitte liegt auf der Geraden x = 3
    return Begruendung()


@blatt("10c")
def _():
    blatt.enthaelt("10c", "$f(6 - x) = f(x)$", "genau drei Nullstellen", "ist $1$")
    partner = lambda s: 6 - s
    (mitte,) = sp.solve(partner(x) - x, x)  # die dritte Nullstelle muss ihr eigener Partner sein
    assert partner(1) != 1
    f = (x - 1) * (x - partner(1)) * (x - mitte)**2
    assert identisch(f.subs(x, 6 - x), f) and len(nullstellen(f)) == 3
    return [S(partner(1)), mitte]
