# Scalar critical curve on the physical field ray

Date: 2026-10-20. A numerical solution of the scalar one-cut saddle equation continues smoothly over the complete physical field interval $1/4\le y\le16$. Its positive-mass critical curve remains separated from scalar pair poles in the sampled calculation. The real-field one-cut branch instead reaches its first geometric pole contact near $c=6.690763$. The complex phase therefore changes the local saddle geometry substantially.

Local regularity does not establish that the critical curve represents the original finite-rank contour. On the physical ray, the angular span exceeds $2\pi/5$ for $y<9.942841535\ldots$, and its radial tilt then obstructs embedding into a common star-shaped product contour reached without scalar-pole crossings. This is the same region in which the original-ray scalar modulus action is largest. Certified finite-rank scalar values nevertheless approach the computed local action and moment, suggesting that residue accounting may preserve that action. This last interpretation is evidence for a research direction, not a proved asymptotic.

All numerical results in this note are floating-point calculations with resolution and residual checks. They are not interval enclosures, a proof of existence of an infinite-dimensional critical curve, a dominance theorem, or a result for the complete higher-mode source.

## Equation and method

Put $\alpha=2\pi/5$, $\zeta=e^{i\alpha}$, and use the field $a=b=Nc$ in the scalar conditional function. At the scalar root, the one-cut stationary equation is

$$
2c\sin\theta
=\operatorname{PV}\int\left[
\cot\frac{\theta-s}{2}
-\frac12\cot\frac{\theta-s+\alpha}{2}
-\frac12\cot\frac{\theta-s-\alpha}{2}
\right]d\mu(s),\qquad \int d\mu=1.
\tag{1}
$$

