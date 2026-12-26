"""Abbildung zu Übungssatz 18 (Wertebereich). KURVEN: gezeichnete Terme als Text in x."""
from bilder_03 import kurve, text
from zeichnen import achsen, speichern

KURVEN = {"2_f": "(x - 1)**2/2 - 3"}
# Definitionsbereich in Aufgabe 2: links offen, rechts abgeschlossen
D_2 = (-3, 3)


def zeichne():
    fig, ax = achsen((-4, 5), (-4, 6), breite=5, hoehe=5.2)
    kurve(ax, KURVEN["2_f"], von=D_2[0], bis=D_2[1])
    ax.plot(-3, 5, "o", markerfacecolor="white", markeredgecolor="k", markersize=7, zorder=5)
    ax.plot(3, -1, "ok", markersize=6)
    text(ax, -1.6, 2.2, "$G_f$")
    speichern(fig, "18_2")
