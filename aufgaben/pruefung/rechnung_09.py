"""Rechnungen zu aufgaben/09_grenzwerte.md, allein aus dem Aufgabentext."""
from rechnen import *

blatt = Blatt("09_grenzwerte")

F5, F6, F8, F9 = (blatt.gegeben(nr, "f") for nr in "5689")
V7 = blatt.gegeben("7", "v")
F10 = blatt.gegeben("10", "f_a")
UNENDLICH = r"\infty"


def senkrecht(stelle):
    return Als(stelle, davor=r"x\s*=")


def waagrecht(wert_):
    return Als(wert_, davor=r"y\s*=")


@blatt("1a")
def _():
    blatt.enthaelt("1", r"$x \to \infty$")
    return Grenzfall(UNENDLICH, grenzwert(blatt.gegeben("1a", "f"), oo))


@blatt("1b")
def _():
    return Grenzfall(UNENDLICH, grenzwert(blatt.gegeben("1b", "g"), oo))


@blatt("1c")
def _():
    return Grenzfall(UNENDLICH, grenzwert(blatt.gegeben("1c", "h"), oo))


@blatt("1d")
def _():
    return Grenzfall(UNENDLICH, grenzwert(blatt.gegeben("1d", "k"), oo))


@blatt("2a")
def _():
    f = blatt.gegeben("2a", "f")
    blatt.enthaelt("2a", r"$x \to 4^-$", r"$x \to 4^+$")
    return [Grenzfall("4^-", grenzwert(f, 4, seite="-")), Grenzfall("4^+", grenzwert(f, 4))]


@blatt("2b")
def _():
    f = blatt.gegeben("2b", "g")
    blatt.enthaelt("2b", r"$x \to -1^-$", r"$x \to -1^+$")
    return [Grenzfall("-1^-", grenzwert(f, -1, seite="-")), Grenzfall("-1^+", grenzwert(f, -1))]


@blatt("2c")
def _():
    f = blatt.gegeben("2c", "h")
    blatt.enthaelt("2c", r"$x \to 3^-$")
    return Grenzfall("3^-", grenzwert(f, 3, seite="-"))


@blatt("3a")
def _():
    f = blatt.gegeben("3a", "f")
    blatt.enthaelt("3a", r"$\mathbb{R} \setminus \{-3\}$")
    (pol,) = nullstellen(sp.denom(sp.together(f)))
    assert pol == -3 and abs(grenzwert(f, pol)) == abs(grenzwert(f, pol, seite="-")) == oo
    assert grenzwert(f, oo) == grenzwert(f, -oo)
    return [senkrecht(pol), waagrecht(grenzwert(f, oo))]


@blatt("3b")
def _():
    f = blatt.gegeben("3b", "g")
    blatt.enthaelt("3b", r"nur für $x \to \infty$ und nicht für $x \to -\infty$")
    assert grenzwert(f, -oo) == oo
    return waagrecht(grenzwert(f, oo))


@blatt("4a")
def _():
    blatt.enthaelt("4", r"$\left(1 + \dfrac{1}{x}\right)^x \to \mathrm{e}$ für $x \to \infty$")
    assert grenzwert((1 + 1 / x)**x, oo) == E
    blatt.enthaelt("4a", r"$x \to \infty$")
    return Grenzfall(UNENDLICH, grenzwert(blatt.gegeben("4a", "f"), oo))


@blatt("4b")
def _():
    blatt.enthaelt("4", r"$\dfrac{\sin(x)}{x} \to 1$ für $x \to 0$")
    assert grenzwert(sin(x) / x, 0) == 1
    blatt.enthaelt("4b", r"$x \to 0$")
    f = blatt.gegeben("4b", "g")
    assert grenzwert(f, 0) == grenzwert(f, 0, seite="-")
    return Grenzfall("0", grenzwert(f, 0))


@blatt("4c")
def _():
    blatt.enthaelt("4c", r"$x \to \infty$")
    return Grenzfall(UNENDLICH, grenzwert(blatt.gegeben("4c", "g"), oo))


@blatt("5a")
def _():
    blatt.enthaelt("5a", r"$x \to -\infty$", r"$x \to \infty$")
    return [Grenzfall(r"-\infty", grenzwert(F5, -oo)), Grenzfall(UNENDLICH, grenzwert(F5, oo))]


@blatt("5b")
def _():
    positiv = sp.Symbol("w", positive=True)  # steht für e^x
    assert sp.factor(sp.together(F5.diff(x)).subs(exp(x), positiv).subs(exp(2 * x), positiv**2)).is_positive
    return offen(grenzwert(F5, -oo), grenzwert(F5, oo))  # stetig und streng monoton


def _luecke6():
    (luecke,) = nullstellen(sp.denom(F6), x, R(1, 1000), 60)
    return luecke


@blatt("6a")
def _():
    assert _luecke6() > 0
    return offen(0, _luecke6()) | offen(_luecke6(), oo)


@blatt("6b")
def _():
    blatt.enthaelt("6b", r"$x \to 0^+$", r"$x \to \mathrm{e}^-$", r"$x \to \mathrm{e}^+$", r"$x \to \infty$")
    s = _luecke6()
    assert s == E
    return [Grenzfall("0^+", grenzwert(F6, 0)), Grenzfall(r"\mathrm{e}^-", grenzwert(F6, s, seite="-")),
            Grenzfall(r"\mathrm{e}^+", grenzwert(F6, s)), Grenzfall(UNENDLICH, grenzwert(F6, oo))]


