# Conditional core and contour boundary

Date: 2026-10-16. This note investigates the step between the analytic sector in [cardy-lower.md](cardy-lower.md) and the original compact gauge contour. It establishes exact conditional Gaussian quadratures, the change of the integer level across a chiral wall, and an explicit pole obstruction at that wall. It also gives a literal contour completion for a product of compact intervals. It does **not** establish a uniform tail bound for the complete compact index.

The useful progress is that a fixed core center and the rank-one quadratic term left by fixing one eigenvalue can both be treated without taking absolute values of all \(O(N^2)\) Gaussian pair interactions. The remaining difficulty is geometric and meromorphic: a partition into a large clump must retain relative separation when completing its boundary, and a chiral wall requires residue terms.

The later [clump-contour.md](clump-contour.md) completes the central trace-free compact chart using its exact relative geometry. It proves a relative error exponentially small in rank for that chart, without controlling the complete torus complement. The separate [wall-residue.md](wall-residue.md) derives fusion, packet-capacity, and local ladder-resummation identities for the chiral-wall terms.

The subsequent [overfilled-core.md](overfilled-core.md) extends the zero above the pure Chern–Simons level to the full semilinear insertion. [far-wall-compact.md](far-wall-compact.md) then completes the actual heavy-cell compact estimate, including asymmetric endpoints, sparse and dense exterior terms, and finite high-FI rectangles. The exact mean-conditioned global geometry is in [clump-decomposition.md](clump-decomposition.md); [clump-scale.md](clump-scale.md) retains the specific mixed-wall collection still outside the strict local margins. These later results resolve parts of the original scope statement below, without claiming a complete-index lower bound.

## Convention

Use the equal-angular slice

\[
\tau=\frac{\beta}{2\pi}\left(-\frac1{\sqrt3}+i\right),\qquad
p=q=e^{2\pi i\tau},\qquad
\Delta_a=\Delta=\frac{1+2\tau}{3}.
\tag{1}
\]

Here \(\beta\) is fixed independently of \(N\), and can subsequently be chosen sufficiently small. For a physical holonomy difference \(u\), put

\[
\lambda=\frac{iu}{\tau},\qquad u=-i\tau\lambda.
\tag{2}
\]

The central chamber has the Gaussian sign \(\eta=-1\) of [cardy-lower.md](cardy-lower.md): its traceless Gaussian is \(\exp[-\pi iN\sum\lambda_i^2]\).

Let \(Q=A_{n-1}\) be the root lattice

\[
Q=\{q\in\mathbb Z^n:\sum_iq_i=0\},
\]

and let \(P=Q^*\) be the weight lattice in the Euclidean hyperplane \(H=\{x:\sum_i x_i=0\}\). The Euclidean measure on \(H\) is used below. On complex contours, the quadratic notation \(|\lambda|^2\) means the bilinear continuation \(\sum_i\lambda_i^2\), without complex conjugation. Changing to the conventional gauge-coordinate measure changes only explicit factors polynomial in the rank.

## A fixed-center quadrature

Consider the traceless functional

\[
\mathfrak Z_{n,K}^{\eta}[F]
=\frac1{n!}\int_{\Gamma_H}
 e^{\eta\pi iK|\lambda|^2}
 \prod_{i<j}\bigl(2\sinh\pi(\lambda_i-\lambda_j)\bigr)^2
 F(\lambda)\,d_H\lambda,
\qquad K\in\mathbb Z_{>0}.
\tag{3}
\]

Suppose that \(F\) is symmetric, periodic under \(\lambda\mapsto\lambda+iq\), \(q\in Q\), and holomorphic on a neighborhood of the relevant compact imaginary torus and its bounded-strip Gaussian contour. Scale invariance of \(F\) is not required. Thus this class includes an external potential at a fixed core center.

For a Fourier weight \(w\in P\), the Gaussian multiplier is

\[
\int_{\Gamma_H}e^{\eta\pi iK|\lambda|^2+2\pi w\cdot\lambda}\,d_H\lambda
=e^{\eta\pi i(n-1)/4}K^{-(n-1)/2}
 e^{\eta\pi i|w|^2/K}.
\tag{4}
\]

