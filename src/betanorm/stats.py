"""
Statistics of a digit sequence against the Parry measure.

All statistics are "large means deviation from beta-normality":

* chi2_k (k = 1..8): Pearson statistic of overlapping k-block counts
  against n_k * mu([w]) over admissible words. Overlapping counts are not
  exactly chi-square distributed, so p-values come from the Monte Carlo
  null (random reals), not from the chi-square table.
* inadmissible: number of k-blocks (k <= 8) that the beta-shift forbids.
  Must be zero for any greedy expansion; it checks the engine.
* ks_orbit: Kolmogorov-Smirnov distance between the empirical distribution
  of the orbit points T^j(x), rebuilt from the next 48 digits, and the Parry
  distribution function. This is the definition of beta-normality applied
  directly.
* acf: n * sum over lags 1..32 of (r_lag - r_lag_null)^2, where r_lag is the
  digit autocorrelation; the null means come from the Monte Carlo run.
* max_run_0: longest run of the digit 0.
* entropy_k: plug-in block entropy H_k / k (nats per digit), reported
  descriptively next to ln(beta).
"""
from __future__ import annotations

import math

import numpy as np

from .parry import Parry

K_MAX = 8
ACF_LAGS = 32
ORBIT_DIGITS = 48


def block_codes(d: np.ndarray, k: int, m: int) -> np.ndarray:
    n = len(d) - k + 1
    code = np.zeros(n, dtype=np.int64)
    for j in range(k):
        code = code * m + d[j:j + n].astype(np.int64)
    return code


def chi2_blocks(d: np.ndarray, parry: Parry, k: int):
    m = parry.alphabet
    codes = block_codes(d, k, m)
    counts = np.bincount(codes, minlength=m ** k)
    cyl = parry.cylinders(k)
    n_k = len(codes)
    idx = np.array([sum(c * m ** (k - 1 - j) for j, c in enumerate(w)) for w in cyl], dtype=np.int64)
    expected = n_k * np.array(list(cyl.values()))
    observed = counts[idx]
    chi2 = float(np.sum((observed - expected) ** 2 / expected))
    inadmissible = int(n_k - observed.sum())
    return chi2, len(cyl) - 1, inadmissible


def orbit_points(d: np.ndarray, beta: float, depth: int = ORBIT_DIGITS) -> np.ndarray:
    n = len(d) - depth
    x = np.zeros(n)
    for j in range(depth, 0, -1):  # Horner from the deepest digit
        x = (x + d[j:j + n]) / beta
    return x


def ks_orbit(d: np.ndarray, parry: Parry) -> float:
    x = np.sort(orbit_points(d, float(parry.beta)))
    F = parry.cdf(x)
    n = len(x)
    i = np.arange(1, n + 1)
    return float(max(np.max(i / n - F), np.max(F - (i - 1) / n)))


def autocorr(d: np.ndarray, lags: int = ACF_LAGS) -> np.ndarray:
    x = d.astype(float) - d.mean()
    v = float(np.dot(x, x))
    if v == 0.0:  # constant sequence: perfectly correlated
        return np.ones(lags)
    return np.array([np.dot(x[:-L], x[L:]) / v for L in range(1, lags + 1)])


def max_run(d: np.ndarray, digit: int = 0) -> int:
    is_d = np.concatenate(([0], (d == digit).astype(np.int8), [0]))
    edges = np.flatnonzero(np.diff(is_d))
    if len(edges) == 0:
        return 0
    return int(np.max(edges[1::2] - edges[::2]))


def block_entropy(d: np.ndarray, k: int, m: int) -> float:
    counts = np.bincount(block_codes(d, k, m))
    p = counts[counts > 0] / counts.sum()
    return float(-np.sum(p * np.log(p)))


def summarize(d: np.ndarray, parry: Parry) -> dict:
    out = {"n": int(len(d))}
    freqs = np.bincount(d, minlength=parry.alphabet) / len(d)
    out["digit_freq"] = [round(float(f), 6) for f in freqs]
    out["parry_freq"] = [round(v, 6) for v in parry.cylinders(1).values()]
    inadm = 0
    for k in range(1, K_MAX + 1):
        c, df, bad = chi2_blocks(d, parry, k)
        out[f"chi2_{k}"] = c
        out[f"df_{k}"] = df
        inadm += bad
    out["inadmissible"] = inadm
    out["ks_orbit"] = ks_orbit(d, parry)
    out["acf"] = autocorr(d).tolist()
    out["max_run_0"] = max_run(d, 0)
    out["entropy_rate"] = {k: block_entropy(d, k, parry.alphabet) / k for k in (1, 4, 8)}
    out["ln_beta"] = parry.entropy()
    return out


TESTS = [f"chi2_{k}" for k in range(1, K_MAX + 1)] + ["ks_orbit", "acf_stat", "max_run_0"]


def acf_stat(acf: list, null_mean: np.ndarray, n: int) -> float:
    r = np.asarray(acf)
    return float(n * np.sum((r - null_mean) ** 2))


def holm(pvals: dict) -> dict:
    """Holm-Bonferroni adjusted p-values."""
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    adj, running = {}, 0.0
    for i, (k, p) in enumerate(items):
        running = max(running, min(1.0, (m - i) * p))
        adj[k] = running
    return adj


def normal_sf(z: float) -> float:
    return 0.5 * math.erfc(z / math.sqrt(2))
