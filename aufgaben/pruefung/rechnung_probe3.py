"""Rechnungen zu pruefungen/probe/probepruefung_3.md, allein aus dem Aufgabentext."""
import blatt as bl
from rechnen import *

blatt = Blatt("probepruefung_3")

FA2, FA4, FB = (blatt.gegeben(nr, "f") for nr in ("A2", "A4", "B1"))
J = blatt.gegeben("A3", "J")
W = blatt.gegeben("B1", "w")


def _ableitung_a1():
    """Term des abgebildeten Graphen, aus dem Zeichenskript gelesen und mit dem Text verglichen."""
    blatt.enthaelt("A1", "Graphen der Ableitungsfunktion $f'$", "dritten Grades", "Nullstellen $-1$ und $3$", "probe3_a1.png")
    quelle = (bl.WURZEL / "aufgaben/assets/bilder_probe.py").read_text(encoding="utf-8")
    abschnitt = quelle[:quelle.index('"probe3_a1"')]
    (gezeichnet,) = re.findall(r"^\s+y = ([-+*/(). \dx]+)$", abschnitt, re.M)
    abl = sp.nsimplify(sp.sympify(gezeichnet, locals={"x": x}))
    assert sp.degree(abl, x) == 2 and nullstellen(abl) == [-1, 3]
    return abl


@blatt("A1a")
def _():
    f = integral(_ableitung_a1().subs(x, t), 0, x, t)
    (h1,), (t1,) = hochpunkte(f), tiefpunkte(f)
    return [maximum(h1[0]), minimum(t1[0])]


@blatt("A1b")
def _():
    blatt.enthaelt("A1b", "$f(0) > f(2)$")
    abl = _ableitung_a1()
    f = integral(abl.subs(x, t), 0, x, t)
    ((stelle, _),) = wendepunkte(f)
    assert not vorzeichenwechsel(abl, x, 0.0, 2.0) and abl.subs(x, 1) < 0 and f.subs(x, 0) > f.subs(x, 2)
    return wende(stelle)


@blatt("A2a")
def _():
    abl = blatt.gegeben("A2a", "F").diff(x)
    assert identisch(abl, FA2)
    return Als(abl, "F'")


@blatt("A2b")
def _():
    blatt.enthaelt("A2b", "im ersten Quadranten")
    (rechts,) = nullstellen(FA2)
    assert rechts > 0 and FA2.subs(x, 0) > 0
    return flaeche(FA2, 0, rechts)


@blatt("A3a")
def _():
    stelle = J.limits[0][1]
    j = J.doit()
    assert j.subs(x, stelle) == 0 and stelle in [p[0] for _, p in extrema(j)]
    return stelle


@blatt("A3b")
def _():
    blatt.enthaelt("A3b", "weitere Nullstelle")
    weitere = [s for s in nullstellen(sp.expand(J.doit())) if s != J.limits[0][1]]
    assert len(weitere) == 1
    return weitere


def _sekante():
    blatt.enthaelt("A4", r"P(u \mid u^2)", r"Q(v \mid v^2)", r"$u \neq v$")
    (p,), (q_,) = werte(r"P(u \mid u^2)"), werte(r"Q(v \mid v^2)")
    assert all(gleich(FA4.subs(x, w[0]), w[1]) for w in (p, q_))
    return sp.cancel((q_[1] - p[1]) / (q_[0] - p[0]))


@blatt("A4a")
def _():
    blatt.enthaelt("A4a", "Steigung $u + v$")
    assert identisch(_sekante(), term("u + v"))
    return _sekante()


@blatt("A4b")
def _():
    blatt.enthaelt("A4b", r"$\frac{u + v}{2}$")
    steigung = FA4.diff(x).subs(x, term(r"\frac{u + v}{2}"))
    assert identisch(steigung, _sekante())
    return Als(steigung, "Tangentensteigung")


@blatt("A4c")
def _():
    blatt.enthaelt("A4c", r"$(1 \mid 1)$", "weiteren Punkt", "positiv")
    assert FA4.subs(x, 1) == 1
    # zweite Schnittstelle der Geraden mit Steigung m durch (1|1), sie muss positiv und von 1 verschieden sein
    schnitte = sp.solve(FA4 - (m * (x - 1) + 1), x)
    (zweite,) = [s for s in schnitte if s.has(m)]
    menge = sp.solveset(zweite > 0, m, S.Reals) - sp.solveset(sp.Eq(zweite, 1), m, S.Reals)
    assert isinstance(menge, sp.Union) and all(i.left_open and i.right_open for i in menge.args)
    links, rechts = sorted(menge.args, key=lambda i: i.start)
    return offen(links.start, links.end) | offen(rechts.start, rechts.end)


