# Physical outward reference action

Date: 2026-10-22. The exact modular reference has the linear outward charge required by the two scalar coefficient filters. In the original physical coordinate chart, this charge is \((q_1+j_2,q_2+j_2)\). In the chart holding both nomes fixed, it is \((q_1-q_3,q_2-q_3)\), and the transformed coefficient weight supplies the difference. Both charts give a strict quadratic-rank filter gain for a target with two positive scalar dressings, after choosing the outward displacement sufficiently small. This calculation concerns the reference and its coefficient weight; the norm and contour transport of the complete normalized current remain separate inputs.

The saddle and charge conventions are those of [geometry with two scalar decays zero](double-scalar-geometry.md), equations (16)--(18) and (29). The exact modular normalization is [physical sparse light interface](squashed-light-interface.md), equations (18), (24)--(25), and (30)--(32). The scalar filter is [scalar filter contour bound](scalar-filter-contour.md), equations (1)--(4). The derivation below awaits independent review.

## Exact physical reference

Let \(a,b>0\), \(ab<\pi^2\), and let \((q_1,q_2,q_3,j_1,j_2)\) be the unique maximizing core on the two-zero face. Write
\[
\begin{gathered}
\alpha_0=(q_1+j_2,q_2+j_2,q_3+j_2,j_1-j_2),\qquad
P_0=P(a,b),\\
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau},\qquad
\Delta_1+\Delta_2+\Delta_3-\sigma-\tau=1,\\
\mathcal M_N=\exp[(N^2-1)\mathcal F].
\end{gathered}
\tag{1}
\]
At the selected saddle, \(\Delta_1=\Delta_2=d\) are real, \(\operatorname{Im}\sigma=a/(2\pi)\), \(\operatorname{Im}\tau=b/(2\pi)\), and \(\operatorname{Im}\Delta_3=(a+b)/(2\pi)\). The exact reconstruction identities are
\[
\mathcal F_0=-2\pi iT_c,\qquad
-\frac{T_c}{\Delta_i}=q_i-i\kappa,\qquad
\frac{T_c}{\sigma}=j_1+i\kappa,\qquad
\frac{T_c}{\tau}=j_2+i\kappa,\qquad
\operatorname{Re}\mathcal F_0=P_0.
\tag{2}
\]

The scalar in (1) is the full reference used by the physical compact theorem, rather than a truncation at the leading small-temperature order. In particular, its exact central pair polynomial is
\[
K_{\rm pair}\,e^{\pi i z^2/(\sigma\tau)},\qquad
K_{\rm pair}
=\exp\!\left[2\mathcal F+\frac{\pi i}{6}(b_{\rm sq}^2+b_{\rm sq}^{-2}+3)\right],
\quad b_{\rm sq}^2=\sigma/\tau.
\tag{3}
\]
The Cartan factor, scale and coarea conversion, and pure \(SU(N)\) Gaussian framing give precisely \(\mathcal M_N\), as in light-interface (32). The remaining diagonal source scalar, external pair replacement, heavy branch scalar, and affine trace are still in the normalized physical current. None is discarded in passing to (1).

## Original coefficient chart

Use the original independent multiplicative variables
\[
(t,u,w,p)=(e^{2\pi i\Delta_1},e^{2\pi i\Delta_2},e^{2\pi i\Delta_3},e^{2\pi i\sigma}),
\qquad q=\frac{tuw}{p}=e^{2\pi i\tau}.
\tag{4}
\]
Here the letter \(q\) without a subscript denotes the second nome. Fix \(w,p\) at their saddle values and put
\[
t=t_0e^{\delta_1},\quad u=u_0e^{\delta_2},\qquad
\delta_i\ge0.
\]
Then the additive shifts are exactly
\[
\Delta_1\mapsto\Delta_1-\frac{i\delta_1}{2\pi},\quad
\Delta_2\mapsto\Delta_2-\frac{i\delta_2}{2\pi},\quad
\tau\mapsto\tau-\frac{i(\delta_1+\delta_2)}{2\pi},
\tag{5}
\]
with \(\Delta_3,\sigma\) fixed. Thus
\[
\mathcal F(\delta_1,\delta_2)
=\mathcal F_0
\frac{\left(1-\frac{i\delta_1}{2\pi\Delta_1}\right)
\left(1-\frac{i\delta_2}{2\pi\Delta_2}\right)}
{1-\frac{i(\delta_1+\delta_2)}{2\pi\tau}}.
\tag{6}
\]
For example, \(\delta_1+\delta_2<b/2\) keeps the second nome strictly inside its original convergence disk. The reference is holomorphic on a fixed smaller neighborhood of this path.

