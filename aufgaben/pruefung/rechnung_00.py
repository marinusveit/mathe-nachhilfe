"""Rechnungen zu aufgaben/00_operatoren_abitur.md, allein aus dem Aufgabentext."""
from ablesen import *
from rechnen import *

NAME = "00_operatoren_abitur"
blatt = Blatt(NAME)

F1, F2, F5, F6, F7, F8 = (blatt.gegeben(nr, "f") for nr in "125678")
T9 = blatt.gegeben("9", "T")


def _d1():
    (wurzel,) = [p.base for p in F1.atoms(sp.Pow) if p.exp == R(1, 2)]
    return sp.solveset(wurzel >= 0, x, S.Reals)


@blatt("1a")
def _():
    blatt.enthaelt("1", "maximalem Definitionsbereich")
    d = _d1()
    return [als_menge(d), nullstellen(F1, x, d.start, None)]


@blatt("1b")
def _():
    d = _d1()
    u1, u2 = sp.symbols("u1 u2", positive=True)  # Wurzelwerte: größerer Wurzelwert, kleinerer Funktionswert
    wurzel = 3 - F1
    assert identisch(wurzel**2, x - d.start)
    assert sp.expand((3 - (u1 + u2)) - (3 - u1)) == -u2
    assert sp.solveset(F1.diff(x) < 0, x, d.interior) == d.interior
    return Begruendung()


@blatt("2a")
def _():
    return nullstellen(F2)


@blatt("2b")
def _():
    blatt.enthaelt("2b", r"W(2 \mid -16)", "Wendepunkt")
    assert wendepunkte(F2) == [(2, -16)]
    return Begruendung()


@blatt("2c")
def _():
    (w,) = wendepunkte(F2)
    return tangente(F2, w[0])


def _v3():
    blatt.enthaelt("3", r"$0 \leq t \leq 8$", r"$1000\,\mathrm{m}^3$", r"$H(2 \mid 5)$", r"$W(4 \mid 3)$", r"$T(6 \mid 1)$", "in Stunden")
    v = next(y for _, y in gezeichnet("00") if isinstance(y, sp.Expr) and y.free_symbols == {t})
    assert ([2, 4, 6], [5, 3, 1]) in gezeichnet("00")
    assert hochpunkte(v, t) == [(2, 5)] and tiefpunkte(v, t) == [(6, 1)] and wendepunkte(v, t) == [(4, 3)]
    return v


@blatt("3a")
def _():
    v = _v3()
    assert v.subs(t, 0) < 5 and v.subs(t, 8) > 1 and nullstellen(v.diff(t), t, 0, 8) == [2, 6]
    assert re.findall(r"\d{4}", wortlaut(NAME, "3a")) == [str(1000 * v.subs(t, s)) for s in (0, 2, 6, 8)]
    return Begruendung()


@blatt("3b")
def _():
    blatt.enthaelt("3b", "$V'(4) = -1{,}5$")
    rate = _v3().diff(t).subs(t, 4)
    assert rate == R(-3, 2)
    return -rate * 1000


@blatt("3c")
def _():
    blatt.enthaelt("3c", "$[2;6]$")
    v = _v3()
    rate = (v.subs(t, 6) - v.subs(t, 2)) / (6 - 2)
    return [rate, abs(rate) * 1000]


@blatt("4a")
def _():
    blatt.enthaelt("4a", "Stelle $3$", "berühren")
    # gleicher Funktionswert und gleiche Steigung an der Stelle 3: doppelte Nullstelle der Differenz
    u_, v_ = x**3 - x, tangente(x**3 - x, 3)
    assert wert(u_ - v_, 3) == 0 == wert((u_ - v_).diff(x), 3) and sp.rem(u_ - v_, (x - 3)**2, x) == 0
    return Begruendung()


