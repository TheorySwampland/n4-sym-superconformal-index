# Positive cumulative rank-two transfer

Date: 2026-10-23. Batch 34. The native rank-two Jacobi weights have positive cumulative sums at every height, despite negative individual Taylor coefficients. Their adjacent bath weights have an exact difference with the same factor \(u-h\). These identities retain the determinant layer and give a finite summation-by-parts formula for each complete first-source thermal coefficient. The remaining signed term is explicit.

## Cumulative Jacobi weight

Use
\[
F_a=\frac{(1-h^a)(1-u^2h^{a-1})}
{(1-uh^a)(1-uh^{a-1})},\qquad a\ge1,\qquad F_0=0.
\tag{1}
\]
The elementary difference is
\[
F_a=1+\frac{(u-h)(1-u)h^{a-1}}
{(1-uh^{a-1})(1-uh^a)}.
\tag{2}
\]
Telescoping the reciprocal factors in (2) gives, for every \(D\ge1\),
\[
\sum_{a=1}^D F_a=D+[D]_h\frac{u-h}{1-uh^D}.
\tag{3}
\]
After dividing by \(1-h\), the complete expression is positive:
\[
\boxed{
C_D:=\frac1{1-h}\sum_{a=1}^D F_a
=\sum_{j=0}^{D-1}(D-j)h^j+
\frac{u[D]_h[D+1]_h}{1-uh^D}
\in\mathbb Z_{\ge0}[[h,u]].
}
\tag{4}
\]
Set \(C_0=0\). To verify positivity directly, the constant coefficient in \(u\) of (3) divided by \(1-h\) is the first polynomial in (4). The coefficient of \(u^b\), \(b\ge1\), is
\([D]_h[D+1]_h h^{D(b-1)}\).

For example,
\[
\frac{F_1+F_2}{1-h}=2+h+
\frac{u(1+h)(1+h+h^2)}{1-uh^2}.
\tag{5}
\]
The negative \(hu^2\) term in \(F_2\) is included in this cancellation.

## Prefix source trace

Let \(T\) be the native ultraspherical Jacobi matrix,
\(TP_d=P_{d+1}+F_dP_{d-1}\). Then
\[
(T^2)_{dd}=F_d+F_{d+1}.
\]
Consequently every finite prefix has the exact positive trace
\[
\boxed{
\frac1{1-h}\sum_{d=0}^D(T^2)_{dd}=C_D+C_{D+1}.
}
\tag{6}
\]
The same is true for the first normalized Hermite source:
\[
\frac1{1-h}\sum_{d=0}^D
\bigl(H_2(T\mid h)\bigr)_{dd}
=C_D+C_{D+1}-(D+1)\ge_{\mathrm{coeff}}0.
\tag{7}
\]
Indeed, the constant-in-\(u\) polynomial in (7) is
\[
D+\sum_{j=1}^{D-1}(2D+1-2j)h^j+h^D
\quad(D\ge1),
\]
and every positive \(u\)-coefficient comes from (4). At \(D=0\), (7) is \(u(1+h)/(1-uh)\). These are prefix traces of the full Jacobi matrix: paths are permitted to rise above the endpoint cutoff.

## Adjacent complete bath weights

For a bath partition \((a,b)=(b+d,b)\), retain
\[
w_{b,d}=
\frac1{(h;h)_b}
\prod_{e=b}^{b+d}\frac1{1-uh^e}
\prod_{e=b+d}^{\infty}\frac1{1-u^2h^e}.
\tag{8}
\]
The neighboring outer partition is \((a+1,b-1)\), with \(b\ge1\). Cancelling common products gives
\[
\frac{w_{b,d}}{w_{b-1,d+2}}
=\frac{(1-uh^{b-1})(1-uh^{b+d+1})}
{(1-h^b)(1-u^2h^{b+d})}.
\]
Hence
\[
\boxed{
w_{b-1,d+2}-w_{b,d}
=w_{b-1,d+2}
\frac{(u-h)h^{b-1}(1-uh^{d+1})}
{(1-h^b)(1-u^2h^{b+d})}.
}
\tag{9}
\]
The factor \(u-h\) prevents ordering adjacent bath weights coefficientwise. Formula (9) is kept intact, including the remaining numerator factor.

## Complete thermal summation by parts

Fix thermal degree \(n\), and put \(d_j=n-2j\), \(w_j=w_{j,d_j}\), \(0\le j\le\lfloor n/2\rfloor\). The actual first-source coefficient is
\[
[q^n]\mathcal S_{2,1}
=\sum_j w_j(F_{d_j}+F_{d_j+1}).
\tag{10}
\]
The intervals \(\{d_j,d_j+1\}\), with \(F_0=0\), cover every integer from \(1\) through \(n+1\) exactly once. Applying finite summation by parts gives
\[
\boxed{
\frac{[q^n]\mathcal S_{2,1}}{1-h}
=w_0C_{n+1}
+\sum_{j=1}^{\lfloor n/2\rfloor}
(w_j-w_{j-1})C_{n-2j+1}.
}
\tag{11}
\]
All bath partitions and both source directions remain included.

The cumulative factors in (11) are positive, but the differences are signed by (9). The positive identities (4), (6), and (7) therefore do not prove positivity of the complete weighted coefficient. A further cancellation must combine the \(u-h\) differences with the cumulative kernels; replacing them by absolute values would lose the neighboring-bath mechanism.