@blatt("6c")
def _():
    y = grenzwert(F6, oo)
    assert sp.solveset(sp.numer(F6) - y * sp.denom(F6), x, S.Reals) is S.EmptySet
    return [waagrecht(y), senkrecht(_luecke6())]


def _grenze7():
    blatt.enthaelt("7", r"$t \geq 0$", "Metern pro Sekunde")
    return grenzwert(V7, oo, t)


@blatt("7a")
def _():
    blatt.enthaelt("7a", "$v(0)$", r"\lim_{t \to \infty} v(t)")
    return [V7.subs(t, 0), Grenzfall(UNENDLICH, _grenze7())]


@blatt("7b")
def _():
    blatt.enthaelt("7b", r"$95\,\%$ des Grenzwerts", "eine Dezimale")
    (zeit,) = nullstellen(V7 - R(95, 100) * _grenze7(), t)
    assert zeit > 0
    return Gerundet(zeit, 1)


@blatt("7c")
def _():
    blatt.enthaelt("7c", r"\lim_{t \to \infty} v'(t)")
    return Grenzfall(UNENDLICH, grenzwert(V7.diff(t), oo, t), 1)


@blatt("7d")
def _():
    blatt.enthaelt("7d", "irgendwann genau den Grenzwert")
    return Aussage(sp.solveset(V7 - _grenze7(), t, S.Reals) is not S.EmptySet)


@blatt("8a")
def _():
    blatt.enthaelt("8", "$x \\in [-5;5]$")
    blatt.enthaelt("8a", "$-5 < x < 5$")
    (formel,) = [g for g in bl.formeln(blatt.text("8a")) if g.startswith("f'(x) =")]
    blatt.enthaelt("8a", f"${formel}$")
    assert identisch(term(formel.split("=")[1]), F8.diff(x))
    assert nullstellen(sp.denom(sp.together(F8.diff(x))), x, -5, 5) == [-5, 5]
    return Begruendung()


@blatt("8b")
def _():
    blatt.enthaelt("8b", r"$x \to 5^-$")
    return Grenzfall("5^-", grenzwert(F8.diff(x), 5, seite="-"), 1)


def _zerlegt9():
    blatt.enthaelt("9", r"$\mathbb{R} \setminus \{-2\}$")
    gerade, rest = sp.div(*sp.fraction(sp.together(F9)), x)
    assert sp.degree(gerade, x) == 1 and grenzwert(F9 - gerade, oo) == grenzwert(F9 - gerade, -oo) == 0
    return gerade, rest


@blatt("9a")
def _():
    gerade, rest = _zerlegt9()
    (pol,) = nullstellen(sp.denom(F9))
    assert pol == -2 and rest != 0
    return [senkrecht(pol), waagrecht(gerade)]


@blatt("9b")
def _():
    gerade, _ = _zerlegt9()
    loesung = sp.solve_univariate_inequality(sp.simplify(F9 - gerade) < 0, x, relational=False)
    return offen(loesung.start, loesung.end)


@blatt("10a")
def _():
    blatt.enthaelt("10", "$a > 0$")
    blatt.enthaelt("10a", "$f_1$", "$f_2$", r"$x \to \infty$")
    eins, zwei = (grenzwert(F10.subs(a, w), oo) for w in (1, 2))
    return [Grenzfall(UNENDLICH, eins), Grenzfall(UNENDLICH, zwei), Als(eins, davor="f_1"), Als(zwei, davor="f_2")]


@blatt("10b")
def _():
    blatt.enthaelt("10b", "$a > 0$", r"$f_a(x) \to \infty$ für $x \to \infty$")
    # f_a(x) = e^((1-a)x) * (3 + e^(-x)) / (1 + e^(-ax)), der zweite Faktor geht für a > 0 gegen 3
    assert identisch(F10, exp((1 - a) * x) * (3 + exp(-x)) / (1 + exp(-a * x)))
    (grenze,) = sp.solve(1 - a, a)
    probe = {w: grenzwert(F10.subs(a, w), oo) for w in (R(1, 4), R(3, 4), grenze, R(5, 4), 3)}
    assert [w for w, g in probe.items() if g == oo] == [w for w in probe if w < grenze]
    return offen(0, grenze)


@blatt("11a")
def _():
    blatt.enthaelt("11a", "$y = 2$", "den Wert $2$ nicht an")
    f = 2 + sin(x) / x  # Gegenbeispiel
    assert grenzwert(f, oo) == 2 and wert(f, pi) == 2
    return Aussage(False)


@blatt("11b")
def _():
    blatt.enthaelt("11b", r"$f'(x) \to 0$ für $x \to \infty$")
    f = ln(x)  # Gegenbeispiel
    assert grenzwert(f.diff(x), oo) == 0 and grenzwert(f, oo) == oo
    return Aussage(False)


@blatt("11c")
def _():
    blatt.enthaelt("11c", r"$f(x) \to 0$ für $x \to \infty$", r"$-5 \leq g(x) \leq 5$", "$x > 0$", r"$f(x) \cdot g(x) \to 0$")
    # Definition des Grenzwerts: Ist |f| < eps/5 und |g| <= 5, so ist |f g| < eps, für jedes eps > 0.
    eps, schranke = sp.symbols("eps schranke", positive=True)
    (grenze,) = werte(r"-5 \leq g \leq 5")
    (teil,) = grenze.teile
    assert teil.rechts == -teil.links == 5
    delta = sp.solve(sp.Eq(teil.rechts * schranke, eps), schranke)
    assert delta == [eps / 5] and delta[0].is_positive
    return Aussage(True)
