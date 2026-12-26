"""Abbildungen zum Übungssatz 13."""
import numpy as np

from zeichnen import achsen, speichern


def zeichne():
    fig, ax = achsen((-4, 9), (-4, 6), breite=6.5, hoehe=5.0)
    ax.set_aspect("equal")
    t = np.linspace(-2, 4, 400)  # y-Werte, damit die Kurve am linken Rand glatt bleibt
    ax.plot((t + 2) ** 2 / 4 - 2, t, "k", linewidth=1.8)
    ax.plot([-2, 7], [-2, 4], "ok", markersize=5)
    ax.text(4.1, 3.35, "$G_f$")
    speichern(fig, "13_4")
