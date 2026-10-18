# Finite-β compact pure-CS comparison

This note records a limitation of completing the physical compact contour to a Gaussian Chern–Simons cycle at fixed finite β. At the onset benchmark $S=2$, the one-body moment comparison requires physical half-width $D>4/15$, whereas the first bracket wall allows only $D<1/10$. This is a precise obstruction to the momentwise near-unitary argument. It is not a proof that the complete trace-constrained index, or its fully compact signed core, fails: those quantities retain cancellations between several faces and, for the index, the nonpolynomial modular source.

The calculation uses the source-free equal-period kernel

\[
G_0(x)=e^{-\pi iN\sum_i x_i^2}\prod_{i<j}4\sinh^2\!\pi(x_i-x_j),
\qquad x_i=\frac{i u_i}{\sigma},\qquad \sigma=-a+ib,
\tag{1}
\]

with $a,b>0$ and $b>a$. A Weyl denominator is a determinant of $e^{2\pi\rho_jx}$, where $\rho_j=(N+1)/2-j$. The complete one-body cycle is the line containing $i\mathbb R/\sigma$, with its usual Gaussian orientation. All statements below concern fixed $\sigma$, then $N\to\infty$.

## Exact moment

Put

\[
\alpha=\rho_j+\rho_k=N+1-j-k,\qquad t=\frac{\alpha}{N},\qquad
c=-\frac{\pi i}{\sigma^2},\qquad \gamma=\Re c=\frac{2\pi ab}{|\sigma|^4}>0.
\tag{2}
\]

For a physical segment $u\in[-D_-,D_+]$, $D_\pm>0$, define

\[
A^{\mathrm c}_{jk}=\frac{i}{\sigma}\int_{-D_-}^{D_+}
 e^{-Nc u^2+2\pi i\alpha u/\sigma}\,du,
\qquad
A^{\infty}_{jk}=\frac{e^{-\pi i/4}}{\sqrt N}e^{-\pi i\alpha^2/N}.
\tag{3}
\]

Gaussian completion gives the exact identity

\[
\frac{A^{\mathrm c}_{jk}}{A^{\infty}_{jk}}
=1-\frac12\operatorname{erfc}\!\left(\sqrt{Nc}(D_++\sigma t)\right)
 -\frac12\operatorname{erfc}\!\left(\sqrt{Nc}(D_--\sigma t)\right).
\tag{4}
\]

The square root has positive real part. For fixed positive $D_\pm$, all arguments remain in a closed subsector of $|\arg z|<3\pi/4$, and their magnitudes are bounded below by a constant times $\sqrt N$. Thus the standard erfc expansion is uniform over all moment indices.

The endpoint exponents are particularly simple:

\[
\Re\!\left[c(D_++\sigma t)^2\right]
=\gamma D_+(D_+-D_{\mathrm{crit}}t),\qquad
\Re\!\left[c(D_--\sigma t)^2\right]
=\gamma D_-(D_-+D_{\mathrm{crit}}t),
\tag{5}
\]

where

\[
D_{\mathrm{crit}}=\frac{|\sigma|^2}{a}.
\tag{6}
\]

Consequently a fixed positive exponential rate, uniform in $j,k,N$, requires and is supplied by $D_+>D_{\mathrm{crit}}$ and $D_->D_{\mathrm{crit}}$. The finite-$N$ sign threshold is $D_\pm>D_{\mathrm{crit}}(1-1/N)$. One long side cannot compensate for a short opposite side: the two extreme corners have opposite $t$.

For fixed widths above (6), let

\[
\eta=\gamma\min_{\pm}D_\pm(D_\pm-D_{\mathrm{crit}})>0.
\tag{7}
\]

Then $A^{\mathrm c}_{jk}/A^{\infty}_{jk}=1+O(N^{-1/2}e^{-\eta N})$ and $A^{\mathrm c}_{jk}-A^{\infty}_{jk}=O(N^{-1}e^{-\eta N})$. The complete matrix $A^\infty$ is unitary up to an overall phase. Hence

\[
\left\|(A^\infty)^{-1}A^{\mathrm c}-I\right\|_{\mathrm{op}}
=O(e^{-\eta N}),\qquad
\log\frac{\det A^{\mathrm c}}{\det A^\infty}=O(Ne^{-\eta N}).
\tag{8}
\]

