# Many-root inverse cut

Date: 2026-10-20. The two-root partial inverse-cut identity extends exactly to any number \(k\) of original roots. The full original-root Vandermonde square converts the clipped \(2k\)-node residue into \(k^2\) first divided differences with polynomial Vandermonde-cofactor coefficients. Consequently a genuine transverse angular cut has a uniform integrated total-variation bound using only the source and its first derivative in the inverse coordinate. Root collisions, color confluence, and a cut crossing a collision introduce no inverse gap in this bound.

The hypotheses remain substantive: the cut must be transverse to the actual real root integration variable, radial faces must have a common guard, and the full coupled amplitude must be holomorphic and pointwise bounded on the indicated tube. This is a one-inverse-cloud theorem; it does not make outgoing mixed captures or repeated inverse processing diagonal.

The local physical factorization is the one in [partial inverse cut](double-scalar-partial-inverse-cut.md), extended from two roots to \(k\). The unchanged full-source and outgoing-pole conventions are [inverse-anchor cloud](double-scalar-inverse-anchor-cloud.md).

## Actual local form

Let \(x=(x_1,\ldots,x_k)\in I^k\), where \(I\subset\mathbb R\) has length \(L>0\). After the common inverse-coordinate translation, write
\[
p(z)=\prod_{i=1}^{k}(z-x_i),
\qquad
\Delta(x)=\prod_{i<j}(x_j-x_i).
\tag{1}
\]
The two scalar colors give the nodes \(x_i+a,x_i-a\). Factor their actual simple poles and the quadratic zero of every original-root pair. On a common logarithmic chart the full local form is
\[
\boxed{
\omega(q;x)
=\frac{\Delta(x)^2H(q;x)}
{p(q-a)p(q+a)}\,dq.
}
\tag{2}
\]
Only holomorphic conversion factors have entered \(H\). It retains the original physical source, all other original and auxiliary slots, their interactions, measure conversions, and any positive-contour period already present. It need not factor across any of these variables.

The chosen tube must contain every inverse-root node being treated and exclude every other unremoved \(q\)-divisor. In particular, positive-auxiliary outgoing poles inside that tube cannot be hidden in \(H\).

## Polynomial cofactor identity

