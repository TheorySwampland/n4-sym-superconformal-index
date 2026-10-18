# Guarded annular block in one direction

Date: 2026-10-18. The signed sparse estimate of [double-scalar-one-direction.md](double-scalar-one-direction.md) extends to guarded auxiliary annular arcs in one common light orientation, before any root capture. Small-angle radial side pieces may be included under the pairwise margin below. The original roots remain on their physical mean-conditioned section. This note records the changes to the frozen physical proof; it does not identify an auxiliary current with a contour decomposition or supply its outer coefficient.

## Domain and period circle

Use $s=i|s|e^{i\theta}$, $|s|\asymp\beta$, $\zeta=e^{-i\theta}$, and $b=\sqrt{\sigma/\tau}$ as in the physical note. There are $n=N-h$ original core roots and $h=h_{\mathrm l}+h_{\mathrm s}$ auxiliary singletons: $h_{\mathrm l}$ light arcs and $h_{\mathrm s}$ radial side pieces. The physical core has its actual mean $c$, $\sum_i\xi_i=0$, and

$$
x_i=i\xi_i/s\in\mathcal S=\zeta[-R_-,R_+],\qquad
R_\pm\asymp D_{\rm core}/\beta.
\tag{1}
$$

There is no additional predicate on the interior of this cube section. Distinguish its fixed geometric width $D_{\rm core}$ from the auxiliary nesting count $D_{\rm aux}\le\kappa N$. Write the auxiliary multiplicative coordinate relative to $c$ as $A_e=R_e e^{2\pi i r_e^0}$ and fix the additive lift

$$
\rho_e=\log R_e,\qquad
r_e=r_e^0-\frac{i\rho_e}{2\pi},\qquad
\rho_{\max}=\max_e|\rho_e|\le C D_{\rm aux}\delta_N,
\qquad \delta_N\asymp N^{-2}.
\tag{2}
$$

This includes outer radii of logarithmic size $O(D_{\rm aux}\delta_N)$ and inner radii of size $-O(\delta_N)$. Fix one orientation $\varepsilon\in\{+1,-1\}$ for every light arc. Their real representatives satisfy $|\varepsilon r_e^0-d_*|\le L$ near a common $d_*\simeq1/3$, and have identical $t,u$ light membership. All other light walls meeting the enlarged core box are retained. The side pieces have fixed angular representatives near $\pm a_{\rm cut}$, with

$$
D_{\rm core}\ll L\ll a_{\rm cut}\ll\frac13.
\tag{3}
$$

Widths here are in additive electric coordinates. In particular, side–side differences stay away from scalar walls, and light–side differences have distance at least $c a_{\rm cut}$ from the scalar phases $\pm d_t,\pm d_u$. The latter condition is essential: arbitrary regular auxiliary arcs are not included. Constants may depend on the fixed $a_{\rm cut}$.

Let $\delta_v=\log|v|\asymp\delta_N$ for $v=t,u$. On every light arc require the orientation-dependent guards

$$
|\varepsilon\rho_e-\delta_v|\ge c\delta_N,
\qquad v=t,u.
\tag{4}
$$

No radial guard is required on the side pieces, whose tangential margins separate their poles. On the fixed period circle, **hold $s,\Delta_t,\Delta_u$ and the auxiliary paths in the original electric coordinates fixed**, and let $\Delta_3=1+\sigma+\tau-\Delta_t-\Delta_u$ enforce balance. Thus the radii, guards, cut angles, core interval, and flavor lists remain fixed. Holding instead the offsets in $\Delta_i=(1+\sigma+\tau)/3+\lambda_i$ fixed could move the scalar normals by $O(\beta)$ and would not preserve (4).

The starting measure is the original rank-$n$ root $U$-torus measure, on a fixed short-lift chart. In normalized real angular coordinates its exact mean decomposition is

$$
d^nV=\sqrt n\,dc\,dH_{n-1}(\xi),\qquad \sum_i\xi_i=0.
$$

The inherited core factor is $1/n!$. The actual outer current coefficient $c_{\rm aux}$ and its exact nonzero $U\to SU$ abelian divisor $\mathcal A_{\rm ab}$ remain outside this chart calculation. If every auxiliary fiber rotates with $c$, the ratio-dependent integrand and auxiliary logarithmic measures are independent of $c$ and its normalized integral is one. Otherwise retain the $c$ integral, whose length is bounded, and apply the estimate only on slices satisfying the stated geometry. Auxiliary complex coordinates never enter this mean. In particular, the physical full-$SU(N)$ cell factor $\sqrt{N/n}$ is not the Jacobian of this chart.

## Mass and pole gap

