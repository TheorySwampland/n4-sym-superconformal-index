# One auxiliary current for the first deficit

Date: 2026-10-18. The complete deficit-one group has an exact one-variable Cauchy representation that retains a principal core of rank $N-1$. Combining its two forward residues before estimating removes the large mixed-scalar pole of the first-wall term alone. On an already justified compact clump contour, the auxiliary cycle can be chosen with height proportional to temperature and gives a signed sparse suppression bound. This does not deform the full closed central integral onto that compact contour, and it does not justify iteration to higher deficit. The derivation awaits independent review.

## Exact current

Use the normalization of [double-scalar-common-circle.md](double-scalar-common-circle.md):

$$
Q(w)=\frac{(1-w)(1-tu w)}{(1-tw)(1-uw)}
\frac{(1-w^{-1})(1-tu/w)}{(1-t/w)(1-u/w)},
\qquad c=\frac{1-tu}{(1-t)(1-u)}.
$$

Put $r=N-1$ and $V=(v_1,\ldots,v_r)$. At generic separated parameters and centers, let $\Gamma_+(V)$ enclose precisely the forward poles $z=t v_j,u v_j$ of $\prod_jQ(z/v_j)$, with positive orientation. The source must be holomorphic inside these local loops. Then

$$
\boxed{
\mathcal G_{N,N-1}(V;F)
=c^N\prod_{i<j\le r}Q(v_i/v_j)
\oint_{\Gamma_+(V)}
\prod_{j=1}^rQ(z/v_j)F(V\cup\{z\})\frac{dz}{2\pi iz}.
}
\tag{1}
$$

The contour on the right is a union of loops until a common enclosing contour is justified. Formula (1) then extends through pole coalescence whenever that common contour remains separated from the unselected poles.

For a direct normalization check, define the logarithmic residues

$$
R_t=\lim_{w\to t}(1-t/w)Q(w),\qquad
R_u=\lim_{w\to u}(1-u/w)Q(w).
$$

The row and column activities satisfy $A_{(2)}=c^2R_t$ and $A_{(1,1)}=c^2R_u$. For example,

$$
R_t=-\frac{(1-t)(1-u)(1-t^2u)}{(1+t)(1-tu)(t-u)}.
$$

Taking the residues in (1) gives the sum over the position of a single two-box row or column, with $r-1$ singleton activities. This is exactly the fixed-deficit integrand. In particular, the integral of (1) has Weyl factor $1/r!$, without another factor of $N$ or a factor $1/2$. Individual residues have a pole at $t=u$; the combined contour need not.

## Physical normalization

Write the regular source as

$$
R_N(Z)=\sum_{m\ge1}\frac{g_m}{m}p_m(Z)p_{-m}(Z),\qquad
S_0=\sum_{m\ge1}\frac{g_m}{m},
$$

and set

$$
X_r(V,z)=\sum_{m\ge1}\frac{g_m}{m}
\left(z^mp_{-m}(V)+z^{-m}p_m(V)\right).
$$

Then $R_N(V\cup\{z\})=R_r(V)+S_0+X_r(V,z)$ exactly. The abelian factor is $I_1^U=c e^{S_0}$. Thus for any additional analytic insertion $B_N$ the deficit-one $SU(N)$ expression is

$$
\boxed{
\frac{c^r}{r!}\int
\prod_{i<j}Q(v_i/v_j)e^{R_r(V)}
\oint_{\Gamma_+}
\prod_jQ(z/v_j)e^{X_r(V,z)}
B_N(V\cup\{z\})\frac{dz}{2\pi iz}\,d\mu(V).
}
\tag{2}
$$

This keeps the original fugacities and the full complex source. Its factorial agrees with a physical sector having one external label: $\binom N1/N!=1/(N-1)!$. No further light contact or scalar normalization is to be appended. The modular contact and affine-trace bookkeeping are those of [squashed-light-interface.md, equations (25)–(33)](squashed-light-interface.md).

## Compact auxiliary rectangle

Fix a dominant chemical-phase box with both scalar phases near a common $\phi\approx1/3$, and with the positive arc near $\phi$ separated from the inverse arc near $-\phi$. Suppose the retained physical core lies in $|\xi_j|\le D$ about its mean. Choose a fixed $D_0>D$, large enough to contain both forward phase arcs but small compared with their separation from the inverse arcs.

In additive coordinates $z=e^{2\pi i w}$ relative to the core mean, take $\Gamma_+$ to be the positively oriented boundary of

$$
\phi-D_0\le\operatorname{Re}w\le\phi+D_0,
\qquad |\operatorname{Im}w|\le h,\qquad h=\rho\beta.
\tag{3}
$$

The fixed constant $\rho>0$ is small enough that the rectangle and a neighborhood remain inside the regular-source gauge annulus. Take the scalar radial displacements sufficiently smaller than $h$, and keep the core angular endpoints strictly inside the vertical sides. The rectangle encloses all forward poles and none of the inverse poles. On its boundary, for the physical core segment,

$$
|1-tz/v_j|,\ |1-uz/v_j|,
|1-tv_j/z|,\ |1-uv_j/z|\ge c_\rho\beta.
\tag{4}
$$

The horizontal sides use radial separation, and the vertical sides use the fixed angular margin. Therefore

