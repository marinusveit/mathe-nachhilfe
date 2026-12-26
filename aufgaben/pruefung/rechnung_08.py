"""Rechnungen zu aufgaben/08_integrale_flaeche.md, allein aus dem Aufgabentext."""
import sys

from rechnen import *

sys.path.insert(0, str(bl.WURZEL / "aufgaben/assets"))
import bilder_08  # noqa: E402

blatt = Blatt("08_integrale_flaeche")

F1, F3, F5, F6, F8, F9, F11 = (blatt.gegeben(nr, "f") for nr in ("1", "3", "5", "6", "8", "9", "11"))
G3, G11 = blatt.gegeben("3", "g"), blatt.gegeben("11", "g_m")


def integral_im_text(stelle, **bekannt):
    """Erstes Integral aus dem Aufgabentext als (Integrand, untere Grenze, obere Grenze, Variable)."""
    for formel in bl.formeln(blatt.text(stelle)):
        if formel.lstrip().startswith(r"\int"):
            blatt.enthaelt(stelle, f"${formel}$")
            integ = term(formel, "x", {name: (x, f) for name, f in bekannt.items()})
            var, unten, oben = integ.limits[0]
            return integ.function, unten, oben, var
    raise AssertionError(f"kein Integral in {stelle}")


@blatt("1a")
def _():
    return integral(*integral_im_text("1a", f=F1))


@blatt("1b")
def _():
    blatt.enthaelt("1b", "$x$-Achse, die $y$-Achse", "$x = 4$", "zwei Flächenstücke", "Summe")
    assert len([s for s in nullstellen(F1) if 0 < s < 4]) == 1  # also genau zwei Flächenstücke
    return flaeche(F1, 0, 4)


@blatt("2a")
def _():
    return integral(*integral_im_text("2a"))


@blatt("2b")
def _():
    f, unten, oben, var = integral_im_text("2b")
    assert unten < oben < 0  # die Lücke 0 liegt außerhalb
    return integral(f, unten, oben, var)


@blatt("2c")
def _():
    return integral(*integral_im_text("2c"))


@blatt("3a")
def _():
    return nullstellen(F3 - G3)


def _inhalt3():
    links, rechts = nullstellen(F3 - G3)
    assert wert(F3 - G3, (links + rechts) / 2) > 0
    return flaeche(F3 - G3, links, rechts)


@blatt("3b")
def _():
    return [_inhalt3(), Als(_inhalt3(), davor=r"\\mathrm\{cm\}\^2")]


@blatt("3c")
def _():
    blatt.enthaelt("3", r"$1\,\mathrm{cm}$")
    blatt.enthaelt("3c", r"überall $0{,}3\,\mathrm{cm}$ dick", "Kubikzentimetern")
    return Als(_inhalt3() * R(3, 10), davor=r"\\mathrm\{cm\}\^3")


def _stuecke4():
    """Vorzeichenbehaftete Integralwerte der drei Flächenstücke."""
    blatt.enthaelt("4", "genau die Nullstellen $-2$, $1$, $4$ und $6$",
                   "zwischen $-2$ und $1$ oberhalb der $x$-Achse mit dem Inhalt $5$",
                   "zwischen $1$ und $4$ unterhalb der $x$-Achse mit dem Inhalt $8$",
                   "zwischen $4$ und $6$ oberhalb der $x$-Achse mit dem Inhalt $2$")
    return S(5), S(-8), S(2)


@blatt("4a")
def _():
    blatt.enthaelt("4a", r"$\int_{-2}^4 f(x)\,\mathrm{d}x$")
    return sum(_stuecke4()[:2])


@blatt("4b")
def _():
    blatt.enthaelt("4b", r"$\int_{-2}^6 \lvert f(x) \rvert\,\mathrm{d}x$")
    return sum(map(abs, _stuecke4()))


@blatt("4c")
def _():
    blatt.enthaelt("4c", "$F(-2) = 1$", "$F(6)$")
    return Als(1 + sum(_stuecke4()), davor=r"F\(6\)")


def _tangente5():
    blatt.enthaelt("5", "Tangente an den Graphen von $f$ an der Stelle $1$")
    return tangente(F5, 1)


@blatt("5a")
def _():
    return _tangente5()


