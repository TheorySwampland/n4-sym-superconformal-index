# Three-row first-column projection

Date: 2026-10-25. Batch 41. The finite three-variable determinant shift gives an exact alternating Schur projection of the degree-three derivative for every three-row shape. For \((a,b,1)\), its right-hand side is entirely a known two-row Hilbert polynomial. The degree-two cone still depends on an additional middle component. A positive reciprocal element in the kernel of the new projection shows why that unmeasured component cannot be assumed cone-positive.

## Degree-three identity

Let \(\lambda=(a,b,c)\), where \(a\ge b\ge c\ge1\), and let \(n=a+b+c\). Define

\[
\partial_{p_1}^{n-3}\mathsf H_\lambda
=X_\lambda s_3+Y_\lambda s_{21}+Z_\lambda s_{111}.
\tag{1}
\]

The derivative coefficients and Hilbert polynomial are

\[
A_\lambda=X_\lambda+Y_\lambda,\qquad
B_\lambda=Y_\lambda+Z_\lambda,\qquad
F_\lambda=X_\lambda+2Y_\lambda+Z_\lambda.
\tag{2}
\]

With \([c]=[c]_h\), the exact first-column formula is

\[
\boxed{
Z_\lambda-hY_\lambda+h^2X_\lambda
=[c](1-h^a u^2)(1-h^b u)
F_{(a-1,b-1,c-1)}.
}
\tag{3}
\]

Zero parts on the right are omitted. In particular,

\[
\boxed{
Z_{(a,b,1)}-hY_{(a,b,1)}+h^2X_{(a,b,1)}
=(1-h^a u^2)(1-h^b u)F_{(a-1,b-1)}.
}
\tag{4}
\]

The smaller Hilbert polynomial in (4) is covered by the positive two-row path formula from batch 40. The two displayed binomials retain their signs; (3)--(4) are exact projection identities, not coefficientwise positivity assertions for their right-hand sides.

## Normalization proof

The native degree-three basis has Schur coefficient columns

\[
\begin{array}{c|ccc}
 &s_3&s_{21}&s_{111}\\ \hline
\mathsf H_3&1&h+h^2&h^3\\
\mathsf H_{21}&u&1+hu&h\\
\mathsf H_{111}&u^3&u+u^2&1.
\end{array}
\tag{5}
\]

These follow directly from the integral-form normalization
\(\mathsf H_\nu=J_\nu[X/(1-u);h,u]\); the last row is also the native transpose of the first. Write

\[
\partial_{p_1}^{n-3}\mathsf H_\lambda
=\alpha\mathsf H_3+\beta\mathsf H_{21}
+\gamma\mathsf H_{111}.
\tag{6}
\]

The functional with Schur coefficient vector \((h^2,-h,1)\) annihilates the first two columns of (5), and its value on the last is

\[
1-hu-hu^2+h^2u^3=(1-hu)(1-hu^2).
\tag{7}
\]

The [first-column extension proved in batch 39](ward-native-two-row-difference-reduction-39.md) gives

\[
\gamma
=\frac{(1-h^a u^2)(1-h^b u)(1-h^c)}
{(1-h)(1-hu)(1-hu^2)}
F_{(a-1,b-1,c-1)}.
\tag{8}
\]

