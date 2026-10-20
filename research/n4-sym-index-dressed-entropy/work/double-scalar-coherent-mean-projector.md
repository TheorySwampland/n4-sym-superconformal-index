# Coherent mean projector

Date: 2026-10-20. The completed closed-mean current admits a growing-deficit estimate on the subclass where all auxiliary phases lie in one short arc. A thin annular-sector boundary realizes its actual selected mean residues, including collisions. The two Cauchy–Vandermonde expansions leave only $2D$ raw denominators, so its scalar-scale boundary clearance costs $O(D\log N)$, rather than $O(D^2\log N)$. At most $2D$ original roots are exposed; the remaining signed core keeps its original real affine trace. The physical regular source and the central collective filter can both be retained. This deduction awaits independent review. It does not estimate mixed auxiliary phase configurations.

The starting closed current is [double-scalar-closed-mean-current.md](double-scalar-closed-mean-current.md). The determinant and physical norm inputs are [double-scalar-one-direction.md](double-scalar-one-direction.md) and [double-scalar-annular-one-direction.md](double-scalar-annular-one-direction.md). The collective insertion theorem is [double-scalar-collective-core-filter.md](double-scalar-collective-core-filter.md).

## Actual component and contour

Keep the notation of the closed-mean identity: $r=N-D$, $\nu_i=e^{2\pi i\xi_i}$, $\xi\in T_0^{(r)}\subset[-L_0,L_0]^r$, and $\mathcal P_D=P_D(C_{R_1}-C_b,\ldots,C_{R_D}-C_b)$. The current is

$$
\mathcal I_D=
\frac{\sqrt r\,c^N}{r!D!\,\mathcal A_{\rm ab}}
\int_{T_0^{(r)}}\mathscr Q_r(\nu)
\int_{R\mathcal P_D}
\mathfrak R_{1,R}[\mathscr L_D]\,d\mu(X)\,dH_{r-1}(\xi),
\tag{1}
$$

where $\mathcal A_{\rm ab}$ is its exact $U\to SU$ divisor, $\mathscr L_D$ includes the entire auxiliary pair kernel and all root–auxiliary factors, and $F=e^{R_N}B_N$ is evaluated on the complete physical alphabet $(z\nu,X)$.

Take scalar radial logs comparable to $\delta_N=N^{-2}$, with their fixed comparison constants. A concrete choice of radii has

$$
-\log b\asymp\delta_N,\qquad
\log R_0\asymp\delta_N,\qquad
\log R_j\asymp(j+1)\delta_N,
\qquad \log R=H=h_0\beta,
\tag{2}
$$

where the spacing constant in $R_j$ exceeds the scalar radial upper constant. Choose $h_0>0$ sufficiently small for every physical source and nonzero nome-layer margin. Then $Rb>\max(|t|,|u|)$ for large $N$, and all contours fit in the fixed source annulus uniformly for $D\le\kappa N$. The comparisons in (2) include quantitative guards

$$
|\log b-\log|s||\ge c\delta_N,\qquad
\log R_j-\log|s|\ge c\delta_N,
\quad s=t,u.
\tag{3}
$$

Fix an additive phase center $\alpha$. Consider the measurable part of the auxiliary integral in (1) for which all phases admit lifts

$$
x_a=|x_a|e^{2\pi i\alpha_a},\qquad
|\alpha_a-\alpha|\le L_X.
\tag{4}
$$

An additional measurable auxiliary-only multiplier of modulus at most one is allowed. This restriction is made **after** the full closed-mean identity (1); a restricted auxiliary arc is not asserted to satisfy its terminal unanchored cancellation separately.

Write $d_s=\arg(s)/(2\pi)$ with $d_s\simeq1/3$, and choose a reference $d_*$ so that $|d_s-d_*|\le L_s$. Choose fixed widths with

$$
L_X+L_0+L_s<W,\qquad W+L_X<L_1\ll1/3.
\tag{5}
$$

All differences are strict by fixed margins. Let $\Sigma_\alpha$ be the mean annular sector

$$
\Sigma_\alpha=
\{z:1<|z|<R,\quad
|\arg z/(2\pi)-(\alpha-d_*)|<W\},
\qquad \Gamma_\alpha=\partial\Sigma_\alpha.
\tag{6}
$$

