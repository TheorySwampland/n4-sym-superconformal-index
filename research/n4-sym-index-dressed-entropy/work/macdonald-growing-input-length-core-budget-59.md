# Growing input-length core budget

Date: 2026-10-27. Batch 59, from commit d809b33. The constants in the completed fixed-input-length estimate can be made uniform in \(1\le r\le N\). The marked-core cone decomposition costs \(O(r^2\log r)\), rather than the \(O(r^3\log r)\) suggested by counting arbitrary subsets of cycle rays. In the original quadratic coefficient windows and through \(O(N)\) normal jets, the completed kernel has logarithmic cost \(O((N+r^2)\log N)\).

The remaining unsigned marked-core pole allowance is quadratic in \(r\). It enlarges the active-source alphabet by \(O(r^2)\). Consequently, summing the present absolute bounds over every surviving input length does not improve the established [batch-52 deficit band](macdonald-almost-linear-polar-band-52.md). A positive denominator-only example shows that quadratic marked-core poles are real before the signed minor numerator is restored.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. This quantifies the [fixed-length full-source bound](macdonald-fixed-input-length-full-source-bound-58.md), using the exact [short-input minor](macdonald-completed-two-row-minor-58.md) and [affine flow partition](macdonald-flow-face-reciprocity-52.md). No numerical work, old rerun, independent review, report edit, or commit is used.

## Marked graph after overlap cancellation

In the length-\(r\) minor, let
\[
A=I\setminus J,\qquad B=J\setminus I,\qquad C=I\cap J,
\qquad |C|=k,\quad |A|=|B|=a=r-k.
\]
The marked rational factor has the exact simplification
\[
\boxed{
\frac{D_x(I,J)}{V_x(I)V_x(J)}
=
\frac{(1-x)^k D_x(A,B)}
{V_x(A)V_x(B)V_x(C)D_x(C,A)D_x(B,C)}.
}
\tag{1}
\]
Here \(D_x(S,T)=\prod_{i\in S,j\in T}(1-xU_i/U_j)\) and \(V_x(S)=\prod_{i\ne j\in S}(1-xU_i/U_j)\).

The zero-color cross edges run from \(B\) to \(C\) to \(A\). Compressed complementary-minor paths also run from \(B\) to \(A\). Thus a zero-color circulation uses only edges inside the three disjoint complete directed blocks \(A,B,C\).

The total core bounds remain
\[
V\le2r,\qquad
E_0\le2r^2-r,\qquad E_c=r,\qquad E\le2r^2.
\tag{2}
\]
The circulation dimension of a complete directed block of size \(v\ge1\) is \((v-1)^2\). A size-zero block contributes zero. Therefore every zero-color support cone has dimension at most
\[
\boxed{
\kappa(r,k)
=2(a-1)_+^2+(k-1)_+^2
\le \kappa_r:=2(r-1)^2.
}
\tag{3}
\]
This gives \(\kappa_1=0\), \(\kappa_2=2\), and a uniform improvement over the earlier allowance \(2r^2-r\). It remains quadratic.

Every primitive zero-color circulation ray is a simple directed cycle inside one block. The number of such rays is bounded by
\[
\mathfrak R_r
\le3\sum_{\ell=2}^r\frac{r!}{(r-\ell)!\,\ell}
\le3e\,r!.
\tag{4}
\]
This large ray count need not be raised to the cone dimension.

## Uniform lattice count

Consider a zero-color support admitting a circulation positive on all its edges, and let its circulation dimension be \(d\). Choose a spanning forest of its underlying undirected graph. Projection onto the remaining chord coordinates identifies the integral circulation lattice with \(\mathbb Z^d\): the tree-edge flows are uniquely determined by integral incidence equations. Nonnegative circulation maps into the nonnegative chord orthant.

A primitive directed-cycle ray has a chord vector
\[
v\in\{0,1\}^d,\qquad
1\le \mathbf1^Tv\le r.
\tag{5}
\]
It has at least one chord and its full cycle length is at most \(r\).

