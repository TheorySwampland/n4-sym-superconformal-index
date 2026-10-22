# Polynomial source bound for the two-column thermal packet

The complete row-normalized creation coefficient has a polynomial-gap bound whenever its active skew diagram occupies at most two columns, with arbitrary column heights and horizontal separation. The proof groups every legal binary word before taking a coefficient norm: its cross-column inversion factors telescope to endpoint factors. Combining this with the canonical normalization and the complete bath density gives a bound for the entire two-active-column endpoint sector, with a source base independent of the gauge rank and a prefactor whose logarithm is linear in that rank.

This is a bound for the stated sector of the actual signed thermal packet. It does not bound endpoints with three or more active columns, the full mixed cofactor matrix, or the pressure in the research question. The deductions await independent review.

## Exact endpoint and trace normalization

Use native parameters $(h,u)$, bath fugacity $q$, and gauge cutoff $N\ge1$. Let $M_N$ be multiplication by $p_1$ in the finite ordinary Macdonald basis. Retain

\[
R_{N,\nu}=\prod_{(i,j)\in\nu}
\frac{1-h^{j-1}u^{N-i+1}}{1-h^ju^{N-i}},
\qquad
b_\nu=\frac{c_\nu}{c'_\nu},
\qquad
g_{N,\nu}=R_{N,\nu}/b_\nu,
\]

on partitions with at most $N$ rows. With the constant-term-one square roots of $g_{N,\nu}$, define

\[
\widetilde M_N=g_N^{1/2}M_Ng_N^{-1/2},
\qquad
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty}.
\tag{1}
\]

For $\nu\subseteq\lambda$, let $\operatorname{col}(\lambda/\nu)$ be the number of nonempty columns of the active skew diagram. Define the entire two-column endpoint sector by

\[
\boxed{
\mathcal S^{\le2}_{N,r}
=W_N\sum_{\ell(\nu)\le N}q^{|\nu|}R_{N,\nu}
\sum_{\substack{\lambda\supseteq\nu,\ \ell(\lambda)\le N\\
|\lambda|-|\nu|=r,\ \operatorname{col}(\lambda/\nu)\le2}}
\bigl((\widetilde M_N^r)_{\lambda\nu}\bigr)^2.
}
\tag{2}
\]

The squares are algebraic squares, not squared moduli. Before the endpoint restriction, this is exactly the finite native packet $W_N\operatorname{Tr}(q^{\mathsf D}\mathsf R_N A_N^rM_N^r)$ in [the creation shuffle formula](ward-native-creation-shuffle.md). Both raising and lowering paths have already been summed into each matrix element in (2); the common bath factor occurs once.

Let $C_{\lambda\nu}$ be the balanced weight of the canonical path that completes rows from top to bottom, and within a row from left to right. The exact legal-word decomposition is

\[
(\widetilde M_N^r)_{\lambda\nu}
=C_{\lambda\nu}\Psi_{\lambda\nu}.
\tag{3}
\]

This retains the finite endpoint metric. Its precise conic counterpart is also useful. Set
\[
\mathsf W_\lambda=c_\lambda c'_\lambda h^{-2n(\lambda')},
\qquad
f_N(x)=\frac{1-u^Nx}{1-hu^{N-1}x},
\qquad
F_{N,\lambda/\nu}=\prod_{s\in\lambda/\nu}f_N(\chi_s).
\]
The shuffle evaluation representation gives
\[
\boxed{
R_{N,\nu}C_{\lambda\nu}^{\,2}\Psi_{\lambda\nu}^{\,2}
=R_{N,\nu}F_{N,\lambda/\nu}
\frac{\mathsf W_\lambda}{\mathsf W_\nu}
\frac{d_{\lambda/\nu}^{\,2}}{(1-u)^{2r}}
\left(\operatorname{ev}_{\lambda/\nu}
\mathbf1_1^{*r}\right)^2.
}
\tag{4}
\]

Indeed, the ordinary creation coefficient is
\[
(M_N^r)_{\lambda\nu}
=\frac{h^{n(\nu')-n(\lambda')}c_\lambda d_{\lambda/\nu}}
{(1-u)^r c_\nu}\,
\operatorname{ev}_{\lambda/\nu}(\mathbf1_1^{*r}),
\]
and the balanced square multiplies this by $g_{N,\lambda}/g_{N,\nu}$. Simplifying gives (4). The all-source conic normalization and the equality with the column-fused whole-scalar evaluation are established in [the paired conic formula](ward-native-conic-cutoff-pairing.md) and [joint column fusion](ward-native-joint-column-fusion.md).

