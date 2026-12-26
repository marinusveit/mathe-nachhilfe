"""Abbildungen zu Übungssatz 11."""
from zeichnen import achsen, speichern


def zeichne():
    fig, ax = achsen((-1, 11), (-3, 5), breite=6.4, hoehe=4.2)
    ax.texts[0].set_text("$t$")
    ax.plot([0, 6, 8, 10], [4, -2, -2, 0], "k", linewidth=1.8, marker="o", markersize=4)
    ax.annotate("Graph von $r$", (2.2, 2.3))
    speichern(fig, "11_4")
