# Uniform connector norm and a steeper physical cycle

Date: 2026-10-22. The complete binary source norms in [common-dilation pairing](finite-beta-core-box-connector-dilation.md) admit a bound uniform over every steepness \(C\ge C_0N^4\). With \(K=N-1\), the bound is

$$
\boxed{
M_{0,j}+M_{1,j}
\le |\mathcal W_K(\mathbf w)|\exp[O(K\log K)]
}
\tag{1}
$$

throughout every folded box of width \(N^{-5}\). The exact hole factors remain in this statement. Consequently an allowed choice

$$
C_N=\exp\!\left[K\log^2(K+1)\right]
\tag{2}
$$

makes the paired old connector negligible relative to the known signed binary strip. This is a different restricted physical representative from the earlier choice \(C=C_0N^4\); no such suppression is proved here for that earlier choice.

The scalar-fusion radial face \(E\) in [physical source cancellation](finite-beta-physical-scalar-source-cancellation.md) is independent of \(C\). It is retained and is treated by [the fusion boundary layer](finite-beta-binary-fusion-boundary-layer.md). Enlarging \(C\) alone does not complete the physical current. The new deductions below await independent review.

## An allowed parameter

The shortest-path cycle of [the physical strip construction](finite-beta-triangular-lift-cycle.md) requires only a lower bound on \(C\). Its pole-avoidance proof uses the edge inequalities exactly at a pole phase and is valid for every finite \(C\) above that bound. The product strip remains unchanged for every such \(C\). There is no upper bound \(C=O(N^4)\) in that construction.

For the present one-outlier boxes, taking \(C\ge C_0N^4\) preserves the isolated-contact classification. Core angles remain separated modulo \(\gamma\) by \(c/K\); increasing \(C\) only narrows the relevant outlier bands. Their activation margins are \(c/K\), whereas the regulator is \(O(N^{-2})\) and the box width is \(O(N^{-5})\).

The global rough Jacobian estimate for the whole \(N\)-dimensional cycle is no longer subquadratic after (2). It is not used here. The argument concerns the exact paired two-coordinate connector, whose factor \(C^{-1}\) and full box width are already proved in the common-dilation identity. Every finite cycle in (2) is legal, independently of that rough global estimate.

## Exact hole control

Write \(q_j=s_j+d_j\), \(s_j=(j+1/2)/K\), \(|d_j|\le cN^{-5}\), and \(w_j=p^{q_j}\). For a contacted label \(j\), put \(S=\{0,\ldots,K-1\}\setminus\{j\}\). Keep

$$
A_k^S=\prod_{\ell\in S,\ \ell\ne k}R(w_k/w_\ell),
\qquad
A_k^{\rm core}=\prod_{\ell\ne k}R(w_k/w_\ell).
\tag{3}
$$

The identity used for the estimate is

$$
\boxed{A_k^S=A_k^{\rm core}R(w_j/w_k).}
\tag{4}
$$

It holds throughout the boxes. The core Bethe factor has a logarithm near one with

$$
\log A_k^{\rm core}=O(KN^{-5}).
\tag{5}
$$

Indeed, its value is one at the midpoint grid, while \(R(p^x)\) and its logarithmic derivative are uniformly bounded and nonzero on a fixed neighborhood of real \(x\in[-1,1]\). Therefore

$$
|A_k^S|+|(A_k^S)^{-1}|\le c_1
\tag{6}
$$

uniformly in all labels and all box coordinates. Equation (4) is used only to prove this bound; the source and its contacted-coordinate differentiation continue to use (3). In particular, the midpoint replacement \(A_k^S=R(w_j/w_k)\) is never differentiated.

## Uniform radial domain

Use the variables of the common-dilation formula: \(u=C(x-y+\phi)\), radial displacement \(0\le s\le d_C(x,u)\), and \(x\) in the full contacted box. The functions \(A(x)\), \(u_\pm\), and \(d_C\) remain bounded by fixed constants for all \(C\ge C_0N^4\). Moreover

$$
y=x+\phi-u/C.
\tag{7}
$$

The union of these radial domains, including its \(C\to\infty\) limit, lies in a fixed compact range of logarithmic moduli. For every spectator \(k\ne j\), its angular distance from every relevant divisor phase is at least

$$
c_2/K-O(C^{-1})-O(N^{-5})\ge c_3/K.
\tag{8}
$$

This includes the interactions of the moving core with the spectators: the radial displacement does not change that core angle. All physical gamma and theta divisor phases in the compact ratio range are integer multiples of \(\gamma\), so (8) applies to the finite list of nearby divisors.

The contacted pair is different. In a scalar band its one simple pole is removed by \(1-tz/z_o\). In a \(v\) band the whole radial interval stays a fixed distance from the corresponding pole. The isolated-contact calculation excludes every other divisor of that pair on these compact intervals. The common dilation \(\mathcal D=D_z+D_o\) annihilates both \(W(z/z_o)\) and \(1-tz/z_o\). Thus differentiation creates no extra order at the selected scalar pole.

