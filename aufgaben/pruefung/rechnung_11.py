"""Rechnungen zu aufgaben/11_sachkontext_integral.md, allein aus dem Aufgabentext."""
import sys

from rechnen import *

sys.path.insert(0, str(bl.WURZEL / "aufgaben/assets"))
import bilder_11  # noqa: E402

blatt = Blatt("11_sachkontext_integral")

R2, K3, P5 = blatt.gegeben("2", "r"), blatt.gegeben("3", "k"), blatt.gegeben("5", "p")
Z6, A6 = blatt.gegeben("6", "z"), blatt.gegeben("6", "a")
V1, V2 = blatt.gegeben("7", "v_1"), blatt.gegeben("7", "v_2")
Z8, Q10 = blatt.gegeben("8", "z"), blatt.gegeben("10", "q")
s = sym("s")
KUBIKMETER = r"\\mathrm\{m\}\^3"


def bestand(rate, anfang=0):
    """Anfangswert plus Integral der Rate von 0 bis t."""
    return sp.expand(anfang + sp.integrate(rate.subs(t, s), (s, 0, t)))


def mittelwert(f, unten, oben):
    return sp.simplify(integral(f, unten, oben, t) / (oben - unten))


@blatt("1a")
def _():
    blatt.enthaelt("1a", r"$\int_5^{10} w(t)\,\mathrm{d}t = 140$")
    return Begruendung()


@blatt("1b")
def _():
    blatt.enthaelt("1", r"Fünf Jahre nach der Pflanzung ist der Baum $160\,\mathrm{cm}$ hoch", r"$\int_5^{10} w(t)\,\mathrm{d}t = 140$")
    blatt.enthaelt("1b", "zehn Jahre")
    return S(160) + 140


@blatt("1c")
def _():
    blatt.enthaelt("1c", r"$\frac{1}{5} \cdot \int_5^{10} w(t)\,\mathrm{d}t$")
    return R(1, 5) * 140


def _silo():
    blatt.enthaelt("2", "zu Beginn $20$ Tonnen", "vier Stunden", r"$0 \leq t \leq 4$")
    assert R2.subs(t, 4) >= 0
    return bestand(R2, 20)


@blatt("2a")
def _():
    return _silo()


@blatt("2b")
def _():
    return _silo().subs(t, 4)


@blatt("2c")
def _():
    blatt.enthaelt("2c", "$56$ Tonnen")
    (zeit,) = nullstellen(_silo() - 56, t, 0, 4)
    return zeit


@blatt("3a")
def _():
    blatt.enthaelt("3a", "ersten zwei Stunden")
    return (K3.subs(t, 2) - K3.subs(t, 0)) / 2


@blatt("3b")
def _():
    blatt.enthaelt("3", r"$0 \leq t \leq 4$")
    blatt.enthaelt("3b", "ersten vier Stunden")
    return mittelwert(K3, 0, 4)


@blatt("3c")
def _():
    blatt.enthaelt("3c", "ersten vier Stunden ist null")
    assert K3.subs(t, 4) == K3.subs(t, 0)
    ((_, tief_),) = extrema(K3, t, 0, 4)
    assert 0 < tief_[0] < 4 and tief_[1] < K3.subs(t, 0)
    return Begruendung()


@functools.cache
def _zisterne():
    """[(links, rechts, Rate, Volumen)] je Strecke, Eckpunkte aus der gezeichneten Abbildung."""
    bilder = {}
    bilder_11.speichern = lambda fig, name: bilder.update({name: fig})
    bilder_11.zeichne()
    linie = max(bilder["11_4"].axes[0].lines, key=lambda l: len(l.get_xdata()))
    ecken = [(sp.nsimplify(p), sp.nsimplify(q_)) for p, q_ in zip(linie.get_xdata(), linie.get_ydata())]
    blatt.enthaelt("4", r"enthält sie $5\,\mathrm{m}^3$ Wasser", r"$0 \leq t \leq 10$", "drei Strecken",
                   *[rf"$({p} \mid {q_})$" for p, q_ in ecken])
    assert len(ecken) == 4 and (ecken[0][0], ecken[-1][0]) == (0, 10)
    aus, stand = [], S(5)
    for (p, yp), (q_, yq) in zip(ecken, ecken[1:]):
        rate = yp + (yq - yp) / (q_ - p) * (t - p)
        volumen = stand + sp.integrate(rate.subs(t, s), (s, p, t))
        aus.append((p, q_, rate, volumen))
        stand = volumen.subs(t, q_)
    return aus


