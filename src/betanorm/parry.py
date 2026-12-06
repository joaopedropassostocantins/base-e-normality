"""
Parry measure of the beta-shift.

For beta > 1 the transformation T(x) = beta x mod 1 has a unique invariant
probability measure absolutely continuous with respect to Lebesgue measure
(Renyi, 1957; Parry, 1960), with density

    h(x) = (1/Z) * sum_{n >= 0} beta^{-n} * 1[x < T^n(1)],

where T^0(1) = 1. A real x is beta-normal when every admissible word w of
length k occurs in its expansion with asymptotic frequency mu([w]), the
Parry measure of the cylinder of w.

Cylinders are intervals. For a word w = w_1 ... w_k, the image of its
cylinder under T^k is [0, L_k), with L_0 = 1 and L_j = min(beta L_{j-1} - w_j, 1);
the word is admissible iff every L_j > 0. The cylinder itself is
[a_w, a_w + beta^{-k} L_k) with a_w = sum_j w_j beta^{-j}.
"""
from __future__ import annotations

from functools import lru_cache

import mpmath
import numpy as np

from .engine import base_value

ORBIT_TERMS = 120
WORK_DPS = 60


class Parry:
    def __init__(self, base: str):
        self.base = base
        with mpmath.workdps(WORK_DPS):
            self.beta = base_value(base, 4 * ORBIT_TERMS + 256)
        self.dmax = int(mpmath.floor(self.beta))
        if self.beta == self.dmax:
            raise ValueError("integer bases are not supported")
        self.alphabet = self.dmax + 1
        self._orbit()

    def _orbit(self):
        # T^n(1) computed with ample precision; for simple Parry numbers
        # (e.g. the golden ratio) the orbit reaches 0 and stops.
        prec = int(ORBIT_TERMS * float(mpmath.log(self.beta, 2))) + 768
        with mpmath.workprec(prec):
            beta = base_value(self.base, prec)
            tol = mpmath.mpf(2) ** (-256)
            t = mpmath.mpf(1)
            orbit = [t]
            for _ in range(ORBIT_TERMS):
                t = beta * t
                t = t - mpmath.floor(t)
                if t < tol or 1 - t < tol:  # exact return to 0
                    break
                orbit.append(t)
        with mpmath.workdps(WORK_DPS):
            self.orbit = [mpmath.mpf(v) for v in orbit]
            self.weights = [self.beta ** (-n) for n in range(len(self.orbit))]
            self.Z = self._mass(mpmath.mpf(0), mpmath.mpf(1))

    def _mass(self, a, b):
        """Unnormalized integral of the density over [a, b)."""
        s = mpmath.mpf(0)
        for w, t in zip(self.weights, self.orbit):
            if t > a:
                s += w * (min(b, t) - a)
        return s

    def density(self, x: float) -> float:
        with mpmath.workdps(WORK_DPS):
            s = sum(w for w, t in zip(self.weights, self.orbit) if x < t)
            return float(s / self.Z)

    def cdf(self, xs: np.ndarray) -> np.ndarray:
        """Parry distribution function, vectorized (double precision)."""
        xs = np.asarray(xs, dtype=float)
        out = np.zeros_like(xs)
        for w, t in zip(self.weights, self.orbit):
            out += float(w) * np.minimum(xs, float(t))
        return out / float(self.Z)

    @lru_cache(maxsize=None)
    def cylinders(self, k: int) -> dict:
        """Parry measure of every admissible word of length k, keyed by tuple."""
        out = {}
        with mpmath.workdps(WORK_DPS):
            beta = self.beta

            def walk(prefix, a, L, scale):
                if len(prefix) == k:
                    out[prefix] = float(self._mass(a, a + scale * L) / self.Z)
                    return
                for d in range(self.alphabet):
                    Ln = beta * L - d
                    if Ln <= 0:
                        break
                    walk(prefix + (d,), a + d * scale / beta, min(Ln, mpmath.mpf(1)), scale / beta)

            walk((), mpmath.mpf(0), mpmath.mpf(1), mpmath.mpf(1))
        return out

    def entropy(self) -> float:
        """Metric entropy of the Parry measure, ln(beta), in nats."""
        return float(mpmath.log(self.beta))
