"""Rechnungen zu aufgaben/03_graphen_zuordnen.md, allein aus Aufgabentext und gezeichneten Kurven."""
import itertools

from ablesen import *
from rechnen import *

NAME = "03_graphen_zuordnen"
blatt = Blatt(NAME)
K = kurven("03")


def zuordnen(namen: dict, funktionen: tuple[str, ...]) -> dict[str, str]:
    """Die einzige Zuordnung, bei der jede Funktion die Ableitung der vorhergehenden ist."""
    treffer = [p for p in itertools.permutations(namen)
               if all(identisch(namen[p1].diff(x), namen[p2]) for p1, p2 in zip(p, p[1:]))]
    assert len(treffer) == 1, treffer
    return dict(zip(treffer[0], funktionen))


def _f1():
    blatt.enthaelt("1", "Nullstellen von $f'$ sind $-2$ und $1$", "Extremstellen von $f'$ sind $-2$ und $0$", "vierten Grades")
    f1 = K["1_f'"]
    assert nullstellen(f1) == [-2, 1] and [p[0] for _, p in extrema(f1)] == [-2, 0] and sp.degree(f1, x) == 3
    return sp.integrate(f1, x)


@blatt("1a")
def _():
    ((art, p),) = extrema(_f1())
    assert art == "H" and p[0] != -2
    return maximum(p[0])


@blatt("1b")
def _():
    ((_, p),) = extrema(_f1())
    return [steigt(intervall(-oo, p[0], False, True)), faellt(intervall(p[0], oo, True, False))]


@blatt("1c")
def _():
    return [p[0] for p in wendepunkte(_f1())]


def _satz2():
    blatt.enthaelt("2", "A (gepunktet), B (gestrichelt) und C (durchgezogen)", "ganzzahlige $x$-Koordinaten")
    graphen = {s: K[f"2_{s}"] for s in "ABC"}
    for g in graphen.values():
        stellen = [p for _, p in extrema(g)] + (wendepunkte(g) if g.diff(x, 2) != 0 else [])
        assert all(p[0].is_integer for p in stellen)
    zu = zuordnen(graphen, ("F", "f", "f'"))
    return zu, {f: graphen[s] for s, f in zu.items()}


@blatt("2a")
def _():
    assert zuordnung(wortlaut(NAME, "2a")) == _satz2()[0]
    return Begruendung()


@blatt("2b")
def _():
    f = _satz2()[1]
    ((stelle, _),) = wendepunkte(f["F"])
    return [Als(stelle, "Wende"), Als(wert(f["f"], stelle), rf"Steigung.*F'\({stelle}\)")]


def _f3():
    blatt.enthaelt("3", "Nullstellen $-2$ und $2$", "Parabel")
    f2 = K["3_f''"]
    assert nullstellen(f2) == [-2, 2] and sp.degree(f2, x) == 2
    return f2


@blatt("3a")
def _():
    f2 = _f3()
    lo, hi = nullstellen(f2)
    assert wert(f2, lo - 1) < 0 < wert(f2, 0) and wert(f2, hi + 1) < 0
    return [linksgekruemmt(abgeschlossen(lo, hi)), rechtsgekruemmt(intervall(-oo, lo, False, True)),
            rechtsgekruemmt(intervall(hi, oo, True, False)), Als(lo, "Wende"), Als(hi)]


@blatt("3b")
def _():
    blatt.enthaelt("3b", "$f'(-1) < f'(1)$")
    f2 = _f3()
    assert integral(f2, -1, 1) > 0 and not [s for s in nullstellen(f2) if -1 <= s <= 1]
    return Begruendung()


def _f4():
    blatt.enthaelt("4", r"$(-1 \mid 3)$", r"$(3 \mid -1)$", r"$W(1 \mid 1)$", r"$(3 \mid -2)$", "dritten Grades")
    f = K["4_f"]
    assert hochpunkte(f) == [(-1, 3)] and tiefpunkte(f) == [(3, -1)] and wendepunkte(f) == [(1, 1)]
    assert identisch(tangente(f, 1), K["4_Tangente"]) and wert(K["4_Tangente"], 3) == -2
    return f


@blatt("4a")
def _():
    blatt.enthaelt("4a", "$f'(x) < 0$", "offene Intervall")
    lo, hi = nullstellen(_f4().diff(x))
    assert wert(_f4().diff(x), (lo + hi) / 2) < 0
    return [lo, hi, offen(lo, hi)]


