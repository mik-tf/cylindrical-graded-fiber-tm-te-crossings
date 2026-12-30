# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI) and Qwen (Alibaba)
Priority auditor model family: ChatGPT (OpenAI)

## Commit log

| Date (UTC) | Commit | Milestone |
|---|---|---|
| 2026-12-30 | initial | Discovery, analytical proofs, 30-digit mpmath solver, zero-libm C99 certifier, Lean 4 formalization, manuscript, companion introduction, and cross-family refereeing |

## Authorship

- Idea and mathematical direction: Michaël Perreault (with consent of all named authors).
- AI assistance: disclosed in the paper's `Use of AI` section using canonical product-family names (`ChatGPT (OpenAI)`, `Gemini (Google)`, `Qwen (Alibaba)`), checked by independent cross-family referees.

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|---|---|---|---|
| Formulation compactness (`H_p` energy bound and mass compactness) | cited / standard | Sobolev compactness on `(0, 1]` via weighted Hardy-Cauchy inequality outside Mathlib | ChatGPT (OpenAI), Qwen (Alibaba) |
| Lemma 2.1 (Active-core flux positivity `y_1 > 0`, `y_1'/r > 0` and Stieltjes Fubini identity) | new | Weighted Sturm-Liouville simplicity and Lebesgue-Stieltjes Fubini identity outside Mathlib | ChatGPT (OpenAI), Qwen (Alibaba) |
| Theorem 1.1 (Active-core fundamental splitting `TM_01 <= TE_01` and iff characterization) | new | Built directly on Lemma 2.1 Rayleigh comparison | ChatGPT (OpenAI), Qwen (Alibaba) |
| Lemma 3.2(1),(3) (Hellmann-Feynman `d(V^2)/dh` formula and `d Delta_m / da` simplicity integral) | new | Differentiability of simple Sturm-Liouville branches and Bessel derivative identities outside Mathlib | ChatGPT (OpenAI), Qwen (Alibaba) |
| Lemma 3.3 (Rescaled phase `x_m(a, h)` strict monotonicity and boundary limits `0`, `j_{0,m}`) | new | Domain-variation boundary derivative and Sturm-Liouville Cauchy uniqueness outside Mathlib | ChatGPT (OpenAI), Qwen (Alibaba) |
| Theorem 1.2(4) (Smooth mollifier sign persistence at interior window points) | new | Continuous dependence of compact Sturm-Liouville inverse operators under `L^1` mollification | ChatGPT (OpenAI), Qwen (Alibaba) |
| Bessel zero interlacing (`j_{0,1} < j_{1,1} < ... < j_{0,m}`) and Sturm separation (`J_1` spacing `> pi`; `J_0` on `[2, inf)` spacing `> 3`) | cited | Classical Watson / DLMF 10.21 interlacing and Sturm comparison on `sqrt(x) J_1(x)` and `sqrt(x) J_0(x)` | ChatGPT (OpenAI), Qwen (Alibaba) |

## Cross-Family Adversarial Priority Audit

- Auditor model family: ChatGPT (OpenAI)
- Adjacent works audited (proof bodies and intermediate estimates checked): `doi:10.1007/978-1-4613-2813-1` (Snyder and Love, *Optical Waveguide Theory*, 1983), `isbn:9780128156018` (Okamoto, *Fundamentals of Optical Waveguides*, 3rd ed.), `doi:10.1109/JLT.2016.2561975` (Brunet, Bélanger, and Rusch, *J. Lightwave Technol.* 34, 2016, 3094-3102), and internal wave archives.
- Scope note: Inspected full proof bodies and intermediate estimates of the cited literature, not merely title/abstract keyword searches. Note that [BBR16] derives exact three-layer transcendental cutoff equations and evaluates numerical roots without proving the all-index `2m - 2` crossing count or contrast-invariance; moreover, truncated step-index cores `f = 1_{[0,a]}` (`a < 1`) require active-core rather than `[0, 1]` nonconstancy for strict `m = 1` splitting.
- Verdict: CLEAR.
