"""Figure 3: one million digits of pi in base e against the Parry measure, with a positive control."""
import json
import math
import os

import numpy as np
from _style import OI, RES, panel_label, plt, save

from betanorm.parry import Parry
from betanorm.stats import orbit_points

E = math.e
P = Parry("e")
d_pi = np.load(os.path.join(RES, "digits", "e__pi.npz"))["digits"]
d_ctrl = np.load(os.path.join(RES, "digits", "e__inv_e_minus_1.npz"))["digits"]
x_pi = orbit_points(d_pi, E)
x_ctrl = orbit_points(d_ctrl, E)
summary = {(r["base"], r["constant"]): r for r in json.load(open(os.path.join(RES, "summary.json")))}
obs = summary[("e", "pi")]["digit_freq"]
parry = summary[("e", "pi")]["parry_freq"]

fig = plt.figure(figsize=(6.0, 2.3))
gs = fig.add_gridspec(1, 3, width_ratios=[2.2, 1.1, 1.1], wspace=0.45)

ax = fig.add_subplot(gs[0])
edges = np.linspace(0, 1, 201)
hist, _ = np.histogram(x_pi, bins=edges, density=True)
ax.stairs(hist, edges, color=OI["blue"], lw=0.8, label=r"orbit of $\pi$, $N = 10^6$")
grid = np.linspace(0, 1, 2001)[:-1] + 0.00025
ax.plot(grid, [P.density(v) for v in grid], "--", color="0.1", lw=0.8, drawstyle="steps-post",
        label="Parry density")
for c in (1 / E, 2 / E):
    ax.axvline(c, color="0.6", lw=0.5)
ax.set_xlim(0, 1)
ax.set_ylim(0.5, 1.3)
ax.set_xlabel(r"$x$")
ax.set_ylabel("density")
ax.legend(frameon=False, loc="lower left")
panel_label(ax, "(a)", x=0.0, y=1.03)

ax = fig.add_subplot(gs[1])
pos = np.arange(3)
ax.bar(pos - 0.18, obs, width=0.34, color=OI["blue"], label="observed")
ax.bar(pos + 0.18, parry, width=0.34, color="white", edgecolor="0.1", hatch="////", lw=0.6, label="Parry")
for i in range(3):
    ax.text(i, max(obs[i], parry[i]) + 0.012, f"{obs[i]:.4f}\n{parry[i]:.4f}", ha="center", fontsize=5.5)
ax.set_xticks(pos, ["0", "1", "2"])
ax.set_xlabel("digit")
ax.set_ylabel("frequency")
ax.set_ylim(0, 0.66)
ax.legend(frameon=False, fontsize=6, loc="upper right", ncol=1)
panel_label(ax, "(b)", x=0.0, y=1.03)

ax = fig.add_subplot(gs[2])
hist_c, _ = np.histogram(x_ctrl, bins=edges, density=True)
ax.stairs(hist_c, edges, color=OI["vermillion"], lw=0.8)
ax.set_xlim(0, 1)
ax.set_ylim(0, 230)
ax.set_xlabel(r"$x$")
ax.text(0.04, 0.93, "control\n" + r"$x = 1/(e-1)$" + "\nall $10^6$ points\nin one bin",
        transform=ax.transAxes, va="top", fontsize=6.2)
panel_label(ax, "(c)", x=0.0, y=1.03)

peak = float(edges[np.argmax(hist_c)])
target = 1 / (E - 1)
integral = float(np.sum(hist) * (edges[1] - edges[0]))
fig.subplots_adjust(left=0.07, right=0.99, bottom=0.18, top=0.88)
save(fig, "fig3_parry_pi", """
(a) Empirical distribution of the first 10^6 orbit points T^j(pi'), j < 10^6, where pi' = pi/e^2 and T(x) = ex mod 1 (solid, 200 bins), against the Parry density of base e (dashed). Vertical lines at 1/e and 2/e. (b) Observed frequencies of the digits 0, 1, 2 among the first 10^6 base-e digits of pi (solid) and the Parry values (hatched). (c) Positive control: the periodic number 1/(e-1) = 0.111... (base e) has its whole orbit at one point, so all 10^6 orbit points fall in a single bin. Panels (a) and (b) are consistent with, but do not prove, normality of pi in base e.
""", [f"plotted frequencies equal results/summary.json: {obs} vs Parry {parry}",
      f"integral of histogram (a) = {integral:.6f}",
      f"control peak bin starts at {peak:.4f}; 1/(e-1) = {target:.6f}; inside bin: {peak <= target < peak + 0.005}",
      f"control orbit spread: max |x - 1/(e-1)| = {float(np.max(np.abs(x_ctrl - target))):.2e}"])