Reflect all coordinates once if $\varepsilon=-1$: put $\widehat x_i=\varepsilon x_i$, $\widehat r_e=\varepsilon r_e$, and $\widehat\rho_e=\varepsilon\rho_e$. The reflected interval remains a fixed physical interval, and the trace remains zero. For a light label define

$$
y_{v,e}=\frac{i(\Delta_v-\widehat r_e)}s+\widehat x,
\qquad Q_s=2\pi|s|,\qquad
A_b=\ell_\theta(ib),\quad B_b=\ell_\theta(i/b).
\tag{5}
$$

Both period normals have a fixed positive lower bound. The exact mass normals are

$$
\ell_\theta(y_{v,e})=\frac{\widehat\rho_e-\delta_v}{Q_s}\quad(v=t,u),\qquad
\ell_\theta(y_{3,e})=A_b+B_b+
\frac{\delta_t+\delta_u+\widehat\rho_e}{Q_s}.
\tag{6}
$$

Since $\rho_{\max}=o(\beta)$ at fixed temperature, shifting $y_{t,e}$ by $ib$ and $y_{u,e}$ by $i/b$ gives strict positive lower and upper strip margins. The third family has a bounded positive pole margin and may cross a zero line; the pole-only extension in the physical note applies.

For an explicit real tangential decomposition, put $\kappa_{v,e}=\operatorname{Im}\Delta_v+\widehat\rho_e/(2\pi)$. Then

$$
\frac{i(\Delta_v-\widehat r_e)}s
=m_{v,e}^0-\zeta\alpha_{v,e},\qquad
m_{v,e}^0=\frac{i\kappa_{v,e}}{\operatorname{Im}s},\qquad
\alpha_{v,e}=
\frac{\varepsilon r_e^0-\operatorname{Re}\Delta_v+
(\operatorname{Re}s/\operatorname{Im}s)\kappa_{v,e}}{|s|}
\in\mathbb R.
\tag{7}
$$

The normal centers depend on the label but stay in the required compact set after the prescribed shifts. The tangential sizes are at most $C(1+L/\beta)$. This is the mass hypothesis used by [squashed-geronimus.md](squashed-geronimus.md); the auxiliary scaled coordinates themselves are generally complex.

## Determinant and retained trace

Set $a_e=i(\widehat r_e-d_*)/s$, $\mu_v=i(\Delta_v-d_*)/s$, $z_i=e^{2\pi b\widehat x_i}$, and $w_i=e^{2\pi\widehat x_i/b}$. The marks retain a single multiplier per color even for unequal radii:

$$
B_e=\lambda e^{2\pi ba_e},\quad \lambda=e^{-2\pi b\mu_t},\qquad
C_e=\eta e^{2\pi a_e/b},\quad \eta=e^{-2\pi\mu_u/b}.
\tag{8}
$$

Consequently $\Delta(B)\prod_eB_e^{-(h_{\mathrm l}-1)/2}=V_b(a)$ exactly, and likewise for $C,1/b$. Powers mean the displayed exponentials with their fixed lifts. Unequal radii introduce no correction to this cancellation. Apply the physical note's exact modular shift and double determinant identities (11)–(23), replacing its Cauchy-column count $h$ by $h_{\mathrm l}$ while keeping the initial core rank $n=N-h$. The remaining external pair factors, including every side label, are retained in the analytic external quotient.

For overlap $\ell$, put $d=h_{\mathrm l}-\ell$, $k=2h_{\mathrm l}-\ell$, and $m=n-k$. If $c_{\rm aux}$ is the inherited outer current coefficient, the coefficient after the original core $1/n!$ and row relabeling is exactly

$$
\frac{c_{\rm aux}(-1)^d}{\ell!\,d!^2\,m!}.
\tag{9}
$$

No external $1/h!$ or $1/h_{\mathrm l}!$ is supplied by this operation. Such a factor is included only if it is already part of $c_{\rm aux}$. The two raw Cauchy determinants remain intact in the identity.

Equation (9) is the coefficient in the $U$ functional; the inherited overall division by $\mathcal A_{\rm ab}$ is performed once afterward. Expose only their $k\le2h_{\mathrm l}$ original core coordinates. Combining the conditional coarea factor $\sqrt{n/m}$ with the mean factor above gives the exact original-coordinate measure

$$
d^nV=\frac n{\sqrt m}\,dc\,d^k\xi_{\rm raw}\,dH_{m-1}(\xi_K),
\qquad \sum_{i\in K}\xi_i=-\sum_{\rm raw}\xi_i.
$$

The remaining interval is unchanged. After the displayed physical scaling and optional reflection, its exact trace is $T'=-\sum_{\rm raw}\widehat x_i\in\zeta\mathbb R$. The residual polynomial has degree $d$ in each alphabet; its half-monomial is exactly $e^{\pi\ell(b+b^{-1})T'}$. Scale factors are those obtained by transporting this measure; the new rank and coarea factors have only logarithmic cost. No full-alphabet or auxiliary mean is substituted for the original-root mean.

