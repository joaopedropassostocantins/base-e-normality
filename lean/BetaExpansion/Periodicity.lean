import Mathlib

/-!
# Eventually periodic beta-expansions

For a real base `β > 1` and a bounded sequence of natural digits `d`, the value
`∑' k, d k * β⁻¹ ^ (k + 1)` lies in the field `ℚ⟮β⟯` as soon as the digit
sequence is eventually periodic (`value_mem_adjoin_of_eventuallyPeriodic`).

Consequence (`not_eventuallyPeriodic_of_isAlgebraic_base`): in an algebraic
base such as the golden ratio or `√5`, a transcendental number never has an
eventually periodic digit sequence.

The statements do not require the digits to be the greedy (Rényi) ones; any
bounded digit sequence representing the number is covered.
-/



namespace BetaExpansion

/-- The `k`-th term of the series with digits `d` in base `β`. -/
noncomputable def term (β : ℝ) (d : ℕ → ℕ) (k : ℕ) : ℝ :=
  (d k : ℝ) * β⁻¹ ^ (k + 1)

/-- The real number `∑' k, d k * β⁻¹ ^ (k + 1)` written by the digits `d` in base `β`. -/
noncomputable def value (β : ℝ) (d : ℕ → ℕ) : ℝ :=
  ∑' k, term β d k

/-- A digit sequence is eventually periodic. -/
def EventuallyPeriodic (d : ℕ → ℕ) : Prop :=
  ∃ m p : ℕ, 0 < p ∧ ∀ k, m ≤ k → d (k + p) = d k

theorem summable_term {β : ℝ} (hβ : 1 < β) {d : ℕ → ℕ} {D : ℕ} (hd : ∀ k, d k ≤ D) :
    Summable (term β d) := by
  have hr0 : (0 : ℝ) ≤ β⁻¹ := inv_nonneg.mpr (by linarith)
  have hr1 : β⁻¹ < 1 := inv_lt_one_of_one_lt₀ hβ
  have hg : Summable (fun k : ℕ => (D : ℝ) * β⁻¹ * β⁻¹ ^ k) :=
    (summable_geometric_of_lt_one hr0 hr1).mul_left ((D : ℝ) * β⁻¹)
  refine Summable.of_nonneg_of_le (fun k => ?_) (fun k => ?_) hg
  · exact mul_nonneg (Nat.cast_nonneg _) (pow_nonneg hr0 _)
  · have hk : ((d k : ℕ) : ℝ) ≤ (D : ℝ) := by exact_mod_cast hd k
    calc term β d k = (d k : ℝ) * β⁻¹ ^ (k + 1) := rfl
      _ ≤ (D : ℝ) * β⁻¹ ^ (k + 1) := mul_le_mul_of_nonneg_right hk (pow_nonneg hr0 _)
      _ = (D : ℝ) * β⁻¹ * β⁻¹ ^ k := by ring

/-- Splitting off one period: the tail after `m` satisfies `T = F + β⁻¹ ^ p * T`. -/
theorem tail_eq {β : ℝ} (hβ : 1 < β) {d : ℕ → ℕ} {D : ℕ} (hd : ∀ k, d k ≤ D)
    {m p : ℕ} (hdp : ∀ k, m ≤ k → d (k + p) = d k) :
    ∑' k, term β d (k + m) =
      (∑ k ∈ Finset.range p, term β d (k + m)) + β⁻¹ ^ p * ∑' k, term β d (k + m) := by
  have hs : Summable (term β d) := summable_term hβ hd
  have hsm : Summable (fun k => term β d (k + m)) := (summable_nat_add_iff m).mpr hs
  have hsplit := hsm.sum_add_tsum_nat_add p
  have hshift : ∀ k, term β d (k + p + m) = β⁻¹ ^ p * term β d (k + m) := by
    intro k
    have h := hdp (k + m) (by omega)
    unfold term
    rw [show k + p + m = k + m + p by omega, h]
    ring
  have htail : ∑' k, term β d (k + p + m) = β⁻¹ ^ p * ∑' k, term β d (k + m) := by
    simp_rw [hshift]
    exact tsum_mul_left
  rw [← htail]
  exact hsplit.symm

/-- **Main lemma.** An eventually periodic, bounded digit sequence in base `β > 1`
represents an element of `ℚ⟮β⟯`. -/
theorem value_mem_adjoin_of_eventuallyPeriodic {β : ℝ} (hβ : 1 < β) {d : ℕ → ℕ} {D : ℕ}
    (hd : ∀ k, d k ≤ D) (hper : EventuallyPeriodic d) :
    value β d ∈ IntermediateField.adjoin ℚ ({β} : Set ℝ) := by
  obtain ⟨m, p, hp, hdp⟩ := hper
  set K := IntermediateField.adjoin ℚ ({β} : Set ℝ) with hK
  have hβK : β ∈ K := IntermediateField.subset_adjoin ℚ ({β} : Set ℝ) (Set.mem_singleton β)
  have hrK : β⁻¹ ∈ K := inv_mem hβK
  have htermK : ∀ k, term β d k ∈ K := fun k =>
    mul_mem (IntermediateField.natCast_mem K (d k)) (pow_mem hrK _)
  have hs : Summable (term β d) := summable_term hβ hd
  -- the head and the periodic tail
  have hhead : value β d = (∑ k ∈ Finset.range m, term β d k) + ∑' k, term β d (k + m) :=
    (hs.sum_add_tsum_nat_add m).symm
  have hr0 : (0 : ℝ) ≤ β⁻¹ := inv_nonneg.mpr (by linarith)
  have hrp : β⁻¹ ^ p < 1 := pow_lt_one₀ hr0 (inv_lt_one_of_one_lt₀ hβ) hp.ne'
  have hne : (1 : ℝ) - β⁻¹ ^ p ≠ 0 := by linarith
  have hT := tail_eq hβ hd hdp
  have htail : ∑' k, term β d (k + m) =
      (∑ k ∈ Finset.range p, term β d (k + m)) / (1 - β⁻¹ ^ p) := by
    rw [eq_div_iff hne]
    linear_combination hT
  rw [hhead, htail]
  refine add_mem (sum_mem fun k _ => htermK k) (div_mem (sum_mem fun k _ => htermK _) ?_)
  exact sub_mem (one_mem K) (pow_mem hrK p)

/-- **Algebraic bases.** If `β > 1` is algebraic over `ℚ` (for instance the golden ratio or
`√5`), no bounded digit sequence of a transcendental number is eventually periodic. -/
theorem not_eventuallyPeriodic_of_isAlgebraic_base {β : ℝ} (hβ : 1 < β)
    (hβalg : IsAlgebraic ℚ β) {d : ℕ → ℕ} {D : ℕ} (hd : ∀ k, d k ≤ D)
    (hx : Transcendental ℚ (value β d)) : ¬ EventuallyPeriodic d := by
  intro hper
  have hmem := value_mem_adjoin_of_eventuallyPeriodic hβ hd hper
  haveI : Algebra.IsAlgebraic ℚ (IntermediateField.adjoin ℚ ({β} : Set ℝ)) :=
    IntermediateField.isAlgebraic_adjoin_simple hβalg.isIntegral
  have halg : IsAlgebraic ℚ
      (⟨value β d, hmem⟩ : IntermediateField.adjoin ℚ ({β} : Set ℝ)) :=
    Algebra.IsAlgebraic.isAlgebraic _
  exact hx (IntermediateField.isAlgebraic_iff.mp halg)

end BetaExpansion
