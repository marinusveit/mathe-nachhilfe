"""Rechnungen zu aufgaben/15_uneigentliche_integrale.md, allein aus dem Aufgabentext."""
import re

from rechnen import *

blatt = Blatt("15_uneigentliche_integrale")

F4, F5, F8 = (blatt.gegeben(nr, "f") for nr in "458")
F6, G6 = blatt.gegeben("6", "f_k"), blatt.gegeben("6", "g_k")
R7, F10 = blatt.gegeben("7", "r"), blatt.gegeben("10", "f_p")
w = sp.Symbol("w", positive=True)
p = sym("p")


def integral_im_text(stelle, **bekannt):
    """Erstes Integral aus dem Aufgabentext als (Integrand, untere Grenze, obere Grenze, Variable)."""
    for formel in bl.formeln(blatt.text(stelle)):
        if r"\int" in formel:
            blatt.enthaelt(stelle, f"${formel}$")
            integ = term(formel.split("=")[0], "x", {name: (t if t in f.free_symbols else x, f) for name, f in bekannt.items()})
            var, unten, oben = integ.limits[0]
            return integ.function, unten, oben, var
    raise AssertionError(f"kein Integral in {stelle}")


def divergent(stelle, grenze, formel, alt, neu):
    """Grenzfall unendlich; die Ergebniszeile muss das Integral des Blatts mit der Hilfsgrenze nennen."""
    formel = formel.split("=")[0].replace(r"\displaystyle", "").strip()
    assert formel.count(alt) == 1
    return [Grenzfall(stelle, grenze), Als(grenze, davor=re.escape(formel.replace(alt, neu)))]


def formel_im_text(stelle):
    return next(g for g in bl.formeln(blatt.text(stelle)) if r"\int" in g)


@blatt("1a")
def _():
    return integral(*integral_im_text("1a"))


@blatt("1b")
def _():
    return integral(*integral_im_text("1b"))


@blatt("1c")
def _():
    return integral(*integral_im_text("1c"))


def _bis_unendlich(stelle):
    f, unten, oben, var = integral_im_text(stelle)
    blatt.enthaelt("2", r"$b \to \infty$", "divergiert")
    assert oben == oo and not [s for s in nullstellen(sp.denom(f)) if s >= unten]
    teil = sp.integrate(f.subs(var, unten + w), (w, 0, w))  # Integral von unten bis b = unten + w
    return divergent(r"\infty", sp.limit(teil, w, oo), formel_im_text(stelle), r"^{\infty}", "^b")


@blatt("2a")
def _():
    return _bis_unendlich("2a")


@blatt("2b")
def _():
    return _bis_unendlich("2b")


@blatt("3a")
def _():
    f, unten, oben, var = integral_im_text("3a")
    assert grenzwert(f, unten, var) == oo
    return integral(f, unten, oben, var)


@blatt("3b")
def _():
    f, unten, oben, var = integral_im_text("3b")
    blatt.enthaelt("3b", r"$u \to 0^+$", "divergiert")
    assert unten == 0
    return divergent("0^+", sp.limit(sp.integrate(f, (var, w, oben)), w, 0, "+"), formel_im_text("3b"), r"\int_0", r"\int_u")


@blatt("4a")
def _():
    blatt.enthaelt("4", r"$x \geq 0$", "$y$-Achse")
    return integral(F4, 0, oo)


@blatt("4b")
def _():
    blatt.enthaelt("4b", "$x = u$", "$u > 0$", "gleichem Inhalt")
    links = sp.integrate(F4, (x, 0, w))
    (stelle,) = sp.solve(links - integral(F4, 0, oo) / 2, w)
    assert integral(F4, 0, stelle) == integral(F4, stelle, oo)
    return stelle


@blatt("5a")
def _():
    assert identisch(blatt.gegeben("5a", "F").diff(x), F5)
    return Begruendung()


@blatt("5b")
def _():
    return integral(*integral_im_text("5b", f=F5))