Intersect the projected cone with \(\mathbf1^Tz=1\). The resulting polytope \(P\) lies in the standard simplex. Triangulate \(P\) using its vertices, which are normalized primitive cycle rays. For one full simplex, let its primitive ray columns be \(v_1,\ldots,v_d\), and put
\[
h_i=\mathbf1^Tv_i,\qquad
\iota=|\det[v_1\ \cdots\ v_d]|.
\]
The integer \(\iota\) is the corresponding simplicial-cone lattice index. With volume normalized so that the standard simplex has volume one,
\[
\operatorname{Vol}(\text{simplex})
=\frac{\iota}{h_1\cdots h_d}.
\tag{6}
\]
Summing over the triangulation and using \(h_i\le r\) proves
\[
\boxed{
\sum_{\text{full simplices}}\iota
\le r^d\operatorname{Vol}(P)
\le r^d.
}
\tag{7}
\]
In particular, the number of simplices is at most \(r^d\). A separate Hadamard bound gives \(\iota\le r^{d/2}\), but multiplying this by an independent simplex count is unnecessary.

Choose a half-open convention that assigns the cone's boundary faces to adjacent full simplices. Each simplicial generating function then has exactly \(\iota\) fundamental-parallelepiped lattice points in its numerator. Thus (7) bounds the total number of numerator monomials in the entire half-open decomposition, not merely its number of simplices.

Every such numerator point is a sum \(\sum_i t_i\gamma_i\), with \(0\le t_i\le1\) and directed-cycle vectors \(\gamma_i\). Its total edge flow is at most \(rd\). The geometric denominator of that summand has at most \(d\) factors. Since its cycles lie within the marked blocks, these factors specialize to
\[
1-x^\ell,\qquad 2\le\ell\le r,
\tag{8}
\]
or their uniformly inverted versions. No compressed long path is part of a zero-color cycle.

For \(d=0\), the cone is \(\{0\}\), with numerator one and no denominator. Equations (7)–(8) then use the usual empty-product convention.

## Two affine partitions and the physical window

Let \(B_c\) be the total positive charge of a monomial on the compressed core. The first affine flow partition has translations \(u\) satisfying
\[
\|u\|_1\le (V-1)B_c=:U,
\qquad
\#\Gamma_\beta
\le2^E\binom{U+E}{E}.
\tag{9}
\]
Its exact reciprocity formula inverts every edge weight together, before any physical specialization.

A removed simple path uses at most \(r\) colored edges. Hence its colored translation satisfies the sharper bound
\[
c(u)\le rB_c.
\]
For an external nome monomial \(p^\alpha\), the reciprocal colored-flow cutoff needed for the final window \(|\nu|\le P\) is therefore
\[
\boxed{
Q=P+|\alpha|+rB_c.
}
\tag{10}
\]
There are at most \(\binom{Q+r}{r}\) nonnegative colored vectors through this cutoff. This is an internal nome window; it does not replace the original source cutoff.

At a fixed colored vector of degree \(q\le Q\), the zero-color divergence has total positive charge at most \(q\). Apply the same affine partition and reciprocity to this zero-color graph. Its number of translation/support pieces is at most
\[
2^{E_0}\binom{(V-1)Q+E_0}{E_0}.
\tag{11}
\]
This second inversion changes only powers of \(x\). The remaining zero-color cones have positive powers of \(x\), and (7) applies to them.

Combining the two partitions, the colored-vector count, and the lattice numerator count gives the explicit scalar-piece bound
\[
\boxed{
\mathcal N
\le
2^{E+E_0}
\binom{(V-1)B_c+E}{E}
\binom{Q+r}{r}
\binom{(V-1)Q+E_0}{E_0}
r^{\kappa_r}.
}
\tag{12}
\]
Supports whose flow set is empty contribute nothing. No flow-removal histories are counted.

A simple core path may traverse several compressed paths, but those paths have disjoint original internal vertices. Its total \(x\)-weight is at most \(N+2r\). Including the reciprocal colored flow and the cone numerator, the absolute exponent of \(x\) in a scalar piece is bounded by
\[
\boxed{
M_x
\le |\eta|+(N+2r)B_c+(N+2r+1)Q+r\kappa_r,
}
\tag{13}
\]
where \(x^\eta\) includes the original monomial and the prior path-compression shift. This estimate permits polynomially large normal exponents while preserving (10).

Equations (12)–(13) identify one common continued meromorphic germ. The scalar denominators of each zero-color cone have nonzero exponents in (8), so none specializes identically to \(1-1\).

