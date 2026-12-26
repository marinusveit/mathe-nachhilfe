"""Abbildungen zu Satz 12: Gebrochen-rationale Funktionen."""
import numpy as np

from zeichnen import achsen, speichern


def _aeste(ax, f, pol, xlim, ylim):
    for a, b in ((xlim[0], pol - 1e-3), (pol + 1e-3, xlim[1])):
        x = np.linspace(a, b, 4000)
        y = f(x)
        y[(y < ylim[0]) | (y > ylim[1])] = np.nan
        ax.plot(x, y, "k", linewidth=1.8)


def _zahlen(ax, rechts):
    """Achsenzahlen mit weißem Grund, damit Gitter und Asymptoten sie nicht durchstreichen."""
    grund = {"facecolor": "white", "edgecolor": "none", "pad": 0.6}
    for v in ax.get_xticks():
        ax.annotate(f"${v:g}$", (v, 0), xytext=(0, -7), textcoords="offset points", ha="center", va="top", bbox=grund)
    for v in ax.get_yticks():
        seite = 1 if v in rechts else -1
        ax.annotate(f"${v:g}$", (0, v), xytext=(7 * seite, 0), textcoords="offset points",
                    ha="left" if seite == 1 else "right", va="center", bbox=grund)
    ax.tick_params(labelbottom=False, labelleft=False)


def zeichne():
    fig, ax = achsen((-6, 8), (-8, 12), hoehe=5.6, schritt_y=2)
    _aeste(ax, lambda x: (x**2 + 3) / (x - 1), 1, (-5, 7), (-8, 12))
    ax.plot([1, 1], [-8, 12], "k--", linewidth=1)
    ax.plot([-6, 8], [-5, 9], "k--", linewidth=1)
    ax.plot([-1, 3], [-2, 6], "ko", markersize=4)
    ax.annotate("$H$", (-1, -2), xytext=(-4, -14), textcoords="offset points")
    ax.annotate("$T$", (3, 6), xytext=(-3, 7), textcoords="offset points")
    _zahlen(ax, rechts={-2})
    speichern(fig, "12_5")

    fig, ax = achsen((-8, 6), (-5, 8), hoehe=4.7)
    _aeste(ax, lambda x: (2 * x - 2) / (x + 2), -2, (-8, 6), (-5, 8))
    ax.plot([-2, -2], [-5, 8], "k--", linewidth=1)
    ax.plot([-8, 6], [2, 2], "k--", linewidth=1)
    ax.plot([1, 0], [0, -1], "ko", markersize=4)
    ax.annotate("$N$", (1, 0), xytext=(2, 6), textcoords="offset points")
    ax.annotate("$S$", (0, -1), xytext=(6, -9), textcoords="offset points")
    _zahlen(ax, rechts={-5, -4, -3, -2})
    speichern(fig, "12_6")
