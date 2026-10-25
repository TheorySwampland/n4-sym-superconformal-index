# Full-coordinate continuation of the GWW reference saddle

Date: 2026-10-25. Batch 43, baseline `5e61708`. A numerical continuation allowing every relative particle coordinate to move reaches stationary configurations of the continued full physical pair product at ranks $12$, $24$, and $48$. On this continued branch, the real pair action relative to the clock becomes negative before the physical endpoint and remains negative there. Thus full-coordinate relaxation does not recover a positive-action endpoint on the branch followed in this diagnostic.

This is stronger than varying only the one-parameter GWW cut in [batch 31](one-nome-gww-projected-newton-31.py), but remains an uncertified finite-rank calculation. It neither computes the physical thimble incidence nor excludes another stationary branch, a different continuation path, or a collective contribution to the signed tail. The entry was reread in full. One numerical process was used; no independent review was added.

## Full physical kernel

Keep $\theta=1.3$ and the exact nome phase

$$
p=e^{-\theta/17-5\pi i/102},\qquad q=p^{50},\qquad
\xi=ie^{-\theta},\qquad
f_1=1-\frac{(1-\xi)^3}{(1-p)(1-q)}.
$$

Let $\vartheta_i$ be complex eigenangles, let $x=e^{i(\vartheta_i-\vartheta_j)}$, and write the physical pair weight as $W(x)=H(x)e^{\ell(x)}$, with $H(x)=(1-x)(1-x^{-1})$. The exact continued product from [batch 31](one-nome-gww-full-bath-31.md) is

$$
e^{\ell(x)}=
\prod_{n\ge1}(1-p^nx)(1-p^n/x)(1-q^nx)(1-q^n/x)
\prod_{a,b\ge0}
\left[
\frac{(1-\xi^2p^aq^bx)(1-\xi^2p^aq^b/x)}
{(1-\xi p^aq^bx)(1-\xi p^aq^b/x)}
\right]^3.
\tag{1}
$$

The calculation uses (1) directly. Its vector zeros are retained. The Fourier expansion of $\ell$ is not used on the complex cut, which extends beyond that expansion's first annulus.

Introduce a real interpolation parameter $0\le t\le1$ through the local pair logarithm

$$
h_t(d)=\log\bigl(4\sin^2(d/2)\bigr)
+(1-t)f_1(e^{id}+e^{-id})+t\ell(e^{id}).
\tag{2}
$$

At $t=0$, this is the first-mode double-trace model. At $t=1$, it is the complete physical pair product. The stationary equations and their complex Hessian are

$$
F_i(\vartheta;t)=\sum_{j\ne i}h_t'(\vartheta_i-\vartheta_j)=0,
\qquad \sum_i\vartheta_i=0,
$$
$$
\mathsf H_{ii}=\sum_{j\ne i}h_t''(\vartheta_i-\vartheta_j),
\qquad
\mathsf H_{ij}=-h_t''(\vartheta_i-\vartheta_j)\quad(i\ne j).
\tag{3}
$$

No ansatz for a cut shape or density is imposed during Newton iteration. The inversion-symmetric seed selects an inversion-symmetric branch, but the linear solve includes all $N-1$ relative complex coordinates.

For a product factor with coefficient $c$ and multiplicity $n_c$, put $y=ce^{id}$ and $z=ce^{-id}$. Its contributions to the first and second derivatives are evaluated exactly as rational functions:

$$
n_ci\left(-\frac{y}{1-y}+\frac{z}{1-z}\right),
\qquad
n_c\left(\frac{y}{(1-y)^2}+\frac{z}{(1-z)^2}\right).
\tag{4}
$$

Therefore no numerical derivative of a logarithm or its branch cut is taken. Real action comparisons use $\operatorname{Re}\log$, which is independent of the local logarithm branch for the real interpolation parameter.

## Continuation procedure

The [script](one-nome-full-saddle-continuation-43.py) starts with the standard first-mode GWW parameter

$$
g=\frac{f_1+\sqrt{f_1^2-f_1}}2
$$

