"""Rechnungen zu aufgaben/01_kurvendiskussion.md, allein aus dem Aufgabentext."""
from rechnen import *

blatt = Blatt("01_kurvendiskussion")

F1 = x**3 - 6*x**2 + 9*x
F3 = x**4 - 4*x**3
F4 = (x - 2) * exp(x)
F5 = (x**2 - 3) * exp(x)
F6 = (ln(x) + 1) / x
K8 = 20 * t * exp(-t / 2)


@blatt("1a")
def _():
    return nullstellen(F1)


@blatt("1b")
def _():
    (h1,), (t1,) = hochpunkte(F1), tiefpunkte(F1)
    return [h1, t1]


def gerade(f):
    return identisch(f.subs(x, -x), f)


def ungerade(f):
    return identisch(f.subs(x, -x), -f)


@blatt("2a")
def _():
    f = x**4 - 5*x**2 + 4
    assert gerade(f) and not ungerade(f)


@blatt("2b")
def _():
    f = x**3 / (x**2 + 1)
    assert ungerade(f) and not gerade(f)


@blatt("2c")
def _():
    f = x**3 + 2*x**2
    assert not gerade(f) and not ungerade(f)


@blatt("3a")
def _():
    punkte = wendepunkte(F3)
    assert len(punkte) == 2
    return punkte


@blatt("3b")
def _():
    assert wert(F3.diff(x), 0) == 0
    assert 0 not in [p[0] for _, p in extrema(F3)]


@blatt("4a")
def _():
    (stelle, _), = tiefpunkte(F4)
    assert not hochpunkte(F4)
    return [intervall(-oo, stelle, False, True), intervall(stelle, oo, True, False)]


@blatt("4b")
def _():
    (stelle, _), = wendepunkte(F4)
    zweite = F4.diff(x, 2)
    assert wert(zweite, stelle - 1) < 0 < wert(zweite, stelle + 1)
    return [intervall(-oo, stelle, False, True), intervall(stelle, oo, True, False)]


@blatt("5a")
def _():
    return [nullstellen(F5), grenzwert(F5, -oo), grenzwert(F5, oo)]


@blatt("5b")
def _():
    (h1,), (t1,) = hochpunkte(F5), tiefpunkte(F5)
    return [h1, t1]


@blatt("5c")
def _():
    # exakt nicht lösbar: Anzahl der Lösungen numerisch über das Vorzeichen von f - 1
    from rechnen import _probe
    assert len(_probe(F5 - 1, x, -40.0, 10.0, 20000)) == 1
    assert E**3 > 20


@blatt("6a")
def _():
    return [offen(0, oo), nullstellen(F6, x, R(1, 1000), 50), grenzwert(F6, 0), grenzwert(F6, oo)]


@blatt("6b")
def _():
    (punkt,) = extrema(F6, x, R(1, 1000), 50)
    assert punkt[0] == "H"
    return [punkt[1]]


@blatt("6c")
def _():
    punkte = wendepunkte(F6, x, R(1, 1000), 50)
    assert len(punkte) == 1
    return punkte


def _steckbrief7():
    p, q_, r_, s_ = sp.symbols("p q r s")
    f = p*x**3 + q_*x**2 + r_*x + s_
    symmetrie = sp.Poly(f.subs(x, -x) + f, x).coeffs()
    lsg = sp.solve([*symmetrie, f.subs(x, 2) + 8, f.diff(x).subs(x, 2)], [p, q_, r_, s_], dict=True)
    assert len(lsg) == 1
    return f.subs(lsg[0]).subs(x, x)


@blatt("7a")
def _():
    f = _steckbrief7()
    assert tiefpunkte(f) == [(2, -8)]
    return f


@blatt("7b")
def _():
    return hochpunkte(_steckbrief7())


@blatt("8a")
def _():
    (_, p), = extrema(K8, t, 0, 60)
    assert p[1] > K8.subs(t, 0) and grenzwert(K8, oo, t) == 0
    return [p[0], p[1]]


@blatt("8b")
def _():
    rate = K8.diff(t)
    (_, p), = extrema(rate, t, 0, 60)
    assert p[1] < rate.subs(t, 0) and grenzwert(rate, oo, t) == 0
    return [p[0], p[1]]


@blatt("8c")
def _():
    return grenzwert(K8, oo, t)


@blatt("9a")
def _():
    abl = (x**3 + a*x**2 + 3*x).diff(x)
    rand = sorted(sp.solve(sp.discriminant(abl, x), a))
    anzahl = lambda w: len(extrema(x**3 + w*x**2 + 3*x))
    lo, hi = rand
    assert [anzahl(w) for w in (lo - 1, lo, 0, hi, hi + 1)] == [2, 0, 0, 0, 2]
    return abgeschlossen(lo, hi)


@blatt("9b")
def _():
    lsg = sp.solve((x**3 + a*x**2 + 3*x).diff(x, 2), x)
    assert len(lsg) == 1 and all(len(wendepunkte(x**3 + w*x**2 + 3*x)) == 1 for w in (-4, 0, 5))
    return lsg


@blatt("10a")
def _():
    assert len(wendepunkte(F3)) == 2 and len(extrema(F3)) == 1  # ein Gegenbeispiel widerlegt die Aussage


@blatt("10b")
def _():
    # allgemein: f' hat bei x0 die Entwicklung f'''(x0)/2 * u^2 + ..., also kein Vorzeichenwechsel
    d3, d4 = sp.symbols("d3 d4", nonzero=True)
    lokal = d3 * u**2 / 2 + d4 * u**3 / 6
    assert sp.limit(lokal / u**2, u, 0, "+") == sp.limit(lokal / u**2, u, 0, "-") == d3 / 2