The last multiplier descends to \(G=P/KQ\). Indeed \(w\cdot q\in\mathbb Z\) and \(|q|^2\in2\mathbb Z\). Its associated bilinear character is nondegenerate: if \(w\cdot v/K\in\mathbb Z\) for every \(v\in P\), then \(w\in KQ\). Consequently its finite Fourier transform has constant modulus \(|G|^{-1/2}\). Since

\[
|G|=nK^{n-1},
\tag{5}
\]

the unnormalized one-node weights, before multiplying the Weyl denominator and \(1/n!\), have modulus

\[
\frac1{\sqrt n\,K^{n-1}}.
\tag{6}
\]

The nodes are \(\lambda=iy\), with \(y\in (K^{-1}P)/Q\). Their coordinate differences are integral multiples of \(1/K\), so the numbers \(z_i=e^{2\pi i y_i}\) lie in a common rotation of the set of \(K\)-th roots of unity.

For \(n\le K\), Weyl-denominator orthogonality gives

\[
\sum_{y\in(K^{-1}P)/Q}|\Delta(e^{2\pi iy})|^2
=n!\,nK^{n-1}.
\tag{7}
\]

To check the only possible alias in this identity, write the Weyl denominator as the alternating sum over the orbit of \(\rho=((n-1)/2,(n-3)/2,\ldots,(1-n)/2)\). If \(\rho_\sigma-\rho_\pi\in KQ\), every coordinate difference has modulus at most \(n-1<K\), so the difference is zero and \(\sigma=\pi\).

Equations (6)–(7) prove the cancellation-preserving contraction

\[
\boxed{
|\mathfrak Z_{n,K}^{\eta}[F]|
\le\sqrt n\max_{y\in(K^{-1}P)/Q}|F(iy)|,
\qquad n\le K.
}
\tag{8}
\]

For \(n>K\), every node has a repeated \(z_i\), and the Weyl denominator vanishes. Thus

\[
\boxed{\mathfrak Z_{n,K}^{\eta}[F]=0\qquad(n>K).}
\tag{9}
\]

Both statements first follow for Laurent polynomials. Uniform Fourier approximation extends them to the holomorphic class above on an absolutely convergent bounded-strip contour. A negative signed level uses \(K=|K_{\rm signed}|\) and reverses \(\eta\). A zero signed level is not covered by these Gaussian statements.

This establishes the fixed-center variant needed for a conditional core. It does not itself turn a bounded traceless polytope into the contour in (3).

## The exact integer level

The exact modular cubic can be written using

\[
Q_\tau(x)=-\frac{B_3(x)}{6\tau^2}
+\frac{B_2(x)}{2\tau}-\frac5{12}B_1(x)+\frac\tau{12},
\qquad
Q_\tau''(x)=\frac{1/2-x+\tau}{\tau^2}.
\tag{10}
\]

