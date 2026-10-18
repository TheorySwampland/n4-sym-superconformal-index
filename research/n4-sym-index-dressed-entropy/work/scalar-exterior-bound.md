# Scalar exterior bound

Date: 2026-10-18. The covariant description gives a normally convergent scalar-normalized numerator on an exterior disk of width proportional to \(N^{-1}\), with an explicit \(e^{O(N^2)}\) coefficient bound. Its radius is exact in the joint coefficient norm used here. At scalar charge \(O(N^2)\), this extension does not produce a strict entropy gap for the signed transport defect.

## Coefficient norm

Write \(t=x_1\), \(z=x_2\), \(w=x_3\), \(p=y\), and \(q=tzw/p\). Let

\[
P_N^U=\prod_{j=1}^N(1-t^j)I_{U(N)},
\qquad
P_N^{SU}=\prod_{j=2}^N(1-t^j)I_{SU(N)}.
\]

The coefficientwise polynomial numerator and its covariant construction are established in [scalar-module.md](scalar-module.md); they are inputs here. For either group write

\[
P_N=\sum_{k,\beta}a_N(k,\beta)t^kz^{\beta_2}w^{\beta_3}p^{\beta_4},
\qquad H(\beta)=\beta_2+\beta_3+\beta_4.
\]

The scalar degree is nonnegative, \(H\geq0\), and there are finitely many allowed transverse labels at each \(H\). In particular, the negative powers of \(p\) do not obstruct the norm

\[
\|P_N\|_{R,\rho}
=\sum_{k,\beta}|a_N(k,\beta)|R^k\rho^{H(\beta)},
\qquad R\geq1,\quad0<\rho<1.
\tag{1}
\]

All contributions to the same exact coefficient are combined before its absolute value is taken. Put \(d_N=N^2\) for \(U(N)\) and \(d_N=N^2-1\) for \(SU(N)\).

Define

\[
\mathcal G(s)=\sum_{m\geq1}
\frac{8s^m+4s^{2m}}{m(1-s^m)^2},\qquad0<s<1.
\tag{2}
\]

Then the full numerator satisfies

\[
\boxed{
\|P_N\|_{R,\rho}
\leq\exp\!\left[d_N\mathcal G(\rho R^{N+1})\right]
\quad\text{if }\rho R^{N+1}<1.
}
\tag{3}
\]

This is a bound on the complete transverse series, rather than polynomiality at one fixed transverse label.

## Covariant majorant

Use the exact residual alphabet

\[
f=t+(1-t)\widetilde g,
\qquad
\widetilde g=
\frac{z+w-zw-p-q+pq}{(1-p)(1-q)}.
\tag{4}
\]

Retain the positive and negative species in this expression separately. A Fock term with \(m\) residual letters and transverse degree \(H\) has intrinsic scalar degree \(s\leq H+m\), with \(m\leq H\). For every representation \(V\) in that term, its nonnegative harmonic numerator \(B_V\) obeys

\[
\deg B_V\leq(N-1)m,
\qquad B_V(1)=\dim V^T\leq\dim V.
\tag{5}
\]

Thus the sum of the absolute numerator coefficients at \(R=1\) is bounded by the dimension of a positive auxiliary Fock space. Replace each exterior factor by the bosonic factor with the same underlying vector-space dimension. This increases its dimension coefficient by coefficient. Summing all adjoint components gives \(d_N\) copies of each residual species. At transverse radius \(\rho\), the unsigned species sum in (4) is

\[
2\frac{4\rho+2\rho^2}{(1-\rho)^2}.
\]

The logarithm of its bosonic partition product is \(d_N\mathcal G(\rho)\). This proves

\[
\sum_{k,\beta}|a_N(k,\beta)|\rho^{H(\beta)}
\leq e^{d_N\mathcal G(\rho)}.
\tag{6}
\]

Every term entering a fixed-\(H\) numerator has scalar degree at most

\[
s+(N-1)m\leq H+Nm\leq(N+1)H.
\]

Consequently its \(R\)-weighted norm is at most \(R^{(N+1)H}\) times the norm at \(R=1\). Substitution of \(\rho R^{N+1}\) into (6) proves (3). Positivity has been used only in an auxiliary majorant, not assigned to the index or its numerator.

## Refined growth

Keeping the number of residual letters instead of replacing it by \(H\) gives the smaller explicit bound

\[
\boxed{
\log\|P_N\|_{R,\rho}\leq d_N\mathcal G_N(R,\rho),
}
\tag{7}
\]

where

\[
\mathcal G_N(R,\rho)
=\sum_{m\geq1}
\frac{R^{(N-1)m}(1+R^m)
\left[(3+R^m)\rho^m+(1+R^m)\rho^{2m}\right]}
{m(1-\rho^m)(1-(R\rho)^m)}.
\tag{8}
\]

To see this, bound \(B_V(R)\leq R^{(N-1)m}\dim V\). Each residual letter receives one factor \(R^{N-1}\). Its intrinsic \(t\)-weight is retained exactly: the factor \(1-t\) contributes \(1+R\), and \(q=tzw/p\) has weight \(R\rho\). The six terms in the numerator of \(\widetilde g\) have total unsigned weight

\[
(3+R)\rho+(1+R)\rho^2.
\]

Taking the bosonic partition product gives (8). It converges whenever \(\rho R^{N+1}<1\), and the coefficientwise degree estimate also gives \(\mathcal G_N(R,\rho)\leq\mathcal G(\rho R^{N+1})\).

Fix \(c\geq0\) and \(\rho e^c<1\), and put