For distinct roots set
\[
w_i(x)=\frac{\Delta(x)}{p'(x_i)}
=(-1)^{k-i}\Delta(x_1,\ldots,\widehat{x_i},\ldots,x_k).
\tag{3}
\]
The second expression defines \(w_i\) polynomially even when roots coincide. Each \(w_iw_j\) has degree
\[
E=(k-1)(k-2),
\qquad
|w_iw_j|\le L^E
\quad(x\in I^k).
\tag{4}
\]
For clipping \(n\), put
\[
g(q;x)=n(\operatorname{Re}q)H(q;x).
\tag{5}
\]
Let \(S_n(x;a)\) be the sum of the actual residues of (2), each multiplied by its clipping weight. Then
\[
\boxed{
S_n(x;a)
=\sum_{i,j=1}^{k}w_i(x)w_j(x)
\frac{g(x_i+a;x)-g(x_j-a;x)}
{x_i-x_j+2a}.
}
\tag{6}
\]
Every quotient is a first divided difference of the **same** coupled clipped source.

The proof is the elementary exact product
\[
\frac1{p(q-a)p(q+a)}
=\sum_{i,j}
\frac1{p'(x_i)p'(x_j)}
\frac1{(q-x_i-a)(q-x_j+a)}.
\tag{7}
\]
For each pair, summing its two weighted residues gives the divided difference in (6). Multiplication by the original \(\Delta^2\) gives the polynomial coefficient \(w_iw_j\). No absolute residue estimate or source specialization is used.

For \(k=2\), \(w=(-1,1)\), so (6) is exactly the four first divided differences of partial-inverse-cut (8). For \(k=3\),
\[
w=(x_3-x_2,\,-(x_3-x_1),\,x_2-x_1),
\tag{8}
\]
and the six-node cloud becomes nine first divided differences with quadratic coefficients.

Coincident nodes use the inherited divided-difference or distributional continuation of (6). The coefficients themselves have no root or color denominator. The complete sum is kept when taking subsequent residues; individual cofactor terms need not retain all zeros of the original expression.

## Transverse total-variation bound

Assume on a convex guarded \(q\)-tube containing all joining segments that
\[
\sup|H|\le M_0,\qquad
\sup|\partial_qH|\le M_1.
\tag{9}
\]
These are pointwise bounds in the original roots and all passive parameters. Write
\[
V_n=\operatorname{TV}(n),\qquad
N_n=\|n\|_\infty.
\tag{10}
\]
Then
\[
\boxed{
\int_{I^k}|S_n(x;a)|\,d^kx
\le
(2k^2-k)L^{(k-1)^2}V_nM_0
+k^2L^{(k-1)^2+1}N_nM_1.
}
\tag{11}
\]
The bound is uniform in the complex color shift \(a\), including confluence and a collision at the cut.

For completeness, split each difference as
\[
n(\operatorname{Re}A)H(A)-n(\operatorname{Re}B)H(B)
=[n(\operatorname{Re}A)-n(\operatorname{Re}B)]H(A)
+n(\operatorname{Re}B)[H(A)-H(B)].
\tag{12}
\]
The second term divided by \(A-B\) is bounded by \(N_nM_1\). For \(i=j\), integrate the first term in \(x_i\), using
\(\int|n(t+\alpha)-n(t+\gamma)|dt\le|\alpha-\gamma|V_n\)
and \(|2\operatorname{Re}a|\le|2a|\). This gives
\[
L^{k-1}V_nM_0+L^kN_nM_1.
\tag{13}
\]
For \(i\ne j\), integrate first in \((x_i+x_j)/2\), then in \(x_i-x_j\). The ratio
\[
\frac{|x_i-x_j+2\operatorname{Re}a|}
{|x_i-x_j+2a|}\le1
\tag{14}
\]
gives
\[
2L^{k-1}V_nM_0+L^kN_nM_1.
\tag{15}
\]
Multiply by \(L^E\), sum the \(k\) diagonal and \(k(k-1)\) off-diagonal terms, and obtain (11). No derivative in an original-root coordinate is taken.

At \(k=2\), (11) is \(6LV_nM_0+4L^2N_nM_1\), exactly the earlier estimate. At \(k=3\), it is \(15L^4V_nM_0+9L^5N_nM_1\). An inherited Weyl or sector factor multiplies both sides unchanged; no new factorial normalization is introduced.

For an angular interval translated by \(h\), \(n=\mathbf1_{[A,B]}-\mathbf1_{[A+h,B+h]}\) has \(N_n\le1\), \(V_n\le4\). Its four signed endpoint measures remain in the limiting current. The proof requires that the argument of \(n\) changes along the actual real original-root integration direction. It does not apply after replacing that integration by an unproved complex trace section.

## Radial and mixed scope

A radial color selector is different. If it assigns weight one to every \(x_i+a\) and zero to every \(x_i-a\), then for \(H=1\), (6) gives
\[
S_+
=\frac1{2a}\sum_iw_i^2
+\sum_{i<j}
\frac{4a\,w_iw_j}{4a^2-(x_i-x_j)^2}.
\tag{16}
\]
For separated real roots and \(a=i\varepsilon\to0\), the first term is nonzero and of order \(1/\varepsilon\). Such a selector is not \(n(\operatorname{Re}q)\) transverse to the real root line. The many-root Vandermonde identity does not remove that radial obstruction.

Likewise, if an outgoing pole generated by a positive auxiliary enters the \(q\)-tube, hypothesis (9) fails until its actual mixed residue and endpoint incidence are retained. Equation (6) does not eliminate those terms. After one inverse cloud is processed, its cofactor expansion must not be reused as though a fresh full \(\Delta(x)^2\) were available for every subsequent inverse variable. Mutual inverse interactions and the common source still belong to the multi-inverse current.

The concrete result is therefore exact and local: one complete \(k\)-root inverse cloud under a genuinely transverse cut has polynomial cofactor coefficients and the uniform bound (11), with the full source retained. The remaining issues are the actual radial guard, pointwise source input, and mixed outgoing or multi-inverse reassembly.
