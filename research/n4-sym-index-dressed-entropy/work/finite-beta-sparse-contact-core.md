# Sparse contact reduction to a retained core

Date: 2026-10-20. On the contact-local cycle, a sector with only $k$ exceptional coordinates admits an upper bound by ordinary absolute integrals over retained principal cores of ranks at least $N-3k$. This estimate retains the actual regulator, the original rank-$N$ field, and every physical higher mode. Its extra logarithmic cost is $O(Nk\log N)$ in the full meromorphic source domain, improving to $O(Nk)$ when the regular pair factors have uniform clearance.

Thus contacts involving $o(N/\log N)$ coordinates cannot create an independent quadratic modulus rate. In a strict regular-source annulus, the same statement holds for every $o(N)$ exceptional set. The estimate does not prevent sparse contacts from canceling a retained signed contribution. It is a reduction of the absolute action problem, not a signed pressure theorem. These new deductions await independent review.

## Sector and common parameter

Fix the physical benchmark

$$
q_N=\zeta e^{-\beta/N^2},\qquad
\zeta=e^{2\pi i/5},\qquad
\beta=\frac{\pi}{\sqrt{15}},
\qquad
c_N(y)=\sqrt{y\,g_1(\beta/N^2)},
\quad 0.6\le y\le6.6.
\tag{1}
$$

The square root has positive real part. These fields belong to a fixed compact set of the right half-plane for all sufficiently large $N$.

Use the contact-local cycle of [finite-beta-contact-local-cycle.md](finite-beta-contact-local-cycle.md), with a fixed periodic Lipschitz profile $h$, contact slope $C_N=C_0N^s$, $s>0$, and corrected heights $v_i$. Assume its global height span satisfies

$$
S=\max h-\min h<2\beta-\eta
\tag{2}
$$

for some fixed $\eta>0$. All sufficiently large ranks then obey the full physical pole-exclusion condition.

Let $J$ be a closed angular interval of width

$$
W<\frac{7\pi}{5},
\tag{3}
$$

on which the desired profile has a strict monotonicity constant

$$
h(\theta)-h(\phi)\ge\kappa(\theta-\phi)
\quad(\theta\ge\phi,\ \theta,\phi\in J),
\qquad \kappa>0.
\tag{4}
$$

Define an exceptional set $B$ of $k$ labels by requiring every label outside $B$ to satisfy both

$$
\theta_i\in J,\qquad v_i=h(\theta_i).
\tag{5}
$$

The set $B$ therefore contains every modified coordinate and every coordinate outside the retained arc. On a generic active shortest-path cell, each label outside $B$ can be treated as a root. Ties lie on cells of lower dimension or give the same differential; they do not affect the integral estimates below. Let $\mathcal S_{N,k}$ be the union of sectors satisfying (5) for some $B$ of size at most $k$.

For every reduced rank $p\le N$, all parameters remain those of (1). In particular, the linear field is still $Nc_N(y)$, not $pc_p(y)$, and the regular couplings remain $g_m(\beta/N^2)$.

Write

$$
\mathcal C_q(\mathbf z)_{ij}=\frac1{1-qz_i/z_j},
$$
$$
\mathcal W_{p|N}(\mathbf z;y)
=\exp\!\left[Nc_N(y)\sum_{i=1}^p(z_i+z_i^{-1})\right]
\prod_{i,j=1}^p K_{\delta_N}^{>1}(z_i/z_j),
\tag{6}
$$

where the complete regular factor $K_{\delta_N}^{>1}$ is defined by the meromorphic product in [finite-beta-coupled-regular-source.md](finite-beta-coupled-regular-source.md). The second line of (6) is a product of the displayed exponential and pair product.

Let $\mathcal Q_{p|N}(y;J)$ denote the absolute principal-core integral on $\gamma_h^p$, including the scalar prefactor:

