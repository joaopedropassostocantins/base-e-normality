# Logical audit: what this repository does and does not establish

Normality of pi in base e is open, and nothing in this repository proves it. This note
makes that statement checkable.

## The test

If every property established here for pi also holds for some number that is **not**
normal in base e, then those properties, alone or together, cannot imply normality.

## The witness

x = e^(-1) + e^(-4) + e^(-9) + ... = sum over k >= 1 of e^(-k^2).

Its base-e digits are 1 at the square positions and 0 elsewhere. Every shift of this
sequence starts with 0 or 1, below the first digit 2 of the expansion of 1 in base e,
so by Parry's criterion it is the greedy expansion. `scripts/audit_counterexample.py`
confirms the first 20,000 digits with the certified engine: they equal the indicator of
the squares, the digit 2 never occurs, and the single-digit chi-square statistic against
the Parry measure is about 28,822 on 2 degrees of freedom.

## Property by property

| Established in this repository | What it says about pi | Also true of a non-normal number? |
|---|---|---|
| 10^6 certified digits, 11 tests, Monte Carlo null | properties of a finite prefix | yes: any number whose first 10^6 digits agree with those of pi and continue with digits 0 and 1 only |
| LIL and discrepancy pilot (4 x 10^6 digits) | finite prefix | yes, for the same reason |
| Lean: eventually periodic digits imply x in Q(beta) | pi's expansion is not periodic under Schanuel's conjecture | yes: the witness x is not eventually periodic |
| PSLQ: no BBP-type formula of small height in bases e, e^2, e^3 | absence of certain formulas | yes: almost every real number, normal or not, has no such formula |
| Hairy ball, Hopf lift, odd-dimensional division algebras | nothing about pi | yes: these statements do not mention any particular number |

## Consequences for the paper

* Computations are reported as evidence ("consistent with"), never as proof.
* Non-periodicity is presented as strictly weaker than normality, with the witness above.
* The PSLQ bounds are presented as closing, at small height, the only known route from a
  formula to normality (Bailey and Crandall, 2001), not as progress toward a proof.
