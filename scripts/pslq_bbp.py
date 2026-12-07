"""
Search for BBP-type formulas for pi in base e, with PSLQ exclusion bounds.

A BBP-type formula in base b, period a and degree s writes a constant as
    alpha = sum_{k>=0} b^(-k) * sum_{j=1..a} c_j / (a k + j)^s
with rational c_j (Bailey, Borwein and Plouffe, 1997, for b = 16, a = 8,
s = 1). We test b = e^r, r = 1, 2, 3. For each (r, a, s_max) we run PSLQ on

    x = [pi, 1, S(a, 1, 1), ..., S(a, a, 1), (S(a, j, 2) for j = 1..a if s_max = 2)]

with S(a, j, s) = sum_k e^(-r k) / (a k + j)^s. A relation with a nonzero
coefficient on pi is a formula; a relation without pi is reported separately.
When PSLQ stops without a relation it proves (in exact arithmetic; here
numerically, at the stated precision) that every integer relation has
Euclidean norm at least the reported bound. Each case is run at two
precisions and must agree.

Positive control: the original BBP formula (b = 16, a = 8, s = 1) must be
found by the same code.

Usage: python scripts/pslq_bbp.py [digits]
"""
from __future__ import annotations

import contextlib
import io
import json
import math
import os
import re
import sys
import time

import mpmath

GRID_S1 = range(1, 17)  # periods for degree 1
GRID_S2 = range(1, 9)  # periods for degrees 1 and 2 together
POWERS_R = (1, 2, 3)


def series(base, a, j, s, kmax):
    t = mpmath.mpf(0)
    w = mpmath.mpf(1)
    inv = 1 / base
    for k in range(kmax):
        t += w / mpmath.mpf(a * k + j) ** s
        w *= inv
    return t


def vector(base, a, smax, digits):
    kmax = int(digits * math.log(10) / float(mpmath.log(base))) + 20
    xs = [+mpmath.pi, mpmath.mpf(1)]
    names = ["pi", "1"]
    for s in range(1, smax + 1):
        for j in range(1, a + 1):
            xs.append(series(base, a, j, s, kmax))
            names.append(f"S({a},{j},{s})")
    return xs, names


def run_pslq(xs, digits):
    n = len(xs)
    # Detection tolerance close to the working precision; spurious relations
    # then need norms near 10^((digits - 20) / (n - 1)), well above maxcoeff.
    tol = mpmath.mpf(10) ** (-(digits - 20))
    target = max(2, int(0.6 * digits / n))
    maxcoeff = 10 ** target
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rel = mpmath.pslq(xs, tol=tol, maxcoeff=maxcoeff, maxsteps=10 ** 7, verbose=True)
    out = buf.getvalue()
    m = re.findall(r"Norm bound: (\S+)", out)
    bound = int(m[-1]) if m and m[-1].isdigit() else None
    return rel, bound, maxcoeff


def verify(base, a, smax, rel, digits):
    """Residual of a candidate relation recomputed at twice the precision."""
    with mpmath.workdps(2 * digits):
        xs, _ = vector(base(), a, smax, 2 * digits)
        r = abs(mpmath.fsum(c * x for c, x in zip(rel, xs)))
        return float(mpmath.log10(r)) if r else float("-inf")


def case(label, base, a, smax, digits):
    res = {"case": label, "a": a, "smax": smax}
    for dps in (digits, int(digits * 1.25)):
        with mpmath.workdps(dps):
            xs, names = vector(base(), a, smax, dps)
            t0 = time.time()
            rel, bound, maxcoeff = run_pslq(xs, dps)
            check = verify(base, a, smax, rel, dps) if rel else None
            res[f"dps_{dps}"] = {
                "log10_residual_at_2x_precision": check,
                "relation_verified": bool(rel) and check < -1.5 * dps,
                "n": len(xs),
                "relation": dict(zip(names, rel)) if rel else None,
                "norm_bound": bound,
                "bound_reached": bound is not None and bound >= maxcoeff,
                "log10_bound": round(math.log10(bound), 2) if bound else None,
                "seconds": round(time.time() - t0, 1),
            }
    return res


def main():
    """Resumable: each finished case is appended to results/pslq_bbp.jsonl."""
    digits = int(sys.argv[1]) if len(sys.argv) > 1 else 800
    budget = float(sys.argv[2]) if len(sys.argv) > 2 else float("inf")  # seconds
    path = "results/pslq_bbp.jsonl"
    os.makedirs("results", exist_ok=True)
    done = set()
    if os.path.exists(path):
        for line in open(path):
            r = json.loads(line)
            done.add((r["case"], r["a"], r["smax"], r["digits"]))
    plan = [("control b=16", lambda: mpmath.mpf(16), 8, 1, 200)]
    for r in POWERS_R:
        plan += [(f"b=e^{r}", (lambda r=r: mpmath.e ** r), a, 1, digits) for a in GRID_S1]
        plan += [(f"b=e^{r}", (lambda r=r: mpmath.e ** r), a, 2, digits) for a in GRID_S2]
    t0 = time.time()
    with open(path, "a") as fh:
        for label, base, a, smax, dps in plan:
            if (label, a, smax, dps) in done:
                continue
            if time.time() - t0 > budget:
                print("time budget reached; rerun to continue", flush=True)
                return
            res = case(label, base, a, smax, dps)
            res["digits"] = dps
            fh.write(json.dumps(res) + "\n")
            fh.flush()
            print(label, a, smax, "done", flush=True)


if __name__ == "__main__":
    main()