Thus (2) retains the original hook metric, the active cutoff product, and the common bath. The two conic traces have not been replaced by a single color-space trace. The estimates below use the already regular complete legal-word expression (3), without assigning separate norms to the factors in (4).

## Two-chain inversion factor

Suppose the active columns are $c<c+g$, with $g\ge1$, row intervals $I,J$, and heights $k,l$. Their boxes are added from top to bottom within each column. A legal creation path is therefore a binary interleaving of these two chains satisfying the remaining row constraints.

The canonical order in (3) is the row order. Any inversion relative to it must put a lower box in the left column before an upper box in the right column. A same-column inversion is impossible, and an upper-left/lower-right pair is constrained by the skew-tableau order. Write $d\ge1$ for the row distance of an inverted pair. The static inversion formula in the creation shuffle note gives

\[
\begin{aligned}
F(a,d)&=\frac{(1-h^au^{d-1})(1-h^{a-1}u^{d+1})}
{(1-h^au^d)(1-h^{a-1}u^d)},\\
R_g(d)&=\frac{F(g,d)}{F(g+1,d)}.
\end{aligned}
\tag{5}
\]

The direction in (5) matters. The canonical upper-right-first order contributes $F(g+1,d)$; the inverted lower-left-first order contributes $F(g,d)$.

For comparison, an all-left-column-first canonical path uses the reciprocal $R_g(d)^{-1}$ when an upper-right box moves before a lower-left box. We keep the row convention throughout (2)–(3), so no unestimated conversion between canonical paths is introduced.

Define

\[
K_g(d)=\frac{(1-h^{g-1}u^d)(1-h^{g+1}u^{d-1})}
{(1-h^gu^{d-1})(1-h^gu^d)}.
\tag{6}
\]

Direct cancellation proves the telescoping identity

\[
\boxed{R_g(d)=\frac{K_g(d+1)}{K_g(d)}.}
\tag{7}
\]

For a fixed left-column box, the right-column boxes occurring after it form a suffix of their chain. Intersecting that suffix with the boxes above it gives an interval of positive row distances $L,\ldots,R$. Conversely, for a fixed right-column box, the inverted left-column boxes form a prefix intersected with the boxes below it, again a consecutive positive-distance interval. Consequently every complete legal word can be grouped by either column into at most $\min(k,l)$ nonempty interval factors.

Each such factor is exactly

\[
\begin{aligned}
\prod_{d=L}^R R_g(d)
&=\frac{K_g(R+1)}{K_g(L)}\\
&=\frac{
(1-h^gu^{L-1})(1-h^{g-1}u^{R+1})
(1-h^{g+1}u^R)(1-h^gu^L)
}{
(1-h^gu^R)(1-h^{g-1}u^L)
(1-h^{g+1}u^{L-1})(1-h^gu^{R+1})
}.
\end{aligned}
\tag{8}
\]

All denominator monomials have positive degree for $g,L\ge1$. Thus (8) is a genuine joint Taylor series in $(h,u)$; no spectral collision denominator is being separately expanded. The all-left-column convention gives the reciprocal of (8), with the same type of regularity.

## Complete two-column coefficient bound

Let $\|\cdot\|_{H,U}$ be the joint coefficient Wiener norm at strict radii $0<H,U<1$, and put

\[
A(H,U)=\frac{16}{(1-H)^3(1-U)}.
\tag{9}
\]

Each numerator in (8) has norm at most $2$. Three denominator monomials have positive $h$-degree; the remaining one is $h^{g-1}u^L$ with positive $u$-degree. Therefore

\[
\left\|\frac{K_g(R+1)}{K_g(L)}\right\|_{H,U}
\le A(H,U).
\tag{10}
\]

The reciprocal interval obeys the same uniform estimate. A useful gap-sensitive bound in the row convention is

\[
A_g(H,U)=
\frac{(1+H^g)(1+H^{g-1}U^2)(1+H^{g+1}U)(1+H^gU)}
{(1-H^gU)(1-H^{g-1}U)(1-H^{g+1})(1-H^gU^2)}
\le A(H,U).
\tag{11}
\]

