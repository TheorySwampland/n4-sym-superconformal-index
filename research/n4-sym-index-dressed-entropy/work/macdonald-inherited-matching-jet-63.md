# Inherited matching jet and colored defect bound

Date: 2026-10-27. Batch 63. The complete reciprocal block kernel admits a fixed-wall Pfaffian expansion in which every individual matching has an inherited normal pole of order at most the number of its zero-color cycles. A universal rational denominator and an endpoint polynomial estimate then control all required normal jets. Consequently, only \(O(N)\) colored deformation factors can contribute to the joint normal window. Their positive-nome coefficient cost is \(\exp(O_L(N\log(N+2)))\), even when the necessary positive-nome window is \(O_L(N^3)\).

This removes the positive-block binomial loss in [the batch 62 assembly](macdonald-marked-boundary-assembly-62.md), equation (17). It retains the completed block kernel and its inherited continuation. The separate charged-flow estimate is still needed to control the cross-block jet.

The entry was read in full for this new derivation. The style-markdown skill is used. There is no computation, old rerun, independent review, report edit, or commit. The radial graph input is the proved [regularized matching estimate](macdonald-completed-wall-pfaffian-61.md); the present argument supplies its missing rational-continuation and quantitative-jet step.

Its physical application is the terminating source slice \(u=p^2\), with \(x=p t_{\mathrm{orig}}\) in the original source coordinates. The entire \(z\)-source on that slice is retained; no independent-\(u\) extension is asserted. The block operator theorem itself applies to arbitrary finite Laurent insertions satisfying its stated bandwidth and normal budget.

## Fixed-wall factorization

Put

\[
D_b(U)=\prod_{i,j=1}^{n}(1-bU_i/U_j),\qquad
\Delta_n(U)=\prod_{i\ne j}(1-U_i/U_j),\qquad
t=x^{-1},\qquad a=1+t.
\tag{1}
\]

The reciprocal block density occurring in the exact marked assembly is

\[
\frac{\Delta_n(U)D_p(U)}{D_t(U)D_{pt}(U)}.
\]

Let \(Z=(U_1,\ldots,U_n,pU_1,\ldots,pU_n)\) and \(A_n=n(n-1)/2\). The Schur Pfaffian gives the exact finite-parameter identity

\[
\boxed{
\frac{\Delta_nD_p}{D_tD_{pt}}
=(-1)^{A_n}2^{-n}
\operatorname{Pf}\!\left[\frac{Z_i-Z_j}{Z_i+Z_j}\right]
\frac{D_{-1}}{D_t}\frac{D_{-p}}{D_{pt}}.
}
\tag{2}
\]

All Pfaffian colors in (2) are fixed as \(a\to0\). For \(v=U_i/U_j\), the last ratio is exactly

\[
\frac{1+pv}{1-ptv}
=\left(1-a\frac{pv}{1+pv}\right)^{-1}.
\tag{3}
\]

The zero-color edges of a matching form the union of two partial matchings after identifying the two copies of each label. They therefore form paths and even cycles, with at most \(n\) edges and at most \(c\le\lfloor n/2\rfloor\) cycles. A duplicated edge is a cycle of length two. Every colored edge has one factor \((1-pv)/(1+pv)\), up to an orientation sign or replacing \(v\) by \(v^{-1}\).

## Rational denominator

Fix a matching and write its zero-color factor as \(E_0(U)\). For a Laurent monomial \(U^\alpha\), with \(\sum_i\alpha_i=0\), define initially for \(|t|<1\)

\[
R_\alpha(t)=\operatorname{CT}
\left[U^\alpha E_0(U)\frac{D_{-1}(U)}{D_t(U)}\right].
\tag{4}
\]

The apparent fixed zero-color poles cancel: each unordered pair occurs at most twice in \(E_0\), whereas \(D_{-1}\) contains both ordered factors. Thus \(E_0D_{-1}\) is a Laurent polynomial. If \(\frac12\|\alpha\|_1\le B\), every resulting numerator monomial has half-bandwidth at most \(B+2n^2\).

Here is a universal denominator for all these monomials. For a fixed divergence vector \(\beta\), expand