## Budget of the complete length-\(r\) minor

For the exact minor formula, expansion of \(D_x(I,J)\) and of the finite numerator of \(\mathcal Z_r\) has coefficient mass at most
\[
2^{r^2+r(r-1)}=2^{2r^2-r}.
\tag{14}
\]
The marked Laurent translation has total positive gauge charge at most \(3r^2\). After \(y=x/p\), its internal nome shift has magnitude at most \(r(r+1)/2\).

The number of subset, matching, and complementary-minor permutation terms, including the normalization \(1/N!\), is exactly
\[
\frac{\binom Nr^2r!(N-r)!}{N!}=\binom Nr.
\tag{15}
\]
Thus its logarithm is at most \(r\log(eN/r)\), or \(N\log2\).

For the original polynomial filter and a source coefficient of degree at most \(D\), the uncompressed charge budget is
\[
B\le K+D+3r^2.
\]
The disjoint-path compression from batch 58 gives
\[
B_c\le3B,\qquad |\eta_{\rm path}|\le2NB.
\tag{16}
\]
The physical prefactor, source nome degree, marked numerator, and abelian scalar require only
\[
|\alpha|\le C(N^2+D+r^2+1).
\tag{17}
\]
Consequently, under
\[
r\le N,\qquad K,P,D\le LN^2,
\]
the actual reciprocal window and normal exponent satisfy
\[
Q\le C_L(r+1)N^2,\qquad M_x\le C_L(N+2)^4.
\tag{18}
\]
The original source restriction remains \(0\le d\le D\).

The logarithm of (12), together with (14)–(15), is bounded by
\[
C_L r^2\log(N+2)+C_LN.
\tag{19}
\]
A normal radius \(c_L/(N+2)^4\) controls (13), all cleared zero-color factors, and the full paired-source estimate. Clearing at most \(\kappa_r\) marked-core poles and at most \(N/2\) bulk poles, then extracting through \(J\le LN\), costs at most
\[
\boxed{
C_L(N+r^2)\log(N+2)
}
\tag{20}
\]
in the logarithm. Equivalently, the same estimate follows from exact binomial coefficients for \(x^\eta=(-1)^\eta(1-h)^{\eta/2}\) and Cauchy estimates for the cleared cycle units.

The complete regular-cycle operators and singular-cycle selections have the same uniform charge and normal budgets as in batch 58. There are at most \(2^{N/2}\) choices of selected bulk even cycles. This is absorbed by (20).

## Uniform full-source estimate

Let \(N=2m\), assume the original filter satisfies
\[
\deg f\le K\le LN^2,\qquad
\sup_{0\le X\le N^2}|f(X)|\le1,
\]
and retain \(P,D\le LN^2\), \(J\le LN\). Let \(\mathscr Q_{N,r}^G[f]\) be the physical length-\(r\) current, including its full source and the physical \(SU\) scalar, as defined in batch 58.

Set
\[
\kappa_r=2(r-1)^2,\qquad
R_{N,j,r}
=\min\{N,N-2j+2\kappa_r\}.
\tag{21}
\]
For \(1\le j\le\lfloor(N-r)/2\rfloor\), the preceding bounds make the dependence on \(r\) explicit:
\[
\boxed{
\begin{aligned}
\sum_{a=0}^{D}\sum_{|\nu|\le P}
\left|[p^\nu z^a h^{-j}]\mathscr Q_{N,r}^G[f]\right|
\le
\exp\!\Bigl(
C_L\bigl[
(N+r^2)\log(N+2)
+(R_{N,j,r}+1)\sqrt{D+1}
\bigr]
\Bigr).
\end{aligned}
}
\tag{22}
\]
The constant \(C_L\) is independent of \(N,r,j\). The actual pole range is the input-length filtration, not the displayed representation's pole allowance.

Indeed, a term contributing to \(h^{-j}\) needs at least \(\max(0,j-\kappa_r)\) selected bulk even cycles. Their exact antipodal projections leave at most \(R_{N,j,r}\) unpaired letters. The existing full-source estimate then contributes
\[
(2K+1)^{(R_{N,j,r}-1)_+/2}
\exp\!\bigl(C(R_{N,j,r}+1)\sqrt{D+1}\bigr).
\]
The filter factor is absorbed into (20). The source estimate applies on the indicated radius because \(D\le LN^2\); even modes keep their factor \(1-x^{2n}\), and the \(SU\) scalar source subtraction remains included.

