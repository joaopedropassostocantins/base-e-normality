# Research program

Each cycle has four parts: structural hypothesis, computational evidence,
mathematical formalization, next obstruction. Results that depend on an
unproved conjecture are labelled as conditional.

## Cycle 0: obstructions (why the problem is open)

1. **No named constant is known to be normal in any base.** Not pi, e,
   sqrt(2) or ln(2), not even in base 10. Explicit normal numbers exist
   only by construction (Champernowne, Copeland-Erdos, Stoneham numbers;
   Pisot analogues by Scheerer, 2015).
2. **Measure rigidity does not apply.** Theorems of Furstenberg, Rudolph and
   Lindenstrauss classify measures invariant under two independent
   commuting maps (x2 and x3). The beta-transformation is a single map with
   many invariant measures of positive entropy; nothing forces the orbit of
   a given point to the Parry measure.
3. **Algebraic independence is the wrong currency.** Even Schanuel's
   conjecture only implies that pi does not lie in Q(e). That excludes an
   eventually periodic base-e expansion (Cycle 2) but says nothing about
   frequencies.
4. **No BBP-type formula in base e.** The only known reduction of the
   normality of pi to a dynamical hypothesis (Bailey and Crandall, 2001)
   uses the BBP formula in base 16. Nothing similar is known for base e.
5. **Transcendental bases lose the algebraic toolbox.** For Pisot bases
   there are finite-type symbolic codings, toral models and Schmidt's
   periodicity theorem. For beta = e the beta-shift is not even sofic,
   since the expansion of 1 is not eventually periodic.

## Cycle 1: computational laboratory (done, v0.1)

* Hypothesis: pi, e, sqrt(2) and ln(2) are beta-normal in bases e, pi, phi
  and sqrt(5).
* Evidence: 10^6 certified digits per series, 11 tests per series (block
  chi-square for k = 1..8, orbit Kolmogorov-Smirnov, autocorrelation,
  longest run) calibrated by a Monte Carlo null of random reals, Holm
  correction, and positive controls that the battery must reject. See
  results/summary.md.
* Validation: the first 102 digits of pi in base e and e in base pi match
  OEIS A050948 and A050949.

## Cycle 2: periodicity theorems (rigorous, partly conditional)

**Lemma 1.** If the greedy beta-expansion of x > 0 is eventually periodic,
then x lies in Q(beta).

*Proof.* The finite head is in Z[beta, 1/beta]. A periodic tail with
period p and block c_1..c_p equals beta^(-m) (sum_j c_j beta^(-j)) /
(1 - beta^(-p)), which is in Q(beta). QED.

**Corollary (unconditional).** For a transcendental base beta (e or pi),
the beta-expansion of every irrational algebraic number, such as sqrt(2),
is not eventually periodic. Reason: Q(beta) is isomorphic to a field of
rational functions, in which Q is algebraically closed, so it contains no
irrational algebraic number.

**Corollary (unconditional).** For an algebraic base (phi, sqrt(5)), the
expansion of every transcendental number (pi, e, ln 2) is not eventually
periodic, since Q(beta) is a number field. For a Pisot base the converse
also holds: elements of Q(beta) have eventually periodic expansions
(Schmidt, 1980).

**Theorem (conditional on Schanuel's conjecture).** The base-e expansions
of pi and ln(2), and the base-pi expansion of e, are not eventually
periodic. Schanuel applied to (1, i pi) gives that e and pi are
algebraically independent, hence pi is not in Q(e) and e is not in Q(pi);
applied to (1, ln 2) it gives the same for ln 2 and e.

Next: formalize Lemma 1 and the first corollary in Lean 4 (Mathlib), with
Schanuel's conjecture as an explicit hypothesis for the conditional part.
The Lean files will be added only after they compile.

## Cycle 3: search for a BBP-type formula in base e

* Hypothesis: there is no relation pi = sum over k of p(k) / (q(k) e^k)
  with small integer polynomials.
* Method: PSLQ at high precision on bases of series of the form
  sum_k e^(-k) / (a k + b)^s; a negative result gives explicit height
  bounds that exclude such relations.
* A positive result would open the Bailey-Crandall route in base e.

## Cycle 4: scale and new constants

* 10^7 to 10^8 digits per series (the block engine is linear in the
  number of blocks; memory is the constraint).
* zeta(3) and Catalan's constant via binary-splitting series.
* Joint study of the free spiral (e^n x mod 1) and the pruned spiral
  (beta-expansion orbit): is there any measurable link between the two?

## Cycle 5: public contributions

* OEIS: extend A050948 and A050949 (currently 102 terms) with b-files of
  10,000 terms produced and certified by this code.
* Expository article for The American Mathematical Monthly (paper/outline.md).
