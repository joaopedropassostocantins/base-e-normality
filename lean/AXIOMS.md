# Verified kernel dependencies

Lean 4.36.0 / Mathlib v4.36.0. GitHub Actions `lean` run [48303254362](https://github.com/joaopedropassostocantins/base-e-normality/actions/runs/48303254362) on commit `07bf364f5bf7` passed. No `sorry` diagnostic or `sorryAx` was present. Below is the exact dependency text emitted by `BetaExpansion/AxiomAudit.lean` (omitting the log prefix).

```text
'BetaExpansion.summable_term' depends on axioms: [propext, Classical.choice, Quot.sound]
'BetaExpansion.tail_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'BetaExpansion.value_mem_adjoin_of_eventuallyPeriodic' depends on axioms: [propext, Classical.choice, Quot.sound]
'BetaExpansion.not_eventuallyPeriodic_of_isAlgebraic_base' depends on axioms: [propext, Classical.choice, Quot.sound]
'BetaExpansion.not_eventuallyPeriodic_of_transcendental_base' depends on axioms: [propext, Classical.choice, Quot.sound]
'BetaExpansion.exists_bilinear_zero_of_odd_finrank' depends on axioms: [propext, Classical.choice, Quot.sound]
```
