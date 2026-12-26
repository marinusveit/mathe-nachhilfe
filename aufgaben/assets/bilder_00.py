"""Abbildungen zu Übungssatz 00: Operatoren im Abitur."""
import numpy as np

from zeichnen import achsen, speichern


def zeichne():
    fig, ax = achsen((-0.6, 9), (-0.6, 6))
    t = np.linspace(0, 8, 400)
    ax.plot(t, t**3 / 8 - 1.5 * t**2 + 4.5 * t + 1, "k", linewidth=1.8)
    ax.plot([2, 4, 6], [5, 3, 1], "ko", markersize=5)
    for name, x, y, dx, dy in (("H", 2, 5, 0, 8), ("W", 4, 3, 7, 5), ("T", 6, 1, 0, -17)):
        ax.annotate(f"${name}$", (x, y), xytext=(dx, dy), textcoords="offset points", ha="center")
    ax.texts[0].set_text("$t$")
    ax.texts[1].set_text("$V(t)$")
    ax.texts[1].set_position((-26, -4))
    speichern(fig, "00_3")

    fig, ax = achsen((-5, 5), (-1, 4), hoehe=2.8)
    x = np.linspace(-4, 4, 400)
    ax.plot(x, 6 / (x**2 + 2), "k", linewidth=1.8)
    ax.plot([-2, -1, 0, 1, 2], [1, 2, 3, 2, 1], "ko", markersize=4)
    ax.annotate("$H$", (0, 3), xytext=(9, 6), textcoords="offset points")
    speichern(fig, "00_8")

    fig, ax = achsen((-0.5, 3), (-0.5, 3), breite=3.4, hoehe=3.4)
    w = np.linspace(0, np.pi / 2, 200)
    ax.fill_between(2 * np.cos(w), 2 * np.sin(w), color="0.8")
    ax.plot(2 * np.cos(w), 2 * np.sin(w), "k", linewidth=1.8)
    speichern(fig, "00_10")
