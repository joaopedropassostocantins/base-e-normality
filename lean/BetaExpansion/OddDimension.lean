import Mathlib.Analysis.Normed.Module.Connected
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.LinearAlgebra.Determinant
import Mathlib.Topology.Instances.Matrix
import Mathlib.Tactic.Linarith

namespace BetaExpansion

/-- A real bilinear multiplication in odd finite dimension greater than one
has nonzero factors whose product is zero. No unit or associativity is needed. -/
theorem exists_bilinear_zero_of_odd_finrank
    {A : Type*} [NormedAddCommGroup A] [NormedSpace ℝ A]
    [FiniteDimensional ℝ A] (mul : A →ₗ[ℝ] A →ₗ[ℝ] A)
    (hdim : 1 < Module.finrank ℝ A) (hodd : Odd (Module.finrank ℝ A)) :
    ∃ x y : A, x ≠ 0 ∧ y ≠ 0 ∧ mul x y = 0 := by
  classical
  let b := Module.finBasis ℝ A
  let F : A → ℝ := fun x => Matrix.det (LinearMap.toMatrix b b (mul x))
  have hF : Continuous F := by
    apply Continuous.matrix_det
    apply continuous_matrix
    intro i j
    have hEntry : Continuous (fun x : A => ((b.coord i).comp (mul.flip (b j))) x) :=
      ((b.coord i).comp (mul.flip (b j))).continuous_of_finiteDimensional
    simpa only [LinearMap.toMatrix_apply, b.coord_apply, LinearMap.comp_apply,
      LinearMap.flip_apply] using hEntry
  have hneg (x : A) : F (-x) = -F x := by
    change Matrix.det (LinearMap.toMatrix b b (mul (-x))) = _
    simp only [F, map_neg, Matrix.det_neg, Fintype.card_fin, hodd.neg_one_pow, neg_one_mul]
  have hrank : 1 < Module.rank ℝ A := Module.one_lt_rank_of_one_lt_finrank hdim
  let S := ({0} : Set A)ᶜ
  have hs : IsPreconnected S :=
    (isConnected_compl_singleton_of_one_lt_rank hrank (0 : A)).isPreconnected
  have himage : IsPreconnected (F '' S) := hs.image F hF.continuousOn
  obtain ⟨v, hv⟩ := Module.finrank_pos_iff_exists_ne_zero.mp
    (show 0 < Module.finrank ℝ A from Nat.zero_lt_of_lt hdim)
  have hvS : v ∈ S := by simpa [S] using hv
  have hnS : -v ∈ S := by simpa [S] using hv
  have hpos : F v ∈ F '' S := ⟨v, hvS, rfl⟩
  have hminus : -F v ∈ F '' S := ⟨-v, hnS, hneg v⟩
  have hzero : (0 : ℝ) ∈ F '' S := by
    by_cases h : 0 ≤ F v
    · exact himage.Icc_subset hminus hpos ⟨by linarith, h⟩
    · exact himage.Icc_subset hpos hminus ⟨by linarith, by linarith⟩
  obtain ⟨x, hx, hd⟩ := hzero
  have hdet : LinearMap.det (mul x) = 0 := by
    simpa [F] using hd
  obtain ⟨y, hyker, hy⟩ := Submodule.exists_mem_ne_zero_of_ne_bot
    (LinearMap.det_eq_zero_iff_ker_ne_bot.mp hdet)
  exact ⟨x, y, by simpa [S] using hx, hy, LinearMap.mem_ker.mp hyker⟩

#print axioms exists_bilinear_zero_of_odd_finrank

end BetaExpansion