@blatt("4b")
def _():
    kx, dx, ky, dy = abbildung(blatt, "4b", "g")
    assert kx == 1 and dy == 0 and ky > 0
    zeile = wortlaut(NAME, "4b")
    verschoben(zeile, "x", dx)
    gespiegelt(zeile, None)
    gestreckt(zeile, "y")
    return [Als(dx, "um", "Faktor"), Als(ky, "Faktor")]


def _ab5():
    blatt.enthaelt("5", r"$P(1 \mid 7)$", r"$Q(3 \mid 3)$")
    (lsg,) = sp.solve([F5.subs(x, 1) - 7, F5.subs(x, 3) - 3], [a, b], dict=True)
    return lsg


@blatt("5a")
def _():
    lsg = _ab5()
    return [Als(lsg[a], r"a\s*="), Als(lsg[b], r"b\s*=")]


@blatt("5b")
def _():
    blatt.enthaelt("5b", r"\int_1^3 f(x) \,\mathrm{d}x")
    return integral(F5.subs(_ab5()), 1, 3)


def _vorgabe6():
    blatt.enthaelt("6", r"$[2;\infty[$", "$x > 2$", "Produktregel")
    (radikand,) = [p.base for p in F6.atoms(sp.Pow) if p.exp == R(1, 2)]
    assert sp.solveset(radikand >= 0, x, S.Reals) == sp.Interval(2, oo)
    return aus_text(blatt, "6", r"\dfrac{3x - 4}{2 \cdot \sqrt{x - 2}}")


@blatt("6a")
def _():
    blatt.enthaelt("6", "$x = 3$", r"$\frac{5}{2}$")
    vorgabe = _vorgabe6()
    assert wert(F6.diff(x), 3) == wert(vorgabe, 3) == R(5, 2)
    falsch = x - R(1, 2)  # stimmt an der Stelle 3 auch überein, ist aber nicht die Ableitung
    assert wert(falsch, 3) == R(5, 2) and not gleich(falsch, vorgabe)
    return Begruendung()


@blatt("6b")
def _():
    vorgabe = _vorgabe6()
    assert identisch(F6.diff(x), vorgabe)
    return Begruendung()


@blatt("7a")
def _():
    blatt.enthaelt("7", "$f(-1) < 0$", "$f(0) > 0$", "genau eine Nullstelle")
    assert wert(F7, -1) < 0 < wert(F7, 0)
    # Stetigkeit und Vorzeichenwechsel reichen nur für mindestens eine Nullstelle
    mehr = (x + R(1, 2)) * (x + R(1, 4)) * (x + R(3, 4))
    assert wert(mehr, -1) < 0 < wert(mehr, 0) and len(nullstellen(mehr, x, -1, 0)) == 3
    return Begruendung()


@blatt("7b")
def _():
    assert F7.diff(x).is_positive
    assert len(vorzeichenwechsel(F7, x, -40.0, 40.0)) == 1
    assert "streng monoton steigend" in wortlaut(NAME, "7b")
    return Begruendung()


@blatt("8a")
def _():
    assert identisch(F8.subs(x, -x), F8)
    blatt.enthaelt("8a", r"\lim_{x \to \infty} f(x)")
    return Grenzfall(r"\infty", grenzwert(F8, oo))


@blatt("8b")
def _():
    ((art, p),) = extrema(F8)
    assert art == "H"
    return hoch(p)


@blatt("8c")
def _():
    blatt.enthaelt("8c", "$f(1)$", "$f(2)$", r"$-4 \leq x \leq 4$")
    assert any(isinstance(y, sp.Expr) and x in y.free_symbols and identisch(y, F8) for _, y in gezeichnet("00"))
    (xs, ys), = [p for p in gezeichnet("00") if p[0] == [-2, -1, 0, 1, 2]]
    assert [wert(F8, s) for s in xs] == ys
    return [Als(wert(F8, 1), r"f\(1\)"), Als(wert(F8, 2), r"f\(2\)")]