The physical chain rule and (2) give
\[
\begin{aligned}
\partial_{\log t}\mathcal F
&=\frac{\partial_{\Delta_1}\mathcal F+\partial_\tau\mathcal F}{2\pi i}
=-\frac{T_c}{\Delta_1}+\frac{T_c}{\tau}
=q_1+j_2=\alpha_{0,1},\\
\partial_{\log u}\mathcal F&=\alpha_{0,2},\qquad
\partial_{\log w}\mathcal F=\alpha_{0,3},\qquad
\partial_{\log p}\mathcal F=\alpha_{0,4}.
\end{aligned}
\tag{7}
\]
These equalities are evaluated at the selected saddle. In particular, every logarithmic derivative is real. At fixed temperature and fixed saddle,
\[
\boxed{
\log|\mathcal M_N(\delta_1,\delta_2)|
=(N^2-1)\left[P_0+\alpha_{0,1}\delta_1+\alpha_{0,2}\delta_2
+O_\beta\bigl((\delta_1+\delta_2)^2\bigr)\right].
}
\tag{8}
\]
The constant in this Taylor remainder is finite at the fixed temperature. No estimate uniform as \(\beta\to0\) is needed when the displacement is chosen afterward.

For a common displacement \(\delta_1=\delta_2=\delta\), the linear charge is \(\alpha_{0,1}+\alpha_{0,2}\). On the diagonal family of geometry (21)--(22), it is exactly \(2(B+C)\), with \(B=q_3+j\) and \(C=q_1-q_3\).

## Selected phase patch

Consider the diagonal saddle, or a face neighborhood where the full real phase Hessian is strictly negative, as proved in geometry (25)--(28). Let \(\theta\in\mathbb R^4\) be the phases of \((t,u,w,p)\) relative to this saddle. The real linear coordinate change from \((\Delta_1,\Delta_2,\sigma,\tau)\) to this chart preserves negative definiteness. Equation (7) makes the first phase variation purely imaginary.

After fixing a sufficiently small phase patch and then a small radial neighborhood, Taylor's theorem therefore gives constants \(c_\beta,C_\beta>0\) such that
\[
\operatorname{Re}\mathcal F(\delta+i\theta)
\le P_0+\alpha_{0,1}\delta_1+\alpha_{0,2}\delta_2
+C_\beta|\delta|^2-c_\beta|\theta|^2,
\qquad \delta=(\delta_1,\delta_2,0,0).
\tag{9}
\]
Indeed, the mixed radial-phase term is at most \(C_\beta|\delta||\theta|\), and half of the strict negative phase quadratic absorbs it. Thus (8), as an upper bound with the same linear charge, is uniform on the selected phase patch. This step asserts no dominance over the rest of the phase torus.

## Transverse coefficient weight

Let the fixed transverse exponents be \(n_{3,N},n_{4,N}\). Their Cauchy modulus at the selected transverse radii is
\[
|w|^{-n_{3,N}}|p|^{-n_{4,N}}
=\exp[(a+b)n_{3,N}+a n_{4,N}].
\]
Consequently the reference exponent for the fixed-transverse coefficient is
\[
\boxed{
\mathcal E_N=(N^2-1)P_0+(a+b)n_{3,N}+a n_{4,N}.
}
\tag{10}
\]
The unweighted \(\mathcal M_N\) in (8) and the weighted reference in (10) must be distinguished. If \(n_{3,N}=N^2\alpha_{0,3}+O(1)\) and \(n_{4,N}=N^2\alpha_{0,4}+O(1)\), then
\[
\mathcal E_N=N^2S_0+O_\beta(1),\qquad
S_0=P_0+(a+b)\alpha_{0,3}+a\alpha_{0,4}.
\tag{11}
\]
For a transverse window of width \(\varepsilon N^2\), the corresponding error is \(O_\beta(\varepsilon N^2)\); it is not an \(o(N^2)\) error unless the window is subsequently shrunk. One may instead select rounded transverse exponents inside the prescribed window.

## Fixed-nome chart

Holding \(p,q\) fixed changes \(\Delta_3\) instead of \(\tau\). The outward shifts are
\[
\Delta_1\mapsto\Delta_1-\frac{i\delta_1}{2\pi},\quad
\Delta_2\mapsto\Delta_2-\frac{i\delta_2}{2\pi},\quad
\Delta_3\mapsto\Delta_3+\frac{i(\delta_1+\delta_2)}{2\pi}.
\tag{12}
\]
Hence the exact derivative is
\[
\left.\partial_{\log t}\mathcal F\right|_{p,q}
=-\frac{T_c}{\Delta_1}+\frac{T_c}{\Delta_3}
=q_1-q_3=\alpha_{0,1}-\alpha_{0,3},
\tag{13}
\]
and similarly for \(u\). The coefficient monomial transforms simultaneously:
\[
t^{-n_1}u^{-n_2}w^{-n_3}p^{-n_4}
=t^{-(n_1-n_3)}u^{-(n_2-n_3)}p^{-(n_3+n_4)}q^{-n_3}.
\tag{14}
\]
The logarithmic four-form has Jacobian of absolute value one; ordering the last coordinates as \((q,p)\) preserves its orientation. Thus the effective scalar exponents are \(n_1-n_3,n_2-n_3\). At \(\delta=0\), the transverse modulus on the right of (14) is still the factor in (10).

