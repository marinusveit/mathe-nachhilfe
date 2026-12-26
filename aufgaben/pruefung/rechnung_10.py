"""Rechnungen zu aufgaben/10_sekanten_tangenten_vergleich.md, allein aus dem Aufgabentext."""
from ablesen import *
from rechnen import *

NAME = "10_sekanten_tangenten_vergleich"
blatt = Blatt(NAME)

F1, F2, F4, F5, F6, F7, F9 = (blatt.gegeben(nr, "f") for nr in "1245679")
L8 = blatt.gegeben("8", "L")


def sekante(f, s1, s2, var=x):
    return sp.cancel(sp.together((f.subs(var, s2) - f.subs(var, s1)) / (s2 - s1)))


def _p1():
    blatt.enthaelt("1", r"$P(1 \mid -2)$")
    assert wert(F1, 1) == -2


@blatt("1a")
def _():
    _p1()
    blatt.enthaelt("1a", r"$R(4 \mid f(4))$")
    return sekante(F1, S(1), S(4))


@blatt("1b")
def _():
    _p1()
    blatt.enthaelt("1b", r"$q \neq 1$")
    assert identisch(sekante(F1, S(1), q), blatt.gegeben("1b", "m"))
    return Begruendung()


@blatt("1c")
def _():
    blatt.enthaelt("1c", r"\lim_{q \to 1} m(q)")
    w = grenzwert(sekante(F1, S(1), q), 1, q)
    assert w == wert(F1.diff(x), 1)
    return Grenzfall("1", w)


def _m2():
    blatt.enthaelt("2", r"$P(2 \mid 3)$", "$q > 0$", r"$q \neq 2$")
    assert wert(F2, 2) == 3
    return sekante(F2, S(2), q)


@blatt("2a")
def _():
    assert identisch(_m2(), blatt.gegeben("2a", "m"))
    return Begruendung()


@blatt("2b")
def _():
    blatt.enthaelt("2b", r"$q \to 0^+$", r"$q \to 2$")
    m2 = _m2()
    assert grenzwert(m2, 2, q) == wert(F2.diff(x), 2)
    return [Grenzfall("0^+", grenzwert(m2, 0, q)), Grenzfall("2", grenzwert(m2, 2, q)), Grenzfall(r"\infty", grenzwert(m2, oo, q))]


@blatt("2c")
def _():
    m2 = _m2()
    bereiche = [wertemenge(m2, d, q) for d in (sp.Interval.open(0, 2), sp.Interval.open(2, oo))]
    return als_menge(sp.Union(*bereiche))


PUNKTE3 = {"A": (0, 0), "P": (2, 4), "B": (4, 4), "C": (6, 0)}


def _f3():
    blatt.enthaelt("3", r"$A(0 \mid 0)$, $P(2 \mid 4)$, $B(4 \mid 4)$ und $C(6 \mid 0)$", "rechtsgekrümmten")
    f = next(y for _, y in gezeichnet("10") if isinstance(y, sp.Expr))
    assert all(wert(f, px) == py for px, py in PUNKTE3.values()) and f.diff(x, 2) < 0
    return f


@blatt("3a")
def _():
    _f3()
    blatt.enthaelt("3a", "$AP$, $PB$ und $PC$ in dieser Reihenfolge")
    steigung = lambda s: R(PUNKTE3[s[1]][1] - PUNKTE3[s[0]][1], PUNKTE3[s[1]][0] - PUNKTE3[s[0]][0])
    folge = [steigung(s) for s in ("AP", "PB", "PC")]
    assert re.findall(r"-?\d+", wortlaut(NAME, "3a")) == [str(w) for w in folge]
    return folge


@blatt("3b")
def _():
    blatt.enthaelt("3b", "$0 < f'(2) < 2$")
    f = _f3()
    assert sekante(f, S(2), S(4)) == 0 < wert(f.diff(x), 2) < 2 == sekante(f, S(0), S(2))
    return Begruendung()


def _grenzen4():
    lo, hi = nullstellen(sp.discriminant(F4 - m * x, x), m)
    anzahl = lambda w: len(set(sp.Poly(F4 - w * x, x).real_roots()))
    assert [anzahl(w) for w in (lo - 1, lo, S(0), hi, hi + 1)] == [2, 1, 0, 1, 2]
    return lo, hi


