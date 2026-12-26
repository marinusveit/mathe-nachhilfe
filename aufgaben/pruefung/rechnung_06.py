"""Rechnungen zu aufgaben/06_funktionenschar.md, allein aus dem Aufgabentext."""
from funktionen import *
from rechnen import *

blatt = Blatt("06_funktionenschar")


def ortskurve(punkte, parameter, proben):
    """Gleichung y(x) der Kurve durch alle Punkte (x(p), y(p)); an Probewerten des Parameters geprüft."""
    p = sp.Dummy("p", positive=True) if all(w > 0 for w in proben) else sp.Dummy("p", real=True)
    kurven = set()
    for px, py in punkte:
        lsg = sp.solve(sp.Eq(px, x), parameter)
        assert len(lsg) == 1, f"{px} = x: {lsg}"
        kurven.add(sp.simplify(sp.expand_log(py.subs(parameter, lsg[0]), force=True)))
    kurven = {next(k_ for k_ in kurven if gleich(k_, w)) for w in kurven}
    assert len(kurven) == 1, kurven
    kurve = kurven.pop()
    assert all(gleich(kurve.subs(x, px.subs(parameter, w)), py.subs(parameter, w)) for px, py in punkte for w in proben)
    return kurve


def gemeinsame_punkte(f, parameter):
    """Punkte, die für jeden Parameterwert auf dem Graphen liegen."""
    s1, s2 = sp.symbols("s1 s2", real=True)
    unterschied = sp.factor(f.subs(parameter, s1) - f.subs(parameter, s2))
    stellen = [w for w in sp.solve(unterschied, x) if not w.has(s1, s2)]
    punkte = [(w, sp.simplify(f.subs(x, w))) for w in sorted(stellen, key=float)]
    assert all(parameter not in p[1].free_symbols for p in punkte)
    return punkte


F1, F2, F3, F5, F6, F8, F9 = (blatt.gegeben(nr, name) for nr, name in
                              (("1", "f_k"), ("2", "f_a"), ("3", "f_k"), ("5", "f_a"), ("6", "f_a"), ("8", "f_a"), ("9", "f_a")))


def _scheitel(f, parameter):
    (stelle,) = sp.solve(f.diff(x), x)
    punkt = (stelle, sp.expand(f.subs(x, stelle)))
    for w in (-4, -1, 0, 3):
        assert extrema(f.subs(parameter, w)) == [("T", tuple(p.subs(parameter, w) for p in punkt))]
    return punkt


@blatt("1a")
def _():
    return tief(_scheitel(F1, k))


@blatt("1b")
def _():
    return ortskurve([_scheitel(F1, k)], k, (-4, -1, 0, 3))


@blatt("1c")
def _():
    blatt.enthaelt("1c", "genau einen Punkt")
    werte_k = sp.solve(sp.discriminant(F1, x), k)
    assert all(len(nullstellen(F1.subs(k, w))) == 1 for w in werte_k)
    return werte_k


@blatt("2a")
def _():
    punkte = gemeinsame_punkte(F2, a)
    assert len(punkte) == 2
    return punkte


@blatt("2b")
def _():
    blatt.enthaelt("2b", "im Koordinatenursprung", "Steigung $8$")
    return sp.solve(F2.diff(x).subs(x, 0) - 8, a)


@blatt("3a")
def _():
    blatt.enthaelt("3", r"$\mathbb{R} \setminus \{0\}$", r"$k \neq 0$")
    anzahl = lambda w: len(sp.solveset(F3.subs(k, w), x, S.Reals))
    (quadrat,) = sp.solve(F3.subs(x, sqrt(u)) * sqrt(u), u)  # x^2 = quadrat
    zwei, keine = loesungsmenge(quadrat > 0, var=k), loesungsmenge(quadrat < 0, var=k)
    for w in (-7, -1, R(-1, 5), R(1, 5), 1, 7):
        assert anzahl(w) == (2 if zwei.contains(w) == True else 0)
    return [Als(als_menge(zwei), "zwei", "kein"), Als(als_menge(keine), "kein", "zwei")]


