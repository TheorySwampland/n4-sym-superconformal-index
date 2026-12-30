# 116. Uniform bounce-neighborhood holomorphy for the planar N=4 R-current

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/hep-th-open-problems-significance-2026-09-28.md#problem-116) · [Admission and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/planar-n4-bounce-admission-audit-2026-10-26.md) · [Initial survey](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/bouncing-singularity-research-survey-2026-10-26.md)

Stable problem ID: 116. Formulated, reviewed and admitted **2026-10-26**. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

## Selected question

Does the planar, finite-coupling R-current thermal correlator admit holomorphic continuation through a common, coupling-independent neighborhood of its first upper-right classical bouncing singularity, for all sufficiently large finite 't Hooft coupling?

This is a binary analytic-continuation test for one specified observable. It distinguishes elimination of singularities in a nonshrinking neighborhood from displacement by an amount tending to zero at strong coupling. It does not request a crossover profile or a bulk mechanism, and it does not assert that every finite coupling or every operator has the same behavior.

**Scope: conditional version / candidate formalization / one-current-channel test.** The physical-strip existence assumptions below are explicit inputs. The extension outside that strip is the conclusion. This is a selected current-channel version of the finite-coupling research direction, not an equivalent reformulation of the scalar target or the complete program in the initial survey.

## Theory, current and thermal state

Use four-dimensional SU(N) N=4 SYM, with N an integer at least two,
\[
\theta_{\rm YM}=0,\qquad \lambda=g_{\rm YM}^{2}N\geq1,
\]
and no chemical potentials or external sources. Fix the SU(4) R-symmetry generator
\[
T=\tfrac12\operatorname{diag}(1,-1,0,0),\qquad
\operatorname{tr}_{\boldsymbol4}T^2=\tfrac12.
\]
Let \(J_\mu^T\) be its conserved Noether current. Fix its normalization independently of temperature by
\[
\langle J_\mu^T(x)J_\nu^T(0)\rangle_{\rm vac}
=C_J(N,\lambda)\frac{\delta_{\mu\nu}-2x_\mu x_\nu/x^2}{(x^2)^3},
\qquad j_\mu=J_\mu^T/\sqrt{C_J(N,\lambda)}.
\]
The target uses the spatial component \(j_1\), not the conserved total charge obtained by integrating \(j_0\). Vacuum contact terms are irrelevant to the separated Wightman function below. No frequency-dependent normalization or subtraction is allowed.

The thermal state is selected by a definite thermodynamic prescription. At each fixed N and \(\lambda\), take the canonical Gibbs state on \(\mathbb R_{\rm time}\times S^3_R\), with the standard conformal curvature coupling, bosons periodic and fermions antiperiodic around the thermal circle, and no symmetry-breaking source. Take \(R/\beta\to\infty\) at fixed \(\beta>0\) in local orthonormal frames. This selects the homogeneous, R-symmetry-preserving flat-space plasma at the conformal origin. It avoids choosing a finite-volume ensemble on an unregulated flat scalar moduli space.

**Physical inputs.** Assume this flat local thermal limit exists for the stated parameter family, preserves the stated symmetries, and that the spatial-integral and planar limits in the next section exist locally uniformly on the physical strip. These assumptions specify the equilibrium sector and its ordinary planar thermal response; they impose no off-strip continuation or high-frequency remainder estimate. Constructive existence of N=4 SYM and of this plasma limit is outside this conditional target. Failure of an input must be reported as such, not called a counterexample to the extension conclusion.

## Observable and order of limits

Use Lorentzian Heisenberg time \(j_1(t)=e^{iHt}j_1(0)e^{-iHt}\). Put \(z=t/\beta\) and
\[
S=\{z\in\mathbb C:|\operatorname{Im}z|<\tfrac12\}.
\]
After the flat local thermal limit just specified, define
\[
\begin{aligned}
C_{N,\lambda}(z)
&=\beta^3\lim_{L/\beta\to\infty}
\int_{|\mathbf x|<L}d^3\mathbf x\,
\left\langle
j_1(\beta z-i\beta/2,\mathbf x)j_1(0,\mathbf0)
\right\rangle_{\beta,N,\lambda},\\
C_\lambda(z)&=\lim_{N\to\infty}C_{N,\lambda}(z),\qquad z\in S.
\end{aligned}
\]
In the second line \(\lambda\) is held fixed, so \(g_{\rm YM}^2=\lambda/N\). The factor \(\beta^3\) makes the response dimensionless: the current has scaling dimension three and the spatial integration removes three powers. The thermal one-point function vanishes by the selected symmetries. Conformal scaling permits fixing \(\beta=1\); the displayed \(\beta\) keeps the time convention visible.