@blatt("9a")
def _():
    blatt.enthaelt("9", r"$t \geq 0$", "in Minuten", "Grad Celsius")
    blatt.enthaelt("9a", "$T'(10)$", "zwei Dezimalen")
    return Gerundet(wert(T9.diff(t), 10, t), 2)


@blatt("9b")
def _():
    blatt.enthaelt("9b", "$T'(10)$", "in den ersten zehn Minuten")
    rate, aenderung = wert(T9.diff(t), 10, t), T9.subs(t, 10) - T9.subs(t, 0)
    assert rate < 0 and abs(float(rate - aenderung)) > 1
    assert f"{abs(float(rate)):.2f} Grad Celsius pro Minute".replace(".", ",") in wortlaut(NAME, "9b")
    return Begruendung()


@blatt("9c")
def _():
    blatt.enthaelt("9c", "$50$ Grad Celsius", "eine Dezimale")
    (zeit,) = sp.solve(T9 - 50, t)
    assert zeit > 0 and len(vorzeichenwechsel(T9 - 50, t, 0.0, 200.0)) == 1
    return Gerundet(zeit, 1)


@blatt("9d")
def _():
    blatt.enthaelt("9d", r"\lim_{t \to \infty} T(t)")
    return Grenzfall(r"\infty", grenzwert(T9, oo, t))


@blatt("9e")
def _():
    blatt.enthaelt("9e", "in gleich langen Zeitspannen stets um denselben Prozentsatz ab")
    anteil = lambda s: float(1 - T9.subs(t, s + 10) / T9.subs(t, s))
    assert anteil(0) - anteil(10) > 0.01
    rest = T9 - grenzwert(T9, oo, t)  # konstant ist nur der Prozentsatz der Differenz zur Umgebung
    assert sp.simplify(rest.subs(t, t + 10) / rest).is_constant()
    return Aussage(False)


@blatt("10a")
def _():
    blatt.enthaelt("10a", r"\int_0^2 \sqrt{4 - x^2} \,\mathrm{d}x = \pi")
    f = term(r"\sqrt{4 - x^2}")
    radius = 2
    assert identisch((x**2 + f**2), radius**2)  # Punkte liegen auf dem Kreis um den Ursprung
    assert integral(f, 0, 2) == pi * radius**2 / 4 == pi
    return Begruendung()


@blatt("10b")
def _():
    blatt.enthaelt("10b", r"\int_{-2}^2 (x^3 + 1) \cdot \sqrt{4 - x^2} \,\mathrm{d}x = 2\pi")
    wurzel = term(r"\sqrt{4 - x^2}")
    ungerade = x**3 * wurzel
    assert identisch(ungerade.subs(x, -x), -ungerade) and identisch(wurzel.subs(x, -x), wurzel)
    num = mpmath.quad(sp.lambdify(x, (x**3 + 1) * wurzel, "mpmath"), [-2, 0, 2])
    assert abs(num - 2 * mpmath.pi) < 1e-8 and integral(wurzel, -2, 2) == 2 * pi
    return Begruendung()


@blatt("11a")
def _():
    e1, e2, e3 = (aus_text(blatt, "11", s) for s in (r"\mathrm{e}^x", r"\mathrm{e}^{2x}", r"\mathrm{e}^{3x}"))
    assert identisch(e1 * e2, e3) and all(f.diff(x).is_positive for f in (e1, e2, e3))
    return Begruendung()


@blatt("11b")
def _():
    blatt.enthaelt("11", "ihr Produkt")
    f = x  # streng monoton steigend, aber x * x fällt für x < 0
    assert f.diff(x) > 0 and wert(f * f, -1) > wert(f * f, 0)
    return Aussage(False)


@blatt("11c")
def _():
    blatt.enthaelt("11c", "durch „Summe")
    d1, d2 = sp.symbols("d1 d2", positive=True)  # Zuwächse von f und g zwischen zwei Stellen
    assert (d1 + d2).is_positive
    return Aussage(True)
