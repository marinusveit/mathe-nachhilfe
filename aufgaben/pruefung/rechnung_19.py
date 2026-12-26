"""Rechnungen zu aufgaben/19_newton_verfahren.md, allein aus dem Aufgabentext."""
from funktionen import *

blatt = Blatt("19_newton_verfahren")

F2, F3, F4, F5, F7, F9 = (blatt.gegeben(nr, "f") for nr in "234579")
G5 = blatt.gegeben("5", "g")
B6 = blatt.gegeben("6", "B")
F8 = blatt.gegeben("8", "f_a")
X0 = sym("x_0")


def newton(f, start, schritte=1, var=x) -> list:
    """[x_1, x_2, ...] exakt, also ohne gerundete Zwischenwerte."""
    aus, stelle = [], sp.sympify(start)
    for _ in range(schritte):
        steigung = wert(f.diff(var), stelle, var)
        assert steigung != 0, f"waagrechte Tangente bei {stelle}"
        stelle = sp.simplify(stelle - wert(f, stelle, var) / steigung)
        aus.append(stelle)
    return aus


def _einzige_nullstelle(f, links, rechts, var=x):
    """Nullstelle in ]links;rechts[ über den Vorzeichenwechsel, numerisch durch Halbieren."""
    assert wert(f, links, var) * wert(f, rechts, var) < 0
    (stelle,) = vorzeichenwechsel(f, var, float(links), float(rechts))
    return stelle


@blatt("1a")
def _():
    blatt.enthaelt("1a", "ersten Schritt", "Startwert $x_0 = 2$")
    return newton(blatt.gegeben("1a", "f"), 2)


@blatt("1b")
def _():
    blatt.enthaelt("1b", "ersten beiden Schritte", "Startwert $x_0 = 2$", "$x_1$ und $x_2$ als Brüche")
    x1, x2 = newton(blatt.gegeben("1b", "g"), 2, 2)
    assert x1.is_Rational and x2.is_Rational
    return [Als(x1, "x_1"), Als(x2, "x_2")]


@blatt("2a")
def _():
    blatt.enthaelt("2a", "Stelle $3$")
    return tangente(F2, 3)


@blatt("2b")
def _():
    (stelle,) = nullstellen(tangente(F2, 3))
    assert [stelle] == newton(F2, 3)
    return stelle


@blatt("2c")
def _():
    blatt.enthaelt("2c", "Stelle $x_0$", "$x_1$", r"$f'(x_0) \neq 0$")
    # Tangente mit beliebigem Funktionswert y0 und beliebiger Steigung m ungleich 0
    m_, y0 = sp.Symbol("m", real=True, nonzero=True), sym("y_0")
    (stelle,) = sp.solve(m_ * (x - X0) + y0, x)
    assert sp.simplify(stelle - (X0 - y0 / m_)) == 0
    return Begruendung()


@blatt("3a")
def _():
    blatt.enthaelt("3a", "genau eine Nullstelle", "zwischen $1$ und $2$")
    assert monotonie(F3, S.Reals) == 1 and nullstellen(F3.diff(x)) == []
    assert wert(F3, 1) < 0 < wert(F3, 2)
    return Begruendung()


@blatt("3b")
def _():
    blatt.enthaelt("3b", "zwei Schritten", "Startwert $1$", "drei Dezimalen")
    return Gerundet(newton(F3, 1, 2)[-1], 3)


@blatt("4a")
def _():
    blatt.enthaelt("4", "der erste Schritt", "Startwert $x_0 = 4$", r"$x_1 = 4 - \frac{3}{1} = 1$")
    zaehler, nenner = wert(F4, 4), wert(F4.diff(x), 4)
    # der Schüler hat Funktionswert und Ableitung vertauscht
    assert (nenner, zaehler) == (3, 1) and 4 - nenner / zaehler == 1
    return newton(F4, 4)


@blatt("4b")
def _():
    blatt.enthaelt("4b", "$3{,}6$", "richtigen Wert von $x_1$")
    links, (rechts,) = R("3.6"), newton(F4, 4)
    assert links < rechts and wert(F4, links) < 0 < wert(F4, rechts)
    assert len([s for s in nullstellen(F4) if links < s < rechts]) == 1
    return Begruendung()


@blatt("5a")
def _():
    blatt.enthaelt("5", r"$\mathbb{R}^+$")
    blatt.enthaelt("5a", "genau einem Punkt", "zwischen $2$ und $3$")
    d = F5 - G5
    assert monotonie(d, sp.Interval.open(0, oo)) == 1
    assert wert(d, 2) < 0 < wert(d, 3)
    return Begruendung()


