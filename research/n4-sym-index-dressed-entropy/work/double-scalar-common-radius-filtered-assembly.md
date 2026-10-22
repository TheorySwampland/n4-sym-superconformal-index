# Global filtered bound for the bounded captured family

Date: 2026-10-22. The bounded root-only captured correction can be paired with the original two-scalar coefficient filters on the entire chemical torus. Its exact common-radius transport, signed local norm, physical outward action, and a direct angular-complement estimate give a quadratic-rank suppression under an explicit radius condition. That condition holds on an open high-density double-dressed range; the present absolute complement estimate does not cover arbitrarily small dressing at an already fixed temperature.

This concerns the complete resummed correction with sparse total deficit. It does not replace the other families of the continued index, prove a large-deficit tail, or establish the nonzero joint polar signal.

The current and its common-radius norm are [common-radius captured-current norm](double-scalar-adaptive-far-current.md). Its global transport is [bounded-base scalar transport](double-scalar-bounded-base-scalar-transport.md). The new analytic inputs are [physical outward action](double-scalar-outward-reference-action.md), [fixed-radius angular complement](double-scalar-fixed-radius-angular-complement.md), and [original filtered normalization](double-scalar-filtered-global-assembly.md). The combined deduction awaits independent review.

## Original charge and filter

Use the original independent variables

$$
(t,u,w,p)=(x_1,x_2,x_3,y),\qquad q=tuw/p.
\tag{1}
$$

At the two-zero face, the transverse decay rates are \(|w|=e^{-(a+b)}\), \(|p|=e^{-a}\), with \(a,b\asymp\beta\). Let the maximizing core have projected charge \(\alpha_0\), pressure \(P_0\), and entropy \(S_0\). The target is

$$
\alpha=\alpha_0+A_1e_1+A_2e_2,\qquad A_1,A_2>0.
\tag{2}
$$

Fix transverse coefficient integers \(n_3,n_4\) with \(n_j=N^2\alpha_{0,j}+O(1)\). For each scalar choose a binomial filter supported strictly inside the requested charge window:

$$
K_i,M_i\ge0,\quad
\Lambda_i=K_i+\frac{M_i}{2}
=N^2(\alpha_{0,i}+A_i)+O(1),\quad
M_i/N^2\longrightarrow\omega_i>0.
\tag{3}
$$

The \(\omega_i\) are constrained by that window. They are not free large angular-localization parameters. The exact scalar kernel is

$$
\Psi_i(z)=
\zeta_i^{K_i}z^{-K_i}
\left(\frac{1+\zeta_i/z}{2}\right)^{M_i},
\qquad |\zeta_i|=1.
\tag{4}
$$

The normalized coefficient weights have absolute sum one. The transverse Cauchy modulus is exactly

$$
W_{\perp,N}=\exp[(a+b)n_3+a n_4],
\qquad
\mathcal E_N=(N^2-1)P_0+\log W_{\perp,N}.
\tag{5}
$$

In particular, \(\mathcal E_N=N^2S_0+O(1)\) for these transverse charges. Neither factor in (5) is removed from a comparison of continued currents.

## One global transport

For each \(D\le\kappa N\), let \(\mathcal R_{N,D}\) be the physically normalized whole captured correction. Before any angular decomposition it has the representative

$$
\mathcal R_{N,D}
=\left\langle
\frac{B^D-(b+B-p_{\rm g})^D}{D!},\Omega_N
\right\rangle,
\quad
b=C_{-\delta/2},\quad
p_{\rm g}=C_{7\delta/8},\quad
B=C_{9\delta/8}.
\tag{6}
$$

The notation \(p_{\rm g}\) denotes a gauge circle, not the physical nome \(p\). The full source, original-root current, coarea, Fourier marks, and collective insertion belong to \(\Omega_N\).

The three gauge levels have scalar guards \(c\delta\) and total radial span \(13\delta/8\). Consequently the whole correction is single-valued and holomorphic for all scalar phases in the narrow exterior cone. Holding \(w,p\) fixed as in (1) also changes \(q\); require \(\delta<c\beta\), so that both physical nomes retain their original positive decay margins.

The simultaneous scalar-torus homotopy gives

$$
\int_{|t|=|u|=e^{\delta_0}}
\Psi_1(t)\Psi_2(u)\mathcal R_{N,D}
\frac{dt}{2\pi it}\frac{du}{2\pi iu}
=
\int_{|t|=|u|=e^\delta}
\Psi_1(t)\Psi_2(u)\mathcal R_{N,D}
\frac{dt}{2\pi it}\frac{du}{2\pi iu}.
\tag{7}
$$