@blatt("5c")
def _():
    blatt.enthaelt("5c", r"$\displaystyle\int_0^b f(x)\,\mathrm{d}x$", "$b > 0$", "kleiner")
    assert F5.subs(x, w).is_positive  # der fehlende Rest ab b ist positiv
    assert sp.simplify(sp.integrate(F5, (x, w, oo))).subs(w, 3) > 0
    return Begruendung()


def _schar6(stelle, f):
    """Wert des Integrals in Abhängigkeit von k > 0 (hier w)."""
    blatt.enthaelt("6", "$k > 0$")
    name = "f_k" if stelle == "6a" else "g_k"
    g, unten, oben, var = integral_im_text(stelle, **{name: f})
    return sp.simplify(sp.integrate(g.subs(k, w), (var, unten, oben)))


@blatt("6a")
def _():
    ergebnis = _schar6("6a", F6)
    assert not ergebnis.free_symbols
    return ergebnis


@blatt("6b")
def _():
    blatt.enthaelt("6b", r"\,\mathrm{d}x = 12$")
    return sp.solve(_schar6("6b", G6) - 12, w)


def _gesamt7():
    blatt.enthaelt("7", r"$t \geq 0$", "Litern pro Minute")
    return integral(*integral_im_text("7b", r=R7))


@blatt("7a")
def _():
    blatt.enthaelt("7a", "ersten fünf Minuten", "eine Dezimale")
    return Gerundet(integral(R7, 0, 5, t), 1)


@blatt("7b")
def _():
    return _gesamt7()


@blatt("7c")
def _():
    blatt.enthaelt("7c", r"$90\,\%$", "eine Dezimale")
    (zeit,) = nullstellen(sp.integrate(R7, (t, 0, x)) - R(90, 100) * _gesamt7())
    assert zeit > 0
    return Gerundet(zeit, 1)


@blatt("7d")
def _():
    blatt.enthaelt("7d", "$45$ Liter", "irgendwann vollständig")
    return Aussage(bool(_gesamt7() > 45))


@blatt("8a")
def _():
    return Als(grenzwert(F8, oo), davor=r"y\s*=")


@blatt("8b")
def _():
    blatt.enthaelt("8", r"$x \geq 0$")
    abstand = grenzwert(F8, oo) - F8
    assert abstand.subs(x, w).is_positive and abstand.subs(x, 0) > 0
    return integral(abstand, 0, oo)


@blatt("8c")
def _():
    blatt.enthaelt("8c", r"$x \geq 1$", r"$\mathrm{e}^2 > 4$")
    assert E**2 > 4 and F8.diff(x).is_positive  # f steigt, also f(x) >= f(1) für x >= 1
    schranke = F8.subs(x, 1).subs(exp(-2), R(1, 4))  # e^(-2) < 1/4
    assert F8.subs(x, 1) > schranke > 0
    assert integral(F8, 1, oo) == oo
    return Begruendung()


def _rechnung9():
    """Integrand und Grenzen aus der falschen Rechnung im Aufgabentext."""
    (formel,) = [g for g in bl.formeln(blatt.text("9")) if "Big" in g or r"\left[" in g]
    blatt.enthaelt("9", f"$${formel}$$")
    glieder = formel.split("=")
    integ = term(glieder[0])
    var, unten, oben = integ.limits[0]
    ergebnis = term(glieder[-1])
    assert all(gleich(term(g), ergebnis) for g in glieder[1:])  # der Schüler rechnet nur formal richtig
    return integ.function, unten, oben, var, ergebnis


@blatt("9a")
def _():
    f, unten, oben, var, ergebnis = _rechnung9()
    assert ergebnis < 0 and all(f.subs(var, q_) > 0 for q_ in (unten, R(1, 2), 2, oben))
    return Begruendung()


