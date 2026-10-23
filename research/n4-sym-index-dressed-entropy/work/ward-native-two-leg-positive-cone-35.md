# Two-leg positive cone

Date: 2026-10-23. Batch 35. Every second-thermal endpoint kernel of shape \((a,1,1)\), and every transpose of such a hook, is coefficientwise nonnegative. An explicit positive three-generator expression for the complete degree-two derivative vector closes this family without proving the four remaining inequalities from the earlier, stronger coefficient criterion. The arm length is unrestricted, and all hook factors are retained.

## Statement

Use the transformed polynomial and full endpoint kernel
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
\boxed{
\mathcal Q_{(a,1,1)},\ \mathcal Q_{(3,1^{a-1})}
\in\mathbb Z_{\geq0}[[h,u]]\qquad(a\geq2).
}
\tag{1}
\]
The case \(a=2\) was already covered by the transposed one-leg theorem; the construction below treats every \(a\geq3\). Together with the established row, column, and one-leg results, this proves the complete endpoint kernel for every hook \((a,1^b)\) satisfying
\[
\boxed{\min\{a-1,b\}\leq2.}
\tag{2}
\]
Nonhook shapes remain in the full endpoint sum, so no all-source or source-degree-three packet theorem follows from (2) alone.

## Cone criterion

The criterion in [the hook transposition note](ward-native-hook-transposition-cone-35.md) says that an exact expression
\[
(A,B)=C(1,1)+R(1,h)+S(u,1),\qquad
C,R,S\in\mathbb Z_{\geq0}[h,u]
\tag{3}
\]
suffices for a mixed hook of size at least four. The quadratic numerator becomes
\[
\begin{aligned}
&2(1-h)(1-u)C^2
+(1-h^2)(1-hu)R^2
+(1-u^2)(1-hu)S^2\\
&\qquad+2(1-h)(1-u)(1+h)CR
+2(1-h)(1-u)(1+u)CS.
\end{aligned}
\tag{4}
\]
The \(RS\) term is exactly zero. Each scalar factor cancels positively against the complete hook denominator. The construction below is an algebraic certificate and does not assume that the particular permutation matching proposed in the linked note has been proved.

## Uniform positive coefficient

Fix \(a\geq3\), and put
\[
c=1+h,\qquad
\Gamma_a=\prod_{j=3}^{a-1}[j]_h,\qquad E=[a-2]_h,
\]
\[
T_1=\sum_{k=0}^{a-1}(a-k)h^k,\qquad
T_2=\sum_{k=0}^{a-1}(k+1)h^k,\qquad
M=T_1+ah[a-3]_h-hE.
\tag{5}
\]
Here \([0]_h=0\). The polynomial \(M\) is positive, since
\[
M=T_1+(a-1)h[a-3]_h-h^{a-2},
\]
and the coefficient of \(h^{a-2}\) in \(T_1\) is two. Define
\[
\boxed{
\begin{aligned}
C&=\Gamma_ac(E+Mu+T_2u^2),\\
S&=\Gamma_ac\bigl((a-1)+h^{a-2}
+ah^{a-2}u+ah^{a-1}u^2\bigr).
\end{aligned}}
\tag{6}
\]
The remaining coefficient is
\[
\boxed{R=\Gamma_a(r_0+r_1u+r_2u^2+r_3u^3),}
\tag{7}
\]
where
\[
\begin{aligned}
r_0={}&\binom a2-1
+\sum_{k=1}^{a-3}\left(\binom{a-k+1}{2}-2\right)h^k
+2h^{a-2}+h^{a-1},\\
r_1={}&\frac{a(a-3)}2+1
+\sum_{k=1}^{a-3}
\left(\frac{a(a-5)-k(k-1)}2+2\right)h^k\\
&+(a-2)h^{a-2}+(a-1)h^{a-1},\\
r_2={}&a-1
+\sum_{k=1}^{a-3}\frac{(k+1)(2a-k-2)}2h^k
+\frac{a(a-3)}2(h^{a-2}+h^{a-1}),\\
r_3={}&\sum_{k=0}^{a-2}\binom{k+2}{2}h^k
+\binom a2h^{a-1}.
\end{aligned}
\tag{8}
\]
All coefficients are integers. Positivity is immediate except possibly for the middle sum in \(r_1\). That sum is empty at \(a=3\). For \(a\geq4\), its coefficient decreases with \(k\), and its minimum at \(k=a-3\) is \(a-4\). Thus (6)--(8) are positive uniformly in \(a\).

## Exact vector identity

The vertical-Pieri calculation already gives
\[
A=\Gamma_a\alpha(u),\qquad
B=\Gamma_a(h\alpha(u)+cw(u)),
\tag{9}
\]
where
\[
w(u)=a+(a-h[a]_h)u+([a]_h-ah^a)u^2-ah^au^3.
\tag{10}
\]
The four coefficients of \(\alpha(u)\) are recorded explicitly in [the two-leg initial note](ward-native-second-thermal-two-leg-initial-34.md#cubic-coefficient-and-normalization). Equation (9) is an exact unbounded-arm identity from Pieri.

It suffices to prove
\[
B-hA=(1-h)C+(1-hu)S,\qquad R=A-C-uS.
\tag{11}
\]
Divide the first equality by \(\Gamma_ac\), and set
\[
s_0=(a-1)+h^{a-2},\qquad s_1=ah^{a-2},\qquad s_2=ah^{a-1}.
\]
The four coefficients on its right are
\[
\begin{aligned}
(1-h)E+s_0&=a,\\
(1-h)M+s_1-hs_0&=a-h[a]_h,\\
(1-h)T_2+s_2-hs_1&=[a]_h-ah^a,\\
-hs_2&=-ah^a.
\end{aligned}
\tag{12}
\]
These follow from
\[
(1-h)T_1=a-h[a]_h,\qquad
(1-h)T_2=[a]_h-ah^a
\]
and the finite geometric sums. Thus (12) equals (10). Substituting the explicit \(\alpha_i\) into the second equality in (11) yields exactly (8), proving the full cone identity.

The choice \(E=[a-2]_h\) reallocates the common component while preserving the vector, using the dependence
\[
(1-hu)(1,1)=(1-u)(1,h)+(1-h)(u,1)
\]
among the three generators. The subtraction in vertical Pieri is not treated as a positive recursion: positivity is established after the new coefficients (6)--(8) are written explicitly.

## Complete denominator and scope

For \(\lambda=(a,1,1)\), the full denominator is
\[
\begin{aligned}
\frac{c_\lambda c'_\lambda}{(1-h)(1-u)}
={}&(h;h)_{a-1}(u;u)_2
(1-h^{a-1}u^3)(1-h^au^2)\\
&\times(1-hu)\prod_{j=1}^{a-2}(1-h^ju).
\end{aligned}
\tag{13}
\]
It contains all pure and mixed factors required by (4). Canceling them leaves positive numerators and geometric reciprocal denominators. This proves \(\mathcal Q_{(a,1,1)}\geq0\) for every \(a\geq3\). Conjugation exchanges \(h,u\) and the two derivative coefficients, proving the transpose. The earlier one-leg theorem supplies \(a=2\), establishing (1).

This is positivity of the actual complete endpoint kernel. It does not assert positivity of the four unresolved middle coefficients of \(K/((1-u)(1-hu)(h;h)_{a-1})\) in the earlier sufficient criterion. Those stronger inequalities are no longer needed for this theorem because the cone calculation uses all factors in (13).

The general positive cone for unrestricted \(a,b\), arbitrary nonhook endpoints, the all-source second thermal coefficient, and the complete generic packet remain open. No finite coefficient scan was used.
