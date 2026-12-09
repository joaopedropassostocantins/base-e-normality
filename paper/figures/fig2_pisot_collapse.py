"""Figure 2: Pisot collapse of phi^n versus dispersion of e^n * pi (free spiral)."""
import json
import math
import os

import mpmath
import numpy as np
from _style import OI, RES, panel_label, plt, save

from free_spiral import fractional_parts, ks_uniform

NMAX = 200
mpmath.mp.prec = int(NMAX * math.log2(math.e)) + 400
phi = (1 + mpmath.sqrt(5)) / 2


def dist_to_int(v):
    return float(abs(v - mpmath.nint(v)))


n = np.arange(1, NMAX + 1)
d_phi = np.array([dist_to_int(phi ** k) for k in n])
d_epi = np.array([dist_to_int(mpmath.e ** k * mpmath.pi) for k in n])
theory = np.array([float(phi ** (-int(k))) for k in n])
rel_err = float(np.max(np.abs(d_phi[1:] - theory[1:]) / theory[1:]))  # ||phi^n|| = phi^(-n) for n >= 2

fig, axs = plt.subplots(1, 2, figsize=(6.0, 2.3))
ax = axs[0]
ax.semilogy(n, d_epi, "o", ms=1.8, mfc="none", mec=OI["blue"], mew=0.5, label=r"$(\beta, x) = (e, \pi)$")
ax.semilogy(n, d_phi, "s", ms=1.6, color=OI["vermillion"], label=r"$(\beta, x) = (\varphi, 1)$")
ax.semilogy(n, theory, "--", color="0.2", lw=0.7, label=r"$\varphi^{-n}$")
ax.set_xlabel("$n$")
ax.set_ylabel(r"$\Vert \beta^n x \Vert$ (distance to $\mathbb{Z}$)")
ax.set_xlim(0, NMAX)
ax.legend(frameon=False, loc="lower left")
panel_label(ax, "(a)", x=0.0, y=1.03)

ax = axs[1]
N = 20000
ref = json.load(open(os.path.join(RES, "free_spiral.json")))
pairs = [("e", "pi", "-", OI["blue"]), ("e", "1", "--", OI["green"]),
         ("pi", "e", "-.", OI["orange"]), ("phi", "pi", ":", OI["purple"])]
names = {"e": "e", "pi": r"\pi", "phi": r"\varphi", "1": "1"}
checks = [f"max relative error of ||phi^n|| against phi^(-n), 2 <= n <= {NMAX}: {rel_err:.2e} (tolerance 1e-10)"]
edges = np.linspace(0, 1, 21)
for b, x, ls, col in pairs:
    u = fractional_parts(b, x, N)
    hist, _ = np.histogram(u, bins=edges, density=True)
    ax.stairs(hist, edges, ls=ls, color=col, lw=0.9, label=rf"$({names[b]}, {names[x]})$")
    ks = ks_uniform(u)
    stored = ref[f"{b}|{x}"]["ks_uniform"]
    checks.append(f"KS({b},{x}) = {ks:.5f}, stored {stored:.5f}, agree to 3 decimals: {abs(ks - stored) < 5e-4}")
ax.axhline(1, color="0.2", lw=0.6)
ax.set_ylim(0.85, 1.15)
ax.set_xlim(0, 1)
ax.set_xlabel(r"$\beta^n x$ mod 1,  $n \leq 20\,000$")
ax.set_ylabel("density")
ax.legend(frameon=False, ncol=2, loc="upper center", fontsize=6.5)
panel_label(ax, "(b)", x=0.0, y=1.03)
fig.tight_layout(w_pad=1.0)
save(fig, "fig2_pisot_collapse", """
(a) Distance from beta^n x to the nearest integer, computed with about 690 bits of precision. For the Pisot number phi, phi^n approaches an integer exponentially fast (dashed line: phi^(-n), exact for n >= 2 because phi^n + (-1/phi)^n is a Lucas number); for base e, e^n*pi shows no such approach. (b) Histograms (20 bins) of beta^n x mod 1 for n <= 20,000 and four pairs (base, starting point), against the uniform density (solid horizontal line). The data are consistent with uniform distribution; equidistribution of e^n*pi mod 1 remains an open problem.
""", checks)
