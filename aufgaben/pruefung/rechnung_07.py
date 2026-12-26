"""Rechnungen zu aufgaben/07_extremwertprobleme.md, allein aus dem Aufgabentext."""
from funktionen import *
from rechnen import *

blatt = Blatt("07_extremwertprobleme")


def randvergleich(f, var, menge):
    """((Stelle, größter Wert), (Stelle, kleinster Wert)) auf einem Intervall, Ränder eingeschlossen.

    Kommt ein nicht zugehöriger Rand dem Wert gleich, steht statt des Paars None; wird er mehrfach
    angenommen, ist die Stelle None.
    """
    lo, ro = menge.start, menge.end
    stellen = [s for s in sp.solve(f.diff(var), var) if s.is_real and menge.contains(s) == True]
    innen = vorzeichenwechsel(f.diff(var), var, float(lo), min(float(ro), 60.0))
    assert all(any(abs(float(s) - p) < 1e-6 for s in stellen) for p in innen), f"{innen} gegen {stellen}"
    kandidaten = {s: sp.simplify(f.subs(var, s)) for s in stellen}
    kandidaten |= {g: sp.simplify(f.subs(var, g)) for g, zu in ((lo, not menge.left_open), (ro, not menge.right_open)) if zu}
    grenzen = [sp.limit(f, var, lo, "+"), sp.limit(f, var, ro, "-")]
    aus = []
    for vz in (1, -1):
        stelle, bester = max(kandidaten.items(), key=lambda p: float(vz * p[1]))
        echt = all(vz * bester > vz * g for g, zu in zip(grenzen, (not menge.left_open, not menge.right_open)) if not zu)
        eindeutig = sum(gleich(bester, w) for w in kandidaten.values()) == 1
        aus.append((stelle if eindeutig else None, bester) if echt else None)
    return aus


@functools.cache
def _produkt1():
    blatt.enthaelt("1", "nicht negative", "$x + y = 12$", r"$x^2 \cdot y$")
    y = sym("y")
    (rest,) = sp.solve(x + y - 12, y)
    return x**2 * rest, rest, loesungsmenge(x >= 0, rest >= 0)


@blatt("1a")
def _():
    p, _, menge = _produkt1()
    return [p, als_menge(menge)]


@blatt("1b")
def _():
    p, rest, menge = _produkt1()
    stelle, groesster = randvergleich(p, x, menge)[0]
    return [Als(stelle, "x ="), Als(rest.subs(x, stelle), "y ="), Als(groesster, "größter Wert")]


F2 = blatt.gegeben("2", "f")


@functools.cache
def _rechteck2():
    blatt.enthaelt("2", r"$0 < u < 2\sqrt{3}$", "symmetrisch zur $y$-Achse", "auf der $x$-Achse")
    menge = loesungsmenge(u > 0, F2.subs(x, u) > 0, var=u)
    assert menge == sp.Interval.open(0, 2 * sqrt(3))
    ax = gezeichnet("07")["07_2"].axes[0]
    kurve = max(ax.lines, key=lambda l: len(l.get_xdata()))
    assert all(abs(float(F2.subs(x, p)) - q_) < 1e-9 for p, q_ in list(zip(kurve.get_xdata(), kurve.get_ydata()))[::40])
    ecken = ax.patches[0].get_xy()
    assert max(e[1] for e in ecken) == F2.subs(x, max(e[0] for e in ecken)) and min(e[1] for e in ecken) == 0
    return sp.expand(2 * u * F2.subs(x, u)), menge


@blatt("2a")
def _():
    assert identisch(blatt.gegeben("2a", "A"), _rechteck2()[0])
    return Begruendung()


@blatt("2b")
def _():
    stelle, inhalt = randvergleich(_rechteck2()[0], u, _rechteck2()[1])[0]
    return [Als(stelle, "u ="), Als(inhalt, "größter Flächeninhalt")]


F3 = blatt.gegeben("3", "f")


@blatt("3a")
def _():
    blatt.enthaelt("3a", "$[-3;5]$")
    gross, klein = randvergleich(F3, x, sp.Interval(-3, 5))
    return [maximum(gross[1]), minimum(klein[1])]


@blatt("3b")
def _():
    blatt.enthaelt("3b", "$[-3;b]$", "$b > -2$", "$f(-2)$")
    menge = loesungsmenge(F3 <= F3.subs(x, -2), x >= -3)
    assert isinstance(menge, sp.Interval) and menge.start == -3 and menge.end > -2
    return menge.end


@functools.cache
def _aquarium():
    blatt.enthaelt("4", "ohne Deckel", "quadratische Grundfläche", r"$32\,\mathrm{dm}^3$", r"$\mathrm{dm}^2$")
    (hoehe,) = sp.solve(a**2 * h - 32, h)
    return sp.expand(a**2 + 4 * a * hoehe), hoehe


