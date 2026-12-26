"""Rechnungen zu aufgaben/16_kettenregel_verschachtelt.md, allein aus dem Aufgabentext."""
from funktionen import *
from rechnen import *
from rechnen import _funktion

blatt = Blatt("16_kettenregel_verschachtelt")


def _ableitung(stelle, name, bereich, bedingung):
    """Ableitung; der angegebene Definitionsbereich muss zu dem des Terms (im Innern) passen."""
    blatt.enthaelt(stelle, bereich)
    f = blatt.gegeben(stelle, name)
    menge = S.Reals if bedingung is None else loesungsmenge(bedingung)
    abl, y = f.diff(x), _funktion(f.diff(x), x)
    assert all((y(p) is not None) for p in VIELE if menge.contains(p) == True)
    if bedingung is not None:  # am Rand endet der Bereich, in dem der Term reell ist
        aussen = _funktion(f, x)
        assert all(aussen(p) is None for p in VIELE if menge.contains(p) != True and p not in (menge.start, menge.end))
    return abl


for _s, _n, _b, _bed in (("1a", "f", "$x > -1$", x > -1), ("1b", "g", r"$x < \frac{9}{4}$", x < R(9, 4)),
                         ("1c", "h", r"$x \in \mathbb{R}$", None), ("1d", "k", r"$x \in \mathbb{R}$", None),
                         ("2a", "f", r"$x \in \mathbb{R}$", None), ("2b", "g", "$x > 0$", x > 0),
                         ("2c", "h", r"$x \in \mathbb{R}$", None), ("3a", "f", r"$x > -\frac{1}{2}$", x > -R(1, 2)),
                         ("3b", "g", "$x > 0$", x > 0), ("3c", "h", r"$x \in \mathbb{R}$", None)):
    blatt(_s)(functools.partial(_ableitung, _s, _n, _b, _bed))


@blatt("4a")
def _():
    falsch = r"\dfrac{1}{7 - 2x}"
    blatt.enthaelt("4a", f"${falsch}$")
    abl = _ableitung("4a", "f", r"$x < \frac{7}{2}$", x < R(7, 2))
    assert identisch(abl / term(falsch), -2)  # genau die innere Ableitung fehlt
    return abl


@blatt("4b")
def _():
    falsch = r"1 \cdot 3\mathrm{e}^{3x}"
    blatt.enthaelt("4b", f"${falsch}$")
    f = blatt.gegeben("4b", "g")
    assert identisch(term(falsch), x.diff(x) * exp(3 * x).diff(x)) and not gleich(term(falsch), f.diff(x))  # u' v' statt Produktregel
    return f.diff(x)


F5 = blatt.gegeben("5", "f")


@blatt("5a")
def _():
    blatt.enthaelt("5", r"\left[-\frac{1}{2};\infty\right[")
    blatt.enthaelt("5a", r"$x > -\frac{1}{2}$")
    assert loesungsmenge(2 * x + 1 >= 0) == definitionsmenge(F5, 2 * x + 1 >= 0) == sp.Interval(-R(1, 2), oo)
    assert identisch(vorgabe(blatt, "5a", "f'(x)"), F5.diff(x))
    return F5.diff(x)


@blatt("5b")
def _():
    blatt.enthaelt("5b", r"$P(4 \mid f(4))$")
    return tangente(F5, 4)


@blatt("5c")
def _():
    ((art, punkt),) = extrema(F5, x, -R(49, 100), 50)
    assert art == "T" and sp.solveset(sp.together(F5.diff(x)), x, sp.Interval.open(-R(1, 2), oo)) == {punkt[0]}
    return tief(punkt)


F6 = blatt.gegeben("6", "f")


@blatt("6a")
def _():
    blatt.enthaelt("6a", r"$D = \mathbb{R}$")
    assert definitionsmenge(F6, F6.args[0] > 0) == S.Reals
    return Begruendung()


@blatt("6b")
def _():
    ((art, punkt),) = extrema(F6)
    assert art == "T"
    return tief(punkt)


@blatt("6c")
def _():
    assert identisch(vorgabe(blatt, "6c", "f''(x)"), F6.diff(x, 2))
    punkte = wendepunkte(F6)
    assert len(punkte) == 2
    return [F6.diff(x, 2), *[wende(p) for p in punkte]]


H7 = blatt.gegeben("7", "h")


def _zeitpunkt7():
    blatt.enthaelt("7", r"$t \geq 0$", "in Tagen", "in Metern")
    blatt.enthaelt("7b", r"$3{,}5\,\mathrm{m}$", "eine Dezimale")
    s = sp.symbols("s", positive=True)  # s = e^(-0,12 t)
    (potenz,) = sp.solve(H7.subs(exp(-R(12, 100) * t), s) - R(35, 10), s)
    stelle = -ln(potenz) / R(12, 100)
    assert stelle > 0 and sp.simplify(H7.subs(t, stelle)) == R(35, 10) and monotonie(H7, sp.Interval(0, oo), t) == 1
    return stelle


@blatt("7a")
def _():
    assert identisch(vorgabe(blatt, "7a", "h'(t)", "t"), H7.diff(t))
    return H7.diff(t)


@blatt("7b")
def _():
    stelle = _zeitpunkt7()
    return [Als(Gerundet(stelle, 1), "nach", danach="^ Tagen"), Als(sp.simplify(H7.diff(t).subs(t, stelle)), "wächst", danach="^ Metern pro Tag")]


