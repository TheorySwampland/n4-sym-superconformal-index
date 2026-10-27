# Canonical pressure at a fixed strict modulus

Date: 2026-10-27. Batch 57. This synthesis extends the fixed-modulus finite-cover argument in [the zero-pressure spin wedge](spin-pressure-wedge-30.md), equations (7)–(9), to an arbitrary gravitational Legendre value, including the positive value at chemical scale one. The norm comparison and charge-tail estimate are established inputs from [the canonical norm theorem](toeplitz-norm.md) and [the coefficient envelope](envelope.md); they are credited and reused here, not claimed as new. The bounded facet estimate is the established full signed-coefficient estimate in [the normalized Pieri note](normalized-pieri.md#boundary-window-consequence), with its [global hook refinement](subexponential-hook.md).

The resulting statement is conditional on the original universal local-window equality: at each fixed strict modulus, all three canonical pressure limits must exist and equal the full gravitational Legendre pressure. This gives both an upper and a lower canonical test. It is not a converse theorem reconstructing every local entropy from canonical data. No old calculation or independent review is performed; the new extension awaits separate review.

## Exact support and canonical norm

Write \(n=N^2\). The exact support cone, original grading, and strict convergence chamber are

\[
 \begin{aligned}
 C&=\{a\in\mathbb R^4:a_i\ge0,\ a_i+a_4\ge0\quad(i=1,2,3)\},\\
 h(a)&=2(a_1+a_2+a_3)+3a_4,\\
 K&=\{\beta\in\mathbb R^4:\beta_i>0,\ \beta_4>0,
       \ \beta_1+\beta_2+\beta_3-\beta_4>0\}.
 \end{aligned}
\tag{1}
\]

The coefficients vanish outside \(C\cap\mathbb Z^4\), and the original gravitational domain is \(\mathscr D=\operatorname{int}C\), as proved in [the dressing geometry](geometry.md). Fix \(\beta\in K\) independently of rank. Use the original four fugacities \((x_1,x_2,x_3,p)=e^{-\beta+i\vartheta}\), always with \(q=x_1x_2x_3/p\), and define

\[
 \begin{aligned}
 \mathcal A_N(\beta)&=\sum_a|c_N(a)|e^{-\beta\cdot a},\\
 \mathcal Q_N(\beta)&=\left(\sum_a|c_N(a)|^2e^{-2\beta\cdot a}\right)^{1/2}
 =\|\mathcal I_N(e^{-\beta+i\vartheta})\|_{L^2(d^4\vartheta/(2\pi)^4)},\\
 \mathcal M_N(\beta)&=\max_{\vartheta\in\mathbb T^4}
       |\mathcal I_N(e^{-\beta+i\vartheta})|.
 \end{aligned}
\tag{2}
\]

Here \(\mathcal Q_N\) is the norm, not its square. The vacuum coefficient is one. The established absolute coefficient majorant and norm comparison give

\[
 \begin{gathered}
 1\le\mathcal Q_N\le\mathcal M_N\le\mathcal A_N
 \le e^{(n-1)H(\beta)},\qquad H(\beta)<\infty,\\
 \mathcal A_N\le C_\beta(1+n)^2\mathcal Q_N+e^{-n}.
 \end{gathered}
\tag{3}
\]

The explicit positive letter sum defining \(H\) is in [the envelope note](envelope.md#a-uniform-majorant), equation (1). The second line is [the canonical norm theorem](toeplitz-norm.md#canonical-norm-equivalence), equation (2). In particular the three scaled logarithms differ by \(O_\beta(\log(1+n)/n)\), without assuming that any limit exists. This comparison is locally uniform on compact subsets of \(K\).

## Established charge-tail control

An explicit coercivity constant is

\[
 \kappa_\beta=
 \min\left\{\frac{\beta_1}{2},\frac{\beta_2}{2},\frac{\beta_3}{2},
 \frac{\beta_4}{3},
 \frac{\beta_1+\beta_2+\beta_3-\beta_4}{3}\right\}>0.
\tag{4}
\]

Indeed the five generators of \(C\) are \(e_1,e_2,e_3,e_4\) and \((1,1,1,-1)\), with respective gradings \(2,2,2,3,3\). Thus \(\beta\cdot a\ge\kappa_\beta h(a)\) on the whole support. Since \(\beta/2\in K\), the existing finite-rank majorant yields

\[
 \boxed{
 \sum_{h(a)>Rn}|c_N(a)|e^{-\beta\cdot a}
 \le e^{-\kappa_\beta Rn/2}\mathcal A_N(\beta/2)
 \le\exp\left[n\left(H(\beta/2)-\frac{\kappa_\beta R}{2}\right)\right].
 }
\tag{5}
\]

This is the same tightness bound used in [the spin-wedge argument](spin-pressure-wedge-30.md), equation (8). It holds at every rank, controls all charges at once, and tends to an arbitrarily negative upper exponent as the fixed cutoff \(R\) increases. No coefficient-counting estimate is required for this tail. The tail of the squared-coefficient norm, after taking its square root, is at most the left side of (5).

The polynomial norm comparison in (3) can equivalently be understood by choosing \(R\) so the last exponent in (5) is at most \(-1\), then applying Cauchy–Schwarz on the \(O_R(n^4)\) lattice points with \(h(a)\le Rn\). This is an explanation of the established comparison, not an additional hypothesis. In particular a lower bound at a single phase of the **full exact index** transfers to its full \(L^2\) norm with only a polynomial loss in rank.

## The exact scope of the facet input

The needed boundary input is stronger than a pointwise statement at one facet charge. For each fixed \(L_0>0\), the [normalized Pieri estimate](normalized-pieri.md#boundary-window-consequence) proves for the complete original \(SU(N)\) signed coefficients

\[
 \begin{split}
 &\limsup_{N\to\infty}\frac1n\log\left(
 1+\sum_{\substack{0\le a_3\le\epsilon n\\
 0\le a_1,a_2\le L_0n\\
 -\epsilon n\le a_4\le L_0n}}
 |c_N(a)|\right)\\
 &\hspace{20mm}\le
 2\pi\sqrt{L_0\epsilon}
 +O_{L_0}\left(\epsilon\log\frac1\epsilon\right)
 =:\omega_{L_0}(\epsilon),\qquad
 \omega_{L_0}(\epsilon)\longrightarrow0.
 \end{split}
\tag{6}
\]

The rank limit comes first at each fixed \(\epsilon\); the radius-dependent prefactor in that proof is independent of rank. All four original charge labels remain independent. Equation (6) is a sum over a whole bounded facet strip, not a claim about unsigned five-charge cohomology or a selected residue component.

The exact charge symmetries are permutations of the first three coordinates and the spin exchange

\[
 \mathscr R(a)=(a_1+a_4,a_2+a_4,a_3+a_4,-a_4),\qquad
 c_N(\mathscr R(a))=c_N(a),\qquad h(\mathscr R(a))=h(a).
\tag{7}
\]

The latter follows from the exact interchange \(p\leftrightarrow q\). It preserves the original graded expansion and the support cone. These symmetries cover all six facets \(a_i=0\) and \(a_i+a_4=0\).

For clarity, on \(C\) one has \(a_i\le h(a)/2\), \(a_i+a_4\le h(a)/2\), and \(|a_4|\le h(a)/3\). This follows by writing either
\(a=(b_1,b_2,b_3,k)\) or
\(a=(b_1+k,b_2+k,b_3+k,-k)\), with \(b_i,k\ge0\); in both cases \(h=2\sum_i b_i+3k\).
Thus after any symmetry in (7), a set with \(h(a)\le Rn\) and one facet coordinate at most \(\epsilon n\) lies inside the box of (6) with \(L_0=R\). Its fourth coordinate is at least minus its small third coordinate, by the support inequalities.

Define the compact boundary strip

\[
 \mathcal F_{R,\epsilon}
 =\left\{\alpha\in C:h(\alpha)\le R,\quad
 \min_{1\le i\le3}(\alpha_i,\alpha_i+\alpha_4)\le\epsilon\right\}.
\tag{8}
\]

Since \(\beta\cdot a\ge0\) on \(C\), the six unweighted bounds (6) imply the weighted bound

\[
 \limsup_{N\to\infty}\frac1n
 \log\left(1+\sum_{a/n\in\mathcal F_{R,\epsilon}}
 |c_N(a)|e^{-\beta\cdot a}\right)
 \le\omega_R(\epsilon).
\tag{9}
\]

The finite union costs no quadratic exponent. Taking \(\epsilon\downarrow0\) at fixed \(R\) removes the entire compact support boundary, including all intersections and the origin. No uniformity as \(R\to\infty\) is assumed for the facet constant.

## Interior finite cover at positive pressure

Set

\[
 P_{\mathrm{grav}}(\beta)
 =\sup_{\alpha\in\mathscr D}
 \bigl[\widehat s_{\mathrm{dress}}(\alpha)-\beta\cdot\alpha\bigr].
\tag{10}
\]

Small regular cores approaching zero show \(P_{\mathrm{grav}}(\beta)\ge0\). First use only the upper half of the original assertion,
\(s_+(\alpha)\le\widehat s_{\mathrm{dress}}(\alpha)\) for every \(\alpha\in\mathscr D\), and suppose the value in (10) is finite.

For fixed \(R,\epsilon>0\), the remaining interior set

\[
 \mathcal K_{R,\epsilon}
 =\left\{\alpha\in C:h(\alpha)\le R,\quad
 \min_{1\le i\le3}(\alpha_i,\alpha_i+\alpha_4)\ge\epsilon\right\}
\tag{11}
\]

is a compact subset of \(\mathscr D\). Fix \(\tau>0\). At each point \(\alpha\) of this compact set, the definition of the iterated upper local rate supplies a fixed window radius \(r_\alpha>0\) such that

\[
 \begin{gathered}
 \limsup_{N\to\infty}\frac1n
 \log\left(1+\sum_{a\in W_{N,r_\alpha}(\alpha)}|c_N(a)|\right)
 \le\widehat s_{\mathrm{dress}}(\alpha)+\tau,\\
 r_\alpha\|\beta\|_1\le\tau.
 \end{gathered}
\tag{12}
\]

The smaller open windows of radii \(r_\alpha/2\) cover \(\mathcal K_{R,\epsilon}\), so finitely many suffice. For each of these finitely many centers, the weighted mass in its full radius-\(r_\alpha\) window has upper exponent at most
\(\widehat s_{\mathrm{dress}}(\alpha)-\beta\cdot\alpha+2\tau\le P_{\mathrm{grav}}(\beta)+2\tau\).
The number of windows and their eventual-rank thresholds are fixed before taking the rank limit. Hence

\[
 \limsup_{N\to\infty}\frac1n
 \log\left(\sum_{a/n\in\mathcal K_{R,\epsilon}}
 |c_N(a)|e^{-\beta\cdot a}\right)
 \le P_{\mathrm{grav}}(\beta)+2\tau,
\tag{13}
\]

with the empty-sum case interpreted as \(-\infty\). This argument does not require uniform convergence of local rates or continuity of the entropy. The local upper-window definition itself supplies the neighborhoods needed for compactness.

Combining (5), (9), and (13) covers every coefficient exactly up to harmless overlaps. It gives

\[
 \limsup_{N\to\infty}\frac1n\log\mathcal A_N(\beta)
 \le\max\left\{
 P_{\mathrm{grav}}(\beta)+2\tau,
 \omega_R(\epsilon),
 H(\beta/2)-\frac{\kappa_\beta R}{2}\right\}.
\tag{14}
\]

After the all-integer-rank upper limit, send \(\tau\downarrow0\), then \(\epsilon\downarrow0\) with \(R\) fixed, and finally \(R\to\infty\). Since \(P_{\mathrm{grav}}\ge0\), this proves the desired upper implication

\[
 \boxed{
 s_+(\alpha)\le\widehat s_{\mathrm{dress}}(\alpha)
 \text{ for every }\alpha\in\mathscr D
 \quad\Longrightarrow\quad
 \limsup_{N\to\infty}N^{-2}\log\mathcal A_N(\beta)
 \le P_{\mathrm{grav}}(\beta).
 }
\tag{15}
\]

This is the positive-pressure extension of the earlier zero-wedge finite-cover argument.

## Matching lower bound and conditional equality

The lower implication uses one fixed original window at a time, as in [the window-to-norm derivation](four-phase-gravitational-pressure-56.md). A window contains \(O_\epsilon(n^4)\) lattice points, so Cauchy–Schwarz gives

\[
 \mathcal Q_N(\beta)
 \ge\frac{e^{-n(\beta\cdot\alpha+\epsilon\|\beta\|_1)}}
 {\sqrt{\max\{1,\#W_{N,\epsilon}(\alpha)\}}}
 \sum_{a\in W_{N,\epsilon}(\alpha)}|c_N(a)|.
\tag{16}
\]

On \(\mathscr D\), the comparison entropy is positive. Thus the lower half of the original assertion permits removal of its added one at a positive exponential rate. First take the all-integer-rank lower limit in (16), then shrink the window and finally take the supremum over fixed centers. This gives

\[
 \boxed{
 s_-(\alpha)\ge\widehat s_{\mathrm{dress}}(\alpha)
 \text{ for every }\alpha\in\mathscr D
 \quad\Longrightarrow\quad
 \liminf_{N\to\infty}N^{-2}\log\mathcal Q_N(\beta)
 \ge P_{\mathrm{grav}}(\beta).
 }
\tag{17}
\]

Under the complete universal assertion, (3) and (17) also force the value in (10) to be finite, bounded above by \(H(\beta)\). Consequently (15) applies. The norm squeeze proves the full conclusion:

\[
 \boxed{
 \begin{aligned}
 \lim_{N\to\infty}N^{-2}\log\mathcal A_N(\beta)
 &=\lim_{N\to\infty}N^{-2}\log\mathcal Q_N(\beta)\\
 &=\lim_{N\to\infty}N^{-2}\log\mathcal M_N(\beta)
 =P_{\mathrm{grav}}(\beta),\qquad\beta\in K\text{ fixed}.
 \end{aligned}}
\tag{18}
\]

The squared \(L^2\) integral has twice this exponent. All limits run through all integer ranks. No additional radial continuity argument is needed for the phase supremum: \(\mathcal Q_N\le\mathcal M_N\le\mathcal A_N\) already suffices once the outer quantities have matching rates.

## Consequence and boundary limitation

At \(\beta=(1,1,1,1/17)\), the [new gravitational certificate](gravitational-canonical-pressure-57.md) gives

\[
 0.30682646<P_{\mathrm{grav}}(\beta)<0.306827.
\tag{19}
\]

Thus the universal assertion would force the common full canonical rate into this interval, not merely above its lower endpoint. A proved full-index upper rate below the lower endpoint, or a proved full-index lower rate above the upper endpoint, would contradict it. A single actual full-phase lower bound above the upper endpoint is enough by the existing norm comparison (3); a formal saddle or the pure-mode diagnostic is not such a bound.

An overshoot would force failure at a fixed interior charge, rather than only along escaping charges. To see this directly, first use (5) to restrict the excessive canonical mass to a fixed bounded grading region. Then use (9) to exclude a sufficiently thin compact boundary strip. Among only \(O(n^4)\) remaining coefficients, one carries the excessive exponent up to a polynomial loss. A convergent subsequence of its intensive charges has a limit \(\alpha\in\mathscr D\). Every fixed window about that limit contains the selected coefficients eventually along that subsequence. Their weighted exponent exceeds \(P_{\mathrm{grav}}\), hence their unweighted upper local rate exceeds \(P_{\mathrm{grav}}+\beta\cdot\alpha\ge\widehat s_{\mathrm{dress}}(\alpha)\). This contradicts the original upper local equality at that fixed point.

The [batch-56 observation](four-phase-gravitational-pressure-56.md) that the local assertion alone supplies no canonical upper bound remains correct without the extra tail and facet inputs. Those established inputs close the implication here precisely because \(\beta\) is fixed in the strict chamber. This note makes no uniform claim for rank-dependent moduli approaching or leaving its boundary: \(\kappa_\beta\) can vanish, \(H(\beta/2)\) can grow, and the necessary charge cutoff need not stay fixed. In particular this argument does not replace the unresolved charge-capture estimates at the rank-dependent fifth-root regulator.

Finally, (18) is a necessary consequence of the universal local statement, not an equivalence with it. Canonical Legendre data can fail to recover nonconcave or unexposed local entropy, including dressed plateaux. The original universal proposition remains unresolved.
