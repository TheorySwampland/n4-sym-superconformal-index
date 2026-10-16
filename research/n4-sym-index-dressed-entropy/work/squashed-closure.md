# Full-index bound near the Cardy phase

Date: 2026-10-17. The actual sparse light estimate closes the unequal-period holonomy complement. The full index obeys a sharp pointwise upper bound with prefactor proportional to rank on a fixed neighborhood of the dominant scaled chemical potentials, including four independent complex variations. Together with the optimized equal-angular value and whole-torus phase exclusion, this proves the exact coefficient-window entropy on a four-dimensional open charge set containing every sufficiently large equal-charge point. It does not settle the original proposition throughout its domain or in a genuinely dressed phase. These new derivations await independent review.

The local analytic input is [squashed-geronimus.md](squashed-geronimus.md). Its application to every physical sparse conditional density, including all scalar and measure factors, is [squashed-light-interface.md](squashed-light-interface.md). This note performs the parameter choice and exact global summation; it does not identify a compact integral with an unrelated completed cycle.

## Uniform parameter domain

Use

\[
s=i\rho e^{i\theta},\qquad
\sigma=se^d,\qquad \tau=se^{-d},\qquad
\Delta_i=\frac{1+\sigma+\tau}{3}+\lambda_i,
\qquad \sum_i\lambda_i=0,
\tag{1}
\]

with \(\theta\) in a fixed small interval about \(\pi/6\), \(\rho>0\), and \(\beta=2\pi\operatorname{Im}s\asymp\rho\). Choose fixed small electric margins

\[
|\operatorname{Re}\lambda_i|<\eta_0,
\qquad |\operatorname{Im}\lambda_i|<\eta_1\beta.
\tag{2}
\]

Fix a small ambient complex disk in \(d\) on which both angular periods remain in the upper half-plane and every chiral imaginary part is bounded below by a positive multiple of \(\beta\). Within it choose a single radius \(r>0\) with \(e^{2r}\) quadratic irrational. This circle, the angular interval, and the electric margins are fixed before the cover width or temperature. Slightly smaller compact parameter sets are understood when taking suprema.

Set

\[
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau}.
\tag{3}
\]

There is \(\beta_0>0\) such that, for every fixed \(0<\beta<\beta_0\),

\[
\boxed{
|I_{SU(N)}(\Delta,\sigma,\tau)|
\le C_\beta N
e^{(N^2-1)\operatorname{Re}\mathcal F},
\qquad N\ge2,\quad |d|\le r.
}
\tag{4}
\]

Here \(C_\beta<\infty\) is independent of rank and uniform on the compact parameter family. The physical intervals used in the proof have a fixed width \(D\), chosen before \(\beta\); its dependence is included in \(C_\beta\). The allowed neighborhood does not shrink with rank.

## Actual sparse input

Apply the exact mean-conditioned cover in [clump-decomposition.md](clump-decomposition.md), with all grid and width ratios fixed. A sparse conditional term has

\[
n=N-h,\qquad h\le\kappa N,\qquad
[-D/2,D/2]\subset J-c\subset[-2D,2D],
\qquad D/2\le r_e\le5/9.
\tag{5}
\]

After fixing the external coordinates and the SU trace lift, the core domain is the entire cube section over \(J-c\). All remaining cover indicators are external-only. Let \(w\) count external particles carrying at least one light flavor and \(f\) count the light flavors themselves. With the fixed light-band width \(\Gamma=C_*D\),

\[
w\le f\le3w,\qquad
Q=\sum_{e=1}^h r_e^2
\ge \frac{D^2}{4}(h-w)+\frac w{16}.
\tag{6}
\]

The second inequality uses the fixed lower distance \(r_e\ge1/4\) for a light-bearing particle. The leading electric potentials remain close to \(1/3\), so this holds uniformly under the independent perturbations in (2).

On \(|d|=r\), the physical interface proves

