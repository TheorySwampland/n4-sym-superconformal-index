# A monodromy-weighted endpoint bound

This note gives an exact sufficient condition for [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md) by comparing the selected continuation with the reflected point in the physical strip. It uses the supplied finite-rank continuation baseline and the exact grouped OPE. The needed rank-uniform estimate is not proved for SYM. The derivation remains subject to separate review.

## Branch comparison

Write $r_b=2^{-1/2}$, $\theta_b=3\pi/4$, and $z_b=r_be^{i\theta_b}$. The point

\[
-z_b=\frac{1-i}{2}=r_be^{-i\pi/4}
\]

lies in the physical strip. It is reached from $r_b$ by a lower arc entirely inside that strip. The two dimension-ordered continuations therefore give

\[
H_N^\gamma(z_b)
=1+\lim_{L\to\infty}\sum_{0<\delta\leq L}
a_{\delta,N}r_b^\delta e^{3\pi i\delta/4},
\]

\[
H_N(-z_b)
=1+\lim_{L\to\infty}\sum_{0<\delta\leq L}
a_{\delta,N}r_b^\delta e^{-\pi i\delta/4}.
\]

Subtracting the same finite cutoffs and then taking their convergent limits yields the exact identity

\[
\boxed{
H_N^\gamma(z_b)-H_N(-z_b)
=\lim_{L\to\infty}\sum_{0<\delta\leq L}
a_{\delta,N}z_b^\delta\left(1-e^{-i\pi\delta}\right).
}
\tag{1}
\]

The power on the right uses the prescribed upper arc. Equivalently, its phase factor is $2i e^{i\pi\delta/4}\sin(\pi\delta/2)$. The identity contribution cancels. The even external exponent six ensures that the prefactor used to define $H_N$ introduces no extra sign under this half-turn.

This is a comparison, not a KMS replacement: the difference in (1) is precisely the part that a replacement of the endpoint by a physical-strip point would omit.

## Sufficient norm

Define the nonnegative possibly infinite quantity

\[
\mathcal W_N
=\sum_{\delta>0}|a_{\delta,N}|r_b^\delta
\left|1-e^{-i\pi\delta}\right|
=2\sum_{\delta>0}|a_{\delta,N}|r_b^\delta
\left|\sin\frac{\pi\delta}{2}\right|.
\tag{2}
\]

Exact dimension degeneracies are grouped before taking the absolute value, as in the problem. If $\mathcal W_N<\infty$, (1) and the triangle inequality give

\[
|H_N^\gamma(z_b)|\leq|H_N(-z_b)|+\mathcal W_N.
\]

Physical-strip spectral positivity bounds the first term. In the normalization of the problem,

\[
|H_N(-z_b)|
\leq |z_b|^6\beta^6G_N(\beta/2)
=8H_N(1/2).
\]

Hence

\[
\boxed{|H_N^\gamma(z_b)|\leq8H_N(1/2)+\mathcal W_N.}
\tag{3}
\]

Polynomial bounds $H_N(1/2)=O(c_N^q)$ and $\mathcal W_N=O(c_N^p)$ would prove the target with exponent $\max(p,q)$. There is no auxiliary-radius loss. The real OPE convergence alone does not imply finiteness or a rank bound for (2), and spectral positivity by itself does not supply a rank bound on $H_N(1/2)$.

The signed dimension sum in (1) is not the positive measure in an ordinary frequency-space spectral representation. Spectral positivity has been used only for the reflected physical-strip term. It gives no positivity statement for the monodromy-weighted coefficients.

Fixed-rank finiteness of this norm does follow from a stronger usual compact-CFT trace condition, without yielding a uniform estimate. If $Z_N^{\rm rad}(s)=\operatorname{Tr}e^{-sD_N}<\infty$ for every $s>0$, choose $r_0>r_b$ and $s=\log(r_0/r_b)$. Each grouped coefficient obeys $|a_{\delta,N}|r_0^\delta\leq2M_N(r_0)$, because it is a jump of the bounded partial sum. Since the number of distinct dimensions is no larger than the number of radial states,

\[
\mathcal W_N\leq2\sum_{\delta>0}|a_{\delta,N}|r_b^\delta
\leq4M_N(r_0)\,[Z_N^{\rm rad}(s)-1].
\]

This optional argument assumes the finite radial trace, not merely local finiteness of the dimension spectrum. Its right side can be exponentially expensive in rank, so it does not close the requested growth bound.

## Near-even-integer spectrum

For real dimensions,

\[
|1-e^{-i\pi\delta}|
\leq\pi\operatorname{dist}(\delta,2\mathbb Z).
\tag{4}
\]

Thus the criterion directly weights thermal OPE size by anomalous displacement from an even integer. An exactly even-dimensional contribution gives zero to (1), regardless of its coefficient. This does not bound that contribution separately; it puts it in the physical-strip comparison term.

For a complete cluster centered at an even integer $d$ with width $h_N$, (4) gives

