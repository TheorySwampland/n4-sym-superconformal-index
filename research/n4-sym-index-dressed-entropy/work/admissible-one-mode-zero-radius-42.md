# Zero mark radius with an admissible complex Gaussian contour

Date: 2026-10-25. Batch 42. The exploration entry was reread in full. This note proves that zero mark radius occurs for a positive-measure set of nonreal one-mode sources whose paired Gaussian contour is admissible and whose every marked coefficient is absolutely integrable. The result removes the inadmissibility qualification from the earlier real one-mode obstruction. It does not identify an individual nonreal source in that set, does not establish zero radius at the physical first mode, and does not control the complete physical higher-mode deformation. Its consequence for the physical strategy is specific: admissibility of the Gaussian contour and integrability of every marked derivative cannot by themselves supply mark analyticity. No computation is used.

## One-mode coefficient

Fix an integer $N\ge0$ and take $f_1=g$, $f_k=0$ for $k\ge2$. The exact contracted coefficient from [batch 37](marked-gaussian-hook-coefficient-37.md) is

$$
a_{N,r}(g)
=(1-g)\sum_{n\ge0}g^n
\sum_{\substack{\lambda\vdash n\\r_N(\lambda)=r}}
\frac{(\dim\lambda)^2}{n!},
\qquad
r_N(\lambda)=\#\{i:\lambda_i-i\ge N\}.
\tag{1}
$$

Every fixed-$r$ function is entire in $g$. For any fixed $T>1$, the fixed-hook character bound gives

$$
|a_{N,r}(g)|
\le |1-g|\,(T^{-1};T^{-1})_\infty^{-2}
\exp\bigl((N+2r)^2T|g|\bigr).
\tag{2}
$$

In particular, on every compact disk $|g|\le M$,

$$
\limsup_{r\to\infty}
\sup_{|g|\le M}\frac1{r^2}\log|a_{N,r}(g)|
\le4M.
\tag{3}
$$

Here and below $\log0=-\infty$. To obtain (3), first hold $T>1$ fixed in (2), take the rank-order limit with $N$ fixed, and then let $T\downarrow1$. No constant in (2) is asserted uniform in that last limit.

## Quadratic growth on the positive real axis

For every real $G>1$,

$$
\boxed{
\limsup_{r\to\infty}\frac1{r^2}\log|a_{N,r}(G)|
\ge\log G.
}
\tag{4}
$$

This strengthens the previous real-axis zero-radius statement without requiring a Plancherel limit shape. Let $0<\epsilon<\log G$. All nonzero terms of (1) have the same negative sign at $g=G$. Tonelli's theorem and Plancherel normalization therefore give

$$
\begin{aligned}
\sum_{r\ge0}|a_{N,r}(G)|e^{-\epsilon r^2}
&=(G-1)\sum_{n\ge0}G^n
\mathbb E_{\mathrm{Pl}_n}
\left[e^{-\epsilon r_N(\lambda)^2}\right]\\
&\ge(G-1)\sum_{n\ge0}(Ge^{-\epsilon})^n
=\infty.
\end{aligned}
\tag{5}
$$

The inequality uses only $r_N(\lambda)^2\le|\lambda|=n$. If the limsup in (4) were below $\epsilon$, the left side of (5) would converge. Letting $\epsilon\uparrow\log G$ proves (4).

## Nonreal zero-radius set

Choose real numbers

$$
G>1,\qquad0<\rho<G-1,
\qquad g(\theta)=G+\rho e^{i\theta}.
\tag{6}
$$

The entire circle lies in $\Re g>1$. Define its bad-angle set by

$$
E_{N,G,\rho}
=\left\{\theta\in[0,2\pi):
\limsup_{r\to\infty}\frac1{r^2}\log|a_{N,r}(g(\theta))|
\ge\frac12\log G\right\}.
\tag{7}
$$

Then its normalized Lebesgue measure satisfies the explicit lower bound

$$
\boxed{
\frac{|E_{N,G,\rho}|}{2\pi}
\ge\frac{\log G}{8(G+\rho)-\log G}>0.
}
\tag{8}
$$

Every point in this set has zero Taylor radius for $\sum_r a_{N,r}(g)u^r$. Apart from the two real points on the circle, every such point is Gaussian-admissible in the precise sense proved below. Removing those two angles does not change the measure in (8).

For the proof, put

$$
u_r(g)=r^{-2}\log|a_{N,r}(g)|,\qquad
h=\frac12\log G,\qquad M=G+\rho.
$$

