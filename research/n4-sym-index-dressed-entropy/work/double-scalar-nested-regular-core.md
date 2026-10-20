# Nested regular core

Date: 2026-10-20. The complete regular period obtained by summing both root clouds has a dense growing-deficit bound. Its nested positive and negative auxiliary contours have temperature-scale clearance from all three mixed external walls. Consequently the signed retained-core reduction costs \(O(D^2)\) at fixed temperature, with no \(D^2\log N\) contact penalty. The original real affine trace, every original-root endpoint, and the full physical source and central collective filter remain unchanged.

This estimates an ordinary regular period occurring in the completed auxiliary current. It does not estimate its outgoing polar complement, replace a clipped root-cloud sum by a complete one, or assemble previously merged stopped descendants. The new deduction awaits independent review.

The exact cloud completion and contour construction are [nested cloud period](double-scalar-nested-cloud-period.md). The source and signed-core input are [mixed signed core source](double-scalar-mixed-core-source.md); the earlier scalar-clearance estimate and its dense-contact loss are [mixed mean projector and contact budget](double-scalar-sparse-mixed-projector.md).

## Physical regular period

Let \(D=p+q\), \(r=N-D\), and retain the original compact chart

$$
\nu_i=e^{2\pi i\xi_i},\qquad
\xi\in T_0^{(r)}
=\left\{\xi\in[-L_0,L_0]^r:\sum_i\xi_i=0\right\}.
\tag{1}
$$

Use the physical source \(F_N=e^{R_N}B_N\), with \(B_N=1\) or the established central collective filter \(C_K(Q_N)\). The source is evaluated on all \(N\) physical slots. Define

$$
K_{D\mid r}(X;\nu)
=\prod_{a<b}Q(x_a/x_b)\prod_{a,i}Q(x_a/\nu_i),
\qquad
\mathscr Q_r(\nu)=\prod_{i<j}Q(\nu_i/\nu_j).
\tag{2}
$$

Let \(\Gamma_+\) and \(\Gamma_-\) be the nested closed boundaries constructed in the cloud note, and set

$$
\boxed{
\mathcal J_{p,q}
=
\frac{\sqrt r\,c^N}{r!\,p!\,q!\,\mathcal A_{\rm ab}}
\int_{T_0^{(r)}}\mathscr Q_r(\nu)
\int_{\Gamma_+^p\times\Gamma_-^q}
K_{D\mid r}(X;\nu)F_N(\nu,X)
\,d\mu(X)\,dH_{r-1}(\xi).
}
\tag{3}
$$

Here \(\mathcal A_{\rm ab}\) is the same exact abelian divisor used in the physical compact-sector normalization. A common original center may be restored by multiplying every physical coordinate and both auxiliary contours by that center. Gauge homogeneity then gives the same relative period; no original-root Fourier trace is replaced by a trace over auxiliary coordinates.

The \(1/(p!q!)\) factor is the normalization of the two specified auxiliary groups. Relative to a symmetric \(D\)-auxiliary normalization \(1/D!\), its extra combinatorial factor is at most \(\binom Dp\le2^D\).

The complete inverse-root residues in the regular positive-cloud term equal (3), with their common inherited coefficient. This equality is a consequence of the nested contours, rather than an estimate of individually collapsed inverse-anchor terms. The original-root mixed poles of those individual terms are removable in their complete cloud sum.

## Three-wall clearance

Write the scalar additive parameters as

$$
\alpha_s=\frac13+\epsilon_s-i\eta_s,\qquad
s=e^{2\pi i\alpha_s},\qquad
|\epsilon_s|\le E,\quad 0<\eta_s\le\eta,
\quad s=t,u,
\tag{4}
$$

where \(E=O(\beta)\) and \(\eta=O(N^{-2})\). Choose fixed positive margins \(\tau,h\asymp\beta\), with \(h/\beta\) sufficiently small for the physical source strip. For sufficiently large \(N\), \(\eta\ll h\).