Use the positive boundary orientation. The possible forward mean nodes have phases $\alpha_a-d_s-\xi_i$, all strictly inside the angular interval in (6). The inverse nodes have phases $\alpha_a+d_s-\xi_i$, uniformly outside it. The inner auxiliary nodes $x_a/(s\nu_i)$ lie between radii $1$ and $R$, whereas every outer auxiliary forward node lies above $R$. Consequently the *entire* mean residue in (1), on this component, is exactly

$$
\boxed{
\mathfrak R_{1,R}[\mathscr L_D]
=\oint_{\Gamma_\alpha}\mathscr L_D(z,X;\nu)\,d\mu(z).
}
\tag{7}
$$

This is a closed cycle, not a sum of collapsed simple residues. It continues directly through equal-color and equal-mean-node collisions. The radial sides have fixed angular clearance from every mean node. On the outer arc the selected and excluded forward nodes have the small but quantitative clearance (3). On the inner arc they have a temperature-scale radial clearance. No fixed-width boundary separating selected and excluded outer-arc nodes is asserted or needed.

The phase cut in (4) does not depend on the original relative roots. Thus it does not alter their real cube section, and replacing the mean residue by (7) creates no relative-root endpoint face.

## Physical block on the boundary

For each fixed $(z,X)$ on the right side of (7), remove the common center $z$. The actual original roots are still $\nu_i$ and the auxiliary coordinates become

$$
A_a=x_a/z=e^{2\pi i r_a^0+\rho_a},\qquad
\rho_a=\log|x_a|-\log|z|.
\tag{8}
$$

By (5), every $r_a^0$ lies within $L_1$ of $d_*$. All $D$ auxiliary slots therefore have the same positive light orientation relative to the original compact core. Their pair differences remain in one small heavy sector. In particular, the inverse root–auxiliary denominators and the auxiliary pair scalar denominators have fixed phase clearance on the required local source domains. They are not included in the raw denominator count below; their analytic physical weights are retained.

Here $|\rho_a|\le H+O(D\delta_N)\le2h_0\beta$ for large $N$. This slightly enlarges the $o(\beta)$ radial range of the guarded annular note to a sufficiently small fixed multiple of $\beta$. Its proof extends as follows. With $s_{\rm phys}=i|s_{\rm phys}|e^{i\theta}$ and $\zeta=e^{-i\theta}$, the unshifted light normals are exactly

$$
\ell_\theta(y_{v,a})=
\frac{\rho_a-\log|v|}{2\pi|s_{\rm phys}|},
\qquad v=t,u.
\tag{9}
$$

Choosing $h_0$ small keeps these in a fixed short interval about zero. Shifting the $t$ family by $ib$ and the $u$ family by $i/b$ still gives strict positive lower and upper mass margins. Balance leaves the third retained family in a fixed positive pole-normal range; its possible zeros require only the already established pole-only extension. The exact real tangential decomposition in the annular note gains only a bounded normal center and an $O(1)$ tangential shift. The heavy action changes by at most

$$
CND\max_a|\rho_a|/\beta^2\le CND/\beta,
\tag{10}
$$

which fits the existing physical allowance. The original rank-$r$ quadratic source remains unchanged after the common gauge rescaling.

Hold $s_{\rm phys}$, $\Delta_t$, $\Delta_u$, and the mean and auxiliary paths in the original electric coordinates fixed on the period circle; enforce balance through $\Delta_3$. This preserves (3), (5), (9), the source annulus, and the nonzero nome-layer margins.

## Raw determinant and trace

Use the exact modular variables and shifts of the one-direction theorem. For the core $x_i=i\xi_i/s_{\rm phys}$ put

$$
Z_i=e^{2\pi b x_i},\quad U_i=e^{2\pi x_i/b},\qquad
B_a=\lambda e^{2\pi b a_a},\quad
C_a=\eta e^{2\pi a_a/b},
\tag{11}
$$