@blatt("3b")
def _():
    blatt.enthaelt("3b", "$k < 0$", "keinen Extrempunkt", "$k > 0$")
    p = sp.Symbol("k", positive=True)
    assert all(sp.solveset(F3.subs(k, -w).diff(x), x, S.Reals) is S.EmptySet for w in (R(1, 3), 1, 6))
    assert sp.ask(sp.Q.positive(F3.subs(k, -p).diff(x).subs(x, sp.Symbol("s", positive=True))))
    links, rechts = sorted(sp.solve(F3.subs(k, p).diff(x), x), key=lambda s: float(s.subs(p, 1)))
    punkte = [(s.subs(p, k), sp.simplify(F3.subs(k, p).subs(x, s)).subs(p, k)) for s in (links, rechts)]
    for w in (R(1, 4), 1, 9):
        f, stelle = F3.subs(k, w), sqrt(w)
        assert [extrema(f, x, *g) for g in ((-30, R(-1, 100)), (R(1, 100), 30))] == [
            [("H", tuple(q_.subs(k, w) for q_ in punkte[0]))], [("T", tuple(q_.subs(k, w) for q_ in punkte[1]))]]
        assert stelle > 0
    return [hoch(punkte[0]), tief(punkte[1])]


@functools.cache
def _abbildung4():
    """{Name des Graphen: Parameterwert}, abgelesen an den gezeichneten Kurven und ihren Strichen."""
    blatt.enthaelt("4", "Graph I (durchgezogen)", "Graph II (gestrichelt)", "Graph III (gepunktet)", "ganzzahlige Koordinaten")
    strich = {"-": "I", "--": "II", ":": "III"}
    f, aus = blatt.gegeben("4", "f_a"), {}
    kurven = [l for l in gezeichnet("06")["06_4"].axes[0].lines if len(l.get_xdata()) > 100]
    for kurve in kurven:
        xs, ys = kurve.get_xdata(), kurve.get_ydata()
        (achse,) = [float(yy) for xx, yy in zip(xs, ys) if abs(xx) < 1e-9]
        assert abs(achse - round(achse)) < 1e-9
        (w,) = sp.solve(f.subs(x, 0) - round(achse), a)
        assert all(abs(float(f.subs({a: w, x: xx})) - yy) < 1e-6 for xx, yy in list(zip(xs, ys))[::40] if yy == yy)
        aus[strich[kurve.get_linestyle()]] = w
    assert len(aus) == len(kurven) == 3
    return aus


@blatt("4a")
def _():
    return [Als(w, rf"(?<!I){name}(?!I)") for name, w in _abbildung4().items()]


@blatt("4b")
def _():
    f = blatt.gegeben("4", "f_a")
    (w,) = sp.solve(f.diff(x, 2), a)  # Gerade: zweite Ableitung überall null
    return [Als(w, "a ="), Als(f.subs(a, w), "y =")]


@blatt("5a")
def _():
    quadrat = [w for w in sp.solve(F5.diff(x), a)][0]  # außer x = 0: x^2 = a
    assert identisch(quadrat, x**2) and F5.diff(x).subs(x, 0) == 0
    drei = loesungsmenge(a > 0, var=a)
    for w in (-6, -1, 0, R(1, 9), 1, 4):
        assert len(extrema(F5.subs(a, w))) == (3 if drei.contains(w) == True else 1)
    return [Als(als_menge(S.Reals - drei), r"\beine\b", "drei"), Als(als_menge(drei), "drei", r"\beine\b")]


def _wendepunkte5():
    p = sp.Symbol("a", positive=True)
    f = F5.subs(a, p)
    stellen = sorted(sp.solve(f.diff(x, 2), x), key=lambda s: float(s.subs(p, 1)))
    punkte = [(s, sp.expand(f.subs(x, s))) for s in stellen]
    for w in (R(1, 3), 3, 12):
        assert wendepunkte(F5.subs(a, w)) == [tuple(q_.subs(p, w) for q_ in pkt) for pkt in punkte]
    return p, punkte


