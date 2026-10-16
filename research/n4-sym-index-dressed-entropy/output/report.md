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

The core's formal complex chemical potentials select the scalar phase \(x_1=e^{-2\pi i/5}\), while the other four elementary fugacities have modulus \(e^{-\pi/\sqrt{15}}\). This gives a direct algebraic connection to the exact length-five scalar cycle contraction, which retains rank \(N-5\). The formal action and the cycle identity do not establish a saddle contribution or prevent coefficient cancellation. The calculation and its branch choice are in [plateau-potential.md](../work/plateau-potential.md).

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

An exact identity on the black-hole sheet gives the additional global bound

\[
\widehat s_{\rm dress}(\alpha)
\leq2\pi\min_i\sqrt{\alpha_i(\alpha_i+\alpha_4)}.
\]

It proves continuous extension by zero to every boundary facet. For fixed \(a,b>0\), the bound is sharp to leading order:

\[
\widehat s_{\rm dress}(a,b,\epsilon,0)
=2\pi\epsilon\bigl(1+O(\sqrt\epsilon)\bigr).
\]

The lower bound uses an explicit regular core with \(q_3=0\), \(j_1=j_2=\epsilon\), and \(q_1=q_2\sim\sqrt\epsilon\). For fixed positive spin difference \(d\), the scaling instead is \(\widehat s_{\rm dress}(a,b,\epsilon,d)\sim2\pi\sqrt{F(a,b,d)\epsilon}\), where

\[
F(a,b,d)=\max_{\substack{0\leq x\leq a,\ 0\leq y\leq b\\2xy\leq d}}
\frac{2xy}{1+2x+2y}.
\]

The explicit piecewise value and matching core construction are in [facet-entropy.md](../work/facet-entropy.md).

For every fixed \(v\in\mathscr D\), with \(m_i=\min(v_i,v_i+v_4)\), the small-charge asymptotic is

\[
\widehat s_{\rm dress}(\lambda v)
=2\pi\sqrt{2m_1m_2m_3}\,\lambda^{3/2}+O_v(\lambda^2).
\]

In particular the entropy is not concave, even at points strictly inside the domain. The proof and its uniformity statement are in [small-charge.md](../work/small-charge.md). This is an obstruction to recovering the whole function from a canonical Legendre transform; it is not an index counterexample.

The geometric maximum at fixed physical grading \(h(\alpha)=2\sum_i\alpha_i+3\alpha_4\) is now also known exactly. It is attained only on the equal-index ray. Writing \(a=z^2(z-1)/2\), \(z>1\),

\[
\widehat s_{\rm dress}(\alpha)\leq S_{\rm eq}(h(\alpha)/6),
\qquad
S_{\rm eq}(a)=\frac\pi2(z-1)^{3/2}\sqrt{3z+1}.
\]

The bound includes asymmetric and negative-charge cores and the complete dressing optimization; see [entropy-bound.md](../work/entropy-bound.md). For every fixed interior ray \(u=(u_1,u_2,u_3,v)\), with \(m=\min_i u_i\), a further result is

\[
\widehat s_{\rm dress}(Tu)
\sim\pi\sqrt3\left[\frac{m(m+v)}2\right]^{1/3}T^{2/3}.
\]

The optimized boson-and-fermion Fock upper bound for the exact coefficient rate exceeds this by a universal leading factor \(1.283656615\ldots\). Thus this particular majorant cannot produce a leading large-charge counterexample along any fixed interior ray. These are additional \(T\to\infty\) asymptotics, not an interchange with the required \(N\to\infty\) limit. The proof and the separately labelled exploratory scan are in [entropy-bound-scaling.md](../work/entropy-bound-scaling.md) and [entropy-bound-scan.md](../work/entropy-bound-scan.md).

## Exact index result