For clarity, (8) is obtained by native adjunction followed by the finite-variable shift
\(e_3P_\mu=P_{\mu+(1,1,1)}\) in three variables. The numerator is the exact ratio \(c'_\lambda/c'_{\lambda-(1,1,1)}\), while the denominator is \(c'_{111}\). The native scalar product and derivative normalization are the same as in batch 39; no factorial is inserted.

Multiplication of (8) by (7) cancels the two nontrivial denominator factors, and
\((1-h^c)/(1-h)=[c]\). This proves (3).

## Middle projection

Put

\[
L_\lambda=Z_\lambda-hY_\lambda+h^2X_\lambda,\qquad
T_\lambda=Y_\lambda-h(1+h)X_\lambda.
\tag{9}
\]

The degree-two difference is exactly

\[
\boxed{
B_\lambda-hA_\lambda=L_\lambda+T_\lambda.
}
\tag{10}
\]

Thus column removal determines \(L_\lambda\), but the required cone difference still contains \(T_\lambda\). In native-basis coefficients (6),

\[
\begin{aligned}
L_\lambda
&=(1-hu)(1-hu^2)\gamma,\\
T_\lambda
&=(1-h^2u)\beta+
\bigl(u+u^2-h(1+h)u^3\bigr)\gamma,\\
B_\lambda-hA_\lambda
&=(1-h^2u)\beta
 +(1-hu)(1+u+u^2)\gamma.
\end{aligned}
\tag{11}
\]

The remaining \(\beta\) is not fixed by (8).

There is a useful ordinary-basis form of this distinction:

\[
\boxed{
P_{21}
=e_1e_2-\frac{(1-h)(1+u+u^2)}{1-hu^2}\,e_3.
}
\tag{12}
\]

The \(e_3\) term in a projection against \(\lambda\) is determined by the three-variable determinant shift. The \(e_1e_2\) term retains the independent middle projection. Equation (12) also makes clear why replacing the first-column calculation by a degree-three basis change does not remove the missing term.

Even knowledge of both \(F_\lambda\) and \(L_\lambda\) leaves one algebraic direction unmeasured. The polynomial vector

\[
\boxed{
(\delta X,\delta Y,\delta Z)
=\bigl(h+2,\ h^2-1,\ -h-2h^2\bigr)Q
}
\tag{13}
\]

has \(\delta F=\delta L=0\) for every polynomial \(Q\), while its degree-two derivative changes by

\[
\boxed{
(\delta A,\delta B)=[3]_h Q(1,-1).
}
\tag{14}
\]

Positivity of the full Schur coefficients can restrict such a perturbation, but the two projection values themselves do not determine the cone difference.

## Positive kernel obstruction

The obstruction is stronger than a dimension count. Fix integers \(H,U\ge1\), and consider the formal degree-three Schur polynomial with coefficient vector

\[
\boxed{
(X_0,Y_0,Z_0)
=\bigl(1,\ h+h^{H-1}u^U,\ h^Hu^U\bigr).
}
\tag{15}
\]

All coefficients are nonnegative. It lies in the kernel of the alternating projection:

\[
h^2X_0-hY_0+Z_0=0.
\tag{16}
\]

It also has the same form of reciprocal symmetry as a native degree-three vector,

\[
X_0(h,u)=h^Hu^UZ_0(h^{-1},u^{-1}),\qquad
Y_0(h,u)=h^Hu^UY_0(h^{-1},u^{-1}),
\tag{17}
\]

and its specialization at \(h=u=1\) is \((1,2,1)\), the regular \(S_3\) Schur multiplicity vector.

Nevertheless its degree-two derivative has

\[
\begin{aligned}
A_0&=1+h+h^{H-1}u^U,\\
B_0&=h+h^{H-1}u^U+h^Hu^U.
\end{aligned}
\]

Every positive cone would force

\[
S(1,u)=\frac{B_0(1,u)-A_0(1,u)}{1-u}.
\]

For (15) this is

\[
\boxed{
S(1,u)=\frac{u^U-1}{1-u}
=-(1+u+\cdots+u^{U-1}),
}
\tag{18}
\]

which is impossible. In particular the unmeasured kernel is not carried automatically into the positive cone by differentiation.

This formal vector is not asserted to be a native Macdonald derivative, and (18) is not a counterexample for a three-row partition. Its precise role is to rule out a proposed inference: first-column projection, Schur positivity, reciprocal symmetry, and regular multiplicity do not by themselves make an arbitrary remaining kernel contribution cone-positive. A native structural constraint on the middle component is still needed.

## Usable closure and remaining task

A complementary batch-41 result supplies [an explicit integral cone for every shifted nonprimitive two-row vector \(V_{a,b}(h,hu)\)](ward-native-two-row-cross-dilation-cone-41.md). It uses the quantitative insertion reserve, so it is stronger than substituting into an arbitrary positive cone. That theorem can be applied if a genuine three-row recursion expresses the middle contribution in terms of these shifted vectors with nonnegative coefficients and controlled subtraction.

Equations (3)--(4), (10)--(14), and the obstruction (18) are the results of this note. No new three-row positive cone, complete source order, or entropy conclusion is claimed. No endpoint enumeration or numerical test is used.
