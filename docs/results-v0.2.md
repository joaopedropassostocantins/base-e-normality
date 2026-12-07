# Results v0.2: PSLQ bounds, Lean formalization, LIL pilot

## 1. No BBP-type formula for pi in base e of small height

A BBP-type formula in base b, period a and degree s is
pi = sum_{k>=0} b^(-k) sum_{j=1..a} c_j / (a k + j)^s with rational c_j
(Bailey, Borwein and Plouffe, 1997). With b = e^r, the script
`scripts/pslq_bbp.py` runs PSLQ (Ferguson, Bailey and Arno, 1999) on
[pi, 1, S(a, j, s)] for

* r = 1, 2, 3;
* degree 1 with periods a = 1..16, and degrees 1 and 2 together with a = 1..8;

that is, 72 bases of up to 18 numbers, each computed at 700 and at 875
significant digits.

Result: **no integer relation in any of the 72 cases**. In every case PSLQ
terminated with a lower bound on the Euclidean norm of any relation; the
smallest bound is about 10^23 (period 16, degree 1, and period 8, degrees
1 and 2), and short bases reach 10^140. Full table: `results/pslq_summary.md`.

Precise statement. For r in {1, 2, 3}: there are no rational numbers c_0
(nonzero), c_1, and c_{j,s} for these periods and degrees, with the integer
vector of numerators (after clearing denominators) of Euclidean norm below
the listed bound, such that c_0 pi = c_1 + sum c_{j,s} S(a, j, s). The bound
is guaranteed by the PSLQ theory in exact arithmetic; here it is a numerical
certificate at 700 digits, confirmed at 875 digits. The positive control
(the original BBP formula, b = 16, a = 8) is recovered by the same code
(`tests/test_engine.py`).

This does not exclude BBP-type formulas with larger coefficients, longer
periods, higher degrees, or other bases.

## 2. Lean 4 formalization

`lean/BetaExpansion/Periodicity.lean`, built in CI against Mathlib v4.36.0
with no `sorry` (workflow `lean`):

* `value_mem_adjoin_of_eventuallyPeriodic`: for real beta > 1 and a bounded
  eventually periodic sequence of natural digits, the number they represent
  lies in Q(beta).
* `not_eventuallyPeriodic_of_isAlgebraic_base`: if beta > 1 is algebraic,
  the digit sequence of a transcendental number is never eventually
  periodic (applies to the golden ratio and sqrt(5)).

State of Mathlib at v4.36.0 (checked in the source): no beta-expansions,
no Renyi or Parry measure, and no proof that e or pi is transcendental
(only the analytic part of Lindemann-Weierstrass). Transcendence therefore
enters as a hypothesis. The corollary for transcendental bases (sqrt(2) in
base e) needs "Q is algebraically closed in Q(beta)"; Mathlib's
`RatFunc.transcendental_of_ne_C` is the key ingredient and is the next step.

## 3. Scale and the law of the iterated logarithm (pilot)

`scripts/lil_study.py`, `scripts/analyze_lil.py`; table in
`results/lil_summary.md`. 4,000,000 certified digits for each of 16 series:
in each of the bases e, pi (transcendental), phi (Pisot) and sqrt(5)
(algebraic, not Pisot), two named constants and two random reals.

* LIL ratio: the maximum over N in [10^4, 4x10^6] of
  |count_d(N) - N mu_d| / sqrt(2 sigma_d^2 N log log N), with sigma_d^2
  estimated by batch means. The Brownian null gives median 0.94 and 95%
  quantile 1.35. All 16 series fall inside (largest 1.35, a random real in
  base sqrt(5)); constants and random reals do not differ (Mann-Whitney
  p = 0.51).
* Decay exponent of the orbit discrepancy D_N (slope of log D_N against
  log N): mean -0.516 in transcendental bases and -0.469 in algebraic bases,
  both near the square-root rate -1/2; the difference is not significant
  (Welch t = -1.32, p = 0.21, 8 series per group).

Conclusion: at this scale there is no detectable difference between
algebraic and transcendental bases, or between named constants and random
reals. With four series per base this is a pilot with low power.

### Why not 10^8 digits here

The engine's cost grows quadratically: every digit adds a few numbers of
n log2(beta) bits. Measured: 10^6 digits in 12 s, 4x10^6 in 210 s (base e).
Extrapolation to 10^8: about 33 hours per series, plus about 18 GB for the
table of powers with blocks of 1024 digits (smaller blocks trade memory for
many more full-size multiplications). 10^8 needs either a cluster run or a
subquadratic algorithm for beta-expansions in a transcendental base, which
we do not know.

## References

* BAILEY, D. H.; BORWEIN, P.; PLOUFFE, S. On the rapid computation of various
  polylogarithmic constants. Mathematics of Computation, v. 66, n. 218,
  p. 903-913, 1997.
* FERGUSON, H. R. P.; BAILEY, D. H.; ARNO, S. Analysis of PSLQ, an integer
  relation finding algorithm. Mathematics of Computation, v. 68, n. 225,
  p. 351-369, 1999.