There is no scalar residue or angular joining term in (7). The transverse extraction is then performed with the unchanged weights in (5). Far-degree decomposition is used only to estimate the outer integral, so no global scalar matching of individual far gradings is assumed.

A fixed radius need not equal \(c\beta\kappa\). One may choose an admissible \(\delta\) first and then choose \(\kappa\) small enough for the local source allowance. Its relevant condition is

$$
C\kappa\left[\beta^{-2}+\log(C/\delta)\right]
<\frac{c}{\beta^2}.
\tag{8}
$$

This follows directly from the complete-current inequality before the convenient radius specialization in the common-radius norm note.

## Local physical action

The exact reference is

$$
\mathcal M_N=\exp[(N^2-1)\mathcal F],\qquad
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau}.
\tag{9}
$$

At fixed \(w,p\), the scalar radial move changes both \(\Delta_i\) and \(\tau\). The physical charge reconstruction gives

$$
\left.\partial_{\delta_i}\mathcal F\right|_{\delta=0}
=q_i+j_2=\alpha_{0,i},
\qquad i=1,2.
\tag{10}
$$

These derivatives are real at the optimizing phase. The strict real phase Hessian, together with the exact rational expression for \(\mathcal F\), yields on a sufficiently small fixed dominant phase box

$$
\sup\Re\mathcal F
\le P_0+(\alpha_{0,1}+\alpha_{0,2})\delta
+C_\beta\delta^2.
\tag{11}
$$

The same inequality holds on its conjugate box. Conjugation uses the original physical density, real root paths, and real-coefficient collective filter. It preserves the full local current, rather than merely the reference action.

The physical source domain covers fixed small real electric-phase neighborhoods. In the light interface one writes \(\Delta_i=d_i+\beta e_i\), where \(d_i\) may vary in a fixed real neighborhood of \(1/3\). The displacement from a light band is a real tangential mass of size \(O(L/\beta)\); its normal center remains bounded by the exact mass-strip identity. Thus the local boxes can be chosen to be the same boxes as in the regular-source phase exclusion. No uncovered annulus between an \(O(\beta)\) electric box and a fixed electric box is introduced.

At the fixed \(\delta\), the completed local far decomposition has zero \(f=0\) coefficient and satisfies

$$
|\mathcal R_{N,D,f}|
\le|\mathcal M_N|e^{-cNf/\beta^2},
\qquad 1\le f\le D\le\kappa N.
\tag{12}
$$

The entire finite central insertion sum is kept. Large common central population does not create additional exceptional coordinates. Summing (12) over \(f\), and then over sparse \(D\), costs at most a polynomial factor times \(e^{-cN/\beta^2}\).

On the exterior scalar circles,

$$
\max|\Psi_i|
=\exp[-\Lambda_i\delta+M_i\log\cosh(\delta/2)]
\le\exp[-\Lambda_i\delta+M_i\delta^2/8].
\tag{13}
$$

Combining (5), (11)--(13) gives, for the union of the two local boxes,

$$
|\mathfrak R_{N,\rm loc}|
\le
\exp\!\left[
\mathcal E_N
-N^2\{A\delta-B_{\beta,\omega}\delta^2\}
+o(N^2)
\right],
\quad A=A_1+A_2.
\tag{14}
$$

Here \(B_{\beta,\omega}\) includes the reference Taylor remainder and both filter quadratic terms. It counts each outward action once. The negative linear-rank current factor is harmless additional suppression; it is not used to replace the quadratic-rank gain.

## Angular complement

On the complement of those same two dominant chemical boxes, the boundary regular-source energy has a gap \(\gamma/\beta^2\). For the actual exterior three-circle current, direct comparison with that boundary source gives the normalized error allowance

$$
\mathfrak L_\beta(\delta)
=C_1\frac{\delta}{\beta}
+C_2\beta
+C_3\beta^2\log(C_4/\delta)
+C_5(1+\Lambda_{\rm cen})\delta.
\tag{15}
$$

The constant \(\Lambda_{\rm cen}\) is the fixed degree coefficient of the original collective central filter. A quadratic radial-span estimate improves its final term when available; the conservative bound (15) suffices.