@blatt("7c")
def _():
    blatt.enthaelt("7c", r"$3{,}5\,\mathrm{m}$")
    gleichung = vorgabe(blatt, "7c", "h'(t)", "t", {"h": (t, H7)})
    assert identisch(gleichung, H7.diff(t))
    rate = vorgabe(blatt, "7c", "h'(t)", "t", {"h": (t, h)})  # als Parabel in der Höhe h
    ((art, (hoehe, _)),) = extrema(rate, h)
    assert art == "H" and hoehe == R(35, 10) and H7.subs(t, 0) < hoehe < grenzwert(H7, oo, t)
    (p,) = vorzeichenwechsel(H7.diff(t, 2), t, 0.0, 100.0)
    assert abs(p - float(_zeitpunkt7())) < 1e-6
    return Begruendung()


@functools.cache
def _graphen8():
    """Zwei verschiedene Funktionen mit den Angaben aus Aufgabe 8."""
    blatt.enthaelt("8", r"Hochpunkt $H(2 \mid 3)$", r"Tiefpunkt $T(5 \mid -1)$", "Stellen $2$ und $5$", "keine Nullstellen")
    aus = []
    for zusatz in (1, (x - 3)**2 + 1):  # Faktor ohne Nullstellen
        s0, s1 = sp.symbols("s0 s1")
        stamm = sp.integrate(sp.expand((x - 2) * (x - 5) * zusatz), x)
        lsg = sp.solve([s1 * stamm.subs(x, 2) + s0 - 3, s1 * stamm.subs(x, 5) + s0 + 1], [s0, s1])
        f = sp.expand(lsg[s1] * stamm + lsg[s0])
        assert extrema(f) == [("H", (2, 3)), ("T", (5, -1))] and sp.solveset(f.diff(x), x, S.Reals) == {2, 5}
        aus.append(f)
    return aus


@blatt("8a")
def _():
    blatt.enthaelt("8a", r"$g(x) = \mathrm{e}^{-f(x)}$")
    f = sp.Function("f")(x)
    assert sp.simplify(exp(-f).diff(x) + f.diff(x) * exp(-f)) == 0
    return Begruendung()


@blatt("8b")
def _():
    ergebnisse = []
    for f in _graphen8():
        g = exp(-f)
        stellen = sorted(sp.solveset(f.diff(x), x, S.Reals))
        arten = ["T" if g.diff(x).subs(x, s - R(1, 9)) < 0 < g.diff(x).subs(x, s + R(1, 9)) else
                 "H" if g.diff(x).subs(x, s - R(1, 9)) > 0 > g.diff(x).subs(x, s + R(1, 9)) else None for s in stellen]
        ergebnisse.append([{"H": hoch, "T": tief}[art]((s, g.subs(x, s))) for art, s in zip(arten, stellen)])
    assert ergebnisse[0] == ergebnisse[1]
    return ergebnisse[0]


@blatt("8c")
def _():
    blatt.enthaelt("8c", "$k(x) = f(x^2 + 1)$")
    mengen = [sp.solveset(sp.factor(f.subs(x, x**2 + 1).diff(x)), x, S.Reals) for f in _graphen8()]
    assert mengen[0] == mengen[1]
    return sorted(mengen[0])


@blatt("9a")
def _():
    blatt.enthaelt("9", r"$f(x) = \mathrm{e}^{u(x)}$")
    u_ = sp.Function("u")(x)
    assert sp.simplify(vorgabe(blatt, "9a", "f''(x)", "x", {"u": (x, u_)}) - exp(u_).diff(x, 2)) == 0
    return Begruendung()


@blatt("9b")
def _():
    blatt.enthaelt("9b", "$u''(x) > 0$", "linksgekrümmt")
    d1, d2 = sp.Symbol("d1", real=True), sp.Symbol("d2", positive=True)
    assert ((d2 + d1**2) * exp(d1)).is_positive
    return Begruendung()


@blatt("9c")
def _():
    blatt.enthaelt("9c", "linksgekrümmt")
    u_ = ln(x**2 + 1)  # Gegenbeispiel: e^u = x^2 + 1
    assert loesungsmenge(sp.simplify(exp(u_)).diff(x, 2) > 0) == S.Reals
    return Aussage(loesungsmenge(sp.simplify(u_.diff(x, 2)) > 0) == S.Reals)


F10 = blatt.gegeben("10", "f_a")


def _extrem10():
    (stelle,) = sp.solve(F10.diff(x), x)
    punkt = (stelle, sp.simplify(F10.subs(x, stelle)))
    for w in (-3, 0, 2):
        assert extrema(F10.subs(a, w), x, -8, 8) == [("H", tuple(p.subs(a, w) for p in punkt))]
    return punkt


@blatt("10a")
def _():
    return hoch(_extrem10())


@blatt("10b")
def _():
    px, py = _extrem10()
    assert identisch(blatt.gegeben("10b", "g").subs(x, px), py)
    return Begruendung()


@blatt("10c")
def _():
    blatt.enthaelt("10c", "genau einen Punkt")
    hoch_a, hoch_b = F10.args[0], F10.args[0].subs(a, b)
    (stelle,) = sp.solve(sp.factor(hoch_a - hoch_b), x)
    return (stelle, F10.subs(x, stelle))
