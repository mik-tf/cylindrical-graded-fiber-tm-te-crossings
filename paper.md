---
title: "Fundamental TE/TM cutoff splitting in cylindrical graded-index fibers and exact 2m - 2 crossings in two-step cores"
author: "Michaël Perreault"
description: "We prove that for 3D cylindrical graded-index optical fibers with bounded nonincreasing permittivity, the fundamental cutoff satisfies TM_01 <= TE_01 with strictness iff 1/eps is not constant a.e. on the active core, and in two-step cores TM_0m - TE_0m has exact count 2m - 2 contrast-independent simple zeros and m - 1 reversal windows for every mode m >= 1."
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
header_title: "TE/TM cutoff splitting and two-step crossings"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    \usepackage{placeins}
    \usepackage{needspace}
    \numberwithin{theorem}{section}\numberwithin{lemma}{section}
    \makeatletter\AtBeginDocument{\let\c@corollary\c@theorem\let\thecorollary\thetheorem}\makeatother
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We analyze the azimuthal cutoff eigenvalues $V_c(\mathrm{TE}_{0m})$ and $V_c(\mathrm{TM}_{0m})$ at the cladding light line of a nonmagnetic, nondispersive three-dimensional cylindrical optical fiber of normalized core radius $r \in [0, 1]$ and permittivity $\varepsilon(r) = b + d\,f(r)$, where $b, d > 0$ and $f \ge 0$ is bounded, nonincreasing, zero for $r > 1$, and nonzero on a subinterval. First, we prove that the fundamental mode satisfies $V_c(\mathrm{TM}_{01}) \le V_c(\mathrm{TE}_{01})$, with strict inequality if and only if $1/\varepsilon$ is not constant almost everywhere on the active-core essential support $[0, R_f]$ of $f$ (showing that truncated step profiles $f = 1_{[0,a]}$ with $a < 1$ are nonconstant on $[0, 1]$ yet yield exact equality $V_c = j_{0,m}/a$). Second, for the two-step core $f = 1_{[0,a]} + c\,1_{(a,1]}$ with fixed $c \in (0, 1)$, every mode index $m \ge 1$, and every contrast $d/b > 0$, we prove via an interface flux-ratio homotopy and rescaled domain variation that $\Delta_m(a) := V_c(\mathrm{TM}_{0m}; a) - V_c(\mathrm{TE}_{0m}; a)$ possesses exact count $2m - 2$ simple zeros on $(0, 1)$ with alternating signs beginning and ending negative, creating $m - 1$ reversal windows ($V_c(\mathrm{TM}_{0m}) > V_c(\mathrm{TE}_{0m})$) whose endpoints depend only on $c$ and $m$ and coincide with crossings of the inner-core phase $x_m(a) = a\,V_c(\mathrm{TE}_{0m}; a)$ through the interlaced Bessel zeros $j_{0,1} < j_{1,1} < \dots < j_{1,m-1}$. Smooth monotone mollifications preserve the strict sign on interior points of each window for fixed $m$. At $a = 1/2$, $c = 99/100$, $b = d = 1$, analytical Rayleigh/Sturm comparison together with a Lean 4 formalization and zero-libm C99 rational certifier verify $x_2(1/2) \in (5/2, 31/10) \subset (j_{0,1}, j_{1,1})$, establishing $V_c(\mathrm{TM}_{02}) > V_c(\mathrm{TE}_{02})$.

**Keywords.** cylindrical optical fibers, graded-index waveguides, azimuthal TE and TM modes, Bessel zero interlacing, Sturm-Liouville comparison, mode-order reversal.

