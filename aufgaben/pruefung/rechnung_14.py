"""Rechnungen zu aufgaben/14_rotationsvolumen.md, allein aus dem Aufgabentext."""
from rechnen import *

blatt = Blatt("14_rotationsvolumen")

F3, F4, F5, F6, F7, F9 = (blatt.gegeben(nr, "f") for nr in "345679")
F8 = blatt.gegeben("8", "f_a")
y, w = sym("y"), sp.Symbol("w", positive=True)


def rotation(f, unten, oben, var=x):
    """Volumen bei Rotation um die Achse der Variablen."""
    return sp.simplify(pi * integral(sp.expand(f**2), unten, oben, var))


@blatt("1a")
def _():
    blatt.enthaelt("1a", "$x \\in [0;4]$", "um die $x$-Achse")
    return rotation(blatt.gegeben("1a", "f"), 0, 4)


@blatt("1b")
def _():
    blatt.enthaelt("1b", "$x \\in [0;4]$", "um die $x$-Achse")
    return rotation(blatt.gegeben("1b", "g"), 0, 4)


@blatt("1c")
def _():
    f = blatt.gegeben("1b", "g")
    (spitze,) = nullstellen(f, x, 0, 4)
    assert 0 < spitze < 4 and f.diff(x, 2) == 0  # zwei Kegel mit gemeinsamer Spitze
    kegel = pi / 3 * (wert(f, 0)**2 * spitze + wert(f, 4)**2 * (4 - spitze))
    assert sp.simplify(kegel - rotation(f, 0, 4)) == 0
    return Begruendung()


@blatt("2a")
def _():
    blatt.enthaelt("2a", r"$[0;\ln(5)]$")
    return rotation(blatt.gegeben("2a", "f"), 0, ln(5))


@blatt("2b")
def _():
    blatt.enthaelt("2b", "$[1;3]$")
    return rotation(blatt.gegeben("2b", "g"), 1, 3)


def _umkehr3():
    blatt.enthaelt("3", "$x \\in [1;2]$", "$y = f(x)$")
    (nach_x,) = sp.solve(F3**2 - y**2, x)  # für y >= 0 gleichwertig zu y = f(x)
    assert wert(F3, 1) < wert(F3, 2) and nullstellen(F3.diff(x)**-1) == [1]
    return nach_x, (wert(F3, 1), wert(F3, 2))


@blatt("3a")
def _():
    nach_x, (unten, oben) = _umkehr3()
    return [nach_x, abgeschlossen(unten, oben)]


@blatt("3b")
def _():
    blatt.enthaelt("3b", "beiden Koordinatenachsen", "$y = 1$", "um die $y$-Achse")
    nach_x, (unten, oben) = _umkehr3()
    assert (unten, oben) == (0, 1)
    return rotation(nach_x, 0, 1, y)


@blatt("4a")
def _():
    blatt.enthaelt("4", "$y = 3$")
    return nullstellen(F4 - 3)


@blatt("4b")
def _():
    links, rechts = nullstellen(F4 - 3)
    assert wert(F4, 0) > 3
    return rotation(F4, links, rechts) - rotation(S(3), links, rechts)


@blatt("5a")
def _():
    blatt.enthaelt("5", r"$20\,\mathrm{cm}$ hohen", "$x \\in [0;20]$")
    ((art, p),) = extrema(F5, x, 0, 20)
    assert art == "T" and 0 < p[1] < min(wert(F5, 0), wert(F5, 20))
    return [Als(p[0]), Als(2 * p[1])]


@blatt("5b")
def _():
    blatt.enthaelt("5b", "ganze Kubikzentimeter")
    return Gerundet(rotation(F5, 0, 20), 0)


@blatt("5c")
def _():
    blatt.enthaelt("5c", r"$10\,\mathrm{cm}$ hoch", "halb voll")
    assert identisch(F5.subs(x, 20 - x), F5)
    assert sp.simplify(2 * rotation(F5, 0, 10) - rotation(F5, 0, 20)) == 0
    return Begruendung()


@blatt("5d")
def _():
    blatt.enthaelt("5d", r"$0{,}4\,\mathrm{cm}$ größer", r"$0 \leq x \leq 20$", "ganze Kubikzentimeter")
    return Gerundet(rotation(F5 + R(4, 10), 0, 20) - rotation(F5, 0, 20), 0)


def _schale(hoehe):
    """Volumen bis zur Füllhöhe über x^2 als Funktion von y."""
    blatt.enthaelt("6", "$x \\in [0;8]$", r"$1\,\mathrm{cm}$", "um die $y$-Achse")
    q_ = sp.Symbol("q_")
    (quadrat,) = sp.solve((F6 - y).subs(x**2, q_), q_)
    return pi * sp.integrate(quadrat, (y, 0, hoehe))