Equivalently, retaining the original scalar exponents while using \(w=pq/(tu)\) makes its transverse weight contribute \(n_{3,N}(\delta_1+\delta_2)\). Combining this with (13) restores the linear charge \(\alpha_{0,i}\), up to the explicitly retained rounding error \(n_{3,N}-N^2\alpha_{0,3}\). On the diagonal this is the missing \(B\) per scalar. The two charts are exact coordinate descriptions of the coefficient form. A deformation between continued integration cycles still requires the completed-current transport theorem; the coordinate change alone does not supply it.

## Scalar filter gain

Let the target be \(\alpha=\alpha_0+A_1e_1+A_2e_2\), with \(A_1,A_2>0\). Choose compact binomial coefficient filters whose supports lie in the prescribed scalar windows, with centers
\[
\Lambda_{i,N}=K_{i,N}+\frac{m_{i,N}}2
=N^2(\alpha_{0,i}+A_i)+\eta_{i,N},\qquad
m_{i,N}\le\omega_{i,+}N^2.
\tag{15}
\]
Rounding gives \(\eta_{i,N}=O(1)\). If a wider choice is used, retain its actual error below. Let \(\zeta=t_0=u_0\). The scalar kernel, with logarithmic contour measure, has exact radial maximum
\[
\left|\zeta^{K_i}t_i^{-K_i}
\left(\frac{1+\zeta/t_i}{2}\right)^{m_i}\right|
\le\exp\left[-\Lambda_{i,N}\delta_i+m_{i,N}\log\cosh(\delta_i/2)\right]
\le\exp\left[-\Lambda_{i,N}\delta_i+\frac{m_{i,N}}8\delta_i^2\right].
\tag{16}
\]
Multiplying the two kernels, the reference, and the transverse weight, (9)--(10) give the selected-patch bound
\[
\boxed{
\begin{aligned}
\log|\text{weighted reference}\times\text{scalar kernels}|
\le{}&\mathcal E_N-N^2(A_1\delta_1+A_2\delta_2)
+C_{\beta,\omega}N^2|\delta|^2\\
&+\sum_{i=1}^2|\alpha_{0,i}+\eta_{i,N}|\delta_i
-c_\beta(N^2-1)|\theta|^2.
\end{aligned}
}
\tag{17}
\]
In the fixed-nome chart, the centers in (15) become \(\Lambda_{i,N}-n_{3,N}\), and (13)--(14) give the same gain when the transverse exponents are rounded as in (11). A transverse window introduces its explicit \(O(\varepsilon N^2\delta)\) error.

For common \(\delta_i=\delta_*\), first fix the target and scalar window, then take \(\delta_*>0\) small enough that the reference branch is valid and
\[
2C_{\beta,\omega}\delta_*\le\frac{A_1+A_2}{2}.
\tag{18}
\]
With rounding errors, (17) is at most
\[
\mathcal E_N-\frac{A_1+A_2}{2}\delta_*N^2+O_\beta(1).
\tag{19}
\]
A displacement prescribed in the form \(\delta_*=c\beta\kappa\) can satisfy (18) by choosing the sparsity parameter or its fixed prefactor after the window. A fixed displacement chosen independently of the positive dressing amounts is not justified by this argument. If only \(|\eta_{i,N}|\le\varepsilon_iN^2+O(1)\) is known, replace \(A_i\) by \(A_i-\varepsilon_i\) before this choice.

## Full physical source

Equations (8)--(19) concern the exact reference factor and extraction weight. The normalized completed current still contains the original source \(F_N=e^{R_N}B_N\), all original physical slots, the original marked trace, and the scalar and modular terms specified after (3). The large common central population is retained in its signed core. The source at rank \(N-O(K)\) is not substituted for the original rank-\(N\) source.

For the central collective insertion, the statistic is still
\[
Q_N=1-\frac{p_1(z)p_{-1}(z)}{N^2},
\tag{20}
\]
including every exceptional physical slot. When the collective plateau hypotheses hold, [collective filter on a signed compact core](double-scalar-collective-core-filter.md), equations (8) and (13), bound removal of its central binomial filter by \(144M_{\rm core}e^{-c_0L/2}\) at degree \(L\). This uses the signed one-body theorem and retains the original quadratic source and affine trace; a polynomial coefficient norm of that filter is unnecessary.

The physical source and raw-current estimates must be applied to that exact normalized current. If those estimates give a factor \(e^{g_N}\), it adds \(g_N\) to (17), and it must be compared with the gain in (19). In particular, a genuine \(o(N^2)\) allowance, a rank-linear allowance, or a separately retained negative far action fits this comparison. The reference calculation itself does not prove that allowance, close an angular homotopy, or establish the asymptotic logarithm of the full continued index.