**MSC 2020.** 34B24, 34L15, 78A50, 35Q60.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25837374](https://doi.org/10.5281/zenodo.25837374). Preprint. CC BY 4.0.*

# Introduction {#sec.intro}

In a circularly symmetric dielectric optical fiber with refractive index decreasing radially from core to cladding, the azimuthal ($\ell = 0$) modes decouple cleanly into transverse electric ($\mathrm{TE}_{0m}$) and transverse magnetic ($\mathrm{TM}_{0m}$) families [SL83, Oka22]. When the core permittivity is uniform with $f \equiv 1$ on $[0, 1]$ (the classical step-index fiber), the normalized cutoff frequencies coincide identically: $V_c(\mathrm{TE}_{0m}) = V_c(\mathrm{TM}_{0m}) = j_{0,m}$ for every radial mode number $m \ge 1$, where $j_{\nu,m}$ denotes the $m$-th positive zero of the Bessel function $J_\nu$ [Wat44]. Once the core permittivity is graded or layered, this degeneracy breaks, and the relative ordering of $V_c(\mathrm{TM}_{0m})$ and $V_c(\mathrm{TE}_{0m})$ governs which polarization enters guidance first as the optical frequency increases.

Exact dispersion equations for three-layer step-index fibers were formulated by Brunet, Bélanger, and Rusch [BBR16], who evaluated modal cutoffs numerically across step-index and W-type structures. However, a global spectral proof characterizing (i) the exact necessary and sufficient condition for fundamental splitting $V_c(\mathrm{TM}_{01}) < V_c(\mathrm{TE}_{01})$ across general bounded nonincreasing cores, and (ii) the exact count, simplicity, sign alternation, and contrast-invariance of all cutoff crossings $V_c(\mathrm{TM}_{0m}) = V_c(\mathrm{TE}_{0m})$ at arbitrary mode index $m \ge 1$ in two-step graded cores, does not appear to have been established in the literature.

A dated literature and archive search carried out on 30 December 2026 (with partial index coverage recorded in the provenance archive, and direct reading of [SL83, Oka22, BBR16]) found no prior proof of either the active-core characterization for $m = 1$ or the all-index $2m - 2$ crossing count theorem in two-step cores.

## Formulation at the cladding light line {#sec.formulation}

Consider a nonmagnetic ($\mu = \mu_0$), nondispersive cylindrical dielectric fiber in normalized radial coordinates $r \in [0, \infty)$ with core radius $1$ and relative permittivity
$$\varepsilon(r) = b + d\,f(r), \qquad b > 0,\ d > 0,$$
where $f : [0, \infty) \to [0, \infty)$ vanishes identically for $r > 1$, and on $[0, 1]$ is bounded, nonincreasing, and nonzero on an interval of positive length. Let
$$R_f := \mathrm{ess\,sup}\{r \in [0, 1] : f(r) > 0\} \in (0, 1]$$
denote the outer radius of the active core, so that the essential support of $f$ is $[0, R_f]$ up to null sets.

For azimuthally symmetric ($\partial_\phi = 0$) harmonic fields at wavenumber $k_0$ and propagation constant $\beta > k_0 \sqrt{b}$, let $\psi(r) = E_\phi(r)$ for $\mathrm{TE}$ modes and $\psi(r) = H_\phi(r)$ for $\mathrm{TM}$ modes, and introduce the flux-scaled radial variable $y(r) := r\,\psi(r)$ together with the polarization weight
$$p(r) = \begin{cases} 1 & (\mathrm{TE}), \\ \dfrac{1}{\varepsilon(r)} & (\mathrm{TM}). \end{cases}$$
Across any jump discontinuity of $\varepsilon$, electromagnetic continuity of the tangential components $(E_\phi, B_z)$ for $\mathrm{TE}$ and $(H_\phi, E_z)$ for $\mathrm{TM}$ is equivalent to continuity of $y(r)$ and the weighted radial flux $p(r)\,y'(r)/r$. In the uniform cladding $r > 1$, where $f \equiv 0$ and $\varepsilon \equiv b$, Maxwell's equations reduce to $r^{-1}(r \psi')' - (\kappa^2 + r^{-2})\psi = 0$ with $\kappa^2 := \beta^2 - k_0^2 b > 0$, whose decaying solution is $\psi(r) = C\,K_1(\kappa r)$. Using the Bessel derivative identity $(z K_1(z))' = -z K_0(z)$ [DLMF24] and normalizing $y(r) = \kappa r K_1(\kappa r)$, we have $y(1) \to 1$ and $y'(1^+)/1 = -\kappa^2 K_0(\kappa) \to 0$ as $\kappa \to 0^+$. Setting $V := k_0 \sqrt{d}$, the cutoff eigenvalue problem at the cladding light line $\beta \to k_0 \sqrt{b}^+$ therefore takes the common weighted Sturm-Liouville form
$$-\left(\frac{p(r)\,y'(r)}{r}\right)' = V^2 \frac{p(r)\,f(r)}{r}\,y(r), \qquad r \in (0, 1),$$
with regularity $y(0) = 0$ (specifically $y(r) = O(r^2)$ as $r \to 0^+$) and zero-flux cutoff boundary condition
$$\left(\frac{p\,y'}{r}\right)(1^-) = 0.$$

We next establish compactness of the underlying variational problem. Define the weighted energy space $\mathcal{H}_p := \{y \in AC_{\mathrm{loc}}(0, 1] : y(0) = 0,\ \int_0^1 \frac{p(r)}{r}|y'(r)|^2\,dr < \infty\}$ with energy and mass quadratic forms
$$\mathcal{E}_p[y] := \int_0^1 \frac{p(r)}{r}\,|y'(r)|^2\,dr, \qquad \mathcal{M}_p[y] := \int_0^1 \frac{p(r)\,f(r)}{r}\,|y(r)|^2\,dr.$$
For every $y \in \mathcal{H}_p$ and $r \in (0, 1]$, Cauchy-Schwarz gives
$$|y(r)|^2 = \left|\int_0^r y'(t)\,dt\right|^2 \le \left(\int_0^r t\,dt\right)\left(\int_0^r \frac{|y'(t)|^2}{t}\,dt\right) \le \frac{r^2}{2 p_{\min}}\,\mathcal{E}_p[y],$$
where $p_{\min} := \min\bigl(1, (b + d\,\|f\|_\infty)^{-1}\bigr) > 0$ and $p_{\max} := \max(1, b^{-1}) < \infty$ satisfy $p(r) \in [p_{\min}, p_{\max}]$ for both polarizations. Consequently, $\mathcal{M}_p[y]$ is finite on $\mathcal{H}_p$ with $|y(r)|^2/r = O(r)\,\mathcal{E}_p[y]$ near $r = 0$, while ordinary $H^1([\delta, 1]) \hookrightarrow L^2([\delta, 1])$ compactness holds away from $r = 0$. Consequently, the mass embedding is compact on the orthogonal complement of the null-support subspace $\{y : y' = 0 \text{ on } (0, R_f)\}$, yielding a discrete sequence of positive simple cutoff eigenvalues $0 < V_c(\mathrm{TE}_{01})^2 < V_c(\mathrm{TE}_{02})^2 < \dots$ and $0 < V_c(\mathrm{TM}_{01})^2 < V_c(\mathrm{TM}_{02})^2 < \dots$ characterized by the standard Courant-Fischer min-max principle. Notice that for $r \in (R_f, 1]$, $f = 0$ a.e. forces $(p y'/r)' = 0$, which combined with $(p y'/r)(1^-) = 0$ forces $p y'/r \equiv 0$ on $[R_f, 1]$ and hence $y(r) = y(R_f)$ constant on $[R_f, 1]$.

## Statement of main results {#sec.statements}

Our first main theorem settles the fundamental ($m = 1$) polarization ordering across all bounded nonincreasing core profiles and resolves the role of outer inactive cladding-like core regions.

```{=latex}
\begin{theorem}[Active-core fundamental splitting, $m = 1$]\label{thm.fundamental}
Let $\varepsilon(r) = b + d\,f(r)$ ($b, d > 0$) with $f : [0, 1] \to [0, \infty)$ bounded, nonincreasing, and nonzero on a subinterval, and let $R_f := \mathrm{ess\,sup}\{r \in [0, 1] : f(r) > 0\} \in (0, 1]$. Then the fundamental cutoff frequencies satisfy
\[V_c(\mathrm{TM}_{01}) \le V_c(\mathrm{TE}_{01}),\]
with strict inequality $V_c(\mathrm{TM}_{01}) < V_c(\mathrm{TE}_{01})$ if and only if $1/\varepsilon$ is nonconstant (up to null sets) on the active core $[0, R_f]$. In particular, a truncated step-index profile $f = 1_{[0, a]}$ with $0 < a < 1$ is nonconstant on $[0, 1]$ yet constant on its active core $[0, a]$, giving exact equality $V_c(\mathrm{TM}_{0m}) = V_c(\mathrm{TE}_{0m}) = j_{0,m}/a$ for every $m \ge 1$.
\end{theorem}
```

<!-- statement
id: thm-fundamental
label: PROVED
-->

Figure 1 illustrates Theorem \ref{thm.fundamental} by contrasting constant and truncated step-index profiles (which exhibit exact $\mathrm{TM}_{01} = \mathrm{TE}_{01}$ degeneracy) against graded profiles that vary strictly inside their active core and produce strictly negative splitting $\Delta_1 = V_c(\mathrm{TM}_{01}) - V_c(\mathrm{TE}_{01}) < 0$.

![Active-core fundamental splitting at $d/b = 1$ (Theorem \ref{thm.fundamental}). Left: normalized core profiles $f(r)$ showing the inactive outer zone $r \in (0.6, 1]$ for profiles supported on $[0, 0.6]$. Right: verified fundamental cutoff difference $V_c(\mathrm{TM}_{01}) - V_c(\mathrm{TE}_{01})$ across step, truncated-step, and smooth graded profiles, demonstrating exact zero splitting whenever $f$ is constant on its active core and strict negative splitting whenever $1/\varepsilon$ varies inside $[0, R_f]$.](figures/fig1_active_core_splitting.pdf)

<!-- audio-description
Two-panel comparison at d/b = 1 illustrating Theorem 1.1. The left panel plots normalized core profiles f(r) on r in [0, 1] for the full step 1_[0, 1], truncated step 1_[0, 0.6], parabolic 1 - r^2, and truncated parabolic (1 - (r/0.6)^2)_+, highlighting the inactive outer zone r in (0.6, 1] where the truncated profiles vanish. The right panel plots horizontal bars for V_c(TM_01) - V_c(TE_01), showing exact 0 splitting for Step 1_[0, 1] and Truncated step 1_[0, 0.6] alongside strictly negative splittings for Quartic 1 - r^4 (-0.160), Parabolic 1 - r^2 (-0.252), Linear 1 - r (-0.342), Gaussian (-0.363), and Trunc. parab. [0, 0.6] (-0.420).
-->

In sharp contrast to $m = 1$, higher radial modes ($m \ge 2$) need not obey $V_c(\mathrm{TM}_{0m}) \le V_c(\mathrm{TE}_{0m})$. Our second main theorem gives the exact crossing geometry for the two-step family across all radial indices and contrasts.

```{=latex}
\begin{theorem}[All-index exact $2m - 2$ crossings and contrast-independent reversal windows]\label{thm.crossings}
Fix $c \in (0, 1)$ and consider the two-step core profile $f(r) = 1$ for $r \in [0, a]$ and $f(r) = c$ for $r \in (a, 1]$, parameterized by the inner core radius $a \in (0, 1)$, with permittivity $\varepsilon(r) = b + d\,f(r)$ ($b, d > 0$). For every mode index $m \ge 1$ and every positive dielectric contrast $d/b > 0$, define
\[\Delta_m(a) := V_c(\mathrm{TM}_{0m}; a) - V_c(\mathrm{TE}_{0m}; a), \qquad x_m(a) := a\,V_c(\mathrm{TE}_{0m}; a).\]
Then:
\begin{enumerate}[label=(\arabic*)]
\item The inner-core phase $x_m : (0, 1) \to (0, j_{0,m})$ is $C^1$, strictly increasing, and surjective, with $\lim_{a \to 0^+} x_m(a) = 0$ and $\lim_{a \to 1^-} x_m(a) = j_{0,m}$.
\item The cutoff difference $\Delta_m(a)$ has exact count $2m - 2$ simple zeros $0 < a_{m,1} < a_{m,2} < \dots < a_{m,2m-2} < 1$ on $(0, 1)$, which are strictly independent of the contrast $d/b > 0$ and occur precisely at the unique radii where $x_m(a_{m,k})$ crosses the interlaced Bessel zeros
\[j_{0,1} < j_{1,1} < j_{0,2} < j_{1,2} < \dots < j_{0,m-1} < j_{1,m-1}.\]
\item The sign of $\Delta_m(a)$ alternates across the $2m - 1$ subintervals of $(0, 1)$, beginning negative on $(0, a_{m,1})$ and ending negative on $(a_{m,2m-2}, 1)$ (for $m = 1$, there are zero crossings and $\Delta_1 < 0$ on the sole interval $(0, 1)$). In particular, there are exact count $m - 1$ strictly positive reversal windows $(a_{m,2\ell-1}, a_{m,2\ell})$ ($\ell = 1, \dots, m - 1$) on which $V_c(\mathrm{TM}_{0m}; a) > V_c(\mathrm{TE}_{0m}; a)$, whose endpoints depend only on $c$ and $m$.
\item For each fixed $m \ge 2$ and any fixed interior point $a_*$ of any of the $m - 1$ positive or $m$ negative windows, smooth monotone mollifications $f_\delta$ of the two-step profile preserve the strict sign of $V_c(\mathrm{TM}_{0m}) - V_c(\mathrm{TE}_{0m})$ for all sufficiently small $\delta > 0$.
\item At the rational parameters $a = 1/2$, $c = 99/100$, $b = d = 1$, the second-mode phase satisfies $5/2 < x_2(1/2) < 3/\sqrt{99/100} < 31/10$ inside $(j_{0,1}, j_{1,1})$, yielding strict reversal $V_c(\mathrm{TM}_{02}) > V_c(\mathrm{TE}_{02})$ ($5.53386812 > 5.53230124$) while $V_c(\mathrm{TM}_{01}) < V_c(\mathrm{TE}_{01})$ and $V_c(\mathrm{TM}_{03}) < V_c(\mathrm{TE}_{03})$.
\end{enumerate}
\end{theorem}
```

<!-- statement
id: thm-crossings
label: PROVED
certificate: [results/c99_cert.txt]
-->

Figure 2 displays the exact Bessel-matching curves $\Delta_m(a)$ for $m = 1, 2, 3, 4$ across three contrasts $d/b \in \{0.2, 1.0, 4.0\}$ at $c = 0.3$, showing visually how every contrast curve passes through the exact same $2m - 2$ zeros and forms $m - 1$ shaded positive reversal windows.

![All-index cutoff differences $\Delta_m(a) = V_c(\mathrm{TM}_{0m}; a) - V_c(\mathrm{TE}_{0m}; a)$ for modes $m = 1, 2, 3, 4$ in the two-step core ($c = 0.3$) across three dielectric contrasts $d/b \in \{0.2, 1.0, 4.0\}$ (blue dotted, red solid, green dashed). Shaded bands mark the $m - 1$ contrast-independent reversal windows ($V_c(\mathrm{TM}_{0m}) > V_c(\mathrm{TE}_{0m})$), bounded by the exact $2m - 2$ simple zeros $a_{m,k}$ (vertical dotted lines).](figures/fig2_all_index_crossings.pdf)

<!-- audio-description
Four-panel plot showing Delta_m(a) = V_c(TM_0m; a) - V_c(TE_0m; a) versus inner radius a in (0, 1) at step height c = 0.3 across dielectric contrasts d/b = 0.2, 1.0, and 4.0. Panel m = 1 remains negative everywhere with 0 zeros; panels m = 2, 3, 4 cross zero exactly 2, 4, and 6 times at identical contrast-independent radii a_{m,k}, forming 1, 2, and 3 shaded positive reversal windows where V_c(TM_0m) exceeds V_c(TE_0m).
-->

In the remainder of this paper we prove Theorem \ref{thm.fundamental} in Section \ref{sec.proof1} via a Stieltjes integration-by-parts identity, establish Theorem \ref{thm.crossings} in Section \ref{sec.proof2} via the interface flux-ratio homotopy and rescaled domain variation, and summarize the independent numerical, C99 rational, and Lean 4 verifications in Section \ref{sec.verification}.

# Proof of active-core fundamental splitting {#sec.proof1}

We begin by proving Theorem \ref{thm.fundamental}. The key mechanism is an exact Stieltjes integration-by-parts identity relating the TM Rayleigh quotient of the fundamental TE eigenfunction to the monotone variation of $1/\varepsilon$ strictly inside the active core $(0, R_f)$.

```{=latex}
\begin{lemma}[Active-core flux positivity and Stieltjes quotient identity]\label{lem.stieltjes}
Let $f$ satisfy the hypotheses of Theorem~\ref{thm.fundamental} and let $y_1 \in \mathcal{H}_1$ be a normalized fundamental $\mathrm{TE}_{01}$ eigenfunction with eigenvalue $V_{\mathrm{TE}}^2 := V_c(\mathrm{TE}_{01})^2 > 0$. Choosing the sign so that $y_1 > 0$ on $(0, R_f]$, set $g(r) := y_1'(r)/r$. Then:
\begin{enumerate}[label=(\arabic*)]
\item $g(r) = V_{\mathrm{TE}}^2 \int_r^1 \frac{f(t)\,y_1(t)}{t}\,dt$ is bounded and continuous on $[0, 1]$, strictly positive on $[0, R_f)$, and identically zero on $[R_f, 1]$, so $y_1(r) = y_1(R_f) > 0$ is constant on $[R_f, 1]$.
\item Writing $q(r) := 1/\varepsilon(r)$ (taken equal to its right-continuous nondecreasing representative on $(0, 1)$ with Stieltjes measure $\mu_q$), the TM Rayleigh quotient $R_{\mathrm{TM}}[y_1] := \mathcal{E}_{1/\varepsilon}[y_1]/\mathcal{M}_{1/\varepsilon}[y_1]$ satisfies
\[R_{\mathrm{TM}}[y_1] - V_{\mathrm{TE}}^2 = -\frac{\displaystyle\int_{(0, R_f)} y_1(s)\,\frac{y_1'(s)}{s}\,d\mu_q(s)}{\displaystyle\int_0^1 \frac{f(r)}{\varepsilon(r)}\,\frac{y_1(r)^2}{r}\,dr} \le 0.\]
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-stieltjes
label: PROVED
-->

```{=latex}
\begin{proof}
Since $m = 1$ minimizes the TE Rayleigh quotient on $\mathcal{H}_1$, $|y_1|$ is also a minimizer; by Sturm-Liouville simplicity on $(0, R_f)$ (where $f > 0$ a.e.), $y_1$ has no zeros in $(0, R_f]$ and may be taken strictly positive on $(0, R_f]$. Because $y_1$ solves $-(y_1'/r)' = V_{\mathrm{TE}}^2 (f/r) y_1$ weakly on $(0, 1)$ with $g(1^-) = 0$, $g(r) = y_1'(r)/r$ is absolutely continuous on every $[\delta, 1]$ and satisfies
$$g(r) = V_{\mathrm{TE}}^2 \int_r^1 \frac{f(t)\,y_1(t)}{t}\,dt.$$
From the energy bound $|y_1(t)| \le t (\frac{1}{2}\mathcal{E}_1[y_1])^{1/2}$, the integrand $(f y_1)/t$ belongs to $L^\infty([0, 1])$, so $g$ extends continuously to $r = 0$ with $g(0) < \infty$. On $[R_f, 1]$, $f = 0$ a.e. gives $g(r) = 0$, hence $y_1(r) = y_1(R_f) > 0$. For any $r \in [0, R_f)$, by definition of $R_f = \mathrm{ess\,sup}\{t : f(t) > 0\}$, the set $\{t \in (r, R_f) : f(t) > 0\}$ has positive measure, so $g(r) > 0$ everywhere on $[0, R_f)$. This proves (1).

For (2), define $w(r) := y_1(r)\,g(r)$ for $r \in [0, 1]$. Then $w(0) = 0$, $w(1) = y_1(1)\,g(1) = 0$, $w > 0$ on $(0, R_f)$, $w \equiv 0$ on $[R_f, 1]$, and $w \in W^{1,1}([0, 1])$ because $y_1' = r g \in L^\infty$ and $g' = -V_{\mathrm{TE}}^2 f y_1 / r \in L^\infty$. Differentiating $w$ gives
$$w'(r) = y_1'(r)\,g(r) + y_1(r)\,g'(r) = \frac{(y_1'(r))^2}{r} - V_{\mathrm{TE}}^2\,\frac{f(r)\,y_1(r)^2}{r}.$$
Because $1/\varepsilon$ agrees a.e. with its right-continuous nondecreasing representative $q$ on $(0, 1)$, we have $q(r) - q(0^+) = \mu_q((0, r])$ for a.e. $r \in (0, 1)$. Using $\int_0^1 q(0^+)\,w'(r)\,dr = q(0^+)(w(1) - w(0)) = 0$ and Fubini's theorem,
\begin{align*}
\mathcal{E}_{1/\varepsilon}[y_1] - V_{\mathrm{TE}}^2 \mathcal{M}_{1/\varepsilon}[y_1]
&= \int_0^1 q(r)\,w'(r)\,dr = \int_0^1 (q(r) - q(0^+))\,w'(r)\,dr \\
&= \int_0^1 \left(\int_{(0, r]} d\mu_q(s)\right) w'(r)\,dr = \int_{(0, 1)} \left(\int_s^1 w'(r)\,dr\right) d\mu_q(s) \\
&= -\int_{(0, 1)} w(s)\,d\mu_q(s) = -\int_{(0, R_f)} y_1(s)\,\frac{y_1'(s)}{s}\,d\mu_q(s).
\end{align*}
Dividing by $\mathcal{M}_{1/\varepsilon}[y_1] > 0$ yields (2).
\end{proof}
```

With Lemma \ref{lem.stieltjes} in hand, Theorem \ref{thm.fundamental} follows directly from the positivity of $w$ on $(0, R_f)$ and the Rayleigh characterization of $V_c(\mathrm{TM}_{01})^2$.

```{=latex}
\begin{proof}[Proof of Theorem~\ref{thm.fundamental}]
Since $y_1 \in \mathcal{H}_1 = \mathcal{H}_{1/\varepsilon}$ is an admissible trial function for the TM variational principle, Lemma~\ref{lem.stieltjes}(2) implies
$$V_c(\mathrm{TM}_{01})^2 \le R_{\mathrm{TM}}[y_1] = V_c(\mathrm{TE}_{01})^2 - \frac{\int_{(0, R_f)} w(s)\,d\mu_q(s)}{\mathcal{M}_{1/\varepsilon}[y_1]} \le V_c(\mathrm{TE}_{01})^2,$$
because $w(s) > 0$ on $(0, R_f)$ and $\mu_q \ge 0$. Taking positive square roots gives $V_c(\mathrm{TM}_{01}) \le V_c(\mathrm{TE}_{01})$.

If $1/\varepsilon$ is nonconstant up to null sets on $[0, R_f]$, then there exist $0 < r_1 < r_2 < R_f$ with $q(r_1) < q(r_2)$, so $\mu_q((0, R_f)) \ge \mu_q((r_1, r_2]) = q(r_2) - q(r_1) > 0$. Since $w$ is continuous and strictly positive on $(0, R_f)$, $\int_{(0, R_f)} w(s)\,d\mu_q(s) > 0$, whence $V_c(\mathrm{TM}_{01})^2 \le R_{\mathrm{TM}}[y_1] < V_c(\mathrm{TE}_{01})^2$ strictly.

Conversely, if $1/\varepsilon$ is constant a.e. on $[0, R_f]$, then $f$ is a positive constant $f_0$ a.e. on $[0, R_f]$ and $p = 1/(b + d f_0)$ is constant a.e. on $[0, R_f]$. Because every eigenfunction of either TE or TM satisfies $y'/r = 0$ on $[R_f, 1]$ and $y(0) = 0$, both TE and TM reduce on $[0, R_f]$ to the identical eigenvalue problem $-(y'/r)' = V^2 (f_0/r) y$ with $y(0) = 0$ and $(y'/r)(R_f) = 0$, whose constant factor $p$ cancels identically; hence $V_c(\mathrm{TM}_{0m}) = V_c(\mathrm{TE}_{0m})$ for every $m \ge 1$. For the truncated step profile $f = 1_{[0,a]}$ ($0 < a < 1$), we have $R_f = a$ and $f_0 = 1$, and the Bessel eigenfunctions $y_m(r) = r J_1(V r)$ on $[0, a]$ satisfy $(y_m'/r)(a) = V J_0(V a) = 0$, giving $V_c(\mathrm{TM}_{0m}) = V_c(\mathrm{TE}_{0m}) = j_{0,m}/a$ for all $m \ge 1$.
\end{proof}
```

# Proof of exact all-index 2m - 2 crossings {#sec.proof2}

We now turn to Theorem \ref{thm.crossings}. Let $c \in (0, 1)$, $a \in (0, 1)$, and $f(r) = 1_{[0,a]}(r) + c\,1_{(a,1]}(r)$. Multiplying the TM eigenvalue equation by $b + d > 0$ rescales $p$ to $p(r) = 1$ on $[0, a]$ and $p(r) = h$ on $(a, 1]$, where
$$h_{\mathrm{TE}} = 1, \qquad h_{\mathrm{TM}} = \frac{b + d}{b + d c} > 1.$$
This embeds both polarizations into a single smooth homotopy in the interface flux ratio $h \in [1, \infty)$:
$$-\left(\frac{p_h(r)\,y'(r)}{r}\right)' = V^2 \frac{p_h(r)\,f(r)}{r}\,y(r), \qquad p_h(r) := \begin{cases} 1, & r \in [0, a], \\ h, & r \in (a, 1], \end{cases}$$
with $y(0) = 0$, continuity of $y$ and $p_h y'/r$ at $r = a$, and $(p_h y'/r)(1^-) = 0$. Let $V_m(a, h) > 0$ denote the $m$-th positive cutoff eigenvalue at parameters $(a, h)$, and set $L_m(a, h) := V_m(a, h)^2$.

## Interface elimination and homotopy sign theorem {#sec.homotopy}

On $[0, a]$, the regular solution is $y(r) = A\,r J_1(V r)$ ($A \ne 0$), with $y'(r)/r = A V J_0(V r)$. On $(a, 1]$, putting $w := V \sqrt{c}$, the general solution satisfying $(y'/r)(1^-) = 0$ is $y(r) = B\,r\,\bigl(Y_0(w) J_1(w r) - J_0(w) Y_1(w r)\bigr)$. Defining the outer Bessel combinations
$$D_0(w, a) := Y_0(w) J_0(w a) - J_0(w) Y_0(w a), \qquad D_1(w, a) := Y_0(w) J_1(w a) - J_0(w) Y_1(w a),$$
continuity of $y$ and $p_h y'/r$ at $r = a$ is equivalent to the matching equation
$$h\,w\,J_1(V a)\,D_0(w, a) = V\,J_0(V a)\,D_1(w, a).$$

```{=latex}
\begin{lemma}[Two-interface elimination and fixed-point characterization]\label{lem.elimination}
Let $a \in (0, 1)$ and $V > 0$. Setting $y_{\mathrm{in}} := J_1(V a)$, $d_{\mathrm{in}} := V J_0(V a)$, $y_{\mathrm{out}} := D_1(w, a)$, and $d_{\mathrm{out}} := w D_0(w, a)$ ($w = V\sqrt{c}$), we have $(y_{\mathrm{in}}, d_{\mathrm{in}}) \ne (0, 0)$ and $(y_{\mathrm{out}}, d_{\mathrm{out}}) \ne (0, 0)$. Consequently:
\begin{enumerate}[label=(\arabic*)]
\item If $V$ satisfies the matching equation $h\,y_{\mathrm{in}}\,d_{\mathrm{out}} = d_{\mathrm{in}}\,y_{\mathrm{out}}$ for two distinct values $h_1 \ne h_2$, then either $y_{\mathrm{in}} = y_{\mathrm{out}} = 0$ (i.e., $y(a) = 0$) or $d_{\mathrm{in}} = d_{\mathrm{out}} = 0$ (i.e., $y'(a) = 0$).
\item Conversely, whenever $y_{\mathrm{in}} = y_{\mathrm{out}} = 0$ or $d_{\mathrm{in}} = d_{\mathrm{out}} = 0$, the matching equation holds for every $h > 0$, and if $V$ is the $m$-th positive eigenvalue at some $h_0 > 0$, then $V_m(a, h) = V$ is independent of $h > 0$ for that Sturm-Liouville mode index $m \ge 1$.
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-elimination
label: PROVED
-->

```{=latex}
\begin{proof}
Since $J_0$ and $J_1$ share no positive zeros [Wat44], $(y_{\mathrm{in}}, d_{\mathrm{in}}) \ne (0, 0)$. By the Bessel Wronskian $J_1(z) Y_0(z) - J_0(z) Y_1(z) = 2/(\pi z) \ne 0$ [DLMF24], both $(Y_0(w), J_0(w)) \ne (0, 0)$ and the matrix $\bigl(\begin{smallmatrix} J_0(wa) & -Y_0(wa) \\ J_1(wa) & -Y_1(wa)\end{smallmatrix}\bigr)$ is invertible, so $(y_{\mathrm{out}}, d_{\mathrm{out}}) \ne (0, 0)$. Part (1) is formalized in Lean 4 as \texttt{CylindricalFiber.two\_\allowbreak{}interface\_\allowbreak{}elimination}: subtracting the equations for $h_1 \ne h_2$ yields $(h_1 - h_2)\,y_{\mathrm{in}}\,d_{\mathrm{out}} = 0$, hence $y_{\mathrm{in}}\,d_{\mathrm{out}} = 0$ and $d_{\mathrm{in}}\,y_{\mathrm{out}} = 0$, which by non-simultaneous vanishing forces $(y_{\mathrm{in}} = 0 \land y_{\mathrm{out}} = 0)$ or $(d_{\mathrm{in}} = 0 \land d_{\mathrm{out}} = 0)$.

For (2) (\texttt{CylindricalFiber.two\_\allowbreak{}interface\_\allowbreak{}fixed\_\allowbreak{}point\_\allowbreak{}converse}), if $(y_{\mathrm{in}} = 0 \land y_{\mathrm{out}} = 0)$ or $(d_{\mathrm{in}} = 0 \land d_{\mathrm{out}} = 0)$, both sides of $h\,y_{\mathrm{in}}\,d_{\mathrm{out}} = d_{\mathrm{in}}\,y_{\mathrm{out}}$ vanish identically for all $h > 0$. Moreover, from any matched mode at $h_0 > 0$, scaling the outer amplitude $B$ by $h_0/h > 0$ (when $y(a) = 0$) or leaving $B$ unchanged (when $y'(a) = 0$) satisfies the interface jump condition with unchanged Sturm-Liouville zero count on $(0, 1)$, so the exact $m$-th eigenvalue $V_m(a, h)$ stays constant for all $h > 0$.
\end{proof}
```

Next, we compute the Hellmann-Feynman derivative of $L_m(a, h) = V_m(a, h)^2$ with respect to $h$ and its derivative in $a$ at fixed points, establishing both the global sign formula and simplicity of every crossing.

```{=latex}
\begin{lemma}[Hellmann-Feynman homotopy derivative and crossing simplicity]\label{lem.homotopy}
Fix $a \in (0, 1)$ and $m \ge 1$, and let $y(\cdot; a, h)$ be the $m$-th eigenfunction normalized on $[0, a]$ by $y(r; a, h) = r J_1(V_m(a, h) r)$. Set $x_m(a) := a\,V_m(a, 1) = a\,V_c(\mathrm{TE}_{0m}; a)$ and $M(a, h) := \int_0^a \frac{y^2}{r}\,dr + h c \int_a^1 \frac{y^2}{r}\,dr > 0$. Then:
\begin{enumerate}[label=(\arabic*)]
\item For all $h > 0$, $(a, h) \mapsto V_m(a, h)$ is $C^1$ and satisfies
\[\begin{aligned}
\frac{\partial L_m}{\partial h}(a, h)\,M(a, h)
&= -\frac{y(a; a, h)\,y'(a^+; a, h)}{a} \\
&= -\frac{a\,V_m(a, h)}{h}\,J_0\bigl(a\,V_m(a, h)\bigr)\,J_1\bigl(a\,V_m(a, h)\bigr).
\end{aligned}\]
\item For every $h_1 > 1$, $\mathrm{sgn}\bigl(V_m(a, h_1) - V_m(a, 1)\bigr) = -\mathrm{sgn}\bigl(J_0(x_m(a))\,J_1(x_m(a))\bigr)$.
\item Whenever $J_0(x_m(a_*))\,J_1(x_m(a_*)) = 0$ at $a_* \in (0, 1)$, we have $\Delta_m(a_*) = 0$ and $\Delta_m'(a_*) \ne 0$, with $\Delta_m'(a_*) > 0$ when $J_0(x_m(a_*)) = 0$ and $\Delta_m'(a_*) < 0$ when $J_1(x_m(a_*)) = 0$ (assuming $\partial_a(a V_m(a, h)) > 0$, proved in Lemma~\ref{lem.phase}).
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-homotopy
label: PROVED
-->

```{=latex}
\begin{proof}
Since $L_m(a, h)$ is a simple Sturm-Liouville eigenvalue with coefficients analytic in $h$ and smooth domain variation in $a$, $(a, h) \mapsto V_m(a, h)$ is $C^1$ (in fact real-analytic). Differentiating the Rayleigh identity $\int_0^a \frac{(y')^2}{r}\,dr + h\int_a^1 \frac{(y')^2}{r}\,dr = L_m M(a, h)$ with respect to $h$ at fixed $a$, the $h$-derivatives of $y$ cancel by criticality of $y$ for the Rayleigh quotient, leaving
$$\frac{\partial L_m}{\partial h}\,M(a, h) = \int_a^1 \left(\frac{(y')^2}{r} - L_m c\,\frac{y^2}{r}\right) dr.$$
Integrating the first term by parts on $(a, 1)$ using $-(y'/r)' = L_m c y/r$ and $(y'/r)(1^-) = 0$ yields
$$\int_a^1 y'(r)\,\frac{y'(r)}{r}\,dr = \left[y(r)\,\frac{y'(r)}{r}\right]_{a^+}^{1^-} - \int_a^1 y(r)\left(\frac{y'(r)}{r}\right)' dr = -\frac{y(a)\,y'(a^+)}{a} + L_m c \int_a^1 \frac{y^2}{r}\,dr.$$
The integral cancels, giving $\frac{\partial L_m}{\partial h}\,M(a, h) = -y(a) y'(a^+)/a$. Using $h\,y'(a^+)/a = y'(a^-)/a = V_m J_0(a V_m)$ and $y(a) = a J_1(a V_m)$ proves (1).

For (2), if $J_0(x_m(a)) J_1(x_m(a)) = 0$, then Lemma~\ref{lem.elimination}(2) forces $V_m(a, h) \equiv V_m(a, 1)$ for all $h > 0$, so both sides have sign $0$. Otherwise $J_0(x_m(a)) J_1(x_m(a)) \ne 0$. By Lemma~\ref{lem.elimination}(1)--(2), $J_0(a V_m(a, h)) J_1(a V_m(a, h))$ cannot vanish for any $h \in [1, h_1]$: if it vanished at some $h_*$, then $V_m(a, h_*)$ would be a fixed point independent of $h$ with the same mode index $m$, forcing $V_m(a, 1) = V_m(a, h_*)$, contradiction. By continuity of $h \mapsto V_m(a, h)$, $J_0(a V_m(a, h)) J_1(a V_m(a, h))$ maintains the constant nonzero sign of $J_0(x_m(a)) J_1(x_m(a))$ across $h \in [1, h_1]$. Applying \texttt{CylindricalFiber.homotopy\_\allowbreak{}sign\_\allowbreak{}neg} and \texttt{CylindricalFiber.homotopy\_\allowbreak{}sign\_\allowbreak{}pos} from Lean 4 to $L(h) = L_m(a, h)$ with $p(h) = (a V_m/h) J_0(a V_m) J_1(a V_m)$ proves $V_m(a, h_1)^2 < V_m(a, 1)^2$ when $J_0 J_1 > 0$ and $V_m(a, h_1)^2 > V_m(a, 1)^2$ when $J_0 J_1 < 0$, yielding (2).

For (3), at $a = a_*$ where $x_m(a_*) = z_*$ with $J_0(z_*) J_1(z_*) = 0$, Lemma~\ref{lem.elimination}(2) gives $V_m(a_*, h) \equiv V_* := z_*/a_*$ for all $h \in [1, h_{\mathrm{TM}}]$. Differentiating $\frac{\partial V_m}{\partial h}(a, h) = -\frac{a J_0(a V_m) J_1(a V_m)}{2 h M(a, h)}$ with respect to $a$ at $a = a_*$ and integrating over $h \in [1, h_{\mathrm{TM}}]$ yields
\begin{align*}
\Delta_m'(a_*)
&= \int_1^{h_{\mathrm{TM}}} \frac{\partial^2 V_m}{\partial a\,\partial h}(a_*, h)\,dh \\
&= -\int_1^{h_{\mathrm{TM}}} \frac{a_*}{2 h M(a_*, h)} \left.\frac{\partial}{\partial a}\bigl[J_0(a V_m) J_1(a V_m)\bigr]\right|_{a = a_*} dh.
\end{align*}
If $J_0(z_*) = 0$, then $J_0'(z_*) = -J_1(z_*)$, so $\partial_a[J_0 J_1]|_{a_*} = -J_1(z_*)^2\,\partial_a(a V_m)|_{a_*}$, making the integrand strictly positive whenever $\partial_a(a V_m) > 0$, hence $\Delta_m'(a_*) > 0$. If $J_1(z_*) = 0$, then $J_1'(z_*) = J_0(z_*)$, so $\partial_a[J_0 J_1]|_{a_*} = +J_0(z_*)^2\,\partial_a(a V_m)|_{a_*}$, making the integrand strictly negative, hence $\Delta_m'(a_*) < 0$.
\end{proof}
```

## Monotonicity of the inner-core phase and Bessel zero interlacing {#sec.phase}

To complete the proof of Theorem \ref{thm.crossings}, we establish strict monotonicity and exact boundary limits of $x_m(a) = a V_m(a, 1)$ (and of $a V_m(a, h)$ for every fixed $h > 0$).

```{=latex}
\begin{lemma}[Strict monotonicity and range of the inner-core phase]\label{lem.phase}
For every $m \ge 1$ and every fixed $h > 0$, the rescaled phase $x_m(a, h) := a\,V_m(a, h)$ is $C^1$ and strictly increasing on $a \in (0, 1)$, with $\lim_{a \to 0^+} x_m(a, h) = 0$ and $\lim_{a \to 1^-} x_m(a, h) = j_{0,m}$.
\end{lemma}
```

<!-- statement
id: lem-phase
label: PROVED
-->

```{=latex}
\begin{proof}
Rescale the radial coordinate by $s := r/a \in [0, L]$ where $L := 1/a \in (1, \infty)$, and put $u(s) := y(a s)$. Then $u$ is the $m$-th eigenfunction of
$$-\left(\frac{\tilde{p}(s)\,u'(s)}{s}\right)' = x^2\,\frac{\tilde{p}(s)\,\tilde{f}(s)}{s}\,u(s), \qquad u(0) = 0,\quad u'(L) = 0,$$
where $x = x_m(a, h)$, $\tilde{p}(s) = 1$, $\tilde{f}(s) = 1$ on $[0, 1]$, and $\tilde{p}(s) = h$, $\tilde{f}(s) = c$ on $(1, L]$. Differentiating the Rayleigh identity $\int_0^L \frac{\tilde{p}(u')^2}{s}\,ds = x^2 \int_0^L \frac{\tilde{p}\tilde{f} u^2}{s}\,ds$ with respect to $L > 1$ and using $u'(L) = 0$ (so the boundary variation of the stiffness integral vanishes while the mass integral produces $+x^2 h c u(L)^2/L$; interior $u_L$ terms cancel by criticality) yields
$$\frac{\partial(x^2)}{\partial L}\int_0^L \frac{\tilde{p}(s)\,\tilde{f}(s)\,u(s)^2}{s}\,ds = -x^2\,h c\,\frac{u(L)^2}{L}.$$
Since $u'(L) = 0$ and $s = L$ is a regular point of the linear second-order ODE $-(u'/s)' = x^2 c u/s$, Cauchy uniqueness forces $u(L) \ne 0$ (otherwise $u \equiv 0$ on $(1, L]$ and hence on $[0, L]$). Therefore $\partial(x^2)/\partial L < 0$ strictly for all $L > 1$. Since $L = 1/a$ gives $dL/da = -1/a^2 < 0$ and $x > 0$, we obtain $\partial_a x_m(a, h) > 0$ strictly on $(0, 1)$.

For the limits, note first at $h = 1$ that $c \le f(r) \le 1$ on $[0, 1]$ implies $j_{0,m} \le V_m(a, 1) \le j_{0,m}/\sqrt{c}$ by Rayleigh comparison, and for general fixed $h > 0$, multiplying $p_h$ by $\min(1, h) \le p_h \le \max(1, h)$ bounds $V_m(a, h)$ between fixed positive multiples of $j_{0,m}$ independent of $a$. Multiplying by $a$ yields $\lim_{a \to 0^+} x_m(a, h) = 0$. As $a \to 1^-$, extending any trial function from $[0, a]$ constantly onto $[a, 1]$ gives $V_m(a, h) \le j_{0,m}/a$, i.e., $x_m(a, h) \le j_{0,m}$. Conversely, take $a \ge \max(1/2, 1 - (3 j_{0,m} \sqrt{c})^{-1})$, so $V = x_m(a, h)/a \le 2 j_{0,m}$ and hence $2 V^2 c (1 - a)^2 \le \frac{8}{9} < 1$. On $[a, 1]$, where $p_h \equiv h$, $f \equiv c$, $-(y'/r)' = V^2 c\,y/r$, and $y'(1) = 0$, if $y$ vanished at some $r_0 \in [a, 1)$, then Cauchy-Schwarz gives $|y(r)| \le \sqrt{1 - a}\bigl(\int_{r_0}^1 |y'(t)|^2\,dt\bigr)^{1/2}$ and thus $\int_{r_0}^1 y^2/r\,dr \le 2(1 - a)^2 \int_{r_0}^1 (y')^2/r\,dr$, contradicting $\int_{r_0}^1 (y')^2/r\,dr = V^2 c \int_{r_0}^1 y^2/r\,dr$ (and $y(1) = 0$ would violate Cauchy uniqueness for $y'(1) = 0$). Hence $y$ has no zeros on $[a, 1]$, so all $m - 1$ interior zeros of the $m$-th Sturm-Liouville eigenfunction $y$ on $(0, 1)$ lie strictly inside $(0, a)$. Since $y(r) \propto r J_1(x_m r / a)$ on $[0, a]$, we obtain $x_m(a, h) > j_{1,m-1}$ for $m \ge 2$ (and $x_1(a, h) > 0$ for $m = 1$). Moreover, integrating $-(y'/r)' = V^2 c\,y/r$ from $r \in [a, 1]$ to $1$ yields $\|y'\|_{L^\infty[a,1]} \le 2 V^2 c (1 - a) \|y\|_{L^\infty[a,1]}$; combining this with $\|y\|_{L^\infty[a,1]} \le |y(a)| + (1 - a)\|y'\|_{L^\infty[a,1]}$ gives $\|y'\|_{L^\infty[a,1]} \le \frac{2 V^2 c (1 - a)}{1 - 2 V^2 c (1 - a)^2}|y(a)|$. Continuity of $p_h y'/r$ at $r = a$ ($y'(a^-) = h y'(a^+)$) therefore yields
\[\begin{aligned}
\left|\frac{x_m(a, h)}{a}\,\frac{J_0(x_m(a, h))}{J_1(x_m(a, h))}\right|
&= \left|\frac{y'(a^-)}{y(a)}\right| = h\,\left|\frac{y'(a^+)}{y(a)}\right| \\
&\le \frac{2 h V^2 c (1 - a)}{1 - 2 V^2 c (1 - a)^2} = O(1 - a) \to 0 \qquad (a \to 1^-).
\end{aligned}\]
Because $x_m(a, h) \in (j_{1,m-1}, j_{0,m}]$ (or $(0, j_{0,1}]$ for $m = 1$) on which $|J_1|$ is bounded above while $j_{0,m}$ is the unique zero of $J_0$, it follows that $J_0(x_m(a, h)) \to 0$ and hence $\lim_{a \to 1^-} x_m(a, h) = j_{0,m}$ for every fixed $h > 0$.
\end{proof}
```

Figure 3 illustrates the geometric mechanism of Theorem \ref{thm.crossings}: the strictly increasing inner-core phase curves $x_m(a)$ cross the interlaced Bessel zeros $j_{0,1}, j_{1,1}, \dots, j_{0,m-1}, j_{1,m-1}$ exactly $2m - 2$ times (left panel), while the sign factor $-J_0(x) J_1(x)$ selects the reversal windows and the certified rational witness at $a = 1/2, c = 99/100$ (right panel).

![Mechanism of the $2m - 2$ crossings (Theorem \ref{thm.crossings}). Left ($c = 0.3$): strictly increasing inner-core phase $x_m(a) = a\,V_c(\mathrm{TE}_{0m}; a)$ for $m = 1, 2, 3, 4$ crossing the interlaced Bessel zeros $j_{0,k}, j_{1,k}$ into shaded positive reversal bands $(j_{0,i}, j_{1,i})$. Right ($a = 1/2, c = 99/100, b = d = 1$): sign factor $-J_0(x) J_1(x)$ on $(0, 6.2]$, showing the bracket $[2.5, 3.1] \subset (j_{0,1}, j_{1,1})$ established via C99, Lean, and analytical bounds alongside the rounded witness $x_2(1/2) \approx 2.76615$ giving $V_c(\mathrm{TM}_{02}) > V_c(\mathrm{TE}_{02})$.](figures/fig3_phase_interlacing_witness.pdf)

<!-- audio-description
Two-panel mechanism figure for Theorem 1.2. Left panel plots strictly increasing inner-core phase curves x_m(a) = a V_c(TE_0m; a) for m = 1, 2, 3, 4 at c = 0.3, rising from 0 to j_{0,m} and intersecting horizontal reference lines at the interlaced Bessel zeros j_{0,k} and j_{1,k} inside shaded positive reversal intervals (j_{0,i}, j_{1,i}). Right panel plots the Bessel sign factor -J_0(x) J_1(x) on (0, 6.2], highlighting the positive peak on (j_{0,1}, j_{1,1}), the certified rational bracket [2.5, 3.1], and the m = 2 witness x_2(1/2) around 2.76615 at a = 1/2, c = 99/100, b = d = 1.
-->

We can now assemble the complete proof of Theorem \ref{thm.crossings}.

```{=latex}
\begin{proof}[Proof of Theorem~\ref{thm.crossings}]
Part (1) is Lemma~\ref{lem.phase} at $h = 1$. For (2) and (3), when $m = 1$, $J_0(x_1(a)) J_1(x_1(a)) > 0$ on all of $(0, j_{0,1})$, so by Lemma~\ref{lem.homotopy}(2) $\Delta_1(a)$ has zero crossings and remains strictly negative on the sole interval $(0, 1)$. For $m \ge 2$, by the classical Bessel zero interlacing theorem [Wat44, DLMF24], the positive zeros of $J_0$ and $J_1$ strictly interlace as
$$0 < j_{0,1} < j_{1,1} < j_{0,2} < j_{1,2} < \dots < j_{0,m-1} < j_{1,m-1} < j_{0,m}.$$
Because $J_0(0) = 1 > 0$ and $J_1(x) > 0$ on $(0, j_{1,1})$, the product $J_0(x) J_1(x)$ is strictly positive on $(0, j_{0,1})$ and changes sign simply at each of the $2m - 2$ zeros $z_1 < z_2 < \dots < z_{2m-2}$ in $(0, j_{0,m})$ ($z_{2\ell-1} = j_{0,\ell}$, $z_{2\ell} = j_{1,\ell}$). By Lemma~\ref{lem.homotopy}(2), for every $a \in (0, 1)$ and every $d/b > 0$, $\mathrm{sgn}(\Delta_m(a)) = -\mathrm{sgn}(J_0(x_m(a)) J_1(x_m(a)))$, which depends on $(b, d)$ solely through the sign condition $h_{\mathrm{TM}} > 1$. Applying the formalized Lean 4 theorem \texttt{CylindricalFiber.ordered\_\allowbreak{}crossing\_\allowbreak{}count} to $x_m : (0, 1) \to (0, j_{0,m})$ and $z_1 < \dots < z_{2m-2}$ yields exact count $2m - 2$ strictly increasing crossing radii $0 < a_{m,1} < \dots < a_{m,2m-2} < 1$ (independent of $d/b > 0$) where $x_m(a_{m,k}) = z_k$, with $\Delta_m < 0$ on $(0, a_{m,1})$ and $(a_{m,2m-2}, 1)$ and alternating sign across the $2m - 1$ subintervals, leaving $m - 1$ positive reversal windows $(a_{m,2\ell-1}, a_{m,2\ell})$. By Lemma~\ref{lem.homotopy}(3) and Lemma~\ref{lem.phase} ($\partial_a(a V_m(a, h)) > 0$), $\Delta_m'(a_{m,k}) \ne 0$ at every crossing, so all $2m - 2$ zeros are simple.

For (4), fix $m \ge 2$ and let $a_* \in (0, 1)$ be an interior point of one of the $2m - 1$ sign windows of the two-step profile $f$, so $\Delta_m(a_*) \ne 0$. Consider any family of smooth monotone nonincreasing mollifications $f_\delta \in C^\infty([0, 1])$ converging to $f$ in $L^1([0, 1])$ with $c \le f_\delta \le 1$ (for instance $f_\delta(r) = \frac{1+c}{2} - \frac{1-c}{2}\tanh((r - a_*)/\delta)$). Writing the ODE in first-order canonical form $u_1 = y$, $u_2 = p y'/r$, the coefficients $p_\delta^{-1}$ and $p_\delta f_\delta$ converge in $L^1_{\mathrm{loc}}((0, 1])$ to $p^{-1}$ and $p f$, while uniform bounds $c \le f_\delta \le 1$ and $(b+d)^{-1} \le p_\delta \le b^{-1}$ hold for $\mathrm{TM}$ (with $p_\delta \equiv 1$ for $\mathrm{TE}$) on $[0, 1]$. Defining the compact solution operator $T_\delta$ on $\mathcal{H}_1$ via $(T_\delta y)'(r) = r\,p_\delta(r)^{-1}\int_r^1 (p_\delta f_\delta y)(t)/t\,dt$ with $|y(t)|/t \le \mathcal{E}_1[y]^{1/2}/\sqrt{2}$, $T_\delta \to T$ in operator norm on $\mathcal{H}_1$, so standard compact spectral perturbation implies $V_c(\mathrm{TE}_{0m}; f_\delta) \to V_c(\mathrm{TE}_{0m}; f)$ and $V_c(\mathrm{TM}_{0m}; f_\delta) \to V_c(\mathrm{TM}_{0m}; f)$ as $\delta \to 0^+$. Hence $\Delta_m(f_\delta)$ keeps the strict sign of $\Delta_m(a_*)$ for all sufficiently small $\delta > 0$.

For (5), take $a = 1/2$, $c = 99/100$, and $b = d = 1$. Since $99/100 \le f(r) \le 1$, Rayleigh comparison gives $j_{0,m} \le V_c(\mathrm{TE}_{0m}; 1/2) \le j_{0,m}/\sqrt{99/100}$ for every $m \ge 1$. For $x \in [0, 2]$, grouping alternating terms of $J_0(x) = \sum_{j=0}^\infty \frac{t^{2j}}{(2j)!^2}(1 - \frac{t}{(2j+1)^2})$ with $t = x^2/4 \in [0, 1]$ shows $J_0(x) > 0$ on $[0, 2]$, so $j_{0,1} > 2$. On $[2, \infty)$, the transformed function $u(x) := \sqrt{x}\,J_0(x)$ solves $u'' + (1 + \frac{1}{4x^2})u = 0$ with $1 + \frac{1}{4x^2} \le \frac{17}{16}$; Sturm comparison with $w'' + \frac{17}{16} w = 0$ and $(4\pi)^2 / 17 > 16 \cdot (3.14)^2 / 17 = 1577536 / 170000 > 9$ guarantees that consecutive zeros of $J_0$ in $[2, \infty)$ are separated by strictly more than $3$. Meanwhile $v(x) := \sqrt{x}\,J_1(x)$ solves $v'' + (1 - \frac{3}{4x^2})v = 0$, so consecutive zeros of $J_1$ on $(0, \infty)$ are separated by strictly more than $\pi > 3$. For the alternating series $J_0(x) = \sum_{k=0}^\infty (-1)^k t^k/(k!)^2$ ($t = x^2/4$) with partial sums $S_N(t) := \sum_{k=0}^N (-1)^k t^k/(k!)^2$, successive terms decrease strictly for $k \ge N$ whenever $t < (N + 1)^2$, so an even partial sum $S_N(t)$ gives a strict upper bound and an odd partial sum gives a strict lower bound; similarly, for $2 J_1(x)/x = \sum_{k=0}^\infty (-1)^k t^k/(k!(k+1)!)$ with partial sums $P_N(t) := \sum_{k=0}^N (-1)^k t^k/(k!(k+1)!)$, successive terms decrease strictly from $k = 1$ whenever $t < 6$ (and from $k \ge N$ whenever $t < (N+1)(N+2)$). Moreover, the cubic truncation $P_3(t) = 1 - \frac{t}{2} + \frac{t^2}{12} - \frac{t^3}{144}$ has derivative $P_3'(t) = -\frac{1}{48}\bigl((t - 4)^2 + 8\bigr) < 0$ everywhere, so $P_3(t) \ge P_3(961/400) > 0$ for all $t \in [0, 961/400]$ (i.e., $x \in (0, 3.1]$). Our zero-libm C99 certifier verifies in exact checked 256-bit integer arithmetic that $S_{10}(25/16) < 0$, $S_{10}(25/4) < 0$, $S_9(9) > 0$, $S_{15}(16) > 0$, $S_{16}(81/4) < 0$, $P_3(961/400) > 0$, $P_6(4) < 0$, and $16 \cdot 314^2 > 153 \cdot 10^4$, hence $J_0(5/2) < 0$, $J_0(5) < 0$, $J_0(6) > 0$, $J_0(8) > 0$, $J_0(9) < 0$, $2 J_1(x)/x > 0$ on $(0, 3.1]$, and $J_1(4) < 0$. Combining these finite-sum bounds with the spacing bounds yields strict brackets
$$2 < j_{0,1} < \frac{5}{2} < \frac{31}{10} < j_{1,1} < 4, \qquad 5 < j_{0,2} < 6, \qquad 8 < j_{0,3} < 9.$$
Applying the formalized Lean 4 algebraic inequalities (\texttt{CylindricalFiber.witness\_\allowbreak{}mode1\_\allowbreak{}bracket}, \texttt{rational\_\allowbreak{}witness\_\allowbreak{}bracket}, and \texttt{witness\_\allowbreak{}mode3\_\allowbreak{}bracket}, reducing to $625 < 1584$, $90000 < 95139$, and $8100 < 9900$) yields
\[\begin{aligned}
0 < x_1(1/2) < 2 &< j_{0,1}, \\
\frac{5}{2} < x_2(1/2) < \frac{3}{\sqrt{99/100}} &< \frac{31}{10} \in (j_{0,1}, j_{1,1}), \\
j_{1,1} < 4 < x_3(1/2) < 5 &< j_{0,2}.
\end{aligned}\]
By parts (2) and (3), therefore $V_c(\mathrm{TM}_{01}) < V_c(\mathrm{TE}_{01})$, $V_c(\mathrm{TM}_{02}) > V_c(\mathrm{TE}_{02})$, and $V_c(\mathrm{TM}_{03}) < V_c(\mathrm{TE}_{03})$. High-precision 30-digit \texttt{mpmath} matching reports rounded values $V_c(\mathrm{TE}_{02}) = 5.53230124\dots < 5.53386812\dots = V_c(\mathrm{TM}_{02})$, alongside the negative splittings at $m = 1$ ($2.41221373 < 2.41533466$) and $m = 3$ ($8.67587820 < 8.67810554$).
\end{proof}
```

# Numerical, C99 rational, and Lean 4 verification {#sec.verification}

All analytical claims in Theorems \ref{thm.fundamental} and \ref{thm.crossings} are backed by three supporting computational and formal artifacts: (i) a high-precision `mpmath` and pure-NumPy solver (`code/verify.py`), (ii) a standalone zero-libm C99 integer rational certifier (`code/certify_fiber_crossings.c`), and (iii) a standalone Lean 4 / Mathlib formalization (`lean/CylindricalFiber/`, matched by `lean/Challenge.lean`).

Table 1 lists the 16-digit rounded contrast-independent crossing radii $a_{m,k}$ for $m = 2, 3, 4$ at $c = 0.3$, obtained numerically by bisecting $D_0(w, a) = 0$ or $D_1(w, a) = 0$ along $V = z_k/a$, together with the observed worst-case vertical discrepancy $\max_{d/b \in \{0.2, 1.0, 4.0\}} |V_c(\mathrm{TM}_{0m}) - z_k/a_{m,k}|$ evaluated at each internal unrounded radius $a_{m,k}$ (recorded against $z_k/a_{m,k}$ in `results/verify.txt`).

| $m$ | $k$ | Target $z_k$ | Crossing radius $a_{m,k}$ | $\max |\mathrm{TM} - z_k/a|$ | Sign after $a_{m,k}$ |
|--:|--:|:----------------:|:---------------------:|:--------------------:|:--------------:|
| $2$ | $1$ | $j_{0,1} = 2.40483$ | $0.2989794109046049$ | $4.40 \times 10^{-22}$ | $\mathrm{TM}_{02} > \mathrm{TE}_{02}$ |
| $2$ | $2$ | $j_{1,1} = 3.83171$ | $0.5427968104219709$ | $2.37 \times 10^{-22}$ | $\mathrm{TM}_{02} < \mathrm{TE}_{02}$ |
| $3$ | $1$ | $j_{0,1} = 2.40483$ | $0.1747868085927855$ | $1.32 \times 10^{-21}$ | $\mathrm{TM}_{03} > \mathrm{TE}_{03}$ |
| $3$ | $2$ | $j_{1,1} = 3.83171$ | $0.3000564835361754$ | $8.47 \times 10^{-22}$ | $\mathrm{TM}_{03} < \mathrm{TE}_{03}$ |
| $3$ | $3$ | $j_{0,2} = 5.52008$ | $0.4919692097833921$ | $3.05 \times 10^{-22}$ | $\mathrm{TM}_{03} > \mathrm{TE}_{03}$ |
| $3$ | $4$ | $j_{1,2} = 7.01559$ | $0.6947794490718155$ | $3.05 \times 10^{-22}$ | $\mathrm{TM}_{03} < \mathrm{TE}_{03}$ |
| $4$ | $1$ | $j_{0,1} = 2.40483$ | $0.1234153565892802$ | $1.93 \times 10^{-21}$ | $\mathrm{TM}_{04} > \mathrm{TE}_{04}$ |
| $4$ | $2$ | $j_{1,1} = 3.83171$ | $0.2071662569971458$ | $9.15 \times 10^{-22}$ | $\mathrm{TM}_{04} < \mathrm{TE}_{04}$ |
| $4$ | $3$ | $j_{0,2} = 5.52008$ | $0.3257856055656581$ | $1.52 \times 10^{-21}$ | $\mathrm{TM}_{04} > \mathrm{TE}_{04}$ |
| $4$ | $4$ | $j_{1,2} = 7.01559$ | $0.4434952744488647$ | $3.05 \times 10^{-22}$ | $\mathrm{TM}_{04} < \mathrm{TE}_{04}$ |
| $4$ | $5$ | $j_{0,3} = 8.65373$ | $0.6021630889061688$ | $1.02 \times 10^{-22}$ | $\mathrm{TM}_{04} > \mathrm{TE}_{04}$ |
| $4$ | $6$ | $j_{1,3} = 10.17347$ | $0.7710757459719507$ | $3.05 \times 10^{-22}$ | $\mathrm{TM}_{04} < \mathrm{TE}_{04}$ |

: Rounded 16-digit crossing radii $a_{m,k}$ for $m = 2, 3, 4$ at $c = 0.3$ (30-digit `mpmath` root finding) and worst-case vertical cutoff discrepancies $|V_c(\mathrm{TM}_{0m}) - z_k/a_{m,k}|$ across $d/b \in \{0.2, 1.0, 4.0\}$.

```{=latex}
\FloatBarrier
```

Every crossing radius reported in Table 1 agrees across the tested permittivity contrasts within numerical tolerance, while the largest vertical cutoff discrepancy observed across the twelve crossings is approximately $1.93 \times 10^{-21}$ (bounded above by $1.94 \times 10^{-21}$). Because each crossing radius coincides with an interlaced Bessel zero, every odd-indexed crossing switches the polarization order to $V_c(\mathrm{TM}_{0m}) > V_c(\mathrm{TE}_{0m})$ and every even-indexed crossing restores the fundamental ordering $V_c(\mathrm{TM}_{0m}) < V_c(\mathrm{TE}_{0m})$, realizing the exact alternating crossing counts predicted by Theorem \ref{thm.crossings}.

## Smooth persistence, rational witness, and Lean 4 certification {#sec.witness-cert}

Alongside the exact crossing sweep in Table 1, the verification script tests active-core equality, smooth-profile sign persistence, and the integral Stieltjes identity across step, truncated-step, smooth graded, and random nonincreasing core profiles. The piecewise-linear finite-element solver matches the analytical step and truncated-step eigenvalues within discretization error (for $a \in \{0.3, 0.5, 0.8\}$ and $M = 140$ elements, $\max |\mathrm{TE} - j_0/a| \le 3.93 \times 10^{-2}$ and $\max |\mathrm{TM} - \mathrm{TE}| \le 6.50 \times 10^{-5}$), confirms strict fundamental splitting across all five smooth decreasing profiles and all 150 randomly sampled ten-bin nonincreasing cores (with maximum ratio $0.99170267$), reproduces the Stieltjes quotient identity on the parabolic core to relative error $3.62 \times 10^{-5}$, and verifies strict sign persistence for smooth hyperbolic-tangent mollifications ($\delta = 0.004$) at all fifteen window midpoints for $m = 2, 3, 4$. Table 2 reports rounded numerical cutoff values at the witness configuration ($a = 1/2$, $c = 99/100$, $b = d = 1$).

```{=latex}
\FloatBarrier
\needspace{11\baselineskip}
```

| $m$ | $\mathrm{TE}_{0m}$ | $\mathrm{TM}_{0m}$ | $\mathrm{TM}_{0m} - \mathrm{TE}_{0m}$ | $x_m(1/2)$ | Bessel interval |
|--:|--------------:|--------------:|---------------------:|-----------:|:--------------:|
| $1$ | $2.41533466392$ | $2.41221373133$ | $-0.00312093259$ | $1.20766733$ | $(0, j_{0,1})$ |
| $2$ | $5.53230124123$ | $5.53386812435$ | $+0.00156688312$ | $2.76615062$ | $(j_{0,1}, j_{1,1})$ |
| $3$ | $8.67810554281$ | $8.67587819972$ | $-0.00222734309$ | $4.33905277$ | $(j_{1,1}, j_{0,2})$ |

: Rounded 30-digit numerical values at the certified rational witness ($a = 1/2$, $c = 99/100$, $b = d = 1$) showing $V_c(\mathrm{TM}_{02}) > V_c(\mathrm{TE}_{02})$ where the cutoff difference is negative for $m = 1$ and $m = 3$.

The standalone C99 certifier `code/certify_fiber_crossings.c` executes in pure checked 256-bit unsigned integer rational arithmetic with zero `libm` calls and zero floating-point arithmetic, verifying the exact signs of the finite partial sums $S_{10}(25/16) < 0$, $S_{10}(25/4) < 0$, $S_9(9) > 0$, $S_{15}(16) > 0$, $S_{16}(81/4) < 0$, $P_3(961/400) > 0$, $P_6(4) < 0$, the spacing inequality $16 \cdot 314^2 > 153 \cdot 10^4$, and the three integer witness inequalities ($625 < 1584$, $90000 < 95139$, $8100 < 9900$), together with seven paired sabotage mutations that are all rejected. Across `-O0`, `-O2`, and `-fsanitize=undefined` (`-ffp-contract=off -mno-fma -fno-builtin`), `code/replay.sh` compiles all three configurations cleanly and produces byte-identical outputs (`SHA-256` prefix `ea228217113f`, full digest in `results/c99_cert.txt` with `FMA=0` and zero external math symbols). Finally, `lean/Challenge.lean` provides the eight statement-only challenge declarations (with `sorry` stubs) matched against the proved Lean 4.36.0 / Mathlib v4.36.0 library `CylindricalFiber` (`lean/CylindricalFiber/`), where all eight algebraic, homotopy-sign, finite ordered-crossing, and witness-bracket theorems carry zero `sorry` and depend only on the standard axioms `propext`, `Classical.choice`, and `Quot.sound` (`results/lean_verify.txt`); the Sturm-Liouville / Bessel ODE identification and Rayleigh/Sturm comparison bounds are established analytically in Sections \ref{sec.intro}--\ref{sec.proof2}.

# Concluding remarks {#sec.concluding}

We proved the fundamental cutoff ordering for bounded nonincreasing active cores (nonzero on a subinterval) and counted all higher-mode crossings in two-step cylindrical optical fibers. First, for every bounded nonincreasing core profile $f \ge 0$, the fundamental cutoff satisfies $V_c(\mathrm{TM}_{01}) \le V_c(\mathrm{TE}_{01})$, with strict inequality if and only if $1/\varepsilon$ is not constant almost everywhere inside the active core $[0, R_f]$; this clarifies why truncated step cores $f = 1_{[0,a]}$ remain degenerate despite varying on $[0, 1]$. Second, in the two-step family $f = 1_{[0,a]} + c\,1_{(a,1]}$ ($0 < c < 1$), interface flux-ratio homotopy and rescaled domain variation show that $V_c(\mathrm{TM}_{0m}; a) - V_c(\mathrm{TE}_{0m}; a)$ has exact count $2m - 2$ simple zeros for every $m \ge 1$ and every $d/b > 0$, strictly independent of dielectric contrast, alternating through $m - 1$ reversal windows governed by Bessel zero interlacing and persisting under smooth monotone approximations at interior window points.

Two scope boundaries apply to these results. First, the theorems treat azimuthally symmetric ($\ell = 0$) modes at the cladding light line; hybrid $\mathrm{HE}_{\nu m}$ and $\mathrm{EH}_{\nu m}$ modes ($\nu \ge 1$) and dispersive or magnetic media lie outside the scalar Sturm-Liouville reduction used here. Second, the global $2m - 2$ crossing count is proved for two-step core profiles, while for smooth monotone profiles Theorem \ref{thm.crossings}(4) guarantees window-wise sign persistence for fixed $m$ and sufficiently small mollification width $\delta > 0$ rather than a global count across arbitrary smooth profiles.

# Code and data {#sec.code}

The code and data are archived at https://github.com/mik-tf/cylindrical-graded-fiber-tm-te-crossings (DOI: 10.5281/zenodo.25837374).

The Python verification suite (`code/verify.py`, `code/run_all.py`), the zero-libm C99 integer rational certifier (`code/certify_fiber_crossings.c`, `code/replay.sh`), the Lean 4 formalization (`lean/Challenge.lean`, `lean/CylindricalFiber/`), the figure generators (`figures/make_figures.py`, `intro/figures/make_figures.py`), and all verification logs (`results/`) accompany this manuscript. To reproduce all numerical, C99, and Lean checks:
```bash
python3 code/run_all.py
bash code/replay.sh
```
On a Lean 4.36.0 installation, `cd lean && lake build && lake env lean AxiomsCheck.lean` reproduces the formal proof and axiom audit.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Allan W. Snyder and John D. Love, whose modal formulation in *Optical Waveguide Theory* [SL83], together with the exact three-layer cutoff equations of Charles Brunet, Pierre-André Bélanger, and Leslie Ann Rusch in *Exact Expressions for Vector Mode Cutoff in Three-Layer Step-Index Fibers* [BBR16], is the starting point of the spectral splitting and crossing analysis here.

# Use of AI {#sec.ai .unnumbered}

ChatGPT (OpenAI), Gemini (Google) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, Lean 4 formalization, checks, figures, literature search and drafting.

# References {#sec.refs .unnumbered}

**[BBR16]** C. Brunet, P.-A. Bélanger, and L. A. Rusch, *Exact Expressions for Vector Mode Cutoff in Three-Layer Step-Index Fibers*, J. Lightwave Technol. **34** (2016), 3094-3102, doi:10.1109/JLT.2016.2561975.

**[DLMF24]** NIST Digital Library of Mathematical Functions, Chapter 10 (Bessel Functions), Release 1.2.3, https://dlmf.nist.gov/10.21.

**[Oka22]** K. Okamoto, *Fundamentals of Optical Waveguides*, 3rd ed., Academic Press, London, 2022, ISBN 978-0-12-815601-8.

**[SL83]** A. W. Snyder and J. D. Love, *Optical Waveguide Theory*, Chapman and Hall, London, 1983, doi:10.1007/978-1-4613-2813-1.

**[Wat44]** G. N. Watson, *A Treatise on the Theory of Bessel Functions*, 2nd ed., Cambridge University Press, Cambridge, 1944.