@blatt("6a")
def _():
    blatt.enthaelt("6a", r"$0 \leq h \leq 8$")
    assert wert(F6, 0) == 0 and wert(F6, 8) == 8
    assert identisch(_schale(h), blatt.gegeben("6a", "V"))
    return Begruendung()


@blatt("6b")
def _():
    blatt.enthaelt("6b", "ein halber Liter", "eine Dezimale")
    (hoehe,) = sp.solve(_schale(w) - R(1000, 2), w)
    assert hoehe < 8
    return Gerundet(hoehe, 1)


@blatt("6c")
def _():
    blatt.enthaelt("6c", "bis zur halben Höhe", "die Hälfte")
    return Aussage(_schale(S(4)) == _schale(S(8)) / 2)


@blatt("7a")
def _():
    blatt.enthaelt("7", r"$x = \mathrm{e}$", "$x > 0$")
    H, quadrat = blatt.gegeben("7a", "H"), blatt.gegeben("7a", "h")
    assert sp.simplify(H.diff(x) - quadrat) == 0 and identisch(quadrat, F7**2)
    assert wert(F7, 1) == 0 and wert(F7, E) == 1  # Nullstelle 1 ist die linke Grenze
    volumen = pi * (wert(H, E) - wert(H, 1))
    assert abs(sp.N(volumen) - pi.n() * mpmath.quad(lambda p: mpmath.log(p)**2, [1, mpmath.e])) < 1e-9
    return volumen


@blatt("7b")
def _():
    blatt.enthaelt("7b", "um die $y$-Achse")
    (nach_x,) = sp.solve(F7.subs(x, w) - y, w)
    return rotation(E, 0, wert(F7, E), y) - rotation(nach_x, 0, wert(F7, E), y)


@blatt("8")
def _():
    blatt.enthaelt("8", "$a > 0$", r"$\frac{16}{15}\pi$")
    f = F8.subs(a, w)
    assert set(sp.solve(f, x)) == {0, w}
    volumen = pi * sp.integrate(sp.expand(f**2), (x, 0, w))
    return [s for s in sp.solveset(volumen.subs(w, a) - R(16, 15) * pi, a, S.Reals) if s > 0]


KUGEL = F9.subs(r, w)


@blatt("9a")
def _():
    blatt.enthaelt("9", "$x \\in [-r;r]$", "$r > 0$")
    (formel,) = [g for g in bl.formeln(blatt.text("9a")) if r"\pi" in g]
    blatt.enthaelt("9a", f"${formel}$")
    assert identisch(pi * sp.integrate(KUGEL**2, (x, -w, w)), term(formel).subs(r, w))
    return Begruendung()


def _rest(radius, halb):
    """Restkörper: Kugel minus Bohrung zwischen -halb und halb."""
    bohrung = F9.subs({r: radius, x: halb})
    return sp.expand(pi * sp.integrate(sp.expand(F9.subs(r, radius)**2 - bohrung**2), (x, -halb, halb)))


@blatt("9b")
def _():
    blatt.enthaelt("9b", "$x = -h$", "$x = h$", "$0 < h < r$", r"$\sqrt{r^2 - h^2}$")
    assert identisch(F9.subs(x, h), sqrt(r**2 - h**2))
    volumen = _rest(r, h)
    assert r not in volumen.free_symbols
    return volumen


@blatt("9c")
def _():
    blatt.enthaelt("9c", r"$5\,\mathrm{cm}$ und $50\,\mathrm{cm}$", r"$6\,\mathrm{cm}$ hoch", r"$h = 3\,\mathrm{cm}$")
    klein, gross = _rest(S(5), S(3)), _rest(S(50), S(3))
    assert klein == gross > 0
    return Begruendung()


@blatt("10a")
def _():
    blatt.enthaelt("10", "$f(x) > g(x) > 0$")
    blatt.enthaelt("10a", "Verdoppelt", "verdoppelt sich")
    f = x + 1  # Gegenbeispiel auf [0; 1]
    return Aussage(rotation(2 * f, 0, 1) == 2 * rotation(f, 0, 1))


@blatt("10b")
def _():
    blatt.enthaelt("10b", r"$\pi \cdot \int_a^b (f(x) - g(x))^2\,\mathrm{d}x$", "größer als")
    unten, abstand = sp.symbols("unten abstand", positive=True)  # g(x) und f(x) - g(x)
    ring = (unten + abstand)**2 - unten**2
    return Aussage(bool(sp.expand(ring - abstand**2).is_positive))  # Integrand überall größer
