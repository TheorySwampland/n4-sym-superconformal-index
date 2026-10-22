# Mixed finite prefix on the physical core

Date: 2026-10-23. The finite-depth mixed current admits the closed full-\(N\) mean cover used for the bare closed correction. This supplies the finite-prefix pressure estimate under the same compact-core and chemical-complement parameter hierarchy. Only finitely many physical slots have a nonzero radial color. Exploiting that fact keeps the Fourier cutoff and compact temperature threshold independent of the chosen finite prefix length. The source-width condition still depends on that length.

The result uses the established signed-core inputs in [finite-color compact core](double-scalar-finite-color-compact-core.md) and [closed color root current](double-scalar-closed-color-root-current.md). It does not prove the growing-deficit tail. In particular, it does not justify selecting an arbitrarily small scalar radius at an already fixed temperature when the chemical-complement allowance fails. The deduction awaits independent review.

## Actual closed current

Use the full physical kernel, source, abelian factor and row normalization of [mixed-chamber row current](double-scalar-mixed-chamber-row-current.md), equations (1)–(3), (9), and (21). Put

\[
|t|=e^\delta,\qquad |u|=e^{-\varepsilon},\qquad
\delta\ge2\varepsilon>0,
\qquad \eta_j=\frac{j\varepsilon}{8H}.
\tag{1}
\]

For \(D<H\), write \(r=N-D\) and expand the complete annular powers in that equation. The resulting current is exactly

\[
\mathcal T_{N,D}^{t|u,SU}
=\frac{c(t,u)^N}{\mathcal A_1}
\sum_{\mathbf n}\sum_{\mathbf n^++\mathbf n^-=\mathbf n}
\frac{(-1)^{\sum_jn_j^-}}{r!\prod_jn_j^+!n_j^-!}
\int_{C_0^r\times\prod_j C_{j\delta+\eta_j}^{n_j^+}
\times C_{j\delta-\eta_j}^{n_j^-}}
\Omega_N.
\tag{2}
\]

Here \(r\ge n_1\ge\cdots\ge n_{H-1}\ge0\), \(\sum_jn_j=D\), \(\mathcal A_1\) is the single physical abelian factor, and \(\Omega_N\) contains every original pair factor and \(F_N=e^{R_N}B_N\) on all \(N\) physical slots. All circles are complete; no root-chart indicator survives in (2). There are at most \(2H-1\) possible colors but at most \(D\) slots outside color zero.

Relative to canonical \(1/N!\), the absolute color coefficient mass obeys

\[
\begin{aligned}
\mathfrak C_{N,D}
&\le \frac{N!}{(N-D)!}
\sum_{\substack{n_1+\cdots+n_{H-1}=D\\n_j\ge0}}
\frac{2^D}{\prod_jn_j!}\\
&=\frac{N!}{(N-D)!}\frac{[2(H-1)]^D}{D!}
\le\frac{[2(H-1)N]^D}{D!}.
\end{aligned}
\tag{3}
\]

Dropping only the profile restriction gives the first inequality. Consequently \(\log\sum_{D<H}\mathfrak C_{N,D}=O_H(\log N)\). The actual factorials, rather than an assumed full-rank Weyl factor, produce this estimate.

## Original trace and the new mean

Equation (2) permits a fresh mean cover of all physical angles because it is a closed U-period before abelian division. This is the same restoration requirement used in closed-color-root-current (4)–(13). No sparse root-chart Fourier variable is reassigned within a restricted chart.

An exact global trace identity makes the normalization explicit. Let \(G\) be a smooth common-rotation-invariant density on a product of \(N\) fixed gauge circles, and let \(J\) be a nonempty subset of physical slots. With normalized Haar angular measures and the unit-mass periodic delta comb,

\[
\int_{\mathbb T^N}G(\theta)
\delta_{\mathbb T}\!\left(\sum_{j\in J}\theta_j\right)d\theta
=\int_{\mathbb T^N}G(\theta)d\theta.
\tag{4}
\]

To prove this, first use a finite Fejér approximation to the delta comb. Every nonzero Fourier coefficient of the left side contains \(e^{2\pi i\ell\sum_{j\in J}\theta_j}\). Simultaneous rotation by \(a\) multiplies it by \(e^{2\pi i\ell|J|a}\), while preserving \(G\) and the domain, so that coefficient vanishes. Taking the approximation limit proves (4). Thus the original-root trace and the unmarked closed pairing agree with their own complete branch and coarea normalizations. The identity does not hold after inserting a noninvariant hard-chart predicate or after retaining only some trace branches.

Apply the actual phase-only good-mean cover to (2). For a core of size \(m_0=N-f\), its true angular mean \(a\) and deviations satisfy

\[
d^{m_0}\theta=\sqrt{m_0}\,da\,dH_{m_0-1}(\xi),
\qquad \sum_i\xi_i=0,
\qquad \xi\in(J-a)^{m_0}.
\tag{5}
\]

The actual mean domains and endpoint pieces remain. Subtract the weighted radial mean of this core from every physical slot, as an exact common scaling. Ratio invariance preserves \(R_N\), the collective insertion and every pair kernel. If \(a_c\) are the resulting scaled color offsets, then

