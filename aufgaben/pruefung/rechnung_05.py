"""Rechnungen zu aufgaben/05_verkettung_definitionsbereich.md, allein aus dem Aufgabentext."""
from funktionen import *
from rechnen import *

blatt = Blatt("05_verkettung_definitionsbereich")


@blatt("1a")
def _():
    f = blatt.gegeben("1a", "f")
    return als_menge(definitionsmenge(f, f.args[0] > 0))


@blatt("1b")
def _():
    f = blatt.gegeben("1b", "g")
    return als_menge(definitionsmenge(f, f**2 >= 0))


@blatt("1c")
def _():
    f = blatt.gegeben("1c", "h")
    return als_menge(definitionsmenge(f, sp.Ne(1 / f, 0)))


@blatt("1d")
def _():
    f = blatt.gegeben("1d", "k")
    return als_menge(definitionsmenge(f, sp.expand(25 / f**2) > 0))


def _aufgabe2():
    blatt.enthaelt("2", r"$x \geq 0$", "$h(x) = g(f(x))$", "$k(x) = f(g(x))$")
    f, g = blatt.gegeben("2", "f"), blatt.gegeben("2", "g")
    return f, g, g.subs(x, f), f.subs(x, g)


@blatt("2a")
def _():
    _, _, aussen_g, aussen_f = _aufgabe2()
    return [Als(aussen_g, r"h\(x\)"), Als(aussen_f, r"k\(x\)")]


@blatt("2b")
def _():
    f, _, aussen_g, aussen_f = _aufgabe2()
    return [Als(als_menge(definitionsmenge(aussen_g, f >= 0)), "D_h"),
            Als(als_menge(definitionsmenge(aussen_f, x >= 0)), "D_k")]


def _ableitung(teil, name):
    f = blatt.gegeben(f"3{teil}", name)
    return f.diff(x)


for _teil, _name in zip("abcd", "fghk"):
    blatt(f"3{_teil}")(functools.partial(_ableitung, _teil, _name))


@blatt("3e")
def _():
    blatt.enthaelt("3e", r"$x > -\frac{5}{6}$")
    f = blatt.gegeben("3e", "p")
    assert loesungsmenge(f**2 > 0) == sp.Interval.open(-R(5, 6), oo)
    return f.diff(x)


def _aus_parabel(verkettung, bedingung):
    """Definitionsmenge für mehrere passende Parabeln; sie darf nur von den Angaben abhängen."""
    blatt.enthaelt("4", "quadratischen", "nach unten geöffnete", "$-2$", "$6$")
    parabeln = [-s * (x + 2) * (x - 6) for s in (R(1, 3), 1, 5)]
    mengen = {definitionsmenge(verkettung(f), bedingung(sp.expand(f))) for f in parabeln}
    assert len(mengen) == 1
    return als_menge(mengen.pop())


@blatt("4a")
def _():
    blatt.enthaelt("4a", r"\ln(f(x))")
    return _aus_parabel(ln, lambda f: f > 0)


@blatt("4b")
def _():
    blatt.enthaelt("4b", r"\sqrt{f(x)}")
    return _aus_parabel(sqrt, lambda f: f >= 0)


@blatt("4c")
def _():
    blatt.enthaelt("4c", r"\dfrac{1}{f(x)}")
    return _aus_parabel(lambda f: 1 / f, lambda f: sp.Ne(f, 0))


@blatt("4d")
def _():
    blatt.enthaelt("4d", r"\dfrac{1}{\sqrt{-f(x)}}")
    return _aus_parabel(lambda f: 1 / sqrt(-f), lambda f: f < 0)


