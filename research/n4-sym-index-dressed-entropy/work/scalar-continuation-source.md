# Scalar continuation and giant expansion

The exact giant expansion does not provide termwise analytic continuation into an exterior scalar annulus. There are two separate obstructions: its rank sum already diverges outside the scalar unit disk in the half-BPS specialization, and an individual rank-one Schur brane factor has poles accumulating at every point of the scalar unit circle. Neither obstruction says that the full finite-rank scalar numerator has that natural boundary.

## Source prescription

[Huang, arXiv:2610.18452, equations (2.5)–(2.6), (2.27)–(2.32), and §2.8](https://arxiv.org/html/2610.18452#S2) proves

$$
\frac{I_N(t,u,v;p,q)}{I_\infty(t,u,v;p,q)}
=\sum_{k\geq0}t^{kN}I_k(t^{-1},q,p;v,u).
$$

The prescription fixes $0<|t|<1$ and works coefficientwise in the simultaneous small transverse fugacities. At each auxiliary weight, a rank-variable generating function is entire, justifying its Taylor series at $\xi=t^N$. Each fixed-$k$ coefficient can separately be continued rationally in $t$. These statements do not assert exterior convergence of the $k$-sum or uniform convergence in the complete transverse series. The original contours cannot simply be retained after inversion.

For the Schur double sum, [§3.1 and Appendix B](https://arxiv.org/html/2610.18452#A2) continue fixed-rank factors while retaining their nomes inside the unit disk. Appendix B controls compact parameter sets avoiding poles, with constants depending on the fixed coefficient index. It explicitly separates this result from convergence in the transformed rank variable. The following calculations make the exterior obstruction precise.

## Failure of the exterior rank sum

At zero transverse activity, the scalar numerator is identically one:

$$
I_N(t)=\frac1{(t;t)_N},
\qquad
P_N(t)=(t;t)_NI_N(t)=1.
$$

The exact interior giant expansion is [Huang, equation (2.64)](https://arxiv.org/html/2610.18452#S2.SS8):

$$
\frac{(t;t)_\infty}{(t;t)_N}
=\sum_{k\geq0}\frac{t^{kN}}{(t^{-1};t^{-1})_k},
\qquad |t|<1,
$$

where each finite-product summand is rationally continued. For real $t>1$, however,

$$
(t^{-1};t^{-1})_k\longrightarrow(t^{-1};t^{-1})_\infty>0.
$$

Consequently the continued summands do not tend to zero, for any $N\geq0$. This remains true at every shrinking exterior radius $t_N=e^{\gamma/N}$ with $\gamma>0$ and $N\geq1$: the ratio of consecutive summands tends to $e^\gamma>1$ as $k\to\infty$.

Even continuing in the auxiliary rank variable after this substitution does not repair the evaluation. For $t>1$ the continued Taylor coefficients give

$$
\sum_{k\geq0}\frac{\xi^k}{(t^{-1};t^{-1})_k}
=\frac1{(\xi;t^{-1})_\infty},
\qquad |\xi|<1.
$$

The right side has a pole at $\xi=t^N$ because its product contains $1-\xi t^{-N}$. This exterior rank-variable function is therefore unsuitable for evaluating the finite physical rank. In contrast, combining the interior factors into $(t;t)_NI_N=1$ before continuation gives a regular result everywhere. The order of combination and continuation matters even in this elementary sector.

## A brane factor with a natural boundary

For the $U(1)$ Schur index, the letter directly gives

$$
I_1(t,u)
=\frac{(tu;tu)_\infty^2}{(t;tu)_\infty(u;tu)_\infty}.
$$

The second rank-one brane factor in the Schur double sum is therefore

$$
\boxed{\quad
\mathcal B_1(t,u)=I_1(tu,u^{-1})
=\frac{(t;t)_\infty^2}
{(tu;t)_\infty(u^{-1};t)_\infty}.
\quad}
$$

Fix $0<|u|<1$. This expression is meromorphic for $|t|<1$. For every integer $n\geq1$, all solutions of

$$
t^n=u
$$

are genuine poles. The factor $1-u^{-1}t^n$ in the denominator vanishes simply. At such a point, every factor of $(t;t)_\infty$ is nonzero, and $(tu;t)_\infty=(t^{n+1};t)_\infty$ is also nonzero. No cancellation removes the pole.

Their moduli are $|u|^{1/n}\uparrow1$, and their arguments are $(\arg u+2\pi j)/n$, $0\leq j<n$. Hence these poles accumulate at every point of $|t|=1$. A meromorphic extension across any arc would have a nonisolated set of poles inside its domain, which is impossible. This obstruction occurs at wrapping rank one, before any infinite sum over wrapping number.

It is essential to distinguish this brane factor from the finite-rank scalar numerator. In the same example,

$$
P_1(t,u)=(1-t)I_1(t,u)
=\frac{(tu;tu)_\infty^2}
{(t^2u;tu)_\infty(u;tu)_\infty}
$$

is holomorphic throughout $|t|<|u|^{-1/2}$. Indeed, in that disk the nome $tu$ and both denominator arguments have modulus less than one. Thus the normalized physical rank-one index extends across the entire scalar unit circle, while its individual continued brane factor does not extend across any arc. This is an explicit obstruction to estimating the physical continuation by separately continuing and bounding the brane terms.

## Consequence for signed transport

These calculations do not change the coefficientwise polynomiality of the finite-rank numerator in [scalar-module.md](scalar-module.md), and do not assert a natural boundary for that numerator. They also do not replace the independent moving-pole obstruction for its fully resummed transverse series.

For the signed block transport in [scalar-transport.md](scalar-transport.md), the available giant-expansion theorem therefore supplies identities but no exterior numerator norm or defect-corridor estimate. Any use of the expansion for that purpose must retain enough of its full sum and scalar normalization to cancel the artificial brane singularities before scalar continuation or absolute values. Neither fixed-rank rational continuation nor coefficientwise convergence of the interior rank sum alone supplies that step.
