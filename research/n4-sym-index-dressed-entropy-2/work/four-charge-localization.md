# Gaussian localization of all four index charges

Date: 2026-10-28. The two exact local coefficient rates can be recovered from a Gaussian norm that localizes all four charges. This removes the need for transverse tangent data in a sufficient lower-bound target. The norm has not been evaluated at the gravitational rate, so the original proposition remains unresolved. The argument below is analytic and awaits independent review.

## Definition

Write \(n=N^2\), retain the original signed coefficients \(c_N(a)\), and set

\[
 Z_{N,\kappa}(\alpha)
 =\sum_{a\in\mathbb Z^4}|c_N(a)|^2
       \exp\!\left[-\frac{2\kappa}{n}|a-n\alpha|_2^2\right],
 \qquad
 G_{N,\kappa}(\alpha)=\frac1{2n}\log(1+Z_{N,\kappa}(\alpha)).
 \tag{1}
\]

The \(1\) retains zero or empty windows and every integer-rank subsequence. Put \(g^-_\kappa=\liminf_N G_{N,\kappa}\), \(g^+_\kappa=\limsup_N G_{N,\kappa}\), and let \(s_-,s_+\) denote the two local window rates in the [problem](../input/81-n4-sym-index-dressed-entropy.md).

**Theorem.** At every fixed \(\alpha\in\mathbb R^4\),

\[
 \boxed{\quad
 s_-(\alpha)=\lim_{\kappa\to\infty}g^-_\kappa(\alpha),
 \qquad
 s_+(\alpha)=\lim_{\kappa\to\infty}g^+_\kappa(\alpha).
 \quad}                                                     \tag{2}
\]

The limits on the right are decreasing. No concavity, differentiability, nonvanishing assumption, or exchange of the rank and localization limits is used. In particular, the quantified gravitational proposition is exactly equivalent to equality of these two limits with \(\widehat s_{\mathrm{dress}}(\alpha)\) throughout \(\mathscr D\).

## A global coefficient bound

Fix \(b>0\), and take the original Cauchy torus

\[
 |x_1|=|x_2|=|x_3|=e^{-2b},\qquad |p|=|q|=e^{-3b}.
\]

This is a torus in the four independent original variables, with \(q=x_1x_2x_3/p\). Define

\[
 \lambda=b(2,2,2,3),\qquad
 C_b=\sum_{m\ge1}
 \frac{3e^{-2bm}+3e^{-4bm}+2e^{-3bm}+2e^{-6bm}}
      {m(1-e^{-3bm})^2}<\infty.                              \tag{3}
\]

Indeed,

\[
 f=\frac{x_1+x_2+x_3-x_1x_2-x_1x_3-x_2x_3-p-q+2pq}
          {(1-p)(1-q)}.
\]

On the unitary integration cycle, \(|\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1|\le N^2-1\). The Haar measure has mass one. Cauchy's formula therefore gives, for all \(a\) and \(N\ge2\),

\[
 |c_N(a)|\le \exp(nC_b+\lambda\cdot a).                     \tag{4}
\]

This elementary bound is used only to control remote charge tails. It is not offered as a sharp entropy bound. It includes every Adams mode, the physical balance relation, and the SU subtraction.

## Recovery of the local rate

