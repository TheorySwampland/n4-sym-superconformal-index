# Mixed signed core source

Date: 2026-10-20. The physical source behind the two-orientation Cauchy reduction has a fixed temperature-scale holomorphic norm after the two raw determinants and the complete mixed external light kernel are kept outside it. The signed retained rank is at least $N-3D$, its affine trace remains real, and its original quadratic-source coefficient is $O(D)$. The actual central collective filter obeys the same norm uniformly in its degree; external and common-mean source jets follow by Cauchy estimates on that fixed tube. This establishes a source input for a mixed completed-mean current estimate, not the norm of that external current. The deduction awaits independent review.

Use [double-scalar-mixed-node.md](double-scalar-mixed-node.md) for the opposite period assignment, [double-scalar-mixed-external-wall.md](double-scalar-mixed-external-wall.md) for the full three-factor external kernel, and [double-scalar-coherent-mean-projector.md](double-scalar-coherent-mean-projector.md) for the closed-mean chart and small radial-width extension. The signed core theorem is [squashed-geronimus.md](squashed-geronimus.md), with its pole-only mass extension and additional analytic numerator theorem. No separate absolute norm of the mixed external kernel is taken here.

## Physical tube

Let $r=N-D$ original roots remain on their common chart

$$
\nu_i=e^{2\pi i\xi_i},\qquad
\xi\in T_0^{(r)}=\{\xi\in[-L_0,L_0]^r:\sum_i\xi_i=0\}.
\tag{1}
$$

There are $p$ positive and $q$ negative auxiliary labels, $p+q=D$. For a fixed common mean $z$, write their relative physical coordinates as

$$
A_e=X_e/z=e^{2\pi i r_e^0+\rho_e},\qquad
r_e=r_e^0-\frac{i\rho_e}{2\pi},\qquad
|\varepsilon_e r_e^0-d_*|\le L_1,
\quad \varepsilon_e\in\{+1,-1\}.
\tag{2}
$$

Here $d_*\simeq1/3$, $|\rho_e|\le h_0\beta$, and $h_0$ is a sufficiently small fixed constant. Take $D\le\kappa N$, and choose fixed flavor lists containing all three outgoing flavors for each auxiliary label. Their tangential displacements are bounded by $C(1+L_1/\beta)$. The opposite, nonoutgoing core–auxiliary arguments remain in fixed heavy sectors.

Choose a fixed small $a_0>0$. Independent changes

$$
|\delta\log A_e|<a_0\beta
\tag{3}
$$

remain in the same phase and mass domains when the centers in (2) have the usual strict phase margins. The raw original-root coordinates will remain real. This external tube is not a complexification of the hard affine trace or of an angular indicator.

Put $s=\sqrt{\sigma\tau}=i|s|e^{i\theta}$, $b=\sqrt{\sigma/\tau}$, $\lambda_v=i\Delta_v/s$, and $\delta_v=\log|v|=O(N^{-2})$ for $v=t,u$. The outgoing arguments and their exact physical normals are

$$
Y_{v,e}(x)=\lambda_v+\varepsilon_e(x-a_e),
\quad a_e=ir_e/s,
\qquad
\ell_\theta(Y_{v,e})=
\frac{\varepsilon_e\rho_e-\delta_v}{2\pi|s|}.
\tag{4}
$$

Assign the $ib$ shift to the positive $t$ and negative $u$ factors, and the $i/b$ shift to the positive $u$ and negative $t$ factors. Let $A_b=\ell_\theta(ib)$ and $B_b=\ell_\theta(i/b)$, both uniformly positive. If $h_0,a_0$ are small, every shifted normal lies in the strict strip

$$
c_1\le\ell_\theta(Y_{v,e}+\text{assigned period})
\le A_b+B_b-c_1.
\tag{5}
$$

The third flavor has normal

$$
A_b+B_b+
\frac{\delta_t+\delta_u+\varepsilon_e\rho_e}{2\pi|s|}.
\tag{6}
$$

It remains in a fixed bounded positive pole-normal range. Its possible zero crossing is covered by the pole-only extension. Thus both orientations satisfy the same compact mass hypotheses on the full external tube (3). The finite clearing length is independent of $D,N$ and of the scalar splitting; the total clearing degree and boundary-row count remain $O(D)$.

On the period source circle, hold $s$, $\Delta_t$, $\Delta_u$, and the physical external and mean paths fixed, and determine $\Delta_3$ by balance. This preserves (4)–(6). The independent tube (3) is chosen inside the fixed physical annulus of $e^{R_N}$.

## Exact remaining monomial

Use the mixed node lists

$$
\begin{aligned}
B_e^+&=e^{2\pi b(a_e^+-\lambda_t)},&
B_f^-&=e^{2\pi b(a_f^-+\lambda_u)},\\
C_e^+&=e^{2\pi(a_e^+-\lambda_u)/b},&
C_f^-&=e^{2\pi(a_f^-+\lambda_t)/b},
\end{aligned}
\tag{7}
$$