@functools.cache
def _graphen5():
    """Zwei verschiedene Funktionen mit allen Angaben aus Aufgabe 5."""
    blatt.enthaelt("5", "genau zwei Extrempunkte", r"Tiefpunkt $T(-1 \mid 0)$", r"Hochpunkt $H(3 \mid 4)$", "an der Stelle $5$",
                   r"$P(1 \mid 2)$", r"Steigung $\frac{3}{2}$", r"$g(x) = \ln(f(x))$")
    ko = sp.symbols("k0:4")
    ansatz = sum(w * x**i for i, w in enumerate(ko))
    abl = ansatz.diff(x)
    (lsg,) = sp.solve([ansatz.subs(x, -1), abl.subs(x, -1), ansatz.subs(x, 3) - 4, abl.subs(x, 3)], ko, dict=True)
    kubisch = sp.factor(ansatz.subs(lsg))
    andere = kubisch + (x + 1)**2 * (5 - x) * (x - 3)**2 * (x - 1)**2 / 2000
    for f in (kubisch, andere):
        abl = f.diff(x)
        assert [f.subs(x, p) for p in (-1, 3, 5, 1)] == [0, 4, 0, 2]
        assert [abl.subs(x, p) for p in (-1, 3, 1)] == [0, 0, R(3, 2)]
        assert [round(p, 6) for p in vorzeichenwechsel(abl, x, -60, 60)] == [-1, 3]
        assert [round(p, 6) for p in vorzeichenwechsel(f, x, -60, 60)] == [5]
        assert sp.solveset(f, x, S.Reals) == {-1, 5}
    return kubisch, andere


def _eindeutig(rechnung):
    ergebnisse = [rechnung(f) for f in _graphen5()]
    assert ergebnisse[0] == ergebnisse[1], ergebnisse
    return ergebnisse[0]


@blatt("5a")
def _():
    def menge(f):
        teile = [i for i in (sp.Interval.open(-oo, -1), sp.Interval.open(-1, 5), sp.Interval.open(5, oo))
                 if {f.subs(x, p) > 0 for p in VIELE if i.contains(p)} == {S.true}]
        return als_menge(sp.Union(*teile, evaluate=False))
    return _eindeutig(menge)


@blatt("5b")
def _():
    blatt.enthaelt("5b", r"$x \to -1$", r"$x \to 5^-$")
    links, rechts, fuenf = _eindeutig(lambda f: (grenzwert(ln(f), -1, x, "-"), grenzwert(ln(f), -1, x, "+"), grenzwert(ln(f), 5, x, "-")))
    assert links == rechts
    return [Grenzfall("-1", links), Grenzfall("5^-", fuenf)]


@blatt("5c")
def _():
    blatt.enthaelt("5c", "$g'(1)$")
    return Als(_eindeutig(lambda f: wert(ln(f).diff(x), 1)), r"g'\(1\)")


@blatt("5d")
def _():
    def extrem(f):
        g = ln(f)
        stellen = vorzeichenwechsel(sp.cancel(g.diff(x)), x, -60.0, 4.999)
        assert [round(p, 6) for p in stellen] == [3] and wert(g.diff(x), 2) > 0 > wert(g.diff(x), 4)
        return (S(3), wert(g, 3))
    return hoch(_eindeutig(extrem))


@functools.cache
def _tabelle6():
    zeilen = {}
    for zeile in blatt.text("6").splitlines():
        if zeile.startswith("| $"):
            name, *zahlen = [bl.formeln(z)[0] for z in zeile.strip("|").split("|")]
            zeilen[name] = [term(z) for z in zahlen]
            blatt.enthaelt("6", *[f"${z}$" for z in map(str, zeilen[name])])
    stellen = zeilen["x"]
    assert len(zeilen) == 5 and all(len(z) == len(stellen) for z in zeilen.values())
    paare = []
    for zusatz in (0, sp.prod([(x - s)**2 for s in stellen]) / 7):
        paar = {}
        for name in "fg":
            ko = sp.symbols("k0:8")
            p = sum(w * x**i for i, w in enumerate(ko))
            gl = [p.subs(x, s) - w for s, w in zip(stellen, zeilen[f"{name}(x)"])]
            gl += [p.diff(x).subs(x, s) - w for s, w in zip(stellen, zeilen[f"{name}'(x)"])]
            paar[name] = p.subs(sp.solve(gl, ko, dict=True)[0]) + zusatz
        paare.append((paar["f"], paar["g"]))
    return paare