At equality $D_\pm=D_{\mathrm{crit}}$, a fixed exponential rate is lost, but the corner errors are $O(N^{-1}e^{-c(j+k-1)})$, with the reflected expression at the opposite corner. Their total entrywise magnitude is $O(N^{-1})$, so determinant convergence can still be algebraic. If either width is fixed below (6), its extreme corner instead has an exponentially growing relative error; the opposite erfc term decays there and cannot cancel it.

## Onset geometry

For onset parameter $S>1$, the equal-period saddle has

\[
a=\frac{1}{2(3S-1)},\qquad
b=\frac{1}{2\sqrt{(S+1)(3S-1)}},\qquad
|\sigma|^2=\frac{S}{(S+1)(3S-1)^2}.
\tag{9}
\]

The first bracket wall gives the symmetric physical half-width

\[
D_{\mathrm{wall}}=\frac{S-1}{2(3S-1)},\qquad
D_{\mathrm{crit}}=\frac{2S}{(S+1)(3S-1)}.
\tag{10}
\]

There is room for the strict moment comparison inside that wall precisely when

\[
D_{\mathrm{wall}}>D_{\mathrm{crit}}
\iff S^2-4S-1>0
\iff S>2+\sqrt5.
\tag{11}
\]

For integer onset labels the first possibility is $S=5$. At the boundary $S=2+\sqrt5$, the available strict bracket margin vanishes. The decay constant in (7) uses

\[
\gamma=\frac{\pi(S+1)^{3/2}(3S-1)^{5/2}}{2S^2}.
\tag{12}
\]

For a rank-$m$ Weyl determinant at Gaussian level $N$, replace the extremal value $1-1/N$ of $|t|$ by $(m-1)/N$. Thus removing only a small fraction of the eigenvalues does not remove the width obstruction.

At $S=2$, explicitly,

\[
\sigma=-\frac1{10}+\frac{i}{2\sqrt{15}},\quad
\beta=\frac{\pi}{\sqrt{15}},\quad
x=\left(\frac{5\sqrt{15}}4-\frac{15i}4\right)u,\quad
c=\frac{75\pi}{8}(\sqrt{15}+i),
\tag{13}
\]

and $D_{\mathrm{wall}}=1/10<4/15=D_{\mathrm{crit}}$. The saddle projection alone fits the wall: $u_*=-\sigma t$ has $|\Re u_*|\le 1/10$. That projection does not control the real part of the endpoint action. At $D=1/10$, the extreme moment has

\[
\left|\frac{A^{\mathrm c}_{11}-A^{\infty}_{11}}{A^{\infty}_{11}}\right|
\asymp N^{-1/2}\exp\!\left(\frac{5\pi\sqrt{15}}{32}N\right).
\tag{14}
\]

The same failure holds for every permitted fixed $0<D<1/10$.

## Trace constraint and Weyl sum

For an individual Weyl summand, its vector of centers $t_i=(\rho_i+\rho_{\pi(i)})/N$ already sums to zero. Imposing $\sum_i u_i=0$ therefore does not translate those centers. On the face $u_i=D_+$, Gaussian completion on the trace hyperplane has the stationary values $q_j=-q_i/(N-1)$, $j\ne i$, where $q_i=u_i+\sigma t_i$. The relative face exponent is

\[
-\frac{N^2}{N-1}\,c(D_++\sigma t_i)^2.
\tag{15}
\]

Thus trace centering preserves the endpoint threshold. Formula (15) alone is a statement about one Weyl summand, but the first-face calculation can also be summed exactly.

Let $K_{SU,N}(x)\,dx$ denote the signed one-point **counting** density for the normalized complete pure $SU(N)$ integral, so that $\int K_{SU,N}(x)\,dx=N$. Set $c_{\mathrm{eff}}=e^{-\pi i/4}\sqrt{N-1}/N$. Fourier inversion of the complete moment matrix followed by removal of the independent center Gaussian gives

\[
K_{SU,N}(x)=\frac{1}{Nc_{\mathrm{eff}}}
\sum_{\alpha=-N+1}^{N-1}(N-|\alpha|)
\exp\!\left[-\frac{\pi iN^2x^2}{N-1}
+\frac{2\pi N\alpha x}{N-1}
+\frac{\pi i\alpha^2}{N-1}\right].
\tag{16}
\]

Each completed summand integrates to $c_{\mathrm{eff}}$, verifying the normalization. For fixed $\Re x>0$, put $\alpha=N-1-\ell$. The remaining sum is geometrically dominated, giving