The negative additive domain surrounds the complete inverse-root cloud near \(-1/3\), with tangential and normal margins \(E+\tau\) and \(\eta+h\). The positive domain surrounds the complete forward-root cloud near \(+1/3\), with margins \(3E+2\tau\) and \(3\eta+2h\). The root interval itself is retained in the tangential extent. In multiplicative notation the resulting inclusions are

$$
D_-/t\Subset D_+,\qquad
D_-/u\Subset D_+,\qquad
(tu)D_-\Subset D_+.
\tag{5}
$$

Each inclusion has additive clearance at least \(c\min(\tau,h)\). The corresponding root-node inclusions have the same clearance. The domains may be rounded without changing these margins.

For \(x\in\Gamma_+\), \(y\in\Gamma_-\), (5) gives

$$
\boxed{
\operatorname{dist}_{\log}\!
\left(\frac xy,\{t^{-1},u^{-1},tu\}\right)
\ge c\beta.
}
\tag{6}
$$

The logarithmic distance uses the local phase lifts of these three walls. Same-orientation pair ratios remain in the central phase sector, separated from the scalar pole phases. Every auxiliary–original-root scalar pole is also at distance at least \(c\beta\) from the appropriate contour boundary.

The last inclusion in (5) is needed even though \(x/y=tu\) is a zero of the full rational pair kernel. After the two Cauchy–Vandermonde identities, the mixed external multiplier has a pole on this wall. It must be guarded before that multiplier is estimated separately.

The physical normal widths are at most \(C(\eta+h)\), independent of \(p,q\). They fit the fixed source tube by the choice of \(h\). Tangential widths remain in the prescribed positive and negative light sectors. Nonzero nome layers have the fixed normal margin of the signed-core source theorem. All normalized contour lengths are bounded independently of \(D,N\).

## Signed core and original trace

Apply the two mixed rectangular Cauchy–Vandermonde identities before expanding or estimating any original-root integral. If \(\ell\) is the overlap of the two chosen raw row sets, put

$$
d=D-\ell,\qquad
k=2D-\ell,\qquad
m=r-k=N-3D+\ell.
\tag{7}
$$

The exact overlap term retains two raw \(D\times D\) Cauchy determinants and the signed rank-\(m\) core, with polynomial degree \(d\) in each modular alphabet. Its coefficient for external normalization \(1/D!\) is

$$
\frac{(-1)^d}{D!\,\ell!\,d!^2\,m!}.
\tag{8}
$$

The change to \(1/(p!q!)\) only adds the binomial factor already noted.

The actual real disintegration remains

$$
\frac r{\sqrt m}\,
d^k\xi_{\rm raw}\,dH_{m-1}(\xi_{\rm core}),
\qquad
\sum_{i\in{\rm core}}\xi_i
=-\sum_{i\in{\rm raw}}\xi_i,
\qquad
\xi_i\in[-L_0,L_0].
\tag{9}
$$

In particular, the complex auxiliary positions are absent from the affine trace. The mixed half-monomial combines with the raw factors to give precisely

$$
\exp\!\left[
-\pi(m-1)(b+b^{-1})
\sum_{i\in{\rm raw}}x_i
\right],
\tag{10}
$$

as in the source theorem. No additional Fourier parameter or rank-sized field is introduced.

The remaining source, including the actual physical quadratic term, is estimated by the existing signed-core theorem. Its linear auxiliary-field coefficient is \(O(D)\), and its rank is at least \(N-3D\). All original-root integrations, including their endpoint domains, are those of (1) and (9). No original-root contour transport or endpoint deletion is performed.

## External norm

Each double Leibniz term contains exactly \(2D\) raw Cauchy denominators. The root-node clearance above is \(c\beta\) in physical additive coordinates, hence a fixed positive clearance in the scaled variables of the hyperbolic kernel. The same exponential-distance estimate used in the coherent and mixed projectors gives

