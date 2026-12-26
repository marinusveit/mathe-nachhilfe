"""Abbildungen zu Übungssatz 04 (Graphentransformationen). KURVEN: gezeichnete Terme als Text in x."""
from bilder_03 import kurve, text
from zeichnen import achsen, speichern

KURVEN = {
    "3_f": "x**2",
    "3_g": "3 - 2*(x - 2)**2",
    "6_f": "x**3/8 - 3*x/2 + 1",
}


def zeichne():
    fig, ax = achsen((-3, 5), (-5, 5), breite=5, hoehe=5.5)
    kurve(ax, KURVEN["3_f"], "--")
    kurve(ax, KURVEN["3_g"])
    ax.plot([1, 2, 3], [1, 3, 1], "ok", markersize=4)
    text(ax, -2.75, 3.3, "$G_f$")
    text(ax, 3.45, 0.3, "$G_g$")
    text(ax, 2.1, 3.2, "$S$")
    speichern(fig, "04_3")

    fig, ax = achsen((-5, 5), (-3, 5), breite=5.5, hoehe=4.5)
    kurve(ax, KURVEN["6_f"])
    ax.plot([-2, 0, 2], [3, 1, -1], "ok", markersize=4)
    text(ax, -2.2, 3.3, "$H$")
    text(ax, 0.2, 1.15, "$W$")
    text(ax, 1.85, -1.7, "$T$")
    text(ax, 4.2, 3.0, "$G_f$")
    speichern(fig, "04_6")
