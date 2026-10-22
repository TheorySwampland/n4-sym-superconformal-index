# Angular complement at a common exterior radius

Date: 2026-10-22. The bounded root-only correction has an actual scalar angular-complement estimate at one common exterior radius, subject to an explicit radius threshold. Outside both dominant chemical boxes, the regular-source Cardy gap absorbs the full rational kernel, the gauge filter, and the balanced radial perturbation. In the conjugate dominant box, the reflected signed-current estimate and the exact scalar filter give the required gap.

The threshold contains \(\beta^2\log(C/\delta)\). It is not uniform as \(\delta\downarrow0\) at fixed temperature. This note retains that restriction and the physical extraction weights. It does not infer the estimate from holomorphy alone.

The whole current is [bounded-base scalar transport](double-scalar-bounded-base-scalar-transport.md), and its local signed bound is [common-radius captured-current norm](double-scalar-adaptive-far-current.md). The regular-source input is [two-scalar exterior](double-scalar-exterior.md), equation (13), or [signed two-scalar functional](double-scalar-functional.md), equation (32). Only that pointwise regular-source gap is needed in the first part below; the signed functional is not applied to a hard original-root chart.

## Physical coordinate and normalization

Use the original independent coordinates

$$
t=x_1,\qquad u=x_2,\qquad w=x_3,\qquad p=y,
\qquad q=\frac{tuw}{p}.
\tag{1}
$$

Keep the transverse extraction radii

$$
|w|=e^{-\beta t_3},\qquad |p|=e^{-\beta t_p},
\qquad t_q=t_3-t_p>0
\tag{2}
$$

fixed, with \(t_3,t_p,t_q\) in their prescribed compact positive set. At \(|t|=|u|=e^\delta\),

$$
|q|=e^{-\beta t_q+2\delta}.
\tag{3}
$$

Require \(\delta<c_{\rm src}\beta\), with \(c_{\rm src}\) small enough that all non-scalar decay rates remain uniformly positive. Holding \(p,q\) fixed instead would be a different extraction coordinate system: its scalar charges would be \(a_1-a_3,a_2-a_3\), and its \(p,q\) charges would be \(a_4+a_3,a_3\). No such coordinate change is made here.

Let \(P_0\) be the formal central pressure at the double scalar face and the radii (2). For original transverse charges \(a_{3,N},a_{4,N}\), retain the exact extraction allowance

$$
\mathcal E_{0,N}
=(N^2-1)P_0
+\beta t_3 a_{3,N}+\beta t_p a_{4,N}.
\tag{4}
$$

The signs in (4) come from the actual powers \(w^{-a_{3,N}}p^{-a_{4,N}}\); no absolute charge is substituted.

For \(D\le\kappa N\), \(r=N-D\), let \(\mathcal R_{N,D}\) be the original-root pairing of

$$
\frac{B^D-(b+B-p_{\rm cyc})^D}{D!},
\qquad
b=C_{-\delta/2},\quad
p_{\rm cyc}=C_{7\delta/8},\quad B=C_{9\delta/8}.
\tag{5}
$$

The cycle label \(p_{\rm cyc}\) is distinct from the nome \(p\). The original \(1/r!\), scalar Cartan factor, abelian removal, trace coarea, full \(N\)-slot source, and original root-chart restriction remain present. For the exterior estimate, use the original real trace section before any signed-core deformation. This avoids an absolute integral of the auxiliary real-Fourier parameter.

## Compatible phase boxes

Choose fixed nested real electric phase boxes \(\mathcal B_+\) and \(\mathcal B_-\), related by complex conjugation, about the two dominant chemical configurations. Their nome phase coordinates have the usual fixed scaled neighborhoods. The complement is denoted \(\mathcal X\).

The boxes can be chosen to match the physical local-current interface. In [squashed light interface](squashed-light-interface.md), equation (2) writes

$$
\Delta_i=d_i+\beta e_i,\qquad
d_i=\frac13+\operatorname{Re}\lambda_i,
\qquad \sum_i d_i=1.
\tag{6}
$$