After its finitely many nearby factors are removed, the full equal-nome gamma product and each fixed derivative converge normally on these compact ranges. The maximal nearby pole order is fixed, independent of \(N,C\). Equations (8) and the selected-pole removal consequently give polynomial bounds in \(K\) for each pair factor and its first common-dilation derivative, uniformly in \(C\ge C_0N^4\).

## Complete-source estimate

The spectator sum can be written without apparent multiplier poles:

$$
\begin{aligned}
\Phi_j(z,z_o)
=\mathcal W_S W(z/z_o)
\prod_{k\in S}\bigg[&W(z/w_k)W(z_o/w_k)\\
&+(A_k^S)^{-1}W(pz/w_k)W(pz_o/w_k)\bigg].
\end{aligned}
\tag{9}
$$

This is the exact binary sum, by \(W(px)=R(x)W(x)\). It is not an absolute sum over \(2^{K-1}\) separate sheets. The shifted arguments in (9) still lie in a fixed compact ratio range and obey the spectator separation (8).

The core denominator needed for comparison is exact:

$$
\frac{\mathcal W_S}{\mathcal W_K}
=\prod_{k\ne j}W(w_j/w_k)^{-1}.
\tag{10}
$$

The affine pair formula on the real strip gives

$$
|W(p^x)|\ge c_4\operatorname{dist}(x,\mathbb Z)^2,
\qquad -1\le x\le1,
\tag{11}
$$

uniformly at the actual regulator. The folded grid clearance therefore bounds each factor in (10) by a fixed power of \(K\). All remaining factors and their first derivatives in (9) have the same type of bound by (6)–(8). There are \(K-1\) factors, and differentiation adds only a sum of \(O(K)\) products.

With exactly the pole-cleared definitions of \(M_{0,j},M_{1,j}\) in the common-dilation note, these observations prove (1). The argument allows the exponent constant in \(O(K\log K)\) to be enlarged; it does not claim that this loss is harmless on an order-\(K\) signed scale.

## Paired box face

The exact paired-face estimate now gives, after every spectator box is integrated,

$$
\left|\int_{\partial\mathcal Q}\mathfrak b_C\right|
\le
\operatorname{Vol}(\mathcal Q)
\left|\frac{b+i}{2\pi}\right|^K
|\mathcal W_K(\widetilde{\mathbf w})|
\frac{1+\log C}{C}\,
\exp[O(K\log K)].
\tag{12}
$$

The sum over contacted labels is absorbed by the final factor. Core-source stability on the boxes gives

$$
\mathcal W_K(\mathbf w)
=\mathcal W_K(\widetilde{\mathbf w})
[1+O(K^3N^{-5})],
\tag{13}
$$

so the same normalization appears in the signed strip formula. The fugacity and Weyl factors may be restored on both sides without changing the comparison.

The known signed strip has this common core and volume factor times a nonzero quantity of size \(|\mathcal A_N|^K K^{-1/2}\), with \(\mathcal A_N\) tending to a finite nonzero limit. Hence (2) and (12) imply

$$
\boxed{
\frac{\left|\int_{\partial\mathcal Q}\mathfrak b_{C_N}\right|}
{\left|I_{\rm bin,strip}\right|}
\le
\exp\!\left[-K\log^2(K+1)+O(K\log K)\right].
}
\tag{14}
$$

This uses the signed nonzero strip theorem as the denominator; no pointwise source value is substituted for it.

At each fixed \(N\), (12) also proves that the paired old connector tends to zero as \(C\to\infty\). The limiting restricted physical current is therefore the naive full period plus its two physical fusion terms. This limit is a statement about the integrated current. It does not assert a pole-free pointwise limiting graph.

## The independent fused face

After the scalar source residues are canceled in the exact completed period, the remaining boundary is \(\partial(\mathfrak b_C-\mathfrak e)\). Its left fused primitive is

$$
E_j(x)=\frac{r_\delta}{2\pi i}
\int_{z_D(x+2\gamma)}^{t e^{(b+i)x}}
\Psi_j(z)\,d\log z.
\tag{15}
$$

It has no \(C\)-dependence and obeys

$$
E_j'(x)=\frac{r_\delta}{2\pi i}
\left[(b+i)\Psi_j(t e^{(b+i)x})
-(a+i)\Psi_j(z_D(x+2\gamma))\right].
\tag{16}
$$

Thus (14) removes only \(\mathfrak b_C\). The nontrivial fused face in (16) requires its actual source comparison; an \(e^{O(K\log K)}\) bound without \(C^{-1}\) would not suffice. That comparison is supplied by the separate full-label and microscopic analysis in the fusion boundary-layer note.
