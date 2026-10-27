# Growing input-length polar packet

Date: 2026-10-27. Batch 59, from d809b33. A finite determinant polynomial now represents the signed sum of all input lengths through \(R\), with every partition size already completed. Together with the uniform marked-core budget, it controls an actual growing family: input lengths \(R_N=o(\sqrt N)\) throughout every prescribed polar-deficit band \(B_N=o(N)\), with the full quadratic source and nome windows.

This extends the fixed-length result to unboundedly many input lengths. It does not enlarge the previously controlled unrestricted deficit band: setting \(R=2B\) in the present estimate gives a weaker conclusion than batch 52. The larger remaining input lengths still need signed cancellation.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. The companion [uniform core budget](macdonald-growing-input-length-core-budget-59.md) supplies the quantitative estimate and the denominator-only obstruction. This note records an analytic deduction, with no numerical work, old rerun, or independent review.

## Signed completion of a length prefix

Let

\[
\mathcal L_{N,r}(U;y,\theta)
=\sum_{\ell(\lambda)=r}y^{|\lambda|}b_\lambda(\theta)
P_\lambda(U;\theta)P_\lambda(U^{-1};\theta),
\qquad
\mathcal L_{N,0}=1.
\tag{1}
\]

Write \(C_q(U)_{ij}=(1-qU_i/U_j)^{-1}\) and

\[
T=C_{\theta y}^{-1}C_y,\qquad
\mathcal R_k=\theta^{kN-k(k+1)/2}e_k(T).
\tag{2}
\]

The exact refined Cauchy inversion proved in the [completed minor note](macdonald-completed-two-row-minor-58.md) is

\[
\mathcal L_{N,r}
=\sum_{k=0}^r(-1)^{r-k}\theta^{(r-k)(r-k-1)/2}
\begin{bmatrix}N-k\\r-k\end{bmatrix}_\theta\mathcal R_k.
\tag{3}
\]

For \(0\le R<N\), define the complete length prefix
\(\mathcal L_{N,\le R}=\sum_{r=0}^R\mathcal L_{N,r}\).
It has the single finite expression

\[
\boxed{
\mathcal L_{N,\le R}
=\theta^{R(R+1)/2}
\sum_{k=0}^{R}
(-1)^{R-k}\theta^{k(N-R-1)}
\begin{bmatrix}N-k-1\\R-k\end{bmatrix}_\theta e_k(T).
}
\tag{4}
\]

To prove this, sum (3) in \(r\) and use the finite identity

\[
\sum_{j=0}^{a}(-1)^j q^{j(j-1)/2}
\begin{bmatrix}n\\j\end{bmatrix}_q
=(-1)^a q^{a(a+1)/2}
\begin{bmatrix}n-1\\a\end{bmatrix}_q,
\qquad 0\le a<n.
\tag{5}
\]

The \(q\)-Pascal relation makes all terms except the final one telescope. Combining the two powers of \(\theta\) gives
\(R(R+1)/2+k(N-R-1)\), as in (4).

All Gaussian binomial coefficients in (4) are polynomials. The formula is initially a generic-parameter rational identity and is continued as a whole. It has no cutoff on \(|\lambda|\). In particular, \(R\) restricts input length, not total symmetric-function degree.

The checks at the two endpoints are algebraic:

\[
\mathcal L_{N,\le0}=1,\qquad
\mathcal L_{N,\le N-1}
=\theta^{N(N-1)/2}\{\det T-\det(T-I)\}.
\tag{6}
\]

At \(R=N\), the full Cauchy kernel is
\(\theta^{N(N-1)/2}\det T\).
Equation (4) keeps the signed length sum before continuation and coefficient extraction. The estimate below may then apply the triangle inequality to the completed sectors.

## Physical source and scalar

Retain

\[
N=2m,\qquad x=-\sqrt{1-h},\qquad y=x/p,\qquad\theta=x^{-1},
\tag{7}
\]

and the original source

\[
\mathcal S^G
=\exp\!\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G\right),
\qquad
\delta_n=\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}{1-(xz)^n},
\tag{8}
\]

where \(\chi_n^U=p_n(U)p_{-n}(U)\) and
\(\chi_n^{SU}=\chi_n^U-1\).
The physical length-prefix current is exactly

\[
\begin{aligned}
\mathscr I_{N,\le R}^U[f]
&=(-p)^{N^2}\mathcal H_{N,x}^{(1)}
\bigl[f(X_N)\mathcal S^U\mathcal L_{N,\le R}\bigr],\\
\mathscr I_{N,\le R}^{SU}[f]
&=(-p)^{N^2-1}\frac{(1+s)(p+s)}{p-1}
\mathcal H_{N,x}^{(1)}
\bigl[f(X_N)\mathcal S^{SU}\mathcal L_{N,\le R}\bigr],
\qquad s=\sqrt{1-h}.
\end{aligned}
\tag{9}
\]

The right side uses the complete continuation of (4). The original filter is multiplied after the input prefix has been selected. The scalar source subtraction and the full abelian inverse are explicit.

Assume, for a fixed \(L>0\),

\[
\deg f\le K\le LN^2,\qquad
\sup_{0\le t\le N^2}|f(t)|\le1,\qquad
P,D\le LN^2.
\tag{10}
\]