def _mit_tabelle(rechnung):
    ergebnisse = [rechnung(f, g) for f, g in _tabelle6()]
    assert ergebnisse[0] == ergebnisse[1]
    return ergebnisse[0]


def _verkettet(aussen, innen, stelle):
    """(Wert, Ableitung) von aussen(innen(x)) an der Stelle, mit der Tangente an die innere Funktion."""
    e = sp.symbols("e")
    w, s = innen.subs(x, stelle), innen.diff(x).subs(x, stelle)
    lokal = aussen.subs(x, w + s * e)
    return lokal.subs(e, 0), sp.diff(lokal, e).subs(e, 0)


@blatt("6a")
def _():
    blatt.enthaelt("6a", "$h(x) = g(f(x))$", "$h(1)$", "$h'(1)$")
    y0, y1 = _mit_tabelle(lambda f, g: _verkettet(g, f, 1))
    return [Als(y0, r"h\(1\)"), Als(y1, r"h'\(1\)")]


@blatt("6b")
def _():
    blatt.enthaelt("6b", "$k(x) = f(g(x))$", "$k'(3)$")
    return Als(_mit_tabelle(lambda f, g: _verkettet(f, g, 3))[1], r"k'\(3\)")


@blatt("6c")
def _():
    blatt.enthaelt("6c", r"$p(x) = \left(f(x)\right)^2$", r"$q(x) = \mathrm{e}^{g(x)}$", "$p'(4)$", "$q'(4)$")
    p1, q1 = _mit_tabelle(lambda f, g: (wert((f**2).diff(x), 4), wert(exp(g).diff(x), 4)))
    return [Als(p1, r"p'\(4\)"), Als(q1, r"q'\(4\)")]


def _boot():
    """(Seillänge, waagrechte Entfernung) aus dem rechtwinkligen Dreieck."""
    blatt.enthaelt("7", r"$2\,\mathrm{m}$ höher", "$t = 0$", r"$10\,\mathrm{m}$ lang", r"$0{,}5\,\mathrm{m}$ pro Sekunde")
    seil = 10 - R(1, 2) * t
    return seil, sqrt(sp.expand(seil**2 - 2**2))


@blatt("7a")
def _():
    assert identisch(blatt.gegeben("7a", "a")**2, _boot()[1]**2)
    return _boot()[1]


@blatt("7b")
def _():
    blatt.enthaelt("7b", r"$\sqrt{0{,}25t^2 - 10t + 96}$", r"$t \geq 24$")
    seil, entfernung = _boot()
    ganz = definitionsmenge(entfernung, entfernung**2 >= 0, var=t)
    sinnvoll = loesungsmenge(t >= 0, seil >= 2, var=t)  # das Seil ist nie kürzer als der Höhenunterschied
    assert sinnvoll.is_subset(ganz) and seil.subs(t, 24) < 0 and monotonie(seil, sp.Interval(24, oo), t) == -1
    return [als_menge(ganz), als_menge(sinnvoll)]


@blatt("7c")
def _():
    blatt.enthaelt("7c", "$a'(8)$", "zwei Dezimalen")
    return Als(Gerundet(wert(_boot()[1].diff(t), 8, t), 2), r"a'\(8\)")


@blatt("7d")
def _():
    blatt.enthaelt("7d", r"$t \to 16^-$")
    return Grenzfall("16^-", grenzwert(_boot()[1].diff(t), 16, t, "-"), 1)


F8 = blatt.gegeben("8", "f")
D8 = definitionsmenge(F8, sp.Ne(x, 5), F8.args[0] > 0)


@blatt("8a")
def _():
    return als_menge(D8)


@blatt("8b")
def _():
    assert identisch(vorgabe(blatt, "8b", "f'(x)"), F8.diff(x))
    return F8.diff(x)


