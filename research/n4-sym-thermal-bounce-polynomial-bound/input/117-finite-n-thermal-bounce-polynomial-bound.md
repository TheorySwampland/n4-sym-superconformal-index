# 117. Polynomial thermal bounce bound in a fixed finite-rank N=4 SYM sequence

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/hep-th-open-problems-significance-2026-09-28.md#problem-117) · [Formulation and admission audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/finite-n-thermal-ope-admission-audit-2026-10-26.md) · [Initial survey B2](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/bouncing-singularity-research-survey-2026-10-26.md#b2-quantitative-finite-n-resolution-from-the-thermal-ope)

Stable problem ID: 117. Formulated, reviewed and admitted **2026-10-26**. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

## Selected question

For the normalized dimension-three scalar specified below, does the exact thermal two-point function at the classical second-sheet bounce grow at most polynomially in the central charge along the fixed sequence \(\lambda_N=\sqrt N\)?

**Scope: conditional version / candidate formalization / one-point growth bound.** Finite-rank analyticity is baseline. The new conclusion controls its dependence on rank while the coupling also increases. This is a joint finite-rank and finite-string-length test, not an isolation of quantum-gravity corrections. It does not request an optimal exponent, a neighborhood bound, a crossover profile or a theorem for arbitrary holographic CFTs.

## Theory, operator and thermal state

For each integer \(N\geq3\), use four-dimensional SU(N) N=4 SYM at the conformal origin with
\[
\theta_{\rm YM}=0,\qquad
\lambda_N=g_{\rm YM}^{2}N=\sqrt N,
\qquad c_N=\frac{N^2-1}{4}.
\]
Here \(c_N\) is the Weyl-anomaly central charge, normalized so that a free abelian N=4 multiplet has \(c=1/4\). It is a fixed positive multiple of the stress-tensor two-point coefficient \(C_T\), so polynomial growth in either is equivalent.