@blatt("4b")
def _():
    blatt.enthaelt("4b", "$f'(1)$")
    steigung = R(-2 - 1, 3 - 1)  # aus W und dem zweiten Punkt der Tangente
    assert steigung == wert(_f4().diff(x), 1) and [p[1] for p in tiefpunkte(_f4().diff(x))] == [steigung]
    return Als(steigung, r"f'\(1\)")


@blatt("4c")
def _():
    ((_, scheitel),) = extrema(_f4().diff(x))
    return scheitel


def _f5():
    blatt.enthaelt("5", "Nullstelle $0$", "Extremstelle $2$", "Der Graph C ist eine Gerade")
    f = K["5_f"]
    assert nullstellen(f) == [0] and [p[0] for _, p in extrema(f)] == [2] and grenzwert(f, oo) == 0
    assert sp.degree(K["5_C"], x) == 1
    return f


@blatt("5a")
def _():
    f = _f5()
    (richtig,) = [s for s in "ABC" if identisch(f.diff(x), K[f"5_{s}"])]
    assert identisch(K["5_A"], -f.diff(x))  # A hat überall das falsche Vorzeichen
    assert grenzwert(K["5_C"], oo) == -oo and grenzwert(f.diff(x), oo) == 0
    assert re.findall(r"\b[ABC]\b", wortlaut(NAME, "5a"))[0] == richtig
    return Begruendung()


@blatt("5b")
def _():
    f = _f5()
    (stelle,) = nullstellen(f)
    assert wert(f, stelle - 1) < 0 < wert(f, stelle + 1)
    zeile = wortlaut(NAME, "5b")  # gefragt ist nur die Art, nicht die Stelle
    assert "Minim" in zeile and "Maxim" not in zeile
    return Begruendung()


@blatt("5c")
def _():
    ((_, p),) = extrema(_f5())
    return p[0]


def _f6():
    blatt.enthaelt("6", r"$(0 \mid 2)$, $(2 \mid 2)$, $(4 \mid -2)$ und $(6 \mid 0)$", "$[0;6]$", r"$J(x) = \int_0^x f(t)\,\mathrm{d}t$")
    ecken = bildkonstante("03", "ECKEN_6")
    assert ecken == [(0, 2), (2, 2), (4, -2), (6, 0)]
    return [(x1, x2, y1 + R(y2 - y1, x2 - x1) * (x - x1)) for (x1, y1), (x2, y2) in zip(ecken, ecken[1:])]


def _j6(bis):
    return sum(sp.integrate(g, (x, lo, min(hi, bis))) for lo, hi, g in _f6() if lo < bis)


@blatt("6a")
def _():
    blatt.enthaelt("6a", "$J(2)$, $J(3)$ und $J(6)$")
    return [Als(_j6(S(s)), rf"J\({s}\)") for s in (2, 3, 6)]


@blatt("6b")
def _():
    stellen = [S(0), S(6), *[s for lo, hi, g in _f6() if g.diff(x) != 0 for s in nullstellen(g, x, lo, hi)]]
    beste = max(stellen, key=_j6)
    return Als(_j6(beste), rf"größte.*J\({beste}\)")


@blatt("6c")
def _():
    blatt.enthaelt("6c", r"$0 \leq x \leq 2$")
    lo, hi, g = _f6()[0]
    assert (lo, hi) == (0, 2)
    return sp.integrate(g.subs(x, t), (t, 0, x))


def _r7():
    blatt.enthaelt("7", r"$0 \leq t \leq 8$", r"$20\,\mathrm{m}^3$", "Kubikmetern pro Stunde", "acht Stunden")
    r7 = blatt.gegeben("7", "r")
    assert identisch(r7, K["7_r"].subs(x, t))
    return r7


def _menge7(zeit):
    return 20 + integral(_r7(), 0, zeit, t)


@blatt("7a")
def _():
    r7 = _r7()
    ((art, p),) = extrema(r7, t, 0, 8)
    (ende,) = nullstellen(r7, t, 0, 8)
    assert art == "H" and p[1] > max(r7.subs(t, 0), r7.subs(t, 8)) and wert(r7, 1, t) > 0 > wert(r7, 7, t)
    return [Als(p[0], danach="am stärksten"), maximum(ende)]


@blatt("7b")
def _():
    blatt.enthaelt("7b", "von $t = 2$ bis $t = 6$", "nimmt die Wassermenge im Speicher ab")
    assert _menge7(6) > _menge7(4) > _menge7(2)  # es nimmt nur die Rate ab
    return Aussage(False)