KLEIN = R(1, 1000)


@blatt("B1a")
def _():
    (argument,) = [g.args[0] for g in FB.atoms(sp.log)]
    m_ = sp.solve_univariate_inequality(argument > 0, x, relational=False)
    return [intervall(m_.start, m_.end, not m_.left_open, not m_.right_open), nullstellen(FB, x, KLEIN, 50)]


@blatt("B1b")
def _():
    blatt.enthaelt("B1b", r"$x \cdot \ln(x) \to 0$", r"$x \to 0$")
    assert grenzwert(x * ln(x), 0) == 0
    return [Grenzfall("0", grenzwert(FB, 0)), Grenzfall(r"\infty", grenzwert(FB, oo))]


@blatt("B1c")
def _():
    ((art, punkt),) = extrema(FB, x, KLEIN, 50)
    assert art == "H"
    return hoch(punkt)


def _tangente():
    (stelle,) = nullstellen(FB, x, KLEIN, 50)
    return stelle, tangente(FB, stelle)


@blatt("B1d")
def _():
    zweite = sp.simplify(FB.diff(x, 2))
    menge = sp.solveset(zweite < 0, x, sp.Interval.open(0, oo))
    assert menge == sp.Interval.open(0, oo)
    return [rechtsgekruemmt(offen(menge.start, menge.end)), _tangente()[1]]


@blatt("B1e")
def _():
    blatt.enthaelt("B1e", r"$0 < x \leq 9$")
    zeichnung = (bl.WURZEL / "aufgaben/assets/bilder_probe.py").read_text(encoding="utf-8")
    assert "x * (2 - np.log(x))" in zeichnung and "np.exp(2) - x" in zeichnung
    assert identisch(x * (2 - ln(x)), FB) and identisch(E**2 - x, _tangente()[1])
    return Begruendung()


@blatt("B1f")
def _():
    blatt.enthaelt("B1f", r"$F(x) \to 0$ für $x \to 0$", "$x > 0$", "gleichem Flächeninhalt")
    stamm = blatt.gegeben("B1f", "F")
    assert sp.simplify(sp.expand(stamm.diff(x) - FB)) == 0 and grenzwert(stamm, 0) == 0
    stelle, gerade = _tangente()
    dreieck = stelle * gerade.subs(x, 0) / 2
    unter = sp.simplify(stamm.subs(x, stelle) - grenzwert(stamm, 0))
    assert abs(float(unter) - float(mpmath.quad(sp.lambdify(x, FB, "mpmath"), [0, 1, float(stelle)]))) < 1e-6
    # der Graph verläuft im Dreieck: über der x-Achse und unter der Tangente
    assert all(0 < float(FB.subs(x, stelle * R(i, 40))) < float(gerade.subs(x, stelle * R(i, 40))) for i in range(1, 40))
    assert sp.simplify(dreieck - 2 * unter) == 0
    return [Als(dreieck, "Dreieck"), Als(unter, "Restfläche")]


@blatt("B1g")
def _():
    blatt.enthaelt("B1", r"$t \geq 0$", "Zeit in Minuten", "Grad Celsius")
    return [Als(W.subs(t, 0), "Anfang|Beginn", danach="^ Grad Celsius"), Als(grenzwert(W, oo, t), "Werkhalle", danach="^ Grad Celsius")]


@blatt("B1h")
def _():
    blatt.enthaelt("B1h", "Runden Sie auf ganze Minuten", "auf $50$ Grad")
    (zeit,) = nullstellen(W - 50, t, 0, 60)
    return Als(Gerundet(zeit, 0), danach="^ Minuten")


@blatt("B1i")
def _():
    blatt.enthaelt("B1i", "ersten zehn Minuten", "eine Dezimale")
    return Als(Gerundet(integral(W, 0, 10, t) / 10, 1), danach="^ Grad Celsius")


@blatt("B1j")
def _():
    (formel,) = [f for f in bl.formeln(blatt.text("B1j")) if f.startswith("w'(t) = ")]
    blatt.enthaelt("B1j", f"${formel}$")
    assert identisch(W.diff(t), term(formel.split(" = ", 1)[1], "t", {"w": (t, W)}))
    assert W.diff(t).subs(t, 0) < 0 and grenzwert(W.diff(t), oo, t) == 0
    return Begruendung()