\[
\sum_cm_{0,c}a_c=0,
\qquad \max_c|a_c|\le C H\delta/\beta.
\tag{6}
\]

The new conditional Fourier variable in (5) is part of that coordinate disintegration. It is not an extra physical trace condition. The original source and its normalization stay at rank \(N\).

## Scalar and product-wheel guard

The full scalar clearance is already row-current (22): it is at least \(c\varepsilon/H\). The raw first-layer determinant estimate can additionally expose inverse product-wheel factors. These have a uniform guard on the same geometry.

Indeed, for two heights in (2), their difference has the form
\[
h_a-h_b=k\delta+e,\qquad |e|<\varepsilon/4.
\tag{7}
\]
For \(k=0\), its distance from either \(\pm(\delta-\varepsilon)\) is at least \(3\varepsilon/4\). For \(|k|=1\), the potentially closest distance is again at least \(3\varepsilon/4\). Larger \(|k|\) only increase it. Therefore, for either ratio orientation,

\[
|1-tu\,z_a/z_b|\ge c\varepsilon
\tag{8}
\]

whenever that factor occurs in a raw denominator. The modulus argument is uniform in all angular coordinates. It uses \(\log|tu|=\delta-\varepsilon\); replacing the physical wheel by an inverted-scalar wheel would not be this argument.

The physical source is legal when
\[
(H+C_0)\delta<c_{\rm src}\beta.
\tag{9}
\]
After actual first-layer exposure, the retained light masses lie in the same fixed shifted strip as in the finite-color theorem. The mixed signs cause no new loss: the unshifted mass normals contain \(\pm\rho-\delta\) or \(\pm\rho+\varepsilon\), both bounded by \(C H\delta\), and the assigned period supplies the old fixed positive normal margin. The raw coordinates and their real angular characters are retained outside the cleared core.

## Rare-color compact estimate

Let the first-layer exposure retain \(m\asymp N\) coordinates, with \(m\ge N-Cf\). At most \(D\) of them have a nonzero original radial color. The common clearing identity of finite-color-compact-core (12) is

\[
T_-T_+\mathsf X_c
=\mathsf Y_*+\mathsf E_c+\mathsf D_c.
\tag{10}
\]

Every \(\mathsf E_c\) is supported in the same \(O(f)\) rows. Each exact endpoint matrix \(\mathsf D_c\) stays in the pencil; it is not set to zero. The fixed shifted-mass strip and (9) give the same endpoint and source estimates as there, uniformly over these heights.

For low Fourier, extract the true color coefficient at

\[
|z_0|=1,\qquad |z_c|=N^{-1}\quad(c\ne0).
\tag{11}
\]

The coefficient cost is \(N^{m-q_0}\le N^D\), where \(q_0\) is the retained population of color zero. Also
\[
\left|\sum_cz_c\right|\le1+\frac{2H-2}{N},
\qquad
\left(1+\frac{2H-2}{N}\right)^m\le e^{2H-2}.
\tag{12}
\]

Use exterior powers of the pencil directly, as in the finite-color theorem; no division by \(\sum_cz_c\) is made. Thus the original signed low-Fourier estimate acquires only \(D\log N+O(H)\) from the finite color coefficient. The common cyclic source corner and the \(O(f)\) field coefficient are unchanged. After exposure the retained offset sum has modulus at most \(CfH\delta/\beta\), so its exact compensation costs at most \(Cf^2H^2\delta^2/\beta^2\).

For high Fourier, it is enough to retain vector zeros in the majority color. Put \(q_0=m-J\), \(J\le D\), and let \(s_0\) be its roof population. Its two actual endpoint curtains have populations \(j_{0,-},j_{0,+}\) and provide

\[
j_{0,-}^2+j_{0,+}^2
\ge K_{q_0-s_0,1},
\qquad
K_{n,1}=\lceil n^2/2\rceil.
\tag{13}
\]

The exact factorial-Laplace integrals on those two curtains are the same ones used in finite-color-compact-core (25). All other curtains remain; their integrals and cross-color factors enter the ordinary amplitude bound. The roof exponential supplies the missing powers because
\[
K_{q_0,1}-K_{q_0-s_0,1}\le m s_0.
\tag{14}
\]

The finitely many exceptional color assignments contribute at most \(N^{O_H(1)}\). The result has the form

\[
\frac{|\widetilde U_{\mathbf m}^{\ell}|}{|Z_{U,M,b}^{\infty}|}
\le N^{O_H(1)}
\exp[mB+mX+CM^2]
\left(\frac{CM}{|\ell|}\right)^{K_{m-D,1}},
\qquad |\ell|\ge CM.
\tag{15}
\]

For each fixed \(H\), eventually \(m\ge2D\), and then \(K_{m-D,1}\ge m^2/8\). The cutoff \(\Lambda M\) can consequently be chosen with the same fixed quadratic reserve for every finite \(H\). Only the rank from which the estimate applies depends on \(H\). The temporary \(mX\) is absorbed by the original Gaussian-field integration in this quadratically suppressed tail, exactly as in the finite-color proof.

