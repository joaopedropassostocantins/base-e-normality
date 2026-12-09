"""Correctness tests: run with `python -m pytest -q`."""
import os
import sys

import mpmath
import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from betanorm.constants import value  # noqa: E402
from betanorm.engine import BlockExpander, full_expansion, naive_digits, normalize  # noqa: E402
from betanorm.parry import Parry  # noqa: E402

# OEIS A050948: Pi expressed in base e (offset -1), terms -1..100
A050948 = [1, 0, 1, 0, 1, 0, 0, 2, 0, 2, 0, 0, 0, 2, 1, 1, 1, 1, 2, 0, 0, 2, 0, 1, 0, 1, 1, 2, 0, 0, 0, 1, 0, 1,
           0, 2, 0, 2, 0, 0, 0, 1, 1, 1, 0, 1, 2, 0, 2, 0, 0, 1, 0, 1, 2, 0, 0, 0, 2, 0, 0, 1, 1, 0, 1, 1, 2, 0,
           1, 0, 1, 2, 1, 0, 0, 1, 0, 0, 0, 2, 1, 0, 0, 1, 0, 0, 2, 1, 1, 0, 0, 1, 2, 1, 0, 1, 0, 0, 2, 1, 1, 2]
# OEIS A050949: e expressed in base Pi (offset 0), terms 0..101
A050949 = [2, 2, 0, 2, 1, 2, 0, 1, 0, 0, 2, 1, 1, 1, 1, 2, 2, 0, 0, 1, 1, 0, 1, 2, 0, 1, 0, 0, 0, 2, 0, 1, 1, 2,
           0, 2, 2, 1, 0, 1, 2, 0, 0, 1, 1, 1, 2, 1, 0, 1, 2, 1, 1, 0, 2, 1, 1, 2, 1, 2, 1, 2, 2, 0, 1, 1, 0, 3,
           0, 0, 2, 2, 0, 0, 1, 3, 0, 1, 1, 0, 1, 1, 2, 0, 1, 2, 1, 0, 2, 3, 0, 0, 1, 1, 1, 1, 0, 2, 0, 0, 0, 2]


def expand(base, const, n, block=256):
    ex = BlockExpander(base, n, block=block)
    y, k = normalize(value(const, ex.P0), base, ex.P0)
    return ex, ex.fixed(y), k


@pytest.mark.parametrize("base,const", [("e", "pi"), ("pi", "e"), ("phi", "sqrt2"), ("sqrt5", "ln2"),
                                        ("e", "inv_e_minus_1")])
def test_block_equals_naive(base, const):
    n = 6000
    ex, X, _ = expand(base, const, n)
    fast = ex.digits(X, n)
    ref = naive_digits(X, ex.E0, ex.P0, n)
    assert np.array_equal(fast, ref)


def test_oeis_pi_in_base_e():
    ex, X, k = expand("e", "pi", 200)
    assert k == 2  # leading digit is the coefficient of e^1
    assert ex.digits(X, len(A050948)).tolist() == A050948


def test_oeis_e_in_base_pi():
    ex, X, k = expand("pi", "e", 200)
    assert k == 1  # leading digit is the coefficient of pi^0
    assert ex.digits(X, len(A050949)).tolist() == A050949


def test_integer_three_in_base_e():
    assert full_expansion(3, "e", 7).startswith("10,0200112")


def test_periodic_positive_controls():
    ex, X, _ = expand("e", "inv_e_minus_1", 3000)
    assert set(ex.digits(X, 3000).tolist()) == {1}
    ex, X, _ = expand("phi", "inv_phi3_minus_1", 3000)
    d = ex.digits(X, 3000).tolist()
    assert d == ([1, 0, 0] * 1000)


@pytest.mark.parametrize("base", ["e", "pi", "phi", "sqrt5"])
def test_parry_cylinders_sum_to_one(base):
    P = Parry(base)
    for k in (1, 4):
        assert abs(sum(P.cylinders(k).values()) - 1) < 1e-12


def test_parry_golden_ratio_closed_form():
    phi = (1 + 5 ** 0.5) / 2
    freq_one = Parry("phi").cylinders(1)[(1,)]
    assert abs(freq_one - 1 / (1 + phi ** 2)) < 1e-12


def test_parry_entropy_is_one_nat_in_base_e():
    assert abs(Parry("e").entropy() - 1.0) < 1e-15


def test_pslq_recovers_original_bbp_formula():
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
    import pslq_bbp

    res = pslq_bbp.case("control b=16", lambda: mpmath.mpf(16), 8, 1, 120)
    rel = res["dps_120"]["relation"]
    assert rel is not None and res["dps_120"]["relation_verified"]
    scale = -rel["pi"]
    assert {k: v // scale for k, v in rel.items() if v} == {
        "pi": -1, "S(8,1,1)": 4, "S(8,4,1)": -2, "S(8,5,1)": -1, "S(8,6,1)": -1}


def test_audit_witness_is_greedy_and_not_normal():
    n = 3000
    ex = BlockExpander("e", n)
    with mpmath.workprec(ex.P0 + 128):
        x = mpmath.fsum(mpmath.exp(-mpmath.mpf(k * k)) for k in range(1, int((ex.P0 + 128) ** 0.5) + 4))
    y, k = normalize(x, "e", ex.P0)
    d = ex.digits(ex.fixed(y), n)
    squares = {r * r for r in range(1, int(n ** 0.5) + 1)}
    assert k == 0
    assert d.tolist() == [1 if j + 1 in squares else 0 for j in range(n)]