The original central or diffuse filters with their normalized first-mode marks satisfy this condition at their full prescribed degree.

## Uniform packet bound

Let \(0\le B<m\), \(0\le R<N\), and define the actual polar-packet norm

\[
\mathcal V_{N,B,R}^G
=\sum_{a=0}^{B}\sum_{b=0}^{D}\sum_{|\nu|\le P}
\left|[p^\nu z^b h^{-m+a}]\mathscr I_{N,\le R}^G[f]\right|.
\tag{11}
\]

The input-length filtration eliminates every \(r>2a\) at deficit \(a\). Thus the effective maximal length in this packet is

\[
\widehat R=\min(R,2B).
\tag{12}
\]

There is a constant \(C_L\), independent of \(N,B,R\), such that

\[
\boxed{
\begin{aligned}
\log(1+\mathcal V_{N,B,R}^G)
\le C_L\bigg[
&(N+\widehat R^2)\log(N+2)\\
&+\left(\min\{N,\,2B+4(\widehat R-1)_+^2\}+1\right)
\sqrt{D+1}
\bigg],
\qquad G=U,SU.
\end{aligned}
}
\tag{13}
\]

Indeed, the companion uniform theorem bounds each length \(r\ge1\) and deficit \(a\) by

\[
\exp\!\left[
C_L\left\{(N+r^2)\log(N+2)
+\bigl(\min(N,2a+4(r-1)^2)+1\bigr)\sqrt{D+1}\right\}
\right].
\tag{14}
\]

Its constant is uniform in \(r\). The vacuum input \(r=0\) has the same estimate with no marked core: the ordinary Cauchy cycle split leaves at most \(2a\) unpaired letters, and the full paired-source estimate applies directly. Sum the finite completed sectors, use \(a\le B\), \(r\le\widehat R\), and absorb the at most \(N^2\) terms into the first term of (13).

The mechanism behind the uniform constant is quantitative. The marked zero-color circulation cones have dimension at most \(2(r-1)^2\). In spanning-forest chord coordinates, their normalized sections lie inside the standard simplex; the sum of simplicial lattice indices is at most \(r^\kappa\), where \(\kappa\) is the cone dimension. This controls the full numerator count and removes an unnecessary \(r^3\log r\) loss. The exact affine-flow continuation then costs \(O((N+r^2)\log N)\), with the source degree still \(D\).

The corresponding whole principal part and regular jets through \(J\le LN\), for the completed prefix (9), have logarithmic bound

\[
C_L\left[(N+R^2)\log(N+2)+(N+1)\sqrt{D+1}\right].
\tag{15}
\]

All statements preserve the scalar-residue weights
\(w_j(Q_s)=(Q_s/2+1)_{j-1}/(j-1)!\) and their common factor
\(-(-1)^{Q_s}p^{Q_s}/2\), for \(|Q_s|\le LN^2\).
They add \(O_L(N\log N)\) and only translate the physical nome window quadratically.

## A growing family beyond fixed input length

Suppose

\[
R_N=o(\sqrt N),\qquad B_N=o(N),\qquad D=O(N^2).
\tag{16}
\]

Then (13) proves

\[
\boxed{
\log(1+\mathcal V_{N,B_N,R_N}^G)=o(N^2).
}
\tag{17}
\]

This is a bound for the actual signed current containing every input length through \(R_N\), every size at those lengths, every source coefficient through \(D\), and every indicated polar layer.

For example, choose

\[
R_N=\lfloor N^{1/3}\rfloor,\qquad
B_N=\left\lfloor\frac{N}{(\log(N+2))^{1/4}}\right\rfloor
\tag{18}
\]

for sufficiently large \(N\). Equation (13) gives logarithmic cost

\[
O_L\!\left(
\frac{N^2}{(\log(N+2))^{1/4}}
+N^{5/3}+N\log(N+2)
\right)=o(N^2).
\tag{19}
\]

The input-length cutoff tends to infinity. This deficit range extends beyond the previously controlled unrestricted range, while the packet explicitly retains only lengths through \(R_N\).

## Comparison and remaining signed step

To include every input allowed by the length filtration, one must take \(R\ge2B\). Then (13) by itself yields subquadratic cost only for \(B=o(\sqrt N)\). This is weaker than the established [unrestricted band \(B=o(N/\sqrt{\log N})\)](macdonald-almost-linear-polar-band-52.md); that earlier result remains the stronger full-packet theorem.

The new conclusion is (17), which controls a growing range of input lengths at more distant polar layers. It does not remove the complementary lengths \(R_N<r\le2a\), and it does not settle the full polar sum.

The quadratic marked-core allowance cannot be reduced by estimating its denominator alone. The companion note proves that a complete directed denominator block of size \(v\) has an actual pole of order at least

\[
2\left\lfloor\frac{v^2}{4}\right\rfloor-v+1=\Omega(v^2)
\tag{20}
\]

at the antipodal wall. The signed minor numerator is absent from that example. A smaller allowance for the physical carrier therefore requires its algebraic cancellation. Even a linear pole allowance would only recover the existing full-packet orders if the present flow count were left unchanged.

Equation (4) retains a concrete signed length-sum expression for that next step. A bound exploiting its cancellation, rather than the sum of completed-sector norms used in (13), remains open. The original universal entropy assertion is unresolved.
