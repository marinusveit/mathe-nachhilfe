"""Rechnungen zu pruefungen/probe/probepruefung_2.md, allein aus dem Aufgabentext."""
import blatt as bl
from rechnen import *

blatt = Blatt("probepruefung_2")

FA1, FA2, FB = (blatt.gegeben(nr, "f") for nr in ("A1", "A2", "B1"))
FA = blatt.gegeben("A4", "f_a")
STAMM = blatt.gegeben("B1d", "F")
P = blatt.gegeben("B1", "p")
G = 2 * sqrt(2)


def rechte_seite(stelle, links, var="x", bekannt=None):
    """Rechte Seite der Formel `links = ...` aus dem Aufgabentext, auch für f'(x) = ..."""
    (formel,) = [f for f in bl.formeln(blatt.text(stelle)) if f.startswith(links + " = ")]
    blatt.enthaelt(stelle, f"${formel}$")
    return term(formel.split(" = ", 1)[1], var, bekannt)


def nenner_nullstellen():
    # nicht FA1 selbst: SymPy könnte beim Lesen schon kürzen
    blatt.enthaelt("A1", r"\dfrac{x^2 - 4}{x^2 - 2x}")
    return nullstellen(sp.fraction(FA1)[1])


@blatt("A1a")
def _():
    luecken = nenner_nullstellen()
    assert len(luecken) == 2
    assert identisch(FA1, blatt.gegeben("A1a", "f"))
    return reell_ohne(*luecken)


@blatt("A1b")
def _():
    blatt.enthaelt("A1b", "Stelle $2$")
    grenzen = {s: (grenzwert(FA1, s, seite="-"), grenzwert(FA1, s)) for s in nenner_nullstellen()}
    assert grenzen[2][0] == grenzen[2][1] and grenzen[2][0].is_finite
    senkrecht = [s for s, g in grenzen.items() if oo in map(abs, g)]
    waagrecht = {grenzwert(FA1, oo), grenzwert(FA1, -oo)}
    assert len(senkrecht) == 1 and len(waagrecht) == 1
    return [Als(senkrecht[0], r"x\s*="), Als(waagrecht.pop(), r"y\s*="), Grenzfall("2", grenzen[2][0])]


@blatt("A2a")
def _():
    blatt.enthaelt("A2", r"$x \in [0;2\pi]$")
    stellen = nullstellen(FA2, x, 0, 2 * pi)
    assert len(stellen) == 2
    return stellen


@blatt("A2b")
def _():
    blatt.enthaelt("A2b", r"\int_0^{\pi} f(x)\,\mathrm{d}x")
    return integral(FA2, 0, pi)


def _tangenten():
    blatt.enthaelt("A3", "$f(1) = 3$", r"$f'(1) = \frac{1}{2}$", "Umkehrfunktion")
    stelle, funktionswert, steigung = 1, 3, R(1, 2)
    tf = steigung * (x - stelle) + funktionswert
    # Umkehrfunktion: Achsen vertauscht, aus g(f(x)) = x folgt g'(f(x)) * f'(x) = 1
    tg = (x - funktionswert) / steigung + stelle
    return tf, tg


@blatt("A3a")
def _():
    blatt.enthaelt("A3a", "$g(3)$", r"$(3 \mid g(3))$")
    _, tg = _tangenten()
    return [Als(tg.subs(x, 3), r"g\(3\)"), Als(tg.diff(x), r"Steigung|g'\(3\)")]


@blatt("A3b")
def _():
    blatt.enthaelt("A3b", r"$(1 \mid 3)$", r"$(3 \mid g(3))$", "$y = x$")
    tf, tg = _tangenten()
    (stelle,) = nullstellen(tf - tg)
    assert tf.subs(x, stelle) == stelle
    return (stelle, tf.subs(x, stelle))


def _extrempunkte():
    blatt.enthaelt("A4", "$a > 0$")
    stellen = sp.solve(FA.diff(x), x)
    punkte = [(s, sp.expand(FA.subs(x, s))) for s in stellen]
    for w in (R(1, 2), 1, 3):
        assert {p[0].subs(a, w): art for p in punkte for art, q_ in extrema(FA.subs(a, w)) if q_[0] == p[0].subs(a, w)} == {-w: "H", w: "T"}
    assert len(punkte) == 2
    return punkte


@blatt("A4a")
def _():
    blatt.enthaelt("A4a", r"$T_a(a \mid -2a^3)$")
    (vorgabe,) = werte(r"T_a(a \mid -2a^3)")
    (tiefster,) = [p for p in _extrempunkte() if p[0] == a]
    assert gleich(vorgabe, tiefster)
    return tief(tiefster)


@blatt("A4b")
def _():
    blatt.enthaelt("A4b", "Steigung $-8$")
    p, q_ = _extrempunkte()
    lsg = [w for w in nullstellen(sp.cancel((p[1] - q_[1]) / (p[0] - q_[0])) + 8, a) if w > 0]
    assert len(lsg) == 1
    return lsg


