"""Figure 1: spiral (multiplication by e), circle (free spiral), interval (pruned spiral)."""
import math

import numpy as np
from _style import OI, panel_label, plt, save

from betanorm.parry import Parry
from free_spiral import fractional_parts

fig, axs = plt.subplots(1, 3, figsize=(6.0, 2.15), gridspec_kw={"width_ratios": [1, 1, 1.25]})

# (a) logarithmic spiral r = e^(theta / 2 pi)
ax = axs[0]
th = np.linspace(0, 6 * math.pi, 1500)
r = np.exp(th / (2 * math.pi))
ax.plot(r * np.cos(th), r * np.sin(th), color=OI["blue"])
k = np.arange(0, 4)
ax.plot(np.exp(k), np.zeros_like(k, dtype=float), "o", ms=3.5, color=OI["vermillion"])
offsets = {0: (-5, -9), 1: (2, 5), 2: (0, -10), 3: (0, -10)}
for kk in k:
    ax.annotate(f"$e^{{{kk}}}$" if kk else "$1$", (math.e ** kk, 0), xytext=offsets[int(kk)],
                textcoords="offset points", ha="center", fontsize=6.5)
ax.text(0.5, -0.04, r"each turn: $r \mapsto e\,r$", transform=ax.transAxes, ha="center",
        va="top", fontsize=7)
ax.set_aspect("equal")
ax.axis("off")
panel_label(ax, "(a)", x=0.0, y=1.0)

# (b) free spiral on the circle
ax = axs[1]
t = np.linspace(0, 2 * math.pi, 400)
ax.plot(np.cos(t), np.sin(t), color="0.6", lw=0.6)
u_e = fractional_parts("e", "pi", 60)
u_phi = fractional_parts("phi", "1", 60)[5:]  # n = 6..60
ang_e = 2 * math.pi * u_e
ang_phi = 2 * math.pi * u_phi
ax.plot(np.cos(ang_e), np.sin(ang_e), "o", ms=2.6, mfc="none", mec=OI["blue"], mew=0.7,
        label=r"$e^n\pi\ \mathrm{mod}\ 1$")
ax.plot(1.15 * np.cos(ang_phi), 1.15 * np.sin(ang_phi), "s", ms=2.6, color=OI["vermillion"],
        label=r"$\varphi^n\ \mathrm{mod}\ 1$")
ax.set_aspect("equal")
ax.set_xlim(-1.3, 1.35)
ax.set_ylim(-1.3, 1.3)
ax.axis("off")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.22), ncol=2, frameon=False, handletextpad=0.3,
          columnspacing=0.8)
panel_label(ax, "(b)", x=0.0, y=1.0)

# (c) pruned spiral: Parry density in base e
ax = axs[2]
P = Parry("e")
x = np.linspace(0, 1, 2001)[:-1] + 0.00025
h = np.array([P.density(v) for v in x])
ax.plot(x, h, color=OI["green"], drawstyle="steps-post")
ax.fill_between(x, 0, h, step="post", color=OI["green"], alpha=0.15, lw=0)
for c in (1 / math.e, 2 / math.e):
    ax.axvline(c, color="0.3", ls="--", lw=0.6)
for lab, (a, b) in zip("012", [(0, 1 / math.e), (1 / math.e, 2 / math.e), (2 / math.e, 1)]):
    ax.text((a + b) / 2, 1.32, f"digit {lab}", ha="center", fontsize=6.5)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1.45)
ax.set_xlabel("$x$")
ax.set_ylabel("Parry density $h(x)$")
panel_label(ax, "(c)", x=-0.2, y=1.0)

area = float(np.sum(h) * (x[1] - x[0]))
phi_ok = all(min(v, 1 - v) < 1e-3 for v in fractional_parts("phi", "1", 60)[19:])
fig.tight_layout(w_pad=0.6)
save(fig, "fig1_spiral_circle_interval", """
(a) Multiplication by e is one turn of the logarithmic spiral r = e^(theta/2pi): each turn multiplies the radius by e, one nat of growth. (b) Keeping only fractional parts: e^n*pi mod 1 (circles, n = 1,...,60) spreads around the circle, while phi^n mod 1 (squares, drawn slightly outside, n = 6,...,60) collapses to 0. (c) Removing a digit at each turn: the orbit of the beta-transformation T(x) = ex mod 1 lives on [0,1) with the Parry density; dashed lines at 1/e and 2/e separate the digits 0, 1, 2.
""", [f"area under h = {area:.6f} (target 1, tolerance 1e-3 for the grid)",
      f"phi^n within 1e-3 of an integer for n >= 20: {phi_ok}"])
