# Source debit for weighted Littlewood crossing

The enlarged Littlewood source retains a useful weight on its crossing shape, but that weight is \((QU)^{(i-r)_+}\), not \((QU)^i\), at balanced source degree \(r\) and homological degree \(i\). The correction is necessary already at \(N=1,r=2\). Nevertheless the sum of these corrected weights over all crossing shapes has arbitrarily small universal exponential growth in \(r\), with a rank-independent background. Thus a separate exponential count such as \(14^r\) is unnecessary if a fixed-shape residual operator estimate can be proved. That residual estimate remains open. The deductions below have not received independent review.

## Degree constraint

Use the enlarged complex and the matrices \(\Phi_{N,r}\), \(\widetilde\Phi_{N,r}\) from [the enlarged-source note](ward-node-enlarged-littlewood-source.md). Its four odd generator spaces have parameter weights and source bidegrees

\[
\begin{array}{c|c|c}
\text{odd space}&(q,u)\text{-degree}&(F,G)\text{-degree}\\ \hline
V^*\otimes V&(1,1)&(0,0)\\
F\otimes V&(0,1)&(1,0)\\
V^*\otimes G&(1,0)&(0,1)\\
F\otimes G&(0,0)&(1,1).
\end{array}
\tag{1}
\]

Consider a complex term of homological degree \(i\) and balanced source degree \((r,r)\). Let \(a,b,c,d\) count its odd generators in the four rows of (1). Then

\[
i=a+b+c+d,\qquad b+d\le r,\qquad c+d\le r.
\tag{2}
\]

The remaining even generators have nonnegative parameter degree. Therefore its parameter bidegree \((A,B)\) satisfies

\[
A\ge a+c=i-(b+d)\ge i-r,\qquad
B\ge a+b=i-(c+d)\ge i-r.
\tag{3}
\]

The differential preserves both parameter and source degree, so the same restriction holds for homology:

\[
\boxed{\qquad
A,B\ge(i-r)_+.
\qquad}
\tag{4}
\]

No restriction on the endpoint lengths is used. This matters because the enlarged endpoint partitions can have length greater than \(N\).

Equivalently, in the branching formula of the enlarged-source note, a nonzero degree-\(i\) summand has

\[
|\eta|,|\zeta|\ge(i-r)_+.
\tag{5}
\]

For a crossing Young diagram \(\theta\), the modification rule gives \(i=|\theta|\). Let \(B^\theta_{N,r}(q,u)\) denote the nonnegative contribution to the total-homology matrix \(\widetilde\Phi_{N,r}\) from all endpoint labels with that crossing diagram. Then there is a coefficientwise nonnegative matrix series \(R^\theta_{N,r}\) such that

\[
\boxed{\qquad
B^\theta_{N,r}(q,u)
=(qu)^{(|\theta|-r)_+}R^\theta_{N,r}(q,u).
\qquad}
\tag{6}
\]

Equation (6) is only a divisibility assertion; it gives no operator bound on the residual matrix.

## Necessary debit

Take \(N=1,r=2\) and endpoint labels

\[
\lambda=\mu=(1,1),\qquad \eta=\zeta=\varnothing.
\tag{7}
\]

The modification removes the two-box column from each endpoint. Its widths are both one, so

\[
\tau_1(\lambda,\mu)=\varnothing,\qquad
i_1(\lambda,\mu)=1.
\tag{8}
\]

Both source Littlewood–Richardson coefficients and the diagonal branching multiplicity equal one. The summand in \(\Phi_{1,2}\) is therefore

\[
-s_{(1,1)}(F)s_{(1,1)}(G),
\tag{9}
\]

with parameter degree \((0,0)\). Its contribution to \(\widetilde\Phi_{1,2}\) has the opposite sign. Consequently the enlarged source cannot carry a factor \((qu)^{|\theta|}\) for every nonempty crossing shape. Formula (6) gives exponent \((1-2)_+=0\), as required.

The unmarked matrix complex has only the first odd space in (1), and its degree-\(i\) homology does have parameter bidegrees at least \((i,i)\). Applying that unmarked observation after the source enlargement loses the two source degrees and yields the incorrect stronger weight.

## Shape sum

For \(0\le t<1\), define

\[
F_r(t)=\sum_{\theta}t^{(|\theta|-r)_+}
=\sum_{j\ge0}p(j)t^{(j-r)_+},
\tag{10}
\]

with \(0^0=1\). The sum runs over all Young diagrams; no amplitude bound is needed. Let

\[
Z(x)=\prod_{n\ge1}(1-x^n)^{-1}
=\sum_{j\ge0}p(j)x^j,
\qquad 0<x<1.
\tag{11}
\]

For any \(t\le x<1\),

\[
t^{(j-r)_+}\le x^{j-r}.
\tag{12}
\]

For \(j\le r\), the right side is at least one. For \(j>r\), inequality (12) is simply \(t^{j-r}\le x^{j-r}\). Summing gives

\[
\boxed{\qquad F_r(t)\le x^{-r}Z(x)\quad(t\le x<1).\qquad}
\tag{13}
\]

In particular, fix any numerical \(C>1\), independent of the parameter radii, and set \(x=\max(t,C^{-1})\). Then

\[
\boxed{\qquad
F_r(t)\le Z\!\left(\max(t,C^{-1})\right)C^r.
\qquad}
\tag{14}
\]

The prefactor is finite at every strict \(t<1\) and independent of \(N\). Thus its logarithm is \(o(N^2)\).

## Conditional operator transfer

Suppose the actual residual matrices in (6) obey a common estimate

\[
\|R^\theta_{N,r}(Q,U)\|_{\mathrm{op}}
\le A_N(Q,U)L^r
\tag{15}
\]

for every crossing shape, with the same \(A_N\). Since the matrices are nonnegative, (6), the triangle inequality, and (14) imply

\[
\boxed{\quad
\|\widetilde\Phi_{N,r}(Q,U)\|_{\mathrm{op}}
\le
A_N(Q,U)
Z\!\left(\max(QU,C^{-1})\right)(CL)^r
\quad(C>1).
\quad}
\tag{16}
\]

The Euler coefficient majorant is bounded by the total-homology matrix, so the same estimate holds for \(\overline\Phi_{N,r}\). The Cauchy transfer from the enlarged-source note then gives physical moment-source base

\[
D=1+CL.
\tag{17}
\]

The partition prefactor in (16) preserves the condition \(\log A_N=o(N^2)\). If a residual estimate with \(L<D_{\mathrm{crit}}-1\) were proved, one could choose \(C>1\) sufficiently close to one to retain \(D<D_{\mathrm{crit}}\), where \(D_{\mathrm{crit}}\approx10.15\) is the direct-domain threshold recorded in the enlarged-source note.

This is a conditional transfer for the direct moment source. It does not prove (15), control diagonal branching multiplicities, or establish the adaptive fixed-thermal criterion for an arbitrary source base.