@blatt("7c")
def _():
    blatt.enthaelt("7c", "eine Dezimale")
    (ende,) = nullstellen(_r7(), t, 0, 8)
    assert _menge7(ende) > max(20, _menge7(8))
    kubikmeter = r"m\}\^3(?!.*m\}\^[^3])"
    return [Als(_menge7(ende), rf"größte.*{kubikmeter}"), Als(_menge7(8), rf"Ende.*{kubikmeter}"),
            Als(Gerundet(_menge7(8), 1), rf"Ende.*approx.*{kubikmeter}")]


def _satz8():
    blatt.enthaelt("8", "Stellen $-1$ und $1$", "A (gepunktet), B (durchgezogen) und C (gestrichelt)")
    graphen = {s: K[f"8_{s}"] for s in "ABC"}
    assert all(identisch(graphen[s].subs(x, -x), graphen[s]) for s in "AB") and identisch(graphen["C"].subs(x, -x), -graphen["C"])
    assert nullstellen(graphen["A"]) == [-1, 1]
    zu = zuordnen(graphen, ("f", "f'", "f''"))
    return zu, {f: graphen[s] for s, f in zu.items()}


@blatt("8a")
def _():
    assert zuordnung(wortlaut(NAME, "8a")) == _satz8()[0]
    return Begruendung()


@blatt("8b")
def _():
    return [p[0] for p in wendepunkte(_satz8()[1]["f"])]


@blatt("8c")
def _():
    blatt.enthaelt("8c", r"$\int_{-3}^{3} f'(x)\,\mathrm{d}x = 0$")
    f = _satz8()[1]
    assert wert(f["f"], 3) - wert(f["f"], -3) == 0 == integral(f["f'"], -3, 3)
    return Begruendung()


@blatt("9a")
def _():
    blatt.enthaelt("9a", "vierten Grades", "lokales Maximum", "Wendestelle")
    # f'' ist quadratisch mit Nullstelle x_0, also f'' = a (x - x_0)(x - s) mit a != 0. Für s = x_0 hätte f' dort
    # kein Maximum (kein Vorzeichenwechsel von f''), also s != x_0 und f'''(x_0) = a (x_0 - s) != 0: Wendestelle.
    x0, s_ = sym("x0"), sym("s")
    zweite = a * (x - x0) * (x - s_)
    assert sp.expand(zweite.diff(x).subs(x, x0) - a * (x0 - s_)) == 0
    doppelt = zweite.subs(s_, x0)
    assert sp.expand(doppelt - a * (x - x0)**2) == 0  # wechselt das Vorzeichen nie
    return Aussage(True)


@blatt("9b")
def _():
    blatt.enthaelt("9b", "$f'(x) > 0$", "genau eine Nullstelle")
    f = exp(x)
    assert f.diff(x).is_positive and not nullstellen(f)
    return Aussage(False)


@blatt("9c")
def _():
    blatt.enthaelt("9c", "jeder Stammfunktion", "oberhalb der $x$-Achse")
    f, stamm = exp(x), exp(x) - 1
    assert f.is_positive and identisch(stamm.diff(x), f) and wert(stamm, -1) < 0
    return Aussage(False)


def _f10():
    blatt.enthaelt("10", "Nullstellen $0$ und $2$", "Inhalt $4$", "dritten Grades")
    f1 = K["10_f'"]
    assert nullstellen(f1) == [0, 2] and sp.degree(f1, x) == 2 and flaeche(f1, 0, 2) == 4
    return sp.integrate(f1, (x, 0, x)) + c


@blatt("10a")
def _():
    blatt.enthaelt("10a", "$f(2) = f(0) - 4$")
    f = _f10()
    assert wert(f, 2) - wert(f, 0) == -4
    return Begruendung()


@blatt("10b")
def _():
    blatt.enthaelt("10b", "$f(0)$", "genau drei Nullstellen")
    f = _f10()
    lo, hi = sorted(sp.solve(p, c)[0] for p in (wert(f, 0), wert(f, 2)))
    anzahl = lambda w: len(set(sp.Poly(f.subs(c, w), x).real_roots()))
    assert [anzahl(w) for w in (lo - 1, lo, (lo + hi) / 2, hi, hi + 1)] == [1, 2, 3, 2, 1]
    return offen(lo, hi)