and the core alphabets $Z_i=e^{2\pi b x_i}$, $U_i=e^{2\pi x_i/b}$. The exact clearing multiplier per original core coordinate is

$$
\frac{(Z_iU_i)^p\prod_{f=1}^qB_f^-C_f^-}
{\prod_{a=1}^D(Z_i-B_a)(U_i-C_a)}.
\tag{8}
$$

Apply the two rectangular identities and their double Laplace expansion before collapsing any mean residue. For the two row sets $I,J$, put

$$
\ell=|I\cap J|,\qquad d=D-\ell,\qquad
k=|I\cup J|=2D-\ell,\qquad
m=r-k=N-3D+\ell.
\tag{9}
$$

The polynomial complementary minors and their exact coefficient are the same as in the coherent projector: degree $d$ in each alphabet and coefficient $(-1)^d/[D!\ell!d!^2m!]$ when the original auxiliary normalization is $1/D!$. The two $D\times D$ raw Cauchy determinants remain intact.

Combining (8) with the original rank-$r$ vector gives exponent $p-(r-1)/2$ per core coordinate. After extracting the rank-$m$ vector, its remaining exponent is

$$
p-\frac k2=\frac\ell2-q.
\tag{10}
$$

On an original affine trace $\sum x_i=T$, write $T'=T-\sum_{\rm raw}x_i$. The retained half-monomial is exactly