This is the continuation of [Hoppe--Kazakov--Kostov, *Dimensionally Reduced SYM_4 as Solvable Matrix Quantum Mechanics*, equation (4.1)](https://arxiv.org/pdf/hep-th/9907058), with their source $\lambda=2c$ and their parameter $\beta=-i\alpha$ at the root. Their Section 4 and Appendix A give an elliptic solution of the planar equation. The present calculation solves (1) directly and does not import a complex-contour dominance assertion from that paper.

First represent the cut by a straight segment with endpoints $\pm b$, where $b$ may be complex. Write

$$
\theta=bx,\qquad
d\mu=\frac{\sqrt{1-x^2}}\pi
\sum_{j\ge0}a_{2j}U_{2j}(x)\,dx,
\qquad a_0=2.
\tag{2}
$$

The constant coefficient enforces unit mass. Subtract $2/[b(x-u)]$ from the force kernel and use

$$
\operatorname{PV}\int_{-1}^1
\frac{\sqrt{1-u^2}U_n(u)}{x-u}\,du
=\pi T_{n+1}(x).
\tag{3}
$$

The remaining kernel is analytic on the separated complex segment. At each chosen $b$, truncation after $K$ even coefficients produces a linear system for $a_2,\ldots,a_{2K-2}$ and $c$. Chebyshev collocation and Gauss--Chebyshev quadrature solve this system. A two-real-variable root solve then chooses $b$ for the prescribed complex $c$.

The complex density on a straight segment is converted into a positive-mass curve by cumulative-mass inversion. With $x=\cos t$, define the mass measured from the right endpoint by

$$
M(t)=\frac{a_0}\pi\left(\frac t2-\frac{\sin2t}{4}\right)
+\frac1{2\pi}\sum_{j\ge1}a_{2j}
\left[\frac{\sin(2jt)}{2j}-\frac{\sin((2j+2)t)}{2j+2}\right].
\tag{4}
$$

The computed curve is $\theta(u)=b\cos t(u)$, where $M(t(u))=u\in[0,1]$. Symmetry supplies $\theta(1-u)=-\theta(u)$. This construction provides a candidate critical curve with real positive mass, rather than assuming that a straight complex segment itself carries a positive density.

The reproducible script is [finite_beta_scalar_critical_curve.py](finite_beta_scalar_critical_curve.py), with its output in [finite_beta_scalar_critical_curve.json](finite_beta_scalar_critical_curve.json). Run

```sh
uv run research/n4-sym-index-dressed-entropy/work/finite_beta_scalar_critical_curve.py
```

The script records the numerical dependency versions, endpoint resolution, force residuals at independent probe points, mass-inversion residuals, sampled tangents, pole distances, action quadrature, and the real-contact sequence.

## Physical continuation

The exact benchmark definitions give

$$
\sqrt{g_1(0)}=1.888527682255445+0.374701025729578i,
\quad c(y)=\sqrt{g_1(0)}\sqrt y,
\quad\arg c=0.195865354850990\ldots.
\tag{5}
$$

Thus $|c|$ ranges from $0.962670460922106$ to $7.701363687376848$. Representative endpoint and curve data are:

| $y$ | Endpoint $b$ | Minimum sampled distance to a pair pole |
| --- | --- | --- |
| $1/4$ | $1.333651685-0.611195633i$ | $0.5135$ |
| $1/2$ | $1.178092541-0.464462393i$ | $0.4585$ |
| $1$ | $1.028867782-0.349434703i$ | $0.4038$ |
| $2$ | $0.893495025-0.260303029i$ | $0.3429$ |
| $4$ | $0.774124207-0.186898608i$ | $0.2797$ |
| $8$ | $0.663849394-0.120539237i$ | $0.2158$ |
| $12$ | $0.596357838-0.086497518i$ | $0.1844$ |
| $16$ | $0.547561218-0.070098701i$ | $0.2139$ |

The pole-distance column measures $\min_{u,v}|\theta(u)-\theta(v)-\alpha|$ on the sampled mass grid; reflection gives the same result for $-\alpha$. The real spans are smaller than $2\pi-\alpha$, so no other periodic pair-pole image is near these curves. Across the saved physical grid, the smallest sampled distance is $0.184417965\ldots$. This is a discrete numerical distance, not a certified lower bound over continuous curves or the full parameter interval.

At the eight tabulated field values, endpoint results at $K=24,32,48,64$ differ by at most $1.76\times10^{-15}$. Across the physical grid, the largest relative force residual at 257 independent probe points, using twice the construction quadrature, is $1.77\times10^{-14}$. These checks support the accuracy of the numerical branch but do not bound the infinite Chebyshev tail rigorously.

When the curve is traversed from left to right, every saved sample has increasing real part and decreasing imaginary part. Sampled analytic tangents have the same signs. Accordingly, the observed separation is not merely the tilt of the endpoints: the whole sampled positive-mass curve is a monotone radial graph. Continuous monotonicity remains a numerical inference.

## Real contact and contour obstruction

On the positive real branch, the first geometric contact of a symmetric short interval with its scalar translate occurs at $b=\alpha/2=\pi/5$. Solving the collocation equation there gives

| Even-coefficient count $K$ | Contact value $c_K$ |
| --- | --- |
| $32$ | $6.6907463948$ |
| $48$ | $6.6907576831$ |
| $64$ | $6.6907607732$ |
| $96$ | $6.6907625391$ |
| $128$ | $6.6907630238$ |

The slower convergence is consistent with loss of the regular square-root endpoint form at contact. The edge polynomial decreases approximately as $K^{-1/3}$ in this sequence, and the resolved values at $b=\alpha/2-\epsilon$ suggest $c-c_{\mathrm{contact}}$ of order $\epsilon^{4/3}$. These exponent observations are exploratory. Neither identifies the global real equilibrium transition without an independent global Euler test.

On the physical complex ray, the span condition $\operatorname{Re}b=\alpha/2$ occurs instead at

$$
|c|=6.071037290739885,\qquad
y_{\mathrm{span}}=9.942841534750714,\qquad
b=0.628318530717959-0.101215331172231i.
\tag{6}
$$

There is an exact geometric restriction on a common product-contour approach. Suppose a simple star-shaped contour is written as

$$
\Gamma=\{e^{s(x)+ix}:x\in\mathbb R/(2\pi\mathbb Z)\},
$$

and is reached from the unit circle through a deformation for which $t\Gamma$ never intersects $\Gamma$, with $t=\zeta e^{-\delta}$. Initially $t\Gamma$ lies inside $\Gamma$, and disjointness preserves this containment. Hence

$$
s(x+\alpha)-s(x)>-\delta.
$$

Summing over the five rotations gives zero. Applying the lower bound to the other four increments therefore proves

$$
\boxed{-\delta<s(x+\alpha)-s(x)<4\delta.}
\tag{7}
$$

For the numerically observed critical curve, $s=-\operatorname{Im}\theta$ increases with $x=\operatorname{Re}\theta$. When its span exceeds $\alpha$, both points with $x=\pm\alpha/2$ lie on the curve, and their sampled radial difference is of order one: approximately $0.56337$ at $y=1/4$, $0.42583$ at $y=1$, $0.29042$ at $y=4$, and $0.22258$ at $y=8$. The limiting jump at (6) is $0.202430662\ldots$. Such a profile cannot satisfy (7) along $\delta_N=\beta/N^2$ for large $N$.

Equation (7) is a theorem for the specified common star-shaped contour class. Its application to the numerical curve is conditional on that curve's limiting geometry. It does not exclude a labeled multidimensional cycle, a residue expansion, or a contribution with the same action reconstructed by several cycles.

## Action and first moment

Let $m_1(c)=\int\cos\theta\,d\mu(\theta)$. For the candidate critical curve, define the scalar action by

$$
S(c)=2c\int\cos\theta\,d\mu(\theta)
+\frac12\iint\log\frac{2-2\cos(\theta-s)}
{1-2\zeta\cos(\theta-s)+\zeta^2}\,d\mu(\theta)d\mu(s).
\tag{8}
$$

The logarithm is continued from the strong-field branch. Its real part is unambiguous on a separated positive-mass curve. The scalar denominator constant in (8) is retained; this is the action of the unnormalized $\mathcal H_N^0$, and no unrestricted partition factor is substituted.

For action quadrature, use the mass coordinate $u\in[0,1]$ and subtract $\log|u-v|$ from the real pair-energy kernel. The removed double integral is exactly $-3/2$. The resulting diagonal is

$$
\log|\theta'(u)|-\log|1-\zeta|.
\tag{9}
$$

Gauss--Legendre quadrature at 128, 256, and 512 mass nodes gives the following results; the largest change from 256 to 512 nodes in the tabulated physical sample is $8.54\times10^{-9}$.

| $y$ | $\operatorname{Re}S(c(y))$ | $\operatorname{Re}S(c(y))-y$ |
| --- | --- | --- |
| $1/4$ | $0.772525903$ | $0.522525903$ |
| $1$ | $2.346503416$ | $1.346503416$ |
| $2$ | $3.727333333$ | $1.727333333$ |
| $4$ | $5.740425127$ | $1.740425127$ |
| $8$ | $8.661491398$ | $0.661491398$ |
| $y_{\mathrm{span}}$ | $9.823531111$ | $-0.119310424$ |
| $12$ | $10.942556635$ | $-1.057443365$ |
| $16$ | $12.884080757$ | $-3.115919243$ |

Stationarity gives $dS/dc=2m_1(c)$, and hence

$$
\frac d{dy}\bigl[\operatorname{Re}S(c(y))-y\bigr]
=\frac{\operatorname{Re}[c(y)m_1(c(y))]}y-1.
\tag{10}
$$

The derivative decreases across the saved numerical grid. Its zero is

$$
y_*=2.959351676010502,\qquad
\operatorname{Re}S(c(y_*))-y_*=1.812900883584334,
\tag{11}
$$

with $b=0.824273585978936-0.217537977696844i$. This is a numerical maximum on the original-ray branch, not a bound for the signed Laplace integral. In the narrower-span part $y\ge y_{\mathrm{span}}$, the derivative is already $-0.430816\ldots$ at the threshold and remains negative at all saved samples, reaching $-0.545582\ldots$ at $y=16$. The action there decreases from the negative value in the table. Thus the numerical scalar modulus is concentrated in the geometry requiring more than a common pole-free contour deformation.

For reference, solving the formal scalar-only signed-Laplace stationary equation

$$
c=g_1(0)m_1(c),\qquad y=c^2/g_1(0),
\tag{12}
$$

on this continued branch gives

$$
c=3.139705355670872+1.503564535706505i,
\qquad y=2.866576839349347+1.571604018843207i,
$$
$$
b=0.753091106078534-0.288616257870192i,
\qquad \operatorname{Re}[S(c)-y]=1.621933770118411.
\tag{13}
$$

No contour-accessibility or dominance claim accompanies (13). The omitted physical higher modes can change this value, so it is not an estimate of the full physical pressure.

## Comparison with certified finite rank

The independent exact scalar computation in [finite-beta-scalar-toda.py](finite-beta-scalar-toda.py), with results in [finite-beta-scalar-toda-grid.json](finite-beta-scalar-toda-grid.json), retains the balanced $t_N$ and evaluates the physical $g_1(\delta_N)$ at the same regulator. Its full source-series tail is bounded. The following comparison uses those certified values, while the last column is the numerical planar branch calculated here:

| $y$ | $N=10$ rate | $N=15$ rate | $N=20$ rate | Numerical $\operatorname{Re}S$ |
| --- | --- | --- | --- | --- |
| $1/4$ | $0.767120209$ | $0.769963026$ | $0.771022347$ | $0.772525903$ |
| $1$ | $2.338820124$ | $2.342925636$ | — | $2.346503416$ |

The first moments show the same trend. At $y=1/4$, the planar value is $0.821552132+0.175794939i$, compared with the certified $N=20$ value $0.821408596+0.175459242i$. At $y=1$, the planar value is $0.883056410+0.084218182i$, compared with the certified $N=15$ value $0.883097473+0.083925566i$.

This agreement supports continued study of the same local saddle on the original finite-rank cycle. It does not prove convergence, exclude another contribution at larger rank, or establish how the contour obstruction is resolved. The concrete remaining target is to connect this branch to the original cycle with its scalar residues and then control the full higher-mode average and signed field integral.
