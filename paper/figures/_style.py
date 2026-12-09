"""Shared style and paths for the paper figures (run scripts from the repository root)."""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
OUT = os.path.join(ROOT, "paper", "figures")
RES = os.path.join(ROOT, "results")

# Okabe-Ito palette (colour-blind safe); series are also separated by line style or marker
OI = {"black": "#000000", "orange": "#E69F00", "sky": "#56B4E9", "green": "#009E73",
      "yellow": "#F0E442", "blue": "#0072B2", "vermillion": "#D55E00", "purple": "#CC79A7"}

plt.rcParams.update({
    "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8, "legend.fontsize": 7,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "mathtext.fontset": "cm",
    "font.family": "serif", "font.serif": ["DejaVu Serif"], "axes.linewidth": 0.6,
    "lines.linewidth": 0.9, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
    "pdf.fonttype": 42,
})


def panel_label(ax, s, x=-0.08, y=1.04, three_d=False):
    if three_d:
        ax.text2D(x, y, s, transform=ax.transAxes, fontsize=9, fontweight="bold")
    else:
        ax.text(x, y, s, transform=ax.transAxes, fontsize=9, fontweight="bold", va="bottom")


def save(fig, name, caption, checks):
    fig.savefig(os.path.join(OUT, f"{name}.pdf"))
    fig.savefig(os.path.join(OUT, f"{name}.png"), dpi=300)
    with open(os.path.join(OUT, f"{name}_caption.txt"), "w") as fh:
        fh.write(caption.strip() + "\n")
    print(f"{name}: saved")
    for c in checks:
        print("  check:", c)