$$
\exp[\pi(\ell-2q)(b+b^{-1})T'].
\tag{11}
$$

Combining (11) with the raw monomial gives

$$
\boxed{
\exp\!\left\{\pi(b+b^{-1})
\left[(\ell-2q)T-(m-1)\sum_{\rm raw}x_i\right]\right\}.
}
\tag{12}
$$

For the actual initial trace $T=0$, this is precisely the one-orientation expression. Mixed signs therefore introduce no complex FI shift and no new rank-sized linear source term. The outside factor $(\prod_fB_f^-C_f^-)^r$ from (8) is still present. It is holomorphic on (3), has logarithmic modulus at most $Crq(1+L_1/\beta)$, and fits the $CND/\beta+CND$ allowance. Its integer power does not introduce a branch.

The actual disintegration remains

$$
\frac r{\sqrt m}\,d^k\xi_{\rm raw}\,dH_{m-1}(\xi_K),\qquad
\sum_{i\in K}\xi_i=-\sum_{\rm raw}\xi_i,
\quad \xi_i,\xi_{\rm raw}\in[-L_0,L_0].
\tag{13}
$$

Every mean pole left by (8) is carried by one of the two raw determinants: shifted weights and the remaining physical source have no first-layer pole on the actual compact core throughout the mean tube. Thus a mean-residue anchor is already among $I\cup J$. Expanding before residue collapse keeps $m\ge N-3D$ without exposing a new anchor after the fact. This does not replace the inherited residue prescription by a separate simple-residue norm.

## What stays outside the source

For a mixed pair define

$$
y_{ef}=a_e^+-a_f^--\lambda_t-\lambda_u,\qquad
d_{ef}=a_e^+-a_f^-,
$$

$$
\kappa_t=2\lambda_t+\lambda_u-i/s,\qquad
\kappa_u=\lambda_t+2\lambda_u-i/s,
\quad v_b(y)=4\sinh(\pi by)\sinh(\pi y/b).
$$

The full first-layer mixed multiplier supplied by the external vector quotient and the three chirals is

$$
\mathfrak E_{p,q}(A)=
\prod_{e=1}^p\prod_{f=1}^q
v_b(d_{ef})e^{-\pi(b+b^{-1})y_{ef}}
\Psi_b(y_{ef})\Psi_b(y_{ef}+\kappa_t)
\Psi_b(y_{ef}+\kappa_u).
\tag{14}
$$

It stays outside the holomorphic source, together with both raw Cauchy determinants. In particular the $tu$, $t^{-1}$, and $u^{-1}$ walls and all determinant zeros remain in the joint external functional. Any captured-square continuation of that functional must act on the same source described below. The three factors in (14) cannot be estimated independently with scalar-scale gaps.

Let $\mathcal H_\ell(z,A;a)$ denote the exact remaining normalized signed rank-$m$ core functional, including its polynomial minors, induced measure factor (13), raw analytic weights, all analytic external remainders, the factor following (12), and the original physical source. Remove only (14), the two raw Cauchy determinants, and their displayed combinatorial coefficient. Normalize against the same full-rank physical Cardy reference and perform its exact abelian division once. No reciprocal core determinant is used.

## Uniform physical source norm

Decouple the original rank-$r$ quadratic source before exposing rows. At fixed auxiliary fields its $k$ raw values cost $kX$, while the signed rank-$m$ theorem costs $C(1+F^2+G^2)+CfX$, with $f\le3D$. The surviving linear coefficient is $O(D)$, and Gaussian integration costs $C(1+D^2\epsilon_\beta)$. All original correlations and diagonal scalars remain present.

The shifted light masses satisfy (5), and (6) uses the established pole-only extension. Their cleared moment input is holomorphic on the enlarged fixed saddle box. The actual physical segment and endpoint rectangles have fixed pole margins. The polynomial minors and the other analytic multipliers satisfy the existing numerator theorem, with their usual $CND/\beta$ allowance. The physical Gaussian level remains $M=N-v$, $v\le3D$, so $|M-m|\le3D$ and $m\asymp M$ for small $\kappa$.

The heavy scalar coercivity used for a physical sparse block allows both signs of its real external representatives. Here $\sum_e(r_e^0)^2\ge cD$. Continuing each external normal through (3) changes the exact heavy polynomial by at most $CND(h_0+a_0)\beta/\beta^2=O(ND/\beta)$. Analytic external remainders have at most the usual $CD^2/\beta^2$ cost. Consequently one obtains a common allowance

$$
\mathcal M_{N,D}=
\exp\!\left[
-\frac{cND}{\beta^2}
+\frac{CNDL_1^2}{\beta^2}
+\frac{CND}{\beta}+CND
+\frac{CD^2}{\beta^2}
+CD\log(N/\beta)
\right]
\tag{15}
$$

such that, uniformly on a slightly smaller version of (3),

$$
\boxed{
\int_{[-L_0,L_0]^k}
|\mathcal H_\ell(z,A;a)|\,d^ka\le\mathcal M_{N,D}.
}
\tag{16}
$$

There is no negative power of the scalar regulator or of $t-u$ in (16). The $\log N$ allowance in (15) accommodates measures and rank factors; it is linear in $D$. All core integration in this estimate remains signed. Equation (16) is not an estimate of the product of $\mathcal H_\ell$ with (14) and the raw determinants.

For the actual insertion $B_N=C_K(Q_N)$, retain all $D+k\le3D$ exceptional physical slots in the collective coordinates of the filter theorem. Its exact statistic still has denominator $N^2$, and

$$
Q_N=-A_+-A_--A_+A_-,\qquad
 d_\pm\le C(L_0+\beta+(D+k)/N).
\tag{17}
$$

Choose $L_0$, $\kappa$, and then $\beta$ so that the fixed collective polydisk condition holds on the tube. The same source allowance is multiplied by at most $1+144e^{-c_0K/2}$. The filter-removal difference has norm at most $144\mathcal M_{N,D}e^{-c_0K/2}$. The degree $K=O(N^2/\beta^2)$ produces no new loss.

## External source jet

For each fixed real raw configuration $a$, the remaining core domain in (13) is fixed while the external parameters vary. On (3), its shifted weights and the regular source are holomorphic on a neighborhood of the actual compact domain. Thus $\mathcal H_\ell$ is holomorphic in the external parameters with values in $L^1([-L_0,L_0]^k,da)$; finite-rank domination and (16) justify this statement without continuing the raw trace to complex values.

For a multi-index $\gamma$, Cauchy estimates on a smaller external tube give

$$
\boxed{
\int\left|
\partial_{\log A}^{\gamma}\mathcal H_\ell
\right|\,da
\le\gamma!\left(\frac C\beta\right)^{|\gamma|}
\mathcal M_{N,D}.
}
\tag{18}
$$

The same estimate for the filter-removal difference has the additional factor $144e^{-c_0K/2}$. In particular, differentiating the actual filter through this signed functional does not require its polynomial coefficient norm or a factor $K^{|\gamma|}$.

For the normalized Taylor jet $\partial^{\gamma}\mathcal H_\ell/\gamma!$, the bound is simply $(C/\beta)^{|\gamma|}\mathcal M_{N,D}$. A confluent residue carrying this exact Taylor normalization can therefore use even $|\gamma|=O(D^2)$ at cost $O(D^2\log(1/\beta))$, with no $D^2\log N$ from differentiating the source. This does not remove factorials or large coefficients that may belong to the external current itself.

A common mean displacement changes every $\log A_e$ by the same amount. A complex mean disk of radius $c\beta$ stays in (3), so a $J$th common-mean derivative obeys the sharper direct one-variable form $J!(C/\beta)^J\mathcal M_{N,D}$, without inserting a separate $D^J$ factor by expanding the diagonal derivative. These are source-jet estimates; derivatives falling on (14) or on the raw determinants remain part of their joint current.

The original mean contour can still have scalar-scale clearance from selected and excluded raw nodes. The source bound (18) does not enlarge that contour or remove its pinches. It supplies the fixed-width amplitude required for a joint mixed external operator, with the physical affine trace, source, and filter already controlled. Proving the norm of that completed operator, including its captured-square and other mixed-wall periods, remains the separate task.
