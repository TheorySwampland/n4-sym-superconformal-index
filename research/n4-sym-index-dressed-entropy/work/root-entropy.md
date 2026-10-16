# Cancellation at the fifth-root benchmark

The nonreal scalar root has useful exact structure, but a new explicit witness shows that taking the modulus of the gauge integrand loses an amount of order $N^2$ at the proposed black-hole saddle. The witness is analytic and involves only three Fourier modes. It is a lower bound for the positive comparison model, not a lower bound for the signed index. The phase-sensitive bound for the polynomial rank expansion obtained in the same exploration batch is recorded separately in [root-gaussian-entropy.md](root-gaussian-entropy.md).

## Explicit positive comparison witness

Use the benchmark fugacities from [plateau-potential.md](plateau-potential.md):

$$
\zeta=e^{-2\pi i/5},\qquad r=e^{-\pi/\sqrt{15}},\qquad
t=\zeta,\qquad z=w=re^{-3\pi i/5},\qquad p=q=re^{\pi i/5}.
$$

They obey $pq=tzw$. Write

$$
f_m=1-\frac{(1-t^m)(1-z^m)(1-w^m)}{(1-p^m)(1-q^m)},\qquad e_m=\operatorname{Re}f_m-1.
$$

The Haar energy of a probability measure $\mu$ on the eigenvalue circle is

$$
\mathcal E(\mu)=\sum_{m\ge1}\frac{e_m}{m}|\mu_m|^2,
\qquad \mu_m=\int e^{im\theta}\,d\mu(\theta).
$$

At the scalar boundary, this formula is used only on the finitely supported Fourier witness below, so no convergence at a singular measure is required. Take the nonnegative normalized density

$$
\boxed{d\mu_*(\theta)=\frac{(1+\cos\theta)^3}{5\pi}\,d\theta.}
$$

Expanding the cube gives

$$
\mu_{*,1}=\frac34,\qquad \mu_{*,2}=\frac3{10},\qquad
\mu_{*,3}=\frac1{20},\qquad \mu_{*,m}=0\quad(m\ge4).
$$

Consequently its energy is exactly

$$
E_*:=\mathcal E(\mu_*)=
\frac9{16}e_1+\frac9{200}e_2+\frac1{1200}e_3.
\tag{1}
$$

The accompanying interval computation [root_energy.py](root_energy.py) gives the deliberately rounded enclosures

$$
\begin{aligned}
2.73515294233726&<e_1<2.73515294233728,\\
-2.46011119151373&<e_2<-2.46011119151370,\\
-1.49742328972635&<e_3<-1.49742328972632,
\end{aligned}
$$

and hence

$$
\boxed{1.42657067370515<E_*<1.42657067370517.}
\tag{2}
$$

These enclosures are obtained by interval exponentiation and the elementary rational expression for $f_m$; no optimization or large-rank numerical extrapolation enters them.

The formal canonical action of the benchmark black hole is

$$
A_* = \frac{\pi\sqrt{15}}{10}=1.21673360279208\ldots.
$$

Thus

$$
\boxed{E_*-A_*>0.20983707091306.}
\tag{3}
$$

In particular, even the exact supremum over all probability measures in the Haar upper model is strictly greater than $A_*$. Improving a numerical optimization of that positive model cannot close this gap.

## Consequence for the benchmark coefficient upper route

The boundary radii are $\beta_*=(0,b,b,b)$, $b=\pi/\sqrt{15}$, in the independent coordinates $(x_1,x_2,x_3,p)$. At every plateau point $\alpha=(a,3,3,0)$ the Cauchy cost is

$$
\beta_*\cdot\alpha=6b,
\qquad
6b+A_*=\frac{\pi\sqrt{15}}2=\widehat s_{\rm dress}(\alpha).
$$

The Haar majorant of [canonical-bound.md](canonical-bound.md), optimized over every eigenvalue measure and every fugacity phase at these radii, is at least $E_*$. Therefore its value plus the Cauchy cost exceeds the desired plateau entropy by at least the gap in (3). This statement excludes a certificate at these specific benchmark radii. It does not exclude a certificate at different radii and is not a counterexample to the proposed equality.

The strict gap persists inside the ordinary fugacity chamber. Put

$$
t_\delta=\zeta e^{-\delta},\qquad q_\delta=e^{-\delta}p,
\qquad \beta_\delta=(\delta,b,b,b),\qquad \delta>0,
$$

