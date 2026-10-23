# Staircase endpoint cone

Date: 2026-10-23. Batch 36. The complete second-thermal endpoint kernel for \((3,2,1)\) is coefficientwise nonnegative. Its exact degree-two derivative vector admits an integral positive cone certificate. Together with the batch-35 endpoint families and rectangle propagation, this proves the complete second thermal coefficient at source degree four for every rank. A general hook-to-augmented-hook Pieri identity is recorded as the structural continuation; it does not yet give a positive cone for that whole family.

## Statement

Use the established transformed polynomial and endpoint kernel:
\[
\mathsf H_\lambda[X]=c_\lambda P_\lambda[X/(1-u);h,u],\qquad
\partial_{p_1}^{|\lambda|-2}\mathsf H_\lambda
=A_\lambda s_{(2)}+B_\lambda s_{(1,1)},
\]
\[
\mathcal Q_\lambda
=\frac{(1+hu)(A_\lambda^2+B_\lambda^2)-2(h+u)A_\lambda B_\lambda}
{c_\lambda c'_\lambda/[(1-h)(1-u)]}.
\]
Then
\[
\boxed{\mathcal Q_{(3,2,1)}\in\mathbb Z_{\geq0}[[h,u]],}
\tag{1}
\]
and consequently
\[
\boxed{[q^2]\mathcal F_{N,4}(q,h,u)
\in\mathbb Z_{\geq0}[[h,u]]\qquad(N\geq1).}
\tag{2}
\]
Both assertions retain the complete hook factors, full bath, and finite-rank endpoint cutoff.

## Exact derivative from Pieri

The transformed one-box Pieri identity from \((3,2)\) is
\[
p_1\mathsf H_{(3,2)}
=e_{42}\mathsf H_{(4,2)}
+e_{33}\mathsf H_{(3,3)}
+e_{321}\mathsf H_{(3,2,1)},
\]
where complete hook cancellation gives
\[
\begin{aligned}
e_{42}&=\frac{(1-u)(1-hu^2)}
{(1-h^3u^2)(1-hu)},\\
e_{33}&=\frac{(1-h)(1-u)}
{(1-hu)(1-h^2u)},\\
e_{321}&=\frac{(1-h^2)(1-h^3u)}
{(1-h^3u^2)(1-h^2u)}.
\end{aligned}
\tag{3}
\]
For example, the ordinary coefficient of \(P_{(3,2,1)}\) in \(p_1P_{(3,2)}\) is the product of the two old-cell ratios in its new first column:
\[
\frac{(1-h^2u^3)(1-h^3u)}
{(1-h^3u^2)(1-h^2u^2)}
\frac{(1-hu^2)(1-h^2)}
{(1-h^2u)(1-hu)}.
\]
Multiplication by \((1-u)c_{(3,2)}/c_{(3,2,1)}\) gives the last expression in (3).

Let \(V_\lambda=(A_\lambda,B_\lambda)\). Applying four derivatives to (3) yields
\[
\boxed{
e_{321}V_{321}
=(A_{32}+B_{32})(1,1)
+\bigl(4-e_{33}[3]_h(1+u)\bigr)V_{32}
-e_{42}V_{42}.
}
\tag{4}
\]
Here the rectangle identity gives \(V_{33}=[3]_h(1+u)V_{32}\). The vectors \(V_{32}\) and \(V_{42}\) are the exact instances of [the uniform two-row formula](ward-native-second-thermal-two-row-cone-35.md). The product rule in (4) retains the factor four.

After substitution, write \(A=A_{321}=\sum_{j=0}^4A_j(h)u^j\). Its full polynomial is specified by

| \(j\) | \(A_j(h)\) |
| --- | --- |
| 0 | \(8+9h+4h^2+h^3\) |
| 1 | \(15+34h+24h^2+8h^3+h^4\) |
| 2 | \(10+35h+47h^2+24h^3+4h^4\) |
| 3 | \(4+16h+35h^2+34h^3+9h^4\) |
| 4 | \(1+4h+10h^2+15h^3+8h^4\) |

The second entry is
\[
B(h,u)=A(u,h).
\tag{5}
\]
These are complete polynomial identities; all other coefficients are zero. In particular \(A(1,1)=B(1,1)=360\).

## Integral positive cone

Define \(C=\sum_{j=0}^4C_j(h)u^j\), \(R=\sum_{j=0}^4R_j(h)u^j\), and \(S=\sum_{j=0}^4S_j(h)u^j\) by the following table.

| \(j\) | \(C_j(h)\) | \(R_j(h)\) | \(S_j(h)\) |
| --- | --- | --- | --- |
| 0 | \(h^2+h^3\) | \(8+9h+3h^2\) | \(8+7h+h^4\) |
| 1 | \(6h+12h^2+4h^3\) | \(7+21h+12h^2+4h^3\) | \(9+21h+2h^2\) |
| 2 | \(12h+28h^2+18h^3+4h^4\) | \(1+2h+17h^2+6h^3\) | \(4+11h+17h^2\) |
| 3 | \(5h+18h^2+28h^3+9h^4\) | \(6h^3\) | \(1+3h+6h^2+6h^3\) |
| 4 | \(h+4h^2+9h^3+8h^4\) | \(0\) | \(0\) |

Every displayed coefficient is nonnegative, and direct substitution gives the exact identity
\[
\boxed{(A,B)=C(1,1)+R(1,h)+S(u,1).}
\tag{6}
\]
Thus this table itself is a finite algebraic certificate, independent of how it was found.

The complete denominator is
\[
\boxed{
\frac{c_{321}c'_{321}}{(1-h)(1-u)}
=(1-h)^2(1-u)^2
(1-hu^2)^2(1-h^2u)^2
(1-h^2u^3)(1-h^3u^2).
}
\tag{7}
\]
There is no \(1-hu\) factor, but the three corners supply the extra pure factors needed by [the universal endpoint cone criterion](ward-native-universal-endpoint-cone-36.md). Applying that criterion to (6)--(7) proves (1). No denominator is dropped or replaced by a separate absolute-value bound.

## Exact polynomial matching

The [reproducible script](ward_native_staircase_cone_36.py) constructs (4) using rational arithmetic, cancels it to the complete finite polynomials \(A,B\), and finds an integral matching of their monomial multiplicities. Its [saved polynomial certificate](ward_native_staircase_cone_36.json) contains all coefficients of \(A,B,C,R,S\).

For clarity, the matching has one vertex for each monomial of \(A\) and \(B\). It permits exactly the following pairs:
\[
A_{i,j}\longleftrightarrow B_{i,j}\quad(C),\qquad
A_{i,j}\longleftrightarrow B_{i+1,j}\quad(R),\qquad
A_{i,j}\longleftrightarrow B_{i,j-1}\quad(S).
\tag{8}
\]
The corresponding nonnegative integer multiplicities are the coefficients of \(C,R,S\). The exact maximum flow matches all \(360\) units on each side, and the script checks both polynomial identities in (6).

This uses the entire finite polynomial support supplied by Pieri. It is not a truncated \((q,h,u)\)-series calculation and does not extrapolate coefficient positivity beyond a tested box. The positive rational cone argument then proves all geometric degrees of \(\mathcal Q_{321}\).

The same graph is available for any exact pair of polynomial multiplicity characters. Its uniform obstacle is precise: one must prove the weighted Hall inequalities for every subset of source monomials, or construct a matching explicitly. This successful endpoint certificate does not establish those inequalities uniformly in a partition family.

## Complete source-degree-four coefficient

At source degree four, the endpoint size is six. The complete inventory is

| Endpoint | Positive kernel certificate |
| --- | --- |
| \((6),(1^6)\) | Row and column formula |
| \((5,1),(2,1^4)\) | One-leg hook and transpose |
| \((4,1,1),(3,1,1,1)\) | Two-leg hook and transpose |
| \((4,2),(2,2,1,1)\) | Uniform two-row family and transpose |
| \((3,3),(2,2,2)\) | Rectangle propagation from \((3,2),(2,2,1)\) |
| \((3,2,1)\) | Equation (6) and the universal denominator criterion |

Therefore every term in
\[
[q^2]\mathcal F_{N,4}
=\sum_{\substack{\lambda\vdash6\\\ell(\lambda)\leq N}}
W_ND_{N,\lambda}\mathcal Q_\lambda
\tag{9}
\]
is positive. The complete boundary product is unchanged, and the rank restriction only omits inadmissible endpoints. This proves (2).

## Hook-to-augmented-hook bridge

There is an exact family-level continuation of the Pieri mechanism. For \(a\geq2,b\geq1\), put \(\mu=(a,1^b)\). Its one-box transformed Pieri identity has three endpoints:
\[
p_1\mathsf H_\mu
=f_+\mathsf H_{(a+1,1^b)}
+f_\star\mathsf H_{(a,2,1^{b-1})}
+f_-\mathsf H_{(a,1^{b+1})},
\tag{10}
\]
where
\[
\boxed{
\begin{aligned}
f_+&=\frac{(1-u)(1-h^{a-1}u^{b+1})}
{(1-h^au^{b+1})(1-h^{a-1}u)},\\
f_\star&=\frac{(1-u^b)(1-h^{a-1})}
{(1-h^{a-1}u)(1-hu^b)},\\
f_-&=\frac{(1-h)(1-h^au^b)}
{(1-hu^b)(1-h^au^{b+1})}.
\end{aligned}}
\tag{11}
\]
These formulas follow by taking the old-cell ratios in the added column and multiplying by \((1-u)c_\mu/c_\lambda\). The top endpoint has ordinary Pieri coefficient one. For the middle endpoint only the cell in the first row and second column contributes. For the bottom endpoint, the old cells in the first column telescope.

Applying \(a+b-1\) derivatives gives
\[
\boxed{
\begin{aligned}
f_\star V_{(a,2,1^{b-1})}
={}&(A_\mu+B_\mu)(1,1)+(a+b-1)V_\mu\\
&-f_+V_{(a+1,1^b)}-f_-V_{(a,1^{b+1})}.
\end{aligned}}
\tag{12}
\]
Every hook vector on the right is computable by the exact [vertical-Pieri hook recurrence](ward-native-second-thermal-general-hook-reduction-34.md). Thus (12) determines the full augmented-hook derivative vector uniformly, without enumerating all partitions or source-addition paths. At \(a=3,b=2\), its three hook vectors are all in the proved two-leg family or its transpose, and its middle endpoint is \((3,2,1)\).

Equation (12) is not a positive-cone induction: the last two coefficients are subtracted, and positive hook cones cannot simply be subtracted termwise. The next structural requirement is a positive gauge or a uniform matching for the resulting vector. The matching (8) supplies one exact base case, but no family-level Hall inequality or recurrence preserving such matchings has been proved here. The all-source second thermal coefficient and the complete generic packet remain open.
