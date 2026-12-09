import BetaExpansion.Periodicity

namespace BetaExpansion

/-- A one-generator transcendental extension introduces no algebraic elements. -/
private theorem exists_algebraMap_eq_of_mem_transcendental_adjoin
    {k L : Type*} [Field k] [Field L] [Algebra k L]
    {β w : L} (ht : Transcendental k β) (hw : IsAlgebraic k w)
    (hm : w ∈ IntermediateField.adjoin k ({β} : Set L)) :
    ∃ q : k, algebraMap k L q = w := by
  let K := IntermediateField.adjoin k ({β} : Set L)
  let y : K := ⟨w, hm⟩
  let f : RatFunc k ≃ₐ[k] K := RatFunc.algEquivOfTranscendental β ht
  have hy : IsAlgebraic k y := IntermediateField.isAlgebraic_iff.mpr hw
  have hc : ∃ q : k, f.symm y = RatFunc.C q := by
    by_contra hn
    exact RatFunc.transcendental_of_ne_C _ hn (hy.algHom f.symm.toAlgHom)
  obtain ⟨q, hq⟩ := hc
  have h' := congrArg f hq
  have hconst := f.commutes q
  change f (RatFunc.C q) = _ at hconst
  rw [f.apply_symm_apply, hconst] at h'
  exact ⟨q, (congrArg (fun z : K => (z : L)) h').symm⟩

/-- No bounded eventually periodic digit sequence in a transcendental base
represents an irrational algebraic real number. -/
theorem not_eventuallyPeriodic_of_transcendental_base
    {β : ℝ} (hβ : 1 < β) (htr : Transcendental ℚ β)
    {d : ℕ → ℕ} {D : ℕ} (hd : ∀ k, d k ≤ D)
    (ha : IsAlgebraic ℚ (value β d)) (hi : Irrational (value β d)) :
    ¬ EventuallyPeriodic d := by
  intro hp
  obtain ⟨q, hq⟩ := exists_algebraMap_eq_of_mem_transcendental_adjoin htr ha
    (value_mem_adjoin_of_eventuallyPeriodic hβ hd hp)
  exact hi ⟨q, hq⟩

#print axioms not_eventuallyPeriodic_of_transcendental_base

end BetaExpansion
