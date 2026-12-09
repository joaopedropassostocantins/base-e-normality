"""Figure 5: forced zeros of the loxodromic flow on S^2 and their Hopf lift to S^3.

Everything is drawn from exact formulas; the checks verify each formula numerically.
"""
import math

import numpy as np
from _style import OI, panel_label, plt, save

W = 3.0  # rotation rate w in z -> exp(t (1 + i w)) z


def inv_stereo(z):
    """Riemann sphere: complex z -> point of S^2 (z = 0 -> south pole, infinity -> north pole)."""
    r2 = np.abs(z) ** 2
    return np.stack([2 * z.real, 2 * z.imag, r2 - 1]) / (r2 + 1)


def hopf_fiber(p, s):
    """Fibre of h(z1, z2) = (2 z1 conj(z2), |z1|^2 - |z2|^2) over p = (x, y, zc) in S^2."""
    x, y, zc = p
    if zc <= -1 + 1e-12:
        z1 = np.zeros_like(s, dtype=complex)
        z2 = np.exp(1j * s)
    else:
        a = math.sqrt((1 + zc) / 2)
        z1 = np.exp(1j * s) * a
        z2 = np.exp(1j * s) * (x - 1j * y) / (2 * a)
    return z1, z2


def hopf_map(z1, z2):
    w = 2 * z1 * np.conj(z2)
    return np.stack([w.real, w.imag, np.abs(z1) ** 2 - np.abs(z2) ** 2])


def project(z1, z2, pole, basis):
    """Stereographic projection of S^3 from the unit vector `pole` onto its orthogonal complement."""
    v = np.stack([z1.real, z1.imag, z2.real, z2.imag])
    denom = 1 - pole @ v
    return (basis @ v) / denom


fig = plt.figure(figsize=(6.0, 2.9))
checks = []

# (a) loxodromes on S^2
ax = fig.add_subplot(1, 2, 1, projection="3d")
u, v = np.mgrid[0:2 * np.pi:30j, 0:np.pi:16j]
ax.plot_wireframe(np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v), color="0.85", lw=0.3)
t = np.linspace(-4, 4, 800)
ends_ok = True
for k in range(8):
    z0 = np.exp(2j * math.pi * k / 8)
    P = inv_stereo(z0 * np.exp(t * (1 + 1j * W)))
    ax.plot(*P, color=OI["blue"], lw=0.7)
    m = 400
    d = P[:, m + 5] - P[:, m]
    ax.quiver(*P[:, m], *d, length=2.5, normalize=False, color=OI["blue"], arrow_length_ratio=0.6, lw=0.6)
    ends_ok &= P[2, 0] < -0.99 and P[2, -1] > 0.99
ax.scatter([0], [0], [-1], color=OI["vermillion"], s=14, depthshade=False)
ax.scatter([0], [0], [1], color=OI["vermillion"], marker="s", s=14, depthshade=False)
ax.text(0.15, 0, -1.25, r"source $z=0$ (index $+1$)", fontsize=6.3)
ax.text(0.15, 0, 1.12, r"sink $z=\infty$ (index $+1$)", fontsize=6.3)
ax.set_box_aspect((1, 1, 1))
ax.set_axis_off()
ax.view_init(elev=12, azim=-60)
panel_label(ax, "(a)", x=0.02, y=0.95, three_d=True)
checks.append(f"each loxodrome runs from near the south pole to near the north pole: {bool(ends_ok)}")

# (b) Hopf fibres projected to R^3
ax = fig.add_subplot(1, 2, 2, projection="3d")
s = np.linspace(0, 2 * math.pi, 400)
bases = [("north", (0.0, 0.0, 1.0)), ("south", (0.0, 0.0, -1.0))]
lat = math.radians(30)
bases += [(f"lat{k}", (math.cos(lat) * math.cos(2 * math.pi * k / 24),
                       math.cos(lat) * math.sin(2 * math.pi * k / 24), math.sin(lat))) for k in range(24)]
fibers = {name: hopf_fiber(p, s) for name, p in bases}
# projection pole: a point on the fibre over b = (latitude -30 deg, longitude 0), which is not drawn;
# its fibre becomes a line, and every drawn fibre stays a bounded circle
b = (math.cos(-lat), 0.0, math.sin(-lat))
zb1, zb2 = hopf_fiber(b, np.array([0.0]))
best = np.array([zb1.real[0], zb1.imag[0], zb2.real[0], zb2.imag[0]])
best_gap = min(float(np.min(1 - best @ np.stack([f[0].real, f[0].imag, f[1].real, f[1].imag])))
               for f in fibers.values())
q, _ = np.linalg.qr(np.column_stack([best, np.eye(4)[:, :3]]))
basis = q[:, 1:4].T
err_norm = err_map = 0.0
for name, p in bases:
    z1, z2 = fibers[name]
    err_norm = max(err_norm, float(np.max(np.abs(np.abs(z1) ** 2 + np.abs(z2) ** 2 - 1))))
    err_map = max(err_map, float(np.max(np.abs(hopf_map(z1, z2) - np.array(p)[:, None]))))
    X = project(z1, z2, best, basis)
    if name == "north":
        ax.plot(*X, color=OI["vermillion"], lw=1.4, label="fibre over the sink")
    elif name == "south":
        ax.plot(*X, color=OI["vermillion"], lw=1.4, ls="--", label="fibre over the source")
    else:
        ax.plot(*X, color=OI["green"], lw=0.6, label="fibres over a parallel" if name == "lat0" else None)
ax.set_box_aspect((1, 1, 1))
ax.set_axis_off()
ax.view_init(elev=25, azim=-50)
ax.legend(frameon=False, fontsize=6.3, loc="lower center", bbox_to_anchor=(0.5, -0.08))
panel_label(ax, "(b)", x=0.02, y=0.95, three_d=True)
checks += [f"max | |z1|^2 + |z2|^2 - 1 | on all fibres = {err_norm:.1e} (tolerance 1e-12)",
           f"max | h(fibre) - base point | = {err_map:.1e} (tolerance 1e-12)",
           f"projection pole: min (1 - <pole, x>) over drawn fibres = {best_gap:.3f} (> 0 keeps circles finite)"]

fig.subplots_adjust(left=0.0, right=1.0, bottom=0.05, top=0.98, wspace=0.0)
save(fig, "fig5_hopf", """
(a) The flow z -> exp(t(1 + 3i)) z on the Riemann sphere, drawn by inverse stereographic projection for eight starting points on the unit circle. It has exactly two zeros, a source at z = 0 and a sink at z = infinity; their indices add up to the Euler characteristic 2, as the hairy ball theorem requires. (b) Under the Hopf map S^3 -> S^2, h(z1, z2) = (2 z1 conj(z2), |z1|^2 - |z2|^2), every point of S^2 lifts to a circle (shown after stereographic projection of S^3 to R^3): the two poles lift to two linked circles and a parallel at latitude 30 degrees lifts to a torus of circles (24 fibres drawn; projection from a point on the fibre over latitude -30 degrees). In C^2 the flow becomes (z1, z2) -> (mu z1, mu^(-1) z2) with mu^2 = exp(t(1 + iw)); it has a fixed ray only when mu is a positive real number, so with rotation (w != 0) no point is fixed for t not in 4 pi Z / w, while for a real base (w = 0) the two circles stay fixed.
""", checks)