$$
\mathcal Q_{p|N}
=\frac{|q_N|^{-p(p-1)/2}}{p!}
\int_{J^p}
\left|\det\mathcal C_{q_N}(\mathbf z)\,
\mathcal W_{p|N}(\mathbf z;y)\right|
\prod_{i=1}^p
\frac{|1-ih'(\theta_i)|\,d\theta_i}{2\pi},
\qquad z_i=e^{h(\theta_i)+i\theta_i}.
\tag{7}
$$

The intended integrand in (7) is the modulus of the product $\det\mathcal C_{q_N}\,\mathcal W_{p|N}$. No positivity of either complex factor is assumed. For Lipschitz $h$, the derivative is understood almost everywhere.

## Scalar clearance on the core

The strictly increasing retained arc has a scalar clearance independent of $N$. Put

$$
\eta_0=\min\{\alpha/2,2\pi-\alpha-W,\pi/2\}>0,
\quad \alpha=\frac{2\pi}{5},
$$
$$
d_0=\min\{1-e^{-\kappa\alpha/2},\sin\eta_0\}>0.
\tag{8}
$$

For any two points of the retained arc and every $\delta\ge0$,

$$
|1-\zeta e^{-\delta}z_i/z_j|\ge d_0.
\tag{9}
$$

Indeed, let $d=\theta_i-\theta_j$. When $d\le-\alpha/2$, strict monotonicity gives $|z_i/z_j|\le e^{-\kappa\alpha/2}$. When $d>-\alpha/2$, the phase $\alpha+d$ belongs to $(\alpha/2,\alpha+W)$, whose distance from $2\pi\mathbb Z$ is bounded below by $\min\{\alpha/2,2\pi-\alpha-W\}$. The radial or angular lower bound proves (9).

On the entire contact-local cycle, the existing clearance theorem instead gives a polynomial bound

$$
\max_{i,j}|\mathcal C_{q_N}(\mathbf z)_{ij}|
\le H_N,\qquad H_N\le C N^{s+2}.
\tag{10}
$$

Only a bounded number of such unrestricted entries will be needed per exceptional coordinate.

## Mixed minor comparison

Let $R,S$ be two sets of retained labels of equal size $m$, and let $T=R\cap S$, $p=|T|$. Suppose $m-p\le k$. There is a constant $D$, independent of $N,R,S$, such that

$$
\boxed{
|\det\mathcal C_q[R,S]|
\le e^{DNk}\,|\det\mathcal C_q[T,T]|.}
\tag{11}
$$

To prove this, write the Cauchy determinant as

$$
\det\left[\frac1{1-qx_i/y_j}\right]_{i,j=1}^m
=
\varepsilon_m q^{m(m-1)/2}
\frac{
\left(\prod_jy_j\right)
\left(\prod_{i<i'}(x_i-x_{i'})\right)
\left(\prod_{j<j'}(y_j-y_{j'})\right)
}{
\prod_{i,j}(y_j-qx_i)
},
\tag{12}
$$

where $|\varepsilon_m|=1$. Divide the rational expression in (12) by the expression for the principal $T$ minor. Every retained point has modulus between two fixed positive constants. Every new denominator obeys $|y_j-qx_i|\ge(\min_{\gamma_h}|z|)d_0$. At most $2Nk$ denominator factors and $2Nk$ Vandermonde factors remain. Their individual bounds give (11), including the column factors and the harmless power of $q$.

This argument does not divide by a small Vandermonde after taking absolute values. The common factors cancel algebraically first. The remaining quotient is a bounded rational function and extends continuously across coincidences. Therefore (11) holds even when the principal minor vanishes.

Now expand the full determinant along the $k$ exceptional rows. The surviving column set has at most $k$ exceptional columns; expand along those, say $b\le k$. Every remaining row and column belongs to the retained set. Their common principal core has rank

$$
p\ge N-k-2b\ge N-3k.
\tag{13}
$$

The two removed minors use a total of $k+b\le2k$ unrestricted entries. Their determinant bounds and the choices of rows and columns cost at most

$$
\exp[O(k\log N)]H_N^{2k}.
\tag{14}
$$

Applying (11) to the remaining mixed minor proves a pointwise bound by a sum of principal cores of ranks in $[N-3k,N]$, with total extra logarithmic cost $O(Nk)+O(k\log N)$.

## Complete-source comparison

Let a principal retained core have rank $p\ge N-3k$. Factoring (6) exactly gives

$$
\mathcal W_{N|N}
=\mathcal W_{p|N}
\exp\!\left[Nc_N(y)\sum_{i\notin T}(z_i+z_i^{-1})\right]
\prod_{\substack{i,j\le N\\(i,j)\notin T\times T}}
K_{\delta_N}^{>1}(z_i/z_j).
\tag{15}
$$

