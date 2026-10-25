# A finite accessory target for the first required odd minority count

Date: 2026-10-25. The new [five-site norm theorem](finite-beta-two-minority-five-site-bloch-40.md) suggests a bounded next calculation for the actual midpoint fractions. With three minority roots, the stationary coefficient problem reduces to two accessory variables, while the full Bloch determinant reduces to the existing \(3\times3\) Schur complement. For the first new primitive pair \((n,k)=(3,5)\), the relative-cell algebra has dimension seven. Its determinant norm can therefore be represented without expanding a large elimination polynomial.

This is a structural reduction and feasibility result. No seven-state multiplication matrix, large resultant, Hurwitz table, or new spectral theorem is computed here. The [general coefficient pencil](finite-beta-quasipolynomial-bloch-pencil-38.md), [minority-size Schur reduction](finite-beta-two-minority-heun-schur-reduction-39.md), and [weighted cell count](finite-beta-varying-coupling-cell-continuation-35.md) are retained without changing their source or trace dimensions. The deduction awaits separate independent review.

## Two accessory equations

Let \(n=3\), \(l=k+3\), and use common root scaling to normalize

\[
A(z)=z^3+az^2+bz+1,
\qquad
B(z)=\sum_{j=0}^k c_jz^j,
\qquad c_k=1.
\]

Write \(A_0=A_3=1\), \(A_1=b\), \(A_2=a\), and set coefficients outside their ranges to zero. The coefficient of \(z^r\) in \(zE_\lambda(A,B)\) is exactly

\[
\sum_{i=0}^3
A_i\bigl[r(r-l)+\lambda(li-3r)\bigr]c_{r-i}=0,
\qquad 1\le r\le k+2.
\tag{1}
\]

For \(r=j+3\), the coefficient of \(c_j\) is

\[
U_j=(j-k)(j+3-3\lambda),
\qquad 0\le j<k.
\tag{2}
\]

It never vanishes for \(|\lambda|<1\). Starting at \(j=k-1\) and descending to zero, the exact recursion is

\[
\begin{aligned}
U_jc_j={}&-a\bigl[r(r-l)+\lambda(2l-3r)\bigr]c_{j+1}\\
&-b\bigl[r(r-l)+\lambda(l-3r)\bigr]c_{j+2}\\
&-\bigl[r(r-l)-3\lambda r\bigr]c_{j+3},
\qquad r=j+3.
\end{aligned}
\tag{3}
\]

Thus all coefficients of \(B\) are eliminated by a finite recursion with denominators known to be safe in the disk. The remaining two accessory equations are the \(r=1,2\) rows:

\[
\begin{aligned}
G_1(a,b,\lambda)={}&(k+2+3\lambda)c_1
+(k+2-k\lambda)b c_0=0,\\
G_2(a,b,\lambda)={}&2(k+1+3\lambda)c_2
+\bigl[2(k+1)-(k-3)\lambda\bigr]b c_1\\
&+2(k+1-k\lambda)a c_0=0.
\end{aligned}
\tag{4}
\]

After inserting (3) and clearing its explicit denominators, these are two polynomial equations in \(a,b\). At \(k=5\), they have weighted degrees seven and six before the constant-term normalization, with weights one and two for \(a,b\). This is a tractable two-variable stationary target; no roots of the degree-eight product polynomial need to be solved explicitly.

## Seven relative cell states

For \(|\lambda|<1\), the resonance argument from the weighted cell count implies that the homogeneous coefficient equations together with \(A(0)=0\) have only the coefficient origin. Using the gauge \(A(0)=1\) instead gives scheme length

\[
\frac{3(l-1)!}{3!k!}
=\frac{(k+1)(k+2)}2.
\tag{5}
\]

This is the same weighted complete-intersection calculation as for the product gauge, with a weight-three gauge equation replacing the weight-\(l\) one. It counts multiplicity and does not assume stationary nondegeneracy.

A common rotation by a cube root of unity preserves this gauge. If \(\omega^3=1\), it acts as

\[
(a,b,c_j)\longmapsto
(\omega a,\omega^2b,\omega^{k-j}c_j).
\tag{6}
\]

When \(3\nmid k\), this action is free on regular cells: a fixed cubic-rotation cell would have \(c_j=0\) unless \(j\equiv k\pmod3\), forcing \(c_0=0\). The latter is excluded in the disk. The invariant algebra therefore has length

\[
\frac{(k+1)(k+2)}6.
\tag{7}
\]

For \((n,k)=(3,5)\), the fixed-gauge length is twenty-one and the relative-cell length is seven. These seven states agree with the seven cyclic color words at zero coupling. If \(3\mid k\), the rotation action has a repeated-cell exception; such a fraction is not primitive with minority count three and must be treated with its lower-period blocks.

## Full Bloch target

For \((3,5)\), the coefficient domain still contains all eight directions

\[
\deg\alpha<3,\qquad \deg\beta<5.
\]

The exact Schur reduction eliminates the five \(\beta\)-directions using a nonzero triangular block and leaves a \(3\times3\) determinant. Both endpoint charts of the prior reduction remain necessary. The full determinant has

\[
\frac{\det H_\theta}{\det K}
=sP(s,\lambda),
\qquad s=\theta(1-\theta),
\qquad \deg_s P\le7.
\tag{8}
\]

The polynomial coefficient \(P\) is invariant under the common cubic rotation, so it is an element of the seven-dimensional relative-cell algebra. Its complete branch norm is the determinant of multiplication by \(P\) on that algebra:

\[
\mathcal N(s,\lambda)
=\det\bigl(m_{P(s,\lambda)}\bigr).
\tag{9}
\]

This is a \(7\times7\) algebraic matrix target with degree at most forty-nine in \(s\). No degree bound in \(\lambda\) is asserted here. The norm vanishes precisely when at least one relative cell has \(P=0\), with algebraic multiplicities retained. It does not select one word and discard the others. If a single physical word is preferred, its own \(3\times3\) Schur determinant remains the smaller branch-specific target.

The seven-state algebra in (9) concerns stationary branch labels, not particle directions. Each state still carries the complete eight-dimensional Bloch matrix in (8). A repeated physical period must additionally retain every primitive-frequency block. In particular, doubling this primitive cell produces both frequencies \(\theta/2\) and \((\theta+1)/2\), with one common acoustic translation mode at an endpoint.

## New parity obstacle

For two minority roots, root inversion preserves each zero-coupling relative word. That is why its individual determinant branches could be organized in \(u=\lambda^2\). With three minority roots, this need not hold.

At \((3,5)\), the seven cyclic gap words consist of

\[
(1,1,6),\quad (2,2,4),\quad (2,3,3),
\]

and two chiral pairs

\[
(1,2,5)\leftrightarrow(1,5,2),
\qquad
(1,3,4)\leftrightarrow(1,4,3).
\tag{10}
\]

Root inversion sends \(\lambda\) to \(-\lambda\), exchanges \(a,b\), and reverses these words. It also reflects the Bloch frequency, whose determinant is already invariant under \(\theta\mapsto1-\theta\). Therefore the complete norm (9) is even in \(\lambda\), but the determinant of an individual chiral branch need not be. Using \(u=\lambda^2\) branch by branch without tracking this permutation would lose part of the source cell family.

The adjacent word \((1,1,6)\) is reflection-invariant and remains a distinguished branch-specific target. What is still missing is a positivity or accretivity mechanism for its \(3\times3\) Schur complement, or for the seven-state multiplication matrix. The five-site positive Hurwitz table suggests this question but does not establish it. The bounded reduction above identifies that next target without an unbounded symbolic expansion.
