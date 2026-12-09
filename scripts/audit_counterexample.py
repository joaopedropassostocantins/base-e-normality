"""
Logical audit: a non-normal number that satisfies every property established in this
repository for pi, so those properties cannot jointly imply normality.

x = sum_{k>=1} e^(-k^2) has base-e digit 1 at square positions and 0 elsewhere. Every
shift of this digit sequence starts with 0 or 1, which is lexicographically below the
expansion of 1 in base e (it starts with 2), so by Parry's criterion it is the greedy
expansion. The sequence is not eventually periodic (gaps between squares grow) and the
digit 2 never occurs, so x is not normal in base e.

The script checks the first n digits with the certified engine.
Usage: python scripts/audit_counterexample.py [n]
"""
import math
import os
import sys

import mpmath
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from betanorm.engine import BlockExpander, normalize  # noqa: E402
from betanorm.parry import Parry  # noqa: E402
from betanorm.stats import chi2_blocks  # noqa: E402


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20_000
    ex = BlockExpander("e", n)
    with mpmath.workprec(ex.P0 + 128):
        kmax = int(math.isqrt(ex.P0 + 128)) + 3  # e^(-k^2) < 2^-(P0+128) beyond kmax
        x = mpmath.fsum(mpmath.exp(-mpmath.mpf(k * k)) for k in range(1, kmax + 1))
    y, expo = normalize(x, "e", ex.P0)
    d = ex.digits(ex.fixed(y), n)
    squares = np.zeros(n, dtype=np.uint8)
    r = 1
    while r * r <= n:
        squares[r * r - 1] = 1
        r += 1
    freqs = np.bincount(d, minlength=3) / n
    chi2_1, df, bad = chi2_blocks(d, Parry("e"), 1)
    print(f"normalization exponent k = {expo} (0 means the digits are those of x itself)")
    print(f"first {n} digits equal the indicator of the squares: {bool(np.array_equal(d, squares))}")
    print(f"digit frequencies: {freqs.round(6).tolist()} (Parry: 0.4039, 0.3922, 0.2039)")
    print(f"chi-square of single digits against Parry: {chi2_1:.1f} on {df} degrees of freedom")
    print(f"inadmissible blocks: {bad}")


if __name__ == "__main__":
    main()
