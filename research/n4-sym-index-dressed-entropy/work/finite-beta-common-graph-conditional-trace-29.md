# Complete conditional trace on the common graph

Date: 2026-10-23. The fifth-periodic physical graph has an additional nesting property that closes a complete one-coordinate integration, including its five rotated sectors and every connector. At a slightly strengthened half-period margin, the annulus between the graph and its \(p\)-translate contains exactly one simple scalar pole and one doubled-flavor pole per spectator. The physical poles and the zeros of the transport multiplier lie on four disjoint nested curves, uniformly over arbitrary distinct spectator positions on the same graph.

The exact unweighted integral is consequently a grouped finite Bethe trace of degree \(3M\), where \(M\) is the number of spectators. The same conclusion holds for every Laurent mark, with the Bethe target shifted explicitly. This extends [the unit-circle conditional formula](finite-beta-monodromy.md) to the complete independent physical graph of [batch 28](finite-beta-triangular-product-cycle-28.md). It is a full-source conditional identity, not an estimate of the remaining signed spectator integral or a proof of the entropy prediction. The new derivation awaits independent review.

## Common graph and strengthened margin

Keep the actual physical parameters

\[
\beta=\frac{\pi}{\sqrt{15}},\qquad \gamma=\frac{\pi}{5},\qquad
\zeta=e^{2i\gamma},\qquad
p=e^{-\beta-i\gamma},\qquad
t=e^{-\delta}\zeta,\qquad
v=e^{\delta/2}p\zeta^2,\qquad tv^2=p^2.
\tag{1}
\]

The physical sequence is \(\delta=\delta_N=\beta/N^2\). Let

\[
\Gamma=\{e^{h(\theta)+i\theta}:\theta\in\mathbb R/(2\pi\mathbb Z)\},
\qquad h(\theta+2\gamma)=h(\theta),
\tag{2}
\]

be a smooth common radial graph, and set

\[
B_h=\sup_\theta|h(\theta+\gamma)-h(\theta)|,\qquad
m_h=\beta-B_h.
\tag{3}
\]

The additional hypothesis needed here is

\[
\boxed{m_h>2\delta.}
\tag{4}
\]

It implies the full pair-pole avoidance criterion \(B_h<\beta-\delta/2\) from batch 28. For its unsmoothed explicit all-rank graph, equation (21) there gives \(m_h\ge2\beta/(5\sqrt N)>2\beta/N^2\) for \(N\ge3\). A sufficiently small smoothing preserves the strict inequality. The optimized tilt also satisfies (4) for every sufficiently large \(N\). The certified rank-\(16,32,64\) graphs satisfy it by their already recorded strict margins.

Write \(\Omega\) for the bounded interior of \(\Gamma\). At output angle \(\theta\), the logarithmic radial gap between \(\Gamma\) and \(p\Gamma\) is

\[
d_h(\theta)=\beta+h(\theta)-h(\theta+\gamma),
\qquad m_h\le d_h(\theta)\le\beta+B_h.
\tag{5}
\]

Thus \(p\overline\Omega\subset\Omega\), with a strict radial gap. The annulus between \(p\Gamma\) and \(\Gamma\) is a fundamental domain for \(\mathbb C^\times/p^{\mathbb Z}\): its iterates by \(p^n\) are nested, disjoint in their interiors, and cover \(\mathbb C^\times\), because \(h\) is bounded.

Fifth-periodicity gives the exact curve identities

\[
t\Gamma=e^{-\delta}\Gamma,\qquad
v\Gamma=e^{\delta/2}p\Gamma,\qquad
\frac p t\Gamma=e^\delta p\Gamma,\qquad
\frac p v\Gamma=e^{-\delta/2}\Gamma.
\tag{6}
\]

These are identities of complete curves, including their connectors. They would not hold for a shared-cutoff configuration-space contour.

Choose a small outward displacement \(\Gamma_\rho=e^\rho\Gamma\), where \(0<\rho<\delta/2\). At each angular coordinate, (4)--(6) give the strict ordering

\[
\boxed{
p\Gamma_\rho\ \prec\ v\Gamma\ \prec\ \frac p t\Gamma\
\prec\ t\Gamma\ \prec\ \frac p v\Gamma\
\prec\ \Gamma\ \prec\ \Gamma_\rho .}
\tag{7}
\]

Here \(\prec\) means radial nesting of the corresponding star-shaped curves. The only comparison in (7) that uses more than \(\delta>0\) is \(e^\delta p\Gamma\prec e^{-\delta}\Gamma\), which is exactly \(d_h(\theta)>2\delta\). This explicit ordering is the useful content of the strengthened margin.

## Complete physical conditional source

For \(\Gamma_e(z)=\Gamma_e(z;p,p)\) and \(\theta(z)=\theta_p(z)\), retain

