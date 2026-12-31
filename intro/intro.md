---
title: "Why Higher Modes Swap Places in Graded-Index Optical Fibers"
author: "Michaël Perreault"
description: "A plain-language companion explaining why cylindrical graded-index optical fibers split the fundamental TE_01 and TM_01 mode cutoffs and produce exact 2m - 2 contrast-independent polarization crossings for every higher radial mode."
date: "2026-12-31"
format: "article"
toc: false
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Why higher modes swap places in graded optical fibers"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** In a textbook step-index cylindrical optical fiber, the circularly symmetric transverse electric ($\mathrm{TE}_{0m}$) and transverse magnetic ($\mathrm{TM}_{0m}$) modes enter guidance at the exact same normalized cutoff frequency $V_c = j_{0,m}$ (where lower cutoff means entering guidance first as optical frequency increases). As soon as the core refractive index decreases smoothly or in steps from the center outward, that tie breaks in a surprising way: the lowest mode favors $\mathrm{TM}_{01}$ strictly whenever $1/\varepsilon$ is not constant almost everywhere on the active core, whereas in a two-step core every higher radial mode $m \ge 2$ swaps its ordering $2m - 2$ times as the inner core radius varies, at crossing points completely independent of the refractive index contrast. This plain-language introduction explains the active-core principle and the Bessel-zero interlacing mechanism.