\[
R_N=e^{c/(N+1)}.
\]

Equation (3) yields the uniform bound

\[
\|P_N\|_{R_N,\rho}\leq
\exp\!\left[d_N\mathcal G(\rho e^c)\right].
\tag{9}
\]

The refined exponent has the limit

\[
\mathcal G_N(R_N,\rho)\longrightarrow
\mathcal G_c(\rho)
:=\sum_{m\geq1}
\frac{e^{cm}(8\rho^m+4\rho^{2m})}
{m(1-\rho^m)^2}.
\tag{10}
\]

The summable majorant in (9) justifies passage to the limit. Hence

\[
\limsup_{N\to\infty}\frac1{N^2}\log\|P_N\|_{R_N,\rho}
\leq\mathcal G_c(\rho).
\tag{11}
\]

For any fixed \(c_0<\log(1/\rho)\), these estimates also cover \(|t|\leq e^{c_0/N}\) for all sufficiently large \(N\), by choosing a fixed \(c\in(c_0,\log(1/\rho))\).

## Analytic domain and sharp radius

The convergent norm proves that \(P_N\) is a holomorphic function of \(t\), with values in the transverse coefficient Banach space, on

\[
|t|<\rho^{-1/(N+1)}.
\tag{12}
\]

In particular it evaluates normally on \(|z|=|w|=|p|=\rho\). More generally, a fixed transverse point is covered whenever

\[
\max\{|z|,|w|,|p|,|zw/p|\}\leq\rho,
\qquad p\ne0.
\]

This domain is sharp for the joint norm (1). The exact leading coefficient proved in [scalar-degree.md](scalar-degree.md), specialized to \(\beta=(b,b,-b)\), is

\[
a_N((N+1)b,(b,b,-b))=1,
\qquad b\geq0.
\tag{13}
\]

For \(SU(N)\), this is the balanced-degree formula with \(H=b\). For \(U(N)\), multiplication by the abelian numerator preserves this leading coefficient when \(N\geq2\): assigning any positive transverse degree to that factor lowers the possible scalar degree. Equivalently it follows directly from the pure-\(q\) half-index edge. Thus

\[
\|P_N\|_{R,\rho}
\geq\sum_{b\geq0}(\rho R^{N+1})^b.
\tag{14}
\]

The norm diverges at and beyond the boundary in (12). In fact, if \(A_k\) denotes the transverse Banach-space coefficient of \(t^k\), then \(\|A_{(N+1)b}\|_\rho\geq\rho^b\). The Banach-valued Cauchy–Hadamard formula therefore makes (12) the exact centered Taylor radius for \(N\geq2\). This does not assert a pole at every fixed transverse point on that boundary. The separate moving-pole analysis in [scalar-moving-pole.md](scalar-moving-pole.md) identifies actual poles on the half-index specialization and their \(N^{-1}\) boundary scale.

## Coefficient window

Let \(B_N\) be any finite transverse label set with \(H(\beta)\leq H_N\), and let a scalar window \(W_N\subseteq[K_N,\infty)\). Equation (7) gives directly

\[
\boxed{
\sum_{\beta\in B_N}\sum_{k\in W_N}|a_N(k,\beta)|
\leq
\rho^{-H_N}R^{-K_N}
\exp\!\left[d_N\mathcal G_N(R,\rho)\right].
}
\tag{15}
\]

There is no factor for the window width, because the full coefficient norm already sums the scalar coefficients. The inequality retains the signs inside each exact coefficient.

If \(H_N=hN^2+o(N^2)\), \(K_N=aN^2+o(N^2)\), and \(R=R_N=e^{c/(N+1)}\), then

\[
\limsup_{N\to\infty}\frac1{N^2}
\log\sum_{\beta\in B_N,\,k\in W_N}|a_N(k,\beta)|
\leq\mathcal G_c(\rho)-h\log\rho.
\tag{16}
\]

The scalar factor contributes only \(-caN+o(N)\) to the unnormalized logarithm. Since \(\mathcal G_c(\rho)\) increases with \(c\), optimizing this leading bound chooses \(c=0\). The exterior extension therefore gives no new strict \(N^2\)-scale defect gap at the scalar transport distance in [scalar-transport.md](scalar-transport.md).

The coarser bound (3) has an even more explicit limitation. Its logarithmic window bound is

\[
d_N\mathcal G(\rho e^c)-H_N\log\rho
-\frac{cK_N}{N+1}.
\]

Writing \(s=\rho e^c\), this becomes

\[
d_N\mathcal G(s)-H_N\log s
+c\left(H_N-\frac{K_N}{N+1}\right).
\tag{17}
\]

For \(K_N\leq(N+1)H_N\), joint optimization over \(\rho,c\geq0\) never improves on \(c=0\). Thus this particular degree-derived estimate cannot sharpen the scalar tail anywhere before the existing support endpoint.

At the larger scale \(K_N=aN^3+o(N^3)\), the refined estimate instead gives the genuine scalar penalty

\[
\limsup\frac1{N^2}\log\sum_{\beta\in B_N,\,k\in W_N}|a_N(k,\beta)|
\leq
\inf_{\substack{0<\rho<1,\ c\geq0\\\rho e^c<1}}
\left\{\mathcal G_c(\rho)-h\log\rho-ca\right\}.
\tag{18}
\]

This identifies the scale naturally resolved by the exterior disk. It is not asserted to improve the sharper extreme-tail theorem in scalar-degree.md. A signed transport lower bound at scalar charge \(O(N^2)\) still requires relative control of the exact defect or another cancellation estimate.