$$
\prod_{\rm raw}
|\text{Cauchy factor}|
\le
\exp\!\left[C D(1+L_1/\beta)\right].
\tag{11}
$$

There is no scalar-regulator power in (11). Coincident same-orientation nodes are treated by the exact determinant identity before the Leibniz estimate; an inverse external Vandermonde is never estimated separately.

For a mixed pair, the complete residual first-layer multiplier is

$$
v_b(a^+-a^-)\,e^{-\pi(b+b^{-1})y}
\Psi_b(y)\Psi_b(y+\kappa_t)\Psi_b(y+\kappa_u).
\tag{12}
$$

Its three first-layer poles are exactly the three walls in (6). The fixed scaled clearance and the nonzero-layer margins give

$$
\left|
\prod_{\rm mixed\ pair}
\text{complete multiplier in (12)}
\right|
\le
\exp\!\left[C D^2(1+\beta^{-2})\right].
\tag{13}
$$

All remaining analytic external factors have the same \(CD^2/\beta^2\) allowance. Thus (13) treats every mixed pair, including a dense contact graph, without a term \(D^2\log(1/\delta_{\min})\). The cancellation that permits this estimate occurs before (13): the regular current is represented by its complete nested period.

The two Leibniz factorials, overlap sum, normalization, and bounded contour lengths cost at most \(CD\log(N/\beta)\). The retained core is still signed when its source allowance is applied.

## Dense regular-period estimate

Combining the source bound with (11)–(13) yields, relative to the same physical \(SU\) Cardy reference \(\mathcal M_N\),

$$
\boxed{
\begin{aligned}
\log\left|\frac{\mathcal J_{p,q}}{\mathcal M_N}\right|
\le {}&
-\frac{cND}{\beta^2}
+\frac{CNDL_1^2}{\beta^2}
+\frac{CND}{\beta}+CND
\\
&+\frac{CD^2}{\beta^2}
+CD\log(N/\beta).
\end{aligned}
}
\tag{14}
$$

For the central collective filter, all \(D+k\le3D\) exceptional physical slots remain in its original numerator, whose normalization is \(N^2\). Its inclusion multiplies the allowance by at most \(1+144e^{-c_0K/2}\); its removal difference carries the factor \(144e^{-c_0K/2}\). There is no new loss depending on its degree.

Choose the phase margins and \(L_1\) sufficiently small, then \(\kappa>0\) sufficiently small, then a sufficiently small fixed temperature, and finally large \(N\). The terms in (14) are then absorbed uniformly for \(1\le D\le\kappa N\), giving

$$
\boxed{
\left|\frac{\mathcal J_{p,q}}{\mathcal M_N}\right|
\le e^{-c'ND/\beta^2}.
}
\tag{15}
$$

The estimate also applies when either orientation count is zero, with the corresponding empty contour product.

## Remaining current

The complete root-cloud sum in (3) is essential. If a stopping rule retains only some inverse anchors, its omitted anchors and moving clipping boundary remain a different current; (15) is not an estimate of that truncated sum. Likewise, the outgoing polar terms created when the positive root-only cycle is replaced by \(\Gamma_+\) remain explicit. They contain the return interactions for which the star analysis was needed.

The [first free inverse block](double-scalar-first-free-inverse-block.md) supplies an actual instance with a common coefficient. At the primitive stage, keep the original roots on their unit circle and use the existing global height function with a plateau containing the entire inverse light cloud. The original central/complement cuts lie outside that cloud. The inverse sweep weight is then the same for every original anchor; on a common equal-modulus color wall it is also the same for both colors. The regular term of that completed block therefore has the form (3). The height function's transition faces and the mixed outgoing captures are still retained in the complementary current.

Within a complete primitive block, the nested construction therefore removes the regular-period and mixed inverse-anchor pole obstruction and gives its dense bound. The remaining global task is to assemble the outgoing polar current, the clipping and stopping boundaries, and any common-coefficient defects of previously merged descendants. Neither those terms nor their endpoint data are discarded by (3) or (15).
