"""Abbildungen der Probeprüfungen."""
import numpy as np

from zeichnen import achsen, speichern


def zeichne():
    fig, ax = achsen((-3, 5), (-3, 4))
    x = np.linspace(-3, 5, 400)
    y = 0.5 * (x + 1) * (x - 3)
    ax.plot(x[y < 4], y[y < 4], "k", linewidth=1.8)
    ax.annotate("Graph von $f'$", (1.6, 3.2))
    speichern(fig, "probe3_a1")

    fig, ax = achsen((-0.5, 12.6), (-0.4, 5.6), breite=7.2, hoehe=3.6)
    x = np.linspace(0, 12, 400)
    ax.plot(x, 4 * (x + 1) * np.exp(-0.5 * x), "k", linewidth=1.8)
    ax.annotate("$G_f$", (2.6, 4.1))
    speichern(fig, "probe1_b1")

    fig, ax = achsen((-0.6, 9.6), (-2.6, 8.4), breite=5.4, hoehe=5.6)
    x = np.linspace(1e-6, 9, 600)
    ax.plot(x, x * (2 - np.log(x)), "k", linewidth=1.8)
    ax.plot(x, np.exp(2) - x, "k--", linewidth=1.4)
    ax.annotate("$G_f$", (0.45, 2.0))
    ax.annotate("$t$", (3.2, 4.6))
    ax.plot([np.e, np.exp(2)], [np.e, 0], "ko", markersize=4)
    speichern(fig, "probe3_b1e")
