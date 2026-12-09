# Internal narrative checkpoints — Sections 1, 4 and 7

Not manuscript text. Scientific argument and exposition remain with the
author.

## 1. One nat and the cost model

- Introduce log as a unit conversion: one multiplication by e adds one
  to the natural logarithm. In the usual beta shift, entropy is log β
  per digit; it is not the entropy of one marginal digit. For example,
  use ergodicity of the Parry measure and the uniform cylinder length
  bound to explain where the typical logarithmic growth comes from.
  The integer-base interpretation by equiprobable strings does not
  carry over: in base e there are three digit labels, but not all
  strings are admissible.
- The engineering model is β/log β, from charging a radix-dependent
  cost proportional to β per position for a fixed logarithmic range;
  derivative (log β−1)/(log β)^2. Distinguish that relaxed idealization
  from hardware or the stepwise actual alphabet size ceil(β). In the
  relaxed model e minimizes cost; in the integer model compare the nearest
  two allowed integers by direct evaluation. No universal optimality.

## 4. Free, pruned, and spherical

- Free: {β^n x}, uniform benchmark on R/Z. Pruned: T_β^n(y), Parry
  benchmark, y in [0,1). The identity with the same input holds for
  integer β because removed digits accumulate integer corrections.
  In base e show the noninteger correction explicitly at the second
  step. Do not use a normalized y in one expression and x in the other
  and then claim the resulting discrepancy comes only from the map.
- Pisot illustration: φ^n + (−1/φ)^n equals a Lucas integer by the
  quadratic recurrence. Distance to the nearest integer tends to zero.
  The fractional parts approach 0 on the circle, not necessarily in
  the Euclidean topology of [0,1). Starting at a different x changes
  the problem. Figure 2 shows finite observations only; do not use an
  independent-sample KS threshold as a calibrated p-value for one
  deterministic orbit.
- Stereographic projection sends a logarithmic spiral to a loxodrome.
  The dilation-rotation flow is smooth, fixes the two poles, and has a
  source and a sink. Explain the sum of indices with Poincaré–Hopf, not
  with a quantitative claim that the hairy-ball theorem alone determines
  the two zeros. The Hopf map concerns circle fibres of S³ over S².
  The diagonal linear action on C² does not preserve S³ without
  normalization. On S³ after normalization, the two coordinate circles
  are setwise invariant; with rotation their points are fixed only at
  the appropriate return times. On the projective quotient both poles
  are fixed at every time. Name the space before saying "fixed".
- The stretch picture alone is not a model of the greedy digit cut.
  Any discussion of a natural extension/suspension should specify the
  section, return map and invariant measure or be left as motivation.

## 7. Order the open questions by logical strength

- For π in base e distinguish nonperiodicity, limiting single-digit
  frequencies, and all cylinder frequencies. No implication from the
  first to the second follows, as the square witness shows. Results
  under Schanuel belong only to nonperiodicity.
- State the concrete free questions with x=1 and x=π separately.
  Koksma is an almost-every-base theorem; no specialization to base e.
- Arithmetic field membership log(2)∈Q(e) is a separate question.
  Comparing complex bases requires defining a digit set, transformation
  and reference measure; do not transfer the real Parry law implicitly.
- Comparable next tests: rerun the pilot across prespecified seeds and
  parameter choices, or use exact arithmetic bounds for a restricted
  relation family. Neither route should be advertised as a proof
  strategy that already links the computations to π's genericity.
