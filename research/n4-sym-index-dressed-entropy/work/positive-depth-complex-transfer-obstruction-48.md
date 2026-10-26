# Complex pressure of the complete depth-one transfer

Date: 2026-10-27. Batch 48, from `410cdb5`. The complete depth-one wall transfer has an exact complex-torus norm, including its physical scalar and the relative abelian division. That norm generally has positive quadratic pressure when a positive fraction of the gauge variables remains unpaired. Its coefficients already have a common sign after one fugacity phase rotation. Thus neither a phase conjugation of the relative determinant nor signed extraction inside that relative factor can extend the real-annulus contraction with subquadratic cost.

This is an obstruction for the complete **relative transfer**, and for its ordinary compact constant term. It is not a lower bound on the completed physical polar current. Cancellation with the Schur current and its continued contact terms remains available. In particular it does not contradict a carrier estimate obtained after that completion.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the exact theta quotient and physical abelian factor in the [depth-one transfer](positive-depth-determinant-transfer-47.md). All statements below follow algebraically; no numerical scan, old calculation, or independent review was used.

## Exact wall simplification

Keep the full transverse source and put

\[
\tau=-1,\qquad q=-z,\qquad
\Pi_N(x;Z)=\prod_{i,k=1}^{N}\vartheta(xZ_i/Z_k;q),
\qquad
R_N(p,q;Z)=\frac{\Pi_N(p;Z)}{\Pi_N(-p;Z)}.
\tag{1}
\]

Inversion, \(\vartheta(x^{-1};q)=-x^{-1}\vartheta(x;q)\), applied to the entire denominator gives

\[
\boxed{
\mathcal V^U_{1,N}=p^{N^2}R_N,
\qquad
\mathcal V^{SU}_{1,N}=p^{N^2-1}\frac{R_N}{R_1}.
}
\tag{2}
\]

Here \(R_1=\vartheta(p;q)/\vartheta(-p;q)\). The second identity divides out the exact relative abelian factor \(pR_1\), once. It concerns the relative dressing multiplying the complete Schur current; it does not remove the Schur current's own scalar.

Equation (2) holds meromorphically for arbitrary parameter phases. In particular it retains the scalar that was split between a parity determinant and an auxiliary theta quotient in the real-annulus proof. There is no auxiliary-parameter singularity in (2).

For \(|q|<|p|<1\), the absolutely convergent logarithm is

\[
\log R_N
=-2\sum_{\substack{\ell\ge1\\\ell\text{ odd}}}
\frac{p^\ell+(q/p)^\ell}{\ell(1-q^\ell)}X_\ell,
\qquad
X_\ell=\sum_{i,k}(Z_i/Z_k)^\ell.
\tag{3}
\]

For real \(0<q<p<1\) and unit gauge variables, each \(X_\ell\) is nonnegative. Thus (3) also sharpens the earlier real-annulus result to \(|\mathcal V^U_{1,N}|\le p^{N^2}\) in every rank, without a separately bounded odd-rank auxiliary theta scalar. The obstruction below concerns the other phases on the coefficient torus.

On \(j\) actual antipodal pairs and \(n=N-2j\) remaining variables \(W\), every odd trace is the trace of \(W\). Consequently

\[
\boxed{
\left.\mathcal V^U_{1,N}\right|_{j\text{ pairs}}
=p^{N^2}R_n(p,q;W),
\qquad
\left.\mathcal V^{SU}_{1,N}\right|_{j\text{ pairs}}
=p^{N^2-1}\frac{R_n(p,q;W)}{R_1(p,q)}.
}
\tag{4}
\]

This also proves the wall cancellation when pair centers coincide. For \(n=0\), the first formula is simply \(p^{N^2}\). For \(n=1\), the second formula is simply \(p^{N^2-1}\).

## Exact complex norm

For \(0<Q<P<1\), define

\[
L(P,Q)=2\sum_{\substack{\ell\ge1\\\ell\text{ odd}}}
\frac{P^\ell+(Q/P)^\ell}{\ell(1-Q^\ell)}.
\tag{5}
\]

The weighted Laurent coefficient norm uses weights \(P^aQ^b\) for \(p^aq^b\), with all compact gauge Laurent monomials assigned norm one. Negative \(p\)-powers are retained. The annulus \(Q<P<1\) makes this norm finite.

Substitute \(p\mapsto-p\) in (3). Every coefficient in the resulting logarithm is nonnegative. For the \(SU\) quotient the same assertion holds after replacing \(X_\ell\) by \(X_\ell-1\), provided \(n\ge1\): its constant coefficient is \(n-1\), and its other coefficients are nonnegative. Exponentiation therefore gives the exact equalities

\[
\boxed{
\|R_n\|_{P,Q}=e^{n^2L(P,Q)},
\qquad
\|R_n/R_1\|_{P,Q}=e^{(n^2-1)L(P,Q)}\quad(n\ge1).
}
\tag{6}
\]

Equivalently, these are the exact suprema on the corresponding complex parameter tori and compact gauge alphabet. The coefficient norm is an upper bound for the supremum, and equality occurs at

