"""Rechnungen zu aufgaben/17_termumformung_analysis.md, allein aus dem Aufgabentext."""
from funktionen import *
from rechnen import *

blatt = Blatt("17_termumformung_analysis")


def _nachweis(stelle, name, *angaben):
    """Der vorgegebene Ableitungsterm stimmt mit der eigenen Ableitung überein."""
    blatt.enthaelt(stelle, *angaben)
    abl = blatt.gegeben(stelle, name).diff(x)
    assert identisch(vorgabe(blatt, stelle, f"{name}'(x)"), abl)
    return abl


for _s, _n, _b in (("1a", "f", r"$x \neq 0$"), ("1b", "g", "$x > 0$"), ("4a", "f", "$x > 0$"), ("4b", "g", "$x > 0$")):
    blatt(_s)(functools.partial(_nachweis, _s, _n, _b))


@blatt("2a")
def _():
    blatt.enthaelt("2", "einen einzigen Bruch")
    blatt.enthaelt("2a", "$x > 0$")
    return sp.together(blatt.gegeben("2a", "f").diff(x))


@blatt("2b")
def _():
    blatt.enthaelt("2b", "$x > -3$")
    f = blatt.gegeben("2b", "g")
    assert definitionsmenge(f, x + 3 > 0) == sp.Interval.open(-3, oo)
    return sp.together(f.diff(x))


@blatt("2c")
def _():
    blatt.enthaelt("2c", r"$x \neq 1$")
    f = blatt.gegeben("2c", "h")
    assert definitionsmenge(f, sp.Ne(x, 1)) == S.Reals - sp.FiniteSet(1)
    return sp.factor(f.diff(x))


F3 = blatt.gegeben("3", "f")


@blatt("3a")
def _():
    blatt.enthaelt("3", "$x > 0$")
    assert identisch(vorgabe(blatt, "3a", "f'(x)"), F3.diff(x))
    return F3.diff(x)


@blatt("3b")
def _():
    return sp.radsimp(sp.together(F3.diff(x)))


@blatt("3c")
def _():
    blatt.enthaelt("3c", "$f'(8)$")
    return Als(sp.radsimp(F3.diff(x).subs(x, 8)), r"f'\(8\)")


F5 = blatt.gegeben("5", "f")


@blatt("5a")
def _():
    blatt.enthaelt("5", r"$]-\infty;10]$")
    blatt.enthaelt("5a", "$x < 10$")
    assert definitionsmenge(F5, 10 - x >= 0) == sp.Interval(-oo, 10)
    assert identisch(vorgabe(blatt, "5a", "f'(x)"), F5.diff(x))
    return F5.diff(x)


@blatt("5b")
def _():
    blatt.enthaelt("5b", "beiden Punkte")
    punkte = extrema(F5, x, -50, R(999, 100))
    assert sp.solveset(sp.numer(sp.together(F5.diff(x))), x, sp.Interval.open(-oo, 10)) == {p[0] for _, p in punkte}
    return [{"H": hoch, "T": tief}[art](p) for art, p in punkte]


F6 = blatt.gegeben("6", "f")


@blatt("6a")
def _():
    assert identisch(vorgabe(blatt, "6a", "f'(x)"), F6.diff(x))
    return F6.diff(x)


@blatt("6b")
def _():
    return [{"H": hoch, "T": tief}[art](p) for art, p in extrema(F6)]


F7 = blatt.gegeben("7", "f")


@blatt("7a")
def _():
    blatt.enthaelt("7", "$x > 0$")
    assert identisch(vorgabe(blatt, "7a", "f'(x)"), F7.diff(x))
    return F7.diff(x)


@blatt("7b")
def _():
    anders = r"\dfrac{2\ln(x)}{x^2} - \left(\dfrac{\ln(x)}{x}\right)^2"
    blatt.enthaelt("7b", f"${anders}$")
    assert identisch(term(anders), F7.diff(x))
    return Begruendung()