def _schnittstelle5():
    blatt.enthaelt("5b", "zwei Schritten", "Startwert $2$", "drei Dezimalen")
    return newton(F5 - G5, 2, 2)[-1]


@blatt("5b")
def _():
    return Gerundet(_schnittstelle5(), 3)


@blatt("5c")
def _():
    blatt.enthaelt("5c", "aus b)", "$y$-Koordinate", "zwei Dezimalen")
    genau = _schnittstelle5()
    gerundet = R(str(round(float(genau), 3)))
    # beide Funktionen, mit gerundetem und ungerundetem Wert: überall dieselbe Angabe
    assert len({round(float(wert(f, s)), 2) for f in (F5, G5) for s in (genau, gerundet)}) == 1
    return Als(Gerundet(wert(G5, genau), 2))


@blatt("6a")
def _():
    blatt.enthaelt("6", r"$0 \leq t \leq 10$", "Zeit in Stunden")
    blatt.enthaelt("6a", "die meisten Personen", "auf ganze Personen gerundet")
    (art, (stelle, anzahl)), = extrema(B6, t, 0, 10)
    assert art == "H" and anzahl > max(wert(B6, 0, t), wert(B6, 10, t))
    return [Als(stelle), Als(Gerundet(anzahl, 0), danach="^ Personen")]


@blatt("6b")
def _():
    blatt.enthaelt("6b", "$t = 7$", "$t = 8$", "auf den Wert $100$ sinkt")
    assert wert(B6, 7, t) > 100 > wert(B6, 8, t)
    assert monotonie(B6, sp.Interval(7, 8), t) == -1
    return Begruendung()


def _zeitpunkt6():
    blatt.enthaelt("6c", "ersten Schritt", "Startwert $7$", "zwei Dezimalen")
    return newton(B6 - 100, 7, 1, t)[0]


@blatt("6c")
def _():
    return Als(Gerundet(_zeitpunkt6(), 2))


@blatt("6d")
def _():
    blatt.enthaelt("6d", "Näherungswerts aus c)", "$100$", "früher oder später")
    genau = _zeitpunkt6()
    gerundet = R(str(round(float(genau), 2)))
    # Dort sind noch mehr als 100 Personen da und die Anzahl fällt: der Wert wird später erreicht.
    assert all(7 < s < 8 and wert(B6, s, t) > 100 for s in (genau, gerundet))
    assert _einzige_nullstelle(B6 - 100, 7, 8, t) > max(float(genau), float(gerundet))
    return Begruendung()


@blatt("7a")
def _():
    blatt.enthaelt("7a", "genau eine Extremstelle", "deren Art")
    abl = F7.diff(x)
    # f' ist streng monoton steigend und wechselt das Vorzeichen von - nach +: eine Minimalstelle
    assert abl.diff(x) == exp(x) + abl.diff(x).subs(exp(x), 0) and abl.diff(x).subs(exp(x), 0) > 0
    assert grenzwert(abl, -oo) == -oo and grenzwert(abl, oo) == oo
    assert wert(abl, -1) < 0 < wert(abl, 0)
    return Begruendung()


@blatt("7b")
def _():
    blatt.enthaelt("7b", "zwei Schritten", "Startwert $0$", "Näherungswert für die Extremstelle", "drei Dezimalen")
    return Als(Gerundet(newton(F7.diff(x), 0, 2)[-1], 3), nicht="Maxim|maxim")


@blatt("8a")
def _():
    blatt.enthaelt("8", "$a > 0$", r"positive Nullstelle ist $\sqrt{a}$")
    blatt.enthaelt("8a", "$x_0 > 0$")
    a_ = sp.Symbol("a", positive=True)
    assert sp.simplify(F8.subs(a, a_).subs(x, sqrt(a_))) == 0
    x1 = sp.expand(X0 - wert(F8, X0) / wert(F8.diff(x), X0))
    assert identisch(vorgabe(blatt, "8a", "x_1"), x1)
    return x1


def _wurzel8():
    blatt.enthaelt("8b", r"$\sqrt{10}$ als Bruch", "Startwert $3$")
    naeherung = vorgabe(blatt, "8a", "x_1").subs({X0: 3, a: 10})
    assert [naeherung] == newton(F8.subs(a, 10), 3) and naeherung.is_Rational
    return naeherung


