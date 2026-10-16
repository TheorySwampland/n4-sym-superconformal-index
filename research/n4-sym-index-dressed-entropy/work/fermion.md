# Fermion representation and scalar degree distribution

This batch asks whether an exact fermion or Toeplitz representation controls the coefficient mass at scalar charge of order $N^2$, even though the scalar-normalized numerator has degree of order $N^3$. The Gaussian and Hall–Littlewood formulas give useful exact reformulations and quantitative boundary estimates, but they do not presently supply the required lower bound for signed coefficients. The separate records [gaussian-fredholm.md](gaussian-fredholm.md), [hl-bound.md](hl-bound.md), and [toeplitz-norm.md](toeplitz-norm.md) contain the corresponding derivations.

The Gaussian/free-fermion representation of the original double-trace unitary integral is an established result of [Murthy, arXiv:2202.06897](https://arxiv.org/abs/2202.06897), rather than a new identity of this exploration. A newly available source, [Huang, arXiv:2610.18452](https://arxiv.org/abs/2610.18452), gives a Hall–Littlewood proof of the single-sum giant-graviton formula, with coefficientwise rational continuation. Its finite-rank Hall–Littlewood formula motivates the positive-contraction calculation in [hl-bound.md](hl-bound.md). Neither source, by itself, establishes uniform large-rank asymptotics at charges of order $N^2$.

## Random Fourier flow in one scalar cycle

There is a precise sense in which the degree $O(N^3)$ can be much larger than the scale occupied by a positive Fourier majorant. This observation applies directly to one full scalar permutation cycle; it is not yet a theorem about the signed polynomial $Q_N$.

Fix a cycle of length $\ell$. Fix an occupation of Adams modes with positive integer weights $m_1,\ldots,m_L$, and write

$$
H_0=\sum_{a=1}^L m_a,
\qquad V=\sum_{a=1}^L m_a^2.
$$

After replacing the scalar coefficient of this occupation by its absolute value, its gauge Fourier factor is

$$
\prod_{a=1}^L p_{m_a}(u)p_{-m_a}(u).
$$

Normalize its Fourier coefficient mass by $\ell^{2L}$. Its Fourier exponent then has the exact probability representation

$$
n=\sum_{a=1}^L m_a(e_{I_a}-e_{J_a}),
$$

where all endpoints $I_a,J_a$ are independent and uniform on $\{1,\ldots,\ell\}$. In particular, $\sum_i n_i=0$. Put

$$
S_k=\sum_{i=1}^k n_i,
\qquad
M=\ell\max_{0\le k\le\ell}S_k-\sum_{k=1}^{\ell}S_k.
$$

The exact cycle formula in [scalar-cycle.md](scalar-cycle.md) sends this Fourier monomial, after multiplication by $1-t^\ell$, to $t^M$. Thus $M$ is exactly the extra scalar degree introduced by the scalar cycle.

For every $D\ge0$,

$$
\boxed{\displaystyle
\mathbb E M\le8\ell\sqrt V,
\qquad
\Pr\{M\ge8\ell\sqrt V+D\}
\le\exp\!\left(-\frac{D^2}{4\ell^2V}\right).}
$$

The constants are deliberately conservative. To prove the mean bound, write

$$
A_k=\sum_a m_a\left(\mathbf1_{I_a\le k}-\frac{k}{\ell}\right),
\qquad
B_k=\sum_a m_a\left(\mathbf1_{J_a\le k}-\frac{k}{\ell}\right),
\qquad S_k=A_k-B_k.
$$

Symmetrization bounds $\mathbb E\max_k|A_k|$ by twice the expected maximum of the Rademacher partial sums $\sum_a\epsilon_a m_a\mathbf1_{I_a\le k}$. Conditional on the endpoints, sort them by position; these are a subset of the partial sums of an independent mean-zero sequence with total variance $V$. The $L^2$ maximal inequality bounds the expected absolute maximum by $2\sqrt V$. Hence $\mathbb E\max|A_k|\le4\sqrt V$, and the same bound holds for $B$. Since $\mathbb E S_k=0$, the definition of $M$ gives $\mathbb E M=\ell\mathbb E\max S_k\le8\ell\sqrt V$.

Changing one endpoint belonging to weight $m_a$ changes every affected partial sum by $m_a$, over an interval of length at most $\ell-1$. It therefore changes $M$ by at most $2\ell m_a$. The sum of squared bounded-difference constants over all $2L$ endpoints is at most $8\ell^2V$. The bounded-difference exponential inequality gives the displayed tail bound.

If the occupied Adams modes satisfy $m_a\le B$, then $V\le BH_0$. For $\ell\asymp N$, $H_0\asymp N^2$, and fixed $B$, the scalar degree produced by the cycle therefore has mean $O(N^2)$. Its exact maximum remains $O(N^3)$. A displacement of order $N^3$ from the mean costs $\exp[-cN^2]$ in this majorant. Adding the intrinsic scalar degree of the residual letters changes the total degree by at most $2H$, which is still $O(N^2)$ in the target regime.

The same statement can be written directly as a coefficient inequality. Let $B_{\boldsymbol m}(t)$ be the nonnegative polynomial obtained from the fixed-occupation Fourier factor by the cycle numerator map, including a fixed intrinsic degree $a$. Its total mass is $\ell^{2L}$, and

$$
\frac{\sum_{j\ge a+8\ell\sqrt V+D}[t^j]B_{\boldsymbol m}(t)}{B_{\boldsymbol m}(1)}
\le\exp\!\left(-\frac{D^2}{4\ell^2V}\right).
$$

This is a statement about a chosen positive majorant, not a normalized probability distribution for the signed index coefficients.

## Limitation of the flow estimate

Three issues prevent promotion of the estimate to the target entropy statement.

* An Adams mode of order $H$ has $V=H^2$, so bounded transverse grading alone does not force the $O(N^2)$ scale. Large Adams modes must be controlled using their actual fugacity weights. At fixed transverse radius $r<1$, their contribution to the logarithm of the standard absolute majorant above mode $B$ is $O(N^2r^B)$; this is useful for truncation but is not a signed-coefficient lower bound.
* A permutation with several cycles has interactions between cycles. Constant-term extraction imposes separate balance constraints on those cycles. Conditioning on these constraints destroys the independent-endpoint model used above. The lemma applies without this difficulty to a single cycle containing all endpoints.
* The determinant sums cycles with signs, and division by the scalar rank partition function introduces another signed rank convolution. A majorant concentrated at degree $O(N^2)$ does not prove that the corresponding signed polynomial retains comparable mass there. It also does not show that a fixed macroscopic scalar window captures an exponential fraction of that mass.

The flow calculation does establish an explicit mechanism for a long polynomial tail with little positive-majorant mass. It narrows the missing estimate: control the conditioned multicycle flow and its signs, rather than seek a false improvement of the total polynomial degree.
