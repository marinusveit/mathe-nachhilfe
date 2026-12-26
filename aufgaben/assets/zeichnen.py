"""Zeichnet die Abbildungen der Übungssätze und Probeprüfungen nach aufgaben/assets/. Aufruf: just bilder

Jedes Modul `bilder_NN.py` in diesem Ordner legt seine Abbildungen mit `speichern(fig, name)` ab.
"""
import importlib
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patheffects import withStroke

plt.rcParams.update({"mathtext.fontset": "cm", "font.family": "serif", "font.size": 11})
ORDNER = Path(__file__).parent


def achsen(xlim, ylim, breite=5.0, hoehe=4.0, schritt_x=1, schritt_y=1):
    """Achsenkreuz durch den Ursprung mit Kästchengitter, zum Ablesen im Schwarzweißdruck."""
    fig, ax = plt.subplots(figsize=(breite, hoehe))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_xticks([v for v in np.arange(np.ceil(xlim[0]), xlim[1], schritt_x) if v])
    ax.set_yticks([v for v in np.arange(np.ceil(ylim[0]), ylim[1], schritt_y) if v])
    # Gitter von Hand ganz nach hinten, damit die Zahlen mit weißem Rand über den Kurven liegen.
    for v in ax.get_xticks():
        ax.axvline(v, color="0.85", linewidth=0.7, zorder=0)
    for v in ax.get_yticks():
        ax.axhline(v, color="0.85", linewidth=0.7, zorder=0)
    ax.set_axisbelow(False)
    for zahl in (*ax.get_xticklabels(), *ax.get_yticklabels()):
        zahl.set_path_effects([withStroke(linewidth=3, foreground="white")])
    for seite in ("left", "bottom"):
        ax.spines[seite].set_position("zero")
    for seite in ("right", "top"):
        ax.spines[seite].set_visible(False)
    ax.annotate("$x$", (xlim[1], 0), xytext=(2, -12), textcoords="offset points")
    ax.annotate("$y$", (0, ylim[1]), xytext=(-14, -4), textcoords="offset points")
    ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False, markersize=5)
    ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False, markersize=5)
    return fig, ax


def speichern(fig, name: str) -> None:
    fig.savefig(ORDNER / f"{name}.png", dpi=200, bbox_inches="tight", metadata={"Software": None})
    plt.close(fig)
    print(f"{name}.png")


if __name__ == "__main__":
    sys.path.insert(0, str(ORDNER))
    sys.modules["zeichnen"] = sys.modules["__main__"]
    for modul in sorted(ORDNER.glob("bilder_*.py")):
        importlib.import_module(modul.stem).zeichne()