on the branch with positive real part. Hermite nodes provide an initial discrete approximation to its semicircle parametrization. Newton iteration first solves the finite-rank equations at $t=0$, then follows $t$ to one with adaptive steps. The translation constraint is imposed by a bordered Hessian system.

The continued product retains vector powers through $p^{500}$ and $q^{10}$ and chiral lattice points $0\le a<500$, $0\le b<10$, then discards individual coefficients smaller than $10^{-16}$ in modulus. There are $5122$ retained factor pairs. The formulas have their complete physical infinite-product meaning; this finite product is a numerical approximation to them, not an assertion that the source has finitely many modes. Product tails are geometrically small on the recorded configurations, but floating-point and truncation errors were not enclosed. The saved residuals below refer to the evaluated finite product.

The iterations restrict the imaginary span of the angles to less than $1.25$, below the first chiral-pole radial cost $\theta=1.3$. They reject a proposal whose sampled pair-factor clearance is below $10^{-9}$. These are numerical guard conditions, not a continuous contour-clearance certificate.

For comparison at a fixed rank and interpolation parameter, record

$$
\Delta S_N(t)=\frac1{N^2}\operatorname{Re}
\left[
\sum_{i<j}h_t(\vartheta_i-\vartheta_j)
-\sum_{i<j}h_t\left(\frac{2\pi(i-j)}N\right)
\right].
\tag{5}
$$

The clock in the second sum is an exact stationary configuration throughout the interpolation. Rank-dependent scalar index prefactors cancel in (5). This comparison is an action diagnostic, not the logarithm of a saddle contribution or of the full index.

## Recorded endpoint

The [saved data](one-nome-full-saddle-continuation-43.json) contain all continuation points and every final particle coordinate.

| Rank | $\Delta S_N(0)$ | $\Delta S_N(1)$ | Final $\max_i|F_i|/N$ | Minimum sampled pair-factor clearance |
|---:|---:|---:|---:|---:|
| $12$ | $0.9672090194$ | $-0.2960812213$ | $7.7\times10^{-13}$ | $0.01365$ |
| $24$ | $0.8892043483$ | $-0.3913503140$ | $4.7\times10^{-13}$ | $0.00686$ |
| $48$ | $0.8507027063$ | $-0.4412127506$ | $3.2\times10^{-10}$ | $0.00343$ |

The endpoint complex first moments are

$$
\frac{p_1}{N}\approx
\begin{cases}
0.97773934+0.02812899i,&N=12,\\
0.97754270+0.02866259i,&N=24,\\
0.97729930+0.02912635i,&N=48.
\end{cases}
\tag{6}
$$

These are moments of complex particle configurations. They are not values of $|\operatorname{Tr}U|/N$ on the original unitary contour and should not be compared directly with its $0.99$ trace cap.

The final imaginary spans are approximately $0.396$, $0.421$, and $0.446$. The configurations remain condensed but their direction is close to the primitive nome direction $5\pi/102-i\theta/17$. Their decreasing pair-factor clearance indicates increasing sensitivity to the vector-zero array. The observed geometry is consistent with the need to retain those zeros; it does not establish a limiting density or a continuum inverse bound.

## Consequence for the signed-tail route

The unperturbed complex GWW reference has a positive continuum real action, but [batch 31](one-nome-gww-full-bath-31.md) found a large full-bath force on that reference. The present calculation allows all relative coordinates to respond, and the endpoint branch still has negative real action relative to the clock at each computed rank. A positive full physical saddle has therefore not been obtained from this continuation.

There is a separate global obstruction to interpreting the interpolation as a transport of a contributing cycle. For noninteger $t$, the factor $e^{t\ell}$ is locally a power of the continued product and has branching at its vector zeros. Analyticity of the original real-contour integral in $t$ does not establish a thimble transport through those divisors. The Newton force is locally well defined, but its continuation does not assign physical incidence. Even a positive endpoint action would require that additional step.

The analytic [Laguerre reduction](one-nome-laguerre-bath-tail-43.md) and [finite-corridor contraction](marked-corridor-trace-contraction-43.md) remain exact full-integral statements. This diagnostic narrows one proposed saddle mechanism for their unresolved signed tail. It does not replace that tail by the clock, rule out other full-bath saddles, or establish zero pressure.
