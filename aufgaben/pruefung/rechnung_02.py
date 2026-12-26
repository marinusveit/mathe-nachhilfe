"""Rechnungen zu aufgaben/02_tangente_normale.md, allein aus dem Aufgabentext."""
from ablesen import *
from rechnen import *

blatt = Blatt("02_tangente_normale")

F2, F3, F4, F5, F6, F8, F9, F10 = (blatt.gegeben(nr, "f") for nr in ("2", "3", "4", "5", "6", "8", "9", "10"))
G8 = blatt.gegeben("8", "g")
H7 = blatt.gegeben("7", "h")
TANGENTE, NORMALE = "[Tt]angente", "[Nn]ormale"


def radikand(f):
    (w,) = [p.base for p in f.atoms(sp.Pow) if p.exp == R(1, 2)]
    return w


@blatt("1a")
def _():
    f = blatt.gegeben("1a", "f")
    blatt.enthaelt("1a", r"$x \neq 0$", "$x_0 = 2$")
    assert sp.singularities(f, x) == {0}
    return tangente(f, 2)


@blatt("1b")
def _():
    g = blatt.gegeben("1b", "g")
    blatt.enthaelt("1b", r"$x \geq -\dfrac{1}{2}$", "$x_0 = 4$")
    assert sp.solveset(radikand(g) >= 0, x, S.Reals) == sp.Interval(R(-1, 2), oo)
    return tangente(g, 4)


def _geraden2():
    blatt.enthaelt("2", r"$P(2 \mid 0)$", r"$]1;\infty[$")
    (log,) = F2.atoms(sp.log)
    assert sp.solveset(log.args[0] > 0, x, S.Reals) == sp.Interval.open(1, oo) and wert(F2, 2) == 0
    return tangente(F2, 2), normale(F2, 2)


@blatt("2a")
def _():
    tan, nor = _geraden2()
    assert tan.diff(x) * nor.diff(x) == -1
    return [Als(tan, TANGENTE, NORMALE), Als(nor, NORMALE, TANGENTE)]


@blatt("2b")
def _():
    tan, nor = _geraden2()
    (spitze,) = sp.solve(tan - nor, x)
    grundseite = abs(tan.subs(x, 0) - nor.subs(x, 0))
    return grundseite * abs(spitze) / 2


@blatt("3a")
def _():
    blatt.enthaelt("3a", "Steigung $4$")
    geraden = [tangente(F3, s) for s in nullstellen(F3.diff(x) - 4)]
    assert len(geraden) == 2 and all(g.diff(x) == 4 for g in geraden)
    return geraden


@blatt("3b")
def _():
    blatt.enthaelt("3b", "Steigung $-9$")
    assert not nullstellen(F3.diff(x) + 9)
    ((_, scheitel),) = extrema(F3.diff(x))
    assert scheitel[1] > -9
    return Begruendung()


@blatt("4a")
def _():
    blatt.enthaelt("4a", r"$P(2 \mid 4)$", "parallel zur $x$-Achse")
    assert wert(F4, 2) == 4 and wert(F4.diff(x), 2) == 0
    return Als(tangente(F4, 2), r"y\s*=")


@blatt("4b")
def _():
    blatt.enthaelt("4b", r"$-\frac{1}{f'(2)}$")
    assert wert(F4.diff(x), 2) == 0  # Division durch null, die Normale ist senkrecht
    return Als(S(2), r"x\s*=")


@blatt("5a")
def _():
    blatt.enthaelt("5", r"$P(2 \mid -1)$")
    assert wert(F5, 2) != -1
    return Begruendung()


@blatt("5b")
def _():
    stellen = nullstellen(tangente(F5, a).subs(x, 2) + 1, a)
    assert len(stellen) == 2
    return [(s, wert(F5, s)) for s in stellen] + [tangente(F5, s) for s in stellen]


@blatt("6a")
def _():
    blatt.enthaelt("6a", r"$y = \frac{1}{2} \cdot \mathrm{e}^{\frac{1}{2}a} \cdot (x - a + 2)$")
    vorgabe = term(r"\frac{1}{2} \cdot \mathrm{e}^{\frac{1}{2}a} \cdot (x - a + 2)")
    assert identisch(tangente(F6, a), vorgabe)
    return Begruendung()


@blatt("6b")
def _():
    (stelle,) = nullstellen(sp.simplify(tangente(F6, a).subs(x, 0) * exp(-a / 2)), a)
    return tangente(F6, stelle)


@blatt("6c")
def _():
    blatt.enthaelt("6c", "um $2$ unterscheiden")
    (schnitt,) = sp.solve(tangente(F6, a), x)
    assert sp.simplify(a - schnitt) == 2
    return Begruendung()


@blatt("7a")
def _():
    blatt.enthaelt("7", r"$0 \leq x \leq 30$", "beides in Metern")
    blatt.enthaelt("7a", "$x = 20$", "eine Dezimale")
    return Gerundet(sp.atan(abs(wert(H7.diff(x), 20))) * 180 / pi, 1)


