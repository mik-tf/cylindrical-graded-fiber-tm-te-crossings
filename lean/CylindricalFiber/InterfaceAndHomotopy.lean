import Mathlib

namespace CylindricalFiber

theorem two_interface_elimination
    (y_in d_in y_out d_out h₁ h₂ : ℝ)
    (hh : h₁ ≠ h₂)
    (hin : y_in ≠ 0 ∨ d_in ≠ 0)
    (hout : y_out ≠ 0 ∨ d_out ≠ 0)
    (hm1 : h₁ * y_in * d_out = d_in * y_out)
    (hm2 : h₂ * y_in * d_out = d_in * y_out) :
    (y_in = 0 ∧ y_out = 0) ∨ (d_in = 0 ∧ d_out = 0) := by
  have hsub : (h₁ - h₂) * (y_in * d_out) = 0 := by linarith
  have hdiff : h₁ - h₂ ≠ 0 := sub_ne_zero.mpr hh
  have hprod1 : y_in * d_out = 0 := (mul_eq_zero.mp hsub).resolve_left hdiff
  have hprod2 : d_in * y_out = 0 := by
    have : h₁ * (y_in * d_out) = d_in * y_out := by linarith
    rw [hprod1, mul_zero] at this
    exact this.symm
  rcases mul_eq_zero.mp hprod1 with hyin | hdout
  · have hd_in : d_in ≠ 0 := by simpa [hyin] using hin
    have hy_out : y_out = 0 := (mul_eq_zero.mp hprod2).resolve_left hd_in
    exact Or.inl ⟨hyin, hy_out⟩
  · have hy_out : y_out ≠ 0 := by simpa [hdout] using hout
    have hd_in : d_in = 0 := (mul_eq_zero.mp hprod2).resolve_right hy_out
    exact Or.inr ⟨hd_in, hdout⟩

theorem two_interface_fixed_point_converse
    (y_in d_in y_out d_out h : ℝ)
    (hfp : (y_in = 0 ∧ y_out = 0) ∨ (d_in = 0 ∧ d_out = 0)) :
    h * y_in * d_out = d_in * y_out := by
  rcases hfp with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> ring

theorem homotopy_sign_neg
    (L L' M p : ℝ → ℝ) (h₁ : ℝ)
    (hh : 1 < h₁)
    (hcont : ContinuousOn L (Set.Icc 1 h₁))
    (hderiv : ∀ h ∈ Set.Ioo 1 h₁, HasDerivAt L (L' h) h)
    (hode : ∀ h ∈ Set.Ioo 1 h₁, L' h * M h = -p h)
    (hM : ∀ h ∈ Set.Ioo 1 h₁, 0 < M h)
    (hp : ∀ h ∈ Set.Ioo 1 h₁, 0 < p h) :
    L h₁ < L 1 := by
  have hanti : StrictAntiOn L (Set.Icc 1 h₁) := by
    apply strictAntiOn_of_deriv_neg (convex_Icc 1 h₁) hcont
    intro h hh_int
    have hh_mem : h ∈ Set.Ioo 1 h₁ := by
      rw [interior_Icc] at hh_int
      exact hh_int
    have hL' : L' h < 0 := by
      have h1 : L' h * M h < 0 := by
        rw [hode h hh_mem]
        exact neg_lt_zero.mpr (hp h hh_mem)
      exact neg_of_mul_neg_left h1 (le_of_lt (hM h hh_mem))
    rw [(hderiv h hh_mem).deriv]
    exact hL'
  exact hanti ⟨le_rfl, le_of_lt hh⟩ ⟨le_of_lt hh, le_rfl⟩ hh

theorem homotopy_sign_pos
    (L L' M p : ℝ → ℝ) (h₁ : ℝ)
    (hh : 1 < h₁)
    (hcont : ContinuousOn L (Set.Icc 1 h₁))
    (hderiv : ∀ h ∈ Set.Ioo 1 h₁, HasDerivAt L (L' h) h)
    (hode : ∀ h ∈ Set.Ioo 1 h₁, L' h * M h = -p h)
    (hM : ∀ h ∈ Set.Ioo 1 h₁, 0 < M h)
    (hp : ∀ h ∈ Set.Ioo 1 h₁, p h < 0) :
    L 1 < L h₁ := by
  have hmono : StrictMonoOn L (Set.Icc 1 h₁) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc 1 h₁) hcont
    intro h hh_int
    have hh_mem : h ∈ Set.Ioo 1 h₁ := by
      rw [interior_Icc] at hh_int
      exact hh_int
    have hL' : 0 < L' h := by
      have h1 : 0 < L' h * M h := by
        rw [hode h hh_mem]
        exact neg_pos.mpr (hp h hh_mem)
      exact pos_of_mul_pos_left h1 (le_of_lt (hM h hh_mem))
    rw [(hderiv h hh_mem).deriv]
    exact hL'
  exact hmono ⟨le_rfl, le_of_lt hh⟩ ⟨le_of_lt hh, le_rfl⟩ hh

end CylindricalFiber
