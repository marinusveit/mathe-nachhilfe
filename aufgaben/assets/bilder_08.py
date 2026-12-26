"""Abbildungen zu Übungssatz 08."""
from zeichnen import achsen, speichern


def zeichne():
    fig, ax = achsen((-1, 9), (-3, 3), breite=6.0, hoehe=3.6)
    ax.plot([0, 2, 4, 6, 8], [2, 2, -2, -2, 2], "k", linewidth=1.8, marker="o", markersize=4)
    ax.annotate("Graph von $f$", (2.4, 2.2))
    speichern(fig, "08_7")
