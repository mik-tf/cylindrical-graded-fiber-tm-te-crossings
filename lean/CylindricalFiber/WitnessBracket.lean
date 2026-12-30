import Mathlib

namespace CylindricalFiber

theorem rational_witness_bracket
    (j02 V_TE : ℝ)
    (hj_lo : 5 < j02)
    (hj_hi : j02 < 6)
    (hV_lo : j02 ≤ V_TE)
    (hV_hi : V_TE ≤ j02 / Real.sqrt (99 / 100)) :
    (5 / 2 : ℝ) < (1 / 2 : ℝ) * V_TE ∧ (1 / 2 : ℝ) * V_TE < (31 / 10 : ℝ) := by
  constructor
  · linarith
  · have hsqrt_pos : 0 < Real.sqrt (99 / 100) := Real.sqrt_pos.mpr (by norm_num)
    have h1 : (1 / 2 : ℝ) * V_TE < 3 / Real.sqrt (99 / 100) := by
      have hlt : V_TE < 6 / Real.sqrt (99 / 100) :=
        lt_of_le_of_lt hV_hi (div_lt_div_of_pos_right hj_hi hsqrt_pos)
      calc
        (1 / 2 : ℝ) * V_TE < (1 / 2 : ℝ) * (6 / Real.sqrt (99 / 100)) := by linarith
        _ = 3 / Real.sqrt (99 / 100) := by ring
    have h2 : (3 / Real.sqrt (99 / 100) : ℝ) < 31 / 10 := by
      rw [div_lt_div_iff₀ hsqrt_pos (by norm_num : (0 : ℝ) < 10)]
      have hsq : (30 : ℝ) ^ 2 < (31 * Real.sqrt (99 / 100)) ^ 2 := by
        rw [mul_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 99 / 100)]
        norm_num
      have h_nonneg : 0 ≤ 31 * Real.sqrt (99 / 100) := by positivity
      have h30 : (30 : ℝ) < 31 * Real.sqrt (99 / 100) := by nlinarith
      linarith
    exact lt_trans h1 h2

theorem witness_mode1_bracket
    (j01 V_TE1 : ℝ)
    (hj_lo : 2 < j01)
    (hj_hi : j01 < 5 / 2)
    (hV_lo : 0 < V_TE1)
    (hV_hi : V_TE1 ≤ j01 / Real.sqrt (99 / 100)) :
    (0 : ℝ) < (1 / 2 : ℝ) * V_TE1 ∧ (1 / 2 : ℝ) * V_TE1 < 2 ∧ (2 : ℝ) < j01 := by
  refine ⟨by linarith, ?_, hj_lo⟩
  have hsqrt_pos : 0 < Real.sqrt (99 / 100) := Real.sqrt_pos.mpr (by norm_num)
  have h1 : (1 / 2 : ℝ) * V_TE1 < (5 / 4 : ℝ) / Real.sqrt (99 / 100) := by
    have hlt : V_TE1 < (5 / 2 : ℝ) / Real.sqrt (99 / 100) :=
      lt_of_le_of_lt hV_hi (div_lt_div_of_pos_right hj_hi hsqrt_pos)
    calc
      (1 / 2 : ℝ) * V_TE1 < (1 / 2 : ℝ) * ((5 / 2 : ℝ) / Real.sqrt (99 / 100)) := by linarith
      _ = (5 / 4 : ℝ) / Real.sqrt (99 / 100) := by ring
  have h2 : (5 / 4 : ℝ) / Real.sqrt (99 / 100) < 2 := by
    rw [div_lt_iff₀ hsqrt_pos]
    have hsq : (5 / 4 : ℝ) ^ 2 < (2 * Real.sqrt (99 / 100)) ^ 2 := by
      rw [mul_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 99 / 100)]
      norm_num
    have h_nonneg : 0 ≤ 2 * Real.sqrt (99 / 100) := by positivity
    nlinarith
  exact lt_trans h1 h2

theorem witness_mode3_bracket
    (j03 V_TE3 : ℝ)
    (hj_lo : 8 < j03)
    (hj_hi : j03 < 9)
    (hV_lo : j03 ≤ V_TE3)
    (hV_hi : V_TE3 ≤ j03 / Real.sqrt (99 / 100)) :
    (4 : ℝ) < (1 / 2 : ℝ) * V_TE3 ∧ (1 / 2 : ℝ) * V_TE3 < (5 : ℝ) := by
  constructor
  · linarith
  · have hsqrt_pos : 0 < Real.sqrt (99 / 100) := Real.sqrt_pos.mpr (by norm_num)
    have h1 : (1 / 2 : ℝ) * V_TE3 < (9 / 2 : ℝ) / Real.sqrt (99 / 100) := by
      have hlt : V_TE3 < (9 : ℝ) / Real.sqrt (99 / 100) :=
        lt_of_le_of_lt hV_hi (div_lt_div_of_pos_right hj_hi hsqrt_pos)
      calc
        (1 / 2 : ℝ) * V_TE3 < (1 / 2 : ℝ) * ((9 : ℝ) / Real.sqrt (99 / 100)) := by linarith
        _ = (9 / 2 : ℝ) / Real.sqrt (99 / 100) := by ring
    have h2 : (9 / 2 : ℝ) / Real.sqrt (99 / 100) < 5 := by
      rw [div_lt_iff₀ hsqrt_pos]
      have hsq : (9 / 2 : ℝ) ^ 2 < (5 * Real.sqrt (99 / 100)) ^ 2 := by
        rw [mul_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 99 / 100)]
        norm_num
      have h_nonneg : 0 ≤ 5 * Real.sqrt (99 / 100) := by positivity
      nlinarith
    exact lt_trans h1 h2

end CylindricalFiber