and leave $z,w,p$ fixed. The balancing constraint is preserved. Since (1) uses only three modes, its energy $E_\delta$ is continuous and tends to $E_*$. Thus a whole neighborhood of this boundary approach retains a positive gap over the formal benchmark action. No uniform passage through infinitely many Fourier modes is needed for this witness.

## The required cancellation is exponential

For fixed $\delta>0$, let

$$
Z^{\rm abs}_{N,\delta}
=\int_{U(N)}dU\,
\exp\left[\sum_{m\ge1}\frac{\operatorname{Re}f_m(\delta)}m
|\operatorname{Tr}U^m|^2\right].
$$

This is the modulus of the integrand integrated over Haar measure, rather than the modulus of the integrated index. The standard elementary eigenvalue-box lower estimate gives

$$
\liminf_{N\to\infty}\frac1{N^2}\log Z^{\rm abs}_{N,\delta}\ge E_\delta.
\tag{4}
$$

Here the estimate can be justified directly. First replace $\mu_*$ by $(1-\eta)\mu_*+\eta\,d\theta/(2\pi)$, whose density is smooth and bounded above and below by positive constants. Place eigenvalues in intervals of width $cN^{-2}$ around its $N$ quantiles. Their interval volume and the Weyl factor $1/N!$ have logarithm $O(N\log N)$. The Vandermonde logarithm divided by $N^2$ tends to the double logarithmic energy of the density: quantile spacing is bounded above and below by constants times $N^{-1}$, and the logarithmic diagonal singularity is integrable. The external double-trace potential converges uniformly because $f_m(\delta)$ decays geometrically. Its limiting contribution together with Haar repulsion is $(1-\eta)^2E_\delta$. Sending $\eta\downarrow0$ proves (4).

Suppose the exact complex index along this approach were shown to have canonical pressure $A_\delta\to A_*$. Equation (4) would then force its average phase to obey

$$
\limsup_{\delta\downarrow0}\limsup_{N\to\infty}
\frac1{N^2}\log
\frac{|\mathcal I_{U(N)}(\beta_\delta,\theta_*)|}{Z^{\rm abs}_{N,\delta}}
\le -(E_*-A_*)<-0.20983707091306.
\tag{5}
$$

This is a conditional consequence, not an established asymptotic of the signed index. It quantifies why a proof of the expected action cannot merely show that cancellation is subexponential after discarding gauge-integrand phases. At this benchmark, that proposed no-cancellation statement would conflict with the expected action itself.

## What remains to estimate

The restricted Hall–Littlewood traces and the Fredholm rank coefficient still retain complex phases. The estimates in [hl-root.md](hl-root.md) control which partitions and scalar jets can contribute, while the new bound in [root-gaussian-entropy.md](root-gaussian-entropy.md) controls an absolute upper rate. Neither controls the coherent signed sum in a four-charge window.

A viable fixed-interior lower bound needs a phase-sensitive asymptotic or another exact mechanism that proves a nonzero contribution after the cancellations of size (5). It also needs a uniform passage from the scalar boundary to scalar coefficients of order $N^2$, including the holomorphic remainder after the root poles are removed. For an upper counterexample, one would need a strict upper bound below the plateau value for the original coefficient window; the positive Haar majorant at the benchmark radii cannot provide it by (3).

One special positive comparison does not remove this difficulty. If only $g_1$ is nonzero, the coefficient of $g_1^H$ in the Hall–Littlewood diagonal is

$$
[g_1^H]a_\lambda(t,g)
=\frac{(1-t)^H}{H!\,b_\lambda(t)}G_\lambda(t)^2,
\qquad
G_\lambda(t)=H![p_1^H]Q'_\lambda(X;t),\qquad |\lambda|=H.
$$

At $t=-1$, only strict partitions survive; $b_\lambda(-1)=2^{\ell(\lambda)}$, and the real square makes these coefficients nonnegative. Their sum over partitions is one because the degree-$H$ trace of the operator $p_1\mapsto g_1p_1$, $p_m\mapsto0$ for $m>1$, is $g_1^H$. This is the shifted Plancherel specialization of the Schur $Q$ measure; see [Matsumoto](https://arxiv.org/abs/math/0312373). At a nonreal fifth root, positivity fails already in degree two:

$$
a_{(2)}=\frac{1-t}{2}g_1^2+\frac{1+t}{2}g_2,\qquad
a_{(1,1)}=\frac{1+t}{2}g_1^2+\frac{1-t}{2}g_2.
$$

The two $g_1^2$ coefficients have different complex phases at $t=\zeta$. The exactly positive root $-1$ specialization is therefore a useful solvable comparison, but it does not justify applying a positive partition measure to the benchmark trace.
