"""Rechnungen zu aufgaben/13_umkehrfunktion.md, allein aus dem Aufgabentext."""
from funktionen import *
from rechnen import *

blatt = Blatt("13_umkehrfunktion")
GANZ = S.Reals
TERM, DEF, WERTE = r"f\^\{-1\}\(x\)", r"D_\{f\^\{-1\}\}", r"W_\{f\^\{-1\}\}"


for _nr in ("3", "4", "5", "8", "10"):
    blatt.enthaelt(_nr, "$f^{-1}$")  # nur der Name der Umkehrfunktion


def _umkehr1(teil, name, angabe, menge):
    blatt.enthaelt(f"1{teil}", angabe)
    g, werte_ = umkehrung(blatt.gegeben(f"1{teil}", name), menge)
    return [Als(g, name + r"\^\{-1\}\(x\)"), Als(als_menge(werte_), rf"D_\{{{name}\^\{{-1\}}\}}")]


@blatt("1a")
def _():
    return _umkehr1("a", "f", r"$D_f = \mathbb{R}$", GANZ)


@blatt("1b")
def _():
    return _umkehr1("b", "g", r"$D_g = \mathbb{R}$", GANZ)


@blatt("1c")
def _():
    f = blatt.gegeben("1c", "h")
    assert definitionsmenge(f, f**2 >= 0) == sp.Interval(3, oo)
    return _umkehr1("c", "h", r"$D_h = [3;\infty[$", sp.Interval(3, oo))


@blatt("2a")
def _():
    f = blatt.gegeben("2", "f")
    assert monotonie(f, GANZ) == 1 and loesungsmenge(f.diff(x) > 0) == GANZ
    return Begruendung()


@blatt("2b")
def _():
    n1, n2 = nullstellen(blatt.gegeben("2", "g"))
    assert n1 != n2  # zwei Stellen mit demselben Wert
    return Begruendung()


@blatt("2c")
def _():
    blatt.enthaelt("2c", "größtmögliche Intervall", "Zahl $4$")
    g = blatt.gegeben("2", "g")
    ((_, (scheitel, _)),) = extrema(g)
    (menge,) = [i for i in (sp.Interval(-oo, scheitel), sp.Interval(scheitel, oo)) if i.contains(4) == True]
    monotonie(g, menge)
    assert identisch(g.subs(x, scheitel + u), g.subs(x, scheitel - u))  # jede Erweiterung wiederholt Werte
    return als_menge(menge)


def _aufgabe3():
    blatt.enthaelt("3", r"$D_f = ]-\infty;2]$")
    return blatt.gegeben("3", "f"), sp.Interval(-oo, 2)


@blatt("3a")
def _():
    f, menge = _aufgabe3()
    assert monotonie(f, menge) == -1
    return Als(als_menge(wertemenge(f, menge)), "W_f")


@blatt("3b")
def _():
    f, menge = _aufgabe3()
    g, werte_ = umkehrung(f, menge)
    return [Als(g, TERM), Als(als_menge(werte_), DEF), Als(als_menge(menge), WERTE)]


@functools.cache
def _kurve4():
    """Gitterpunkte des gezeichneten Graphen und die Kurve als Punktliste."""
    blatt.enthaelt("4", "$D_f = [-2;7]$", "streng monoton steigenden", "Beide Randpunkte", "ganzzahlige Koordinaten")
    linien = gezeichnet("13")["13_4"].axes[0].lines
    kurve = max(linien, key=lambda l: len(l.get_xdata()))
    punkte = [(float(p), float(q_)) for p, q_ in zip(*kurve.get_data())]
    assert all(p < q_ for (p, _), (q_, _) in zip(punkte, punkte[1:])) and all(p < q_ for (_, p), (_, q_) in zip(punkte, punkte[1:]))
    gitter = []
    for (x1, y1), (x2, y2) in zip(punkte, punkte[1:]):
        for s in range(-10, 11):
            if x1 - 1e-9 <= s <= x2 + 1e-9:
                hoehe = y1 + (y2 - y1) * (s - x1) / (x2 - x1)
                if abs(hoehe - round(hoehe)) < 1e-3 and (s, round(hoehe)) not in gitter:
                    gitter.append((s, round(hoehe)))
    raender = [tuple(map(round, p)) for p in (punkte[0], punkte[-1])]
    dicke = [l for l in linien if l.get_marker() == "o"]
    assert sorted(zip(*map(list, dicke[0].get_data()))) == raender == [gitter[0], gitter[-1]]
    assert raender[0][0] == -2 and raender[1][0] == 7
    return gitter, punkte