\[
\operatorname{CT}\frac{U^\beta}{D_t(U)}
=\sum_{\substack{q_{ij}\ge0\\\operatorname{div}q=-\beta}}
t^{\sum q_{ij}}.
\tag{5}
\]

The affine nonnegative-flow polyhedron is integral, since the directed incidence matrix is totally unimodular. Its vertices are acyclic flows, whose total degree is at most \((n-1)\|\beta\|_1/2\). Its recession rays are simple directed cycles, including diagonal loops, with degree between (1) and \(n\). Its dimension is at most

\[
d_n=n^2-n+1.
\]

Triangulate its homogenized cone using its vertex rays \((v,1)\) and cycle rays \((r,0)\), with a half-open convention to make the cells disjoint. A height-one cell is a bounded simplex of integral flow vertices plus independent nonnegative cycle rays. Subtracting integer parts of the cycle coordinates leaves an integral point in a bounded remainder region. An open cycle facet uses \(\lceil u\rceil-1\) in place of \(\lfloor u\rfloor\). The remainder degree is at most

\[
(n-1)\|\beta\|_1/2+d_nn.
\]

Each cell consequently contributes a finite polynomial numerator divided by at most \(d_n\) factors \(1-t^\ell\), with \(1\le\ell\le n\). Therefore

\[
\boxed{
Q_n(t)=\prod_{\ell=1}^{n}(1-t^\ell)^{d_n}
}
\tag{6}
\]

is a common denominator. Its degree is \(O(n^4)\), and the numerator degree after using this common denominator is \(O(nB+n^4)\). Summing the finitely many numerator monomials from \(E_0D_{-1}\) preserves this degree bound. No estimate of their coefficients, or of the number of triangulation cells, has been used.

This proves that (4) has a unique rational continuation. That continuation is the inherited period of the fixed insertion, since it agrees with its convergent chamber. It is not defined by replacing the inherited contour outside that chamber by a fresh unitary contour.

## Normal pole

Take \(t=-r\), \(1/2\le r<1\), on the defining side of (4), and let \(a=1-r\). For an unordered pair \(v\in\mathbb T\),

\[
\frac{(1+v)(1+v^{-1})}{(1+rv)(1+rv^{-1})}
\in[0,r^{-1}].
\]

The matching graph estimate gives

\[
|R_\alpha(-r)|
\le \exp(Cn^2a+Cn)\,a^{-c}
\left(\log\frac2a\right)^n.
\tag{7}
\]

The estimate is uniform in \(\alpha\), because a Laurent monomial has modulus one on the defining torus. Rationality and (7) imply

\[
\boxed{\operatorname{ord}_{t=-1}^{\mathrm{pole}}R_\alpha\le c.}
\tag{8}
\]

Indeed, any pole of integral order at least \(c+1\) would violate (7) on this real radial approach. This is a statement about the inherited rational continuation. No estimate on a fresh outside torus is needed.

## Quantitative normal jet

The pole order alone does not bound its coefficient. To obtain such a bound, put

\[
F_\alpha(t)=(1+t)^{c+1}R_\alpha(t).
\]

After cancelling the wall factors in (6), write \(F_\alpha=P/q\), normalizing \(q(-1)=1\). Every root of \(q\) is a root of unity of order at most \(n\), distinct from \(-1\), and therefore lies at distance at least \(2/n\) from \(-1\). Moreover,

\[
\deg q=O(n^4),\qquad m:=\deg P=O(nB+n^4+1).
\tag{9}
\]

Choose

\[
\ell=\frac1{16n(\deg q+1)}.
\]

On \(|t+1|\le2\ell\), the product over normalized root factors gives \(1/2\le|q(t)|\le2\). The factor \(a^{c+1}\) removes the logarithmic endpoint problem in (7):

\[
\sup_{-1\le t\le-1+\ell}|F_\alpha(t)|
\le \exp(Cn^2+Cn\log(n+2))=:M_n,
\tag{10}
\]

using \(a(\log(2/a))^n\le2(n+1)^n\). The endpoint value is zero and is included by continuity.

The polynomial Markov inequality on the interval of length \(\ell\) bounds each derivative of \(P\) by successive factors \(2(m+1)^2/\ell\). Cauchy's estimate on the disk of radius \(2\ell\) bounds the Taylor coefficients of \(1/q\). Multiplying these two coefficient bounds yields, for every \(j\ge-c\),

