# Research report

Date: 2026-10-16. Status: **unresolved; exploration remains active**.

The universal equality in [Physics Atlas #81](../input/81-n4-sym-index-dressed-entropy.md) has neither been proved nor refuted. The results below reduce the geometric problem, establish several exact coefficient constraints, and identify concrete obstacles to the proposed asymptotic. The algebraic arguments are recorded in full but have not undergone a separate independent review.

## Strongest benchmark

The fixed gravitational optimization has the exact value

\[
\boxed{\widehat s_{\rm dress}(a,3,3,0)=\frac{\pi\sqrt{15}}2\quad(a\geq4).}
\]

Its maximizing core is

\[
b_*=(7/4,3/4,3/4,9/4,9/4),\qquad A(b_*)=15/16.
\]

For \(a>4\), the excess \(a-4\) is first-electric-charge dressing. These points have an open four-dimensional neighborhood in a genuinely dressed phase. The proof maximizes over all allowed cores by dropping the first charge bound, reducing the spin asymmetry, and solving the remaining constrained global maximum; it does not assume that a symmetric stationary point dominates. A parameterized family of such exact plateaux is derived in [the geometry record](../work/geometry.md).

At the concrete fixed point \(\alpha=(5,3,3,0)\), the proposition therefore asks whether both prescribed local signed-coefficient rates equal \(\pi\sqrt{15}/2\). Neither rate has yet been established there. This is a precise next benchmark, not a replacement for the universal target.

## Geometric result

The dressing vector and index-line parameter can be eliminated. A core is feasible exactly when

\[
q_i+j_2\leq\alpha_i,\qquad q_i+j_1\leq\alpha_i+\alpha_4\quad(i=1,2,3).
\]

Consequently

\[
\mathscr D=\{\alpha_i>0,\ \alpha_i+\alpha_4>0\ (i=1,2,3)\}.
\]

The feasible core set is compact, its maximum is attained, and the comparison entropy is positive and continuous throughout \(\mathscr D\). Continuity follows from an explicit deformation of each positive core that contracts its projected charge and creates strict constraint slack. Thus an interior phase-interface discontinuity cannot by itself invalidate the window prescription. Proofs are in [geometry.md](../work/geometry.md).

For every fixed \(v\in\mathscr D\), with \(m_i=\min(v_i,v_i+v_4)\), the small-charge asymptotic is

\[
\widehat s_{\rm dress}(\lambda v)
=2\pi\sqrt{2m_1m_2m_3}\,\lambda^{3/2}+O_v(\lambda^2).
\]

In particular the entropy is not concave, even at points strictly inside the domain. The proof and its uniformity statement are in [small-charge.md](../work/small-charge.md). This is an obstruction to recovering the whole function from a canonical Legendre transform; it is not an index counterexample.

## Exact index result

* The coefficient support cone is exactly the semigroup cone defined by \(a_i\geq0\) and \(a_i+a_4\geq0\). This agrees with the closure of the geometric domain; it does not say that every permitted coefficient is nonzero.
* On any of its six facets, an exact Macdonald formula implies a rank-uniform absolute coefficient bound \(\exp[O(J^{2/3})]\) through charge grading \(J\). Thus coefficients constrained to a facet have zero \(N^2\) rate at \(J=O(N^2)\). These facets are excluded from the target, and this estimate does not control windows extending into the interior.
* The symmetric-character expansion agrees with the formal infinite-rank index through grading \(j\leq2N+1\). That infinite-rank expression has only \(\exp[O(j^{2/3})]\) absolute coefficient growth. Positive entropy in the target must therefore come from nonuniform finite-rank corrections. These statements are proved in [coefficient.md](../work/coefficient.md).
* The exact abelian factor and its inverse have subexponential coefficient mass. This transfers leading rates between \(U(N)\) and \(SU(N)\) on cumulative cone lower sets and in canonical absolute norms, but does not transfer local rates. A counterexample to that inference is given in [literature.md](../work/literature.md).
* Separating one scalar proves a uniform estimate near \(x_1=1\), including the fixed-rank pole \((1-x_1)^{N-1}\mathcal I_{SU(N)}\to1/N!\). A Cauchy-determinant cycle expansion gives exact leading residues at every scalar root of unity. At fixed root order, the leading residue has bounded residual rank and cannot by itself supply a macroscopic core. Lower Laurent coefficients and root orders growing with \(N\) remain uncontrolled. See [scalar-boundary.md](../work/scalar-boundary.md).
* At fixed transverse charge \(\beta=(a_2,a_3,a_4)\), the exact scalar generating function is \(P_{N,\beta}(x_1)/\prod_{k=2}^N(1-x_1^k)\), with an integral polynomial numerator of degree at most \((N+1)(a_2+a_3+a_4)\). For \(\beta\ne0\), the numerator is divisible by \(1-x_1^{N-1}\). The resulting recurrence and cyclotomic constraints are proved in [scalar-module.md](../work/scalar-module.md). The general degree bound is \(O(N^3)\) at the target transverse scale, so eventual fixed-rank quasipolynomial behavior does not establish the dressed plateau at \(O(N^2)\).

## Reformulation retaining the required cancellation

The local absolute coefficient sum has exactly the same exponential rate as a local squared-coefficient norm. Parseval then supplies a positive canonical observable, the fugacity-torus integral of \(|\mathcal I_N|^2\), and an exposed-point criterion for recovering local rates from its differentiable large-rank pressure.

That canonical criterion cannot cover the full target: the comparison is nonconcave, and dressed plateaux are not exposed by strictly positive canonical costs. A quadratic charge-localization avoids this loss of information. Specifically, both requested iterated rates equal the corresponding limits of

\[
\frac1{2N^2}\log\left(1+\sum_a|c_N(a)|^2
e^{-2\tau\|a-N^2\alpha\|_2^2/N^2}\right),
\]

taking \(N\to\infty\) first and then \(\tau\to\infty\). This identity, with a uniform tail bound, is proved in [envelope.md](../work/envelope.md). The norm reformulation retains cancellation within each signed coefficient and has not yet been evaluated asymptotically.

## Literature lead

The primary-source search added exact Macdonald and elliptic-Macdonald representations, a correctly projected equal-charge calculation, and a potential failure mechanism absent from the input's named baseline. [Holden, 2604.00095v1](https://arxiv.org/html/2604.00095v1) finds an instanton instability of a small-black-hole saddle in Fourier truncations of the equal-fugacity index. This motivates looking for competing phases. It does not provide the untruncated matrix-model entropy, its four-charge localization, or a signed-coefficient lower bound. No proof or counterexample of the specified window statement was located; that search is not an exhaustive open-status theorem. Details and source scope are recorded in [literature.md](../work/literature.md).

## Next investigation

The most concrete coefficient route is to combine the exact scalar-variable algebra with the root-of-unity decomposition, retaining the subleading pole sectors capable of leaving a macroscopic core. The target is a uniform estimate at transverse charge of order \(N^2\), starting with the exact dressed benchmark above. Fixed-rank leading poles alone are insufficient.

A genuinely different route is to develop the full, untruncated instanton or multicut mechanism suggested by Holden and test whether it changes a localized four-charge rate. A one-variable equal-potential saddle or a smaller-rank block does not establish a counterexample: both additional saddle conditions and cancellation control remain necessary.

The facet theorem suggests a third route through uniform Macdonald insertion bounds in a slab of thickness \(O(\epsilon N^2)\). Fixed perturbative order does not reach that scaling. Further finite-rank tables without a uniform error estimate would not address the central obstruction.

## Completion assessment

The root entry has been read in full and the research question fixed according to its authoritative input. The geometric side now has exact reductions, continuity, asymptotic control near the origin, and an explicit open dressed-phase benchmark. The coefficient side has exact structural and boundary results.

The essential completion requirement remains missing: upper and lower large-rank bounds for the exact signed coefficients throughout the interior, with the specified order of limits, or a controlled failure at one fixed interior point. No conclusion about the truth of the boxed proposition is claimed. The goal remains active.