@blatt("9b")
def _():
    blatt.enthaelt("9b", "von $0$ bis $u$", r"$u \to 1^-$")
    f, unten, oben, var, _ = _rechnung9()
    assert unten == 0 < 1 < oben and nullstellen(sp.denom(f)) == [1]
    teil = sp.integrate(f.subs(var, 1 - z), (z, w, 1))  # u = 1 - w
    return divergent("1^-", sp.limit(teil, w, 0, "+"), formel_im_text("9"), r"\int_0^3", r"\int_0^u")


@blatt("9c")
def _():
    blatt.enthaelt("9c", "bei $1$ eine Polstelle")
    f, unten, oben, var = integral_im_text("9c")
    assert unten < 1 < oben and grenzwert(f, 1, var) == grenzwert(f, 1, var, "-") == oo
    links = sp.integrate(f.subs(var, 1 - w), (w, 0, 1 - unten))
    rechts = sp.integrate(f.subs(var, 1 + w), (w, 0, oben - 1))
    return links + rechts


@blatt("10a")
def _():
    blatt.enthaelt("10", "$p > 0$")
    blatt.enthaelt("10a", "$p > 1$", r"\,\mathrm{d}x = 4$")
    g, unten, oben, var = integral_im_text("10a", f_p=F10)
    flaeche_ = sp.integrate(g.subs(p, 1 + w), (var, unten, oben))  # p = 1 + w mit w > 0
    return [1 + s for s in sp.solve(sp.simplify(flaeche_) - 4, w)]


@blatt("10b")
def _():
    blatt.enthaelt("10b", "über $]0;1]$", r"über $[1;\infty[$", "sowohl")
    positiv = lambda q_: F10.subs({p: q_, x: w})
    endlich = lambda q_, lo, hi: sp.integrate(positiv(q_), (w, lo, hi)) != oo
    # Fälle p = 1 - d, p = 1, p = 1 + d mit d > 0: Grenzwerte der Stammfunktion x^(1-p)/(1-p) bzw. ln(x)
    d = sp.Symbol("d", positive=True)
    assert sp.limit(w**d / d, w, oo) == oo and sp.limit(-w**-d / d, w, 0, "+") == -oo
    assert sp.simplify((w**d / d).diff(w) - positiv(1 - d)) == 0 and sp.simplify((-w**-d / d).diff(w) - positiv(1 + d)) == 0
    assert not endlich(1, 0, 1) and not endlich(1, 1, oo)
    proben = [q_ for q_ in (R(1, 2), 1, R(3, 2), 2) if endlich(q_, 0, 1) and endlich(q_, 1, oo)]
    return Aussage(bool(proben))


@blatt("11a")
def _():
    blatt.enthaelt("11", r"$[0;\infty[$", "stetig", "nur positive")
    blatt.enthaelt("11a", r"$\displaystyle\int_0^{\infty} f(x)\,\mathrm{d}x$", r"$\displaystyle\int_{100}^{\infty} f(x)\,\mathrm{d}x$")
    # Mit einer Stammfunktion F: F(b) - F(100) = (F(b) - F(0)) - (F(100) - F(0)). Der erste Teil hat nach
    # Voraussetzung einen endlichen Grenzwert, der zweite ist eine feste Zahl.
    F, wert_, fest = sp.Function("F"), sym("I"), sp.expand(sp.Function("F")(100) - sp.Function("F")(0))
    assert sp.expand((F(b) - F(100)) - ((F(b) - F(0)) - fest)) == 0
    assert (wert_ - fest).is_finite is not False
    f = 1 / (x + 1)**2  # Kontrolle an einem Beispiel
    assert integral(f, 100, oo) == integral(f, 0, oo) - integral(f, 0, 100)
    return Aussage(True)


@blatt("11b")
def _():
    blatt.enthaelt("11b", "streng monoton fallend", "$f(x) < 0{,}001$", r"$x \geq 1000$", r"$\displaystyle\int_0^{\infty} f(x)\,\mathrm{d}x$")
    f = 1 / (x + 1)  # Gegenbeispiel
    assert f.diff(x).subs(x, w).is_negative and f.subs(x, 1000) < R(1, 1000)
    return Aussage(integral(f, 0, oo) != oo)