* The coefficient support cone is exactly the semigroup cone defined by \(a_i\geq0\) and \(a_i+a_4\geq0\). This agrees with the closure of the geometric domain; it does not say that every permitted coefficient is nonzero.
* On any of its six facets, an exact Macdonald formula implies a rank-uniform absolute coefficient bound \(\exp[O(J^{2/3})]\) through charge grading \(J\). The growing-strip estimate in [slab.md](../work/slab.md) gives the quantitative bound \(\log(1+S_N(J,K))=O(J^{2/3}+\sqrt{KJ}+K\log(K+2))\). The new all-mode theorem strengthens this to zero absolute coefficient entropy in the prescribed order of shrinking four-dimensional windows at every finite point of the support boundary, including facet intersections; see the statement below.
* The symmetric-character expansion agrees with the formal infinite-rank index through grading \(j\leq2N+1\). That infinite-rank expression has only \(\exp[O(j^{2/3})]\) absolute coefficient growth. Positive entropy in the target must therefore come from nonuniform finite-rank corrections. These statements are proved in [coefficient.md](../work/coefficient.md).
* The exact abelian factor and its inverse have subexponential coefficient mass. This transfers leading rates between \(U(N)\) and \(SU(N)\) on cumulative cone lower sets and in canonical absolute norms, but does not transfer local rates. A counterexample to that inference is given in [literature.md](../work/literature.md).
* Separating one scalar proves a uniform estimate near \(x_1=1\), including the fixed-rank pole \((1-x_1)^{N-1}\mathcal I_{SU(N)}\to1/N!\). A Cauchy-determinant cycle expansion gives exact leading residues at every scalar root of unity. At fixed root order, the leading residue has bounded residual rank and cannot by itself supply a macroscopic core. See [scalar-boundary.md](../work/scalar-boundary.md).
* The new exact single-cycle contraction retains arbitrary remaining rank and all Laurent corrections. Summing the cycles gives a polynomial rank expansion: every fixed-transverse coefficient of
    \[
    \frac{\sum_{N\geq0}s^N t^{N(N-1)/2}\mathcal I_{U(N)}(t)}{\prod_{j\geq0}(1+st^j)}
    \]
    is polynomial in \(t=x_1\) at each rank. A connected-cycle argument cancels the interacting scalar-root poles. The resulting signed rank convolution has a uniform \(\exp[O(N^2)]\) coefficient-norm bound at transverse grading \(O(N^2)\), but it supplies no local lower bound. Full formulas are in [scalar-cycle.md](../work/scalar-cycle.md).
* At fixed transverse charge \(\beta=(a_2,a_3,a_4)\), the exact scalar generating function is \(P_{N,\beta}(x_1)/\prod_{k=2}^N(1-x_1^k)\). The integral numerator, its recurrence, and the factor \(1-x_1^{N-1}\) for \(\beta\ne0\) are derived in [scalar-module.md](../work/scalar-module.md). The sharper degree law and its consequences are stated below.

The all-mode Macdonald multiplication estimate is

\[
\|M_{p_m}\|\leq NC^m\qquad(m\geq1),
\]

where the norm takes absolute power-series coefficients before summing matrix rows and columns, and \(C\) depends only on fixed fugacity radii. Its proof extends the elementary Pieri operators across partition walls, expands the row interactions into connected components, and uses a weighted heap cancellation in the logarithmic derivative. A convergent polymer estimate supplies the radius uniformly in rank and partition degree.

For every finite \(L\), the consequence for the exact signed coefficients is

\[
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}\frac1{N^2}
\log\!\left(1+
\sum_{\substack{0\leq a_3\leq\epsilon N^2\\
0\leq a_1,a_2\leq LN^2\\
-\epsilon N^2\leq a_4\leq LN^2}}
|c_N(a)|\right)=0.
\]

The coefficient symmetries give the same result at every other facet. Nonnegativity gives the corresponding lower rate zero, and the explicit constants give a nonoptimal upper modulus \(O_L(\epsilon^{1/4})\). This agrees with the continuous zero-boundary extension of the comparison entropy. The original proposition excludes this boundary; positive interior rates are still unproved. The complete new derivation, including its constants and order of limits, is in [macdonald-cycle.md](../work/macdonald-cycle.md) and awaits independent review. An attempted ordinary quantum-Lax trace shortcut fails already in rank two, as recorded in [macdonald-lax.md](../work/macdonald-lax.md).

## Scalar boundary crossover and phase obstruction

The scalar rank expansion has an exact Gaussian–Fredholm form. Its analytic expectation domain is stated separately from its formal validity; sample trace class alone does not justify the infinite rank sum. A determinantal estimate improves uniform real-scalar boundary convergence from the earlier sufficient condition \(N^2(1-t)\to0\) to \(N(1-t)\to0\), even with complex transverse fugacities in any fixed compact analytic subchamber. See [gaussian-fredholm.md](../work/gaussian-fredholm.md).