The zero-layer gap (4), together with the fixed nonzero-layer period margins, gives

$$
|(z_i-B_e)^{-1}|\le C|B_e|^{-1}
\frac{\beta}{|\widehat\rho_e-\delta_t|},\qquad
|(w_i-C_e)^{-1}|\le C|C_e|^{-1}
\frac{\beta}{|\widehat\rho_e-\delta_u|}.
\tag{10}
$$

There are only $2h_{\mathrm l}$ denominators in each double Leibniz product. Their norms and factorials cost $Ch_{\mathrm l}\log(N/\beta)$, with the existing mark-size allowance. Both signs of a guarded normal are permitted. For negative light orientation, the guard is explicitly $|\rho_e+\delta_v|\ge c\delta_N$; reflection does not preserve the positive-orientation guard with unchanged radii.

## Scalar and norm

Decouple the original rank-$n$ core source before exposing rows. The raw field cost is $kX$, and the signed remaining core costs $C(1+F^2+G^2)+CfX$, with $f\le3h_{\mathrm l}$. Its source integration therefore costs $C(1+h^2\epsilon_\beta)$, as in the physical note. The level remains $M=N-v$, $v\le3h$, and $m\ge N-3h$, so $|M-m|\le Ch$. No second light contact is introduced.

At the real representatives, the heavy coercivity has

$$
Q^0=\sum_e(r_e^0)^2\ge c h_{\mathrm l}+c a_{\rm cut}^2h_{\mathrm s},\qquad
\operatorname{Re}E_{\rm mix}
\le-\frac{cN(h_{\mathrm l}+a_{\rm cut}^2h_{\mathrm s})}{\beta^2}
+\frac{CNh}{\beta}
+\frac{CNh\rho_{\max}}{\beta^2}.
\tag{11}
$$

The last term follows by analytic continuation of the exact heavy polynomial with its branch labels fixed. The weighted regular-source displacement has the same bound, since only pairs involving a displaced auxiliary label change. With (2), this additional cost is at most $ChD_{\rm aux}/(N\beta^2)$ and is absorbed by the existing $Ch^2/\beta^2$ allowance. The original signed core source is unchanged.

Within the light group, the external real differences are at most $2L$ and imaginary differences are $O(\rho_{\max})$. Extracting its exact external vector leaves a heavy modular quotient bounded by $e^{Ch^2/\beta^2}$. The light–side and side–side margins in (3) give the same bound for their complete pair factors. Core–side factors are ordinary analytic numerators, with total cost $CNh_{\mathrm s}/\beta$. These bounds use the heavy modular factors, not a positive-decay elliptic logarithm annulus. No inverse external vector is estimated at its zeros.

Let $I_{\rm arc}^{SU}$ be the original-current block with its inherited coefficient $c_{\rm aux}$, the original-root $U$ measure just specified, division by $\mathcal A_{\rm ab}$, and $B_N=1$. Write $\mathcal M_N$ for the common $SU$ Cardy reference of the physical note and $\mathcal M_N^U=\mathcal A_{\rm ab}\mathcal M_N$ for its corresponding $U$ reference. The resulting bound keeps the abelian divisor explicit:

$$
\begin{aligned}
|I_{\rm arc}^{SU}|\le
\left|\frac{c_{\rm aux}}{\mathcal A_{\rm ab}}\right|
|\mathcal M_N^U|\exp\bigg[
&-\frac{cN(h_{\mathrm l}+a_{\rm cut}^2h_{\mathrm s})}{\beta^2}
+\frac{CNh_{\mathrm l}L^2}{\beta^2}
+\frac{CNh}{\beta}+CNh\\
&+\frac{Ch^2}{\beta^2}+Ch\log(N/\beta)\bigg].
\end{aligned}
\tag{12}
$$

This statement leaves the actual outer coefficient visible. If its logarithmic growth fits the displayed allowance, it may be absorbed there. With the fixed period circle and $a_{\rm cut}$ chosen first, choose $L\ll a_{\rm cut}$ and its fixed ratio to $D_{\rm core}$, then $\kappa$ small, then fixed $\beta$ small, and finally $N$ large. The exponent in (12) is at most $-c'Nh/\beta^2$. The case $h_{\mathrm l}=0$ uses the ordinary signed core estimate with no raw exposure.

The conclusion concerns this guarded one-direction light subclass and the specified side pieces. It does not treat mixed light orientations, arbitrary auxiliary arcs, root captures, or the coefficient and multiplicity of an assembled stopped-current expansion.
