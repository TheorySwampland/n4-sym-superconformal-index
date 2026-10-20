# Full scalar pressure at a large real field

Date: 2026-10-20. The scalar conditional integral has a genuine signed macroscopic pressure for every sufficiently large fixed positive real field. In particular, the limit below exists for every real $c\ge200$ on the balanced fifth-root approach. Its strong-field action is $2c-\frac12\log(2c)-\frac34-\log|1-\zeta|+O(c^{-1})$. The field is fixed as the rank tends to infinity; no growth of $c$ with the rank is assumed.

The global ingredient is the determinant minor estimate of [finite-beta-scalar-global-tail.md](finite-beta-scalar-global-tail.md). It makes the entire complement of a short eigenvalue arc exponentially smaller than that arc, including a single outlying eigenvalue and all scalar pole neighborhoods. The phase estimate of [finite-beta-conditional-chamber.md](finite-beta-conditional-chamber.md) then prevents cancellation of the retained arc. The positive logarithmic-energy argument below is used only after those two signed comparisons.

These new deductions have not received independent review. They concern a real first-mode scalar source. They do not continue a lower bound to the physical complex field, perform the higher-mode Gaussian average, or establish the proposed index entropy.

## Definition

Set

$$
\alpha=\frac{2\pi}{5},\qquad
\zeta=e^{i\alpha},\qquad
\beta=\frac\pi{\sqrt{15}},\qquad
t_N=\zeta e^{-\beta/N^2}.
\tag{1}
$$

The scalar function is

$$
\mathcal H_N^0(N^2c^2;t_N)
=\frac{(1-t_N)^{-N}}{N!(2\pi)^N}
\int_{[-\pi,\pi]^N}
e^{2Nc\sum_i\cos\theta_i}
\prod_{i<j}
\frac{2-2\cos(\theta_i-\theta_j)}
{1-2t_N\cos(\theta_i-\theta_j)+t_N^2}
\,d\boldsymbol\theta.
\tag{2}
$$

For $0<a<\alpha/2$, let $\mathcal C_N(c;a)$ be its signed restriction to $[-a,a]^N$, and let $\mathcal A_N(c;a)$ be the integral of the modulus on the same cube. On this cube the pair denominator is separated from zero, uniformly for large $N$.

The global tail theorem gives, for $a=1/2$ and every fixed real $c\ge200$,

$$
\left|\mathcal H_N^0(N^2c^2;t_N)-\mathcal C_N(c;a)\right|
\le e^{-\kappa_cN}\mathcal A_N(c;a)
\tag{3}
$$

for some $\kappa_c>0$ and all sufficiently large $N$. Polynomial factors in that theorem have been absorbed by reducing $\kappa_c$. Its proof applies at every rank, without requiring $5\mid N$.

The short-arc phase estimate gives

$$
\cos\!\left(\frac{W_N(a)}2\right)\mathcal A_N(c;a)
\le|\mathcal C_N(c;a)|\le\mathcal A_N(c;a),
\tag{4}
$$

where $W_N(1/2)\to W(1/2)=1.109525989\ldots<\pi$. Consequently

$$
\boxed{
\mathcal H_N^0(N^2c^2;t_N)
=\mathcal C_N(c;1/2)\,[1+O_c(e^{-\kappa_cN})].}
\tag{5}
$$

In particular, the complete scalar integral is nonzero for all sufficiently large $N$. Equations (3)--(5) are relative estimates for the actual signed integral, not only for a selected saddle.

## Compact variational limit

For $d\in[-1,1]$, define

$$
K(d)=\log\frac{2-2\cos d}{|1-2\zeta\cos d+\zeta^2|},
\qquad K(0)=-\infty.
\tag{6}
$$

For a probability measure $\rho$ on $I=[-1/2,1/2]$, put

$$
\mathcal E_c(\rho)
=2c\int_I\cos\theta\,d\rho(\theta)
+\frac12\iint_{I^2}K(\theta-\varphi)
\,d\rho(\theta)d\rho(\varphi),
\qquad
P(c)=\max_{\rho\in\mathcal P(I)}\mathcal E_c(\rho).
\tag{7}
$$

An infinite negative logarithmic energy is allowed and cannot maximize (7). The kernel is bounded above and upper semicontinuous on the compact square. The maximum exists, is finite, and can be approximated by smooth densities supported in the interior of $I$.

Here is a direct logarithmic-integral proof of the needed large-rank limit. Replacing $t_N$ by $\zeta$ in the modulus of the restricted integrand changes its logarithm uniformly by $O(N^2\delta_N)=O(1)$. The numerator is unchanged, so its collision zeros do not affect this comparison. The scalar self-factor and $N!$ contribute only $O(N\log N)$ to the logarithm.

For an upper bound, truncate $K$ from below: $K_M=\max(K,-M)$. This is continuous on the compact square after assigning its diagonal value $-M$. For the empirical measure $\rho_N=N^{-1}\sum_i\delta_{\theta_i}$,

$$
2Nc\sum_i\cos\theta_i+\sum_{i<j}K(\theta_i-\theta_j)
\le N^2\mathcal E_{c,M}(\rho_N)+\frac{MN}{2}.
\tag{8}
$$

At each fixed $M$, this bounds the integral by the maximum of $\mathcal E_{c,M}$. Compactness and monotonicity give $\max\mathcal E_{c,M}\downarrow P(c)$: take a subsequence of maximizers and compare its limiting measure against each fixed truncation before sending the truncation to infinity.

For a lower bound, use independent points with any smooth interior density $\rho$. Jensen's inequality applied after dividing the angular measure by $\rho^{\otimes N}$ gives the logarithm of the restricted integral at least