@blatt("5b")
def _():
    stellen = nullstellen(F5 - _tangente5())
    assert 1 in stellen and len(stellen) == 2
    return stellen


@blatt("5c")
def _():
    return flaeche(F5 - _tangente5(), *nullstellen(F5 - _tangente5()))


@blatt("6a")
def _():
    blatt.enthaelt("6", "$x > 0$")
    blatt.enthaelt("6a", "$k > 1$", "$x = 1$", "$x = k$", "dem Inhalt $6$")
    g = sp.Symbol("g", positive=True)
    (loesung,) = sp.solve(integral(F6, 1, g) - 6, g)
    assert loesung > 1 and integral(F6, 1, loesung) == 6
    return loesung


@blatt("6b")
def _():
    blatt.enthaelt("6b", "$x = 1$", "$x = 9$", "$x = c$", "gleichem Inhalt")
    g = sp.Symbol("g", positive=True)
    (loesung,) = sp.solve(integral(F6, 1, g) - integral(F6, g, 9), g)
    assert 1 < loesung < 9
    return loesung


@blatt("6c")
def _():
    blatt.enthaelt("6c", "$x = u$", "$x = 2u$", "$u > 0$")
    g = sp.Symbol("g", positive=True)
    inhalt = sp.simplify(sp.expand_log(sp.integrate(F6, (x, g, 2 * g))))
    assert not inhalt.free_symbols and inhalt > 0  # unabhängig von u
    return Begruendung()


def _ecken7():
    """Eckpunkte aus der gezeichneten Abbildung, mit dem Aufgabentext verglichen."""
    bilder = {}
    bilder_08.speichern = lambda fig, name: bilder.update({name: fig})
    bilder_08.zeichne()
    linie = max(bilder["08_7"].axes[0].lines, key=lambda l: len(l.get_xdata()))
    ecken = [(sp.nsimplify(p), sp.nsimplify(q_)) for p, q_ in zip(linie.get_xdata(), linie.get_ydata())]
    blatt.enthaelt("7", "in $[0;8]$ definierten Funktion", "vier Strecken", r"J(x) = \int_0^x f(t)\,\mathrm{d}t",
                   *[rf"$({p} \mid {q_})$" for p, q_ in ecken])
    assert len(ecken) == 5 and (ecken[0][0], ecken[-1][0]) == (0, 8)
    return ecken


@functools.cache
def _stuecke7():
    """[(links, rechts, f, J)] je Strecke."""
    aus, stand = [], S(0)
    ecken = _ecken7()
    for (p, yp), (q_, yq) in zip(ecken, ecken[1:]):
        f = yp + (yq - yp) / (q_ - p) * (x - p)
        J = stand + sp.integrate(f.subs(x, t), (t, p, x))
        aus.append((p, q_, f, J))
        stand = J.subs(x, q_)
    return aus


def _J7(stelle):
    return next(J.subs(x, stelle) for p, q_, _, J in _stuecke7() if p <= stelle <= q_)


@blatt("7a")
def _():
    blatt.enthaelt("7a", "$J(2)$", "$J(4)$")
    return [Als(_J7(2), davor=r"J\(2\)"), Als(_J7(4), davor=r"J\(4\)")]


@blatt("7b")
def _():
    kandidaten = {S(0), S(8)} | {s for p, q_, f, _ in _stuecke7() for s in sp.solve(f, x) if p <= s <= q_}
    beste = max(kandidaten, key=_J7)
    assert sum(_J7(s) == _J7(beste) for s in kandidaten) == 1
    return [Als(beste), Als(_J7(beste))]


@blatt("7c")
def _():
    blatt.enthaelt("7c", "genau zwei Nullstellen")
    stellen = {s for p, q_, _, J in _stuecke7() for s in sp.solve(J, x) if p <= s <= q_}
    return Aussage(len(stellen) == 2)


@blatt("8a")
def _():
    F = blatt.gegeben("8a", "F")
    assert identisch(F.diff(x), F8)
    return nullstellen(F8, x, -50, 50)


@blatt("8b")
def _():
    blatt.enthaelt("8b", "zwei Dezimalen")
    links, rechts = nullstellen(F8, x, -50, 50)
    return Gerundet(flaeche(F8, links, rechts), 2)