This is stronger for the present application than substituting \(S=2H-1\) in the bound \(m^2/(2S)\). It avoids a new compact temperature requirement after the deficit cutoff has been selected. Its small-offset condition remains (9), which is met by reducing the fixed exterior radius after choosing \(H\).

## Pressure estimate and its parameter range

The scalar part of a full physical mean cover is unchanged:

\[
\sum_{a<b}(w_a-w_b)^2
=N\sum_{i\in\mathrm{core}}\xi_i^2+NQ-U^2.
\tag{16}
\]

Its reference is the exact analytic physical pressure, with one abelian division, rather than a rank-reduced source. Genuine external angles have the cover separation, and the light-flavor, heavy scalar, source, endpoint and coarea estimates are those of closed-color-root-current (14)–(19). With (8), (9), and the rare-color estimate, they give

\[
\begin{aligned}
\log\frac{\|\mathcal K_{f,D}\|}{|\mathcal M_N|}
\le{}&-\frac{cNf b_0^2}{\beta^2}
+Cf^2\left[\beta^{-2}+\log(CH/\varepsilon)\right]\\
&+Cf\log(NH/\beta\varepsilon)
+C_{\beta,H,\delta,\varepsilon}N+O_H(\log N).
\end{aligned}
\tag{17}
\]

The core remains signed in this norm. The \(O_H(\log N)\) contains (3), (11), and the finite deficit-profile sum. Finite displacement of the at most \(D\) exceptional slots contributes only \(O_{\beta,H,\delta,\varepsilon}(N)\); it is not charged to all \(N^2\) pairs.

A sufficient sparse threshold satisfies
\[
C\kappa[1+\beta^2\log(CH/\varepsilon)]<cb_0^2.
\tag{18}
\]
Together with the original small Gaussian-source condition and compact temperature reserve, this absorbs the \(f\)-dependent positive terms for \(f\le\kappa N\) at sufficiently large \(N\).

For the actual diffuse and chemical complements, a conservative sufficient absolute allowance is
\[
\mathcal L_{\beta,H}(\delta,\varepsilon)
=C\left[\beta+\frac{H\delta+\varepsilon}{\beta}
+(1+\Lambda_{\rm cen})(H\delta+\varepsilon)
+\beta^2\log(CH/\varepsilon)\right]
<c\min(\kappa a_0^2,\gamma_{\rm chem}).
\tag{19}
\]

This follows by the same full-density radial comparison as for the four-circle closed current; (8) supplies the extra raw-wheel guard and (9) the balanced-nome/source margin. It is deliberately conservative about the finitely many shifted slots. The full physical phase variance supplies the same quadratic gap in the diffuse region. No angularly restricted term is transported to obtain it.

Under (9), (18), (19), and the stated compact hypotheses, summing the exact cover, color and deficit coefficients proves

\[
\boxed{
\log\sum_{D<H}|\mathcal T_{N,D}^{t|u,SU}|
\le (N^2-1)P(-\delta,\varepsilon,b_\perp)
+B_{\beta,H,\delta,\varepsilon}N.
}
\tag{20}
\]

The original transverse extraction is retained, with its original Cauchy allowance when required. Equation (20) is the desired row-current (25) in this explicit parameter range. It is an estimate of the actual finite prefix, not of the supremum of the row insertion in its inward-scalar Cauchy norm.

## Filter and remaining limitation

For fixed \(A_t,A_u>0\), choose
\[
0<\lambda<\min(1/2,A_t/(2A_u)),\qquad
\varepsilon=\lambda\delta.
\tag{21}
\]
The closed scalar pairing can be transported as in row-current (24)–(26). Combining (20) with the original filter then gives the relative quadratic exponent
\[
-A_t\delta+A_u\varepsilon
+C_\beta(\delta+\varepsilon)^2.
\tag{22}
\]
Whenever (9), (18), (19), and \(C_\beta(1+\lambda)^2\delta<A_t/4\) hold simultaneously, (22) is at most \(-A_t\delta/4\). This is a quadratic-rank suppression of the fixed prefix.

For each fixed \(H\) and dressing, the same high-density hierarchy as in the closed filtered theorem is nonempty: choose \(\delta\) polynomially small in \(\beta\), with its coefficient reduced for \(H\), \(\lambda\), and the dressing, then take \(\beta\) sufficiently small. In the compact family where \(C_\beta=O(\beta^{-4})\), a sufficiently small multiple of \(\beta^5\) suffices. At an already fixed temperature, however, \(\beta^2\log(CH/\varepsilon)\) grows as the radius shrinks. Neither holomorphy nor the rare-color improvement proves that the required radius exists for arbitrarily small dressing or arbitrarily large chosen \(H\) at that same temperature.

The all-deficit row-current estimate (27) is still separate. This finite-prefix argument does not control \(D\) proportional to \(N\): the majority-color reserve, fixed source width, and coefficient price used above then require a different analysis. It therefore advances the finite-prefix pressure step while leaving the growing-deficit signed row norm and the complete mixed-axis filter unresolved.