@blatt("5b")
def _():
    blatt.enthaelt("5b", "$a > 0$")
    p, punkte = _wendepunkte5()
    assert len(punkte) == 2
    return [wende(tuple(q_.subs(p, a) for q_ in pkt)) for pkt in punkte]


@blatt("5c")
def _():
    blatt.enthaelt("5c", "$a > 0$")
    p, ((x1, y1), (x2, y2)) = _wendepunkte5()
    assert y1 == y2 and x1 == -x2
    (w,) = sp.solve(sp.Eq(x2**2, x**2), p) or [None]
    kurve = sp.expand(y2.subs(p, w))
    assert all(gleich(kurve.subs(x, s.subs(p, v_)), y1.subs(p, v_)) for s in (x1, x2) for v_ in (R(1, 3), 3, 5))
    seiten = [sp.Interval.open(*sorted((sp.limit(s, p, 0, "+"), sp.limit(s, p, oo)))) for s in (x1, x2)]
    return [kurve, als_menge(sp.Union(*seiten))]


@blatt("6a")
def _():
    blatt.enthaelt("6a", r"$a \leq 0$", "keinen Extrempunkt")
    s, w = sp.Symbol("s", positive=True), sp.Symbol("w", nonnegative=True)
    assert F6.diff(x).subs({a: -w, x: s}).is_positive
    return Begruendung()


def _extrem6():
    p, s = sp.Symbol("a", positive=True), sp.Symbol("s", positive=True)
    f = F6.subs({a: p, x: s})
    (stelle,) = sp.solve(f.diff(s), s)
    punkt = (stelle, sp.simplify(f.subs(s, stelle)))
    for w in (R(1, 8), R(1, 2), 2):
        abl = F6.subs(a, w).diff(x)
        q_ = stelle.subs(p, w)
        assert abl.subs(x, q_ / 2) > 0 > abl.subs(x, 2 * q_)
        assert len(vorzeichenwechsel(abl, x, 1e-3, 50.0)) == 1
    return p, punkt


@blatt("6b")
def _():
    blatt.enthaelt("6b", "$a > 0$")
    p, punkt = _extrem6()
    return hoch(tuple(q_.subs(p, a) for q_ in punkt))


@blatt("6c")
def _():
    p, (px, py) = _extrem6()
    s = sp.Symbol("s", positive=True)
    (w,) = sp.solve(px - s, p)
    kurve = sp.expand_log(sp.expand(py.subs(p, w)), force=True).subs(s, x)
    assert all(gleich(kurve.subs(x, px.subs(p, v_)), py.subs(p, v_)) for v_ in (R(1, 8), 2, 7))
    assert monotonie(1 / sqrt(2 * x), sp.Interval.open(0, oo)) == -1 and identisch(px.subs(p, 2), 1 / sqrt(S(4)))
    bereich = sp.Interval.open(sp.limit(px, p, oo), sp.limit(px, p, 0, "+"))
    return [kurve, als_menge(bereich)]


@blatt("6d")
def _():
    blatt.enthaelt("6d", "berührt", "zwei Dezimalen")
    p, (px, py) = _extrem6()
    (w,) = sp.solve(py, p)
    f = F6.subs(a, w)
    assert sp.simplify(f.subs(x, px.subs(p, w))) == 0 and sp.simplify(f.diff(x).subs(x, px.subs(p, w))) == 0
    return [w, Gerundet(w, 2)]


H7 = blatt.gegeben("7", "h_m")


@functools.cache
def _weite7():
    blatt.enthaelt("7", "$m > 0$", "Düse am Boden", "waagrechten Rasen")
    (weite,) = [s for s in sp.solve(H7, x) if s != 0]
    return sp.simplify(weite)


@blatt("7a")
def _():
    assert identisch(blatt.gegeben("7a", "w"), _weite7())
    assert all(H7.subs({m: w, x: _weite7().subs(m, w) / 2}) > 0 for w in (R(1, 5), 1, 4))
    return Begruendung()