@blatt("4a")
def _():
    blatt.enthaelt("4a", "$a > 0$")
    assert identisch(blatt.gegeben("4a", "O"), _aquarium()[0])
    return Begruendung()


@blatt("4b")
def _():
    flaeche_, hoehe = _aquarium()
    stelle, _ = randvergleich(flaeche_, a, sp.Interval.open(0, oo))[1]
    return [Als(stelle, r"a =.*\\mathrm\{dm\}$"), Als(hoehe.subs(a, stelle), r"h =.*\\mathrm\{dm\}$")]


def _scheibe(p1, p2):
    """Flächeninhalt des Rechtecks und Höhe, wenn die Ecke auf der Strecke p1 p2 liegt."""
    kante = p1[1] + R(p2[1] - p1[1], p2[0] - p1[0]) * (x - p1[0])
    return sp.expand(x * kante), kante, sp.Interval(p1[0], p2[0])


@functools.cache
def _scheibe5():
    blatt.enthaelt("5", r"$80\,\mathrm{cm}$", r"$60\,\mathrm{cm}$", r"$1\,\mathrm{cm}$", r"$(60 \mid 60)$", r"$(80 \mid 50)$")
    ax = gezeichnet("07")["07_5"].axes[0]
    umriss = {(float(p), float(q_)) for p, q_ in zip(*max(ax.lines, key=lambda l: len(l.get_xdata())).get_data())}
    assert umriss == {(0, 0), (80, 0), (80, 50), (60, 60), (0, 60)}, umriss
    return _scheibe((60, 60), (80, 50))


@blatt("5a")
def _():
    blatt.enthaelt("5a", r"$\mathrm{cm}^2$", r"$60 \leq x \leq 80$")
    inhalt, _, menge = _scheibe5()
    assert identisch(blatt.gegeben("5a", "A"), inhalt) and menge == sp.Interval(60, 80)
    return Begruendung()


@blatt("5b")
def _():
    inhalt, kante, menge = _scheibe5()
    stelle, groesster = randvergleich(inhalt, x, menge)[0]
    return [Als(stelle, danach="breit"), Als(kante.subs(x, stelle), danach="hoch"), Als(groesster, r"Flächeninhalt.*\\mathrm\{cm\}\^2")]


@blatt("5c")
def _():
    blatt.enthaelt("5c", r"$(50 \mid 60)$", r"$(80 \mid 30)$")
    inhalt, kante, menge = _scheibe((50, 60), (80, 30))
    stelle, _ = randvergleich(inhalt, x, menge)[0]
    return [Als(stelle, danach="breit"), Als(kante.subs(x, stelle), danach="hoch")]


F6 = blatt.gegeben("6", "f")


def _abstand_quadrat(px):
    return sp.expand((u - px)**2 + F6.subs(x, u)**2).subs(sp.Abs(u), u)


@blatt("6a")
def _():
    blatt.enthaelt("6", r"$[0;\infty[$", r"$u \geq 0$")
    blatt.enthaelt("6a", r"$Q(4 \mid 0)$")
    assert identisch(blatt.gegeben("6a", "d")**2, _abstand_quadrat(4))
    return Begruendung()


@blatt("6b")
def _():
    stelle, quadrat = randvergleich(_abstand_quadrat(4), u, sp.Interval(0, oo))[1]
    return [(stelle, F6.subs(x, stelle)), Als(sqrt(quadrat), "kleinster Abstand")]


@blatt("6c")
def _():
    blatt.enthaelt("6c", r"$Q_c(c \mid 0)$", "$c > 0$")
    quadrat = _abstand_quadrat(c)
    (scheitel,) = sp.solve(quadrat.diff(u), u)
    menge = loesungsmenge(scheitel <= 0, c > 0, var=c)
    for w in (R(1, 10), R(1, 2), R(3, 5), 2):
        naechster = max(scheitel.subs(c, w), 0)
        assert (naechster == 0) == bool(menge.contains(w))
    return als_menge(menge)


@functools.cache
def _konzert():
    blatt.enthaelt("7", "Kosten von $4$ Euro", r"$4 \leq p \leq 60$")
    n_ = blatt.gegeben("7", "n")
    p = sym("p")
    return p * n_ - 4 * n_, p, sp.Interval(4, 60)


@blatt("7a")
def _():
    assert identisch(blatt.gegeben("7a", "G"), _konzert()[0])
    return Begruendung()


