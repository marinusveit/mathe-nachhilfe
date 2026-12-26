"""Rechnungen zu aufgaben/12_gebrochen_rational.md, allein aus dem Aufgabentext."""
import sys

import numpy as np

from rechnen import *

sys.path.insert(0, str(bl.WURZEL / "aufgaben/assets"))
import bilder_12  # noqa: E402

blatt = Blatt("12_gebrochen_rational")

F1, F4, F5 = (blatt.gegeben(nr, "f") for nr in "145")
B8, F9 = blatt.gegeben("8", "b"), blatt.gegeben("9", "f_a")


def senkrecht(stelle):
    return Als(stelle, davor=r"x\s*=")


def waagrecht(wert_):
    """Waagrechte oder schräge Asymptote y = ..."""
    return Als(wert_, davor=r"y\s*=")


def luecken(f):
    return nullstellen(sp.denom(f))


def zerlegt(f):
    """Ganzer Teil und Rest der Polynomdivision."""
    ganz, rest = sp.div(*sp.fraction(f), x)
    assert sp.simplify(ganz + rest / sp.denom(f) - f) == 0
    return ganz, rest


@functools.cache
def _bild(name):
    """(Kurvenpunkte, senkrechte, waagrechte oder schräge Strichlinien, markierte Punkte) der Abbildung."""
    bilder = {}
    bilder_12.speichern = lambda fig, n_: bilder.update({n_: fig})
    bilder_12.zeichne()
    kurve, strich, punkte = [], [], []
    for linie in bilder[name].axes[0].lines:
        xs, ys = np.asarray(linie.get_xdata(), float), np.asarray(linie.get_ydata(), float)
        if linie.get_linestyle() == "--":
            strich.append([(sp.nsimplify(p), sp.nsimplify(q_)) for p, q_ in zip(xs, ys)])
        elif len(xs) > 100:
            kurve += [(p, q_) for p, q_ in zip(xs, ys) if not np.isnan(q_)]
        elif linie.get_marker() == "o":
            punkte += [(sp.nsimplify(p), sp.nsimplify(q_)) for p, q_ in zip(xs, ys)]
    senk = [g[0][0] for g in strich if g[0][0] == g[1][0]]
    schraeg = [sp.expand(g[0][1] + (g[1][1] - g[0][1]) / (g[1][0] - g[0][0]) * (x - g[0][0])) for g in strich if g[0][0] != g[1][0]]
    return kurve, senk, schraeg, punkte


def _bild_passt(name, f):
    kurve, senk, schraeg, punkte = _bild(name)
    y = sp.lambdify(x, f)
    assert len(kurve) > 1000 and all(abs(y(p) - q_) < 1e-6 for p, q_ in kurve[::25])
    assert senk == luecken(f) and schraeg == [zerlegt(f)[0]]
    assert all(wert(f, p) == q_ for p, q_ in punkte)
    return punkte


@blatt("1a")
def _():
    return reell_ohne(*luecken(F1))


@blatt("1b")
def _():
    blatt.enthaelt("1b", "genau einer der beiden Definitionslücken")
    pole = [s for s in luecken(F1) if abs(grenzwert(F1, s)) == oo]
    (hebbar,) = [s for s in luecken(F1) if s not in pole]
    (pol,) = pole
    assert grenzwert(F1, hebbar) == grenzwert(F1, hebbar, seite="-")
    return [Als(pol, davor="Pol"), Grenzfall(str(hebbar), grenzwert(F1, hebbar))]


@blatt("1c")
def _():
    return [s for s in nullstellen(sp.numer(F1)) if s not in luecken(F1)]


@blatt("2a")
def _():
    f = blatt.gegeben("2a", "f")
    blatt.enthaelt("2a", r"$\mathbb{R} \setminus \{0; 2\}$", r"$x \to 0^-$", r"$x \to 0^+$", r"$x \to 2^-$", r"$x \to 2^+$")
    assert luecken(f) == [0, 2]
    return [Grenzfall(f"{s}^{seite}", grenzwert(f, s, seite=seite)) for s in (0, 2) for seite in "-+"]


@blatt("2b")
def _():
    f = blatt.gegeben("2b", "g")
    blatt.enthaelt("2b", r"$\mathbb{R} \setminus \{-1\}$", r"$x \to -1$")
    assert luecken(f) == [-1] and grenzwert(f, -1) == grenzwert(f, -1, seite="-")
    return Grenzfall("-1", grenzwert(f, -1))