**Keywords.** cylindrical optical fibers, graded-index waveguides, TE and TM modes, cutoff crossings, Bessel zeros.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25837374](https://doi.org/10.5281/zenodo.25837374). Preprint. CC BY 4.0.*

# When a step-index tie breaks {#sec.intro}

In a circular optical fiber with a uniform glass core surrounded by a lower-index cladding, circularly symmetric light waves come in two polarizations: transverse electric ($\mathrm{TE}_{0m}$, whose electric field loops purely around the axis) and transverse magnetic ($\mathrm{TM}_{0m}$, whose magnetic field loops purely around the axis). In the textbook step-index fiber, both polarizations share the exact same normalized cutoff frequencies $V_c = j_{0,m}$, the zeros of the Bessel function $J_0$ [SL83, Oka22], so they enter guidance at the same optical frequency (a mode with smaller $V_c$ enters guidance first).

Real optical fibers, however, rarely have a single flat core. Dopants diffuse during fabrication, or engineers deliberately deposit a two-step refractive profile to shape dispersion [BBR16]. Once the permittivity $\varepsilon(r) = b + d\,f(r)$ decreases radially across the core, the $\mathrm{TE}$ and $\mathrm{TM}$ cutoff equations are no longer identical: the $\mathrm{TM}$ operator acquires an extra weight $p(r) = 1/\varepsilon(r)$ that increases outward wherever the refractive index drops.

One might guess that grading the core always pushes $\mathrm{TM}$ cutoffs below $\mathrm{TE}$ cutoffs, or that any nonconstant profile on $[0, 1]$ breaks the tie. Neither guess is quite right.

# The active-core rule for the ground mode {#sec.ground}

For the fundamental mode ($m = 1$), the $\mathrm{TM}_{01}$ cutoff can never exceed the $\mathrm{TE}_{01}$ cutoff:
$$V_c(\mathrm{TM}_{01}) \le V_c(\mathrm{TE}_{01}).$$
Why? Because the fundamental $\mathrm{TE}_{01}$ radial profile $y_1 = r E_\phi$ is positive and strictly increasing in the active core where the index exceeds the cladding value. Plugging $y_1$ into the $\mathrm{TM}$ energy ratio produces a boundary-free Stieltjes integral weighted by the outward rise of $1/\varepsilon$, which pulls the $\mathrm{TM}_{01}$ cutoff strictly downward whenever $1/\varepsilon$ varies inside the active core $[0, R_f]$.

This exact active-core criterion resolves a subtle edge case. If you take a uniform core of radius $a < 1$ and surround it with pure cladding on $(a, 1]$, the profile $f = 1_{[0,a]}$ is nonconstant on $[0, 1]$. Yet its active core is just $[0, a]$, where $1/\varepsilon$ is completely flat, so the $\mathrm{TE}_{0m}$ and $\mathrm{TM}_{0m}$ cutoffs remain tied identically at $j_{0,m}/a$ for every mode $m \ge 1$.

![Two-step graded fiber geometry and all-index mode crossings. Left: normalized radial permittivity $\varepsilon(r)$ with inner core ($r \le a$), outer shoulder ($a < r \le 1$), and cladding ($r > 1$). Right: cutoff differences $V_c(\mathrm{TM}_{0m}) - V_c(\mathrm{TE}_{0m})$ for modes $m = 1, 2, 3$ ($d/b = 1$, $c = 0.3$); the shaded green region marks positive differences (reversal zones), entered once by the blue curve ($m = 2$) and twice by the red curve ($m = 3$), where the nearby crossings at $a = 0.29898$ ($m=2$) and $a = 0.30006$ ($m=3$) nearly coincide at print scale.](figures/fig1_fiber_reversal.pdf)

This geometric separation between constant active-core regions and multi-layer cores drives the reversal phenomenon that appears in higher modes.

# Why higher modes swap places 2m - 2 times {#sec.crossings}

Figure 1 shows what happens when the outer shoulder has positive height $c \in (0, 1)$ ($f = 1$ on $[0, a]$ and $f = c$ on $(a, 1]$). While the $m = 1$ curve stays negative everywhere on $(0, 1)$, the $m = 2$ curve rises above zero once (between two crossings), and the $m = 3$ curve rises above zero twice (between four crossings). In general, for every mode index $m \ge 1$ and every positive contrast $d/b > 0$, the difference $V_c(\mathrm{TM}_{0m}) - V_c(\mathrm{TE}_{0m})$ vanishes at exact count $2m - 2$ radii $a_{m,k}$ and creates $m - 1$ reversal windows where $V_c(\mathrm{TM}_{0m}) > V_c(\mathrm{TE}_{0m})$.

Remarkably, the crossing radii $a_{m,k}$ do not move at all when the refractive contrast $d/b$ changes. Varying the flux jump ratio $h$ across the inner-outer interface $r = a$ from $h = 1$ ($\mathrm{TE}$) to $h = (b+d)/(b+dc) > 1$ ($\mathrm{TM}$) changes the squared cutoff eigenvalue at a rate proportional to $-y(a)\,y'(a^+)/a$, where $y = r \psi$ is the radius-weighted azimuthal field and $p\,y'/r$ is its radial flux. Whenever either $y(a)$ or its derivative $y'(a)$ vanishes at the step $r = a$, the cutoff frequency is insensitive to the jump $h$ (even if the outer field amplitude changes), pinning $V_c(\mathrm{TM}_{0m}) = V_c(\mathrm{TE}_{0m})$ identically for all contrasts. Those two conditions happen precisely when the strictly increasing inner-core phase $x_m(a) = a\,V_c(\mathrm{TE}_{0m}; a)$ hits the $k$-th interlaced Bessel zero $z_k$ in $j_{0,1} < j_{1,1} < \dots < j_{0,m-1} < j_{1,m-1}$ [Wat44, DLMF24].

# Formal and rational verification {#sec.verify}

To anchor the analytical proofs with machine-checked arithmetic, we pair three independent checks. A 30-digit `mpmath` matching calculation reports worst-case vertical cutoff discrepancies $|V_c(\mathrm{TM}_{0m}) - z_k/a_{m,k}|$ of at most $1.94 \times 10^{-21}$ (rounded $1.93 \times 10^{-21}$) across $d/b \in \{0.2, 1, 4\}$ at the 12 computed two-step crossing radii for $m = 2, 3, 4$, while a piecewise-linear NumPy finite-element solver checks smooth-profile sign persistence and 150 random nonincreasing cores for $m = 1$.

In addition, a standalone zero-libm C99 integer rational certifier checks the finite Taylor Bessel bounds and integer witness brackets for the first three radial modes at $a = 1/2$, $c = 99/100$, $b = d = 1$ (confirming, alongside analytical Rayleigh/Sturm comparison, $V_c(\mathrm{TM}_{02}) \approx 5.533868 > 5.532301 \approx V_c(\mathrm{TE}_{02})$, whereas the cutoff difference is negative for modes $m = 1$ and $m = 3$) with byte-identical `-O0 == -O2 == UBSan` output. Finally, the Lean 4 / Mathlib library `CylindricalFiber` (matched by the statement declarations in `lean/Challenge.lean`) proves the interface-elimination lemma, homotopy sign principle, finite ordered crossing count, and three rational witness brackets with zero `sorry` and standard axioms only.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Allan W. Snyder and John D. Love, whose modal formulation in *Optical Waveguide Theory* [SL83], together with Charles Brunet, Pierre-André Bélanger, and Leslie Ann Rusch's three-layer cutoff equations in *Exact Expressions for Vector Mode Cutoff in Three-Layer Step-Index Fibers* [BBR16], led us to the active-core and crossing-count analysis on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

ChatGPT (OpenAI), Gemini (Google) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

The full argument, including every theorem and the Stieltjes and Hellmann-Feynman derivations, is given alongside a verification summary in Section 4 of *Fundamental TE/TM cutoff splitting in cylindrical graded-index fibers and exact 2m - 2 crossings in two-step cores*, with formal proofs in `lean/CylindricalFiber/` and C99 rational bounds in `code/certify_fiber_crossings.c`.

# References {#sec.refs .unnumbered}

**[BBR16]** C. Brunet, P.-A. Bélanger, and L. A. Rusch, *Exact Expressions for Vector Mode Cutoff in Three-Layer Step-Index Fibers*, J. Lightwave Technol. **34** (2016), 3094-3102, doi:10.1109/JLT.2016.2561975.

**[DLMF24]** NIST Digital Library of Mathematical Functions, Chapter 10 (Bessel Functions), Release 1.2.3, https://dlmf.nist.gov/10.21.

**[Oka22]** K. Okamoto, *Fundamentals of Optical Waveguides*, 3rd ed., Academic Press, London, 2022, ISBN 978-0-12-815601-8.

**[SL83]** A. W. Snyder and J. D. Love, *Optical Waveguide Theory*, Chapman and Hall, London, 1983, doi:10.1007/978-1-4613-2813-1.

**[Wat44]** G. N. Watson, *A Treatise on the Theory of Bessel Functions*, 2nd ed., Cambridge University Press, Cambridge, 1944.
