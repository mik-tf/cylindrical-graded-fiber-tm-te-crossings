# Fundamental TE/TM cutoff splitting in cylindrical graded-index fibers and exact 2m - 2 crossings in two-step cores

Michaël Perreault (ORCID 0009-0003-0017-7658), Independent researcher

Version 1.0.1, 2026-12-31.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25837374.svg)](https://doi.org/10.5281/zenodo.25837374)

(DOI: [10.5281/zenodo.25837374](https://doi.org/10.5281/zenodo.25837374))

Exact spectral analysis, 30-digit `mpmath` verification, zero-libm C99 rational certification, and Lean 4 formalization for azimuthal TE/TM cutoffs in nonmagnetic cylindrical graded-index optical fibers.

## Main results

- **Active-core fundamental splitting (Theorem 1.1):** For every bounded nonincreasing core profile `f >= 0` nonzero on a subinterval (`eps(r) = b + d f(r)` with `b, d > 0`), `V_c(TM_01) <= V_c(TE_01)`, with strict inequality if and only if `1/eps` is not constant almost everywhere on the active core `[0, R_f]`. Truncated step cores `f = 1_{[0, a]}` (`0 < a < 1`) are nonconstant on `[0, 1]` yet yield analytically `V_c = j_{0,m}/a`.
- **All-index exact `2m - 2` crossings and contrast-independent reversal windows (Theorem 1.2):** For two-step cores `f = 1_{[0,a]} + c 1_{(a,1]}` (`0 < c < 1`), every mode index `m >= 1`, and every contrast `d/b > 0`, the cutoff difference `Delta_m(a) = V_c(TM_0m; a) - V_c(TE_0m; a)` has exact count `2m - 2` simple zeros on `(0, 1)` with alternating signs starting and ending negative, creating `m - 1` strictly positive reversal windows (`TM_0m > TE_0m`) whose endpoints depend only on `c` and `m` and occur precisely when `x_m(a) = a V_c(TE_0m; a)` crosses `j_{0,1} < j_{1,1} < ... < j_{0,m-1} < j_{1,m-1}`. Smooth monotone mollifications preserve the strict sign at interior points of each window for fixed `m`.
- **Rational reversal witness:** At `a = 1/2, c = 99/100, b = d = 1`, analytical Rayleigh/Sturm comparison and C99/Lean finite-sum arithmetic prove `5/2 < x_2(1/2) < 3/sqrt(99/100) < 31/10` inside `(j_{0,1}, j_{1,1})`, yielding `V_c(TM_02) > V_c(TE_02)` (`~ 5.53386812 > 5.53230124`) while `TM_01 < TE_01` and `TM_03 < TE_03`.

## Contents

- `cylindrical-graded-fiber-tm-te-crossings.pdf` and `paper.md`: the research paper.
- `intro/`: a plain-language companion introduction (`intro.md`, `intro.pdf`) and figure (`intro/figures/make_figures.py`).
- `figures/`: the manuscript figures and `figures/make_figures.py`.
- `code/`: high-precision pure-Python verifier (`code/verify.py`, `code/run_all.py`) and standalone zero-libm C99 integer rational certifier (`code/certify_fiber_crossings.c`, `code/replay.sh`).
- `lean/`: standalone Lean 4.36.0 / Mathlib formalization (`lean/CylindricalFiber/`, `lean/AxiomsCheck.lean`, and statement-only template `lean/Challenge.lean`).
- `results/`: verification logs (`results/verify.txt`, `results/c99_cert.txt`, `results/lean_verify.txt`, `results/boundary_scan.txt`).
- `PROVENANCE.md`: timeline, authorship, unformalized-prose inventory, and cross-family priority audit.

## Verification

```bash
python3 code/run_all.py
bash code/replay.sh
```

On Lean 4.36.0:

```bash
cd lean && lake build && lake env lean AxiomsCheck.lean
```

## Licenses

- Manuscript, companion introduction, and figures: CC BY 4.0 (`LICENSE-paper.md`).
- Code and Lean 4 formalization: MIT (`LICENSE`).