@blatt("B1a")
def _():
    (radikand,) = [p.base for p in FB.atoms(sp.Pow) if p.exp == R(1, 2)]
    m_ = sp.solve_univariate_inequality(radikand >= 0, x, relational=False)
    assert (m_.start, m_.end) == (-G, G)
    assert identisch(FB.subs(x, -x), -FB)
    return [intervall(m_.start, m_.end, not m_.left_open, not m_.right_open), nullstellen(FB, x, m_.start, m_.end)]


@blatt("B1b")
def _():
    blatt.enthaelt("B1b", r"$-2\sqrt{2} < x < 2\sqrt{2}$", "beiden Punkte")
    vorgabe = rechte_seite("B1b", "f'(x)")
    assert all(abs(sp.N((FB.diff(x) - vorgabe).subs(x, w))) < 1e-12 for w in (-2.8, -2, -0.3, 1, 2.5))
    assert sp.simplify(FB.diff(x) - vorgabe) == 0
    waagrecht = nullstellen(vorgabe, x, -R(28, 10), R(28, 10))
    (h1,), (t1,) = (p(FB, x, -R(28, 10), R(28, 10)) for p in (hochpunkte, tiefpunkte))
    assert waagrecht == sorted([h1[0], t1[0]])
    return [hoch(h1), tief(t1)]


@blatt("B1c")
def _():
    blatt.enthaelt("B1c", r"$x \to 2\sqrt{2}$")
    return Grenzfall(r"2\sqrt{2}", grenzwert(FB.diff(x), G, seite="-"), 1)


def _erster_quadrant():
    links, rechts = [s for s in nullstellen(FB, x, -G, G) if s >= 0]
    assert FB.subs(x, 1) > 0
    return links, rechts


@blatt("B1d")
def _():
    blatt.enthaelt("B1d", r"$-2\sqrt{2} < x < 2\sqrt{2}$", "im ersten Quadranten")
    assert sp.simplify(STAMM.diff(x) - FB) == 0
    links, rechts = _erster_quadrant()
    inhalt = integral(FB, links, rechts)
    assert gleich(inhalt, STAMM.subs(x, rechts) - STAMM.subs(x, links))
    return inhalt


@blatt("B1e")
def _():
    blatt.enthaelt("B1e", "um die $x$-Achse", "eine Dezimale")
    return Gerundet(pi * integral(sp.expand(FB**2), *_erster_quadrant()), 1)


@blatt("B1f")
def _():
    # Randwerte sind 0, also begrenzen Hoch- und Tiefpunkt die Wertemenge von f
    (h1,), (t1,) = (p(FB, x, -R(28, 10), R(28, 10)) for p in (hochpunkte, tiefpunkte))
    assert t1[1] < FB.subs(x, G) == FB.subs(x, -G) == 0 < h1[1]
    schar = rechte_seite("B1f", "h(x)", bekannt={"f": (x, FB)})
    bild = lambda y: -y / 2 + 3
    assert sp.simplify(schar - bild(FB.subs(x, x - 1))) == 0
    unten, oben = sorted([bild(h1[1]), bild(t1[1])])
    gipfel = (t1[0] + 1, oben)
    assert wert(schar, gipfel[0]) == oben
    probe = [float(schar.subs(x, 1 + G * R(i, 50))) for i in range(-50, 51)]
    assert float(unten) - 1e-9 <= min(probe) and max(probe) <= float(oben) + 1e-9
    return [Als(abgeschlossen(t1[1], h1[1]), "W_f"), Als(abgeschlossen(unten, oben), "W_h"), maximum(gipfel)]


@blatt("B1g")
def _():
    blatt.enthaelt("B1", r"$t \geq 0$", "Zeit in Stunden", "Wasserstand in Metern")
    (schwingung,) = P.atoms(sp.sin)
    periode = 2 * pi / schwingung.args[0].coeff(t)
    assert sp.simplify(P.subs(t, t + periode) - P) == 0
    (h1,), (t1,) = (p(P, t, 0, periode) for p in (hochpunkte, tiefpunkte))
    return [Als(periode, danach="^ Stunden"), maximum(h1[1], "^ Meter"), minimum(t1[1], "^ Meter")]


@blatt("B1h")
def _():
    blatt.enthaelt("B1h", "ersten sechs Stunden", "zwei Dezimalen")
    return Als(Gerundet(integral(P, 0, 6, t) / 6, 2), danach="^ Meter")


@blatt("B1i")
def _():
    blatt.enthaelt("B1i", "höchste Wasserstand $6$ Meter", "niedrigste $2$ Meter", "Höchstständen vergehen $10$ Stunden")
    mitte, ausschlag, faktor = sp.symbols("m a w", positive=True)
    lsg = sp.solve([mitte + ausschlag - 6, mitte - ausschlag - 2, faktor * 10 - 2 * pi], [mitte, ausschlag, faktor], dict=True)[0]
    pegel = lsg[ausschlag] * sin(lsg[faktor] * t) + lsg[mitte]
    hoechst = [p for p in hochpunkte(pegel, t, 0, 25)]
    assert [p[1] for p in hoechst] == [6, 6, 6] and hoechst[1][0] - hoechst[0][0] == 10
    return pegel  # offene Aufgabe: das Blatt nennt die Sinusform ohne Verschiebung als Beispiel