$$
\sup_{\Gamma_+}\left|\prod_jQ(z/v_j)\right|
\le\exp\left[C r\left(1+\log\frac1\beta\right)\right].
\tag{5}
$$

This bound concerns only the auxiliary coupling. The principal core is still integrated with its signed density. No core total variation is substituted for that integral.

Only one coordinate moves radially. The regular-source estimate $\sum_m|g_m|e^{c\beta m}\le C/\beta^2$ gives

$$
|X_r(V,z)-X_r(V,z^0)|\le\frac{C rh}{\beta^2}=O(r/\beta),
\qquad z^0=z/|z|,
\tag{6}
$$

on the physical segment. This is a linear-rank displacement cost.

## Fixed-margin light application

There is a small extension of the compact mass hypothesis to record explicitly. On one horizontal side of (3), the first two light masses have positive normal component; on the other, it is negative. Thus the latter side is not literally covered by the positive-strip inequality in squashed-geronimus.md (3).

Its finite-matrix proof applies with the same constants to these caps. Choose $\rho$ smaller than a fixed fraction of both period normal components. The negative masses then lie strictly between the first pole normal level and the next negative pole normal level. Each cap has a fixed-width pole-free physical tube, independent of the vanishing scalar decays. The base masses stay in a fixed compact set. Pole counting in the enlarged saddle box still requires only a fixed number of gamma layers; the same triangular identity clears them. The quadratic upper bound for the cleared symbol and the endpoint rectangles is unchanged. The proof never inverts the light weight, so the third flavor's possible zero on its closing upper strip causes no problem.

On the vertical sides, every potentially approaching wall is separated from the actual core interval by a fixed angular margin. These arguments belong to the heavy branch and require no vanishing-strip estimate. All fixed endpoint curtains and the original affine trace projection remain part of the compact theorem. This is a statement about the actual compact core and its inherited endpoints, not a permission to discard connecting contours.

There are at most three light flavors. Their tangential masses satisfy $|a_e|\le C(1+D_0/\beta)$. The signed compact theorem therefore costs at most $CN D_0^2/\beta^2+CN/\beta+CN$, while the exact mixed scalar has the forced-angle loss $-cN/\beta^2$. Moving the external coordinate by $O(\beta)$ changes that scalar by only $O(N/\beta)$. Applying the exact normalization of squashed-light-interface.md with one external label gives the following compact-contour conclusion. Relative to

$$
\mathcal M_N=\exp\left[(N^2-1)\mathcal F\right],
\qquad \mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau},
$$

the deficit-one compact contribution with $B_N=1$ obeys

$$
\left|\frac{I_{N,D=1}^{\rm compact}}{\mathcal M_N}\right|
\le\frac C\beta
\exp\left[-\frac{cN}{\beta^2}
+\frac{CN D_0^2}{\beta^2}
+\frac{CN}{\beta}
+CN\left(1+\log\frac1\beta\right)\right].
\tag{7}
$$

The last allowance safely includes the auxiliary coupling bound (5); no independent quadratic-rank functional norm is used. The factor $C/\beta$ includes the original coarea and hyperbolic scale conversion. First decrease the fixed $D_0$, then the fixed temperature. Equation (7) is consequently at most $\exp(-c'N/\beta^2)$ for large rank. The constants are uniform as the two scalar radial gaps vanish.

For the analytic central cutoff of double-scalar-analytic-localization.md, the compact core has $Q_N=O(D^2)+O(1/N)$ even with the one auxiliary outlier. Choose $D$ small as in that note. The cutoff differs from one by $e^{-cK}$ throughout this compact configuration. Its removal uses the compact leakage bound there, with $K=\lceil\Lambda N^2/\beta^2\rceil$ and sufficiently large fixed $\Lambda$. The crude compact total variation needed for this error is uniform in the scalar gaps: core ratios stay away from the scalar phases, and (4) separates every cross denominator. Thus the leakage is quadratically exponentially small and does not affect (7).

## Higher-deficit limitation

Formula (1) does not authorize repeated integration on the same fixed forward arc. A depth-two forward pole lies near $2\phi$, whereas an inverse root pole lies near $-\phi$. Their separation is only $O(\beta)$ because $3\phi=1+O(\beta)$. More concretely, roots with $v_i=1$ and $v_j=e^{6\pi i\phi}$ can lie in the same fixed core arc while $t^2v_i$ and $t^{-1}v_j$ have the same limiting phase. Their radial separation may be only the scalar regularization.

Two different phenomena must be distinguished. The removable colored collisions at ratios $t/u$, $u/t$, and the common-center diagonal can mix the two wall deficits while preserving their sum. The genuine outgoing divisor $v_j=t^3v_i$ instead merges a three-box row and a singleton into a four-box row, increasing the total deficit from two to three. Crossing such an outgoing pole therefore requires a marked remainder whose deficit may increase. Neither a fixed exceptional-support grouping nor uniform padding of marked sets proves the required contour identity. A stopped multidimensional residue construction must retain every crossing contribution in that remainder.

The positive result here is precisely the complete deficit-one current and its compact signed estimate. The full closed central-cycle deformation, a stopped higher-deficit expansion, and the control of its marked remainder remain separate tasks.
