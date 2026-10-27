# Window upper bound from the complete physical packet

Date: 2026-10-27. Batch 62. The complete signed finite-head estimate gives an explicit upper bound for the original coefficient window:
\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
L_{N,\epsilon}(\alpha)
\le
\eta_*\log(3+\sqrt{10})
+\frac{2\pi}{\sqrt3}\sqrt{\eta_*},
\qquad
\eta_*=\sum_{i=1}^3\alpha_i+\alpha_4
-\max_{1\le i\le3}\alpha_i\ge0.
}
\tag{1}
\]
This is an upper bound for the absolute values of already signed original index coefficients. It does not require a scalar-capture theorem. At the established dressed benchmark the constant is too large to separate the proposed entropy.

The substantive source input is the new [complete pinched-packet estimate](scalar-full-source-pinched-coefficient-bound-62.md). The [batch 61 transfer](scalar-dense-assembly-finite-head-transfer-61.md) supplies the exact continuation of all signed scalar-string compositions. This note keeps the normalization and the passage to the specified window explicit.

## Complete source estimate

Keep the original physical source
\[
\begin{gathered}
q=xuv/p,\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},\qquad
g=(1-x)h,\\
H(x^d u^b v^c p^e)=b+c+e,\qquad
\mathscr P_N=\left[\prod_{j=2}^N(1-x^j)\right]\mathcal I_{SU(N)} .
\end{gathered}
\tag{2}
\]
The grading \(H\) is an auxiliary decomposition of the original coefficient array. The variables in (2) are not replaced by a different physical charge basis.

Let \(\mathcal O_{h,K}\) be the exact signed operator from batch 61:
\[
\mathcal O_{h,K}
=\left[
\operatorname{PE}[-(1-x)h]\,
\sum_{D(\nu)\le K}
\frac{\prod_m h_m^{\nu_m}}
{\prod_m m^{\nu_m}\nu_m!}\,
C_\nu^{[K]}
\right]_{H\le K},
\qquad D(\nu)=\sum_m m\nu_m.
\tag{3}
\]
The commutators \(C_\nu\) are formed with the infinite unilateral shift before compression to the first \(K\) levels. Every original source term, descendant, sign, and SU subtraction occurs in (3).

Let \(\mathfrak D_K\) denote diagonal pinching in the occupation basis of that head. Since the canonical trace depends only on diagonal entries,
\[
[\mathscr P_N]_{H\le K}
=\Phi_{N,K}(\mathcal O_{h,K};x)
=\Phi_{N,K}(\mathfrak D_K\mathcal O_{h,K};x).
\tag{4}
\]
Thus pinching does not alter a single physical coefficient. It is useful because off-diagonal entries of the common-head representative can grow even at a fixed small source degree, while they make no contribution to (4).

For an operator series, use the original coefficient norm
\[
\|\mathcal O\|^{\mathrm{op}}_{R;\le K}
=\sum_{\substack{d,b,c,e\\0\le b+c+e\le K}}
R^d\left\|[x^d u^b v^c p^e]\mathcal O\right\|_{\mathrm{op}},
\tag{5}
\]
on particle sectors at most \(N\). Equal monomials are grouped after imposing \(q=xuv/p\). On a pinched operator the operator norm is the maximum absolute diagonal entry.

Put
\[
r_*=\sqrt{10}-3,\qquad
c_*=\frac{2\pi}{\sqrt3},\qquad
\overline h(t)=\frac{4t+2t^2}{(1-t)^2},
\qquad \overline h(r_*)=1 .
\tag{6}
\]
The companion theorem proves, for \(K\ge1\) and \(R\ge1\),
\[
\boxed{
\|\mathfrak D_K\mathcal O_{h,K}\|^{\mathrm{op}}_{R;\le K}
\le
e C_*(K+1)
\left(\frac{R^2}{r_*}\right)^K
\exp\!\left[
c_*\min\{N,\lfloor K/2\rfloor\}\sqrt K
\right],
}
\tag{7}
\]
where the finite universal constant can be taken as
\[
C_*=
\exp\!\left[2\sum_{m\ge1}
\frac{\overline h(r_*^m)}m\right]
\prod_{m\ge2}
\frac1{1-\overline h(r_*^m)}.
\tag{8}
\]
The product begins at \(m=2\); its denominators are strictly positive, and both tails converge geometrically. The \(m=1\) factor is handled by the explicit \(K+1\) in (7).

The estimate is coefficientwise in the original scalar and transverse variables. It is not restricted to a positive real scalar evaluation. In particular, it retains the phase information needed to apply the original scalar coefficient norm.

## Scalar transfer and complete assembly

The finite-head polynomial trace obeys
\[
\|\Phi_{N,K}(O;\cdot)\|_R
\le R^{NK}(2K+1)^N\|O\|_{\mathrm{op}}.
\tag{9}
\]
It was derived on the original interior scalar domain and continued coefficientwise as a polynomial. Therefore (4) includes the entire prescribed signed composition sum, including dense short strings.

Combining (7) and (9), define
\[
\|\mathscr P_N\|_{R;\le K}
=\sum_{\substack{d,b,c,e\\0\le b+c+e\le K}}
|[x^d u^b v^c p^e]\mathscr P_N|R^d.
\]
Then
\[
\boxed{
\begin{aligned}
\|\mathscr P_N\|_{R;\le K}
\le{}&e C_*(K+1)\,
r_*^{-K}R^{(N+2)K}(2K+1)^N\\
&\times\exp\!\left[
c_*\min\{N,\lfloor K/2\rfloor\}\sqrt K
\right].
\end{aligned}
}
\tag{10}
\]
There is no source-vacuum denominator in this estimate.