@blatt("8c")
def _():
    monotonie(F8, D8)
    return Begruendung()


F9 = blatt.gegeben("9", "f_a")
RADIKAND9 = F9.args[0]


@blatt("9a")
def _():
    blatt.enthaelt("9a", r"$D_a = \mathbb{R}$")
    menge = loesungsmenge(sp.discriminant(RADIKAND9, x) < 0, var=a)
    for w in (-3, 5, 9, 10, 20):
        assert (loesungsmenge(RADIKAND9.subs(a, w) > 0) == S.Reals) == bool(menge.contains(w))
    return als_menge(menge)


def _fehlend(w):
    return S.Reals - loesungsmenge(RADIKAND9.subs(a, w) > 0)


@blatt("9b")
def _():
    blatt.enthaelt("9b", "genau eine reelle Zahl")
    (w,) = sp.solve(sp.discriminant(RADIKAND9, x), a)
    (zahl,) = _fehlend(w)
    return [Als(w, "a ="), Als(zahl, "Zahl")]


@blatt("9c")
def _():
    blatt.enthaelt("9c", "Länge $4$")
    n1, n2 = sp.solve(RADIKAND9, x)
    (w,) = sp.solve(sp.expand((n2 - n1)**2) - 4**2, a)
    assert _fehlend(w).measure == 4
    return w


def _aufgabe10():
    blatt.enthaelt("10", "$[0;4]$", "streng monoton fallend", "$f(0) = 6$", "$f(4) = -2$", "$h(x) = f(x^2 - 5)$")
    innen, grund = x**2 - 5, sp.Interval(0, 4)
    aussen = [6 - 2 * x, 6 - x**2 / 2, 6 - 4 * sqrt(x)]
    for f in aussen:
        assert monotonie(f, grund) == -1 and f.subs(x, 0) == 6 and f.subs(x, 4) == -2
    return aussen, innen, loesungsmenge(innen >= grund.start, innen <= grund.end)


@blatt("10a")
def _():
    return als_menge(_aufgabe10()[2])


@blatt("10b")
def _():
    aussen, innen, menge = _aufgabe10()
    stellen = sp.solveset(innen, x, menge)  # f fällt streng, also innen möglichst klein
    assert min(innen.subs(x, p) for i in menge.args for p in (i.start, i.end)) == 0
    for f in aussen:
        hoechster = f.subs(x, 0)
        assert all(f.subs(x, innen).subs(x, p) < hoechster for p in VIELE if menge.contains(p) == True)
    return [maximum(hoechster), *[Als(s) for s in stellen]]


@blatt("11a")
def _():
    f, g = blatt.gegeben("11a", "f"), blatt.gegeben("11a", "g")
    df = definitionsmenge(f, f.args[0] > 0)
    dg = loesungsmenge(*[s.args[0] > 0 for s in g.args])
    return Aussage(df == dg)


@blatt("11b")
def _():
    blatt.enthaelt("11b", "ausschließlich positiven", r"$w(x) = \ln(u(x))$")
    u_ = sp.Function("u")(x)
    assert sp.simplify(ln(u_).diff(x) * u_ - u_.diff(x)) == 0  # w' = u'/u hat das Vorzeichen von u'
    for f in (x**2 + 1, exp(x) * (x**2 - 3) + 10, x**4 - 2 * x**2 + 3):
        lage = [[round(p, 6) for p in vorzeichenwechsel(g.diff(x), x, -20, 20)] for g in (f, ln(f))]
        assert lage[0] == lage[1] and lage[0]
    return Aussage(True)


@blatt("11c")
def _():
    blatt.enthaelt("11c", r"$s(x) = \sqrt{v(x)}$", "streng monoton steigende")
    v_ = exp(x)
    assert monotonie(v_, S.Reals) == 1
    return Aussage(loesungsmenge(v_ >= 0).inf != -oo)  # Gegenbeispiel: Definitionsmenge ist ganz R
