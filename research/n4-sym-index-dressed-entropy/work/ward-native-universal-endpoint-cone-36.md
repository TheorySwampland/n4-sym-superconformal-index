# Universal endpoint cone criterion

Date: 2026-10-23. Batch 36. The positive three-generator cone introduced for hooks is sufficient for every nonrectangular second-thermal endpoint of size at least four. A missing \(1-hu\) factor causes no additional obstruction: precisely in that case the partition is a staircase, and its extra corner factors absorb the numerator positively. Consequently a uniform transposition-cone theorem, together with the established row and rectangle propagation identities, would prove the complete second thermal coefficient at every rank and source order. The uniform cone theorem remains open.

## Degree-two vector

For a partition \(\lambda\vdash n\), \(n\ge2\), retain
\[
\mathsf H_\lambda[X]=J_\lambda[X/(1-u);h,u],\qquad
\partial_{p_1}^{n-2}\mathsf H_\lambda
=A_\lambda s_{(2)}+B_\lambda s_{(1,1)}.
\tag{1}
\]
The exact second-thermal endpoint kernel is
\[
\mathcal Q_\lambda
=\frac{G((A_\lambda,B_\lambda),(A_\lambda,B_\lambda))}{D_\lambda},
\qquad
D_\lambda=\frac{c_\lambda c'_\lambda}{(1-h)(1-u)},
\tag{2}
\]
where
\[
G((x,y),(x',y'))
=(1+hu)(xx'+yy')-(h+u)(xy'+yx').
\]
All hook factors in \(D_\lambda\) are retained. The definition and complete finite-rank endpoint sum are proved in [the endpoint norm reduction](ward-native-second-thermal-one-source-33.md#complete-endpoint-norm-reduction).

Suppose the vector admits an exact expression
\[
\boxed{
(A_\lambda,B_\lambda)
=C(1,1)+R(1,h)+S(u,1),
\qquad C,R,S\in\mathbb Z_{\ge0}[h,u].
}
\tag{3}
\]
This is a substantive condition on the full vector, stronger than separate positivity of \(A_\lambda,B_\lambda\). It need not use the particular permutation coefficients in [the hook transposition reduction](ward-native-hook-transposition-cone-35.md).

The primitive row and column vectors are orthogonal for \(G\). Thus
\[
\begin{aligned}
G((A,B),(A,B))={}&2(1-h)(1-u)C^2\\
&+(1-h^2)(1-hu)R^2+(1-u^2)(1-hu)S^2\\
&+2(1-h)(1-u)(1+h)CR\\
&+2(1-h)(1-u)(1+u)CS.
\end{aligned}
\tag{4}
\]
The remaining question is entirely the cancellation of the five scalar factors against \(D_\lambda\).

## Corner and staircase factor

Let \(k\) be the number of removable corners of \(\lambda\), equivalently the number of its distinct positive row lengths. Each corner contributes \((1-u)(1-h)\) to \(c_\lambda c'_\lambda\). Therefore
\[
D_\lambda\text{ contains }(1-h)^{k-1}(1-u)^{k-1}
\tag{5}
\]
as literal factors, with the remaining factors again of the form \(1-h^iu^j\) for nonnegative integers \(i,j\), not both zero.

There is a similarly elementary characterization of the mixed factor:
\[
\boxed{
c_\lambda c'_\lambda\text{ has no literal factor }1-hu
\quad\Longleftrightarrow\quad
\lambda=(k,k-1,\ldots,1).
}
\tag{6}
\]
Indeed such a factor occurs in \(c_\lambda\) at a cell with arm one and leg zero, or in \(c'_\lambda\) at a cell with arm zero and leg one. Absence of the first type forces every gap between successive distinct row lengths, including the last gap to zero, to equal one: the second-to-last exposed cell would otherwise have arm one and leg zero. Absence of the second type forces every row multiplicity to be one: the rightmost cell in the second-to-last row of any repeated row block would otherwise have arm zero and leg one. Together these conditions characterize the staircase. Conversely every staircase cell has equal arm and leg, so neither type occurs.

The number of corners of that staircase is exactly \(k\). A nonrectangular staircase of size at least four has \(k\ge3\); the only smaller mixed case is \((2,1)\).

## Positive denominator cancellation

**Theorem.** If \(\lambda\) is nonrectangular, \(|\lambda|\ge4\), and (3) holds, then
\[
\boxed{\mathcal Q_\lambda\in\mathbb Z_{\ge0}[[h,u]].}
\tag{7}
\]

First suppose \(\lambda\) is not a staircase. It has at least two corners, so (5)--(6) give
\[
D_\lambda=(1-h)(1-u)(1-hu)D_1,
\]
where \(D_1^{-1}\) is a positive product of geometric series. The five scalar factors in (4), divided by the displayed three factors, become respectively
\[
\frac2{1-hu},\quad
\frac{1+h}{1-u},\quad
\frac{1+u}{1-h},\quad
\frac{2(1+h)}{1-hu},\quad
\frac{2(1+u)}{1-hu}.
\tag{8}
\]
Each is positive. Multiplying by \(D_1^{-1}\) proves the claim in this case.

Now suppose \(\lambda\) is a staircase. It has at least three corners, so write
\[
D_\lambda=(1-h)^2(1-u)^2D_2,
\qquad D_2^{-1}\ge_{\rm coeff}0.
\]
The only potentially signed factor has the exact positive decomposition
\[
\boxed{
\frac{1-hu}{(1-h)(1-u)}
=\frac1{1-h}+\frac{u}{1-u}.
}
\tag{9}
\]
For example, the row-square factor becomes
\[
\frac{(1-h^2)(1-hu)}{(1-h)^2(1-u)^2}
=\frac{1+h}{1-u}
\left(\frac1{1-h}+\frac{u}{1-u}\right),
\tag{10}
\]
which is positive; the column square is its transpose. The common square and the two common cross terms cancel one copy of each pure factor directly. Multiplication by \(D_2^{-1}\) completes the proof.

In particular, the full denominator at \((3,2,1)\) has enough pure corner factors for this argument. Its lack of \(1-hu\) is not a separate barrier to the three-generator method.

## Complete-packet implication

The remaining shapes are already controlled, or propagate positively from a nonrectangular shape.

* Row and column kernels are positive at every size by the explicit product formula in [the row theorem](ward-native-second-thermal-one-source-33.md#unbounded-endpoint-family).
* The kernel at \((2,1)\) has the established separate positive rational decomposition.
* For a nontrivial rectangle \(\lambda=(a^b)\), set \(\mu=(a^{b-1},a-1)\). The exact relation is
\[
\mathcal Q_{(a^b)}
=\frac{[a]_h[b]_u}{(1-h^{a-1}u)(1-hu^{b-1})}
\mathcal Q_{(a^{b-1},a-1)}.
\tag{11}
\]
Its prefactor is positive. The smaller partition is nonrectangular, except for the elementary row/column boundary cases.

Consequently, if (3) can be established for every nonrectangular partition of size at least four, equations (7) and (11) make every endpoint kernel positive. The complete identity
\[
[q^2]\mathcal F_{N,r}
=\sum_{\substack{\lambda\vdash r+2\\\ell(\lambda)\le N}}
W_ND_{N,\lambda}\,\mathcal Q_\lambda
\tag{12}
\]
then proves positivity for every rank and source order: each full boundary factor \(W_ND_{N,\lambda}\) is positive, and the rank cutoff only omits endpoints. No boundary term or determinant layer is inserted or discarded.

## Module matching target

Condition (3) has a precise graded matching interpretation. A monomial of \(R\) pairs an \(A\)-basis element at degree \((i,j)\) with a \(B\)-basis element at \((i+1,j)\). A monomial of \(S\) pairs a \(B\)-basis element at \((i,j)\) with an \(A\)-basis element at \((i,j+1)\). A monomial of \(C\) pairs elements at equal degree. Thus a suitable restriction-to-\(S_2\) filtration or matching of the native transformed Macdonald module would supply exactly the required cone.

The native grading reverses the second grading of the usual modified Macdonald module. This reversal must be included when interpreting the second type of pair. Ordinary Schur positivity, pointwise positivity of a quadratic form, and positivity of ungraded dimensions do not imply this matching.

## Product closure

The cone is preserved under homogeneous products, which isolates the difficulty in a Pieri argument. Let \(f,g\) have degrees \(m,n\ge2\), with degree-two derivative vectors \(v_f,v_g\) in the cone, and put
\[
a_f=\partial_{p_1}^{m}f=A_f+B_f,\qquad
a_g=\partial_{p_1}^{n}g=A_g+B_g.
\]
Both are positive polynomials. The only surviving terms of the Leibniz rule give
\[
\boxed{
v_{fg}
=\binom{m+n-2}{m-2}a_gv_f
+\binom{m+n-2}{m-1}a_fa_g(1,1)
+\binom{m+n-2}{m}a_fv_g.
}
\tag{13}
\]
Thus \(v_{fg}\) has a positive cone as well. The degree-one boundary is
\[
v_{p_1f}=(m-1)v_f+a_f(1,1).
\tag{14}
\]
Positive scalar sums and exchanging the two parameters together with the two vector entries also preserve the cone.

These closure rules explain why products of established endpoint families provide positive inputs to branching identities. They do not justify solving a Pieri identity by subtraction: a positive gauge or a graded matching still has to be constructed for the isolated endpoint. The exact gauge freedom is
\[
(1-hu)(1,1)=(1-u)(1,h)+(1-h)(u,1),
\tag{15}
\]
so adding a polynomial multiple of \((1-hu,-(1-u),-(1-h))\) to \((C,R,S)\) preserves the vector but does not automatically preserve positivity.

The completed cone families from batch 35 are rows and columns, hooks with \(\min(a-1,b)\le2\), and \((a,2)\) with their transposes. The new [staircase certificate](ward-native-staircase-endpoint-cone-36.md) supplies (3) at \((3,2,1)\). Together these cover every endpoint of size six and prove \([q^2]\mathcal F_{N,4}\ge0\) for every rank, jointly in the remaining parameters. Its proof also gives a uniform Pieri bridge from hooks to \((a,2,1^{b-1})\).

The present theorem removes a denominator-dependent obstacle and gives one sufficient structural target for all other shapes. It does not establish that target, prove all-source second-thermal positivity, or settle the generic packet bound.