@blatt("3a")
def _():
    f = blatt.gegeben("3a", "f")
    assert grenzwert(f, oo) == grenzwert(f, -oo)
    return waagrecht(grenzwert(f, oo))


@blatt("3b")
def _():
    f = blatt.gegeben("3b", "g")
    assert grenzwert(f, oo) == grenzwert(f, -oo)
    return waagrecht(grenzwert(f, oo))


@blatt("3c")
def _():
    f = blatt.gegeben("3c", "h")
    assert sp.degree(zerlegt(f)[0], x) > 1 and grenzwert(f / x, oo) == oo
    return Begruendung()


@blatt("4a")
def _():
    ganz, rest = zerlegt(F4)
    assert sp.degree(ganz, x) == 1 and not rest.free_symbols and rest != 0
    return ganz + rest / sp.denom(F4)


@blatt("4b")
def _():
    blatt.enthaelt("4", r"$\mathbb{R} \setminus \{3\}$")
    (pol,) = luecken(F4)
    assert pol == 3
    return [senkrecht(pol), waagrecht(zerlegt(F4)[0])]


@blatt("4c")
def _():
    loesung = sp.solve_univariate_inequality(sp.simplify(F4 - zerlegt(F4)[0]) > 0, x, relational=False)
    return offen(loesung.start, loesung.end)


@blatt("5a")
def _():
    (pol,) = luecken(F5)
    assert nullstellen(sp.numer(F5)) == [] and abs(grenzwert(F5, pol)) == oo
    return [reell_ohne(pol), senkrecht(pol), waagrecht(zerlegt(F5)[0])]


@blatt("5b")
def _():
    (h1,), (t1,) = hochpunkte(F5), tiefpunkte(F5)
    return [hoch(h1), tief(t1)]


@blatt("5c")
def _():
    blatt.enthaelt("5c", r"$-5 \leq x \leq 7$")
    punkte = _bild_passt("12_5", F5)
    kurve = _bild("12_5")[0]
    assert punkte == [p for _, p in extrema(F5)]
    assert min(kurve)[0] == -5 and max(kurve)[0] == 7
    gerade = zerlegt(F5)[0]
    (h1,), (t1,) = hochpunkte(F5), tiefpunkte(F5)
    assert h1[0] < luecken(F5)[0] < t1[0]
    assert wert(gerade, h1[0]) > h1[1] and wert(gerade, t1[0]) < t1[1]  # links unterhalb, rechts oberhalb
    return [hoch(h1), tief(t1)]


@functools.cache
def _term6():
    """a, b, c aus den Asymptoten der Abbildung und den Achsenschnittpunkten."""
    blatt.enthaelt("6", r"$N(1 \mid 0)$", r"$S(0 \mid -1)$", r"$\dfrac{ax + b}{x + c}$")
    _, (pol,), (hoehe,), punkte = _bild("12_6")
    assert set(punkte) == {(1, 0), (0, -1)}
    ansatz = (a * x + b) / (x + c)
    (lsg,) = sp.solve([a - hoehe, pol + c, a * 1 + b], [a, b, c], dict=True)
    f = ansatz.subs(lsg)
    assert wert(f, 0) == -1 and wert(f, 1) == 0
    _bild_passt("12_6", f)
    return f, lsg


@blatt("6a")
def _():
    f, _ = _term6()
    return [senkrecht(luecken(f)[0]), waagrecht(grenzwert(f, oo))]


@blatt("6b")
def _():
    _, lsg = _term6()
    return [Als(lsg[p], davor=rf"{p}\s*=") for p in (a, b, c)]


@blatt("6c")
def _():
    blatt.enthaelt("6c", r"$f(x) \geq 0$")
    loesung = sp.solve_univariate_inequality(_term6()[0] >= 0, x, relational=False)
    links, rechts = loesung.args
    return (intervall(links.start, links.end, not links.left_open, not links.right_open)
            | intervall(rechts.start, rechts.end, not rechts.left_open, not rechts.right_open))


def _term7():
    blatt.enthaelt("7", "Nenner $x - 3$", "Zähler zweiten Grades", "$y = 2x + 1$", r"$N(2 \mid 0)$")
    zaehler = sp.expand((2 * x + 1) * (x - 3) + k)
    (rest,) = sp.solve(zaehler.subs(x, 2), k)
    f = zaehler.subs(k, rest) / (x - 3)
    assert zerlegt(f)[0] == 2 * x + 1 and sp.degree(sp.numer(f), x) == 2 and wert(f, 2) == 0 and rest != 0
    return f