\[
\begin{aligned}
W(x)&=
\frac{\Gamma_e(tx)\Gamma_e(t/x)\Gamma_e(vx)^2\Gamma_e(v/x)^2}
{\Gamma_e(x)\Gamma_e(1/x)},\\
R(x)&=-x\,
\frac{\theta(tx)\theta(vx)^2}{\theta(t/x)\theta(v/x)^2}.
\end{aligned}
\tag{8}
\]

The exact balanced transport identities are

\[
W(px)=R(x)W(x),\qquad R(px)=R(x).
\tag{9}
\]

Fix \(M\ge1\) distinct spectators \(z_1,\ldots,z_M\in\Gamma\), and define

\[
f(y)=\prod_{j=1}^M W(y/z_j),\qquad
Q(y)=\prod_{j=1}^M R(y/z_j).
\tag{10}
\]

Then \(f(py)=Q(y)f(y)\) and \(Q(py)=Q(y)\). All original modular and gamma factors remain in these functions; \(Q\) is not a multiplier of a periodic source truncation.

Let \(\mathcal A_\rho\) be the annulus between \(p\Gamma_\rho\) and \(\Gamma_\rho\). The physical poles of \(f\) in this annulus are precisely

\[
y=tz_j\quad\text{of order one},\qquad
y=vz_j\quad\text{of order two},\qquad 1\le j\le M.
\tag{11}
\]

Indeed the inward gamma pole families are \(tp^kz_j\) and \(vp^kz_j\), with orders \(k+1\) and \(2(k+1)\). Equation (7) places their \(k=0\) members inside \(\mathcal A_\rho\); every \(k\ge1\) member is below its inner boundary by the same nesting. Their reciprocal families are above its outer boundary. The vector factor is \(-x^{-1}\theta_p(x)^2\), which has zeros but no poles. Thus no vector denominator pole or descendant has been omitted.

The divisor of \(Q\) on the same fundamental annulus is equally explicit:

| Type | Representative | Multiplicity |
| --- | --- | --- |
| Pole | \(tz_j\) | \(1\) |
| Pole | \(vz_j\) | \(2\) |
| Zero | \(pz_j/t\) | \(1\) |
| Zero | \(pz_j/v\) | \(2\) |

All four families lie on the distinct curves of (7). There is consequently no pole-zero cancellation for \(Q\), uniformly over distinct spectators on \(\Gamma\). The degree of the elliptic function \(Q\) is exactly

\[
\boxed{\deg Q=3M.}
\tag{12}
\]

Distinct spectators on \(\Gamma\) cannot differ by a nonzero power of \(p\), because its iterated curves are disjoint. The distinct-family separation in (7) also prevents a scalar pole from coinciding with a doubled-flavor pole. The same layer argument excludes zeros of \(f\) at every pole in (11), so its order there agrees exactly with the pole order of \(Q\).

## Weighted physical residue

Changing \(y\) from \(\Gamma\) to \(\Gamma_\rho\) crosses no pole of \(f\). Subtracting the inner annular boundary and using (9) gives

\[
\boxed{
\oint_{\Gamma_\rho}(1-Q(y))f(y)\frac{dy}{2\pi i y}
=
\sum_{j=1}^M
\left[
\operatorname{Res}_{y=tz_j}f(y)\frac{dy}{y}
+\operatorname{Res}_{y=vz_j}f(y)\frac{dy}{y}
\right].}
\tag{13}
\]

This identity retains the weight \(1-Q\). It does not state that the unweighted integral equals this physical-pole sum, or that the integral of \(Qf\) vanishes.

For completeness, the physical residues are the same exact expressions as on the unit circle, with the actual complex spectators retained. Set

\[
K_p=(p;p)_\infty,\qquad
c_p=\frac12-2\sum_{m\ge1}\frac{p^m}{(1-p^m)^2}.
\tag{14}
\]

At a scalar pole,

\[
\operatorname{Res}_{y=tz_e}f(y)\frac{dy}{y}
=
\frac{\Gamma_e(t^2)\Gamma_e(v/t)^2}
{K_p^2\Gamma_e(t^{-1})\Gamma_e(t)\Gamma_e(v)^2}
\prod_{j\ne e}W(tz_e/z_j).
\tag{15}
\]

At a doubled-flavor pole, define

\[
H_e(q)=
\frac{\Gamma_e(tv e^q)\Gamma_e((t/v)e^{-q})
\Gamma_e(v^2e^q)^2}
{\Gamma_e(ve^q)\Gamma_e(v^{-1}e^{-q})}
\prod_{j\ne e}W(ve^qz_e/z_j).
\tag{16}
\]

Then