Let \(W=W_{N,\epsilon}(\alpha)\), \(M=\sum_{a\in W}|c_N(a)|\), and \(K=\#W=O_\epsilon(n^4)\). In the window, \(|a/n-\alpha|_2^2<4\epsilon^2\), so

\[
 1+Z_{N,\kappa}\ge
 e^{-8\kappa n\epsilon^2}
 \left(1+\sum_{a\in W}|c_N(a)|^2\right).
\]

Since \((1+M)^2\le2(1+K)(1+\sum_W|c_N|^2)\),

\[
 G_{N,\kappa}(\alpha)
 \ge L_{N,\epsilon}(\alpha)-4\kappa\epsilon^2
          -\frac{\log[2(1+K)]}{2n}.                        \tag{5}
\]

For each fixed \(\kappa\), first take the appropriate rank limit and then send \(\epsilon\downarrow0\). This proves

\[
 g^-_\kappa\ge s_-,\qquad g^+_\kappa\ge s_+.               \tag{6}
\]

For the converse, write \(u=a/n-\alpha\). The outside-window part \(Z^{\mathrm{out}}\) obeys, by (4),

\[
 Z^{\mathrm{out}}\le
 \sum_{\|u\|_\infty\ge\epsilon}
 \exp\{2n[C_b+\lambda\cdot\alpha+\lambda\cdot u
                                         -\kappa|u|_2^2]\}.
\]

Use

\[
 \lambda\cdot u\le\frac\kappa2|u|_2^2
                         +\frac{|\lambda|_2^2}{2\kappa}
\]

and split the remaining quadratic penalty in half. Uniformly in the translated lattice center,

\[
 \limsup_{N\to\infty}\frac1{2n}\log Z^{\mathrm{out}}
 \le C_b+\lambda\cdot\alpha+\frac{|\lambda|_2^2}{2\kappa}
                                  -\frac\kappa4\epsilon^2. \tag{7}
\]

The residual Gaussian lattice sum is \(O_\kappa(n^2)\); for example it is bounded by \((2+\sqrt{2\pi n/\kappa})^4\). This also proves convergence of the full sum (1), rather than assuming a finite charge cutoff.

For every fixed \(\epsilon>0\), choose \(\kappa\) sufficiently large that the right side of (7) is negative. The outside contribution then tends to zero exponentially, while

\[
 Z^{\mathrm{in}}\le M^2.
\]

It follows that

\[
 G_{N,\kappa}(\alpha)\le L_{N,\epsilon}(\alpha)+o(1).       \tag{8}
\]

Taking the lower or upper rank limit in (8), then \(\kappa\to\infty\), and finally \(\epsilon\downarrow0\), proves the opposite inequalities to (6). Monotonicity in \(\kappa\) follows directly from (1), completing the proof of (2). The estimates are uniform for centers in any fixed compact set when only the tail cutoff is at issue.

## A lower-bound target without a transverse tangent

The older scalar-Gaussian criterion uses a Gaussian in \(a_1\), exponential transverse weights, and a separate transverse concentration argument. Equation (2) gives an alternative target involving only the fully localized norm.

For example, to prove \(s_-(\alpha)\ge S>0\), it suffices to prove

\[
 \liminf_{N\to\infty}G_{N,\kappa_j}(\alpha)\ge S
 \quad\text{for an unbounded sequence }\kappa_j.             \tag{9}
\]

For each desired window, choose one \(\kappa_j\) for which (7) is negative and apply (8). No derivative in a transverse chemical potential is needed. Conversely, a single finite-strength bound \(g^+_\kappa(\alpha)<\widehat s_{\mathrm{dress}}(\alpha)\) would already disprove the proposed equality there, by (6). Neither bound has been obtained here.

This reformulation is compatible with nonconcave entropy. It does not replace the requested local rate with the concave envelope accessible from an ordinary grand-canonical Legendre transform.

## Exact heat-kernel representation

Choose any interior vector of logarithmic radii \(\beta\), and let

\[
 F_N(\theta)=\mathcal I_N(e^{-\beta+i\theta}),\qquad
 K_t(z)=\sum_{a\in\mathbb Z^4}e^{-t|a|_2^2}e^{ia\cdot z},
 \qquad t=\kappa/n.
\]

The torus measure below is normalized. Set

\[
 H_{N,\kappa,\alpha}(\theta)
 =e^{-\kappa n|\alpha|_2^2}
 \int_{\mathbb T^4}
 K_t\bigl(\theta-\phi-i(\beta+2\kappa\alpha)\bigr)
 F_N(\phi)\,d\phi.                                        \tag{10}
\]

The heat kernel is entire at every \(t>0\). Its Fourier coefficient at \(a\) is exactly

\[
 c_N(a)e^{-\kappa|a-n\alpha|_2^2/n}.
\]

Consequently Parseval gives

\[
 Z_{N,\kappa}(\alpha)
 =\int_{\mathbb T^4}|H_{N,\kappa,\alpha}(\theta)|^2d\theta. \tag{11}
\]

All index evaluations in (10) remain on the original legal torus. Complex translation acts on the entire heat kernel, not on the index across its poles. The signed gauge integral and the full phase convolution must be completed before taking the square in (11). A pointwise modulus bound before either operation need not preserve the desired pressure.

## Compatibility with the macroscopic signed residual

The pinned cache proves subquadratic error in the scalar-Gaussian coefficient norm for removal of low Newton rank, the entire \(x=1\) principal part, and subextensive regular-source insertion count. Those estimates extend to (1) without a new transverse tail calculation.

Write \(a=(a_1,a_\perp)\), \(\alpha=(\alpha_1,\alpha_\perp)\), and define the inherited scalar norm of an error array \(e_N\) by

\[
 \|e_N\|_{\kappa,\alpha_1,\eta}^2
 =\sum_a|e_N(a)|^2
 e^{-2\kappa(a_1-n\alpha_1)^2/n}e^{-2\eta\cdot a_\perp}.
\]

For every real \(\eta\), completing the square yields

\[
 \|e_N\|^{\mathrm{four}}_{\kappa,\alpha}
 \le \exp\!\left[n\left(\eta\cdot\alpha_\perp
                          +\frac{|\eta|_2^2}{4\kappa}\right)\right]
          \|e_N\|_{\kappa,\alpha_1,\eta}.                   \tag{12}
\]

Take \(\eta=t\eta_0\), where \(\eta_0\) is any strict transverse chemical potential, namely

\[
 (\eta_0)_2,(\eta_0)_3,(\eta_0)_4>0,\qquad
 (\eta_0)_2+(\eta_0)_3-(\eta_0)_4>0.
\]

If the scalar norm has \(n^{-1}\log(1+\|e_N\|)\to0\) for each fixed \(t>0\), (12) and then \(t\downarrow0\) give

\[
 \frac1n\log(1+\|e_N\|^{\mathrm{four}}_{\kappa,\alpha})
 \longrightarrow0.                                      \tag{13}
\]

No uniform estimate as \(t\downarrow0\) is needed: the rank limit is taken first. The elementary triangle inequality for \(1+\|\cdot\|\), and the difference of at most \(\log2/(2n)\) between its logarithm and (1), show that such errors preserve both \(g^-_\kappa\) and \(g^+_\kappa\) at every fixed strength.

Thus, adopting the cache's stated analytic estimates, (2) and (9) may be applied directly to its joint residual

\[
 \mathcal R_{N,J,R}
 =(1-\operatorname{PP}_{x=1})(1-x)
 \sum_{\ell=J}^{N}\frac{\sum_{r\ge R}B_{\ell,r}}
                            {(x;x)_{N-\ell}},
 \qquad J_N=o(N),\quad R_N=o(N^2).                        \tag{14}
\]

The error estimates used here are [source insertion](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/source-insertion-entropy.md), [joint rank and source reduction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/joint-rank-source-reduction.md), and their referenced earlier elimination theorem. Their evidence status is inherited; they are not independently re-certified here. The local recovery theorem (2) and heat-kernel identity (10) do not depend on those imported estimates.

## Fixed-strength variational formula

The upper pressure has the exact representation

\[
 g^+_\kappa(\alpha)
 =\sup_{\gamma\in\mathbb R^4}
       \{s_+(\gamma)-\kappa|\gamma-\alpha|_2^2\}.            \tag{15}
\]

For the lower pressure one always has

\[
 g^-_\kappa(\alpha)
 \ge\sup_{\gamma\in\mathbb R^4}
       \{s_-(\gamma)-\kappa|\gamma-\alpha|_2^2\},            \tag{16}
\]

but equality need not hold without additional information about rank subsequences.

To prove the lower inequalities in (15) and (16), use a coefficient window centered at \(\gamma\) in (5), replacing its distance bound by \((|\gamma-\alpha|_2+2\epsilon)^2\). Then take the appropriate rank limit and shrink that window. For the upper inequality in (15), the global bound (4) first suppresses the complement of a sufficiently large fixed charge ball. At each center in the ball, choose a small neighborhood whose limiting upper window rate is at most \(s_+\) at that center plus a prescribed error. A finite subcover suffices. The quadratic weight varies continuously across each chosen neighborhood, and a finite sum has the largest upper exponential rate of its terms. Sending the error to zero proves (15). The added \(1\) supplies rate zero, which the displayed supremum already includes by choosing \(\gamma=\alpha\), since \(s_+\ge0\).

The failure of a reverse inequality in (16) is a real order-of-limits issue. For an abstract integer coefficient array with its only nonzero coefficient of size \(\lfloor e^{Sn}\rfloor\) alternating between two distinct intensive charges, every local lower rate is zero. At their midpoint, however, the lower Gaussian pressure is positive whenever \(S\) exceeds the common quadratic penalty. This example concerns the general transformation, not the SU(N) index. Equation (2) remains valid because increasing \(\kappa\) eventually suppresses the alternate remote peak.

If both local rates coincide everywhere with a function \(s\), (15) and (16) instead force an actual fixed-strength limit with value

\[
 \sup_\gamma\{s(\gamma)-\kappa|\gamma-\alpha|_2^2\}.         \tag{17}
\]

In an application to the gravitational proposal, extending this assertion to all charge centers uses the separate zero-boundary and support statements from the old unit. At a differentiable point where \(\nabla s(\alpha)\ne0\), (17) is strictly greater than \(s(\alpha)\) for every finite \(\kappa\): a sufficiently short displacement along the gradient has linear entropy gain and only quadratic penalty. Thus the fixed-strength Gaussian pressure should not be identified with the unsmoothed gravitational entropy. The strong-localization limit in (2) is essential.

## Remaining problem

The full signed heat-convolved integral still needs a quadratic-rank asymptotic or a useful lower norm bound. Equations (2) and (14) isolate a target that retains all four charges and requires no separate transverse tangent, but do not establish that its value is gravitational. In particular, positivity of (11) after integration does not authorize a lower bound from a diagonal gauge configuration or an isolated signed trace term.