\[
\begin{aligned}
\log|\rho_h|-\log\frac{(C/\beta)^h}{h!}
\le{}&-c\frac{NQ}{\beta^2}
+A\frac{Nf\Gamma^2}{\beta^2}
+B\frac{h^2}{\beta^2}\\
&+C_1\frac{Nh}{\beta}
+C_2Nh\epsilon_{\beta,D},
\qquad
\epsilon_{\beta,D}\le C\beta^{-P}e^{-c'D/\beta}.
\end{aligned}
\tag{7}
\]

This is the normalized actual density relative to \(e^{(N^2-1)\mathcal F}\). It includes the physical cross vectors, the external–external pairs, the original diagonal source, the exact coarea and Weyl factors, and the nonzero pure reference. In particular it is an estimate for the conditional integral in (5), with either sign of \(M-n\), where \(M=N-v\) and \(v\le3h\) counts crossed heavy flavor walls.

The mechanism behind the flavor count in (7) is specific. Each light block is the natural modular quotient \(\Psi_b\), with mass displacement \(|a_e|\le C(1+\Gamma/\beta)\). The compact matrix theorem costs \(CN\sum_e(1+a_e^2)\). The heavy remainder and the entire cross vector form an analytic numerator of logarithmic size at most \(Ch/\beta+Ch\epsilon_{\beta,D}\). Its cost is linear in the core rank. Converting to bare gamma factors and back cancels the contact and affine scalar exactly; no additional quadratic mass allowance is charged. All these statements, including the exact density identity, are proved in the physical interface note.

The constants \(A,B,c,C_1,C_2\) in (7) are fixed as \(D\) is decreased. First fix \(C_*\) large enough for the common analytic width and local contour estimates. Then choose \(D\) so small that

\[
3A C_*^2D^2\le c/64.
\tag{8}
\]

Equations (6) and (8) absorb the light term into a fixed fraction of \(cNQ/\beta^2\). Choose \(\kappa>0\) next, small enough for the compact flavor and rank conditions and for

\[
B\kappa\le cD^2/64.
\tag{9}
\]

Finally decrease \(\beta\), after \(D,\kappa\), so that

\[
C_1\beta+C_2\beta^2\epsilon_{\beta,D}
\le cD^2/64.
\tag{10}
\]

Decreasing constants if necessary, (7) then gives

\[
\boxed{
|\rho_h|\le\frac{(C/\beta)^h}{h!}
\exp\left[-c_1\frac{NhD^2}{\beta^2}\right],
\qquad 1\le h\le\kappa N.
}
\tag{11}
\]

All choices are independent of rank. There is no requirement that \(\kappa\) tend to zero with temperature. A bound with \(|M-n|\) in place of \(f\) in the quadratic term would not justify (8); that distinction is why the compact light theorem is needed.

## Exact cover summation

The cover has finitely many grid interval types at fixed \(D\). Its coefficient mass at external count \(h\), after Weyl normalization, is at most a fixed constant to the power \(h\), divided by \(h!\), apart from polynomial trace and shell factors. A shell with threshold \(s\) has \(s\le h\le2s\), so summing over thresholds costs at most another factor proportional to \(h\). These statements are the exact combinatorial and coarea identities of clump-decomposition.md, rather than an enlargement of a signed domain.

Combining them with (11) gives constants \(C_\beta,p,c_\beta>0\) such that the full noncentral sparse contribution obeys

\[
\begin{aligned}
e^{-(N^2-1)\operatorname{Re}\mathcal F}
|I_{N,\mathrm{sparse}}|
&\le C_\beta N^p
\sum_{h\ge1}\frac h{h!}
\left(\frac C\beta e^{-c_1ND^2/\beta^2}\right)^h\\
&=C_\beta N^p x_Ne^{x_N}
\le C'_\beta e^{-c_\beta N},
\qquad
x_N=\frac C\beta e^{-c_1ND^2/\beta^2}.
\end{aligned}
\tag{12}
\]

The last inequality holds after enlarging the constant to cover finitely many small ranks. No rank-dependent temperature or shrinking external window has been introduced.

For the zero-external part, the cover resolves exactly \(N\) center-related sectors. Each is a fixed finite signed combination of actual asymmetric central cubes with a uniform interior margin. The sharp central bound in [squashed-source.md](squashed-source.md) therefore implies

\[
|I_{N,\mathrm{central}}|
\le C_\beta N e^{(N^2-1)\operatorname{Re}\mathcal F}.
\tag{13}
\]

For this upper bound, taking the absolute value of the finite combination is sufficient. Its number of terms is independent of rank. No equality between different central cubes and no noncancellation assumption is needed to obtain the prefactor in (13).

The uncovered diffuse region is an actual subset of the original torus. The uniform leading-action theorem in [squashed-global.md, equation (10)](squashed-global.md) gives

\[
|I_{N,\mathrm{diffuse}}|
\le
\exp\left[(N^2-1)\operatorname{Re}\mathcal F
-c_2\frac{\kappa D^2}{\beta^2}N^2
+C_3\frac{N^2+1}{\beta}\right].
\tag{14}
\]

Here the smaller cover width is a fixed multiple of \(D\). Impose also \(\beta\le c_4\kappa D^2\). This is consistent with (10), since temperature is chosen last. Equation (14) is then exponentially smaller on the \(N^2\) scale. If a narrow-width refinement is used, its stopped dense annular remainder has the same bound by the exact variance identity in clump-decomposition.md; that refinement is not needed for the uniform compact light theorem.

Equations (12)–(14) prove (4) on the fixed parameter circle. In particular the full upper prefactor is \(O(N)\), rather than an unspecified polynomial in rank. The polynomial factors in sparse terms have already been absorbed by their \(e^{-c_\beta N}\) loss.

## Period coalescence and complex neighborhood

At fixed \(s,\lambda\), the original gauge contour is independent of \(d\). The strict positive decay margins keep every original chiral elliptic-gamma pole off that contour throughout the disk. The paired vector factor introduces zeros at collisions and no contour pole. Thus

\[
H_N(d)=\frac{I_{SU(N)}(s,d,\lambda)}
{N e^{(N^2-1)\mathcal F(s,d,\lambda)}}
\tag{15}
\]

is holomorphic on the disk and continuous on a slightly smaller closed one. Its denominator is a nonzero exponential. The same original index is used on every point of the circle, regardless of the convenient heavy/light representation used to estimate it.

The boundary estimate just proved is \(|H_N|\le C_\beta\), with a common rank-independent constant. Maximum modulus proves (4) inside the circle, including equal periods and every commensurate ratio. No separate small-divisor estimate in the interior is required. This applies maximum modulus to the full index only after its entire boundary contour has been controlled.

The map

\[
(s,d,\lambda_1,\lambda_2)
\longmapsto(\Delta_1,\Delta_2,\Delta_3,\sigma),
\qquad \lambda_3=-\lambda_1-\lambda_2,
\tag{16}
\]

has Jacobian determinant \(2s\ne0\), up to the order of coordinates. The interior of (1)–(2) therefore contains a genuine four-complex-dimensional polydisc around the optimized equal-angular point at each fixed small temperature. Equation (4) is exactly the upper input needed for fixed-neighborhood analytic propagation. Its radius may depend on that temperature; it remains independent of rank.

## Whole-torus and coefficient consequence

The fixed compact parameter family above covers two entire surviving phase neighborhoods under all sufficiently small independent variations of the four fugacity radii. The detailed nested-domain construction is in [canonical-neighborhood.md, equations (29)–(42)](canonical-neighborhood.md). It fixes the good splitting circle first, then two nested phase boxes, the cover ratios, \(D\), \(\kappa\), and finally the small temperature. Fixed real scalar-phase offsets enter the real leading potentials \(d_i=1/3+\operatorname{Re}\lambda_i\), so they do not cause a divergence in the scaled imaginary parameters. Conjugation controls the second box with the correct additive lift and conjugate action.

Outside the inner pair of boxes, [cardy-torus-variational.md](cardy-torus-variational.md) gives a strict upper gap for the exact index. That gap persists under nearby independent radius changes. Inside the closed outer boxes, (4) applies and the same variational theorem bounds the formal action by

\[
P(\boldsymbol\beta)=\mathcal G_{\rm geom}(\boldsymbol\beta).
\tag{17}
\]

The sets overlap and cover the full phase torus. Consequently

\[
\limsup_{N\to\infty}\frac1{N^2}
\log\max_{\theta\in\mathbb T^4}
|I_N(e^{-\boldsymbol\beta+i\theta})|
\le P(\boldsymbol\beta)
\tag{18}
\]

on a genuine four-radius neighborhood of each sufficiently small symmetric radius.

At the optimized equal-angular point, the established full-index asymptotic has a nonzero limit after division by \(N e^{(N^2-1)\mathcal F}\). Equation (4) lets this nonzero value propagate to a fixed four-complex-dimensional polydisc: the normalized holomorphic functions are uniformly bounded, so their variation on a sufficiently small polydisc is less than half the center limit. The maximizer remains in that polydisc after shrinking the radius neighborhood. This supplies the matching lower pressure and a phase ball on which the normalized modulus is bounded away from zero.

Parseval then gives the exact squared-coefficient pressure

\[
\frac1{2N^2}\log\sum_{a\in\mathbb Z^4}
|c_N(a)|^2e^{-2\boldsymbol\beta\cdot a}
\longrightarrow P(\boldsymbol\beta).
\tag{19}
\]

The strict negative phase Hessian implies a positive definite radial Hessian of \(P\). Hence \(\alpha=-\nabla P\) maps a radius neighborhood diffeomorphically onto an open four-charge set. The eight tilted positive squared-coefficient sums localize at that \(\alpha\). Polynomial window cardinality converts their square-root norm to the absolute sum of the already-signed coefficients. With exactly the order of limits in the question,

\[
\boxed{
s_-(\alpha)=s_+(\alpha)
=P(\boldsymbol\beta)+\boldsymbol\beta\cdot\alpha
=\widehat s_{\rm dress}(\alpha)
}
\tag{20}
\]

throughout that open set. All details of the propagation, Hessian, eight tilts, and coefficient-window conversion are proved in canonical-neighborhood.md. The union of these open sets over sufficiently small fixed temperatures contains every point \((u,u,u,0)\) with \(u\) sufficiently large. Their geometric maximizing cores are undressed; no fixed-width large-charge cone is asserted.

The universal interior statement remains unresolved. In particular this theorem does not determine the rate at the dressed benchmark \((5,3,3,0)\), nor does it control the phase interfaces or every smaller ordinary black hole. The result here is a local coefficient theorem for the exact signed index, with the temperature fixed before the rank limit and with no discarded rank subsequence.