def _volumen4(zeit):
    return next(v_.subs(t, zeit) for p, q_, _, v_ in _zisterne() if p <= zeit <= q_)


@blatt("4a")
def _():
    kandidaten = {S(0), S(10)} | {w for p, q_, rate, _ in _zisterne() for w in sp.solve(rate, t) if p <= w <= q_}
    beste = max(kandidaten, key=_volumen4)
    assert all(_volumen4(w) < _volumen4(beste) for w in kandidaten - {beste})
    assert all(_volumen4(R(i, 4)) >= 0 for i in range(41))
    return [Als(beste), Als(_volumen4(beste), davor=KUBIKMETER)]


@blatt("4b")
def _():
    blatt.enthaelt("4b", "zehn Stunden")
    return Als(_volumen4(10), davor=KUBIKMETER)


@blatt("5a")
def _():
    blatt.enthaelt("5", r"$0 \leq t \leq 12$")
    blatt.enthaelt("5a", "eine Dezimale")
    return Gerundet(integral(P5, 0, 12, t), 1)


@blatt("5b")
def _():
    blatt.enthaelt("5b", r"$0 \leq t \leq 12$", "eine Dezimale")
    return [Als(Gerundet(mittelwert(P5, 0, 12), 1), danach="^ Kilowatt(?! pro)"),
            Als((P5.subs(t, 12) - P5.subs(t, 0)) / 12, danach="^ Kilowatt pro Stunde")]


def _zeiten5():
    blatt.enthaelt("5c", "$1{,}5$ Kilowatt")
    erste = 12 / pi * sp.asin(R(3, 2) / 6)
    zeiten = [erste, 12 - erste]  # Symmetrie des Sinus auf [0; 12]
    assert all(abs(sp.N(P5.subs(t, w) - R(3, 2))) < 1e-12 for w in zeiten)
    assert len(vorzeichenwechsel(P5 - R(3, 2), t, 0.0, 12.0)) == 2
    return zeiten


@blatt("5c")
def _():
    blatt.enthaelt("5c", "$t_1 < t_2$", "zwei Dezimalen")
    eins, zwei = _zeiten5()
    return [Als(Gerundet(eins, 2), davor="t_1"), Als(Gerundet(zwei, 2), davor="t_2")]


@blatt("5d")
def _():
    blatt.enthaelt("5d", r"$\int_{t_1}^{t_2} (p(t) - 1{,}5)\,\mathrm{d}t$", "eine Dezimale")
    stamm = sp.integrate(P5 - R(3, 2), t)
    eins, zwei = _zeiten5()
    return Gerundet(stamm.subs(t, zwei) - stamm.subs(t, eins), 1)


def _fische():
    """Bestand und Zeitpunkt gleicher Raten."""
    blatt.enthaelt("6", "$2000$ Fische", r"$0 \leq t \leq 10$")
    zeit = sp.solve(sp.expand_log(ln(Z6 / A6), force=True), t)
    assert len(zeit) == 1 and 0 < zeit[0] < 10 and abs(sp.N((Z6 - A6).subs(t, zeit[0]))) < 1e-12
    return bestand(Z6 - A6, 2000), zeit[0]


@blatt("6a")
def _():
    blatt.enthaelt("6a", "zwei Dezimalen")
    _, zeit = _fische()
    assert sp.N((Z6 - A6).subs(t, zeit - 1)) > 0 > sp.N((Z6 - A6).subs(t, zeit + 1))
    assert len(vorzeichenwechsel(Z6 - A6, t, 0.0, 10.0)) == 1
    return Gerundet(zeit, 2)


