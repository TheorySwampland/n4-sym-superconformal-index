# Augmented hook positive cone

Date: 2026-10-25. Batch 37. The complete second-thermal endpoint kernel is coefficientwise nonnegative for every augmented hook \((a,2,1)\), \(a\ge2\), and its transpose. A single reciprocal gauge supplies the positive three-generator cone for the entire arm family. The proof uses the batch-36 symbolic Pieri formula, exact coefficient identities covering the whole arm–degree plane, and finitely many small-arm bases. It does not infer the family theorem from a coefficient scan. The all-shape cone and the complete all-source second thermal coefficient remain open.

## Statement

Retain

\[
\mathsf H_\lambda[X]=J_\lambda[X/(1-u);h,u],\qquad
\partial_{p_1}^{|\lambda|-2}\mathsf H_\lambda
=A_\lambda s_{(2)}+B_\lambda s_{(1,1)},
\]

\[
\mathcal Q_\lambda
=\frac{(1+hu)(A_\lambda^2+B_\lambda^2)-2(h+u)A_\lambda B_\lambda}
{c_\lambda c'_\lambda/[(1-h)(1-u)]}.
\tag{1}
\]

Then

\[
\boxed{
\mathcal Q_{(a,2,1)},\quad
\mathcal Q_{(3,2,1^{a-2})}
\in\mathbb Z_{\ge0}[[h,u]]\qquad(a\ge2).
}
\tag{2}
\]

The cases \(a=2\) and \(a=3\) are already supplied by the [two-row transpose](ward-native-second-thermal-two-row-cone-35.md) and [staircase cone](ward-native-staircase-endpoint-cone-36.md), respectively. The construction below treats all \(a\ge4\) at once.

## Reciprocal gauge

For \(a\ge4\), remove the positive polynomial

\[
G_a=\frac{[a-2]_h!}{1+h}
=\prod_{j=3}^{a-2}[j]_h,
\qquad
(A,B)=\frac{(A_{(a,2,1)},B_{(a,2,1)})}{G_a}.
\tag{3}
\]

Write \(A=\sum_{j=0}^4A_ju^j\), \(B=\sum_{j=0}^4B_ju^j\), and \(D_j=B_j-hA_j\). These are the complete normalized polynomials from [the arm reduction](ward-native-augmented-hook-arm-reduction-36.md), with no discarded term. Put \(H=2a-1\) and define

\[
\rho_k f(h)=h^{2a-k}f(h^{-1}).
\]

The exact Pieri formula has the reciprocal identity

\[
\boxed{B_j=\rho_1A_{4-j}\qquad(0\le j\le4).}
\tag{4}
\]

In the symbolic formula, set \(t=h^a\); the operation \(\rho_k\) is implemented as \(t^2h^{-k}f(h^{-1},t^{-1})\). Thus (4) is checked as a rational identity in independent symbols \(a,h,t\), before any arm value is substituted.

Define four column coefficients and two common coefficients by

\[
\boxed{
\begin{aligned}
S_0&=D_0,& S_1&=h(1+h)D_0,\\
S_3&=\rho_1D_0,& S_2&=h^{-2}(1+h)S_3,\\
C_1&=\frac{D_1-h^2D_0}{1-h},&
C_2&=\frac{D_2-S_2+hS_1}{1-h}.
\end{aligned}}
\tag{5}
\]

Set

\[
\begin{aligned}
C(u)&=uC_1+u^2C_2+u^3\rho_1C_1,\\
S(u)&=S_0+uS_1+u^2S_2+u^3S_3,\\
R(u)&=A(u)-C(u)-uS(u).
\end{aligned}
\tag{6}
\]

The full exact cone identity is

\[
\boxed{(A,B)=C(1,1)+R(1,h)+S(u,1).}
\tag{7}
\]

Indeed, (7) is equivalent to \(D=(1-h)C+(1-hu)S\). Its coefficients at \(u^0,u^1,u^2\) are exactly (5). The two remaining identities follow from (4); the symbolic certificate also checks all five directly. The same reciprocal calculation gives

\[
C_2=\rho_1C_2,\qquad
R_j=\rho_2R_{4-j}\quad(0\le j\le4).
\tag{8}
\]

Consequently positivity of only six polynomials is needed:

\[
\boxed{S_0,\ C_1,\ C_2,\ R_0=A_0,\ R_1=A_1-C_1-S_0,\ R_2=A_2-C_2-S_1.}
\tag{9}
\]

The common coefficient has zero first and last thermal layers. This choice and \(S_1=h(1+h)S_0\) are the new gauge; the signed Pieri subtraction itself is not used as a positivity induction.

## Polynomial and support

Every expression \(P\) in (9) has the exact rational form

\[
P=\frac{\displaystyle\sum_{j=0}^2\sum_k p_{jk}(a)h^kt^j}
{c_P h^{b_P}(h-1)^{r_P}},\qquad t=h^a.
\tag{10}
\]

The six numerator expressions and their denominator metadata are stored in [the exact certificate](ward_native_augmented_hook_cone_37.json). Their denominator data are

| \(P\) | \(c_P\) | \(b_P\) | \(r_P\) |
| --- | --- | --- | --- |
| \(S_0\) | 2 | 0 | 3 |
| \(C_1\) | 2 | 1 | 4 |
| \(C_2\) | 2 | 4 | 4 |
| \(R_0\) | 6 | 0 | 5 |
| \(R_1\) | 6 | 1 | 5 |
| \(R_2\) | 6 | 4 | 4 |

There are no actual poles in these expressions for integer \(a\ge4\). At \(h=0\), every exponent \(ja+k-b_P\) is nonnegative. At \(h=1\), the finite identities

\[
\sum_{j,k}p_{jk}(a)\binom{ja+k}{v}=0
\qquad(0\le v<r_P)
\tag{11}
\]

show that the numerator is divisible by \((h-1)^{r_P}\). Here the binomial is a polynomial in its argument; every equality in (11) is checked symbolically in \(a\). Thus all six expressions are polynomials. Their supports lie in \(0\le d\le2a-1\). More precisely, \(\deg S_0\le a\), \(\deg R_j\le2a-2\) for \(j=0,1,2\), and \(\deg C_i\le2a-1\). The reciprocal expressions in (6) and (8), including \(S_2\), therefore also have no negative powers for \(a\ge4\).

For example, the first primitive polynomial has the short positive expression

\[
\frac{S_0}{1+h}
=(a^2-1)+h^{a-1}
+\sum_{d=1}^{a-2}
\left[d(m+1)+\frac{(3m+4)(m+3)}2\right]h^d,
\qquad m=a-d-2.
\tag{12}
\]

The remaining five expressions have longer coefficient formulas; the next finite algebraic certificate covers all of them.

## Uniform coefficient certificate

For the rational representation (10), the exact coefficient formula is

\[
\boxed{
[h^d]P
=\frac{(-1)^{r_P}}{c_P}
\sum_{\substack{j,k\\d\ge ja+k-b_P}}
p_{jk}(a)
\binom{d-ja-k+b_P+r_P-1}{r_P-1}.
}
\tag{13}
\]

This formula contains finitely many terms, irrespective of arm length. Partition the complete degree interval for \(a\ge12\) as follows. In each parametrization, \(x,m\) are nonnegative integers.

| Degree region | Parametrization | Number of identities per primitive |
| --- | --- | --- |
| \(d=0,\ldots,6\) | \(a=12+m\), fixed \(d\) | 7 |
| \(7\le d\le a-4\) | \(a=11+x+m,\ d=7+x\) | 1 |
| \(d=a-3,\ldots,a+6\) | \(a=12+m,\ d=a+k\), \(-3\le k\le6\) | 10 |
| \(a+7\le d\le2a-5\) | \(a=12+x+m,\ d=19+2x+m\) | 1 |
| \(d=2a-4,\ldots,2a-1\) | \(a=12+m,\ d=2a+k\), \(-4\le k\le-1\) | 4 |

The lower-interval parametrization also contains the harmless extra point \(a=11,x=m=0\). On each region every summand in (13) is either always active or always absent. The script proves that assertion by expressing the appropriate inequality margin as a polynomial with nonnegative coefficients in \(x,m\). Formula (13) then becomes an ordinary polynomial in \(x,m\).

There are \(6\times23=138\) resulting coefficient identities. Of these, 137 have nonnegative coefficients in the ordinary monomial basis. The sole exception is \(R_2\) on the upper interval. Its complete positive Newton expansion is

\[
\begin{aligned}
[h^{19+2x+m}]R_2\big|_{a=12+x+m}
={}&x^2+23x+134\\
&+\frac{x^2+31x+224}{2}\binom m1\\
&+\frac{3x^2+87x+616}{2}\binom m2\\
&+(7x+97)\binom m3+10\binom m4.
\end{aligned}
\tag{14}
\]

Every coefficient in (14) is nonnegative for all integers \(x,m\ge0\). The other 137 polynomials are recorded in full in the JSON certificate. Each is obtained directly from (13), with no interpolation. Exact reconstruction of (14), the nonnegative coefficients of the other polynomials, and all active-shift inequalities are assertions in [the proof script](ward_native_augmented_hook_cone_37.py).

For the remaining finite bases \(4\le a\le11\), the same script substitutes \(t=h^a\) into the six full rational expressions, cancels exactly to polynomials, and records all their nonnegative coefficients. These finite bases join the region proof to cover every integer \(a\ge4\). They are not evidence extrapolated to larger arm length.

Equations (10)–(14) prove positivity of (9) at every geometric degree and every arm length. Equations (6)–(8) then prove positivity of all three complete cone coefficients. Restoring the positive factor \(G_a\) gives the cone for the original derivative vector.

## Endpoint consequence

Every \((a,2,1)\), \(a\ge4\), is nonrectangular and has size at least four. The [universal endpoint cone criterion](ward-native-universal-endpoint-cone-36.md) therefore applies to (7), using the complete denominator \(c_\lambda c'_\lambda/[(1-h)(1-u)]\). Its proof cancels the five cone factors against the actual corner and mixed hook factors, and leaves only positive geometric reciprocal factors. Thus \(\mathcal Q_{(a,2,1)}\ge_{\rm coeff}0\). Transposition exchanges \(h,u\) and the two derivative entries, proving the second family in (2).

No bath weight, determinant correction, or finite-rank condition is changed in this argument. The theorem adds a complete unbounded endpoint family to the established row, column, two-leg hook, two-row, and rectangle families. It does not close source degree five: size-seven endpoints such as \((4,3)\), \((4,1,1,1)\), and \((3,3,1)\) are not covered by this cone construction. The all-partition matching theorem, full two-layer boundary comparison, and original entropy proposition remain unresolved.

## Reproduction

Run from the repository root:

```sh
uv run --with sympy python research/n4-sym-index-dressed-entropy/work/ward_native_augmented_hook_cone_37.py
```

The completed execution proved the vector and reciprocal identities, six polynomial-cancellation certificates, 138 uniform coefficient identities, the one Newton-basis identity, and all eight small-arm bases. It wrote the complete JSON artifact. This is a new algebraic proof result, still subject to independent review; no separate broad recheck of the unchanged earlier endpoint results was performed.
