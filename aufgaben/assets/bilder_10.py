"""Abbildung zu Übungssatz 10: Sekanten- und Tangentensteigungen."""
import numpy as np

from zeichnen import achsen, speichern


def zeichne():
    fig, ax = achsen((-1, 7.6), (-0.9, 6))
    x = np.linspace(-0.25, 6.25, 400)
    ax.plot(x, 3 * x - 0.5 * x**2, "k", linewidth=1.8)
    ax.plot([0, 2, 4, 6], [0, 4, 4, 0], "ko", markersize=5)
    for name, px, py, dx, dy in (("A", 0, 0, -10, 6), ("P", 2, 4, -9, 5), ("B", 4, 4, 9, 5), ("C", 6, 0, 10, 6)):
        ax.annotate(f"${name}$", (px, py), xytext=(dx, dy), textcoords="offset points", ha="center")
    speichern(fig, "10_3")