The order is **flat thermodynamic limit, spatial integral, planar limit at fixed finite coupling, then analytic continuation**. The physical-input assumption gives \(C_\lambda\in\operatorname{Hol}(S)\). No large-frequency limit, probe-dimension limit or simultaneous N/coupling scaling is used to define it. It is the full zero-spatial-momentum two-sided Wightman response, not a selected OPE sector or a retarded response.

## Common continuation domain and proposition

In these conventions the first upper-right classical bounce is
\[
z_b=\tfrac12+i.
\]
Fix the vertical segment
\[
\Gamma=\{\tfrac12+is:0\leq s\leq1\},
\qquad
\Omega_\epsilon=S\cup\{z:\operatorname{dist}_{\mathbb C}(z,\Gamma)<\epsilon\},
\quad0<\epsilon\leq\tfrac18.
\]
Distance is Euclidean. The domain includes a disk of radius \(\epsilon\) about \(z_b\), connects it to the physical strip through the fixed vertical corridor, and avoids the ordinary imaginary-axis coincidence points. It is open and star-shaped about \(1/2\). Consequently any holomorphic extension agreeing on S is unique; there is no adjustable sheet or coupling-dependent detour.

**Determine whether**
\[
\boxed{
\exists\epsilon\in(0,\tfrac18]\ \exists\lambda_0\in[1,\infty)
\ \forall\lambda\in[\lambda_0,\infty):
\ \exists F_\lambda\in\operatorname{Hol}(\Omega_\epsilon),
\quad F_\lambda|_S=C_\lambda .}
\]
Every coupling quantified here is a finite real number. The same \(\epsilon\) must work for the entire strong-coupling tail. Its numerical value and the threshold are existential outputs, not unselected formulation conventions.

There is **no** coupling-uniform bound on \(F_\lambda\), and no requirement that the extensions converge locally uniformly as \(\lambda\to\infty\). Such extra conditions would conflict with recovering a singular classical limit. Neither global entireness nor absence of ordinary OPE singularities is asserted.

The logical negation requires failure for arbitrarily large finite coupling, for every permitted common width. In particular, genuine singularities on the selected continuation with \(\lambda_n\to\infty\) and \(z_n\to z_b\) refute the proposition even if \(C_{\lambda_n}\) is regular at the old point itself. One obstruction at one finite coupling does not suffice. A corridor obstruction away from \(z_b\) also refutes the exact statement, but must be distinguished from survival of the bounce in the physical interpretation.

## Classical benchmark and formulation audit