The terms have distinct origins. Differentiating the physical regular letter with \(q=tuw/p\) varying gives \(\sum_m|\partial_\delta g_m|/m\le C/\beta^3\), hence the first term. The regular Cardy remainder gives the second. The full rational pair kernel on the three guarded circles gives \(CN^2\log(C/\delta)\), hence the third. Gauge radial displacement and the unchanged collective insertion give the last allowance after increasing constants.

All original root restrictions can be retained in this estimate: on the complement only, the actual bounded current is estimated by its modulus. Product-circle coefficients and original normalization add \(O(N\log N)\), uniformly over \(D\le\kappa N\), at fixed \(\beta,\delta\). No vanishing-regulator estimate or quadratic \(\log N\) loss is used.

If

$$
\boxed{\mathfrak L_\beta(\delta)<\gamma/2,}
\tag{16}
$$

then the full angular-complement current is bounded by

$$
\exp\!\left[(N^2-1)P_0-\frac{\gamma N^2}{2\beta^2}
+o(N^2)\right].
\tag{17}
$$

The scalar filters do not worsen this estimate. Their exact exterior maximum also equals

$$
e^{-K_i\delta}
\left(\frac{1+e^{-\delta}}2\right)^{M_i}\le1,
\tag{18}
$$

because the original filter exponents are nonnegative. After transverse extraction, (17) becomes

$$
|\mathfrak R_{N,\rm ext}|
\le
\exp\!\left[
\mathcal E_N-\frac{\gamma N^2}{2\beta^2}+o(N^2)
\right].
\tag{19}
$$

No freely adjustable angular-filter strength is needed for (19).

## Global conclusion and admissible range

Choose a fixed radius satisfying the physical source margin, (16), and

$$
0<\delta<\frac{A}{2B_{\beta,\omega}},
\tag{20}
$$

then choose the sparse fraction as in (8). Equations (7), (14), and (19) prove for the complete sparse root-only captured correction

$$
\boxed{
|\mathfrak R_{N,\le\kappa N}|
\le \exp[\mathcal E_N-c_*N^2+o(N^2)],
\qquad
c_*=\min\left\{\frac{A\delta}{2},
\frac{\gamma}{2\beta^2}\right\}>0.
}
\tag{21}
$$

This is a global filtered estimate, including the original transverse extraction. Every contour is at the same fixed exterior radius before the chemical torus is divided into regions.

The radius conditions are nonvacuous. On a compact high-density face family, use real electric phases and period phases divided by \(\beta\) as normalized phase coordinates \(\eta\). The reference has \(\partial_\delta^2\mathcal F=O(\beta^{-4})\), mixed derivatives \(\partial_\eta\partial_\delta\mathcal F=O(\beta^{-3})\), and a negative phase quadratic bounded above by \(-c\beta^{-2}|\eta|^2\). Completing that quadratic absorbs the mixed radial-phase term with cost \(C\beta^{-4}\delta^2\). Thus the conservative bound is \(B_{\beta,\omega}=O(\beta^{-4})\). For fixed \(A>0\), take, for example,

$$
\delta=c\,\beta^5\min(1,A),
\tag{22}
$$

with fixed small \(c>0\). Condition (20) holds at sufficiently small \(\beta\), and every term in (15) tends to zero. Thus (21) holds for all fixed positive dressings once the temperature is sufficiently small depending on those dressings, and on open neighborhoods of those parameters.

At an already fixed temperature, the logarithmic term in (15) imposes a genuine lower bound on the radius usable by this proof. Together with (20), it leaves an explicit excluded range of very small \(A\). Reducing \(\delta\) indefinitely does not remove that restriction. A scalar-linear rather than quadratic-rank regulator estimate on the actual complement current would be needed to extend this argument uniformly to arbitrarily small positive dressing at that fixed temperature.

For a common scalar root of fixed order \(d\), the proposed leading double-pole signal has retained interaction rank \(N-2d\), and therefore a relative loss \(4dP_0N+O(1)\). The quadratic gap in (21) makes this particular correction negligible relative to such a signal, if that signal and its endpoint amplitude have been established. A mere \(e^{-cN}\) estimate would not justify that comparison without comparing constants.

Finally, \(f\ge1\) does not imply \(f\asymp D\). The argument does not prove an \(e^{-cND}\) tail or control \(D>\kappa N\). The other continued-index families, the complete polar pairing, and noncancellation of its desired signal remain outside (21).
