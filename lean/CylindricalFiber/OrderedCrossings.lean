import Mathlib

namespace CylindricalFiber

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
  -- For each i, find a_low < a_high in (0, 1) with x(a_low) < z i < x(a_high)
  have _ : 0 < B := hB
  have hex : ∀ i : Fin k, ∃ a ∈ Set.Ioo (0 : ℝ) 1, x a = z i := by
    intro i
    have h0_ev : ∀ᶠ t in nhdsWithin 0 (Set.Ioi 0), x t < z i :=
      hlim0.eventually (Iio_mem_nhds (hz_pos i))
    have h1_ev : ∀ᶠ t in nhdsWithin 1 (Set.Iio 1), z i < x t :=
      hlim1.eventually (Ioi_mem_nhds (hz_lt i))
    have h0_int : (Set.Ioo (0 : ℝ) 1 ∩ {t | x t < z i}).Nonempty :=
      Filter.nonempty_of_mem (Filter.inter_mem (Ioo_mem_nhdsGT (by norm_num)) h0_ev)
    have h1_int : (Set.Ioo (0 : ℝ) 1 ∩ {t | z i < x t}).Nonempty :=
      Filter.nonempty_of_mem (Filter.inter_mem (Ioo_mem_nhdsLT (by norm_num)) h1_ev)
    rcases h0_int with ⟨a0, ha0_mem, ha0_lt⟩
    rcases h1_int with ⟨a1, ha1_mem, ha1_gt⟩
    change x a0 < z i at ha0_lt
    change z i < x a1 at ha1_gt
    have ha01 : a0 < a1 := by
      by_contra hle
      push Not at hle
      rcases eq_or_lt_of_le hle with rfl | hlt
      · linarith
      · have := hmono ha1_mem ha0_mem hlt
        linarith
    have hcont_cc : ContinuousOn x (Set.Icc a0 a1) :=
      hcont.mono (Set.Icc_subset_Ioo ha0_mem.1 ha1_mem.2)
    have himg : z i ∈ Set.Icc (x a0) (x a1) := ⟨le_of_lt ha0_lt, le_of_lt ha1_gt⟩
    rcases intermediate_value_Icc (le_of_lt ha01) hcont_cc himg with ⟨a, ha_cc, hxa⟩
    exact ⟨a, Set.Icc_subset_Ioo ha0_mem.1 ha1_mem.2 ha_cc, hxa⟩
  choose a_cross ha_mem ha_eq using hex
  refine ⟨a_cross, ?_, fun i => ⟨ha_mem i, ha_eq i⟩, ?_, ?_⟩
  · -- StrictMono a_cross
    intro i j hij
    have hz_ij : z i < z j := hz_mono hij
    rw [← ha_eq i, ← ha_eq j] at hz_ij
    by_contra hle
    push Not at hle
    rcases eq_or_lt_of_le hle with heq | hlt
    · rw [heq] at hz_ij
      exact lt_irrefl _ hz_ij
    · have := hmono (ha_mem j) (ha_mem i) hlt
      linarith
  · -- Zero set equality
    ext a
    simp only [Set.mem_ofPred_eq, Set.mem_range]
    constructor
    · rintro ⟨ha, hda⟩
      rw [hzero a ha] at hda
      rcases hda with ⟨i, hxi⟩
      refine ⟨i, ?_⟩
      by_contra hne
      rcases lt_or_gt_of_ne hne with hlt | hgt
      · have := hmono (ha_mem i) ha hlt
        linarith [ha_eq i]
      · have := hmono ha (ha_mem i) hgt
        linarith [ha_eq i]
    · rintro ⟨i, rfl⟩
      exact ⟨ha_mem i, (hzero (a_cross i) (ha_mem i)).mpr ⟨i, ha_eq i⟩⟩
  · -- Sign characterization off the crossing points
    intro a ha ha_ne
    have hx_ne : ∀ i : Fin k, x a ≠ z i := by
      intro i hxi
      have : a = a_cross i := by
        by_contra hne
        rcases lt_or_gt_of_ne hne with hlt | hgt
        · have := hmono ha (ha_mem i) hlt
          linarith [ha_eq i]
        · have := hmono (ha_mem i) ha hgt
          linarith [ha_eq i]
      exact ha_ne i this
    have hfilt :
        Finset.univ.filter (fun i : Fin k => a_cross i < a) =
        Finset.univ.filter (fun i : Fin k => z i < x a) := by
      ext i
      simp only [Finset.mem_filter, Finset.mem_univ, true_and]
      constructor
      · intro hlt
        rw [← ha_eq i]
        exact hmono (ha_mem i) ha hlt
      · intro hlt
        rw [← ha_eq i] at hlt
        by_contra hle
        push Not at hle
        rcases eq_or_lt_of_le hle with rfl | hgt
        · exact lt_irrefl _ hlt
        · have := hmono ha (ha_mem i) hgt
          linarith
    rw [hfilt]
    exact hsign a ha hx_ne

end CylindricalFiber