The real \(d_i\) vary in a fixed small neighborhood of \(1/3\); their deviations are not required to be \(O(\beta)\). Its exact light mass identity is

$$
\mu_{ie}=m_i^0-\varepsilon_e\zeta a_{ie},
\qquad
a_{ie}=\frac{d_e^{\rm ext}-\varepsilon_e w_i}{|s|}
\in\mathbb R.
\tag{7}
$$

Thus changes of the real electric phase move the tangential light bands, while the normal mass range and flavor count stay controlled. The final parameter paragraph of that interface explicitly retains independent nearby real electric phases. The bounded-band continuation changes only the small mass normals. Accordingly the common-radius local estimate is used on these fixed real phase boxes, not on narrower \(O(\beta)\) boxes with an unestimated intervening annulus.

For these same boxes, the established regular-source gap at the face gives constants \(g_{\mathcal B}>0,C_{\mathcal B}\) such that

$$
\sup_{\rho}\mathcal E_{\rm reg}^{\,0}(\rho;\theta)
\le P_0-\frac{g_{\mathcal B}}{\beta^2}
+\frac{C_{\mathcal B}}{\beta},
\qquad \theta\in\mathcal X.
\tag{8}
$$

The empirical gauge measure is arbitrary in (8). The boundary value with the first two scalar decays zero follows from the uniform absolutely summable regular-source expansion.

## Balanced radial perturbation

The complete regular coefficient is

$$
g_m=(1-t^m)(1-u^m)
\frac{w^m-p^m-q^m+(pq)^m}{(1-p^m)(1-q^m)}.
\tag{9}
$$

For fixed phases, put \(t_s=e^s t_0\), \(u_s=e^s u_0\), \(q_s=e^{2s}q_0\), \(0\le s\le\delta\), with \(|t_0|=|u_0|=1\). The numerator ratio in (9), denoted \(H_m(q)\), satisfies

$$
q\partial_q H_m(q)
=\frac{m q^m(w^m-1)}
{(1-p^m)(1-q^m)^2}.
\tag{10}
$$

The denominator square in (10) is essential for the physical coordinate (1). Uniformly in all phases and the allowed radii,

$$
\sum_{m\ge1}\frac{|\partial_s g_m(s)|}{m}
\le
C\sum_{m\ge1}
\frac{e^{-c\beta m}}{(1-e^{-c\beta m})^3}
\le \frac C{\beta^3}.
$$

Hence

$$
\boxed{
\sum_{m\ge1}\frac{|g_m(\delta)-g_m(0)|}{m}
\le \frac{C\delta}{\beta^3}.
}
\tag{11}
$$

This is the correct balanced radial allowance. A bound with only \(\delta/\beta^2\) would omit the motion of \(q\).

For the physical alphabet \(Z\) on any product in (5), let \(Z^0\) have the same angles and unit moduli. Its radial span is \(13\delta/8\). The unchanged source \(R_N=\sum_m g_m p_m p_{-m}/m\) obeys

$$
|R_N(Z;\delta)-R_N(Z^0;\delta)|
\le \frac{C\delta N^2}{\beta^2}.
\tag{12}
$$

Indeed the power-sum product changes by at most \(N^2(e^{13m\delta/8}-1)\), and the regular coefficients have their original exponential decay on this source band.

Combining (8), (11), and (12) gives the actual pointwise source estimate on the three-circle current:

$$
\Re R_N(Z;\delta)
\le N^2P_0-\frac{g_{\mathcal B}N^2}{\beta^2}
+C N^2\left[
\frac1\beta+\frac{\delta}{\beta^3}
+\frac{\delta}{\beta^2}
\right].
\tag{13}
$$

No source is evaluated at a far canonical row alphabet.

## Full rational and gauge-filter allowance

Every scalar denominator in the exact \(Q\)-kernel on (5), including the original-root pairs, is at least \(c\delta\) in modulus. All numerator factors are bounded by a fixed constant. Thus

$$
|Q(z_i/z_j)|\le (C/\delta)^4.
\tag{14}
$$