\[
K_{SU,N}(x)=
\frac{(-1)^{N-1}e^{-\pi iN^2x^2/(N-1)+2\pi Nx}}
{Nc_{\mathrm{eff}}(1-e^{-2\pi x})^2}
\left(1+O(N^{-1})\right).
\tag{17}
\]

In particular, at the benchmark wall $x_0=(\sqrt{15}-3i)/8$,

\[
|K_{SU,N}(x_0)|=
\frac{e^{-3\pi\sqrt{15}/32}}{|1-e^{-2\pi x_0}|^2}
N^{-1/2}e^{(5\pi\sqrt{15}/32)N}
\left(1+O(N^{-1})\right).
\tag{18}
\]

The physical $du$ density has the additional Jacobian $i/\sigma$. This exact Weyl-summed result rules out cancellation of the first-face growth by trace centering or by the Weyl sum with the other coordinates complete. It does not rule out cancellation among the faces of a fully compact trace-constrained integral.

## Signed product-cube check

For the unprojected product cube $u_i\in[-D,D]$, Andréief gives the exact ratio $\det A^{\mathrm c}/\det A^\infty$. The following values are direct high-precision determinant evaluations of (4):

| $N$ | $N^{-2}\log\lvert\det A^{\mathrm c}/\det A^\infty\rvert$, $D=.09$ | Same quantity, $D=.10$ |
| --- | ---: | ---: |
| 4 | 0.1671609574679437 | 0.1909373260202495 |
| 8 | 0.2070666645473915 | 0.2347666682255500 |
| 12 | 0.2154857596619215 | 0.2438682412748186 |
| 16 | 0.2186384508149471 | 0.2469165551310538 |
| 24 | 0.2210829910032312 | 0.2494460169362559 |
| 32 | 0.2220067361116355 | 0.2503815262617809 |

The computations used mpmath at 100 and 180 decimal digits through `uv run`; corresponding displayed quantities agreed to better than $4\times10^{-90}$. Direct quadrature of sample $N=4$ entries checked the erfc implementation, and $|\det A^\infty|=1$ was recovered numerically. The exact executed probe and independent spot-check bodies are preserved in [finite-beta-compact-check.py](../tmp/finite-beta-compact-check.py); from the repository root, reproduce them with `uv run --no-project --with mpmath python research/n4-sym-index-dressed-entropy/tmp/finite-beta-compact-check.py`. They were saved without an additional run. This is evidence about the signed product-cube determinant, including its Weyl cancellation, at zero FI. It supplies neither a large-$N$ theorem nor the trace-projected answer.

## Exact trace projection

The signed compact trace core has an exact one-dimensional representation that retains both the determinant cancellation and the trace projection. Use physical $du$ measure and write

\[
Z_D^\delta=\frac1{N!}\int_{[-D,D]^N}
\delta\!\left(\sum_i u_i\right)
G_0(iu/\sigma)\,d^Nu,\qquad
M_{D,jk}(\eta)=\int_{-D}^{D}
e^{-Ncu^2+2\pi i(\alpha_{jk}/\sigma+\eta)u}\,du.
\tag{19}
\]

The convention $\delta(s)=\int_{\mathbb R}e^{2\pi i\eta s}\,d\eta$ and Andréief give

\[
Z_D^\delta=\int_{\mathbb R}\det M_D(\eta)\,d\eta.
\tag{20}
\]

Euclidean hyperplane measure multiplies both compact and complete integrals by $\sqrt N$; their ratio is unchanged. The common Jacobian from $du$ to $dx$ likewise cancels in that ratio.

All matrix entries in (20) are explicit. Put

\[
h_{jk}(\eta)=\frac{\sigma(\alpha_{jk}+\sigma\eta)}N,\qquad
P_{jk}(\eta)=\frac12\left\{
\operatorname{erf}\!\left[\sqrt{Nc}(D+h_{jk}(\eta))\right]
+\operatorname{erf}\!\left[\sqrt{Nc}(D-h_{jk}(\eta))\right]\right\}.
\tag{21}
\]

Then

\[
M_{D,jk}(\eta)=
\sqrt{\frac{\pi}{Nc}}\,
e^{-\pi i(\alpha_{jk}+\sigma\eta)^2/N}P_{jk}(\eta),\qquad
\det M_\infty(\eta)=\det M_\infty(0)e^{-\pi i\sigma^2\eta^2}.
\tag{22}
\]

