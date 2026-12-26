"""Abbildungen zum Übungssatz 07."""
import matplotlib.pyplot as plt
import numpy as np

from zeichnen import achsen, speichern


def rechteck_unter_parabel():
    fig, ax = achsen((-5, 5), (-2, 14), schritt_y=2)
    x = np.linspace(-3.74, 3.74, 400)
    ax.plot(x, 12 - x**2, "k", linewidth=1.8)
    u = 1.5
    ax.fill([-u, u, u, -u], [0, 0, 12 - u**2, 12 - u**2], facecolor="0.88", edgecolor="k", linestyle="--", linewidth=1.3)
    ax.plot(u, 12 - u**2, "ok", markersize=4)
    ax.text(u + 0.2, 12 - u**2 + 0.3, "$P(u\\mid f(u))$")
    ax.text(3.15, 4.3, "$G_f$")
    for beschriftung in ax.get_yticklabels():
        beschriftung.set_verticalalignment("bottom")
    speichern(fig, "07_2")


def glasscheibe():
    fig, ax = achsen((0, 92), (0, 70), schritt_x=10, schritt_y=10)
    ax.plot([0, 80, 80, 60, 0, 0], [0, 0, 50, 60, 60, 0], "k", linewidth=1.8)
    ax.plot([60, 80, 80], [60, 60, 50], "k:", linewidth=1.3)
    ax.fill([0, 70, 70, 0], [0, 0, 55, 55], facecolor="0.88", edgecolor="k", linestyle="--", linewidth=1.3)
    ax.plot(70, 55, "ok", markersize=4)
    ax.text(64, 49, "$P$")
    speichern(fig, "07_5")


def zylinder_im_kegel():
    fig, ax = plt.subplots(figsize=(3.6, 4.0))
    ax.plot([-6, 6, 0, -6], [0, 0, 12, 0], "k", linewidth=1.8)
    r, h = 3, 6
    ax.fill([-r, r, r, -r], [0, 0, h, h], facecolor="0.88", edgecolor="k", linestyle="--", linewidth=1.3)
    ax.plot([0, 0], [0, 12], "k-.", linewidth=0.8)
    pfeil = {"arrowstyle": "<->", "linewidth": 0.8}
    ax.annotate("", (0, -0.7), (6, -0.7), arrowprops=pfeil)
    ax.text(3, -0.95, "$6$", ha="center", va="top")
    ax.annotate("", (-6.7, 0), (-6.7, 12), arrowprops=pfeil)
    ax.text(-7.0, 6, "$12$", ha="right", va="center")
    ax.annotate("", (0, 2), (r, 2), arrowprops=pfeil)
    ax.text(r / 2, 2.2, "$r$", ha="center")
    ax.annotate("", (-1.6, 0), (-1.6, h), arrowprops=pfeil)
    ax.text(-1.4, 3, "$h$", va="center")
    ax.set_xlim(-8.5, 6.5)
    ax.set_ylim(-2.2, 12.4)
    ax.set_aspect("equal")
    ax.axis("off")
    speichern(fig, "07_8")


def zeichne():
    rechteck_unter_parabel()
    glasscheibe()
    zylinder_im_kegel()