There are \(\binom N2\) physical pairs. The scalar Cartan factor contributes only \(O(N\log(C/\delta))\). The normalized circle expansion has coefficient mass at most \((1+3^D)/D!\). Original-root volume, trace coarea, and the remaining original normalizations cost at most \(O(N\log N)\) in the logarithm. Consequently the full rational allowance is

$$
2N^2\log(C/\delta)+O_\delta(N\log N).
\tag{15}
$$

This absolute estimate is used only at fixed \(\delta>0\). It is not claimed uniform as that radius vanishes.

If the physical insertion is \(C_L(Q_N)\) or \(D_L(Q_N)\), with
\(L=\lceil\Lambda N^2/\beta^2\rceil\), its exact annular estimate from [analytic localization](double-scalar-analytic-localization.md), equation (9), gives

$$
\log|C_L(Q_N(Z))|,\quad
\log|D_L(Q_N(Z))|
\le C\Lambda\delta\,\frac{N^2}{\beta^2}+O(\delta).
\tag{16}
$$

The statistic still uses all \(N\) slots and the original \(N^2\) denominator. For insertion one, take \(\Lambda=0\).

Equations (13)–(16), with the original abelian removal retained, prove

$$
\boxed{
\log|\mathcal R_{N,D}(\theta)|
\le (N^2-1)P_0
-\frac{N^2}{\beta^2}
\left[g_{\mathcal B}-\mathcal L_\beta(\delta)\right]
+o_{\beta,\delta}(N^2),
\quad \theta\in\mathcal X,
}
\tag{17}
$$

uniformly for \(D\le\kappa N\), where an admissible explicit allowance is

$$
\boxed{
\mathcal L_\beta(\delta)
=C_1\frac{\delta}{\beta}
+C_2\beta
+C_3\beta^2\log(C_4/\delta)
+C_5(1+\Lambda)\delta.
}
\tag{18}
$$

At fixed \(\beta,\delta\), the stated \(o(N^2)\) is uniform in the sparse deficit. Summing over those deficits adds only \(O(\log N)\).

## Exact two-scalar filter

Let the two scalar kernels be

$$
\Psi_i(z_i)=
\zeta_i^{K_i}z_i^{-K_i}
\left(\frac{1+\zeta_i/z_i}{2}\right)^{m_i},
\qquad
\Lambda_i=K_i+\frac{m_i}{2},
\quad z_1=t,\ z_2=u.
\tag{19}
$$

Their coefficient weights have total absolute mass one. With
\(\alpha_i=\arg z_i-\arg\zeta_i\), their modulus on the common radius is exactly

$$
|\Psi_i|
=e^{-\Lambda_i\delta}\cosh(\delta/2)^{m_i}
\left[
1-\frac{\sin^2(\alpha_i/2)}{\cosh^2(\delta/2)}
\right]^{m_i/2}.
\tag{20}
$$

The transverse extraction contributes exactly the last two terms of (4). Thus (17) implies for the actual filtered chemical exterior

$$
\begin{aligned}
\log|\mathfrak R_{N,\mathcal X}^{\rm filt}|
\le{}&
\mathcal E_{0,N}
-\frac{N^2}{\beta^2}
\left[g_{\mathcal B}-\mathcal L_\beta(\delta)\right]\\
&-(\Lambda_1+\Lambda_2)\delta
+(m_1+m_2)\log\cosh(\delta/2)
+o(N^2).
\end{aligned}
\tag{21}
$$

For the original \(K_i,m_i\ge0\) and small positive \(\delta\), the displayed radial filter term is nonpositive. In particular,

$$
\boxed{
\mathcal L_\beta(\delta)<\frac{g_{\mathcal B}}2
\quad\Longrightarrow\quad
|\mathfrak R_{N,\mathcal X}^{\rm filt}|
\le
\exp\!\left[
\mathcal E_{0,N}
-\frac{g_{\mathcal B}}{2\beta^2}N^2
+o(N^2)
\right].
}
\tag{22}
$$

## Conjugate dominant chart

