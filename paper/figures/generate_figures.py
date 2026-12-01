"""Generate the schematic and exact-formula bounds for the manuscript."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, PathPatch
from matplotlib.path import Path as MplPath

OUT = Path(__file__).resolve().parent
BLUE = "#0072B2"
ORANGE = "#E69F00"
GREEN = "#009E73"
VERMILLION = "#D55E00"
PURPLE = "#CC79A7"
INK = "#28323C"
MUTED = "#65717C"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "axes.edgecolor": MUTED,
    "savefig.facecolor": "white",
    "figure.facecolor": "white",
})


def save(fig, stem):
    fig.savefig(OUT / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(OUT / f"{stem}.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def setup_schematic():
    fig, ax = plt.subplots(figsize=(8, 4.55))
    ax.set_aspect("equal")
    ax.set_xlim(-1.65, 4.55)
    ax.set_ylim(-0.9, 3.85)
    ax.axis("off")

    # Nearest-neighbor bonds on a square lattice.
    for y in range(3):
        for x in range(2):
            ax.plot([x, x + 1], [y, y], color="#9AA5AE", lw=1.5, zorder=1)
    for x in range(3):
        for y in range(2):
            ax.plot([x, x], [y, y + 1], color="#9AA5AE", lw=1.5, zorder=1)

    # Representative periodic identifications shown outside the square.
    top_wrap = MplPath([(0, 2), (0, 2.62), (2, 2.62), (2, 2)],
                       [MplPath.MOVETO, MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4])
    left_wrap = MplPath([(0, 0), (-0.92, 0), (-0.92, 2), (0, 2)],
                        [MplPath.MOVETO, MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4])
    for path in (top_wrap, left_wrap):
        ax.add_patch(PathPatch(path, fill=False, lw=1.5,
                               linestyle=(0, (3, 2)), color=GREEN, zorder=0))

    # Electron sites.
    for y in range(3):
        for x in range(3):
            ax.add_patch(Circle((x, y), 0.09, facecolor=INK,
                                edgecolor="white", lw=0.7, zorder=4))
    # Pair-correlation endpoints, shown by rings around two sites.
    for pos, color in [((0, 1), ORANGE), ((2, 1), BLUE)]:
        ax.add_patch(Circle(pos, 0.18, fill=False, edgecolor=color, lw=2.1, zorder=5))
    ax.text(-0.25, 1.0, r"$\Delta_x^\dagger$", color=ORANGE,
            ha="right", va="center", fontsize=12)
    ax.text(2.25, 1.0, r"$\Delta_y$", color=BLUE,
            ha="left", va="center", fontsize=12)

    ax.annotate(r"nearest-neighbor hopping $t$", xy=(0.48, 0.03),
                xytext=(0.48, -0.47), ha="center", va="center", color=INK,
                arrowprops=dict(arrowstyle="->", color=INK, lw=1.0))
    ax.text(-1.53, 3.25, "square-lattice torus", fontsize=11, weight="bold", ha="left")
    ax.plot([-1.5, -1.12], [2.92, 2.92], color=GREEN, lw=1.5,
            linestyle=(0, (3, 2)))
    ax.text(-1.03, 2.92, "periodic identification", va="center", fontsize=9, color=MUTED)
    ax.text(3.30, 2.65, r"local phonon $\Omega$", fontsize=10, color=PURPLE)
    ax.plot([2.08, 3.02], [2.04, 2.53], color=PURPLE, lw=1.2)
    ax.add_patch(Circle((3.08, 2.56), 0.10, facecolor="white",
                        edgecolor=PURPLE, lw=1.4))
    ax.text(3.08, 2.56, "Ω", ha="center", va="center", fontsize=7, color=PURPLE)
    ax.text(3.30, 1.92, r"equal-time pair correlation", fontsize=9.5, color=INK)
    ax.text(3.30, 1.63, r"$|\langle\Delta_x^\dagger\Delta_y\rangle|$", fontsize=12, color=INK)
    ax.text(-1.53, -0.68, "Schematic only; not to scale. The colored rings mark the two insertion sites.",
            fontsize=8.5, color=MUTED, ha="left")
    fig.tight_layout(pad=0.2)
    save(fig, "holstein_setup")


def pair_bound_figure():
    d = np.arange(1, 13, dtype=float)
    formulas = [
        (240 / 59) * (5 / 64) ** d,
        (144 / 29) * (3 / 32) ** d,
        (288 / 61) * (3 / 64) ** d,
        (1533 / 463) * (48 / 511) ** d,
    ]
    labels = ["Attractive / Mott", "Dilute", "Stronger dilute", "High temperature"]
    colors = [BLUE, ORANGE, GREEN, VERMILLION]
    styles = ["-", "--", "-.", ":"]

    fig, ax = plt.subplots(figsize=(8, 4.7))
    for values, label, color, style in zip(formulas, labels, colors, styles):
        ax.plot(d, values, label=label, color=color, linestyle=style,
                linewidth=2.2, marker="o", markersize=3.5)
    ax.set_yscale("log")
    ax.set_xlim(1, 12)
    ax.set_xticks(np.arange(1, 13, 1))
    ax.set_xlabel(r"graph distance $d_\Lambda(x,y)$")
    ax.set_ylabel("upper bound on pair-correlation magnitude")
    ax.set_title("Explicit theorem bounds (not measurements)", loc="left", fontsize=12)
    ax.grid(True, which="major", color="#D9DEE2", lw=0.7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, ncol=2, loc="upper right")
    fig.tight_layout(pad=0.5)
    save(fig, "pair_bounds")


if __name__ == "__main__":
    setup_schematic()
    pair_bound_figure()
