import BetaExpansion.Periodicity

namespace BetaExpansion

/-- No bounded eventually periodic digit sequence in a transcendental base
represents an irrational algebraic real number. -/
theorem not_eventuallyPeriodic_of_transcendental_base
    {β : ℝ} (hβ : 1 < β) (htr : Transcendental ℚ β)
    {d : ℕ → ℕ} {D : ℕ} (hd : ∀ k, d k ≤ D)
    (ha : IsAlgebraic ℚ (value β d)) (hi : Irrational (value β d)) :
    ¬ EventuallyPeriodic d := by
  intro hp
  let K := IntermediateField.adjoin ℚ ({β} : Set ℝ)
  let y : K := ⟨value β d, value_mem_adjoin_of_eventuallyPeriodic hβ hd hp⟩
  let f : RatFunc ℚ ≃ₐ[ℚ] K := RatFunc.algEquivOfTranscendental β htr
  have hy : IsAlgebraic ℚ y := IntermediateField.isAlgebraic_iff.mpr ha
  have hz : IsAlgebraic ℚ (f.symm y) := hy.algHom f.symm.toAlgHom
  have hc : ∃ q : ℚ, f.symm y = RatFunc.C q := by
    by_contra hn
    exact RatFunc.transcendental_of_ne_C _ hn hz
  obtain ⟨q, hq⟩ := hc
  have h' := congrArg f hq
  have hyq : y = algebraMap ℚ K q := by
    simpa only [AlgEquiv.apply_symm_apply, ← RatFunc.algebraMap_eq_C, AlgEquiv.commutes] using h'
  apply hi
  refine ⟨q, ?_⟩
  exact (congrArg (fun z : K => (z : ℝ)) hyq).symm

#print axioms not_eventuallyPeriodic_of_transcendental_base

end BetaExpansion
