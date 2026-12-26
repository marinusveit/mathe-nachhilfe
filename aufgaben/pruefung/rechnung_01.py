"""Rechnungen zu aufgaben/01_kurvendiskussion.md, allein aus dem Aufgabentext."""
from rechnen import *

blatt = Blatt("01_kurvendiskussion")

F1, F3, F4, F5, F6 = (blatt.gegeben(nr, "f") for nr in "13456")
F9 = blatt.gegeben("9", "f_a")
K8 = blatt.gegeben("8", "k")


@blatt("1a")
def _():
    return nullstellen(F1)


@blatt("1b")
def _():
    (h1,), (t1,) = hochpunkte(F1), tiefpunkte(F1)
    return [hoch(h1), tief(t1)]


def gerade(f):
    return identisch(f.subs(x, -x), f)


def ungerade(f):
    return identisch(f.subs(x, -x), -f)


@blatt("2a")
def _():
    f = blatt.gegeben("2a", "f")
    assert gerade(f) and not ungerade(f)
    return Begruendung()


@blatt("2b")
def _():
    f = blatt.gegeben("2b", "g")
    assert ungerade(f) and not gerade(f)
    return Begruendung()


@blatt("2c")
def _():
    f = blatt.gegeben("2c", "h")
    assert not gerade(f) and not ungerade(f)
    return Begruendung()


@blatt("3a")
def _():
    punkte = wendepunkte(F3)
    assert len(punkte) == 2
    return [wende(p) for p in punkte]


@blatt("3b")
def _():
    blatt.enthaelt("3b", "$f'(0) = 0$", "Stelle $0$")
    assert wert(F3.diff(x), 0) == 0
    assert 0 not in [p[0] for _, p in extrema(F3)]
    return Begruendung()


@blatt("4a")
def _():
    (stelle, _), = tiefpunkte(F4)
    assert not hochpunkte(F4)
    return [faellt(intervall(-oo, stelle, False, True)), steigt(intervall(stelle, oo, True, False))]


@blatt("4b")
def _():
    (stelle, _), = wendepunkte(F4)
    zweite = F4.diff(x, 2)
    assert wert(zweite, stelle - 1) < 0 < wert(zweite, stelle + 1)
    return [rechtsgekruemmt(intervall(-oo, stelle, False, True)), linksgekruemmt(intervall(stelle, oo, True, False))]


@blatt("5a")
def _():
    return [nullstellen(F5), Grenzfall(r"-\infty", grenzwert(F5, -oo)), Grenzfall(r"\infty", grenzwert(F5, oo))]


@blatt("5b")
def _():
    (h1,), (t1,) = hochpunkte(F5), tiefpunkte(F5)
    return [hoch(h1), tief(t1)]


@blatt("5c")
def _():
    blatt.enthaelt("5c", "f(x) = 1", r"\mathrm{e}^3 > 20")
    (h1,), (t1,) = hochpunkte(F5), tiefpunkte(F5)
    assert E**3 > 20 and h1[1] < 1 and h1[0] < t1[0]  # links vom Tiefpunkt ist der Hochpunkt der größte Wert
    assert t1[1] < 1 and grenzwert(F5, oo) == oo and grenzwert(F5, -oo) < 1
    assert len(vorzeichenwechsel(F5 - 1, x, -40.0, 10.0)) == 1
    return Begruendung()


@blatt("6a")
def _():
    return [offen(0, oo), nullstellen(F6, x, R(1, 1000), 50), Grenzfall("0^+", grenzwert(F6, 0)), Grenzfall(r"\infty", grenzwert(F6, oo))]


@blatt("6b")
def _():
    (punkt,) = extrema(F6, x, R(1, 1000), 50)
    assert punkt[0] == "H"
    return hoch(punkt[1])


@blatt("6c")
def _():
    punkte = wendepunkte(F6, x, R(1, 1000), 50)
    assert len(punkte) == 1
    return [wende(p) for p in punkte]


def _steckbrief7():
    blatt.enthaelt("7", "dritten Grades", "bezüglich des Koordinatenursprungs", r"Tiefpunkt $T(2 \mid -8)$")
    p, q_, r_, s_ = sp.symbols("p q r s")
    f = p*x**3 + q_*x**2 + r_*x + s_
    symmetrie = sp.Poly(f.subs(x, -x) + f, x).coeffs()
    lsg = sp.solve([*symmetrie, f.subs(x, 2) + 8, f.diff(x).subs(x, 2)], [p, q_, r_, s_], dict=True)
    assert len(lsg) == 1
    return f.subs(lsg[0])


@blatt("7a")
def _():
    f = _steckbrief7()
    assert tiefpunkte(f) == [(2, -8)]
    return f


@blatt("7b")
def _():
    return [hoch(p) for p in hochpunkte(_steckbrief7())]


@blatt("8a")
def _():
    (_, p), = extrema(K8, t, 0, 60)
    blatt.enthaelt("8", r"$t \geq 0$", "in Stunden", "Milligramm pro Liter")
    blatt.enthaelt("8a", "eine Dezimale")
    assert p[1] > K8.subs(t, 0) and grenzwert(K8, oo, t) == 0
    return [Als(p[0], danach="^ Stunden"), Als(p[1]), Als(Gerundet(p[1], 1), danach="^ Milligramm pro Liter")]


@blatt("8b")
def _():
    rate = K8.diff(t)
    (_, p), = extrema(rate, t, 0, 60)
    assert p[1] < rate.subs(t, 0) and grenzwert(rate, oo, t) == 0
    blatt.enthaelt("8b", "zwei Dezimalen")
    return [Als(p[0], danach="^ Stunden"), Als(p[1]), Als(Gerundet(p[1], 2), danach="^ Milligramm pro Liter und Stunde")]


@blatt("8c")
def _():
    blatt.enthaelt("8c", r"\lim_{t \to \infty} k(t)")
    return Grenzfall(r"\infty", grenzwert(K8, oo, t))


@blatt("9a")
def _():
    abl = F9.diff(x)
    rand = sorted(sp.solve(sp.discriminant(abl, x), a))
    anzahl = lambda w: len(extrema(F9.subs(a, w)))
    lo, hi = rand
    assert [anzahl(w) for w in (lo - 1, lo, 0, hi, hi + 1)] == [2, 0, 0, 0, 2]
    return Als(abgeschlossen(lo, hi), r"(?<![a-zA-Z])a(?![a-zA-Z])[^a-zA-Z]*(?:\\(?:in|leq)|$)")


@blatt("9b")
def _():
    lsg = sp.solve(F9.diff(x, 2), x)
    assert len(lsg) == 1 and all(len(wendepunkte(F9.subs(a, w))) == 1 for w in (-4, 0, 5))
    return lsg


@blatt("10a")
def _():
    assert len(wendepunkte(F3)) == 2 and len(extrema(F3)) == 1  # ein Gegenbeispiel widerlegt
    blatt.enthaelt("10a", "zwei Wendepunkte", "drei Extremstellen")
    return Aussage(False)


@blatt("10b")
def _():
    # allgemein: f' hat bei x0 die Entwicklung f'''(x0)/2 * u^2 + ..., also kein Vorzeichenwechsel
    d3, d4 = sp.symbols("d3 d4", nonzero=True)
    lokal = d3 * u**2 / 2 + d4 * u**3 / 6
    assert sp.limit(lokal / u**2, u, 0, "+") == sp.limit(lokal / u**2, u, 0, "-") == d3 / 2
    blatt.enthaelt("10b", "f'(x_0) = 0", "f''(x_0) = 0", r"f'''(x_0) \neq 0", "keine Extremstelle")
    return Aussage(True)
