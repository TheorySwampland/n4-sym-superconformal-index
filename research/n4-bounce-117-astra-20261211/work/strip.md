# A time-axis test without spatial assumptions

The zero-momentum issue in [the midpoint argument](midpoint.md) can be avoided entirely at the cost of retaining one more signed low window. This version uses only the time-axis positive spectral representation, KMS reflection, the normalized leading singularity and the dimension-ordered OPE in [#117](../input/problem.md). No thermal clustering, positive thermal OPE, bound on the number of states, or convergence uniform in rank is needed.

## Two functionals that miss every exact even dimension above six

Set $g(z)=z^{-6}H(z)$ on the physical strip. Fix any $0<d<r<1/2$. Use the compact commutator test $\mathcal B$ in [midpoint (4), (8)–(9)](midpoint.md), with support $[-d,d]$ and spectral weight comparable to $\omega(1-e^{-\omega})(1+\omega^2)^{-6}$. In particular
$$
\mathcal B=\lim_{L\to\infty}\sum_{\delta\le L}a_\delta L_d(\delta)\ge0,\qquad
|g''(z)|\le C_d\mathcal B\,\min(\Re z,1-\Re z)^{-13},
$$
where $a_0=1$ and $L_d$ denotes the power test. The proof is purely temporal. KMS gives $g'(1/2)=0$. On the segment from $1/2$ to $z$ with $\Re z>0$ and $|z|\le1/2$, Taylor's formula therefore gives
$$
|g(z)-g(1/2)|\le C_d'\mathcal B\,(\Re z)^{-13}.
\tag{1}
$$

Introduce the half-circle average
$$
\begin{aligned}
\mathcal J_r&=\frac1\pi\int_{-\pi/2}^{\pi/2}
 (1+e^{2i\theta})^{13}g(r e^{i\theta})\,d\theta\\
&=\lim_{L\to\infty}\sum_{\delta\le L} a_\delta r^{\delta-6}K(\delta),\\
K(\delta)&=\sum_{j=0}^{13}\binom{13}j
 \operatorname{sinc}\big(\pi(\delta-6+2j)/2\big),
\qquad \operatorname{sinc}(x)=\sin(x)/x,\quad\operatorname{sinc}(0)=1 .
\end{aligned}
\tag{2}
$$
The endpoints use the finite-rank radial lift. Real dimension-ordered convergence at any larger radius and partial summation give uniform convergence on this arc at each fixed rank. Its symmetry makes $\mathcal J_r$ real. The average of the polynomial factor is one. Its absolute value is $(2\cos\theta)^{13}$, canceling the possible boundary growth in (1). Consequently
$$
\boxed{\displaystyle |\mathcal J_r-g(1/2)|\le C_{d,r}\mathcal B.}
\tag{3}
$$
Both kernels $L_d$ and $K$ kill every even $\delta\ge8$. The resonant values of $K$ at $0,2,4,6$ are $\binom{13}3,\binom{13}2,13,1$, respectively. In particular the last value recovers an unconstrained constant term in $g$.

For any $C\ge C_{d,r}+1$, the single signed sum $\mathcal J_r+C\mathcal B$ majorizes $g(1/2)+\mathcal B$. This kernel is positive when applied to the full thermal spectral measure. Neither the individual thermal coefficients nor their contributions to that sum need have the same sign.

## Point estimate

For $u=(1-i)/2$ keep the logarithm with argument $-\pi/4$ and put
$$
\mathcal D=\lim_{L\to\infty}\sum_{0<\delta\le L}
a_\delta u^\delta(e^{i\pi\delta}-1).
$$
The original lift has $H^\gamma(z_b)=u^6g(u)+\mathcal D$ and $u^6=i/8$. The segment from $1/2$ to $u$ lies on the line $\Re z=1/2$, so the same Taylor bound as in (1) applies with an absolute constant depending on $d$. In particular,
$$
\boxed{\displaystyle
\left|H^\gamma(z_b)-\big(\mathcal D+i\mathcal J_r/8\big)\right|
\le C_{d,r}'\mathcal B.}
\tag{4}
$$
This version retains cancellation even between the two terms in parentheses. If $\mathcal B$ grows at most polynomially, the original proposition is equivalent to a polynomial bound on this one complex ordered sum. Without such a rank bound on $\mathcal B$ this last equivalence is not asserted.

For $n=2,4,6$ put $A_n=\sum_{\delta\in[n-1,n+1)}a_\delta$. For any fixed $r<b<1$, the two tests obey
$$
|\mathcal J_r|+\mathcal B\le C_{d,r,b}\big(1+|A_2|+|A_4|+|A_6|+W(b)\big),
\qquad
W(b)=\sum_{\delta>0}|a_\delta| b^\delta |1-e^{i\pi\delta}|.
\tag{5}
$$
Indeed both power kernels are Lipschitz on $[1,7]$, and one may subtract their central values separately in each of the three windows. The residual is bounded by the distance to the central even integer times a fixed constant. For $\delta\ge7$ every denominator in (2) stays away from its removable zero, and the numerators are bounded by $|\sin(\pi\delta/2)|$. The integral formula for $L_d$ supplies the same factor times $O_d(d^\delta)$. This proves (5) for the unitary spectrum, which starts at $\delta\ge1$ after the identity. The estimate holds in the extended sense if $W$ is infinite.

In particular absolute control of the phase-weighted coefficients and the three signed windows implies a midpoint bound regardless of the zero-frequency content. One only needs such phase control at an arbitrarily small fixed $b$ for the midpoint. At the endpoint the signed $\mathcal D$ itself can be used.

## A single projected thermal norm with the vacuum factors removed

For $r_b<r_0<1$ set $t=r_b/r_0$ and use the radial pair projections $P_E$ and thermal functional $\Psi$ from [dispersion (14)](dispersion.md#thermal-implication-and-gap). By the vacuum moment in that note,
$$
W(r_b)\le \frac C{\sqrt{c_N}}
\left(\sum_{E\notin2\mathbb Z}(1+E)^{14}t^{2E}\|P_E\Psi\|^2\right)^{1/2}.
$$
The two low windows $A_2,A_4$ cost the same prefactor by the [vacuum window theorem](window.md). The window $A_6$ has order-one vacuum weight. Its non-even part can have large weight arbitrarily close to six, so it cannot be discarded by retaining only the exact $E=6$ projection. A convenient combined estimate from (4)–(5) is
$$
\boxed{\displaystyle
 |H_N^\gamma(z_b)|\le C\left(1+|A_6|+
 \frac1{\sqrt{c_N}}\left[
 \sum_{\substack{E>0\\ E<5\ {\rm or}\ E\notin2\mathbb Z}}
 \frac{(1+E)^{14}r_b^{2E}|a_{E,N}|^2}{q_{E,N}}
 \right]^{1/2}\right).}
\tag{6}
$$
A zero vacuum weight has zero numerator and is omitted. This comparison follows as well by finite Cauchy–Schwarz directly on the coefficients, with no assumption on the whole thermal exterior. In particular $|A_6|$ may be replaced by a constant times the square root of the *unscaled* sum $\sum_{5\le E<7}|a_E|^2/q_E$ by (1) of the vacuum note. The [spatial argument](midpoint.md) removes $A_6$ altogether if its spectral hypotheses and clustering hold.

The right side of (6) remains unbounded by present estimates across the specified sequence. Neither it nor the absolute weight in (5) is a necessary condition for a small value at the single point. All equal dimensions are combined before forming any of the displayed tests.
