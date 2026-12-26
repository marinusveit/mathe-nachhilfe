"""Der Formelleser entscheidet über richtig und falsch, deshalb eigene Beispiele."""
import pytest
import sympy as sp

from latex_werte import Unlesbar, abgeschlossen, definitionen, gleich, intervall, kettenfehler, loesungsfehler, offen, reell_ohne, sym, werte
from rechnen import Grenzfall, _steht_in, extrema, integral, nullstellen
from test_blaetter import _angaben, _nur_gerundet, _passt, namensfehler

x, k = sym("x"), sym("k")


@pytest.mark.parametrize("formel,erwartet", [
    (r"x_1 = \frac{2}{3} \approx 0{,}67", [sp.Rational(2, 3), sp.Rational(2, 3)]),
    (r"x_{1/2} = 1 \pm \sqrt{3}", [1 + sp.sqrt(3), 1 - sp.sqrt(3)]),
    (r"W\left(\sqrt{\mathrm{e}} \mid \frac{3}{2\sqrt{\mathrm{e}}}\right)", [(sp.sqrt(sp.E), 3 / (2 * sp.sqrt(sp.E)))]),
    (r"D = [0;3[", [intervall(0, 3, True, False)]),
    (r"x \in ]-\infty;1] \cup ]2;\infty[", [intervall(-sp.oo, 1, False, True) | offen(2, sp.oo)]),
    (r"D = \mathbb{R} \setminus \{-1; 2\}", [reell_ohne(2, -1)]),
    (r"-3 \leq a \leq 3", [abgeschlossen(-3, 3)]),
    (r"k > 0", [offen(0, sp.oo)]),
    (r"f'(x) = 2x \cdot \mathrm{e}^{-x^2}", [2 * x * sp.exp(-x**2)]),
    (r"f_k'(x) = \frac{2\ln(x) - k}{x^3}", [(2 * sp.ln(x) - k) / x**3]),
    (r"\lim_{x \to -\infty} f(x) = -\infty", [-sp.oo]),
    (r"V = 8\pi\,\mathrm{cm}^3", [8 * sp.pi]),
    (r"A = \int_0^2 3x^2\,\mathrm{d}x = 8", [8, 8]),
    (r"L = \{0; \pi; 2\pi\}", [0, sp.pi, 2 * sp.pi]),
])
def test_lesen(formel, erwartet):
    gelesen = werte(formel)
    assert len(gelesen) == len(erwartet) and all(map(gleich, erwartet, gelesen)), gelesen


@pytest.mark.parametrize("a,formel", [
    (sp.Rational(2, 3), r"x \approx 0{,}66"), (2 * x, r"y = 2x + 0{,}001"), (sp.Integer(1), r"x = -1"),
    (offen(0, 3), r"D = [0;3["), ((1, 4), r"H(1 \mid 5)"), (sp.sqrt(x**2), r"y = x"),
    (sp.sqrt((x - 4)**2), r"y = 4 - x"),
])
def test_unterschied_faellt_auf(a, formel):
    assert not gleich(a, werte(formel)[0])


def test_unlesbares_ist_ein_fehler():
    with pytest.raises(Unlesbar):
        werte(r"x = \unbekannt{3}")
    with pytest.raises(Unlesbar):
        werte(r"2x < 6")


def test_ketten():
    assert kettenfehler(r"f'(x) = 3x^2 - 6x = 3x \cdot (x - 2) = 0")[:2] == (1, [])
    assert kettenfehler(r"A = \int_0^2 x^2\,\mathrm{d}x = \left[\frac{1}{3}x^3\right]_0^2 = \frac{8}{3} \approx 2{,}67")[:2] == (3, [])
    assert kettenfehler(r"f'(x) = 3x^2 - 6x = 3x \cdot (x - 3)")[1]
    assert kettenfehler(r"A = \left[x^3\right]_0^2 = 6")[1]
    assert kettenfehler(r"f(3) = 27 - 54 + 28 = 0")[1]


def test_ketten_mit_bekannter_funktion():
    bekannt = definitionen([r"f(x) = x^3 - 6x^2 + 9x"])
    for richtig in (r"f''(x) = 6x - 12", r"f(3) = 27 - 54 + 27 = 0", r"f'(x) = 0", r"f'(2) = -3"):
        assert not kettenfehler(richtig, bekannt)[1]
    for falsch in (r"f'(x) = x", r"f''(x) = 6x - 99", r"f'(2) = 3", r"f(-x) = f(x)"):
        assert kettenfehler(falsch, bekannt)[1]


def test_vergleiche_und_loesungen():
    bekannt = definitionen([r"f(x) = x^3 - 6x^2 + 9x"])
    assert kettenfehler(r"f''(1) = -6 < 0", bekannt)[:2] == (2, [])
    assert kettenfehler(r"f''(1) = -7 < 0", bekannt)[1] and kettenfehler(r"f''(1) > 0", bekannt)[1]
    assert loesungsfehler([r"f'(x) = 0", "x = 1", "x = 3"], bekannt) == (2, [])
    assert loesungsfehler([r"f'(x) = 0", "x = 1", "x = 4"], bekannt)[1]


def test_rechenhelfer():
    assert len(extrema(x**3 / 3 - x**2 / 40000)) == 2
    assert extrema(x**2, x, 0, 4) == []  # Randpunkte zählen nicht
    assert nullstellen(x - 1, x, -100, 100) == [1]
    assert nullstellen(1 / (x - sp.Rational(1, 200))) == []
    assert integral(sp.exp(-x), 0, sp.oo) == 1
    assert integral(sp.Abs(x), -1, 1) == 1
    assert integral(1 / x, 1, sp.oo) == sp.oo
    with pytest.raises(AssertionError):
        integral(1 / x, -1, 1)


@pytest.mark.parametrize("zeile", ["$x_1 = 0$, $x_1 = 3$", r"$x = 8\mathrm{e}^{-0{,}5x}$"])
def test_namensfehler(zeile):
    assert namensfehler(zeile) and not namensfehler("$x_1 = 0$, $x_2 = 3$, $y = 2x$")


def test_angabe_nicht_angeschnitten():
    assert _steht_in("f(x) = 1", "f(x) = 1$") and not _steht_in("f(x) = 1", "f(x) = 10") and not _steht_in("f(x) = 1", "f(x) = 1{,}5")


def test_grenzwert_der_ableitung_und_exakter_wert():
    (angabe,) = _angaben(r"$f'(x) \to \infty$ für $x \to 0^+$")
    assert _passt(Grenzfall("0^+", sp.oo, 1), angabe) and not _passt(Grenzfall("0^+", sp.oo), angabe)
    assert _nur_gerundet(sp.sqrt(2), _angaben(r"$c \approx 1{,}4$")) and not _nur_gerundet(sp.sqrt(2), _angaben(r"$c = \sqrt{2} \approx 1{,}4$"))
