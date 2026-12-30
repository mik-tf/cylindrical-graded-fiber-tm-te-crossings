import Mathlib

/-!
# Challenge Statements for Active-Core Splitting and All-Index Fiber Crossings

Compact, human-auditable statement-only boundary (`sorry` placeholders, zero hidden axioms)
checked against the compiled `CylindricalFiber` library via `lean-challenge-check`.
-/

namespace CylindricalFiber

theorem two_interface_elimination
    (y_in d_in y_out d_out h₁ h₂ : ℝ)
    (hh : h₁ ≠ h₂)
    (hin : y_in ≠ 0 ∨ d_in ≠ 0)
    (hout : y_out ≠ 0 ∨ d_out ≠ 0)
    (hm1 : h₁ * y_in * d_out = d_in * y_out)
    (hm2 : h₂ * y_in * d_out = d_in * y_out) :
    (y_in = 0 ∧ y_out = 0) ∨ (d_in = 0 ∧ d_out = 0) := by
  sorry

theorem two_interface_fixed_point_converse
    (y_in d_in y_out d_out h : ℝ)
    (hfp : (y_in = 0 ∧ y_out = 0) ∨ (d_in = 0 ∧ d_out = 0)) :
    h * y_in * d_out = d_in * y_out := by
  sorry

theorem homotopy_sign_neg
    (L L' M p : ℝ → ℝ) (h₁ : ℝ)
    (hh : 1 < h₁)
    (hcont : ContinuousOn L (Set.Icc 1 h₁))
    (hderiv : ∀ h ∈ Set.Ioo 1 h₁, HasDerivAt L (L' h) h)
    (hode : ∀ h ∈ Set.Ioo 1 h₁, L' h * M h = -p h)
    (hM : ∀ h ∈ Set.Ioo 1 h₁, 0 < M h)
    (hp : ∀ h ∈ Set.Ioo 1 h₁, 0 < p h) :
    L h₁ < L 1 := by
  sorry

theorem homotopy_sign_pos
    (L L' M p : ℝ → ℝ) (h₁ : ℝ)
    (hh : 1 < h₁)
    (hcont : ContinuousOn L (Set.Icc 1 h₁))
    (hderiv : ∀ h ∈ Set.Ioo 1 h₁, HasDerivAt L (L' h) h)
    (hode : ∀ h ∈ Set.Ioo 1 h₁, L' h * M h = -p h)
    (hM : ∀ h ∈ Set.Ioo 1 h₁, 0 < M h)
    (hp : ∀ h ∈ Set.Ioo 1 h₁, p h < 0) :
    L 1 < L h₁ := by
  sorry

theorem ordered_crossing_count
    {k : ℕ} (x Δ : ℝ → ℝ) (z : Fin k → ℝ) (B : ℝ)
    (hB : 0 < B)
    (hcont : ContinuousOn x (Set.Ioo 0 1))
    (hmono : StrictMonoOn x (Set.Ioo 0 1))
    (hlim0 : Filter.Tendsto x (nhdsWithin 0 (Set.Ioi 0)) (nhds 0))
    (hlim1 : Filter.Tendsto x (nhdsWithin 1 (Set.Iio 1)) (nhds B))
    (hz_mono : StrictMono z)
    (hz_pos : ∀ i : Fin k, 0 < z i)
    (hz_lt : ∀ i : Fin k, z i < B)
    (hzero : ∀ a ∈ Set.Ioo 0 1, Δ a = 0 ↔ ∃ i : Fin k, x a = z i)
    (hsign : ∀ a ∈ Set.Ioo 0 1,
      (∀ i : Fin k, x a ≠ z i) →
        if Even (Finset.univ.filter (fun i : Fin k => z i < x a)).card
        then Δ a < 0
        else 0 < Δ a) :
    ∃ a_cross : Fin k → ℝ,
      StrictMono a_cross ∧
      (∀ i : Fin k, a_cross i ∈ Set.Ioo 0 1 ∧ x (a_cross i) = z i) ∧
      {a ∈ Set.Ioo 0 1 | Δ a = 0} = Set.range a_cross ∧
      (∀ a ∈ Set.Ioo 0 1,
        (∀ i : Fin k, a ≠ a_cross i) →
          if Even (Finset.univ.filter (fun i : Fin k => a_cross i < a)).card
          then Δ a < 0
          else 0 < Δ a) := by
  sorry

theorem rational_witness_bracket
    (j02 V_TE : ℝ)
    (hj_lo : 5 < j02)
    (hj_hi : j02 < 6)
    (hV_lo : j02 ≤ V_TE)
    (hV_hi : V_TE ≤ j02 / Real.sqrt (99 / 100)) :
    (5 / 2 : ℝ) < (1 / 2 : ℝ) * V_TE ∧ (1 / 2 : ℝ) * V_TE < (31 / 10 : ℝ) := by
  sorry

theorem witness_mode1_bracket
    (j01 V_TE1 : ℝ)
    (hj_lo : 2 < j01)
    (hj_hi : j01 < 5 / 2)
    (hV_lo : 0 < V_TE1)
    (hV_hi : V_TE1 ≤ j01 / Real.sqrt (99 / 100)) :
    (0 : ℝ) < (1 / 2 : ℝ) * V_TE1 ∧ (1 / 2 : ℝ) * V_TE1 < 2 ∧ (2 : ℝ) < j01 := by
  sorry

theorem witness_mode3_bracket
    (j03 V_TE3 : ℝ)
    (hj_lo : 8 < j03)
    (hj_hi : j03 < 9)
    (hV_lo : j03 ≤ V_TE3)
    (hV_hi : V_TE3 ≤ j03 / Real.sqrt (99 / 100)) :
    (4 : ℝ) < (1 / 2 : ℝ) * V_TE3 ∧ (1 / 2 : ℝ) * V_TE3 < (5 : ℝ) := by
  sorry

end CylindricalFiber
