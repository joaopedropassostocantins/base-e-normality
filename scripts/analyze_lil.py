"""
Analysis of results/lil.jsonl (see lil_study.py).

1. sigma_d^2 per base and digit: pooled batch-means estimate over all runs
   of the base (named constants and random reals).
2. LIL ratio R_d = M_d / sigma_d. By the functional central limit theorem
   for the beta-shift with the Parry measure, the digit counts behave like
   sigma_d times a Brownian motion, so the null distribution of R_d over
   N in [1e4, n] is simulated with Gaussian random walks of the same length.
3. Decay exponent gamma: least-squares slope of log D_N against log N for
   N >= 1e4 (gamma = -1/2 for square-root decay).

Output: results/lil_summary.json and results/lil_summary.md
"""
from __future__ import annotations

import json
import math
import os
import sys
from collections import defaultdict

import numpy as np

RES = sys.argv[1] if len(sys.argv) > 1 else "results"
N_MIN = 10_000
SIM_REPS = 200
ALGEBRAIC = {"phi": "algebraic (Pisot)", "sqrt5": "algebraic (not Pisot)",
             "e": "transcendental", "pi": "transcendental"}


def simulate_null(n, reps, seed=20261206):
    rng = np.random.default_rng(seed)
    Ns = np.arange(1, n + 1, dtype=float)
    sel = Ns >= N_MIN
    norm = np.sqrt(2 * Ns[sel] * np.log(np.log(Ns[sel])))
    out = np.empty(reps)
    for r in range(reps):
        w = np.cumsum(rng.standard_normal(n))
        out[r] = np.max(np.abs(w[sel]) / norm)
    return out


def main():
    recs = [json.loads(l) for l in open(os.path.join(RES, "lil.jsonl"))]
    n = recs[0]["n"]
    null = simulate_null(n, SIM_REPS)
    by_base = defaultdict(list)
    for r in recs:
        by_base[r["base"]].append(r)
    rows = []
    for base, rs in by_base.items():
        sig2 = np.mean([r["sigma2_batch"] for r in rs], axis=0)
        for r in sorted(rs, key=lambda r: (r["kind"], r["label"])):
            R = [m / math.sqrt(s) for m, s in zip(r["M"], sig2)]
            p = [(1 + int(np.sum(null >= x))) / (SIM_REPS + 1) for x in R]
            cp = np.array(r["checkpoints"], dtype=float)
            ks = np.array(r["ks"])
            sel = cp >= N_MIN
            gamma = float(np.polyfit(np.log(cp[sel]), np.log(ks[sel]), 1)[0])
            rows.append({"base": base, "base_type": ALGEBRAIC[base], "series": r["label"],
                         "kind": r["kind"], "n": r["n"], "sigma2": sig2.round(5).tolist(),
                         "mu": [round(x, 5) for x in r["mu"]],
                         "lil_ratio": [round(x, 3) for x in R], "lil_p": p,
                         "max_lil_ratio": round(max(R), 3), "min_lil_p": min(p),
                         "gamma": round(gamma, 3), "sqrtN_D_final": round(math.sqrt(cp[-1]) * ks[-1], 3)})
    summary = {"n": n, "null_reps": SIM_REPS,
               "null_quantiles": {q: round(float(np.quantile(null, q)), 3) for q in (0.05, 0.5, 0.95, 0.99)},
               "rows": rows}
    with open(os.path.join(RES, "lil_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1)
    with open(os.path.join(RES, "lil_summary.md"), "w") as fh:
        fh.write(f"# LIL and discrepancy decay (n = {n:,} digits per series)\n\n")
        q = summary["null_quantiles"]
        fh.write(f"Null (Brownian) distribution of the LIL ratio over N in [1e4, n], {SIM_REPS} "
                 f"simulations: 5% {q[0.05]}, median {q[0.5]}, 95% {q[0.95]}, 99% {q[0.99]}.\n\n")
        fh.write("| base | type | series | max LIL ratio (all digits) | min p | decay exponent gamma | sqrt(N) D_N at end |\n")
        fh.write("|---|---|---|---|---|---|---|\n")
        for r in rows:
            fh.write(f"| {r['base']} | {r['base_type']} | {r['series']} | {r['max_lil_ratio']} | "
                     f"{r['min_lil_p']:.3f} | {r['gamma']} | {r['sqrtN_D_final']} |\n")
        g = defaultdict(list)
        for r in rows:
            g[r["base_type"].split()[0]].append(r["gamma"])
        fh.write("\nMean decay exponent: " + ", ".join(
            f"{k} bases {np.mean(v):.3f} (sd {np.std(v, ddof=1):.3f}, {len(v)} series)" for k, v in g.items()) + ".\n")
    print(open(os.path.join(RES, "lil_summary.md")).read())


if __name__ == "__main__":
    main()