@blatt("8c")
def _():
    blatt.enthaelt("8c", r"$\int_0^b f(x)\,\mathrm{d}x > 0$", "$b > 0$", "$b > 4$")
    g = sp.Symbol("g", positive=True)
    assert integral(F8, 0, g).is_positive
    # rechts von 4 liegt der Graph unterhalb der x-Achse, das Stück bleibt kleiner als das obere
    assert wert(F8, 5) < 0 and nullstellen(F8, x, -50, 50)[-1] == 4
    assert -integral(F8, 4, oo) == integral(F8, 0, 4)
    return Begruendung()


def _stamm9():
    F = blatt.gegeben("9", "F_c")
    assert identisch(F.diff(x), F9)
    return F


@blatt("9a")
def _():
    blatt.enthaelt("9a", r"$F_c(x) = \int_1^x f(t)\,\mathrm{d}t$")
    differenz = sp.expand(_stamm9() - sp.integrate(F9.subs(x, t), (t, 1, x)))
    assert x not in differenz.free_symbols
    return sp.solve(differenz, c)


@blatt("9b")
def _():
    blatt.enthaelt("9b", r"$F_c(x) = \int_a^x f(t)\,\mathrm{d}t$")
    # F_c ist genau dann eine Integralfunktion, wenn F_c eine Nullstelle a besitzt
    werte_c = sp.solve(sp.expand(_stamm9() - sp.integrate(F9.subs(x, t), (t, a, x))), c)
    assert len(werte_c) == 1
    (gipfel,) = hochpunkte(werte_c[0], a)
    assert grenzwert(werte_c[0], oo, a) == grenzwert(werte_c[0], -oo, a) == -oo
    return intervall(-oo, gipfel[1], False, True)


@blatt("10a")
def _():
    blatt.enthaelt("10a", r"$\int_a^b f(x)\,\mathrm{d}x > 0$", "nirgends unterhalb")
    f = x  # Gegenbeispiel auf [-1; 2]
    assert integral(f, -1, 2) > 0 and wert(f, -1) < 0
    return Aussage(False)


@blatt("10b")
def _():
    blatt.enthaelt("10", "definiert und stetig", "$a < b$")
    blatt.enthaelt("10b", r"$\int_a^b f(x)\,\mathrm{d}x = \int_a^b g(x)\,\mathrm{d}x$", "mindestens einen gemeinsamen Punkt")
    # Mittelwertsatz: D(x) = Integral von a bis x über d = f - g ist differenzierbar mit D(a) = D(b) = 0,
    # also gibt es s in ]a;b[ mit d(s) = D'(s) = (D(b) - D(a)) / (b - a) = 0. Zuerst die Voraussetzung,
    # dann die Existenz an einer Schar kubischer Differenzen, die kein Beweis ist.
    stamm = sp.Function("D")
    assert ((stamm(b) - stamm(a)) / (b - a)).subs({stamm(b): 0, stamm(a): 0}) == 0
    for p, q_ in ((1, 0), (-3, 2), (0, 5)):
        d = x**3 + p * x**2 + q_ * x
        d -= integral(d, 0, 2) / 2
        assert integral(d, 0, 2) == 0 and vorzeichenwechsel(d, x, 0.0, 2.0)
    return Aussage(True)


def _schnitt11():
    blatt.enthaelt("11", r"$0 \leq m < 6$")
    (stelle,) = [s for s in sp.solve(F11 - G11, x) if s != 0]
    return stelle


@blatt("11a")
def _():
    return _schnitt11()


def _inhalt11():
    # f - g_m = x(s - x) ist zwischen 0 und s > 0 positiv
    assert identisch(F11 - G11, x * (_schnitt11() - x)) and _schnitt11().subs(m, 0) > 0
    return sp.factor(sp.integrate(F11 - G11, (x, 0, _schnitt11())))


@blatt("11b")
def _():
    assert identisch(_inhalt11(), blatt.gegeben("11b", "A"))
    return Begruendung()


@blatt("11c")
def _():
    blatt.enthaelt("11c", "genau ein Achtel", "oberhalb des Graphen von $g_m$")
    ganz = flaeche(F11, *nullstellen(F11))
    return [w for w in sp.solveset(_inhalt11() - ganz / 8, m, S.Reals) if 0 <= w < 6]