@blatt("4a")
def _():
    blatt.enthaelt("4", "$y = mx$")
    return list(_grenzen4())


@blatt("4b")
def _():
    blatt.enthaelt("4b", "genau zwei Punkte")
    lo, hi = _grenzen4()
    return offen(-oo, lo) | offen(hi, oo)


def _m5():
    blatt.enthaelt("5", "$[-2;3]$", r"$P(1 \mid -1)$")
    assert wert(F5, 1) == -1
    return sekante(F5, S(1), q)


@blatt("5a")
def _():
    blatt.enthaelt("5a", r"$q \in [-2;3]$", r"$q \neq 1$")
    assert identisch(_m5(), blatt.gegeben("5a", "m"))
    return Begruendung()


@blatt("5b")
def _():
    m5 = _m5()
    ohne_p = sp.Union(wertemenge(m5, sp.Interval.Ropen(-2, 1), q), wertemenge(m5, sp.Interval.Lopen(1, 3), q))
    return als_menge(ohne_p)


@blatt("5c")
def _():
    weitere = [s for s in nullstellen(F5 - tangente(F5, 1), x, -2, 3) if s != 1]
    assert len(weitere) == 1
    return Begruendung()


def _m6():
    blatt.enthaelt("6", r"$q \neq 0$", r"$P(0 \mid 1)$")
    m6 = blatt.gegeben("6", "m")
    assert identisch(m6, (F6.subs(x, q) - F6.subs(x, 0)) / q) and wert(F6, 0) == 1
    return m6


@blatt("6a")
def _():
    blatt.enthaelt("6a", r"$\lim_{q \to 0} m(q)$")
    m6 = _m6()
    assert grenzwert(m6, 0, q) == wert(F6.diff(x), 0)
    return [Grenzfall(r"-\infty", grenzwert(m6, -oo, q)), Grenzfall(r"\infty", grenzwert(m6, oo, q)), Grenzfall("0", grenzwert(m6, 0, q))]


@blatt("6b")
def _():
    blatt.enthaelt("6b", r"$m'(q) = \dfrac{z(q)}{q^2}$", "$z(q) > 0$", r"$q \neq 0$")
    z6 = blatt.gegeben("6b", "z")
    assert identisch(_m6().diff(q), z6 / q**2)
    assert [(art, p) for art, p in extrema(z6, q)] == [("T", (0, 0))]  # einziger Extrempunkt, also kleinster Wert
    assert "globales Minimum" in wortlaut(NAME, "6b")
    return Begruendung()


@blatt("6c")
def _():
    m6 = _m6()
    rand = [grenzwert(m6, w, q) for w in (-oo, 0, oo)]
    assert rand == sorted(rand)  # streng steigend links und rechts von 0
    assert all(float(m6.subs(q, w)) < rand[1] for w in (-9, -1, R(-1, 50))) and all(rand[1] < float(m6.subs(q, w)) < rand[2] for w in (R(1, 50), 1, 9))
    return offen(rand[0], rand[1]) | offen(rand[1], rand[2])


def _tangente7():
    blatt.enthaelt("7", "$y = mx$")
    (stelle,) = nullstellen(tangente(F7, a).subs(x, 0), a)
    return stelle, wert(F7.diff(x), stelle)


@blatt("7a")
def _():
    return _tangente7()[1]


@blatt("7b")
def _():
    blatt.enthaelt("7b", "$h(x) = m$", r"$x \neq 0$")
    h7 = blatt.gegeben("7b", "h")
    assert identisch(F7 / x, h7) and wert(F7, 0) != 0  # bei 0 liegt kein gemeinsamer Punkt
    return Begruendung()


@blatt("7c")
def _():
    grenze = _tangente7()[1]
    anzahl = lambda w: len(set(sp.Poly(F7 - w * x, x).real_roots()))
    assert [anzahl(w) for w in (S(-50), S(0), grenze - 1, grenze, grenze + 1, S(90))] == [1, 1, 1, 2, 3, 3]
    return [Als(offen(-oo, grenze), "genau ein "), Als(grenze, "genau zwei "), Als(offen(grenze, oo), "genau drei ")]