\[
p=-P,\qquad q=Q\quad(z=-Q),\qquad W_1=\cdots=W_n.
\tag{7}
\]

The collision in (7) is harmless in the original theta quotient. Its factors have no zero denominator in this annulus. Thus (4) gives

\[
\boxed{
\left\|\left.\mathcal V^U_{1,N}\right|_{j\text{ pairs}}\right\|_{P,Q}
=P^{N^2}e^{n^2L(P,Q)},
\qquad
\left\|\left.\mathcal V^{SU}_{1,N}\right|_{j\text{ pairs}}\right\|_{P,Q}
=P^{N^2-1}e^{(n^2-1)L(P,Q)}
}
\tag{8}
\]

for \(n\ge1\). The replacement \(q=-z\) changes signs, not this norm.

At source degree zero,

\[
L(P,0)=\log\frac{1+P}{1-P}.
\tag{9}
\]

If \(n/N\to c>0\), the logarithm of either norm in (8), divided by \(N^2\), tends to

\[
\log P+c^2L(P,Q).
\tag{10}
\]

Already at \(Q=0\) this is positive for \(P\) sufficiently close to one. The physical scalar is included in (10). Conversely, (8) is useful when the surviving block is sufficiently small: the \(U\) transfer is a contraction exactly when \(n^2L(P,Q)\le-N^2\log P\). At \(P=e^{-\beta}\), \(Q=0\), this requires

\[
\frac nN\le
\sqrt{\frac{\beta}{\log\coth(\beta/2)}}.
\tag{11}
\]

## Signed finite coefficient obstruction

The pressure is not caused only by taking absolute values before a fugacity extraction. At \(q=0\),

\[
R_n(-p,0;W)
=\prod_{i,k}
\frac{1+pW_i/W_k}{1-pW_i/W_k},
\tag{12}
\]

whose Laurent coefficients are nonnegative. Every coefficient of \(p^d\) in \(R_n(p,0;W)\) has the common sign \((-1)^d\). For \(R_n/R_1\), the same assertion holds when \(n\ge1\).

Let \(E_n=\binom n2\), and let \(\operatorname{CT}_W\) denote the ordinary compact Laurent constant term, without a Schur weight or physical continuation. For each unordered pair \(i<k\), select either the constant term from both directed factors in (12), or their first-order terms. The latter choice contributes the gauge-constant monomial \(4p^2\). All such choices have nonnegative coefficients and are distinct. Therefore, for either \(\mathcal R_n=R_n\) or \(\mathcal R_n=R_n/R_1\),

\[
\boxed{
\left|[p^{2b}]\operatorname{CT}_W\mathcal R_n(p,0;W)\right|
\ge4^b\binom{E_n}{b},
\qquad 0\le b\le E_n.
}
\tag{13}
\]

The same lower bound holds for the gauge Laurent coefficient norm before this constant term. Restoring the physical monomial moves the coefficient to \(p^{N^2+2b}\) for \(U\), or \(p^{N^2-1+2b}\) for \(SU\); it does not change its magnitude.

For example, \(b=E_n\) gives a single coefficient of magnitude at least \(4^{E_n}\) at degree at most \(2N^2\). If \(n/N\to c>0\), its logarithm is at least \((c^2\log2+o(1))N^2\). More generally, for \(b/E_n\to\lambda\in(0,1)\), the lower exponential rate in (13) is

\[
\frac{c^2}{2}
\bigl[-\lambda\log\lambda-(1-\lambda)\log(1-\lambda)
+\lambda\log4\bigr].
\tag{14}
\]

This is a finite \(O(N^2)\) coefficient-window obstruction at source degree zero. It does not depend on an infinite tail or a separately bounded numerator and denominator.

## Consequence for the carrier problem

Equations (8) and (13) exclude a subquadratic extension of the real-annulus estimate **for the relative wall transfer itself** when a macroscopic unpaired core remains. An invertible phase conjugation preserves its determinant. A Hilbert factorization that makes this isolated transfer contractive must therefore place its quadratic pressure in another factor. The sparse normal-defect presentation does not remove this obstruction, since it is already present at normal order zero.

The obstruction does not apply automatically to the determinant product containing the Schur current. Nor does the ordinary compact constant term in (13) equal the continued physical polar functional. An actual carrier proof must exploit cancellation between those factors and contact contributions, or show that signed extraction after that completion turns their apparent amplification into controlled Laurent translation.

The companion [signed carrier theorem](macdonald-near-highest-signed-carrier-48.md) carries out the latter mechanism at \(N=2m\), polar order \(m-1\), for every first-mode insertion vanishing at zero. Its exact reduction to the completed rank-two current gives an \(e^{O(N)}\) joint coefficient bound through quadratic source, nome, and carrier windows. The original central filter and every positive first-mode mark are included. That theorem leaves the scalar baseline and lower polar orders separate, and therefore does not assert that all of the quadratic transfer pressure identified here has been removed.
