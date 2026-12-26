"""Abbildungen zum Übungssatz 06."""
import numpy as np

from zeichnen import achsen, speichern


def zeichne():
    fig, ax = achsen((-4, 4), (-4, 5))
    x = np.linspace(-4, 4, 801)
    for a, stil, name, ort in ((-0.5, "-", "I", (0.25, 3.25)), (0.5, "--", "II", (3.35, 3.5)), (1, ":", "III", (1.95, 4.35))):
        y = a * x**2 - 4 * a + 1
        sichtbar = (y > -4) & (y < 5)
        ax.plot(np.where(sichtbar, x, np.nan), np.where(sichtbar, y, np.nan), "k", linestyle=stil, linewidth=1.8)
        ax.text(*ort, name)
    ax.set_xticks([-3, -2, 2, 3])  # an den Stellen -1 und 1 läge die Kurve auf der Beschriftung
    for beschriftung, wert in zip(ax.get_yticklabels(), ax.get_yticks()):
        beschriftung.set_verticalalignment("bottom" if wert > 0 else "top")
    ax.vlines([-1, 1], -4, 5, color="0.85", linewidth=0.7, zorder=0)
    speichern(fig, "06_4")