where $a_a=i(r_a-d_*)/s_{\rm phys}$ and the multipliers $\lambda,\eta$ are common to their respective color families. The complex radii and the common mean variable do not change that common-multiplier property. The exact external modular vector therefore cancels the two node Vandermondes in the rectangular identities, just as in one-direction (15). No inverse external Vandermonde is estimated.

Expand the two determinants along their $D$ Cauchy columns. For overlap $\ell$ let

$$
d=D-\ell,\qquad k=2D-\ell,\qquad m=r-k=N-3D+\ell.
\tag{12}
$$

The exact double Laplace summand keeps the two $D\times D$ raw Cauchy determinants, the rank-$m$ vector, and the polynomial insertion

$$
P(Z,U)=\prod_{j\in B_{\rm row}}(Z-Z_j)
\prod_{j\in A_{\rm row}}(U-U_j).
\tag{13}
$$

Its degree is $d\le D$ in each alphabet. The residual half-monomial is the same exact scalar on the actual affine trace as in one-direction (23). With the inherited external $1/D!$, the core Weyl and relabeling coefficient is

$$
\frac{(-1)^d}{D!\,\ell!\,d!^2\,m!}.
\tag{14}
$$

This is to be multiplied by the coefficient of the selected $P_D$ monomial and the already present scalar normalization; no second auxiliary factorial is introduced.

Exposing the $k$ actual original-root coordinates gives exactly

$$
\frac r{\sqrt m}\,d^k\xi_{\rm raw}\,dH_{m-1}(\xi_K),
\qquad
\sum_{i\in K}\xi_i=-\sum_{\rm raw}\xi_i,
\qquad \xi_i,\xi_{\rm raw}\in[-L_0,L_0].
\tag{15}
$$

The factor $d\mu(z)$ remains outside (15). Complex auxiliary coordinates never enter this real trace. The signed rank-$m$ core therefore has exactly the physical affine domain of the established finite-matrix theorem, with $m\ge N-3D$.

The denominator count is taken only after this algebra. Each double Leibniz product contains precisely $2D$ raw Cauchy denominators. On the inner and outer mean arcs their balanced gap is bounded below by $c\delta_N/\beta$ from (3), (8), and (9). On the radial mean sides the zero-layer poles are separated by the fixed angular margin in (5). Every nonzero lattice layer retains its fixed period-normal margin because $h_0$ is small. The elementary exponential-distance estimate used in one-direction (24) consequently gives on the whole $\Gamma_\alpha$

$$
\prod_{\text{one double Leibniz term}}
|\text{raw Cauchy factor}|
\le e^{CD(1+L_1/\beta)}
\left(\frac{C\beta}{\delta_N}\right)^{2D}.
\tag{16}
$$

The two Leibniz factorials and (16) cost at most $CD\log(N/\beta)+CD(1+L_1/\beta)$. This is the narrow-projector estimate. It does not use a divided-difference bound with $D(D+1)$ powers of the clearance, and it never estimates an $r\times r$ determinant by absolute values.

For an explicit conditional operator norm, denote by $\mathcal H_\ell(z,X;a)$ the remaining signed rank-$m$ functional in the exact overlap summand after removing its two raw Cauchy determinants and the scalar coefficient $1/[D!\ell!d!^2]$. Include in $\mathcal H_\ell$ the normalized $1/m!$ core integral, the measure factor in (15), every raw analytic factor, the physical normalization relative to $\mathcal M_N$, and the actual original source. Put

$$
M_\ell=\sup_{z\in\Gamma_\alpha,\ X\text{ in the coherent contour component}}
\int_{[-L_0,L_0]^k}|\mathcal H_\ell(z,X;a)|\,d^ka.
$$

The supremum also ranges over the finitely many product components of $R\mathcal P_D$. If these signed-core allowances are supplied, (14), (16), and the normalized $P_D$ coefficient mass give directly

$$
\left|\frac{\mathcal I_{D,\alpha}^{\rm coh}}{\mathcal M_N}\right|
\le
\exp\!\left[CD\log(D+1)+CD(1+L_1/\beta)\right]
\left(\frac{C\beta}{\delta_N}\right)^{2D}
\max_{0\le\ell\le D}M_\ell.
\tag{16a}
$$