@blatt("7b")
def _():
    weite = _weite7()
    ((art, (stelle, groesste)),) = extrema(weite, m, R(1, 1000), 60)
    assert art == "H" and weite.subs(m, 0) == 0 and grenzwert(weite, oo, m) == 0
    assert [s for s in sp.solve(weite.diff(m), m) if s > 0] == [stelle]
    return [Als(stelle, "m ="), Als(groesste, r"beträgt.*\\mathrm\{m\}")]


@blatt("7c")
def _():
    blatt.enthaelt("7c", r"$8\,\mathrm{m}$ waagrechter", r"genau $1\,\mathrm{m}$ hoch")
    lsg = [w for w in sp.solve(H7.subs(x, 8) - 1, m) if w > 0]
    assert len(lsg) == 2 and all(_weite7().subs(m, w) > 8 for w in lsg)  # der Strahl kommt so weit
    return lsg


@blatt("8a")
def _():
    blatt.enthaelt("8", r"$a \neq 0$")
    assert identisch(ln(F8), a * x)  # e-Funktion streng monoton: gleiche Werte nur bei a x = b x
    (stelle,) = sp.solve(a * x - b * x, x)
    for v_, w in ((-2, 1), (1, 3), (R(1, 2), -4)):
        assert len(vorzeichenwechsel(F8.subs(a, v_) - F8.subs(a, w), x, -8.0, 8.0)) == 1
    return (stelle, F8.subs(x, stelle))


@blatt("8b")
def _():
    blatt.enthaelt("8b", "senkrecht")
    steigung = F8.diff(x).subs(x, 0)
    return sp.solve(steigung * steigung.subs(a, b) + 1, b)


@blatt("8c")
def _():
    assert identisch(F8.subs(a, -a), F8.subs(x, -x))
    return Begruendung()


@blatt("9a")
def _():
    (punkt,) = gemeinsame_punkte(F9, a)
    lsg = sp.solve(F9.subs(x, u) - v, a)  # Punkt (u | v): genau ein a, außer bei u = x_S
    assert len(lsg) == 1 and sp.solve(sp.denom(sp.together(lsg[0])), u) == [punkt[0]]
    return punkt


@blatt("9b")
def _():
    return ortskurve([_scheitel(F9, a)], a, (-4, -1, 0, 3))


@blatt("9c")
def _():
    (s_x, s_y), = gemeinsame_punkte(F9, a)
    tx, ty = _scheitel(F9, a)
    (w,) = sp.solve(tx - s_x, a)
    assert ty.subs(a, w) == s_y  # S ist selbst ein Tiefpunkt
    assert loesungsmenge(ty <= s_y, var=a) == S.Reals  # kein Tiefpunkt liegt höher
    return Begruendung()


@blatt("10a")
def _():
    blatt.enthaelt("10a", r"$f_a(x) = g(x) + a \cdot h(x)$", "Nullstelle von $h$")
    g0, h0 = sp.symbols("g0 h0")
    return Aussage(sp.diff((g0 + a * h0).subs(h0, 0), a) == 0)  # Wert an der Stelle x0 hängt nicht von a ab


@blatt("10b")
def _():
    blatt.enthaelt("10b", "$y = x$", "Hochpunkt")
    f = blatt.gegeben("10b", "p_a")
    (stelle,) = sp.solve(f.diff(x), x)
    assert f.diff(x, 2) < 0 and identisch(f.subs(x, stelle), stelle)
    return Aussage(all(sp.solve(stelle - w, a) for w in (-3, -1, 0, 2)))  # negative x-Werte kommen nicht vor


@blatt("10c")
def _():
    f = (x - a)**2  # Gegenbeispiel
    (stelle,) = sp.solve(f.subs(a, 0) - f.subs(a, 2), x)
    return Aussage(all(f.subs({a: w, x: stelle}) == f.subs({a: 0, x: stelle}) for w in (0, 1, 2, 5)))