The whole principal part and regular jets satisfy the uniform version
\[
\boxed{
\begin{aligned}
\sum_{b=-\lfloor(N-r)/2\rfloor}^{J}
\sum_{a=0}^{D}\sum_{|\nu|\le P}
\left|[p^\nu z^a h^b]\mathscr Q_{N,r}^G[f]\right|
\le
\exp\!\Bigl(
C_L\bigl[
(N+r^2)\log(N+2)
+(N+1)\sqrt{D+1}
\bigr]
\Bigr).
\end{aligned}
}
\tag{23}
\]
The physical scalar-residue weights at quadratic scalar charge add \(O_L(N\log N)\) and preserve the displayed orders. The \(SU\) factor \(1/(1-p)\) may be convolved afterward; it adds only a polynomial coefficient-window cost.

## Comparison with the established deficit band

At polar deficit \(d\), put \(j=m-d\). Then
\[
R_{N,m-d,r}
=\min\{N,2d+4(r-1)^2\}.
\tag{24}
\]
Only lengths \(r\le2d\) can contribute. Summing the present absolute length-sector estimates gives
\[
\boxed{
\log\!\left(
1+\sum_{r=1}^{2d}
\|\,[h^{-m+d}]\mathscr Q_{N,r}^G[f]\,\|_{P,D}
\right)
\le
C_L\left[
(N+(d+1)^2)\log(N+2)
+\bigl(\min\{N,C(d+1)^2\}+1\bigr)\sqrt{D+1}
\right].
}
\tag{25}
\]
Terms outside the actual rank range are omitted.

At \(D=O(N^2)\), this route by itself gives a subquadratic bound only for \(d=o(\sqrt N)\). It is weaker than the already proved full-packet estimate
\[
C_L\left[
N\log(N+2)+(d+1)^2\log(N+2)
+(d+1)\sqrt{D+1}
\right],
\tag{26}
\]
which controls every prescribed band \(d=o(N/\sqrt{\log N})\). Equation (25) is therefore not an enlargement of the controlled deficit band. Its new content is uniform control of each completed input-length family and an explicit account of the constants hidden in the fixed-\(r\) theorem.

Even replacing the marked pole allowance by \(O(r)\), while leaving the present flow count unchanged, would recover the orders in (26) after summing \(r\le2d\). It would not by itself improve the established band.

## Quadratic poles in the denominator-only block

The quadratic allowance is not solely a triangulation artifact. Consider one complete directed marked block of size \(v\ge2\):
\[
Z_v(-s)
=\operatorname{CT}_U
\prod_{i\ne j}(1+sU_i/U_j)^{-1},
\qquad 0<s<1.
\tag{27}
\]
On unit circles this is the positive integral
\[
Z_v(-s)
=\int
\prod_{i<j}|1+se^{i(\phi_i-\phi_j)}|^{-2}\,d\phi.
\]
Use global rotation to set one angle to zero. Put \(a=\lfloor v/2\rfloor\) angles in a cluster of width \((1-s)/10\) about zero and \(b=\lceil v/2\rceil\) in a cluster of the same width about \(\pi\).

There are \(ab\) cross pairs. Each corresponding squared denominator is at most \(2(1-s)^2\); every within-cluster squared denominator is at most four. The relative-angle volume is bounded below by \(\exp(-Cv)(1-s)^{v-1}\). With \(h=1-s^2\), this proves
\[
\boxed{
Z_v(-s)
\ge
\exp(-Cv^2)\,
h^{-\{\,2\lfloor v^2/4\rfloor-v+1\,\}}.
}
\tag{28}
\]
The function is rational as a graded circulation-cone series. Its actual pole order at \(h=0\) is therefore at least \(2\lfloor v^2/4\rfloor-v+1=\Omega(v^2)\).

This is a denominator-only statement. It is not a lower bound for the signed short-input current, which also contains the alternating minor numerator. It shows why a linear marked-core pole allowance must use that signed cancellation rather than a sharper estimate of the same positive denominator integral.