The Hall–Littlewood trace formula further gives the full crossover. Write \(f_m=t_N^m+(1-t_N^m)g_m^{(N)}\), assume \(g_m^{(N)}\to g_m^*\) under a common summable majorant \(|g_m^{(N)}|\leq h_m<1\), and let \(t_N\uparrow1\) with \(N(1-t_N)\to c\in[0,\infty]\). Then

\[
\left[\prod_{j=2}^N(1-t_N^j)\right]\mathcal I_{SU(N)}
\longrightarrow
\prod_{m\geq1}\left[1-(1-e^{-c})g_m^*\right]^{-1}.
\]

The same limit holds for the corresponding \(U(N)\) scalar normalization. Normalized scalar traces also converge jointly to independent complex Gaussians with variance \(1-e^{-c}\). The proof and precise majorant condition are in [hl-bound.md](../work/hl-bound.md). These are analytic boundary statements at fixed transverse fugacity data; they do not control charge extraction at a nonreal scalar root.

A separate exact obstruction explains why positivity does not directly resolve the black-hole regime: every admissible fugacity choice for which the original gauge integrand has constant phase has zero \(N^2\) canonical free energy. The proof uses eventual reality of the letter sequence and its finite signed fugacity multiset, followed by a rank-uniform character bound. Thus a growing contribution must be handled with its complex phase. See [toeplitz-norm.md](../work/toeplitz-norm.md).

## Numerator support and exponential mass

The hoped-for numerator degree bound \(O(N^2)+O(H)\) is false for the full index. For balanced transverse charge \(\beta=(b,b,d)\), put \(K=2b+d\). The exact law is

\[
M:=\deg P_{N,(b,b,d)}=NK+b,
\qquad [x_1^M]P_{N,(b,b,d)}=1.
\]

At \((b,b,d)=(3N^2,3N^2,0)\), this is \(6N^3+3N^2\). The proof identifies the unique maximal adjoint weight and its top harmonic contribution; a retained exact rank-two and rank-three computation exposed the mechanism. The polynomial rank expansion has the same obstruction: its benchmark coefficient \(Q_{N,(3N^2,3N^2,0)}\) has exact degree \(6N^3+3N^2-N\), with leading coefficient \((-1)^N\).

Large degree alone does not mean large entropy. The same derivation gives

\[
\log\left(1+\sum_{j\geq M-D}|[x_1^j]P_{N,(b,b,d)}|\right)
=O\!\left(N\log N+\log(K+1)+\sqrt{ND}\right),
\quad 0\leq D\leq N^3.
\]

Thus, when \(K=O(N^2)\), a tail of width \(D=o(N^3)\) next to the largest degree has zero \(N^2\) exponential rate. This does not reach the scalar extraction scale \(O(N^2)\), which is far from that endpoint. A natural derivative tower factor and its inverse also have uniformly subexponential mass, but they can transport scalar charge by \(O(N^2)\); dividing by this factor does not preserve local rates automatically. Proofs, exact edge formulas, and the computation are in [scalar-degree.md](../work/scalar-degree.md).

There is now a precise positive-majorant mechanism for a smaller typical degree: for one scalar cycle of length \(\ell\), fixed Adams weights \(m_a\), and \(V=\sum_a m_a^2\), the cycle's scalar-degree shift \(M\) satisfies \(\mathbb E M\leq8\ell\sqrt V\), with Gaussian bounded-difference tails. Bounded Adams modes and transverse grading \(O(N^2)\) therefore give typical shift \(O(N^2)\), despite maximal shift \(O(N^3)\). The estimate does not survive multicycle balance conditioning or signed rank cancellation automatically. See [fermion.md](../work/fermion.md).

## Reformulation retaining the required cancellation

The local absolute coefficient sum has exactly the same exponential rate as a local squared-coefficient norm. Parseval then supplies a positive canonical observable, the fugacity-torus integral of \(|\mathcal I_N|^2\), and an exposed-point criterion for recovering local rates from its differentiable large-rank pressure.

That canonical criterion cannot cover the full target: the comparison is nonconcave, and dressed plateaux are not exposed by strictly positive canonical costs. A quadratic charge-localization avoids this loss of information. Specifically, both requested iterated rates equal the corresponding limits of

\[
\frac1{2N^2}\log\left(1+\sum_a|c_N(a)|^2
e^{-2\tau\|a-N^2\alpha\|_2^2/N^2}\right),
\]