@blatt("7a")
def _():
    return _term7()


@blatt("7b")
def _():
    return [s for s in nullstellen(sp.numer(_term7())) if s != 2]


@blatt("8a")
def _():
    blatt.enthaelt("8", r"Brennweite $5\,\mathrm{cm}$", "$x > 5$")
    blatt.enthaelt("8a", r"$x \to 5^+$", r"$x \to \infty$")
    return [Grenzfall("5^+", grenzwert(B8, 5)), Grenzfall(r"\infty", grenzwert(B8, oo))]


@blatt("8b")
def _():
    blatt.enthaelt("8b", r"$1{,}2\,\mathrm{m}$", "in Zentimetern auf zwei Dezimalen")
    return Gerundet(wert(B8, R(12, 10) * 100), 2)


@blatt("8c")
def _():
    return [s for s in nullstellen(sp.numer(sp.together(B8 - x))) if s > 5]


@blatt("8d")
def _():
    rechts = sp.Symbol("w", positive=True)  # x = 5 + w
    assert sp.factor(B8.diff(x).subs(x, 5 + rechts)).is_negative
    return Begruendung()


def _sonderfall9():
    blatt.enthaelt("9", r"$\mathbb{R} \setminus \{2\}$")
    (wert_a,) = sp.solve(sp.numer(F9).subs(x, 2), a)
    return wert_a


@blatt("9a")
def _():
    blatt.enthaelt("9a", r"$x \to 2$")
    f = F9.subs(a, _sonderfall9())
    assert grenzwert(f, 2) == grenzwert(f, 2, seite="-")
    return [Als(_sonderfall9(), davor=r"a\s*="), Grenzfall("2", grenzwert(f, 2))]


@blatt("9b")
def _():
    return waagrecht(zerlegt(F9)[0])


@blatt("9c")
def _():
    # f_a'(x) = 1 - rest/(x-2)^2 hat genau für rest > 0 Nullstellen, dann mit Vorzeichenwechsel
    ganz, rest = zerlegt(F9)
    assert ganz.diff(x) == 1 and x not in rest.free_symbols
    loesung = sp.solve_univariate_inequality(rest > 0, a, relational=False)
    grenze = loesung.end
    assert loesung.start == -oo and grenze == _sonderfall9()
    anzahl = [len(extrema(sp.cancel(F9.subs(a, w)))) for w in (grenze - 8, grenze - R(1, 2), grenze, grenze + 2)]
    assert anzahl == [2, 2, 0, 0]
    return offen(-oo, grenze)


@blatt("10a")
def _():
    blatt.enthaelt("10a", "Zähler ersten Grades", "Nenner zweiten Grades", "mindestens eine Definitionslücke")
    return Aussage(bool(luecken(x / (x**2 + 1))))  # Gegenbeispiel


@blatt("10b")
def _():
    blatt.enthaelt("10b", "keine Polstelle")
    zaehler, nenner = x, x**2  # Gegenbeispiel mit x_0 = 0
    assert zaehler.subs(x, 0) == nenner.subs(x, 0) == 0
    return Aussage(abs(grenzwert(zaehler / nenner, 0)) != oo)


@blatt("10c")
def _():
    blatt.enthaelt("10c", r"$x \to \infty$ den Grenzwert $3$", r"$x \to -\infty$ den Grenzwert $3$")
    # Endlicher Grenzwert ungleich null heißt Zählergrad = Nennergrad. Mit x = 1/u wird daraus nach Erweitern
    # mit u^n ein Term, der bei u = 0 stetig ist: derselbe Wert für u -> 0+ (x -> oo) und u -> 0- (x -> -oo).
    for grad in (1, 2, 3, 4):
        z_, n_ = ([sym(f"{s}{i}") for i in range(grad + 1)] for s in "zn")
        oben, unten = (sp.expand(u**grad * sum(w * u**-i for i, w in enumerate(ks))) for ks in (z_, n_))
        assert oben.is_polynomial(u) and unten.is_polynomial(u)
        assert oben.subs(u, 0) == z_[-1] and unten.subs(u, 0) == n_[-1]  # führende Koeffizienten, nenner != 0
    return Aussage(True)