\[
\operatorname{Res}_{y=vz_e}f(y)\frac{dy}{y}
=K_p^{-4}[H_e'(0)+2c_pH_e(0)].
\tag{17}
\]

In particular, the derivative of the complete remaining spectator interaction is present. Formula (17) is not replaced by a scalar multiplicity.

## Unweighted Bethe trace

The unweighted closed coordinate has a different exact residue representation. Define

\[
G(y)=\frac{f(y)}{1-Q(y)}.
\tag{18}
\]

At every physical pole in (11), the numerator and \(Q\) have the same pole order with nonzero leading coefficients. Thus \(G\) is holomorphic there. Its only possible poles in \(\mathcal A_\rho\) are the solutions of \(Q=1\), including multiplicity; some may be removable when a zero of \(f\) is also present.

There are \(3M\) such elliptic solutions counted with multiplicity by (12). Since there are finitely many, \(\rho\) can be chosen in \((0,\delta/2)\) so that neither annular boundary contains one. The exact identity

\[
G(y)-G(py)=f(y)
\tag{19}
\]

now gives the complete unweighted conditional integral

\[
\boxed{
\mathfrak B_M(\boldsymbol z)
:=
\oint_\Gamma f(y)\frac{dy}{2\pi i y}
=
\sum_{\substack{Q(q)=1\\q\in\mathcal A_\rho}}
\operatorname{Res}_{y=q}\frac{f(y)}{1-Q(y)}\frac{dy}{y}.}
\tag{20}
\]

At simple roots this is

\[
\boxed{
\mathfrak B_M(\boldsymbol z)
=-\sum_{\substack{Q(q)=1\\q\in\mathcal A_\rho}}
\frac{f(q)}{qQ'(q)}.}
\tag{21}
\]

Equations (20)--(21) integrate the whole graph, not a selected fundamental angular sector. The five rotated arcs and their connectors have already been combined into the left side. There is no omitted cap or endpoint current.

The result is independent of the representative annulus. At a simple root, \(f(pq)=f(q)\) and \(pqQ'(pq)=qQ'(q)\). More generally, (19) shows that the germs of \(G(py)\) and \(G(y)\) differ by the holomorphic function \(-f(y)\) near a Bethe root that is not a physical pole. Their residues therefore agree under period change, including at a multiple root. A root crossing a chosen annular boundary is a change of representative of the same grouped elliptic trace.

Multiple roots must be evaluated through (20), or through one contour enclosing the complete colliding group before taking a limit. The conditional integral on the left is holomorphic in the spectator parameters on a neighborhood of the admissible product graph. Consequently its complete residue sum extends through coincident spectators and root collisions. Individual terms in (21) can diverge there; the theorem supplies no separate absolute bound for them.

## Laurent mark

For each integer \(k\), put

\[
G_k(y)=\frac{y^k f(y)}{1-p^kQ(y)}.
\tag{22}
\]

The physical-pole cancellation still holds, and

\[
G_k(y)-G_k(py)=y^k f(y).
\tag{23}
\]

The complete marked functional therefore obeys

\[
\boxed{
\oint_\Gamma y^k f(y)\frac{dy}{2\pi i y}
=
\sum_{\substack{Q(q)=p^{-k}\\q\in\mathcal A_\rho}}
\operatorname{Res}_{y=q}
\frac{y^k f(y)}{1-p^kQ(y)}\frac{dy}{y}.}
\tag{24}
\]

For simple roots, its summand is

\[
-\frac{q^k f(q)}{p^k qQ'(q)}.
\tag{25}
\]

Every target still has degree \(3M\). The entire block in (24) is invariant under replacing any root representative by its \(p\)-translate. A finite Laurent insertion is thus handled exactly by a finite sum of complete target traces. For an infinite source expansion, a further convergence argument is necessary; the individual root terms are not licensed for separate absolute summation.

## Exact full-index use and remaining estimate

Let \(N=M+1\), keep the original regulator \(\delta_N\), and set

\[
I_{1,\delta_N}=(p;p)_\infty^2
\Gamma_e(t;p,p)\Gamma_e(v;p,p)^2.
\tag{26}
\]

The full \(SU(N)\) scalar normalization is retained throughout. For the ratio-dependent pair density, the normalized \(U(N)\) and \(SU(N)\) torus integrals agree; this is the elementary center quotient, not introduction of a decoupled \(U(1)\) multiplet. The pole-free common-graph homotopy and ordinary Fubini integration at fixed rank give the exact formula

\[
\boxed{
\mathcal I_N^{SU}
=
\frac{I_{1,\delta_N}^{\,N-1}}{N!}
\oint_{\Gamma^{N-1}}
\left[\prod_{i<j<N}W(z_i/z_j)\right]
\mathfrak B_{N-1}(\boldsymbol z)
\prod_{j<N}\frac{dz_j}{2\pi i z_j}.}
\tag{27}
\]

The integrand \(\mathfrak B_{N-1}\) is the complete grouped trace (20), not a chosen Bethe branch. This closes an entire independent coordinate while preserving all spectator source interactions and the inherited Weyl and Cartan factors.

The result does not turn (27) into an ordinary rank-\((N-1)\) index: its conditional target trace is a new spectator-dependent insertion, with roots and Jacobians that move with all remaining coordinates. Reapplying a bare pair-kernel formula without that insertion would change the integral. A useful next estimate must control this complete trace, or a source class stable under repeated conditional integration, before taking a modulus. Neither the weighted physical residue (13) nor the finite number \(3M\) of Bethe roots provides that bound by itself.