\[
\boxed{
|[a^j]R_\alpha(-1+a)|
\le 4M_n(j+c+2)
\left(\frac{4(m+1)^2}{\ell}\right)^{j+c+1}.
}
\tag{11}
\]

In particular, when \(B\le C_LN^3\) and the joint normal order is \(O_L(N)\), the logarithmic cost of these inherited jets is

\[
O\!\left(n^2+n\log(n+2)+(j+c+1)\log(N+2)\right).
\tag{12}
\]

The same proof may be applied to a product of blocks as one functional. The common denominator \(\prod_{\ell=1}^{N}(1-t^\ell)^{N^2}\) still has polynomial degree, the graph has at most \(N\) edges and \(c=\sum c_a\le N/2\) cycles, and the total gauge bandwidth remains polynomial. Alternatively, the joint Taylor convolution in (11) uses total order \(J+c\), with one extra endpoint factor per block; its additional order is at most \(N\). Both formulations give cost \(\exp(O_L(N^2))\), uniformly over every ordered composition.

The original coordinate satisfies

\[
h=1-t^{-2}=-2a+O(a^2).
\]

It is an analytic change of coordinate with nonzero linear coefficient. Conversion of the whole principal part and \(J=O_L(N)\) regular jets costs only \(\exp(O_L(N\log(N+2)))\). Thus (8) and (12) apply to the original common normal coordinate.

## Colored defect

For all blocks together, put \(M=\sum_an_a^2\le N^2\). Equation (3) gives

\[
C(a,p,U)=\prod_{\text{block }i,j}
\left(1-a\frac{pU_i/U_j}{1+pU_i/U_j}\right)^{-1}.
\tag{13}
\]

Its order-\(j\) coefficient is a sum of \(\binom{M+j-1}{j}\) monomials in these \(M\) rational factors. Coefficientwise absolute values are majorized by

\[
\binom{M+j-1}{j}\left(\frac p{1-p}\right)^j.
\tag{14}
\]

The base Pfaffian has at most \(N\) colored edges. Their total positive-nome coefficient norm through degree \(Q\), including the deformation order \(j\), is therefore at most

\[
\boxed{
2^N\binom{M+j-1}{j}\binom{Q+N+j}{N+j}.
}
\tag{15}
\]

The convention for \(M=0,j=0\) is one. Every fixed coefficient in this expansion is a finite Laurent insertion in (4), with total additional gauge bandwidth at most \(Q\). Consequently, (8) applies coefficientwise to every deformation order. All other factors in the physical summand are regular in \(a\) at zero. The complete joint window through order \(J\) thus receives contributions only from

\[
\boxed{0\le j\le J+c\le J+N/2.}
\tag{16}
\]

For \(Q=O_L(N^3)\), summing (15) over (16) costs only \(\exp(O_L(N\log(N+2)))\). The matching count is at most \((2N-1)!!\), with the same logarithmic cost. Combining (11), (15), and (16) proves a composition-uniform inherited block-input estimate of size \(\exp(O_L(N^2))\). It replaces the dense factor \(\binom{Q+M}{M}\), whose logarithm could be \(O(N^2\log N)\).

No dense zero-color deformation was expanded in proving this statement. Such an expansion would be invalid for counting normal orders: cycle flows can cancel powers of the normal parameter. Keeping that entire regulator inside (4), and proving its rational pole order before extracting colored defects, is what makes (16) valid.

## Physical assembly

The argument applies to every finite coefficient of the entire \(z\)-source on \(u=p^2\) and to the original bounded polynomial filter after the exact charged jet. It does not impose an input-length or input-size cutoff. The positive-nome range \(Q=O_L(N^3)\) is the derived finite range of the original marked assembly, and all its coefficients are retained.

The one full-rank \(U\) or \(SU\) scalar is multiplied after summing the completed block expression, exactly as in the batch 62 identity. Its normal analyticity and single geometric nome factor preserve the bounds above. Combining this block estimate with a composition-uniform \(\exp(O_L(N^2))\) charged-flow estimate closes the full quadratic upper envelope; the algebraic sum over all ordered compositions adds only \(2^{N-1}\).
