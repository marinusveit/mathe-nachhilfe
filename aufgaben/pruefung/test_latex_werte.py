"""Der Formelleser entscheidet über richtig und falsch, deshalb eigene Beispiele."""
import pytest
import sympy as sp

from latex_werte import Unlesbar, abgeschlossen, gleich, intervall, kettenfehler, offen, reell_ohne, sym, werte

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
])
def test_unterschied_faellt_auf(a, formel):
    assert not gleich(a, werte(formel)[0])


def test_unlesbares_ist_ein_fehler():
    with pytest.raises(Unlesbar):
        werte(r"x = \unbekannt{3}")


def test_ketten():
    assert kettenfehler(r"f'(x) = 3x^2 - 6x = 3x \cdot (x - 2) = 0") == (1, [])
    assert kettenfehler(r"A = \int_0^2 x^2\,\mathrm{d}x = \left[\frac{1}{3}x^3\right]_0^2 = \frac{8}{3} \approx 2{,}67") == (3, [])
    assert kettenfehler(r"f'(x) = 3x^2 - 6x = 3x \cdot (x - 3)")[1]
    assert kettenfehler(r"A = \left[x^3\right]_0^2 = 6")[1]