Choose \(Z=(X^1+iX^2)/\sqrt2\) from the six real adjoint scalars and the Hermitian half-BPS primary
\[
O_N=\nu_N\bigl(\operatorname{tr}Z^3+
\operatorname{tr}(Z^\dagger)^3\bigr),\qquad
\langle O_N(x)O_N(0)\rangle_{\rm vac}=|x|^{-6},\qquad \nu_N>0.
\]
The trace is in the fundamental representation; the composite denotes its standard renormalized chiral-primary representative. Its dimension is exactly three. At this charge there is no competing holomorphic multitrace made from Z in SU(N), since \(\operatorname{tr}Z=0\); N=2 is excluded because \(\operatorname{tr}Z^3=0\). The real polarization and vacuum normalization fix the probe independently of its thermal value. Protection of the dimension does not protect its ordinary thermal correlator. The standard scalar dictionary is described in [Lee–Minwalla–Rangamani–Seiberg](https://arxiv.org/abs/hep-th/9806074v3).

At every finite N, select the ordinary canonical Gibbs state on \(\mathbb R_{\rm time}\times S^3_R\), with conformal curvature coupling, thermal antiperiodic fermions, zero chemical potentials and no external or symmetry-breaking sources. Take its local flat limit \(R/\beta\to\infty\) at fixed \(\beta>0\), before analytic continuation or any large-N comparison. This is the sphere-to-flat plasma prescription used in [#116](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/problems/116-planar-n4-current-bounce-holomorphy.md), evaluated at the couplings specified here.

**Physical inputs.** Assume this local thermal limit exists, is homogeneous and R-symmetry preserving, and defines the usual finite-N physical-strip correlator and dimension-ordered thermal OPE stated below. Assume the ordinary discrete radial spectrum, with finitely many states below any finite dimension cutoff. These are finite-N QFT/state inputs; constructive existence is outside this conditional target. No N-uniform convergence, coefficient bound, high-dimension cutoff, partition-function estimate or off-strip amplitude bound is assumed. Failure of an input is not a counterexample to the conditional conclusion.

## Observable, continuation and proposition

Use Euclidean complex time \(O(\tau)=e^{\tau\mathcal H}O(0)e^{-\tau\mathcal H}\), and let
\[
G_N(\tau)=\langle O_N(\tau,\mathbf0)O_N(0,\mathbf0)\rangle_{\beta},
\qquad H_N(z)=z^6\beta^6G_N(\beta z),\quad z=\tau/\beta.
\]
The physical germ is on \(0<\operatorname{Re}z<1\). This is the full **local, zero-spatial-separation** two-point function. There is no spatial integration, OPE-sector projection, frequency subtraction or coupling-dependent thermal normalization. R symmetry makes the one-point function vanish, so the full and connected correlators coincide. The vacuum normalization gives \(H_N(r)\to1\) as positive r tends to zero. Conformal scaling removes dependence on the choice of positive \(\beta\).

Fix
\[
r_b=2^{-1/2},\qquad
\gamma(s)=r_b e^{3\pi i s/4},\quad 0\leq s\leq1,
\qquad z_b=\gamma(1)=\frac{-1+i}{2}.
\]
Continue the physical germ from \(r_b\) along this arc, without extra winding or KMS replacement, and write its endpoint value as \(H_N^\gamma(z_b)\). The arc lies in \(0<|z|<1\). Although the external factor \(z^6\) is single-valued, exchanged anomalous dimensions can give nontrivial monodromy; the path is essential. Define this value separately at each finite N, then compare the resulting sequence.

**Determine whether**
\[
\boxed{\exists C\in(0,\infty)\ \exists p\in[0,\infty)\
\exists N_0\in\mathbb N,\ N_0\geq3:\qquad
|H_N^\gamma(z_b)|\leq Cc_N^p
\quad\text{for every integer }N\geq N_0.}
\]
All constants are independent of N. Equivalently, the nonnegative sequence has finite upper growth exponent,
\[
\limsup_{N\to\infty}
\frac{\log\bigl(1+|H_N^\gamma(z_b)|\bigr)}{\log c_N}<\infty.
\]
The negation requires arbitrarily large growth exponents along a subsequence. Violating a guessed value of p, or finding a large value at finitely many ranks, does not refute it. Finite-N finiteness alone does not prove it. An affirmative answer permits bounded values and does not assert that this point is the maximum of a peak.

## Thermal OPE baseline and remaining quantitative gap

For real \(0<r<1\), the finite-N input is
\[
H_N(r)=1+\lim_{L\to\infty}\sum_{0<\delta\leq L}a_{\delta,N}r^\delta.
\]
Here \(a_{\delta,N}\) is the exact sum over all exchanged primaries of dimension \(\delta\), including the thermal one-point functions and temporal tensor contractions. Equal dimensions are grouped before the cutoff; no choice of basis or stress-tensor subseries defines the sum. The coefficients may have either sign.

For \(r_b<r_0<1\), set
\[
M_N(r_0)=\sup_{L\geq0}
\left|\sum_{0<\delta\leq L}a_{\delta,N}r_0^\delta\right|.
\]
The finite-N continuation result in [Komargodski, 2609.31309v2, Eqs. (19)–(20)](https://arxiv.org/pdf/2609.31309v2) supplies
\[
|H_N^\gamma(z_b)-1|
\leq M_N(r_0)
\sqrt{1+\frac{(3\pi/4)^2}{\log^2(r_0/r_b)}}.
\]
Convergence makes each \(M_N(r_0)\) finite, but gives no uniform growth rate. The source's polynomial estimates use heuristic crossover scales; its separate norm bound contains a connected-sum partition function whose expected exponential scale is not a polynomial theorem. These are baseline, not the requested conclusion.

**A possible sufficient route, not a hypothesis:** choose \(r_{0,N}=r_b e^{1/N}<1\) for \(N\geq3\). A proof of \(M_N(r_{0,N})\leq A c_N^q\), with finite N-independent \(A>0\) and \(q\geq0\), would yield the displayed proposition with exponent \(q+1/2\), by the preceding inequality and \(N=O(\sqrt{c_N})\). This route is not necessary and receives no separate ID. A polynomial bound on \(M_N\) at a fixed larger radius is a different, potentially much stronger claim.

Spectral positivity bounds the completed correlator in its physical strip; it does not control these signed partial sums or the selected continuation. Replacing the endpoint by a KMS-equivalent point on the physical sheet changes the question. Fixed-theory Tauberian information also leaves the N-dependence of thresholds and constants uncontrolled; see [2312.13030v2, sections 3.1–3.2](https://arxiv.org/html/2312.13030v2#S3).

## Classical relevance and limits

The standard [AdS5/CFT4 parameter dictionary](https://arxiv.org/abs/hep-th/9711200v3) gives, along the chosen sequence,
\[
g_s=\frac{1}{4\pi\sqrt N},\qquad
\frac{\alpha'}{L_{\rm AdS}^2}=N^{-1/4},\qquad
\frac{G_5}{L_{\rm AdS}^3}\asymp N^{-2}.
\]
Both corrections disappear away from the singular limit, but their near-bounce effects may compete. Their relative contribution is not determined by the proposed bound. Taking infinite coupling first at a fixed finite rank is not used as a definition of an exact pure-gravity theory.

The chosen scalar has the classical bulk mass \(m^2L_{\rm AdS}^2=-3\). For its bounce baseline use the arbitrary-mass retarded result in [Grozdanov–Valach–Vrbica, 2603.15598v3, sections 2–3 and Appendix B](https://arxiv.org/html/2603.15598v3). The connection to our branch is an inference: at the retarded bounce \(t_b=\beta(1+i)/2\), the continued commutator compares \(G(it_b)\) with \(G(-it_b)\). The latter point is in the regular physical strip, whereas \(it_b/\beta=z_b\) is reached by our upper-half-plane continuation. Thus the classical retarded singularity identifies the relevant continued local branch. This is a classical-gravity baseline, not an exact finite-N result.

Integer external dimension requires care. [2510.20894v2, section 2.3, Eqs. (2.42)–(2.55)](https://arxiv.org/html/2510.20894v2#S2.SS3) includes resonant logarithmic terms, including the dimension-three case. Its note added corrects their omission in v1. The generic noninteger stress-sector monodromy formula cannot simply be evaluated at \(\Delta=3\) to conclude that the bounce vanishes. Nor is the regularized sector alone our exact observable.

No fixed-radius complex-neighborhood amplitude bound follows from this point statement. Stokes growth can be exponential off the selected point even when its value grows polynomially. A smoothing width, profile, lower bound and optimal exponent remain separate questions. Likewise, neither sign of the answer establishes whether bulk curvature is resolved.

## Audits and current significance

**Precision A.** The theory sequence, probe, normalization, thermal sector, physical inputs, local observable, branch, limit order, constants and negation criterion are fixed. A proof may use any method; thermal OPE is a motivated route, not a required proof format. The existential exponent is part of a fixed proposition, not a missing convention.

**Open status: Status uncertain, after a completed 2026-10-26 audit.** The general quantitative gap is explicitly identified by the finite-N source. The latest v2, dated October 20, retains that gap. No scope-matching proof or counterexample was located for this authored dimension-three, square-root-coupling sequence. Broader source openness does not establish that this precise specialization is a publicly recognized open conjecture. The [audit record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/finite-n-thermal-ope-admission-audit-2026-10-26.md) separates source claims, corrected versions and exclusions.

**Pure theoretical physics: Tier 2, lower‡.** A complete affirmative result would restrict the exact amplitude at the classical interior-sensitive point to a power of the central charge in a definite UV-complete gauge-theory sequence. This replaces qualitative finiteness with a restriction on amplification beyond physical-strip factorization. Its direct scope is one probe, one point and one joint hierarchy. It supplies neither a finite-G_N mechanism alone nor a whole-correlator scaling solution. **Plausible range: Tier 3 upper–Tier 2 upper; medium confidence.**

**Mathematics: Tier 3, upper‡.** The proposition supplies a uniform growth theorem for a specified family of analytically continued thermal correlators. A general thermal-OPE estimate, constructive QFT result or new resummation method is additional content and is not pre-credited. **Plausible range: Tier 3 upper–Tier 2 lower; medium confidence.**

The **‡** baseline adopts the finite-N analyticity and bound statements of 2609.31309v2 and the classical arbitrary-mass bounce statement of 2603.15598v3 as conditional knowledge, without certifying their complete proofs. The corrected integer-dimension calculation is used within its stated approximate scope. This significance marker is separate from the proposition's finite-N physical inputs. There is no †.

**Negative outcome.** An exact superpolynomial subsequence would rule out the proposed polynomial-amplification scenario for this probe and hierarchy, with physics plausibly Tier 2 lower and mathematics Tier 3 upper. It would not restore a singularity at any finite N. A failure of a proposed partial-sum route, a finite-order calculation or a different coupling trajectory would not settle the proposition.

This is independent of [#116](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/problems/116-planar-n4-current-bounce-holomorphy.md): that entry takes N to infinity at fixed coupling and asks for a current-channel continuation domain, without an amplitude bound. Here continuation occurs at each finite rank for a local scalar before taking a joint rank/coupling asymptotic. Neither conclusion implies the other.