Each $u_r$ is subharmonic, and the logarithmic mean on the circle is finite because $a_{N,r}$ is an entire function that is not identically zero. For any small $\delta>0$, (3) gives $u_r\le4M+\delta$ on the circle for all sufficiently large $r$. Equation (4) supplies infinitely many such $r$ with $u_r(G)\ge\log G-\delta$.

Let $E_r=\{\theta:u_r(g(\theta))\ge h\}$, and write $\nu_r=|E_r|/(2\pi)$. The subharmonic mean inequality gives

$$
\log G-\delta
\le u_r(G)
\le\frac1{2\pi}\int_0^{2\pi}u_r(g(\theta))\,d\theta
\le h+(4M+\delta-h)\nu_r.
\tag{9}
$$

Hence along infinitely many orders,

$$
\nu_r\ge\frac{\frac12\log G-\delta}
{4M+\delta-\frac12\log G}.
$$

For measurable subsets of a finite-measure circle, the measure of $\limsup_r E_r$ is at least $\limsup_r|E_r|$. Moreover $\limsup_r E_r\subset E_{N,G,\rho}$. Letting $\delta\downarrow0$ proves (8). This passage fixes a positive-measure set of source points at which infinitely many orders grow; it does not merely select a different source point at every order.

For example, $G=3$, $\rho=1/2$ gives an entirely explicit circle in $\Re g\ge5/2$ and a nonreal bad-angle fraction at least

$$
\frac{\log3}{28-\log3}.
\tag{10}
$$

The set itself is not located point by point. The quantifier is: for each fixed $N$ and each circle (6), a measurable subset of at least the stated measure has zero radius. A common bad set for all $N$ is not claimed.

## Actual paired-Gaussian admissibility

Let $g$ be any nonreal point of the circle (6). Write

$$
1-g=|1-g|e^{i\phi},\qquad -\pi<\phi<\pi,
\qquad
\kappa=e^{i\phi/2},\qquad
\gamma=\frac{g}{1-g}.
\tag{11}
$$

Both required quadratic margins are strictly positive:

$$
\Re\kappa=\cos(\phi/2)>0,
\qquad
\Re[\kappa(1+\gamma)]
=\Re\frac{\kappa}{1-g}
=\frac{\cos(\phi/2)}{|1-g|}>0.
\tag{12}
$$

For a standard circular complex Gaussian $\xi$, use covariance $t=\kappa\gamma$ and contour weight

$$
w(\xi)=\kappa e^{(1-\kappa)|\xi|^2}.
\tag{13}
$$

The first margin in (12) normalizes this contour: $\mathbb Ew=1$. At every fixed marked order, the fixed-hook Schur estimate bounds the absolute tilted integrand by a constant times

$$
\exp\left[-\Re\frac{\kappa}{1-g}|\xi|^2
+O_{N,r}(|\xi|)\right].
\tag{14}
$$

The second margin in (12) therefore proves absolute integrability. The same argument gives some $L^{1+\eta}$ margin, with $\eta>0$, for each fixed source: at $\eta=0$ its quadratic coefficient is strictly positive, so it remains positive after a sufficiently small change of the exponent. This margin need not be uniform as the source approaches the two real points.

Direct radial Gaussian contraction gives (1). Indeed, the degree-$n$ Schur product is $(\dim\lambda)^2(t|\xi|^2)^n/(n!)^2$, and its weighted radial integral is

$$
\kappa\frac{(\dim\lambda)^2t^n}{(n!)^2}
\int_0^\infty e^{-\kappa(1+\gamma)y}y^n\,dy
=(1-g)\frac{(\dim\lambda)^2g^n}{n!}.
\tag{15}
$$

Fixed-hook interchange is justified by (14). Thus the bad coefficients in (7) are actual averages on admissible Gaussian contours, rather than merely coefficientwise continuations from an inadmissible real Gaussian cycle.

## Consequence and physical limitation

The conclusion rules out the implication

$$
\text{admissible paired contour and all integrable marked coefficients}
\quad\Longrightarrow\quad
\text{positive mark radius}.
$$

This failure already occurs in a one-mode class with $\Re f_1>1$, on a nonreal set of quantitatively positive measure. It provides a substantive benchmark for the missing inserted-dual estimate from [batch 41](marked-unequal-rank-dual-insertion-41.md): Gaussian admissibility cannot replace a uniform order estimate or a signed resummation argument.

The mean-value proof does not locate the actual physical first-mode value $g=2.885777\ldots+6.485674\ldots i$ in the bad set. It also does not prove that a bad one-mode point remains bad after the complete physical higher modes are restored. Conversely, it supplies no convergent-mark example with $\Re f_1>1$ and does not prove zero radius for every source satisfying that inequality. Those sharper statements remain outside the argument. No divergence or entropy conclusion at the complete physical source follows from this benchmark.