The exact physical gamma products, rational kernels, and collective-filter polynomials have real coefficients. Complex conjugation of all four physical fugacities commutes with the balance relation (1). Reflecting all original root angles preserves their chart, trace normalization, and factorials; in a real-Fourier representation it sends the original parameter to its negative.

Therefore the common-radius signed-current theorem transfers from \(\mathcal B_+\) to \(\mathcal B_-\) with the same constants and the conjugated physical reference:

$$
|\mathcal R_{N,D}(\theta)|
\le |\mathcal M_N^-(\theta;\delta)|
\frac{e^{-aN/\beta^2}}{1-e^{-aN/\beta^2}},
\qquad \theta\in\mathcal B_-.
\tag{23}
$$

This uses the signed core. The crude estimate (15) is not used in this chart.

Choose the boxes small enough that the scalar angles in \(\mathcal B_-\) have distance at least \(d_*>0\) from the selected filter phases \(\zeta_i\). When \(m_i/N^2\) have fixed positive limits, (20) supplies a constant \(\sigma_{\rm filt}>0\) such that the additional angular factor is at most \(e^{-\sigma_{\rm filt}N^2+o(N^2)}\).

For complete reference bookkeeping define

$$
\begin{aligned}
\mathfrak h_\beta(\delta)
=\limsup_{N\to\infty}\frac1{N^2}
\sup_{\theta\in\mathcal B_-}\big[
&\log|\mathcal M_N^-(\theta;\delta)|
-(N^2-1)P_0\\
&-(\Lambda_1+\Lambda_2)\delta
+(m_1+m_2)\log\cosh(\delta/2)
\big].
\end{aligned}
\tag{24}
$$

The actual conjugate contribution then satisfies

$$
\boxed{
\log|\mathfrak R_{N,-}^{\rm filt}|
\le
\mathcal E_{0,N}
-[\sigma_{\rm filt}-\mathfrak h_\beta(\delta)]N^2
-\frac{aN}{\beta^2}
+o(N^2).
}
\tag{25}
$$

Thus \(\mathfrak h_\beta(\delta)<\sigma_{\rm filt}\) is the precise reference threshold. Under the common sharp outward reference estimate
\(\mathfrak h_\beta(\delta)\le-(A_1+A_2)\delta+B_\beta\delta^2\), the usual choice
\(\delta<(A_1+A_2)/(2B_\beta)\) makes it negative. The sharp reference comparison and full filtered assembly are recorded in [common-radius filtered assembly](double-scalar-common-radius-filtered-assembly.md); they are not replaced by the rough source perturbation (11). If needed, the rough bound only gives an allowance of order \(\delta/\beta^3\) in (24).

## Admissible radius and conclusion

Choose \(\delta\) first within the physical source margin, the exterior threshold (22), and the required sharp-reference interval. Then choose the sparse fraction \(\kappa>0\) small enough for the local signed-current theorem, in particular its condition of the form

$$
C\kappa\,[\beta^{-2}+\log(C/\delta)]
<\frac{a}{2\beta^2}.
\tag{26}
$$

There is no requirement to set \(\delta=c\beta\kappa\).

The logarithmic term in (18) imposes a genuine lower radius scale. A simple sufficient admissible interval has the form

$$
C_0e^{-c_{\mathcal B}/\beta^2}
<\delta<
\min\left\{
c_1\beta,\,
\frac{A_1+A_2}{2B_\beta}
\right\},
\tag{27}
$$

with the other terms in (18) assigned fixed fractions of the available gap. The constants depend on the fixed phase boxes and the physical source bounds. Equation (27) describes a positive open range when its endpoints are ordered. It does not cover every arbitrarily small positive outward displacement at fixed \(\beta\).

Combining (22) and (25) gives an \(e^{-cN^2}\) bound for the full scalar angular complement of the selected cubic patch whenever these stated thresholds hold. The estimate retains the original transverse extraction factors, the complete physical \(e^{R_N}\), its gauge filter, every rational pair factor, and the original trace. The remaining limitation is quantitative: removing the lower scale in (27) would require a stronger signed estimate for the actual original-root angular restriction, not an application of a whole-circle functional to that restriction without a contour identity.
