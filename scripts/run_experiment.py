"""
Run the experiment: expand every series of the design and a Monte Carlo
null of random reals per base, then store per-run statistics.

Usage:
    python scripts/run_experiment.py --n 1000000 --null-reps 48 --workers 2

Outputs (in --out, default results/):
    raw.jsonl                one JSON line per run (series or null)
    digits/<base>__<const>.npz   digits of each series (uint8, compressed)
    digits/SHA256SUMS        hashes of the digit arrays
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import sys
import time
from multiprocessing import Pool

import gmpy2
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from betanorm.constants import BASES, design, value  # noqa: E402
from betanorm.engine import BlockExpander, normalize  # noqa: E402
from betanorm.parry import Parry  # noqa: E402
from betanorm.stats import summarize  # noqa: E402

_cache = {}


def _tools(base, n):
    if base not in _cache:
        _cache[base] = (BlockExpander(base, n), Parry(base))
    return _cache[base]


def run_job(job):
    kind, base, label, n, out = job
    ex, parry = _tools(base, n)
    t0 = time.time()
    if kind == "series":
        y, k = normalize(value(label, ex.P0), base, ex.P0)
        X = ex.fixed(y)
    else:
        rng = random.Random(f"{base}-{label}")
        X = gmpy2.mpz(rng.getrandbits(ex.P0))
        k = 0
    d = ex.digits(X, n)
    t_exp = time.time() - t0
    rec = {"kind": kind, "base": base, "label": label, "exponent": k,
           "seconds_expand": round(t_exp, 2), **summarize(d, parry)}
    if kind == "series":
        os.makedirs(os.path.join(out, "digits"), exist_ok=True)
        path = os.path.join(out, "digits", f"{base}__{label}.npz")
        np.savez_compressed(path, digits=d, base=base, constant=label, exponent=k)
        rec["sha256"] = hashlib.sha256(d.tobytes()).hexdigest()
        rec["first_digits"] = "".join(map(str, d[:40].tolist()))
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=1_000_000)
    ap.add_argument("--null-reps", type=int, default=48)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--out", default="results")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    jobs = [("series", b, c, a.n, a.out) for b, c, _ in design()]
    for r in range(a.null_reps):
        jobs += [("null", b, f"seed{r:03d}", a.n, a.out) for b in BASES]

    raw = os.path.join(a.out, "raw.jsonl")
    done = set()
    if os.path.exists(raw):
        with open(raw) as fh:
            for line in fh:
                r = json.loads(line)
                if r["n"] == a.n:
                    done.add((r["kind"], r["base"], r["label"]))
    jobs = [j for j in jobs if (j[0], j[1], j[2]) not in done]
    print(f"{len(jobs)} jobs to run, {len(done)} already done", flush=True)

    t0 = time.time()
    with Pool(a.workers, maxtasksperchild=40) as pool, open(raw, "a") as fh:
        for i, rec in enumerate(pool.imap_unordered(run_job, jobs), 1):
            fh.write(json.dumps(rec) + "\n")
            fh.flush()
            print(f"[{i}/{len(jobs)}] {rec['kind']} {rec['base']} {rec['label']} "
                  f"({rec['seconds_expand']}s, elapsed {time.time() - t0:.0f}s)", flush=True)

    sums = os.path.join(a.out, "digits", "SHA256SUMS")
    with open(raw) as fh, open(sums, "w") as out:
        for line in fh:
            r = json.loads(line)
            if r["kind"] == "series" and r["n"] == a.n:
                out.write(f"{r['sha256']}  {r['base']}__{r['label']}.npz:digits\n")


if __name__ == "__main__":
    main()