@blatt("7c")
def _():
    w = sym("w")  # w = ln(x)
    zaehler = sp.expand(F7.diff(x).subs(x, exp(w)) * exp(2 * w))
    stellen = [exp(s) for s in sorted(sp.solve(sp.simplify(zaehler), w))]
    numerisch = vorzeichenwechsel(F7.diff(x), x, 0.01, 60.0)
    assert len(numerisch) == len(stellen) and all(abs(float(s) - p) < 1e-6 for s, p in zip(stellen, numerisch))
    abl, aus = F7.diff(x), []
    for s in stellen:
        links, rechts = abl.subs(x, s * R(9, 10)), abl.subs(x, s * R(11, 10))
        assert links * rechts < 0
        aus.append((hoch if links > 0 else tief)((s, sp.simplify(F7.subs(x, s)))))
    return aus


@functools.cache
def _rettung():
    blatt.enthaelt("8", r"$20\,\mathrm{m}$ vom Ufer", r"$100\,\mathrm{m}$ von $A$", r"$6\,\mathrm{m}$ pro Sekunde",
                   r"$1{,}5\,\mathrm{m}$ pro Sekunde", r"$0 \leq x \leq 100$")
    return (100 - x) / 6 + sqrt(x**2 + 20**2) / R(15, 10)


@blatt("8a")
def _():
    assert identisch(vorgabe(blatt, "8a", "t(x)"), _rettung())
    return Begruendung()


@blatt("8b")
def _():
    assert identisch(vorgabe(blatt, "8b", "t'(x)"), _rettung().diff(x))
    return _rettung().diff(x)


@blatt("8c")
def _():
    blatt.enthaelt("8c", "am kleinsten", "eine Dezimale")
    zeit = _rettung()
    ((art, (stelle, dauer)),) = extrema(zeit, x, 0, 100)
    assert art == "T" and dauer < zeit.subs(x, 0) and dauer < zeit.subs(x, 100)
    return [Als(Gerundet(stelle, 1), "kleinsten für x ="), Als(Gerundet(dauer, 1), "Sie beträgt", danach="^ Sekunden")]


F9, STAMM9 = blatt.gegeben("9", "f"), blatt.gegeben("9a", "F")


@blatt("9a")
def _():
    assert identisch(STAMM9.diff(x), F9) and definitionsmenge(STAMM9, sp.S.true) == S.Reals
    return STAMM9.diff(x)


@blatt("9b")
def _():
    blatt.enthaelt("9b", r"$\int_0^4 f(x) \,\mathrm{d}x$", "einzigen Logarithmus")
    wert_ = STAMM9.subs(x, 4) - STAMM9.subs(x, 0)
    assert gleich(wert_, integral(F9, 0, 4))
    return Als(sp.logcombine(wert_, force=True), r"\\int_0\^4")


@blatt("10a")
def _():
    f = blatt.gegeben("10a", "f")
    blatt.enthaelt("10a", "$x > 0$")
    return Aussage(gleich(vorgabe(blatt, "10a", "f'(x)"), f.diff(x)))


@blatt("10b")
def _():
    links, rechts = r"\dfrac{x - 9}{\sqrt{x} + 3}", r"\sqrt{x} - 3"
    blatt.enthaelt("10b", f"${links}$", f"${rechts}$", r"$x \geq 0$")
    s = sp.Symbol("s", nonnegative=True)  # s = Wurzel aus x, der Nenner s + 3 ist nie null
    assert (s + 3).is_positive
    return Aussage(sp.simplify(term(links).subs(x, s**2) - term(rechts).subs(x, s**2)) == 0)


@blatt("10c")
def _():
    return Aussage(gleich(vorgabe(blatt, "10c", "g'(x)"), blatt.gegeben("10c", "g").diff(x)))


F11 = blatt.gegeben("11", "f_a")


@blatt("11a")
def _():
    blatt.enthaelt("11", r"$[-3;\infty[$")
    blatt.enthaelt("11a", "$x > -3$")
    assert identisch(vorgabe(blatt, "11a", "f_a'(x)"), F11.diff(x))
    return F11.diff(x)


@blatt("11b")
def _():
    blatt.enthaelt("11b", "$x > -3$")
    (stelle,) = sp.solve(sp.numer(sp.together(F11.diff(x))), x)
    menge = loesungsmenge(stelle > -3, var=a)
    for w in (-9, 0, 2, 3, 4, 10):
        assert bool(menge.contains(w)) == bool(vorzeichenwechsel(F11.subs(a, w).diff(x), x, -2.9999, 30.0))
    return als_menge(menge)