This displays precisely where the remaining signed-core norm is used. The following paragraph supplies it for the stated physical source class. An arbitrary Banach-valued analytic insertion would instead require its own bound for $M_\ell$.

## Signed source and filter

The physical core proof now follows the guarded one-direction proof with the normal-range adjustment (9)–(10). Decouple the original rank-$r$ quadratic source before exposing any rows. Its raw field coefficient is $k\le2D$; the shifted-light count is at most $3D$. The surviving source coefficient is therefore $O(D)$ and its Gaussian integration has the same $O(1+D^2\epsilon_\beta)$ cost. The polynomial (13) and the retained analytic heavy multipliers are holomorphic on the fixed compact theorem domains. The shifted light weights satisfy its fixed mass hypotheses; its prescribed finite pole clearing supplies the holomorphic moment input on the enlarged saddle box. The number of clearing and boundary rows remains $O(D)$ because the normal centers stay in the same fixed compact set. Thus the same core allowance applies; no unproved holomorphy of an uncleared light weight on the whole saddle box is needed. No regular source of a newly chosen rank is substituted for $e^{R_N}$.

The bound applies with $B_N=1$. It also applies to the actual central polynomial filter $B_N=C_K(Q_N)$. After (12), there are $D+k\le3D$ exceptional physical slots: the original $D$ auxiliaries and the $k$ raw original roots. Relative to the same center $z$, retain every one of them in the constants $b_\pm$ of the collective insertion theorem. Then exactly

$$
Q_N=1-(1+A_+)(1+A_-),\qquad
d_\pm\le C(L_0+\beta+D/N).
\tag{17}
$$

Choose the fixed core width, $\kappa$, and then $\beta$ so that the theorem's fixed collective polydisk condition holds uniformly on $\Gamma_\alpha$ and on every raw interval. Its application to each still-signed core changes the upper allowance by at most $1+144e^{-c_0K/2}$. The filter-removal difference has the factor $144e^{-c_0K/2}$ with the same subsequent raw and mean estimates. The degree $K$ creates no additional regulator or factorial loss. This step uses the established one-body numerator theorem, not a sup-norm estimate for arbitrary symmetric rank-$m$ sources.

## Estimate and scope

Let $\mathcal I_{D,\alpha}^{\rm coh}$ denote the component of (1) restricted by (4), with an auxiliary-only multiplier of modulus at most one and with $B_N=1$ or $C_K(Q_N)$. The normalized coefficient mass of the expanded $P_D$ is at most $2^{2D-1}$. Its contours have bounded normalized lengths, and $\Gamma_\alpha$ has bounded logarithmic length independent of $D,N$. The previous estimates therefore give, relative to the same physical $SU$ Cardy reference $\mathcal M_N$,

$$
\boxed{
\log\left|\frac{\mathcal I_{D,\alpha}^{\rm coh}}{\mathcal M_N}\right|
\le
-\frac{cND}{\beta^2}
+\frac{CNDL_1^2}{\beta^2}
+\frac{CND}{\beta}+CND
+\frac{CD^2}{\beta^2}
+CD\log(N/\beta).
}
\tag{18}
$$

The exact abelian division in (1) is performed once; it cancels against the same divisor relating the physical $U$ and $SU$ references in the guarded annular estimate. All $D$ auxiliary real representatives on $\Gamma_\alpha$ remain near $+1/3$, which supplies the leading coercivity in (18). Their common complex radial displacement contributes only (10).

For the filter-removal difference, multiply the right-side exponential allowance by $144e^{-c_0K/2}$. With the period and source margins fixed first, take $L_1$ small, then $\kappa$ small, then a sufficiently small fixed $\beta$, and finally large $N$. Uniformly for $1\le D\le\kappa N$, (18) is at most $-c'ND/\beta^2$.

This controls a genuine component of the completed closed-mean representation at growing deficit, including its inherited inner/outer separation and same-orientation confluences. It does not construct a decomposition of all auxiliary configurations into such coherent blocks. When the auxiliary phases populate different arcs, a single mean sector may see both light orientations, the exact external vector cancellation no longer has the form (11), and opposite-side mean captures can occur. The full mixed-phase current norm remains open.