$$
N^2\mathcal E_c(\rho)-O_{c,\rho}(N\log N).
\tag{9}
$$

The pair logarithm is integrable and the density has finite entropy. Smooth interior measures approximate the energy supremum: first contract a finite-energy measure into the interior, then mollify it. The kernel is $2\log|\theta-\varphi|$ plus a smooth function; the logarithmic energy converges under this approximation. One can verify the latter by the uniform bound that the mollified logarithm at separation $d$ is at least $\log|d|-C$, together with pointwise convergence off the diagonal and upper semicontinuity.

Thus (8)--(9), followed by (3)--(4), prove

$$
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\left|\mathcal H_N^0(N^2c^2;t_N)\right|
=P(c),\qquad c\ge200.}
\tag{10}
$$

The same limit holds for the scalar-normalized function $F_N=(t_N;t_N)_N\mathcal H_N^0$, because $\log|(t_N;t_N)_N|=O(N\log N)$. The separate global-equilibrium argument in [finite-beta-scalar-equilibrium.md](finite-beta-scalar-equilibrium.md) identifies (7), in its stated large-$c$ range, with the corresponding full-circle equilibrium. No full-circle variational assertion is needed for (10).

## Strong-field action

Write

$$
S_0(c)=2c-\frac12\log(2c)-\frac34-\log|1-\zeta|.
\tag{11}
$$

The positive Gaussian lower bound on the smaller cube of radius $2/\sqrt c$, already proved in finite-beta-conditional-chamber.md, gives

$$
P(c)\ge S_0(c)+
\log\frac{\sin(2/\sqrt c)}{2/\sqrt c}.
\tag{12}
$$

For large $c$ this smaller cube lies inside $I$. Its Gaussian edge condition is strict, and no signed comparison between the two cube integrals is required: (12) compares their positive modulus integrals after (10) has been established.

For an upper bound with an error tending to zero, apply the same global tail theorem with the fixed smaller arc $a_0=1/10$. Its explicit constants make it applicable, for example, for every $c\ge10^4$. Hence the full pressure equals the modulus pressure on this smaller fixed arc as well.

At the root write the local pair factor as

$$
\frac{2-2\cos d}{|1-2\zeta\cos d+\zeta^2|}
=\frac{d^2}{|1-\zeta|^2}h(d),
\qquad |\log h(d)|\le d^2\quad(|d|\le1/5).
\tag{13}
$$

The elementary analytic bound in (13) is the real specialization of the bound proved in [finite-beta-growing-jet-saddle.md](finite-beta-growing-jet-saddle.md). Set $\theta_i=x_i/\sqrt{Nc}$ and $p_j=\sum_i x_i^j$. After removing the Gaussian Vandermonde factor and the factor $e^{2cN^2}|1-\zeta|^{-N^2}$, the remaining exponent obeys

$$
E(\boldsymbol x)\le\frac{p_4+Np_2}{Nc}
\qquad (|x_i|\le a_0\sqrt{Nc}).
\tag{14}
$$

Indeed the source remainder is bounded by $p_4/(Nc)$, and $\sum_{i<j}(x_i-x_j)^2\le Np_2$ bounds the pair correction.

The polynomial divergence estimate from the same note applies with rank $n=N$ and scale $R=Nc$. For completeness, interpolate the cutoff Gaussian weight by

$$
Z_t=\int_{[-a_0\sqrt{Nc},a_0\sqrt{Nc}]^N}
\Delta(\boldsymbol x)^2
\exp\left[-p_2+\frac{t}{Nc}(p_4+Np_2)\right]d\boldsymbol x.
\tag{15}
$$

The radial derivative of its one-body potential has lower quadratic coefficient $\gamma_0=1-c^{-1}-2a_0^2\ge1/2$. The outward boundary terms for the vector fields $(x_i)$ and $(x_i^3)$ are nonnegative. Their divergence identities give

$$
\mathbb E_t p_2\le\frac{N^2}{2\gamma_0},\qquad
\mathbb E_t p_4\le\frac{3N^3}{4\gamma_0^2},
\qquad
\log\frac{Z_1}{Z_0}\le\frac{4N^2}{c}.
\tag{16}
$$

The cutoff Gaussian integral $Z_0$ is at most its full Gaussian integral. Its exact Hermite product, with the angular and factorial normalization in (2), has quadratic logarithmic rate $S_0(c)$. Combining (14)--(16) therefore gives

$$
\boxed{
S_0(c)+\log\frac{\sin(2/\sqrt c)}{2/\sqrt c}
\le P(c)\le S_0(c)+\frac4c,
\qquad c\ge10^4.}
\tag{17}
$$

In particular, $S_0(c)-c^{-1}\le P(c)\le S_0(c)+4c^{-1}$ in this range, and

$$
\boxed{P(c)=S_0(c)+O(c^{-1})\qquad(c\to+\infty).}
\tag{18}
$$

The formal coefficient $0.361803398\ldots/c$ of the earlier local expansion is not identified by these brackets. Equation (18) is now an action estimate for the complete signed scalar integral; it does not rely on subtracting an uncontrolled exterior contribution.

## Scope

At a positive real field the source contributes no configuration-dependent phase, while the short-arc scalar phase has uniformly bounded width. Both facts are used in (4). On the physical field ray, $c$ has a nonzero argument and the source phase varies on the $N^2$ scale. The present nonvanishing estimate therefore does not extend to that ray by finite-rank analyticity alone. A complex local asymptotic uniform at rank $N$, followed by its compatible global comparison, remains necessary. The physical higher-mode average is an additional signed operation.
