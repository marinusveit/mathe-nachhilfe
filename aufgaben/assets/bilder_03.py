"""Abbildungen zu Übungssatz 03 (Graphen zuordnen).

KURVEN enthält alle gezeichneten Terme als Text in x, Schlüssel "Aufgabe_Name". So kann das
Prüfskript dieselben Terme mit sympy.sympify lesen, die hier gezeichnet werden.
"""
import matplotlib.pyplot as plt
import numpy as np

from zeichnen import achsen, speichern

KURVEN = {
    "1_f'": "-(x + 2)**2*(x - 1)/4",
    "2_A": "2 - x",                       # f'
    "2_B": "-x**3/6 + x**2 - 2",          # F
    "2_C": "-x**2/2 + 2*x",               # f
    "3_f''": "2 - x**2/2",
    "4_f": "x**3/8 - 3*x**2/8 - 9*x/8 + 19/8",
    "4_Tangente": "-3*x/2 + 5/2",
    "5_f": "x*exp(1 - x/2)",
    "5_A": "-(1 - x/2)*exp(1 - x/2)",     # -f'
    "5_B": "(1 - x/2)*exp(1 - x/2)",      # f'
    "5_C": "2 - x",                       # Gerade
    "7_r": "-(x + 2)*(x - 6)/4",
    "8_A": "3*(x**2 - 1)*exp(-x**2/2)",   # f''
    "8_B": "3*exp(-x**2/2)",              # f
    "8_C": "-3*x*exp(-x**2/2)",           # f'
    "10_f'": "3*x*(x - 2)",
}
# Ecken des Streckenzugs in Aufgabe 6
ECKEN_6 = [(0, 2), (2, 2), (4, -2), (6, 0)]


def kurve(ax, term, stil="-", von=None, bis=None, breite=1.8):
    """Zeichnet einen Term aus KURVEN, abgeschnitten am Rand des Achsenkreuzes."""
    a, b = ax.get_xlim()
    x = np.linspace(a if von is None else von, b if bis is None else bis, 1200)
    y = eval(term, {"exp": np.exp, "x": x})
    unten, oben = ax.get_ylim()
    ax.plot(x, np.where((y >= unten) & (y <= oben), y, np.nan), "k", linestyle=stil, linewidth=breite)


def text(ax, x, y, s):
    ax.text(x, y, s, bbox={"facecolor": "white", "edgecolor": "none", "pad": 1})


def _eine(name, term, xlim, ylim, beschriftung, **k):
    fig, ax = achsen(xlim, ylim, **k)
    kurve(ax, term)
    text(ax, *beschriftung)
    speichern(fig, name)


def zeichne():
    _eine("03_1", KURVEN["1_f'"], (-5, 4), (-4, 5), (-3.6, 3.4, "Graph von $f'$"))

    fig, ax = achsen((-3, 7), (-4, 5), breite=5.5, hoehe=5)
    for name, stil in (("A", ":"), ("B", "--"), ("C", "-")):
        kurve(ax, KURVEN[f"2_{name}"], stil)
    text(ax, 3.1, -1.9, "A")
    text(ax, 4.6, 3.3, "B")
    text(ax, 1.0, 2.0, "C")
    speichern(fig, "03_2")

    _eine("03_3", KURVEN["3_f''"], (-4, 4), (-4, 4), (1.3, 1.7, "Graph von $f''$"))

    fig, ax = achsen((-4, 6), (-4, 5), breite=5.5, hoehe=5)
    kurve(ax, KURVEN["4_f"])
    kurve(ax, KURVEN["4_Tangente"], "--", breite=1.2)
    ax.plot([-1, 1, 3], [3, 1, -1], "ok", markersize=4)
    text(ax, 1.2, 1.15, "$W$")
    text(ax, 5.05, 2.3, "$G_f$")
    speichern(fig, "03_4")

    fig, felder = plt.subplots(2, 2, figsize=(8, 6.4))
    for ax, (name, titel) in zip(felder.flat, (("f", "Graph von $f$"), ("A", "Graph A"), ("B", "Graph B"), ("C", "Graph C"))):
        _feld(ax, (-2, 8), (-4, 4))
        kurve(ax, KURVEN[f"5_{name}"])
        ax.set_title(titel, fontsize=11)
    fig.tight_layout()
    speichern(fig, "03_5")

    fig, ax = achsen((-1, 7), (-3, 3))
    ax.plot(*zip(*ECKEN_6), "k-o", linewidth=1.8, markersize=4)
    text(ax, 2.9, 1.1, "$G_f$")
    speichern(fig, "03_6")

    fig, ax = achsen((0, 9), (-6, 5))
    kurve(ax, KURVEN["7_r"], von=0, bis=8)
    ax.texts[0].set_text("$t$")
    ax.texts[1].set_text("$r(t)$")
    ax.texts[1].set_position((6, -4))
    speichern(fig, "03_7")

    fig, ax = achsen((-4, 4), (-4, 4), breite=6, hoehe=5.5)
    for name, stil in (("A", ":"), ("B", "-"), ("C", "--")):
        kurve(ax, KURVEN[f"8_{name}"], stil)
    text(ax, 0.55, -2.6, "A")
    text(ax, 0.55, 2.8, "B")
    text(ax, -1.6, 2.0, "C")
    speichern(fig, "03_8")

    _eine("03_10", KURVEN["10_f'"], (-3, 5), (-4, 5), (2.7, 3.4, "Graph von $f'$"))


def _feld(ax, xlim, ylim):
    """Achsenkreuz wie achsen(), aber für ein Feld einer mehrteiligen Abbildung."""
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_xticks([v for v in range(xlim[0], xlim[1]) if v])
    ax.set_yticks([v for v in range(ylim[0], ylim[1]) if v])
    ax.tick_params(labelsize=8)
    ax.grid(True, color="0.85", linewidth=0.7)
    ax.set_axisbelow(True)
    for seite in ("left", "bottom"):
        ax.spines[seite].set_position("zero")
    for seite in ("right", "top"):
        ax.spines[seite].set_visible(False)
    ax.annotate("$x$", (xlim[1], 0), xytext=(2, -12), textcoords="offset points")
    ax.annotate("$y$", (0, ylim[1]), xytext=(-14, -4), textcoords="offset points")
    ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False, markersize=4)
    ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False, markersize=4)