@blatt("4a")
def _():
    gitter, _ = _kurve4()
    (x1, y1), (x2, y2) = gitter[0], gitter[-1]
    return [Als(abgeschlossen(y1, y2), DEF), Als(abgeschlossen(x1, x2), WERTE)]


@blatt("4b")
def _():
    blatt.enthaelt("4b", "$f^{-1}(0)$")
    return [S(p) for p, q_ in _kurve4()[0] if q_ == 0]


@blatt("4c")
def _():
    blatt.enthaelt("4c", "beiden gemeinsamen Punkte")
    gitter, punkte = _kurve4()
    auf_diagonale = [(S(p), S(q_)) for p, q_ in gitter if p == q_]
    abstand = [q_ - p for p, q_ in punkte]  # f steigt: gemeinsame Punkte liegen auf y = x
    zeichen = [d > 0 for d in abstand if abs(d) > 1e-9]
    wechsel = sum(z1 != z2 for z1, z2 in zip(zeichen, zeichen[1:]))
    assert len(auf_diagonale) == 2 and wechsel == 1 and abs(abstand[0]) < 1e-9  # Randpunkt und ein Schnittpunkt
    return auf_diagonale


def _aufgabe5():
    blatt.enthaelt("5", r"$D_f = ]1;\infty[$")
    return blatt.gegeben("5", "f"), sp.Interval.open(1, oo)


@blatt("5a")
def _():
    assert monotonie(*_aufgabe5()) == -1
    return Begruendung()


@blatt("5b")
def _():
    return als_menge(wertemenge(*_aufgabe5()))


@blatt("5c")
def _():
    f, menge = _aufgabe5()
    g, werte_ = umkehrung(f, menge)
    return [Als(g, TERM), Als(als_menge(werte_), DEF), Als(als_menge(menge), WERTE)]


F6 = blatt.gegeben("6", "f")


def _urbild(f, ziel):
    """Einzige Stelle mit f(x) = ziel: numerisch gesucht, exakt bestätigt."""
    (naeherung,) = vorzeichenwechsel(f - ziel, x, -30.0, 30.0)
    exakt = sp.nsimplify(round(naeherung, 9))
    assert sp.simplify(f.subs(x, exakt) - ziel) == 0
    return exakt


@blatt("6a")
def _():
    assert loesungsmenge(F6.diff(x) > 0) == GANZ
    return Begruendung()


@blatt("6b")
def _():
    blatt.enthaelt("6b", "$g(1)$", "$g'(1)$")
    stelle = _urbild(F6, 1)
    return [Als(stelle, r"g\(1\)"), Als(1 / F6.diff(x).subs(x, stelle), r"g'\(1\)")]


@blatt("6c")
def _():
    blatt.enthaelt("6c", r"$(1 \mid g(1))$")
    stelle = _urbild(F6, 1)
    return stelle + (x - 1) / F6.diff(x).subs(x, stelle)


@blatt("6d")
def _():
    blatt.enthaelt("6d", r"$\dfrac{1}{1 + \mathrm{e}}$")
    stelle = _urbild(F6.diff(x), 1 + E)
    return (F6.subs(x, stelle), stelle)


P7 = blatt.gegeben("7", "p")
D7 = sp.Interval(0, 10)


@functools.cache
def _umkehr7():
    blatt.enthaelt("7", "$[0;10]$", "Hektopascal", "in Kilometern")
    return umkehrung(P7, D7)


@blatt("7a")
def _():
    assert monotonie(P7, D7) == -1
    return Begruendung()


@blatt("7b")
def _():
    g, werte_ = _umkehr7()
    assert gleich(blatt.gegeben("7b", "q").subs(sym("y"), 700), g.subs(x, 700)) and gleich(blatt.gegeben("7b", "q").subs(sym("y"), 400), g.subs(x, 400))
    return als_menge(werte_)