The complete trace normalization is $Z_\infty^\delta=\det M_\infty(0)/\sqrt{i\sigma^2}$, since $\Re(i\sigma^2)=2ab>0$. Define the unitary matrix $F_{jk}=N^{-1/2}e^{-2\pi i\rho_j\rho_k/N}$ and let $\odot$ denote entrywise multiplication. Factoring the row and column phases in (22) gives the exact balanced formula

\[
\boxed{\displaystyle
\frac{Z_D^\delta}{Z_\infty^\delta}
=\sqrt{i\sigma^2}\int_{\mathbb R}
e^{-\pi i\sigma^2\eta^2}
\frac{\det(F\odot P(\eta))}{\det F}\,d\eta.}
\tag{23}
\]

Every square root is fixed by its convergent Gaussian integral. Formula (23) is an exact finite-$N$ reduction, not an estimate obtained by taking the absolute value inside a Weyl sum.

For $N\ge2$, integration by parts gives $M_{D,jk}(\eta)=O_H(|\Re\eta|^{-1})$ uniformly on each fixed strip $|\Im\eta|\le H$. Therefore $\det M_D(\eta)=O_H(|\Re\eta|^{-N})$, so (20) is absolutely convergent and admits any fixed horizontal contour shift. A direct proof of the delta inversion may first insert $e^{-\pi\epsilon\eta^2}$, apply Fubini and Andréief, and then send $\epsilon\downarrow0$.

The visible Gaussian in (23) does not justify an infinite tilted FI contour. The original determinant is the Fourier transform of a compactly supported slice density and has exponential growth along nonreal FI rays; the determinant ratio in (23) cancels the apparent Gaussian damping. Contours may be deformed inside a bounded horizontal strip, or bent locally and returned to horizontal tails. Retaining a nonzero Fourier Gaussian regulator would change the trace constraint.

## Full-period qualification

For trace modulo period $P$, the periodic delta gives a discrete FI sum:

\[
\delta_P(s)=\sum_{\ell\in\mathbb Z}\delta(s-\ell P)
=\frac1P\sum_{m\in\mathbb Z}e^{2\pi ims/P},
\qquad
Z_{D,\mathrm{mod}\,P}^\delta
=\frac1P\sum_{m\in\mathbb Z}\det M_D(m/P).
\tag{24}
\]

For $N\ge2$ the series is absolutely convergent. It includes every sheet $\sum_i u_i=\ell P$ meeting the cube, whereas (20) selects only the central sheet. With normalized torus measures $du/P$ and the dimensionless constraint $P\delta_P$, the expression is $\sum_m\det[M_D(m/P)/P]$. Alternatively, a full $SU(N)$ torus can be parameterized with real trace zero by taking $u_1,\ldots,u_{N-1}$ in one period and setting $u_N=-\sum_{i<N}u_i$; the last coordinate then need not lie in that interval. A central trace-zero cube is a different domain.

Artificial internal faces cancel exactly when a fixed lifted integration domain is partitioned and every piece retains the same analytic density. There is already a source-free product-cube illustration: at $S=2$, the full centered interval has $D=1/2>D_{\mathrm{crit}}$, and (8) gives

\[
\frac{\det A^{\mathrm c}_{D=1/2}}{\det A^\infty}
=1+O\!\left(N e^{-(35\pi\sqrt{15}/32)N}\right).
\tag{25}
\]

Thus the large signed small-cube contribution in the table can cancel against the other pieces of the larger product cube. Equation (25) is at zero FI and does not supply a uniform estimate for the projected integral (23).

Finally, the pure kernel $G_0(iu/\sigma)$ is not itself periodic under physical shifts $u_i\mapsto u_i+P$. Its hyperbolic divisors occur at $u_i-u_j\in\sigma\mathbb Z$ and are moved by a generic real-period shift. Consequently (24), applied only to this pure kernel, is a precisely specified lifted-domain integral rather than an intrinsic physical torus density. A Gaussian lattice periodization can restore periodicity and gives a theta representation, but changes the integrand. Identifying either construction with the physical full integral requires the omitted modular factor and its exact periodicity.

The concrete endpoint is the signed one-dimensional representation (23), with (24) for a modulo-trace constraint. Neither the width obstruction nor the zero-FI product-cube calculation decides the full physical trace integral.