@blatt("7b")
def _():
    blatt.enthaelt("7b", r"$B(10 \mid h(10))$", "ohne Knick")
    rampe = tangente(H7, 10)
    (ende,) = sp.solve(rampe, x)
    assert 10 < ende <= 30
    return [rampe, ende]


@blatt("7c")
def _():
    blatt.enthaelt("7c", "$x = 10$", "$x = 20$", "Erde abgetragen")
    zweite = H7.diff(x, 2)
    assert nullstellen(zweite, x, 0, 30) == [10] and wert(zweite, 15) > 0  # ab der Wendestelle linksgekrümmt
    rampe = tangente(H7, 10)
    assert all((H7 - rampe).subs(x, 10 + R(i, 4)).evalf() > 0 for i in range(1, 41))
    assert "linksgekrümmt und verläuft oberhalb seiner Tangente" in wortlaut("02_tangente_normale", "7c")
    return Begruendung()


@blatt("7d")
def _():
    blatt.enthaelt("7d", r"$2\,\mathrm{m}$", "senkrecht zum Hang", "zwei Dezimalen")
    s = wert(H7.diff(x), 10)
    laenge = sqrt(1 + s**2)
    ende = (10 - 2 * s / laenge, wert(H7, 10) + 2 / laenge)
    assert abs(float((ende[0] - 10)**2 + (ende[1] - wert(H7, 10))**2) - 4) < 1e-12
    assert sp.simplify((ende[0] - 10) + s * (ende[1] - wert(H7, 10))) == 0 and ende[1] > wert(H7, 10)
    return (Gerundet(ende[0], 2), Gerundet(ende[1], 2))


@blatt("8a")
def _():
    blatt.enthaelt("8a", "Stelle $1$", "berühren")
    assert wert(F8 - G8, 1) == 0 == wert((F8 - G8).diff(x), 1)
    assert tangente(F8, 1) == tangente(G8, 1)
    return tangente(F8, 1)


@blatt("8b")
def _():
    (stelle,) = [s for s in nullstellen(F8 - G8) if s != 1]
    assert wert(F8.diff(x), stelle) != wert(G8.diff(x), stelle)
    assert "nicht" in wortlaut("02_tangente_normale", "8b") or "kein" in wortlaut("02_tangente_normale", "8b")
    return (stelle, wert(F8, stelle))


def _schnitt9():
    (xs,) = sp.solve(tangente(F9, u) - tangente(F9, v), x)
    return sp.factor(xs), sp.factor(tangente(F9, u).subs(x, xs))


@blatt("9a")
def _():
    vorgabe = aus_text(blatt, "9a", r"\frac{u + v}{2}")
    assert identisch(_schnitt9()[0], vorgabe)
    return Begruendung()


@blatt("9b")
def _():
    blatt.enthaelt("9b", "senkrecht aufeinander", "$y = -1$")
    (partner,) = sp.solve(wert(F9.diff(x), u) * wert(F9.diff(x), v) + 1, v)
    assert sp.simplify(_schnitt9()[1].subs(v, partner)) == -1
    return Begruendung()


def _c10():
    (lsg,) = sp.solve(tangente(F10, a).subs(x, 0) - c, c)
    return lsg


@blatt("10a")
def _():
    blatt.enthaelt("10", r"$P_c(0 \mid c)$")
    blatt.enthaelt("10a", "$c = -2a^3 + 3a^2$")
    assert identisch(_c10(), term("-2a^3 + 3a^2"))
    return Begruendung()


@blatt("10b")
def _():
    blatt.enthaelt("10b", "genau drei verschiedene Tangenten")
    f = _c10()
    (h1,), (t1,) = hochpunkte(f, a), tiefpunkte(f, a)
    lo, hi = t1[1], h1[1]
    anzahl = lambda w: len(sp.Poly(f - w, a).real_roots(multiple=False))
    assert [anzahl(w) for w in (lo - 1, lo, (lo + hi) / 2, hi, hi + 1)] == [1, 2, 3, 2, 1]
    # gleiche Steigung haben nur Stellen 1 - h und 1 + h, und die gehören zu verschiedenen Werten von c
    assert identisch(F10.diff(x).subs(x, 1 + h), F10.diff(x).subs(x, 1 - h))
    assert sp.solveset(sp.expand(f.subs(a, 1 + h) - f.subs(a, 1 - h)), h, S.Reals) == {0}
    return offen(lo, hi)


@blatt("11a")
def _():
    blatt.enthaelt("11a", "dritten Grades", "stets nur den Berührpunkt")
    f = x**3
    gemeinsam = nullstellen(f - tangente(f, 1))
    assert len(gemeinsam) == 2  # ein Gegenbeispiel widerlegt
    return Aussage(False)


@blatt("11b")
def _():
    blatt.enthaelt("11b", "Keine Normale", "parallel zur $x$-Achse")
    s = sp.Symbol("s", real=True, nonzero=True)  # Tangentensteigung; bei s = 0 ist die Normale senkrecht
    assert (-1 / s).is_nonzero
    return Aussage(True)