@blatt("8b")
def _():
    return _wurzel8()


@blatt("8c")
def _():
    blatt.enthaelt("8c", r"größer als $\sqrt{10}$")
    assert _wurzel8() > 0 and _wurzel8()**2 > 10
    return Begruendung()


@blatt("9a")
def _():
    blatt.enthaelt("9a", "Startwert $x_0 = 0$", "$x_1$ und $x_2$")
    x1, x2 = newton(F9, 0, 2)
    assert x2 == 0 != x1  # wieder der Startwert, also wechseln sich x_1 und x_2 endlos ab
    return [Als(x1, "x_1"), Als(x2, "x_2")]


@blatt("9b")
def _():
    blatt.enthaelt("9b", "alle Startwerte", "erste Schritt nicht durchführen")
    return nullstellen(F9.diff(x))


@blatt("9c")
def _():
    blatt.enthaelt("9c", "Intervall der Länge $1$", "ganzzahligen Grenzen")
    # Es gibt nur eine Nullstelle, mit ganzzahligen Grenzen ist das Intervall damit eindeutig.
    ganz = [p for p in range(-60, 60) if wert(F9, p) * wert(F9, p + 1) <= 0]
    (stelle,) = vorzeichenwechsel(F9, x, -60.0, 60.0)
    assert len(ganz) == 1 and ganz[0] < stelle < ganz[0] + 1
    assert sp.discriminant(F9, x) < 0  # genau eine reelle Nullstelle
    return abgeschlossen(ganz[0], ganz[0] + 1)


@blatt("10a")
def _():
    blatt.enthaelt("10", "Nullstelle $z$", "$f'(x) > 0$", "linksgekrümmt", "oberhalb jeder seiner Tangenten")
    blatt.enthaelt("10a", r"$x_0 \neq z$", "größer als $z$")
    # Tangente an der Stelle x_0 mit Steigung m > 0 und Nullstelle x_1: T(x) = m * (x - x_1).
    # Bei z liegt sie unter dem Graphen, also T(z) < f(z) = 0; daraus folgt z - x_1 < 0.
    m_, unter = sp.Symbol("m", positive=True), sp.Symbol("T", negative=True)
    x1, y0 = sym("x_1"), sym("y_0")
    assert sp.simplify((m_ * (x - X0) + y0) - (m_ * (x - x1)).subs(x1, X0 - y0 / m_)) == 0
    (abstand,) = sp.solve(m_ * u - unter, u)
    assert abstand.is_negative
    return Begruendung()


@blatt("10b")
def _():
    blatt.enthaelt("10b", "Startwert $0$", "exakte Nullstelle")
    f = blatt.gegeben("10b", "h")
    # Voraussetzungen aus dem Vorspann: f' und f'' sind überall positiv
    p = sp.Symbol("p", real=True)
    assert f.diff(x).subs(x, p).is_positive and f.diff(x, 2).subs(x, p).is_positive
    (x1,), (null,) = newton(f, 0), nullstellen(f)
    assert x1 > null != 0
    return [Als(x1, "x_1"), Als(null, nicht="x_1")]


@blatt("11a")
def _():
    blatt.enthaelt("11", r"$f'(x_0) \neq 0$", "der erste Schritt", "für jede solche Funktion")
    blatt.enthaelt("11a", "eine Gerade", "exakte Nullstelle")
    m_, c_ = sp.Symbol("m", real=True, nonzero=True), sym("c")  # m = f'(x_0) ist nicht 0
    f = m_ * x + c_
    x1 = X0 - f.subs(x, X0) / f.diff(x)
    return Aussage(sp.simplify(f.subs(x, x1)) == 0)


@blatt("11b")
def _():
    blatt.enthaelt("11b", "$f(x_0) > 0$", "$x_1$ kleiner als $x_0$")
    f, start = -x, S(-1)  # Gegenbeispiel mit fallendem Graphen
    assert wert(f, start) > 0 and wert(f.diff(x), start) != 0
    (x1,) = newton(f, start)
    assert not x1 < start
    return Aussage(False)


@blatt("11c")
def _():
    blatt.enthaelt("11c", "$x_1 = x_0$", "$x_0$ eine Nullstelle")
    m_, y0 = sp.Symbol("m", real=True, nonzero=True), sym("y_0")  # y0 = f(x_0), m = f'(x_0)
    return Aussage(sp.solve(sp.Eq(X0 - y0 / m_, X0), y0) == [0])
