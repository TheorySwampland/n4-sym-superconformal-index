# Research report

Date: 2026-10-16. Status: **unresolved; exploration remains active**.

The universal equality in [Physics Atlas #81](../input/81-n4-sym-index-dressed-entropy.md) has neither been proved nor refuted. The strongest new coefficient result is a rigorous upper bound that matches the gravitational entropy to leading order along every fixed interior large-charge ray. A separate Macdonald argument gives a rank-independent absolute convergence region near each support facet, with exponential convergence to the stable index. Neither result supplies a positive local lower bound at a fixed interior point. The new derivations are recorded in full but have not undergone a separate independent review.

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

The optimized boson-and-fermion Fock upper bound for the exact coefficient rate exceeds this by a universal leading factor \(1.283656615\ldots\). Retaining Haar repulsion now improves that factor to one, as detailed below. These are additional \(T\to\infty\) asymptotics, not an interchange with the required \(N\to\infty\) limit. The geometric proof and the earlier, separately labelled exploratory scan are in [entropy-bound-scaling.md](../work/entropy-bound-scaling.md) and [entropy-bound-scan.md](../work/entropy-bound-scan.md).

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

The coefficient symmetries give the same result at every other facet. Nonnegativity gives the corresponding lower rate zero. This agrees with the continuous zero-boundary extension of the comparison entropy. The original proposition excludes this boundary; positive interior rates are still unproved. The complete derivation, including its constants and order of limits, is in [macdonald-cycle.md](../work/macdonald-cycle.md). Its original \(O_L(\epsilon^{1/4})\) upper modulus is improved below. An attempted ordinary quantum-Lax trace shortcut fails already in rank two, as recorded in [macdonald-lax.md](../work/macdonald-lax.md).

## Absolute convergence near a facet

The all-mode argument can retain the corners of the source and target partitions. On homogeneous degree \(d\), the resulting multiplication bound is

\[
\|\mathsf A_m^{(d)}\|\leq K^m\sqrt{d+m+1},
\]

with no rank dependence. Ordering inserted modes increasingly then proves the cycle-sensitive estimate

\[
\|\mathcal L_{N,\lambda}\|\leq M D^{|\lambda|}z_\lambda.
\]

This preserves the full plethystic multiplicity denominator. Summing it gives an explicit nonempty open region of four fugacity radii next to each facet in which the complete absolute coefficient norm is bounded independently of rank. On every compact subregion, exact coefficient stability further gives

\[
\|\mathcal I_N-\mathcal I_\infty\|\leq M'e^{-cN}.
\]

The stable index is nonzero there, so the exact index also has zero canonical pressure uniformly over the corresponding torus. All four charge labels remain independent throughout these estimates. The proof and explicit convergence condition are in [corner-insertion.md](../work/corner-insertion.md).

A global hook bound \(\|b_\nu^{\pm1}\|\leq e^{A\sqrt{|\nu|}}\) removes an unnecessary exponential insertion cost. Normalizing the row interactions and summing inactive leaves sharply improves the remaining radius constant to \(\log C(e^{-\beta},V)\leq\pi^2/(2\beta)+O(\log(1/\beta))\), uniformly in the second Macdonald radius \(V\). Macdonald duality supplies a second region. Combining them, for fixed \(a,b,d>0\), yields

\[
s_+(a,b,\epsilon,d)
\leq2\pi\sqrt{\min(a,b,d)\epsilon}
+O_{a,b,d}\!\left(\epsilon\log(1/\epsilon)\right),
\]

and at zero spin difference

\[
s_+(a,b,\epsilon,0)
\leq2\epsilon\log(1/\epsilon)+O_{a,b}(\epsilon).
\]

Here \(s_+\) is the upper local rate defined in the question. Bounded facet windows also have an \(O_L(\sqrt\epsilon)\) modulus. These bounds remain above the geometric facet asymptotics and supply no contradiction. The full derivations are in [subexponential-hook.md](../work/subexponential-hook.md) and [normalized-pieri.md](../work/normalized-pieri.md).

The remaining loss has an exact algebraic description. The finite-rank departure from the stable cycle recursion is a commutator with the diagonal finite-variable Macdonald norm operator. Normal ordering resums the full perturbation into an occupation trace with weights

\[
1-w_m=\frac{(1-u^m)(1-z^m)}{1-(tuz/v)^m}.
\]

The trace is always coefficientwise formal; its absolute convergence is proved separately on a smaller region. These identities isolate the cancellation that the positive insertion bound discards, but do not bound it at \(N^2\) charge. See [macdonald-ward.md](../work/macdonald-ward.md).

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

## Nonreal scalar root

The Hall–Littlewood trace now has an exact root-of-unity factorization. At a primitive \(d\)th root, the multiplicities of each partition split into a remainder less than \(d\) and groups of \(d\); the latter contribute only the residual couplings \(g_{dj}\). At the benchmark's fifth root every \(g_{5j}\) vanishes. The restricted trace still permits partition lengths proportional to \(N\) at transverse degree \(O(N^2)\); it is not a bounded-rank formula.

Every root jet is also determined by an exact rank difference identity:

\[
(1-t^d)^k\mid\Delta_d^kF_n(t,g).
\]

The complete polar principal part at rank \(N\) therefore retains ranks up to \(N-d\). An exact invertible Gaussian-binomial transform connects the length trace to the polynomial rank expansion. Its cumulative norms differ by at most \(2^N\), so their \(N^2\) rates agree; its scalar-charge shifts prevent the same inference for local windows. The factorization, all-jet interpolation, and transform are in [hl-root.md](../work/hl-root.md).

The rank weights explain why the leading root residue cannot approximate the entropy regime uniformly. If \(t_N=\zeta\rho_N\), \(\rho_N\uparrow1\), and \(-\log(1-\rho_N)=o(N)\), then

\[
\sup_{0\leq l\leq N}N^{-2}\left|\log\left|
\prod_{j=N-l+1}^N(1-t_N^j)\right|\right|\longrightarrow0.
\]

Thus every inverse-power radial approach gives only a subexponential penalty even to macroscopic residual length. An exponentially fine approach \(1-\rho_N=e^{-aN+o(N)}\) instead gives penalty \(-a(l/N)/d\) at speed \(N^2\). This concerns the exact weights, not the signed partition sum; see [root-scalar.md](../work/root-scalar.md).

At the fifth-root benchmark, a triangular similarity removes the non-trace-class scalar rotation from the relative fermion determinant, leaving an explicit trace-class commutator defect \(E_\zeta\). It gives the ordinary, rank-by-rank Gaussian expectation

\[
Q_N(\zeta)=\mathbb E\,[s^N]
\det\!\left(1+s(1+sD_\zeta)^{-1}E_\zeta\right).
\]

All five Fourier channels remain infinite-dimensional. Fixed Gaussian fields, and uniformly fields of amplitude \(o(N)\), have zero \(N^2\) rank growth; positive growth can only come from fields on the scale of \(N\) or larger. An explicit full-mode upper bound on the absolute Gaussian expectation is approximately \(4.388662009\), which remains far above the formal canonical action \(3\pi/(2\sqrt{15})\simeq1.21673360\). It is a bound on normalized rank coefficients, not on the requested local entropy. The exact determinant, integrability statement, and remaining phase problem are in [fermion-root.md](../work/fermion-root.md).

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

where \(\rho\) is a probability measure on the eigenvalue circle. Consequently the upper local rate is at most \(U_{\mathcal C}(\alpha):=\inf_\beta[\beta\cdot\alpha+\mathcal C(\beta)]\). An elementary finite-rank proof, finite moment relaxations, and an analytic phase witness excluding a simple zero-pressure contradiction are in [canonical-bound.md](../work/canonical-bound.md).

The leading high-temperature value of this upper pressure is now determined globally over all four fugacity phases and all eigenvalue probability measures. With \(\omega_1=\beta_4\), \(\omega_2=\sum_i\beta_i-\beta_4\), it is

\[
\mathcal C(\beta)\sim\frac{\pi^3}{6\sqrt3\,\omega_1\omega_2}.
\]

The precise mild condition on the electric potentials is \(\omega_1\omega_2 B_0(\beta)\to0\), where \(B_0=-\sum_i\log(1-e^{-\beta_i})-\sum_{i<j}\log(1-e^{-\beta_i-\beta_j})\). No bounded ratio between the angular potentials is required. A matching one-sided lower estimate for this upper model holds without that condition. The proof controls the mode tail uniformly, classifies every possible limiting angular root, and proves the sharp cubic Bernoulli bound for an arbitrary eigenvalue difference measure. A smooth measure approaching a clump attains the limit; no dominance of that clump in the original complex integral is assumed.

Consequently, for every fixed interior ray \(u=(u_1,u_2,u_3,v)\), putting \(m=\min_i u_i\),

\[
U_{\mathcal C}(Tu)
\sim\pi\sqrt3\left[\frac{m(m+v)}2\right]^{1/3}T^{2/3}
\sim\widehat s_{\rm dress}(Tu),
\qquad
\limsup_{T\to\infty}
\frac{s_+(Tu)}{\widehat s_{\rm dress}(Tu)}\leq1.
\]

This is a matching leading upper bound for the exact coefficient envelope in an additional large-charge limit, taken after the prescribed large-rank local rate. It gives no lower bound and no equality at fixed \(\alpha\). A counterexample certificate from this route would require controlled finite-potential corrections; none has been obtained. The derivations are in [cardy-bound.md](../work/cardy-bound.md) and [cardy-phase.md](../work/cardy-phase.md).

## Bethe pressure obstruction

A standard Bethe-root expression cannot supply a full-index lower bound solely because its real action is positive. There is an explicit open region illustrating the failure. At

\[
\tau=i,\qquad\Delta_1=\Delta_2=\Delta_3=(-1+2i)/3,
\]

the fixed-fugacity standard-root expression has rate \(2\pi/27>0\), whereas the exact index is uniformly bounded in rank on the entire four-dimensional fugacity torus and has canonical maximum pressure zero. The first statement uses the exact-root asymptotic and nonzero prefactor from [Mamroud, §3, Eq. (3.9)](https://arxiv.org/html/2212.11925v4#S3); the second follows directly from a strictly subcritical absolute-letter character majorant.

The unconditional conclusion is this pressure separation. Actual cancellation among residues follows only if the chosen contour retains that root with a nonzero conventional coefficient. No all-rank contour-participation theorem at this point was extracted from the checked sources, so exclusion or a different weight remains possible. An algebraically defined complementary remainder does not settle that issue.

The same investigation proves sufficient phase-separation criteria for a complete expansion and gives a counterexample to replacing them by polynomial root count and pairwise gradient separation. It also verifies that the standard cubic root action matches the geometric canonical expression exactly on its physical stationary branch, including finite chemical potential. Thus this action itself supplies no finite-potential mismatch. An equal-angular result would still aggregate one charge direction and would not directly establish a four-charge window. Full derivations, source scope, and all contour qualifications are in [bethe-pressure.md](../work/bethe-pressure.md).

## Literature lead

The primary-source search added exact Macdonald and elliptic-Macdonald representations and a correctly projected equal-charge calculation. A newly identified paper, [Huang, 2610.18452v1, submitted 13 October 2026](https://arxiv.org/html/2610.18452v1#S2), proves the single-sum giant-graviton formula using Hall–Littlewood traces and a coefficientwise continuation prescription. This supplies a useful exact framework, including the finite-rank identity used above, but not uniform \(N^2\)-charge asymptotics. The three-species full-index expansion is outside that paper's proved scope.

[Holden, 2604.00095v1](https://arxiv.org/html/2604.00095v1) finds an instanton instability in Fourier truncations of the equal-fugacity index. The new full-kernel investigation gives an exact elliptic-gamma probe criterion and an annular tail bound, but also a controlled warning about the small-charge approximation. Positive symmetric trial densities can share the leading triangular density and action while giving opposite probe-contrast signs, because modes of order the inverse small-charge parameter contribute a narrower boundary layer. The construction is on a confined real fugacity ray and does not claim either density is an exact saddle. It shows what information the approximation lacks. The complete derivation and its four-charge limitations are in [instanton.md](../work/instanton.md).

The complex continuation has now been reduced, under explicit matched-profile assumptions, to a scalar gap equation with exact full-mode symbol

\[
\widehat K_{\rm eff}(k)=\frac{8\pi\sinh^3k}{k\cosh3k}.
\]

The standard fixed-cutoff branches have negative algebraic probe action at sufficiently small charge for every fixed cutoff, but their endpoints lie outside the ordinary Fourier convergence strip of the untruncated interaction. Retained continuation data suggest approach to the first matter pole; they do not certify that limit or a contributing saddle. At a hypothetical symmetric collision with that pole, the local exponent must obey \(\cos(\pi\alpha)=-3/2\), excluding a generic square-root edge. The outer matching constant, global contour, and coefficient extraction remain unresolved. The reduction and its numerical limitations are in [complex-instanton.md](../work/complex-instanton.md), with derivations in [complex-layer-symbol.md](../work/complex-layer-symbol.md) and [complex-endpoint.md](../work/complex-endpoint.md).

No proof or counterexample of the specified window statement was located. That search is not an exhaustive open-status theorem; the earlier source inventory and its scope remain in [literature.md](../work/literature.md).

## Next investigation

The highest-value missing result is a lower estimate preserving the signed coefficient at a fixed interior point. The benchmark now has two exact nonreal-root descriptions that retain macroscopic information: the complete Hall–Littlewood root jets and the five-channel Fredholm defect. The latter isolates Gaussian fields of size \(N\) as the possible exponential mechanism. A useful next step is to control their complex average together with the scalar rank convolution and charge localization. An upper bound on their absolute mass alone does not answer that question.

The canonical upper model is now sharp at leading large charge. Finite-potential control could still yield a counterexample certificate, but the exact agreement of the standard-root action with the geometric canonical branch rules out obtaining one merely from an omitted root prefactor. A positive canonical lower estimate would instead require a complete contributing expansion with a controlled remainder, followed by four-variable localization; the new Bethe pressure example shows why root existence and generic phase arguments are insufficient.

For a different possible failure mechanism, solve the scalar complex-gap equation with its outer matching constant and matter-pole endpoint behavior. Increasing the ordinary Fourier cutoff does not provide a controlled continuation of the observed branch. Even a full solution would still need contour participation and independent four-charge stationarity before it could challenge the proposed local rate.

The Macdonald convergence theorem closes the previous repeated-cycle estimate. Its next unresolved object is the explicit finite-rank boundary commutator, or equivalently the diagonal occupation weights after normal ordering. Bounding the cancellation there could improve the \(O(\epsilon\log(1/\epsilon))\) upper estimate toward the linear geometric facet law. The present absolute convergence region gives neither that improvement nor a positive interior lower bound.

## Completion assessment

The root entry has been read in full and the research question fixed according to its authoritative input. The geometric side has exact local benchmarks, sharp grading and facet bounds, and small- and large-charge asymptotics. The coefficient side now has a matching leading upper bound along every interior large-charge ray, a rank-independent convergence region near each facet, exact nonreal-root descriptions retaining macroscopic rank, and precise obstacles to inferring a lower bound from a single formal or Bethe contribution.

The essential completion requirement remains missing: upper and lower large-rank bounds for the exact signed coefficients throughout the interior, with the specified order of limits, or a controlled failure at one fixed interior point. No conclusion about the truth of the boxed proposition is claimed. The goal remains active.
