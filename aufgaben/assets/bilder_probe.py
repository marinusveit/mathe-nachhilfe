"""Abbildungen der Probeprüfungen."""
import numpy as np

from zeichnen import achsen, speichern


def zeichne():
    fig, ax = achsen((-3, 5), (-3, 4))
    x = np.linspace(-3, 5, 400)
    y = 0.5 * (x + 1) * (x - 3)
    ax.plot(x[y < 4], y[y < 4], "k", linewidth=1.8)
    ax.annotate("Graph von $f'$", (4.05, 2.7), xytext=(2.0, 3.2))
    speichern(fig, "probe3_a1")