This modular identity and the elliptic-gamma pole convention are given in [González Lezcano–Hong–Liu–Pando Zayas, Appendix A.2 and §2.1](https://arxiv.org/html/2007.12604v3). The following level calculation uses (10) directly.

Put a core eigenvalue at \(u\) close to zero and an external eigenvalue at \(t\in(0,1/2)\). Stay a positive distance from \(t=1/3\), so all modular brackets remain in fixed branches. Let \(S(t)\) count the integer shifts added to the six chiral arguments \(\Delta_a\pm(u-t)\). In this interval,

\[
S(t)=\begin{cases}0,&0<t<1/3,\\3,&1/3<t<1/2.\end{cases}
\tag{11}
\]

The sum of the six chiral second derivatives in (10) is \((1+2\tau-S(t))/\tau^2\). The two vector arguments have reduced sum one, so their subtracted contribution is \(2/\tau\). Hence the exact coefficient of \(u^2\) in the pair's modular exponent is

\[
\frac{\pi i}{\tau^2}\bigl(1-S(t)\bigr).
\tag{12}
\]

The \(1/\tau\) terms cancel exactly by balancing. In the variable (2), a near external particle contributes level \(+1\), while one beyond the wall contributes level \(-2\).

For a core of \(n=N-h\) particles with \(h_{\rm far}\) external particles beyond either chiral wall, its signed traceless level is therefore

\[
\boxed{K_{\rm signed}=n+h-3h_{\rm far}=N-3h_{\rm far}.}
\tag{13}
\]

This agrees with the elementary limiting kernel

\[
K_{1/3,1/3,1/3}(t)
=\begin{cases}
1/9-3t^2/2,&0\le t\le1/3,\\
3t^2-3t+11/18,&1/3\le t\le1/2,
\end{cases}
\tag{14}
\]

whose curvatures are \(-3\) and \(+6\). Formula (13) is stronger than this check because it keeps the finite-\(\beta\) polynomial terms.

For example, one far particle at \(N\ge4\) gives \(n=N-1\) and \(0<K=N-3<n\). The completed periodic analytic core then vanishes by (9); it is not a core whose rank is below the level. If a pole-free compact-core completion were available, its nonzero answer would have to come from the completion boundary. In the regime \(3h_{\rm far}<N\), releasing a further \(r\) core particles would reach \(n-r\le K\) after at most \(r=\max(0,3h_{\rm far}-h)\le2h_{\rm far}\) releases. This is a finite algebraic stopping count, not a proof of the associated boundary estimate.

## What a hole controls

Suppose a completed core has \(n=K-d\le K\), with \(d\le C h\), and has \(h\) fixed external particles. Work in a modular cell whose distance from every chiral wall is at least \(\rho>0\). Choose the core strip narrow enough that the exact modular coefficients and their differentiated Fourier series are bounded by

\[
\varepsilon_\beta=C\beta^{-C_1}e^{-c\rho/\beta}.
\tag{15}
\]

The constants may depend on this cell and strip, but not on the rank. At any root-subset node,

\[
|p_m(\mathrm{core})|\le d\quad(K\nmid m),
\qquad |p_m(\mathrm{core})|=n\quad(K\mid m).
\tag{16}
\]

For the internal vector field \(B_i\) of [cardy-lower.md](cardy-lower.md), the multiples of \(K\) cancel between its two terms. Therefore

\[
\|B(\mathrm{node})\|_\infty
\le C(d+h)\varepsilon_\beta,
\tag{17}
\]

after projecting away its center component. The global derivative bound remains \(\|DB/K\|\le C\varepsilon_\beta\). The periodic inverse map consequently moves a node by at most

\[
\|\lambda-\mu\|_\infty
\le C\frac{d+h}{K}\varepsilon_\beta.
\tag{18}
\]

The common translated root set allowed by (8) does not change these estimates. After the small displacement, the nonalias power sums are still \(O(d+h)\), with the Fourier degree absorbed by the differentiated bound in (15).

These facts explain why the periodic change of variables need not cost \(\exp(CN^2\varepsilon_\beta)\). At a root-subset node, differences \(B_i-B_j\) have a factor \(z_i-z_j\). Dividing the transformed Weyl denominator by the untransformed one gives a per-pair factor \(1+O((d+h)\varepsilon_\beta/K)\), including near neighboring roots. Summing over the pairs costs \(O((d+h)N\varepsilon_\beta)\). The inverse Jacobian costs \(O(N\varepsilon_\beta)\). The periodic internal scalar remainder costs \(O((d+h)^2\varepsilon_\beta)\), together with exponentially small aliases.

External vector factors have the elementary bound \(\exp[O(hN/\beta)]\) on a strip of width \(O(\beta^{-1})\). External linear-eigenvalue remainder terms cost at most \(O(hN\varepsilon_\beta\max_e(1+|\lambda_e|))\); for vertical external tails their linear growth can be compared with the Gaussian tail slope before integration. Thus the **completed, pole-free** core admits the desired scale of insertion bound,

\[
\sqrt n\,\exp\!\left[O(hN/\beta)
+O\bigl(hN\varepsilon_\beta\max_e(1+|\lambda_e|)\bigr)\right],
\tag{19}
\]

for \(h\ge1\) and \(K\asymp N\). This follows from (8) and the node estimates. It is not an estimate for an arbitrary nonanalytic indicator restricting the core to a compact clump. The polynomial Cardy factors must also be retained when applying (19).

## A literal compact-interval completion

There is a simple pole-free completion inside a central modular patch. For a physical interval \(u\in[-\delta,\delta]\), its endpoints in (2) are \(\pm(a-ib)\), where

\[
a=\frac{\operatorname{Im}\tau}{|\tau|^2}\delta,
\qquad b=-\frac{\operatorname{Re}\tau}{|\tau|^2}\delta,
\qquad a,b>0.
\tag{20}
\]

Let \(\Gamma_\delta\) contain the original straight segment literally. Attach the ray \(a+it\), \(t\le-b\), at its positive endpoint, and the ray \(-a+it\), \(t\ge b\), at its negative endpoint. Orient the resulting line from the upper ray to the lower ray. It lies in \(|\operatorname{Re}\lambda|\le a\). The original segment is exactly this full contour minus its two rays, as an integration chain.

For the central Gaussian sign,

\[
\operatorname{Re}(-\pi iK\lambda^2)
=2\pi K\operatorname{Re}\lambda\operatorname{Im}\lambda
\le-2\pi Kab
\tag{21}
\]

on either added ray, with further linear decay toward infinity. Since \(ab\asymp\delta^2/\beta^2\), the first endpoint has suppression \(\exp[-cK\delta^2/\beta^2]\). In physical variables, the added rays are parallel to \(\tau\); their modular bracket remains at the corresponding endpoint. If all pair brackets stay a fixed distance from a chiral wall, no chiral pole is crossed when identifying this full contour with the analytic bounded-strip contour.

For a product of independent intervals, tensoring this chain identity gives exact inclusion–exclusion over boundary rays. This is an actual compact-to-noncompact identity, not merely a steepest-descent statement. It does **not** directly apply to a compact traceless section: its facets are coupled by the trace condition. Applying (21) independently after integrating out a core center can also give the wrong count of suppressed particles, as the next calculation shows.

## An anchored Gaussian quadrature

The original \(U(N)\) integral is invariant under common eigenvalue translation. Fixing one eigenvalue at zero therefore gives an exact \((N-1)\)-torus representation, up to the already known abelian factor relating \(U(N)\) and \(SU(N)\). Its central modular quadratic is

\[
-\pi i\left[N\sum_{i=1}^{N-1}\lambda_i^2
-\left(\sum_{i=1}^{N-1}\lambda_i\right)^2\right].
\tag{22}
\]

This makes the compact core a product of intervals, but leaves a rank-one quadratic interaction. That interaction also has a finite cancellation-preserving treatment.

For \(n<K\), write \(d=K-n>0\), and let \(P=\sum_{i=1}^n\lambda_i\). The Gaussian identity

\[
e^{\pi iP^2}
=e^{\pi i/4}\int e^{-\pi is^2+2\pi isP}\,ds
\tag{23}
\]

followed by \(\lambda_i=\mu_i+s/K\) turns the rank-one Gaussian into a core Gaussian at level \(K\) and a scalar Gaussian. With \(r=s/K\), the latter is \(\exp[-\pi iKd r^2]\), and the Jacobian is \(K\). A periodic insertion becomes \(F(\mu+r\mathbf1)\), periodic both in each \(\mu_i\) and in \(r\).

Apply the \(U(n)\) quadrature at level \(K\) of [cardy-lower.md](cardy-lower.md), then the scalar quadrature at level \(Kd\). Each has unnormalized total absolute weight one. The resulting rank-one functional has an unnormalized quadrature norm at most

\[
\boxed{K\max_{S,r}|F(\mu_S+r\mathbf1)|.}
\tag{24}
\]

This is polynomial in rank. The identity follows first for Laurent polynomials by Gaussian integration and then for holomorphic periodic insertions by bounded-strip continuation. The latter requires an analytic domain containing the common shifts; it is not a permission to pass through an external chiral pole.

If fixed external coordinates have sum \(T\), the additional common linear term shifts \(r\mapsto r+T/d\), and produces the Schur-complement factor \(\exp[\pi iK T^2/d]\). In (22), with \(k\) fixed nonanchored coordinates and \(n=N-1-k\) integrated coordinates, this gives the exact remaining quadratic

\[
-\pi iN\left[
\sum_{e=1}^{k}\lambda_e^2
-\frac1{k+1}\left(\sum_{e=1}^{k}\lambda_e\right)^2
\right].
\tag{25}
\]

In particular, \(k\) equal external coordinates \(\lambda_e=L\) have quadratic cost proportional to

\[
N\frac{k}{k+1}L^2,
\tag{26}
\]

rather than \(NkL^2\). This is a concrete failure of a naive product-tail estimate: the remaining core can follow these \(k\) coordinates, leaving the anchored eigenvalue as the one actual outlier. Combining a bound \(\exp[O(kN/\beta)]\) with an assumed loss \(\exp[-ckN/\beta^2]\) would be invalid in this configuration. A successful decomposition must choose or relabel the large clump, or retain its full relative-variance dependence, before using a bound linear in the number of escaped particles.

Thus (24) resolves an analytic rank-one norm problem, but it does not by itself finish the compact-clump tail estimate.

## A pole on the wall

The wall difficulty is explicit in the exact integrand. With an external real holonomy \(t\), the factor

\[
\Gamma_e(\Delta+u-t;\tau,\tau)^3
\]

has poles at

\[
u=t-\frac13-\left(m+\frac23\right)\tau,
\qquad m=0,1,2,\ldots.
\tag{27}
\]

The multiplicity is \(3(m+1)\) before other factors are considered. At \(t=1/3\), these poles satisfy

\[
\lambda=-i\left(m+\frac23\right),\qquad
e^{2\pi\lambda}=e^{-4\pi i/3}.
\tag{28}
\]

They lie on the imaginary root/Abel axis. No annulus containing that entire unit-circle axis can be a holomorphy domain for the conditional insertion. Suitable root grids meet the pole exactly; avoiding exact coincidence does not restore a uniform analytic bound near the wall.

Already the first pole \(u_0=t-\Delta\) forces an explicit boundary term. From the elliptic-gamma product,

\[
\Gamma_e(w;\tau,\tau)
=-\frac1{2\pi i(p;p)_\infty^2}\frac1w+O(1).
\tag{29}
\]

If \(H(u)\) denotes the other factors, regular at \(u_0\), then crossing this pole contributes \(2\pi i\) times

\[
\operatorname{Res}_{u=u_0}
 \bigl[\Gamma_e(\Delta+u-t)^3H(u)\bigr]
=\frac12\left.\frac{d^2}{du^2}
 \left[(u-u_0)^3\Gamma_e(\Delta+u-t)^3H(u)\right]
 \right|_{u=u_0}.
\tag{30}
\]

The third-order principal part is nonzero for generic remaining coordinates: the opposite chiral and vector factors are regular and nonzero at this first pole. Equation (30) cannot be dropped on the basis of the vanishing analytic periodic branch in (9). Its derivatives act on interactions with all remaining core particles. Further poles in (27) require their corresponding higher-order terms.

If \(|t-1/3|\) is bounded below by more than the chosen core bracket width, these poles remain outside that core strip and the analytic estimates above apply. When the external particle approaches the wall, the Fourier radius in (15) tends to one and the small periodic change of variables ceases to give a uniform estimate. This is the exact location where a separate hyperbolic chiral or residue calculation is needed.

## Remaining task

The desired relative estimate has the form

\[
\exp[-c hN/\beta^2+O(hN/\beta)]
\tag{31}
\]

for \(h\) particles genuinely separated from a large clump. The quadratures (8) and (24), the hole estimate (19), and the level formula (13) supply the cancellation-preserving analytic part of such an argument away from walls. The interval completion (20)–(21) supplies an exact local boundary chain.

Two operations remain unproved for the actual compact integral:

* Assemble a clump-based contour decomposition whose boundary recursion keeps a genuine relative-separation loss. The anchored cube alone does not do this, as (25)–(26) show; a traceless section requires its coupled facets to be handled explicitly.
* Include and control the wall terms (30), together with the pole ladder (27), without losing cancellation in the remaining core.

These are narrower obligations than an unspecified saddle-dominance assumption, but they are substantive. No actual-index canonical lower bound, and no four-charge coefficient lower bound, follows from this note.