At the original exterior scale \(R_N=e^{\kappa/N^2}\), (10) gives
\[
\begin{aligned}
\log\|\mathscr P_N\|_{R_N;\le K}
\le{}&
K\log(3+\sqrt{10})+c_*N\sqrt K\\
&+N\log(2K+1)
+\frac{\kappa(N+2)K}{N^2}
+\log[eC_*(K+1)].
\end{aligned}
\tag{11}
\]
For \(K/N^2\to\eta\), the last three terms are \(o(N^2)\). Consequently
\[
\boxed{
\limsup_{N\to\infty}
\frac1{N^2}\log\|\mathscr P_N\|_{R_N;\le K}
\le
\eta\log(3+\sqrt{10})+c_*\sqrt\eta .
}
\tag{12}
\]
The coefficient norm makes this bound uniform in scalar phase, including the prescribed fifth-root regulator.

## Returning to the original index window

The half-BPS scalar denominator is
\[
\mathcal I_{SU(N)}
=\mathscr P_N
\prod_{j=2}^N(1-x^j)^{-1},
\qquad
\prod_{j=2}^N(1-x^j)^{-1}
=\sum_{r\ge0}b_N(r)x^r,
\qquad b_N(r)\ge0.
\tag{13}
\]
The numerator has nonnegative scalar powers at each fixed transverse coefficient, by the finite-head polynomial formula and the nonnegative intrinsic scalar powers in (3).

For a scalar window with upper endpoint \(M\ge0\), only \(0\le r\le M\) from (13) can contribute. Its cumulative coefficient cost is subquadratic when \(M=O(N^2)\). Indeed, for \(s=e^{-a}\in(0,1)\),
\[
\sum_{r=0}^M b_N(r)
\le s^{-M}\prod_{j\ge1}(1-s^j)^{-1}
\le\exp\!\left[aM+\frac{\pi^2}{6a}\right].
\tag{14}
\]
The last inequality follows by expanding the logarithm and using
\((e^{am}-1)^{-1}\le(am)^{-1}\). Optimizing \(a\) gives
\[
\sum_{r=0}^M b_N(r)
\le \exp\!\left[\pi\sqrt{2M/3}\right],
\qquad M\ge1.
\tag{15}
\]
For \(M=0\), the sum is one.

For the specified window around \(\alpha\), take
\[
K_N=\left\lceil(\eta+3\epsilon)N^2\right\rceil,\qquad
M_N=\max\!\left\{0,
\left\lceil(\alpha_1+\epsilon)N^2\right\rceil\right\}.
\tag{16}
\]
Here \(\eta=\alpha_2+\alpha_3+\alpha_4\) for the present choice of the first electric scalar.
If the scalar interval lies entirely below zero, the window is empty. Otherwise convolution, followed by the triangle inequality for already grouped coefficients, gives
\[
\boxed{
\sum_{a\in W_{N,\epsilon}(\alpha)}|c_N(a)|
\le
\left(\sum_{r=0}^{M_N}b_N(r)\right)
\|\mathscr P_N\|_{R_N;\le K_N}.
}
\tag{17}
\]
The source window is a subset of the prefix in (17); no coefficient outside the original four-charge lattice has been introduced.

Apply (11) and (15), first let \(N\to\infty\), and then let \(\epsilon\downarrow0\). Continuity of the right side at \(\eta=0\) proves the upper bound for this scalar choice. If \(\eta<0\), the window is eventually outside the support \(H\ge0\), so its rate is zero.

This argument needs an upper bound on all scalar coefficients of the numerator and only a finite scalar-denominator convolution. It does not require proving that a large coefficient occurs within a quadratic scalar interval.

## Electric permutation

The exact physical index is symmetric in its three electric fugacities. Applying the same normalization and argument to each possible scalar choice gives three upper bounds, with
\[
\eta_i=\sum_{j\ne i}\alpha_j+\alpha_4,\qquad
\eta_*=\min_i\eta_i
=\sum_{i=1}^3\alpha_i+\alpha_4-\max_i\alpha_i.
\tag{18}
\]
The function \(F(t)=t\log(3+\sqrt{10})+(2\pi/\sqrt3)\sqrt t\) is increasing for \(t\ge0\). Taking the smallest of the three upper bounds proves (1). A negative \(\eta_*\) puts the window outside one of the exact support inequalities and gives rate zero.

Exchanging the two spin fugacities acts on the quotient charges as \((\alpha_1,\alpha_2,\alpha_3,\alpha_4)\mapsto(\alpha_1+\alpha_4,\alpha_2+\alpha_4,\alpha_3+\alpha_4,-\alpha_4)\). It leaves each \(\eta_i\) unchanged, so it gives the same bound.

## Benchmark and remaining scope

At \(\alpha=(5,3,3,0)\), (1) becomes
\[
\lim_{\epsilon\downarrow0}\limsup_N L_{N,\epsilon}(\alpha)
\le
6\log(3+\sqrt{10})+2\pi\sqrt2.
\tag{19}
\]
The existing [plateau calculation](plateau-potential.md) gives the proposed dressed value \(\pi\sqrt{15}/2\) at this benchmark. The bound (19) is larger, so it neither establishes the predicted rate nor separates it.

The new estimate controls the complete mixed physical source at growing degree and every signed composition. Its cost is an explicit finite quadratic constant.

The companion note also proves that, with the full original source prefix \(H=O(N^2)\) retained, the part of (3) with auxiliary commutator degree \(D(\nu)=o(N^2)\) has subquadratic norm. Thus a positive quadratic contribution must involve quadratic auxiliary boundary degree. This is an internal decomposition of the same physical series, not a replacement charge or a sparse-center restriction.

A matching lower bound, a sharper constant at quadratic boundary degree, and the independent scalar-capture problem remain open.