The exact infinite-coupling current benchmark in [2304.12339v2, section 9.2, Eq. (111)](https://arxiv.org/html/2304.12339v2#S9.SS2) has, up to a nonzero normalization fixed by the current convention, dimensionless two-sided Fourier response
\[
\widehat C_\infty(\nu)\propto
\frac{\nu^2}{\cosh(\nu/2)-\cos(\nu/2)},\qquad \nu=\beta\omega,
\]
with Fourier kernel \(e^{-i\nu z}\). For positive large \(\nu\), the reciprocal denominator expands as
\[
2e^{-\nu/2}+4e^{-\nu}\cos(\nu/2)+O(e^{-3\nu/2}).
\]
The first term gives the ordinary thermal singularity; the second gives third-order poles at \(z=\pm1/2+i\). The exact time representation in [2511.09616v1, Eqs. (18)–(19)](https://arxiv.org/html/2511.09616v1#S2.SS1) confirms the continuation. The commonly quoted retarded bounce \((1+i)/2\) is a different time convention and observable; it is not the center used here.

**Precision A.** The formulation audit passes: the theory, current, normalization, state selection, conditional inputs, spatial integration, limits, time shift, continuation domain and quantifiers are fixed. The conclusion is a recognizable existence proposition. A proof need not calculate the entire correlator; a claimed refutation must establish the negation above for the exact response. Neither absence of a constructive gauge-theory construction nor uncertainty about the answer creates a remaining choice in this conditional statement.

## Literature-status audit

**Open status: Status uncertain, after a completed audit on 2026-10-26.** The finite-coupling SYM direction is explicitly open in [2610.12311v1, section 4](https://arxiv.org/html/2610.12311v1#S4), but that does not establish openness of this stronger common-neighborhood, integrated-current specialization. Its reported perturbative SYM shifts cite work listed as forthcoming; no publicly inspectable exact completion was located in the bounded search.

The principal exclusions are:

- [Waeber–Schäfer, 1804.01912v3](https://arxiv.org/abs/1804.01912v3), corrects earlier gauge-field equations and computes finite-coupling transport, spectral and QNM corrections. Finite-order \(\lambda^{-3/2}\) information does not control the exact high-frequency continuation required here. A pole shift in a truncation is not an exact counterexample.
- [Komargodski, 2609.31309v1, sections 2–3](https://arxiv.org/html/2609.31309v1#S2), establishes a finite-central-charge local-scalar continuation result. Taking N to infinity requires additional uniform control; spatially integrating a current is also a different observable.
- [OPE = QNM, 2607.24909v1, section 2.3](https://arxiv.org/html/2607.24909v1#S2.SS3), analyzes continuation at fixed momentum; [2607.24919v1, section 4.5](https://arxiv.org/html/2607.24919v1#S4.SS5), uses the infinite-coupling R-current as a thermal-bootstrap benchmark. Neither gives the stated finite-coupling extension.
- The exact NS5 reflection kernel, SYK examples, two-dimensional backreaction, and prescribed regular AdS geometries in the [survey](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/bouncing-singularity-research-survey-2026-10-26.md) do not settle this current-channel proposition. KMS analyticity supplies S, not the attached tube.

## Current significance

**Pure theoretical physics: Tier 2, lower‡.** An affirmative theorem would exclude arbitrarily close displaced singularities in a specified nonperturbative planar observable for all sufficiently large finite coupling. This would settle a sharp finite-string-length question in AdS5/CFT4 beyond the known classical spectrum and lower-dimensional mechanisms. Its scope is one integrated current channel and a local continuation domain. It does not supply a smoothing scale, peak height, crossover profile, interior geometry, infalling-observer dynamics or a theorem for all probes.

**Mathematics: Tier 3, upper‡.** The direct result is a uniform domain of analytic continuation for one fixed family of interacting thermal QFT correlators. This is a focused mathematical-physics statement. A general OPE convergence theorem, quantitative resummation method or exact correlator formula would be extra content and is not pre-credited.

**Plausible ranges and confidence:** physics Tier 3 upper–Tier 2 upper, medium; mathematics Tier 3 upper–Tier 2 lower, medium. **‡** adopts the September finite-N result and October cigar result identified above as conditional knowledge baselines, without incorporating them as hypotheses of this proposition or independently verifying their complete proofs. There is no † because the selected statement is fixed.

The initial survey's physics Tier 2 upper / mathematics Tier 2 lower assessed a larger, unfinished determination including a local profile. Those ratings are not transferred to this narrower analytic test.

**Negative answers.** A controlled sequence of genuine displaced bounce singularities at arbitrarily large finite coupling could merit Tier 2 lower physics significance by distinguishing persistence from elimination in this channel. A failure confined to an unrelated corridor obstruction is a more focused result and would generally merit Tier 3. Refuting the assertion does not imply that the original point is singular, that all possible continuations fail, or that spacetime singularities survive quantum gravity. Mathematical significance follows the actual analytic result proved.

**First research steps.** Reproduce the benchmark with the fixed time convention; analyze the exact high-frequency sector while separating it from finite-order higher-derivative data; then prove continuation on a common tube or identify genuine singularities approaching the fixed segment. The larger crossover-profile program remains a B-grade extension and receives no additional stable ID.