All factors on the right of (15) multiply. There are at most $6Nk$ removed ordered pairs and at most $3k$ removed one-body terms. The latter cost $\exp[O(Nk)]$, uniformly over the physical field interval, because the global heights remain bounded.

Under (2), all regular denominator families other than the two nearest ones have fixed clearance. The two nearest families have polynomial clearance on the contact-local cycle. Their multiplicities are fixed in the product for $K_\delta$, and its infinite tail converges uniformly. Consequently

$$
\sup_{\text{cycle},\,i,j}
|K_{\delta_N}^{>1}(z_i/z_j)|
\le C N^d
\tag{16}
$$

for a fixed exponent $d$. Equations (15)--(16) give

$$
|\mathcal W_{N|N}|
\le e^{D_1Nk\log N}\,|\mathcal W_{p|N}|.
\tag{17}
$$

No inverse of $\mathcal W_{p|N}$ is estimated: its factors are retained exactly, so zeros do not invalidate the argument.

There is a useful stronger case. If

$$
S<\beta-\eta
\tag{18}
$$

for a fixed $\eta>0$, every regular pair ratio stays in a strict Fourier annulus for all sufficiently large $N$. Normal convergence then replaces (16) by a constant bound, and

$$
|\mathcal W_{N|N}|
\le e^{D_2Nk}\,|\mathcal W_{p|N}|.
\tag{19}
$$

The same improvement holds under any other uniform bound for the regular pair factor on the selected sectors. These estimates retain all modes and the diagonal factors at their actual regulator.

## Integrated reduction

The active-forest Jacobian theorem in [finite-beta-contact-forest-jacobian.md](finite-beta-contact-forest-jacobian.md) applies on each generic cell. All nonroot vertices lie in the exceptional set. Thus its modulus satisfies

$$
|\mathcal J_N|
\le (1+L_h^2)^{N/2}(1+C_N^2)^{k/2},
\tag{20}
$$

where $L_h$ is a Lipschitz constant for $h$. A root retained in the principal core has the ordinary factor $|1-ih'|$; those factors are kept in (7). All remaining angular volumes are at most one when normalized by $2\pi$. The scalar prefactor ratio between ranks $N$ and $p$ is bounded by $e^{\beta/2}$, and $p!/N!\le1$. The possible exceptional sets and determinant expansions contribute only $\exp[O(k\log N)]$.

Let $\mathcal A_{N,k}(y)$ be the absolute integral of the full physical conditional density over $\mathcal S_{N,k}$, including $1/N!$ and the rank-$N$ scalar prefactor. There is a constant $D_3$ such that, for $0\le k\le N/6$,

$$
\boxed{
\mathcal A_{N,k}(y)
\le
\exp[D_3(Nk\log N+N+k\log N)]
\sum_{p=N-3k}^{N}\mathcal Q_{p|N}(y;J).}
\tag{21}
$$

The constants are uniform for $0.6\le y\le6.6$. Under (18), the term $Nk\log N$ in (21) improves to $Nk$.

In particular, if $k_N=o(N/\log N)$, then

$$
\limsup_{N\to\infty}\frac1{N^2}\log\mathcal A_{N,k_N}(y)
\le
\limsup_{N\to\infty}
\max_{N-3k_N\le p\le N}
\frac1{N^2}\log\mathcal Q_{p|N}(y;J).
\tag{22}
$$

Under (18), (22) holds for every $k_N=o(N)$. The same comparison holds after multiplying both sides by the first-mode Laplace weight $e^{-N^2y}$ and integrating over a fixed compact field interval.

## Signed limitation

Equation (21) is an upper reduction to a nearby retained core, rather than an exponentially small error estimate relative to that core. Its cost $e^{O(Nk)}$ is subquadratic for sublinear $k$, but it is not close to one. Even a finite number of contact components can therefore have the same leading quadratic rate as the retained signed integral and cancel it.

The estimate does distinguish the contact-local cycle from the shared gate. In the latter, one exterior coordinate changes the entire bulk action by order $N^2$, and [finite-beta-gate-complement.md](finite-beta-gate-complement.md) exhibits the resulting absolute obstruction. Here the unchanged principal core carries the quadratic action for sparse exceptions; the source comparison costs only the interactions involving the exceptional labels. Completing the signed problem requires the actual contact amplitudes and their phases, or a uniform argument for the principal-core integral together with those amplitudes.