@blatt("7b")
def _():
    blatt.enthaelt("7b", "auf ganze Euro genau")
    stelle, groesster = randvergleich(*_konzert())[0]
    return [Als(stelle, "Eintrittspreis"), Als(Gerundet(groesster, 0), "beträgt", danach="^ Euro")]


@blatt("7c")
def _():
    blatt.enthaelt("7c", "höchstens $20$ Euro", "auf ganze Euro genau", "um wie viel")
    g, p, _ = _konzert()
    (stelle, hier), (_, frei) = randvergleich(g, p, sp.Interval(4, 20))[0], randvergleich(*_konzert())[0]
    assert round(float(frei)) - round(float(hier)) == round(float(frei - hier))  # Runden vorher oder nachher
    return [Als(stelle, "Preis"), Als(Gerundet(frei - hier, 0), "um", danach="^ Euro kleiner")]


@functools.cache
def _zylinder():
    blatt.enthaelt("8", r"Grundkreisradius $6\,\mathrm{cm}$", r"Höhe $12\,\mathrm{cm}$")
    hoehe = sp.expand(12 * (6 - r) / 6)  # Strahlensatz an der Mantellinie
    ax = gezeichnet("07")["07_8"].axes[0]
    ecken = ax.patches[0].get_xy()
    assert hoehe.subs(r, max(e[0] for e in ecken)) == max(e[1] for e in ecken)
    assert {(float(p), float(q_)) for p, q_ in zip(*ax.lines[0].get_data())} == {(-6, 0), (6, 0), (0, 12)}
    return hoehe, pi * r**2 * hoehe, loesungsmenge(r > 0, hoehe > 0, var=r)


@blatt("8a")
def _():
    blatt.enthaelt("8a", "$0 < r < 6$")
    blatt.enthaelt("8a", "$h = 12 - 2r$")
    assert identisch(term("12 - 2r"), _zylinder()[0]) and _zylinder()[2] == sp.Interval.open(0, 6)
    return Begruendung()


@blatt("8b")
def _():
    hoehe, volumen, menge = _zylinder()
    stelle, groesstes = randvergleich(volumen, r, menge)[0]
    return [Als(stelle, r"r =.*\\mathrm\{cm\}$"), Als(hoehe.subs(r, stelle), r"h =.*\\mathrm\{cm\}$"), Als(groesstes, r"Volumen.*\\mathrm\{cm\}\^3")]


@blatt("8c")
def _():
    _, volumen, menge = _zylinder()
    return randvergleich(volumen, r, menge)[0][1] / (pi * 6**2 * 12 / 3)


F9 = blatt.gegeben("9", "f")


@functools.cache
def _dreieck9():
    blatt.enthaelt("9", r"$u \geq 0$")
    gerade = sp.expand(F9.diff(x).subs(x, u) * (x - u) + F9.subs(x, u))
    (schnitt,) = sp.solve(gerade, x)
    assert gleich(schnitt, u + 1) or schnitt.subs(u, 0) > 0
    return sp.simplify(schnitt * gerade.subs(x, 0) / 2)  # beide Achsenabschnitte sind für u >= 0 positiv


@blatt("9a")
def _():
    assert identisch(blatt.gegeben("9a", "A"), _dreieck9())
    return Begruendung()


@blatt("9b")
def _():
    stelle, groesster = randvergleich(_dreieck9(), u, sp.Interval(0, oo))[0]
    return [Als(stelle, "u ="), Als(groesster, "größter Flächeninhalt")]


@blatt("9c")
def _():
    inhalt = _dreieck9()
    assert randvergleich(inhalt, u, sp.Interval(0, oo))[1] is None  # Grenzwert 0 wird nie erreicht
    assert grenzwert(inhalt, oo, u) == 0 and loesungsmenge(inhalt > 0, u >= 0, var=u) == sp.Interval(0, oo)
    return Begruendung()


@blatt("10a")
def _():
    blatt.enthaelt("10a", "$[a;b]$", "$f'(x_0) = 0$")
    f = x**2  # Gegenbeispiel auf [0;1]: größter Wert am Rand
    stelle, _ = randvergleich(f, x, sp.Interval(0, 1))[0]
    return Aussage(f.diff(x).subs(x, stelle) == 0)


@blatt("10b")
def _():
    blatt.enthaelt("10b", "Diagonalenlänge $d$", "Quadrat")
    d, s = sp.symbols("d s", positive=True)
    quadrat = s**2 * (d**2 - s**2)  # Quadrat des Flächeninhalts
    (stelle,) = sp.solve(quadrat.diff(s), s)
    assert quadrat.subs(s, d / 100) < quadrat.subs(s, stelle) and quadrat.subs(s, d) == 0
    return Aussage(sp.simplify(sqrt(d**2 - stelle**2) - stelle) == 0)
