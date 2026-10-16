# Full-kernel instanton criterion

This route produces an exact untruncated probe criterion and a controlled obstruction to determining its sign from the known small-charge approximation. It does not construct a competing exact saddle or establish a failure of the four-charge coefficient envelope.

[Holden, §3–§5](https://arxiv.org/html/2604.00095v1#S3) tests eigenvalue tunnelling from an inversion-symmetric cut to $z=-1$ in the first three Fourier truncations. The reported negative action motivates this investigation; the small size of an omitted coupling alone is not a uniform bound on the full probe potential. [Choi–Jeong–Kim, §5.1](https://arxiv.org/html/2103.01401v3#S5.SS1) obtain a triangular limiting density near $x=-1$ and explain that the expansion involves the product of cutoff and small-charge parameter. Their leading density and action do not provide uniform subleading control. The estimates and trial-density construction below are derived directly from the full index kernel.

## Exact pair interaction

Use the equal-fugacity specialization

$$
x_1=x_2=x_3=\xi^2,\qquad p=q=\xi^3,\qquad |\xi|<1.
$$

Write

$$
f_m=1-\frac{(1-\xi^{2m})^3}{(1-\xi^{3m})^2},
\qquad b_m=1-f_m.
$$

After including Haar measure, the interaction of an unordered eigenvalue pair with ratio $u$ is

$$
\mathcal P_\xi(u)
=(1-u)(1-u^{-1})
\exp\left[\sum_{m\ge1}\frac{f_m}{m}(u^m+u^{-m})\right].
$$

The matter sum converges in $|\xi|^2<|u|<|\xi|^{-2}$. Retaining the Haar factors exactly avoids treating their Fourier series as an absolutely convergent series off the unit circle.

There is also an exact meromorphic product. Define $P=\xi^3$ and

$$
\Gamma(z;P,P)
=\prod_{j,k\ge0}\frac{1-P^{j+k+2}/z}{1-P^{j+k}z}.
$$

Then

$$
\boxed{\displaystyle
\mathcal P_\xi(u)
=\frac{\Gamma(\xi^2u;P,P)^3\Gamma(\xi^2/u;P,P)^3}
{\Gamma(u;P,P)\Gamma(1/u;P,P)}.}
$$

For example, the reflection and shift products give
$\Gamma(u;P,P)\Gamma(1/u;P,P)=-u/\theta(u;P)^2$.
Expanding the remaining convergent products gives the numerator
$3\xi^{2m}-2\xi^{3m}-3\xi^{4m}+2\xi^{6m}$ of $f_m$, which verifies the identity. This product continues the full force beyond the annulus of its Fourier expansion, away from its zeros and poles.

Let $K_\xi(u)=-\log\mathcal P_\xi(u)$, with branches continued along the chosen contour. For a normalized eigenvalue measure $\mu$, set

$$
E_\xi[\mu]=\frac12\iint K_\xi(z/w)\,d\mu(z)d\mu(w),
\qquad
V_\mu(z)=\int K_\xi(z/w)\,d\mu(w).
$$

The leading integrand is $e^{-N^2E_\xi}$. The $SU(N)$ singlet subtraction is independent of the eigenvalues and does not change this interaction or the probe force.

On the unit circle, with moments $\rho_m=\int z^m d\mu(z)$, the same functional is

$$
E_\xi[\mu]=\sum_{m\ge1}\frac{b_m}{m}\rho_m\rho_{-m}.
$$

The Haar part is understood by its usual logarithmic or Abel limit. The moment formula need not converge on a complex contour; the product definition remains available there.

## Probe action and a certification condition

At an exact stationary measure, $V_\mu$ is constant on its occupied cut. Its value is $2E_\xi[\mu]$, obtained by averaging over the cut. The complex action for transferring an infinitesimal filling fraction to a regular probe point is therefore

$$
\boxed{\displaystyle
\mathcal A_\mu(z)=V_\mu(z)-2E_\xi[\mu].}
$$

The first variation is $\nu\mathcal A_\mu(z)$; the self-interaction of the newly opened small cut enters at higher order. A single-eigenvalue transfer has $\nu=1/N$ and weight $e^{-N\mathcal A}$. A negative real part is a local energetic instability of this saddle, provided the deformation belongs to a contributing integration cycle.

The location $z=-1$ is not an artefact of a Fourier truncation. If $\mu$ is invariant under $w\mapsto w^{-1}$, the full pair product gives $V_\mu(z)=V_\mu(z^{-1})$. Hence $z\partial_zV_\mu$ vanishes at $z=-1$ whenever the probe potential is regular there. This establishes an exact stationary probe, but not the sign of its action.

An explicit truncation bound is available on controlled complex contours. Put $r=|\xi|$, and suppose all ratios needed for the background and probe obey $B^{-1}\le|z/w|\le B$, with $B\ge1$ and $\eta=r^2B<1$. Since

$$
|f_m|\le\frac{10r^{2m}}{(1-r^{3m})^2},
$$

the omitted matter part after mode $L$ has pair-potential norm at most

$$
T_L(r,B)=
\frac{20\eta^{L+1}}
{(L+1)(1-\eta)(1-r^{3(L+1)})^2}.
$$

Its logarithmic-force norm is at most $(L+1)T_L$. For a fixed probability measure, the corresponding error in $\mathcal A=V-2E$ is at most $2T_L$. A small bare value of $|f_{L+1}|/(L+1)$ does not imply either bound is small: complex eigenvalue ratios amplify the modes, and the whole tail must be included.

This does not yet bound the difference between the truncated and full saddles. A usable certificate would additionally establish an exact saddle near the approximate one and a probe-action error $\delta_A$ from that displacement. Then

$$
\operatorname{Re}\mathcal A_L(-1)+2T_L+\delta_A<0
$$

would certify a negative full action. One way to obtain $\delta_A$ is an implicit-function estimate for the full density and endpoint equations: a residual bound $\varepsilon$, inverse linearized-operator bound $K$, and derivative Lipschitz bound $L_1$ with $K^2L_1\varepsilon<1/2$ give a nearby solution within $2K\varepsilon$. A probe Lipschitz bound then controls $\delta_A$. None of the needed inverse-operator or contour-admissibility bounds has been established here. Near the small-charge endpoint, the calculation below identifies precisely why uniform control is difficult.

## A controlled real-axis statement

For either real $\xi\in(-1,0)$ or $\xi\in(0,1)$, all $b_m$ lie strictly between zero and one. For the negative axis this follows by comparing the even and odd denominators and using

$$
(1-r^3)^2-(1-r^2)^3
=r^2(1-r)^2(2r^2+4r+3)>0.
$$

Thus the uniform circle measure minimizes the real circle functional. There is also an exact finite-rank index bound:

$$
1\le\mathcal I_{U(N)}(\xi)
\le\prod_{m\ge1}(1-f_m)^{-1}<\infty.
$$

To prove the upper bound, expand the positive exponential in power sums. For any partition $\lambda$, Schur orthogonality gives
$\int_{U(N)}|p_\lambda|^2\le z_\lambda$,
because restricting the character sum to partitions of length at most $N$ only removes nonnegative terms. Substitution into the exponential expansion gives the displayed product. The lower bound follows pointwise. Removing the rank-independent abelian factor proves

$$
\lim_{N\to\infty}N^{-2}\log\mathcal I_{SU(N)}(\xi)=0
$$

on either fixed real interval. This is a statement about grand-canonical evaluation; it does not bound the local absolute signed coefficients. A complex microcanonical saddle can remain relevant even when its limiting real-axis evaluation is dominated by the confined configuration.

## Full small-charge boundary contribution

Now set $\xi=-e^{-\beta}$ with real $\beta>0$. In the independent index variables this means $x_i=e^{-2\beta}$ and $p=q=-e^{-3\beta}$. The preceding real-axis result applies: the exact grand-canonical integral is confined at order $N^2$. Here $E$ is an action cost, and a formal contribution from a trial background would have free energy $F=-E$, not $+E$.

Holden's real-charge condition is imposed on complex-fugacity saddle branches. The truncated small-black-hole branches approach $\xi=-1$ from either side of the negative axis; they are not identified with the real-$\beta$ trial backgrounds below. The following estimates use the real limiting ray to test the information content of the leading-density approximation. They do not determine the physical complex branch or transfer a probe sign to it.

For $t=m\beta$, define

$$
b_{\rm e}(t)=\frac{2\sinh^3t}{\sinh^2(3t/2)},
\qquad
b_{\rm o}(t)=\frac{2\sinh^3t}{\cosh^2(3t/2)}.
$$

These are the exact even and odd Fourier coefficients $b_m$. They increase from zero to one, with

$$
b_{\rm e}(t)=\frac89t+O(t^3),
\qquad b_{\rm o}(t)=2t^3+O(t^5).
$$

Consider the triangular trial density

$$
T(\theta)=\frac{\pi-|\theta|}{\pi^2},\quad -\pi\le\theta\le\pi,
\qquad
T_m=\begin{cases}4/(\pi^2m^2),&m\text{ odd},\\0,&m\text{ even}.\end{cases}
$$

Direct substitution into the untruncated kernel gives

$$
E_\beta[T]=\frac{16}{\pi^4}\sum_{m\text{ odd}}
\frac{b_{\rm o}(m\beta)}{m^5}
=\frac4{\pi^2}\beta^3+O(\beta^4).
$$

For example, split the sum at $m=\beta^{-1}$. The Taylor error in the first part is $O(\beta^5)$ per term, and the bounded tail is $O(\beta^4)$, proving this estimate without exchanging a nonuniform Taylor series with an infinite sum.

The probe potential depends on a less suppressed sum. Put

$$
h(t)=\frac{b_{\rm o}(t)}{t^3},\qquad h(0)=2,
\qquad I=\int_0^\infty h(t)dt.
$$

The midpoint Riemann sum yields

$$
V_T(\pi)
=-\frac8{\pi^2}\sum_{m\text{ odd}}\frac{b_{\rm o}(m\beta)}{m^3}
=-\frac{4I}{\pi^2}\beta^2+O(\beta^3).
$$

Here $I=1.748422910958673\ldots$, so the leading coefficient is approximately $-0.7086091154$. The probe contrast $\mathcal A_T(\pi)=V_T(\pi)-2E_\beta[T]$ has the same negative leading term. This is a trial-density contrast, not an instanton action of an established saddle.

The boundary layer can be displayed exactly. Extend $h$ evenly, and define $\widehat h(k)=\int_{\mathbb R}h(t)e^{ikt}dt$. Poisson summation gives

$$
V_T(\theta)=\frac{2\beta^2}{\pi^2}
\sum_{k\in\mathbb Z}(-1)^k
\widehat h\!\left(\frac{\theta+\pi k}{\beta}\right).
$$

The nearest poles of $h$ are at imaginary distance $\pi/3$. Its integrability on every smaller horizontal strip gives exponential decay of $\widehat h$. Thus the potential has width-$O(\beta)$ contributions near $0$ and $\pi$, of height $O(\beta^2)$, while it is exponentially small at fixed angles away from them. These contributions are produced by modes $m\asymp\beta^{-1}$.

This matters for the literal truncation of the matter coefficients $f_m$, with the Haar term left intact. For a cutoff $L\to\infty$ satisfying $L\beta\to0$, the errors on the same triangular trial density obey

$$
E_{\beta,L}[T]-E_\beta[T]
\sim\frac{2}{\pi^4L^4},
\qquad
V_{\beta,L,T}(\pi)-V_{\beta,T}(\pi)
\sim-\frac{2}{\pi^2L^2}.
$$

They follow directly from the positive omitted odd-mode sums, since $f_m\to1$ uniformly on the scale $m\asymp L$. For instance $L\asymp\beta^{-7/8}$ gives an action error $o(\beta^3)$ but a probe error larger than $\beta^2$. Hence leading action agreement can coexist with failure to resolve the leading probe potential, even before allowing the saddle itself to move.

## Sign reversal with the same leading action

The insufficiency is stronger than an uncontrolled error bar. Let $\sigma_\beta$ be the normalized uniform density on the periodic arc $|\theta-\pi|\le\beta$, and put

$$
\mu_\beta=(1-c\beta^2)T+c\beta^2\sigma_\beta,
\qquad c>0\text{ fixed}.
$$

For sufficiently small $\beta$, these are positive, normalized, inversion-symmetric densities. They satisfy

$$
\|\mu_\beta-T\|_\infty=O_c(\beta),
\qquad (\mu_\beta)_m-T_m=O_c(\beta^2)
\quad\text{for every fixed }m.
$$

Their actions still agree at leading order:

$$
E_\beta[\mu_\beta]=\frac4{\pi^2}\beta^3+O_c(\beta^4).
$$

Indeed $\int V_T\,d\sigma_\beta=O(\beta^2)$, and

$$
E_\beta[\sigma_\beta]\longrightarrow
\frac12\int_0^\infty
[b_{\rm e}(t)+b_{\rm o}(t)]\frac{\sin^2t}{t^3}dt<\infty.
$$

The exact arc probe, however, has the positive limit

$$
V_{\sigma_\beta}(\pi)\longrightarrow
C_\sigma:=\int_0^\infty
[b_{\rm e}(t)+b_{\rm o}(t)]\frac{\sin t}{t^2}dt.
$$

A simple lower bound avoids relying on numerical quadrature. On $0<t\le1$, use
$b_{\rm e}(t)\ge2t/\sinh^2(3/2)$ and $\sin t/t\ge\sin1$.
On $1\le t\le\pi/2$, both $b$ functions increase and $\sin t\ge\sin1$. Discard the remaining positive integral up to $\pi$, and bound the absolute tail by $2/\pi$. The result is

$$
C_\sigma\ge
\frac{2\sin1}{\sinh^2(3/2)}
+[b_{\rm e}(1)+b_{\rm o}(1)]\sin1
\left(1-\frac2\pi\right)-\frac2\pi
>0.13287.
$$

Also $b_{\rm o}(t)\le\min(2t^3,1)$, so $I\le5/2$. For the first inequality, use $\sinh t\le t\cosh t$ and the convexity implication $\cosh^3t\le\cosh^2(3t/2)$.

It follows that

$$
\mathcal A_{\mu_\beta}(\pi)
=\beta^2\left[-\frac{4I}{\pi^2}+cC_\sigma\right]+o(\beta^2).
$$

Taking $c=8$ makes the bracket strictly positive, with the displayed bounds giving a margin larger than $0.0497$. The original triangle has a strictly negative bracket. Therefore even uniform $O(\beta)$ density accuracy, $O(\beta^2)$ accuracy of every fixed moment, and the correct leading action leave the probe sign undetermined.

Neither density has been asserted to solve the exact saddle equation. This construction is an obstruction to extracting an instanton sign from those approximations, not a competing-saddle construction or an entropy counterexample.

## Untruncated boundary-layer problem

The full interaction has useful scaled kernels for resolving the missing data. For points separated by $\beta s$ near the same endpoint, and by $\pi+\beta s$ near opposite endpoints, the continuum Fourier sums lead respectively to

$$
K_{\rm same}(s)-K_{\rm same}(s_0)
=\int_0^\infty
[b_{\rm e}(t)+b_{\rm o}(t)]
\frac{\cos(st)-\cos(s_0t)}t\,dt,
$$

$$
K_{\rm opposite}(s)
=\int_0^\infty
[b_{\rm e}(t)-b_{\rm o}(t)]\frac{\cos(st)}t\,dt.
$$

The first formula uses a common logarithmic regularization and nonzero separations. The second is absolutely convergent, since

$$
b_{\rm e}(t)-b_{\rm o}(t)
=\frac{8\sinh^3t}{\sinh^2(3t)}
$$

decays exponentially at infinity and is $O(t)$ at zero. These formulas follow by treating even and odd modes as separate Riemann sums. They retain all modes with $m\beta=O(1)$.

Density corrections of height $O(\beta)$ and width $O(\beta)$ interact through these kernels at the same $O(\beta^2)$ scale as the probe potential. The remaining problem is to determine those corrections and the complex endpoint displacement from the full stationary equation, with admissible occupied contours. Taking more fixed Fourier modes without resolving this scale does not solve that problem.

## Relation to the four-charge target

The one-variable specialization measures the grading

$$
k=2(a_1+a_2+a_3)+3a_4,
\qquad
[\xi^k]\mathcal I_N(\xi^2,\xi^2,\xi^2,\xi^3)
=\sum_{j(a)=k}c_N(a).
$$

This is a signed sum over three additional charge directions. An asymptotic for it alone does not determine the prescribed four-dimensional local envelope.

For a full saddle branch that respects the three scalar permutations and $p\leftrightarrow q$, symmetry of the independent fugacity derivatives gives $\alpha_1=\alpha_2=\alpha_3$ and $\alpha_4=0$. If $\kappa=k/N^2$ is its real one-variable saddle charge, the associated four-charge point is

$$
\alpha=(\kappa/6,\kappa/6,\kappa/6,0).
$$

The formal small-charge free energy $F=-4\beta^3/\pi^2$ gives $\kappa=12\beta^2/\pi^2$ and entropy $\pi\kappa^{3/2}/(3\sqrt3)$. This agrees with the leading geometric comparison proved in [small-charge.md](small-charge.md). That agreement does not exclude a correction of order $\kappa^2$: for example, a genuine negative probe action of order $\beta^2$ with a finite quadratic filling cost could favour a filling fraction of order $\beta^2$ and change the action at order $\beta^4$. At a fixed small positive $\kappa$, such a difference would still multiply $N^2$. This is a conditional scaling mechanism, not a demonstrated phase.

To turn an instanton result into a counterexample, one must still construct the full saddle and its filling deformation, establish participation in the original contour, solve the independent four-potential coefficient saddle, and control cancellation and competing contributions in a fixed local window along the rank sequence. The comparison must be with the fixed dressed variational entropy, not just the ordinary black-hole branch. No such microcanonical conclusion follows from the present probe calculations.

## Computation record

[instanton_kernel.py](instanton_kernel.py) evaluates the integral $I$, the explicit analytic lower bound for $C_\sigma$, and finite full-kernel triangle sums with elementary omitted-tail bounds. Its output is retained in [instanton_kernel_result.json](instanton_kernel_result.json). The sign-reversal proof uses the analytic inequalities above; the quoted quadrature value of $I$ is illustrative. The script was executed with `uv run --with mpmath python work/instanton_kernel.py` from the research unit directory.