def _mittel8(bis):
    return sp.simplify((L8.subs(t, bis) - L8.subs(t, 0)) / bis)


@blatt("8a")
def _():
    blatt.enthaelt("8", r"$0 \leq t \leq 90$", "in Minuten", "in Prozent")
    blatt.enthaelt("8a", "ersten $20$ Minuten", "zwei Dezimalen")
    return Gerundet(_mittel8(20), 2)


@blatt("8b")
def _():
    blatt.enthaelt("8b", "$t = 20$", "zwei Dezimalen")
    return Gerundet(wert(L8.diff(t), 20, t), 2)


@blatt("8c")
def _():
    blatt.enthaelt("8c", "eine Dezimale", "nicht gerundeten Wert")
    (zeit,) = sp.solve(L8.diff(t) - _mittel8(20), t)
    assert 0 < zeit < 20
    return Gerundet(zeit, 1)


@blatt("8d")
def _():
    blatt.enthaelt("8d", r"$0 < q \leq 90$", "$[0;q]$")
    assert (-L8.diff(t, 2)).is_positive  # rechtsgekrümmt, die Rate nimmt ab
    assert all(_mittel8(R(w)).evalf() > L8.diff(t).subs(t, w).evalf() for w in (1, 5, 20, 45, 90))
    return Begruendung()


def _s9():
    blatt.enthaelt("9", r"$(a \mid f(a))$")
    return sekante(F9, a, b)


@blatt("9a")
def _():
    assert identisch(_s9(), aus_text(blatt, "9a", "a^2 + ab + b^2 + 2"))
    return Begruendung()


@blatt("9b")
def _():
    blatt.enthaelt("9b", "größer als $2$")
    rest = _s9() - 2
    assert sp.expand(rest - ((a + b / 2)**2 + 3 * b**2 / 4)) == 0  # Quadratsumme, null nur für a = b = 0
    return Begruendung()


@blatt("9c")
def _():
    blatt.enthaelt("9c", "Zu jeder Tangente")
    assert wert(F9.diff(x), 0) == 2  # diese Steigung hat nach b) keine Sekante
    return Aussage(False)


@blatt("10a")
def _():
    f = blatt.gegeben("10a", "f")
    blatt.enthaelt("10a", r"$a \neq 0$")
    mitte = aus_text(blatt, "10a", r"\frac{u + v}{2}")
    assert identisch(sekante(f, u, v), wert(f.diff(x), mitte))
    return Begruendung()


@blatt("10b")
def _():
    blatt.enthaelt("10b", "für jede ganzrationale Funktion dritten Grades")
    f = x**3
    assert sekante(f, S(0), S(2)) != wert(f.diff(x), 1)
    return Aussage(False)


@blatt("11a")
def _():
    blatt.enthaelt("11a", "Keine Gerade")
    f = x**3 - x
    andere = [s for s in nullstellen(f - tangente(f, 1)) if s != 1]
    assert andere and sekante(f, S(1), andere[0]) == wert(f.diff(x), 1)
    return Aussage(False)


@blatt("11b")
def _():
    blatt.enthaelt("11b", "streng monoton steigend", "nur den Punkt $P$")
    # d(x) = f(x) - Tangente: d(p) = 0 und d'(x) = f'(x) - f'(p), links von p negativ und rechts positiv,
    # weil f' streng monoton steigt. Also ist d(p) = 0 das einzige Minimum. Die Formel für d' allgemein:
    f, p = sp.Function("f"), sym("p")
    d = f(x) - (f(x).diff(x).subs(x, p) * (x - p) + f(p))
    assert d.subs(x, p).doit() == 0 and sp.simplify(d.diff(x) - (f(x).diff(x) - f(x).diff(x).subs(x, p))) == 0
    for f in (x**2, exp(x), x**4 + x):  # Kontrolle an Beispielen
        d = f - tangente(f, 1)
        assert all(float(d.subs(x, 1 + w)) > 0 for w in (-3, -1, R(-1, 9), R(1, 9), 1, 3))
    return Aussage(True)
