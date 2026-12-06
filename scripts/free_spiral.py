"""
The "free spiral": the sequence beta^n * x mod 1 on the circle R/Z.

This is a different object from the beta-expansion orbit T^n(x). Here
nothing is removed at each turn except whole integers, so the points live
on the circle and the natural reference is the uniform (Lebesgue) measure.
Koksma (1935) proved that for almost every beta > 1 the sequence beta^n x
mod 1 is equidistributed; for any specific pair such as (e, pi) the
question is open. For Pisot bases the free spiral collapses: phi^n tends to
an integer, so phi^n mod 1 accumulates at 0.

Usage: python scripts/free_spiral.py [N]
"""
from __future__ import annotations

import json
import math
import os
import sys

import gmpy2
import mpmath
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from betanorm.engine import base_value, to_fixed  # noqa: E402

PAIRS = [("e", "pi"), ("e", "1"), ("e", "sqrt2"), ("pi", "e"), ("sqrt5", "pi"), ("phi", "1"), ("phi", "pi")]
VALUES = {"pi": lambda: +mpmath.pi, "e": lambda: +mpmath.e, "1": lambda: mpmath.mpf(1),
          "sqrt2": lambda: mpmath.sqrt(2)}


def fractional_parts(base: str, xname: str, N: int) -> np.ndarray:
    beta = float(base_value(base, 64))
    P = int(math.ceil(N * math.log2(beta))) + 128 + int(math.log2(N)) + 1
    E = to_fixed(base_value(base, P + 64), P)
    with mpmath.workprec(P + 64):
        Y = to_fixed(VALUES[xname](), P)
    one = gmpy2.mpz(1) << P
    out = np.empty(N)
    for n in range(N):
        Y = (Y * E) >> P
        out[n] = int((Y % one) >> (P - 53)) / 2.0 ** 53
    return out


def ks_uniform(u: np.ndarray) -> float:
    s = np.sort(u)
    n = len(s)
    i = np.arange(1, n + 1)
    return float(max(np.max(i / n - s), np.max(s - (i - 1) / n)))


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    res = {}
    for base, xname in PAIRS:
        u = fractional_parts(base, xname, N)
        dist0 = np.minimum(u, 1 - u)
        res[f"{base}|{xname}"] = {
            "N": N,
            "ks_uniform": ks_uniform(u),
            "ks_critical_1pct": 1.628 / math.sqrt(N),
            "hist10": np.histogram(u, bins=10, range=(0, 1))[0].tolist(),
            "median_dist_to_integer_last_1000": float(np.median(dist0[-1000:])),
        }
        r = res[f"{base}|{xname}"]
        print(f"{base:6s} x={xname:6s} KS={r['ks_uniform']:.4f} (1% crit {r['ks_critical_1pct']:.4f}) "
              f"median dist to Z (last 1000) = {r['median_dist_to_integer_last_1000']:.3e}", flush=True)
    os.makedirs("results", exist_ok=True)
    with open(os.path.join("results", "free_spiral.json"), "w") as fh:
        json.dump(res, fh, indent=1)


if __name__ == "__main__":
    main()