taking \(N\to\infty\) first and then \(\tau\to\infty\). This identity, with a uniform tail bound, is proved in [envelope.md](../work/envelope.md). The norm reformulation retains cancellation within each signed coefficient and has not yet been evaluated asymptotically.

The canonical absolute coefficient norm, squared-coefficient norm, and maximum of the exact index on a fugacity torus have the same exponential rate, without assuming a limit exists. Keeping the Haar interaction also gives the rigorous upper pressure

\[
\mathcal C(\beta)=\max_\theta\sup_\rho
\sum_{m\geq1}\frac{\operatorname{Re}f_m(\beta,\theta)-1}{m}|\rho_m|^2,
\]

where \(\rho\) is a probability measure on the eigenvalue circle. Consequently the upper local rate is at most \(\inf_\beta[\beta\cdot\alpha+\mathcal C(\beta)]\). An elementary finite-rank proof, finite moment relaxations, and an analytic phase witness excluding a simple zero-pressure contradiction are in [canonical-bound.md](../work/canonical-bound.md). No strict upper certificate below the geometric entropy has been obtained.

## Literature lead

The primary-source search added exact Macdonald and elliptic-Macdonald representations and a correctly projected equal-charge calculation. A newly identified paper, [Huang, 2610.18452v1, submitted 13 October 2026](https://arxiv.org/html/2610.18452v1#S2), proves the single-sum giant-graviton formula using Hall–Littlewood traces and a coefficientwise continuation prescription. This supplies a useful exact framework, including the finite-rank identity used above, but not uniform \(N^2\)-charge asymptotics. The three-species full-index expansion is outside that paper's proved scope.

[Holden, 2604.00095v1](https://arxiv.org/html/2604.00095v1) finds an instanton instability in Fourier truncations of the equal-fugacity index. The new full-kernel investigation gives an exact elliptic-gamma probe criterion and an annular tail bound, but also a controlled warning about the small-charge approximation. Positive symmetric trial densities can share the leading triangular density and action while giving opposite probe-contrast signs, because modes of order the inverse small-charge parameter contribute a narrower boundary layer. The construction is on a confined real fugacity ray and does not claim either density is an exact saddle. It shows what information the approximation lacks. The complete derivation and its four-charge limitations are in [instanton.md](../work/instanton.md).

No proof or counterexample of the specified window statement was located. That search is not an exhaustive open-status theorem; the earlier source inventory and its scope remain in [literature.md](../work/literature.md).

## Next investigation

The most concrete coefficient route remains an estimate on the distribution and phase of exponential coefficient mass in the scalar numerator or polynomial rank expansion. The cycle contraction retains a macroscopic core, the one-cycle Fourier-flow estimate explains a possible \(O(N^2)\) bulk degree scale, and the real boundary now has an exact crossover law. Extending such control to the benchmark's nonreal fifth-root phase, and then to coefficient extraction, is a specific next target. Neither literal degree reduction nor fixed-rank leading residues can settle it.

A genuinely different route is to solve the untruncated complex boundary-layer saddle problem identified by the instanton calculation. The missing data include the density correction and complex endpoint displacement at the same scale as the probe action. A one-variable saddle or trial density does not establish a counterexample: contour participation, independent four-charge stationarity, and cancellation control remain necessary.

The Macdonald route now controls full four-charge windows at the support boundary through an \(\exp[N^2g(z)]\) perturbation bound with \(g(z)\to0\). To reach positive interior rates, it would need substantially sharper control than the absolute polymer majorant, including a lower estimate preserving the signed coefficient. The sharp geometric facet asymptotic gives a further target for that comparison. Further finite-rank tables without a uniform error estimate would not address it.

## Completion assessment

The root entry has been read in full and the research question fixed according to its authoritative input. The geometric side has exact local benchmarks, sharp grading and facet bounds, and small- and large-charge asymptotics. The coefficient side now controls all support-boundary windows in the prescribed order of limits and includes exact cycle and Fredholm descriptions, a real-scalar crossover, and several precise obstructions to dropping phase information.

The essential completion requirement remains missing: upper and lower large-rank bounds for the exact signed coefficients throughout the interior, with the specified order of limits, or a controlled failure at one fixed interior point. No conclusion about the truth of the boxed proposition is claimed. The goal remains active.