Let $f^{\lambda/\nu}$ be the number of legal standard tableaux of the active skew diagram. Summing complete word weights after the interval grouping gives

\[
\boxed{
\|\Psi_{\lambda\nu}\|_{H,U}
\le f^{\lambda/\nu}A_g(H,U)^{\min(k,l)}
\le\binom{k+l}{k}A(H,U)^{\min(k,l)}
\le\bigl(2\sqrt{A(H,U)}\bigr)^{k+l}.
}
\tag{12}
\]

For a one-column skew the only legal word has $\Psi=1$. Thus the final inequality in (12) holds for every active skew with at most two columns. It applies to the complete normalized scalar, including all binary allocations; it is not a bound on an isolated fused crossing.

## Entire endpoint sector and bath

For fixed $\nu$ with at most $N$ rows, an endpoint with at most two active columns adds at most two boxes to any row. Every active column therefore belongs to

\[
\mathcal J_\nu=\{\nu_i+1,\nu_i+2:1\le i\le N\},
\qquad |\mathcal J_\nu|\le2N.
\tag{13}
\]

Once two columns are chosen, their added heights determine the endpoint. At total degree $r$, there are at most $r-1$ positive height pairs. A single chosen column has its height fixed by $r$. Moreover, $r\le2N$ in this sector. Hence, for $r\ge1$,

\[
\#\{\lambda:\lambda/\nu\text{ occurs in (2)}\}
\le2N+\binom{2N}{2}(r-1)
\le12(N+1)^3.
\tag{14}
\]

Invalid partition endpoints only reduce this count. At $r=0$ there is one endpoint.

Let $\Lambda_+(H,U)<\infty$ be the canonical normalization constant from the creation shuffle note. Its already established bound is

\[
\|C_{\lambda\nu}\|_{H,U}\le\Lambda_+(H,U)^{2N}.
\tag{15}
\]

The complete bath density has the uniform bound

\[
\|R_{N,\nu}\|_{H,U}\le D_+(H,U),
\qquad
D_+(H,U)=\prod_{a,d\ge0}
\frac{1+H^aU^{d+1}}{1-H^{a+1}U^d}<\infty.
\tag{16}
\]

These constants are independent of the endpoint size and of $r$. With $(z;z)_\infty=\prod_{j\ge1}(1-z^j)$, define

\[
\mathcal A_N(Q,H,U)=
\frac{12(N+1)^3D_+(H,U)\Lambda_+(H,U)^{4N}}
{(Q;Q)_\infty(U;U)_\infty(H;H)_\infty}.
\tag{17}
\]

Then the entire signed sector (2) satisfies

\[
\boxed{
\|\mathcal S^{\le2}_{N,r}\|_{Q,H,U}
\le\mathcal A_N(Q,H,U)\,J(H,U)^r,
\qquad
J(H,U)=4A(H,U)
=\frac{64}{(1-H)^3(1-U)}.
}
\tag{18}
\]

For $r>2N$, the left side is zero. To prove (18), use (3), (12), and (15) inside (2), then (14) for the full endpoint sum. The bath sum is bounded by $(Q;Q)_\infty^{-1}$, while the positive denominator of $W_N$ is bounded by $((U;U)_\infty(H;H)_\infty)^{-1}$. Equation (16) supplies the remaining density factor. No extra rank factor is paid at each source box.

For fixed strict radii,

\[
\log\mathcal A_N(Q,H,U)=O_{Q,H,U}(N),
\qquad
\lim_{N\to\infty}\frac{\log\mathcal A_N(Q,H,U)}{N^2}=0.
\tag{19}
\]

Along the prescribed corner, with $1-H$ of order $\theta^{-1}$ and $1-U$ of order $\theta^{-\kappa}$,

\[
\log J(H,U)=(3+\kappa)\log\theta+O(1).
\tag{20}
\]

Thus the paired two-column source has zero leading quantum-dilogarithmic constant. The physical substitution $h=quw$ preserves the bound by taking $H=QUW$.

## Remaining scope

The result controls the full two-active-column endpoint sum, with arbitrary heights, gaps, bath partitions, and finite gauge cutoff. It keeps the original canonical normalization and the complete paired source before majorization.

More columns create several overlapping inversion intervals for each box. Equation (18) does not estimate that full family, and the signed two-column sector does not by itself bound the complete physical trace. The remaining global task is a compatible many-column estimate or another bound for the complete mixed baseline matrix.