\[
\mathcal W_N^{\rm cluster}
\leq\pi h_N\sum_{\delta\in I_N}|a_{\delta,N}|r_b^\delta.
\tag{5}
\]

In particular, width $O(c_N^{-1})$ and weighted total variation $O(c_N)$ imply an $O(1)$ cluster contribution to (2). This applies to the assumptions in the [dimension-eight block analysis](resonant-block.md) without constructing a pairwise transport plan. It also matches the mechanism of the classical logarithm: for resolved weights of order $c_N$ and displacements of order $c_N^{-1}$, their product can remain finite.

The norm need not vanish in that limit. Set $b_{\delta,N}=a_{\delta,N}r_b^\delta$ in the cluster and $m_{1,N}^{(b)}=\sum(\delta-d)b_{\delta,N}$. Taylor's remainder gives

\[
\mathcal W_N^{\rm cluster}
\geq\pi|m_{1,N}^{(b)}|
-\frac{\pi^2}{2}h_N^2\sum_{\delta\in I_N}|b_{\delta,N}|.
\tag{5a}
\]

For the conditional dimension-eight matching in the fixed-block note, the unweighted first moment tends to $A=-\pi^8/280$, so the weighted moment tends to $r_b^8A$. The actual block difference then has the finite nonzero limit

\[
\sum_{\delta\in I_N}a_{\delta,N}z_b^\delta(1-e^{-i\pi\delta})
\longrightarrow i\pi A z_b^8
=-\frac{i\pi^9}{4480}.
\]

Correspondingly, (5a) gives $\liminf\mathcal W_N^{\rm cluster}\geq\pi^9/4480$ under those assumptions. Setting every limiting dimension equal to eight before accounting for its growing coefficient would incorrectly erase this logarithmic contribution. For a growing family of packets, an upper bound on each weighted **absolute** first moment by $Cn^3$ would give $\sum_{n\leq T}\mathcal W_N^{(n)}=O(T^4)$. The signed classical logarithmic coefficient alone does not prove that absolute-moment hypothesis.

For the simple weighted pair $b_d=\eta^{-1}$ and $b_{d+\eta}=-\eta^{-1}$ with even $d$, its contribution to the monodromy norm is at most $\pi$, despite a sharp partial-sum norm $\eta^{-1}$. If the center $d$ is not an even integer, the same monodromy norm can diverge as $\eta^{-1}$ although the pair's combined continuation stays bounded. The [transport criterion](transport-bound.md) can preserve that more general cancellation. Neither criterion dominates the other in every spectrum.

For SYM, a useful concrete target is therefore a bound on the total anomalous-dimension-weighted thermal mass over complete low-energy clusters, together with the remainder outside them. Leading supergravity dimensions alone do not prove that the exact full spectrum is uniformly close to even integers. Massive string states, higher trace sectors, and the growing-dimension tail still require control.

## What a dispersive reconstruction must retain

[Barrat et al., arXiv:2506.06422v2, section 2.2](https://arxiv.org/html/2506.06422v2#S2.SS2) construct zero-separation image blocks from the discontinuity and discuss an arc ambiguity. The more explicit reconstruction statement in [Guo, Li and Shen, arXiv:2609.28627v1, section 3.2 and Appendix A](https://arxiv.org/html/2609.28627v1#S3.SS2) starts from a subtracted Cauchy contour inside the physical strip. Reduction of its remainder to a constant requires matching all local cut and pole data, suitable growth, and a compatible summation prescription. Its Appendix A.2 separately requires a summable majorant for interchanging spectral and image sums. These are reconstruction conditions, not a bound on (2).

The branch issue is visible in one image block without relying on an infinite sum. Put

\[
P_s(z)=\zeta_H(s,z)+\zeta_H(s,1-z),
\qquad s=6-\delta.
\]

The Hurwitz shift identity gives

\[
P_s(z+1)-P_s(z)=(-z)^{-s}-z^{-s}.
\tag{6}
\]

On the upper continuation to $z_b$, the physical branch of $-z_b$ has argument $-\pi/4$, so $(-z_b)^{-s}=e^{i\pi s}z_b^{-s}$. Although $P_s(1-z)=P_s(z)$, translating this analytically continued block by one is generally not an equality. Its extra term is exactly the factor in (1). At exceptional exponents one takes the appropriate analytic limit, including logarithms from exponent derivatives.

A contour formula can reconstruct the specified continued germ if its contour and cut contributions are continued together. A bound obtained by evaluating a physical-strip reconstruction at a shifted physical point, while dropping the change in cut contribution, would bound a different quantity. Equation (1) isolates that missing continuation term directly in the exact thermal OPE, without requiring a global image expansion.

## Outcome

The branch comparison provides a sufficient estimate tailored to the single endpoint and to the even-integer classical spectrum. It explains why large resolved coefficients need not imply large continuation: their anomalous displacement enters the monodromy itself. The outstanding task is a rank-uniform estimate of (2), or a more cancellation-preserving bound on the sum in (1), together with the completed physical midpoint amplitude. No such full SYM estimate has been obtained here.