@blatt("7c")
def _():
    blatt.enthaelt("7c", r"$700\,\mathrm{hPa}$", "zwei Dezimalen")
    g, werte_ = _umkehr7()
    assert werte_.contains(700) == True
    return Als(Gerundet(g.subs(x, 700), 2), r"q\(700\)", danach="^ Kilometer")


@blatt("7d")
def _():
    blatt.enthaelt("7d", "$q'(700)$", "vier Dezimalen")
    g, _ = _umkehr7()
    return Als(Gerundet(g.diff(x).subs(x, 700), 4), r"q'\(700\)")


F8 = blatt.gegeben("8", "f")


@functools.cache
def _umkehr8():
    blatt.enthaelt("8", r"$D_f = [0;\infty[$")
    return umkehrung(F8, sp.Interval(0, oo))


@blatt("8a")
def _():
    g, werte_ = _umkehr8()
    return [Als(g, TERM), Als(als_menge(werte_), DEF)]


@blatt("8b")
def _():
    blatt.enthaelt("8b", "$y = x$")
    stellen = nullstellen(F8 - x, x, 0, None)
    assert len(stellen) == 2 and all(_umkehr8()[0].subs(x, s) == s for s in stellen)
    return [(s, s) for s in stellen]


@blatt("8c")
def _():
    s1, s2 = nullstellen(F8 - x, x, 0, None)
    inhalt = 2 * flaeche(F8 - x, s1, s2)
    assert gleich(inhalt, sp.Abs(integral(_umkehr8()[0] - F8, s1, s2)))
    return inhalt


F9 = blatt.gegeben("9", "f_a")


@blatt("9a")
def _():
    blatt.enthaelt("9", r"$\mathbb{R} \setminus \{1\}$", r"$a \neq -1$")
    assert identisch(sp.simplify(F9.subs(x, F9)), x)
    assert sp.solve(sp.together(F9 - 1).as_numer_denom()[0], a) == [-1]  # f_a nimmt den Wert 1 nie an
    return Begruendung()


@blatt("9b")
def _():
    y = sym("y")
    assert identisch(sp.solve(F9 - y, x)[0].subs(y, x), F9)  # Tausch von x und y ändert die Gleichung nicht
    return Begruendung()


@blatt("9c")
def _():
    blatt.enthaelt("9c", "keinen Punkt", "$y = x$")
    zaehler = sp.numer(sp.together(F9 - x))
    assert sp.solve(zaehler.subs(x, 1), a) == [-1]  # x = 1 ist für zugelassene a nie Lösung
    menge = loesungsmenge(sp.discriminant(zaehler, x) < 0, var=a) - sp.FiniteSet(-1)
    for w in (-5, -2, R(-1, 2), 0, 3):
        assert (sp.solveset(F9.subs(a, w) - x, x, GANZ) is S.EmptySet) == bool(menge.contains(w))
    return als_menge(menge)


@blatt("10a")
def _():
    f = 1 / x  # Gegenbeispiel auf R ohne 0
    assert sp.solve(sp.Eq(f, u), x) == [1 / u]
    return Aussage(f.subs(x, 1) < f.subs(x, -1))  # fallend auf beiden Ästen, aber f(-1) < f(1)


@blatt("10b")
def _():
    f = 5 - 2 * x  # Gegenbeispiel
    assert monotonie(f, GANZ) == -1
    return Aussage(monotonie(umkehrung(f, GANZ)[0], GANZ) == 1)


@blatt("10c")
def _():
    blatt.enthaelt("10c", "streng monoton steigend", "$y = x$")
    # Ist (p | q) gemeinsamer Punkt, so gilt f(p) = q und f(q) = p. Für p < q folgt q < p, für p > q folgt q > p.
    for f in (x**3, x**3 / 2 + x / 4, 2 * x - 3, sp.sinh(x) / 2):
        assert monotonie(f, GANZ) == 1
        doppelt = vorzeichenwechsel(f.subs(x, f) - x, x, -3.0, 3.5)
        assert doppelt and all(abs(float(f.subs(x, p)) - p) < 1e-6 for p in doppelt)
    return Aussage(True)