@blatt("6b")
def _():
    blatt.enthaelt("6b", "ganze Fische")
    f, zeit = _fische()
    gipfel = f.subs(t, zeit)
    assert gipfel > f.subs(t, 0) and gipfel > f.subs(t, 10)
    return Als(Gerundet(gipfel, 0))


@blatt("6c")
def _():
    blatt.enthaelt("6c", "zehn Jahre", "weniger Fische")
    f, _ = _fische()
    return Aussage(bool(f.subs(t, 10) < f.subs(t, 0)))


def _gleich_schnell():
    blatt.enthaelt("7", r"$0 \leq t \leq 4$")
    (zeit,) = [w for w in nullstellen(V1 - V2, t, 0, 4) if w > 0]
    return zeit


@blatt("7a")
def _():
    blatt.enthaelt("7a", "$t > 0$")
    return _gleich_schnell()


@blatt("7b")
def _():
    vorsprung = bestand(V1 - V2)
    ((art, gipfel),) = [e for e in extrema(vorsprung, t, 0, 4) if e[1][0] > 0]
    assert art == "H" and gipfel[0] == _gleich_schnell() and gipfel[1] > max(vorsprung.subs(t, 0), vorsprung.subs(t, 4))
    return Als(gipfel[1])


@blatt("7c")
def _():
    blatt.enthaelt("7c", "$t > 0$")
    return [w for w in nullstellen(bestand(V1 - V2), t, 0, 4) if w > 0]


def _becken():
    """Stammfunktion aus dem Blatt und Füllzeit."""
    blatt.enthaelt("8", r"$32\,\mathrm{m}^3$", r"$t \geq 0$", "$t > 0$", "$Z(0) = 0$")
    Z = blatt.gegeben("8", "Z")
    positiv = sp.Symbol("w", positive=True)
    assert sp.simplify((Z.diff(t) - Z8).subs(t, positiv)) == 0 and Z.subs(t, 0) == 0
    (zeit,) = sp.solve(Z.subs(t, positiv) - 32, positiv)
    return Z, zeit


@blatt("8a")
def _():
    return _becken()[1]


@blatt("8b")
def _():
    _, zeit = _becken()
    return mittelwert(Z8, 0, zeit)


@blatt("8c")
def _():
    blatt.enthaelt("8c", "Hälfte der Füllzeit weniger als halb voll")
    Z, zeit = _becken()
    assert Z.subs(t, zeit / 2) < R(32, 2)
    positiv = sp.Symbol("w", positive=True)
    assert Z8.diff(t).subs(t, positiv).is_positive  # die Zuflussrate steigt
    return Begruendung()


@blatt("9a")
def _():
    f = sp.Function("B")
    mitte = sp.Integral(f(t).diff(t), (t, a, b)).doit() / (b - a)
    assert sp.simplify(mitte - (f(b) - f(a)) / (b - a)) == 0
    return Begruendung()


@blatt("9b")
def _():
    f = t**2  # Gegenbeispiel auf [0; 1]
    return Aussage(mittelwert(f, 0, 1) == (f.subs(t, 0) + f.subs(t, 1)) / 2)


@blatt("9c")
def _():
    f = blatt.gegeben("9c", "f")
    assert sp.simplify(sp.integrate(f, (t, a, b)) / (b - a) - (f.subs(t, a) + f.subs(t, b)) / 2) == 0
    return Begruendung()


@blatt("10a")
def _():
    blatt.enthaelt("10", r"$t \geq 0$")
    blatt.enthaelt("10a", "$400$ Liter", "eine Dezimale")
    (zeit,) = nullstellen(bestand(Q10) - 400, t)
    assert zeit > 0
    return Gerundet(zeit, 1)


@blatt("10b")
def _():
    blatt.enthaelt("10b", "$V_0 > 0$", "nie leer")
    abfluss = bestand(Q10)
    grenze = grenzwert(abfluss, oo, t)
    # der Abfluss steigt streng und erreicht seinen Grenzwert nicht, also bleibt auch bei V_0 = Grenzwert ein Rest
    assert abfluss.diff(t).subs(t, sp.Symbol("w", positive=True)).is_positive
    assert sp.solveset(abfluss - grenze, t, S.Reals) is S.EmptySet
    return intervall(grenze, oo, True, False)
