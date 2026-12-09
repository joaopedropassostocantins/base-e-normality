"""Figure 4: LIL-normalized digit fluctuations (base e) and discrepancy decay (16 series).

Panel (a) needs full trajectories, which results/ does not store. They are recomputed with
exactly the configuration of scripts/lil_study.py and cached in paper/figures/data/
(about 3.5 minutes per series). Rerun the script until it reports that all series are cached.
"""
import hashlib
import json
import math
import os
import random
import sys
from multiprocessing import Pool

import numpy as np
from _style import OI, OUT, RES, panel_label, plt, save

import gmpy2
from betanorm.constants import value
from betanorm.engine import BlockExpander, normalize
from betanorm.parry import Parry

N = 4_000_000
N_MIN = 10_000
DATA = os.path.join(OUT, "data")
SERIES = ["pi", "random00", "random01"]


def compute(label):
    path = os.path.join(DATA, f"fig4_e_{label}.npz")
    if os.path.exists(path):
        return label, "cached"
    ex = BlockExpander("e", N, block=512)
    if label.startswith("random"):
        X = gmpy2.mpz(random.Random(f"lil-e-{label}").getrandbits(ex.P0))
    else:
        y, _ = normalize(value(label, ex.P0), "e", ex.P0)
        X = ex.fixed(y)
    d = ex.digits(X, N)
    mu0 = list(Parry("e").cylinders(1).values())[0]
    S = np.cumsum((d == 0).astype(np.float64)) - np.arange(1, N + 1) * mu0
    Ns = np.arange(1, N + 1, dtype=float)
    sel = Ns >= N_MIN
    norm = np.sqrt(2 * Ns[sel] * np.log(np.log(Ns[sel])))
    M0 = float(np.max(np.abs(S[sel]) / norm))  # exact maximum over every N
    idx = np.unique(np.logspace(math.log10(N_MIN), math.log10(N), 2000).astype(int)) - 1
    np.savez_compressed(path, N=idx + 1, S=S[idx], M0=M0,
                        sha_first_million=hashlib.sha256(d[:1_000_000].tobytes()).hexdigest())
    return label, "computed"


def main():
    os.makedirs(DATA, exist_ok=True)
    todo = [s for s in SERIES if not os.path.exists(os.path.join(DATA, f"fig4_e_{s}.npz"))]
    if todo:
        with Pool(2) as pool:
            for lab, status in pool.imap_unordered(compute, todo[:2]):
                print(lab, status, flush=True)
        if len(todo) > 2:
            print("rerun the script to compute the remaining series")
            return

    recs = [json.loads(line) for line in open(os.path.join(RES, "lil.jsonl"))]
    sig2_e = float(np.mean([r["sigma2_batch"] for r in recs if r["base"] == "e"], axis=0)[0])
    M_stored = {r["label"]: r["M"][0] for r in recs if r["base"] == "e"}
    sha_ref = [l.split()[0] for l in open(os.path.join(RES, "digits", "SHA256SUMS")) if "e__pi.npz" in l][0]

    fig, axs = plt.subplots(1, 2, figsize=(6.0, 2.4))
    ax = axs[0]
    styles = {"pi": ("-", OI["blue"], r"$\pi$"), "random00": (":", OI["orange"], "random real 1"),
              "random01": ("--", OI["green"], "random real 2")}
    checks = []
    for lab in SERIES:
        z = np.load(os.path.join(DATA, f"fig4_e_{lab}.npz"))
        Nn = z["N"].astype(float)
        R = z["S"] / np.sqrt(2 * sig2_e * Nn * np.log(np.log(Nn)))
        ls, col, name = styles[lab]
        ax.plot(Nn, R, ls=ls, color=col, label=name)
        ratio = float(z["M0"]) / math.sqrt(sig2_e)
        stored = M_stored[lab] / math.sqrt(sig2_e)
        checks.append(f"{lab}: max |R_0| = {ratio:.9f}, from results/lil.jsonl {stored:.9f}, "
                      f"agree < 1e-6: {abs(ratio - stored) < 1e-6}")
        if lab == "pi":
            checks.append(f"pi first 10^6 digits hash equals SHA256SUMS: {str(z['sha_first_million']) == sha_ref}")
    for s in (1, -1):
        ax.axhline(s, color="0.2", ls="--", lw=0.6)
    ax.axhline(0, color="0.7", lw=0.4)
    ax.set_xscale("log")
    ax.set_xlim(N_MIN, N)
    ax.set_ylim(-1.3, 1.8)
    ax.set_xlabel("$N$ (digits)")
    ax.set_ylabel(r"$R_0(N)$")
    ax.legend(frameon=False, fontsize=6.3, loc="upper center", ncol=3, columnspacing=0.8, handlelength=1.6)
    panel_label(ax, "(a)", x=0.0, y=1.03)

    ax = axs[1]
    marks = {"e": "o", "pi": "s", "phi": "^", "sqrt5": "D"}
    cols = {"e": OI["blue"], "pi": OI["orange"], "phi": OI["green"], "sqrt5": OI["purple"]}
    names = {"e": "$e$", "pi": r"$\pi$", "phi": r"$\varphi$", "sqrt5": r"$\sqrt{5}$"}
    seen = set()
    for r in recs:
        cp = np.array(r["checkpoints"], dtype=float)
        ks = np.array(r["ks"])
        ls = "-" if r["kind"] == "constant" else ":"
        lab = None if r["base"] in seen else f"base {names[r['base']]}"
        seen.add(r["base"])
        ax.loglog(cp, ks, ls=ls, marker=marks[r["base"]], ms=1.8, markevery=6, color=cols[r["base"]],
                  lw=0.7, label=lab)
    ref = np.array([1e3, 4e6])
    ax.loglog(ref, 1.0 / np.sqrt(ref), "--", color="0.1", lw=0.8, label=r"slope $-1/2$")
    ax.set_xlabel("$N$")
    ax.set_ylabel(r"discrepancy $D_N$")
    ax.legend(frameon=False, fontsize=6.3, loc="lower left", ncol=2)
    panel_label(ax, "(b)", x=0.0, y=1.03)
    fig.tight_layout(w_pad=1.2)
    save(fig, "fig4_lil", """
(a) Normalized fluctuation R_0(N) = (count_0(N) - N mu_0) / sqrt(2 sigma_0^2 N log log N) of the digit 0 among the first N base-e digits of pi (solid) and of two random reals (dotted, dashed), for 10^4 <= N <= 4*10^6; mu_0 is the Parry frequency and sigma_0^2 a batch-means estimate pooled over four series. Dashed lines mark the bound of the law of the iterated logarithm. (b) Kolmogorov-Smirnov discrepancy D_N between the first N orbit points and the Parry distribution for 16 series (constants solid, random reals dotted) in the bases e, pi, phi and sqrt(5); the dashed line has slope -1/2. At this scale no difference is detectable between constants and random reals, or between algebraic and transcendental bases.
""", checks)


if __name__ == "__main__":
    sys.exit(main())
