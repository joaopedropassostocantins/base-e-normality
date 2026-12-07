"""
Discrepancy decay and the law of the iterated logarithm (LIL) across bases.

For each base and series (named constants and random reals) this script
records, along the first n digits:

* the Kolmogorov-Smirnov discrepancy D_N between the orbit points T^j(x),
  j < N, and the Parry distribution, at log-spaced checkpoints;
* for every digit d, M_d = max over N in [1e4, n] of
  |count_d(N) - N mu_d| / sqrt(2 N log log N), the quantity whose limsup the
  LIL fixes at sigma_d (the asymptotic standard deviation, which includes
  the correlations of the beta-shift);
* a batch-means estimate of sigma_d^2 from 400 batches.

analyze_lil.py turns these into the LIL ratio M_d / sigma_d and the fitted
decay exponent of D_N, and compares constants with random reals, and
algebraic with transcendental bases.

Usage: python scripts/lil_study.py --n 4000000 --random-reps 2 --workers 2
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import sys
import time
from multiprocessing import Pool

import gmpy2
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from betanorm.constants import value  # noqa: E402
from betanorm.engine import BlockExpander, normalize  # noqa: E402
from betanorm.parry import Parry  # noqa: E402
from betanorm.stats import orbit_points  # noqa: E402

SERIES = {
    "e": ["pi", "sqrt2"],
    "pi": ["e", "sqrt2"],
    "phi": ["pi", "sqrt2"],
    "sqrt5": ["pi", "sqrt2"],
}
N_MIN = 10_000
BATCHES = 400

_state = {"base": None}


def _tools(base, n):
    if _state["base"] != base:  # keep one base in memory per worker
        _state.clear()
        _state.update(base=base, ex=BlockExpander(base, n, block=512), parry=Parry(base))
    return _state["ex"], _state["parry"]


def trajectory(d, parry):
    n = len(d)
    beta = float(parry.beta)
    x = orbit_points(d, beta)
    checkpoints = np.unique(np.logspace(3, math.log10(len(x)), 40).astype(int))
    ks = []
    for N in checkpoints:
        s = np.sort(x[:N])
        F = parry.cdf(s)
        i = np.arange(1, N + 1)
        ks.append(float(max(np.max(i / N - F), np.max(F - (i - 1) / N))))
    mu = np.array(list(parry.cylinders(1).values()))
    Ns = np.arange(1, n + 1, dtype=float)
    sel = Ns >= N_MIN
    lil_norm = np.sqrt(2 * Ns[sel] * np.log(np.log(Ns[sel])))
    M, sig2 = [], []
    b = n // BATCHES
    for dig in range(parry.alphabet):
        ind = (d == dig).astype(np.float64)
        S = np.cumsum(ind) - Ns * mu[dig]
        M.append(float(np.max(np.abs(S[sel]) / lil_norm)))
        means = ind[: b * BATCHES].reshape(BATCHES, b).mean(axis=1)
        sig2.append(float(b * means.var(ddof=1)))
    return {"checkpoints": checkpoints.tolist(), "ks": ks, "M": M, "sigma2_batch": sig2,
            "mu": mu.tolist()}


def run_job(job):
    base, label, n = job
    ex, parry = _tools(base, n)
    t0 = time.time()
    if label.startswith("random"):
        X = gmpy2.mpz(random.Random(f"lil-{base}-{label}").getrandbits(ex.P0))
    else:
        y, _ = normalize(value(label, ex.P0), base, ex.P0)
        X = ex.fixed(y)
    d = ex.digits(X, n)
    t1 = time.time() - t0
    rec = {"base": base, "label": label, "n": n, "seconds_expand": round(t1, 1),
           "kind": "random" if label.startswith("random") else "constant"}
    rec.update(trajectory(d, parry))
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=4_000_000)
    ap.add_argument("--random-reps", type=int, default=2)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--out", default="results/lil.jsonl")
    ap.add_argument("--max-jobs", type=int, default=0, help="stop after this many jobs (0: all)")
    a = ap.parse_args()
    jobs = []
    for base, consts in SERIES.items():
        jobs += [(base, c, a.n) for c in consts]
        jobs += [(base, f"random{r:02d}", a.n) for r in range(a.random_reps)]
    done = set()
    if os.path.exists(a.out):
        for line in open(a.out):
            r = json.loads(line)
            if r["n"] == a.n:
                done.add((r["base"], r["label"]))
    jobs = [j for j in jobs if (j[0], j[1]) not in done]
    if a.max_jobs:
        jobs = jobs[:a.max_jobs]
    print(f"{len(jobs)} jobs, {len(done)} done", flush=True)
    t0 = time.time()
    with Pool(a.workers, maxtasksperchild=1) as pool, open(a.out, "a") as fh:
        for rec in pool.imap_unordered(run_job, jobs):
            fh.write(json.dumps(rec) + "\n")
            fh.flush()
            print(f"{rec['base']} {rec['label']} expand {rec['seconds_expand']}s "
                  f"elapsed {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
