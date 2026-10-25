# Two-row cross-dilation cone

Date: 2026-10-25. Batch 41. The positive insertion reserve from batch 40 proves that every nonprimitive two-row vector remains in the integral positive cone after the cross-dilation \(u\mapsto hu\). This is an unbounded closure theorem for shifted branches of a potential three-row recursion. It is not a three-row cone theorem. The one-step shift is the largest shift that can hold uniformly for all nonprimitive two-row shapes: \((2,1)\) obstructs every \(u\mapsto h^Lu\) with \(L\ge2\).

## Input and statement

Write \([r]=[r]_h\), and use the generators

\[
e=(1,1),\qquad r=(1,h),\qquad s=(u,1).
\]

For \(a\ge b\ge1\), let \(d=a-b\), and retain the notation of the [two-row insertion-reserve theorem](ward-native-two-row-insertion-reserve-40.md):

\[
K=[d]![b]!,\qquad
N=U_{d,b-1},\qquad Z=Z_{d,b}\in\mathbb Z_{\ge0}[h,u].
\tag{1}
\]

Outside the primitive column \((a,b)=(1,1)\), that theorem gives

\[
\begin{aligned}
V_{a,b}&=W(1,h)+G(u h^{a-1},1),\\
G&=KN,\\
W&=\frac{K}{1+h}\bigl((1+u)[a]N+Z\bigr).
\end{aligned}
\tag{2}
\]

If \(b\ge2\) or \(d\ge2\), set

\[
\Gamma=\frac{K}{1+h}\in\mathbb Z_{\ge0}[h].
\tag{3}
\]

Positivity in (3) comes from omitting a literal \([2]\) factor from \([d]![b]!\). Put \(N^\uparrow=N(h,hu)\) and \(Z^\uparrow=Z(h,hu)\). Then

\[
\boxed{
\begin{aligned}
C^\uparrow&=\Gamma(1+h^2u)[a]N^\uparrow,\\
R^\uparrow&=\Gamma Z^\uparrow,\\
S^\uparrow&=\Gamma h(1+h^{a-1})N^\uparrow
\end{aligned}}
\tag{4}
\]

are integral positive polynomials, and

\[
\boxed{
V_{a,b}(h,hu)
=C^\uparrow(1,1)+R^\uparrow(1,h)+S^\uparrow(u,1).
}
\tag{5}
\]

The remaining nonprimitive two-row shape is \((2,1)\). It has the direct integral decomposition

\[
\boxed{
V_{2,1}(h,hu)
=(1+h^2u)(1,1)+h(u,1).
}
\tag{6}
\]

Thus every two-row shape with \(a\ge2\) satisfies (5). A row is independent of \(u\), so rows also remain positive under this substitution.

## Reserve conversion

The entire proof is the following polynomial vector identity:

\[
\boxed{
(1+hu)[a](1,h)
+(1+h)(u h^a,1)
=(1+h^2u)[a](1,1)
+h(1+h^{a-1})(u,1).
}
\tag{7}
\]

It follows by comparing both entries and using
\((1-h)[a]=1-h^a\). Substituting \(u\mapsto hu\) in (2) gives

\[
V_{a,b}(h,hu)
=\Gamma Z^\uparrow(1,h)
+\Gamma N^\uparrow
\left((1+hu)[a](1,h)+(1+h)(u h^a,1)\right).
\tag{8}
\]

Apply (7) to obtain (4)--(5). Each coefficient is positive by construction. At \((2,1)\), the reserve theorem has \(N=1\), \(Z=0\), and \(K=1\); the factors \([a]=1+h\) and \(1+h^{a-1}=1+h\) cancel explicitly and give (6).

This is why the quantitative reserve in batch 40 matters. An arbitrary positive cone cannot simply be substituted into \(u\mapsto hu\), because its column generator becomes \((hu,1)\). Here the prescribed row reserve in (2) converts that displaced generator through (7), and the untouched surplus becomes \(R^\uparrow\).

An equivalent elementary reserve identity is

\[
(1+hu)(1,h)+(1+h)(hu,1)
=(1+h^2u)(1,1)+2h(u,1).
\tag{9}
\]

The averaged cone from batch 40 has exactly the row-to-column reserve needed to use (9). Equation (7) packages the cancellation without introducing any half-integral coefficients.

## Sharp uniform limitation

Every positive cone forces, after setting \(u=1\),

\[
\boxed{
R(h,1)=\frac{A(h,1)-B(h,1)}{1-h}
\in\mathbb R_{\ge0}[h].
}
\tag{10}
\]

For the primitive column,
\(V_{1,1}(h,hu)=(hu,1)\), this quotient is \(-1\). The exception in the theorem is therefore necessary.

For any integer \(L\ge2\),

\[
V_{2,1}(h,h^Lu)
=\bigl(1+h^Lu+h^{L+1}u,\ 1+h+h^{L+1}u\bigr).
\]

Consequently its forced quotient in (10) is

\[
\boxed{
\frac{h^L-h}{1-h}=-h[L-1]<_{\mathrm{coeff}}0.
}
\tag{11}
\]

Thus no positive cone exists for these vectors. Adding any polynomial multiple of \((1,1)\) leaves (10) unchanged, so diagonal reserve alone cannot repair this obstruction. This gives a uniform failure for every shift exponent \(L\ge2\), without a coefficient scan.

## Transpose and scope

Native transposition exchanges the two vector entries and the parameters. Therefore the theorem also proves an integral positive cone for

\[
V_\lambda(hu,u)
\]

whenever \(\lambda\) has at most two columns and is not the primitive row \((2)\); elementary shapes are interpreted through the transposed statements above.

The result supplies a positive replacement rule for one parameter-shifted two-row branch. To obtain a genuine three-row theorem, a recursion or bridge must still express that three-row vector through these shifted branches with compatible nonnegative coefficients and controlled subtraction. Equations (10)--(11) also specify which stronger uniform shift rule is impossible. No endpoint enumeration or numerical test is used.

The companion [three-row augmented-family theorem](ward-native-three-row-a31-cone-41.md) now proves the full cone for every \((a,3,1)\), \(a\ge3\), using an explicit reciprocal gauge and exact coefficient-region identities. That separate result does not establish a cone for each intermediate bridge piece or for arbitrary \((a,b,1)\); the structural distinctions above remain necessary.
