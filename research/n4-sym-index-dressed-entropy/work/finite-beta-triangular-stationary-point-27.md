# Certified finite-rank critical point near the triangular branch

Date: 2026-10-23. At each of $N=16,32,64$, the complete physical interaction at the original regulator has an exact reflection-symmetric, determinant-one critical point near the coordinates in the saved numerical data. A complex-polydisk Banach contraction certifies existence and uniqueness within the stated reflected neighborhood, including an explicit bound on the entire omitted modular tail.

This is a finite-rank existence result at three specified ranks. It does not establish an all-rank sequence, a limiting action, a full-rank Hessian theorem, or participation in the original signed gauge cycle. In particular, these critical points are not substituted for an asymptotic index evaluation.

## Exact equation

Use the full logarithmic force of [the affine pair identity](finite-beta-affine-pair-normal-form.md):

$$
\begin{aligned}
F_\delta(z)
={}&2\pi\cot(\pi z)+2\pi iz\\
&+\sum_{m\ge1}\left[
C_m(w^m-w^{-m})
+2\pi imzC_m(w^m+w^{-m})
+2\pi imV_m(w^m-w^{-m})
\right],
\qquad w=e^{2\pi iz}.
\end{aligned}
\tag{1}
$$

Here $\delta=\beta/N^2$, $\beta=\pi/\sqrt{15}$, and every modular coefficient is the original physical one. The force is odd. Neither a choice of logarithm branch nor a vector-zero seam convention changes this meromorphic finite-rank equation away from its divisors.

For even rank $N=2K$, let the additive coordinates be

$$
r=(-a_K,\ldots,-a_1,a_1,\ldots,a_K).
\tag{2}
$$

Their trace is exactly zero. The normalized force on the positive half is

$$
\boxed{
f_i(a)=\frac1N\left[
F_\delta(2a_i)+
\sum_{j\ne i}\{F_\delta(a_i-a_j)+F_\delta(a_i+a_j)\}
\right].
}
\tag{3}
$$

If all $f_i$ vanish, oddness makes every negative-half force vanish as well. Thus a zero of (3) is a critical point of the full trace-constrained physical density. Fugacity-only Cartan, Weyl, and abelian factors do not change this equation.

The exact reflected Jacobian is

$$
\begin{aligned}
J_{ii}
&=\frac1N\left[
2F_\delta'(2a_i)+
\sum_{j\ne i}\{F_\delta'(a_i-a_j)+F_\delta'(a_i+a_j)\}
\right],\\
J_{ij}
&=\frac1N\left[-F_\delta'(a_i-a_j)+F_\delta'(a_i+a_j)\right],
\qquad i\ne j.
\end{aligned}
\tag{4}
$$

The normalization is the Jacobian of the force divided by $N$, or equivalently the Hessian of $\log W/N$ in orthonormal reflected coordinates. It is not the Hessian of $\log W/N^2$ in individual particle coordinates.

## Bounded numerical construction

The [Newton program](finite_beta_triangular_stationary.py) starts once at each specified rank from the tilted symmetric triangular midpoint quantiles of [the quantile theorem](finite-beta-triangular-quantile-configuration.md). It uses the original $\delta_N$, 32 modular modes, and reflection-preserving Newton steps with a force-decreasing line search. The search is confined to $|\operatorname{Im}(r_i-r_j)|<0.65$ and stays away from vector zeros. No branch sweep or larger-rank extrapolation was performed.

The saved [data](finite_beta_triangular_stationary.json) include every coordinate and accepted iteration. The following quantities are floating-point diagnostics at those saved centers:

| Rank | Maximum normalized force | Largest positive coordinate $a_K$ | Real pair action divided by $N^2$ | $\operatorname{Re}S_{\delta_N}$ |
| --- | --- | --- | --- | --- |
| 16 | $1.51\times10^{-13}$ | $0.6979711663+0.0449147222i$ | $1.2858260399$ | $1.2135713120$ |
| 32 | $7.51\times10^{-15}$ | $0.7861367592+0.0343780851i$ | $1.2717275719$ | $1.2159418514$ |
| 64 | $1.81\times10^{-14}$ | $0.8297235520+0.0171189670i$ | $1.2553033835$ | $1.2165355913$ |

The complete trace-section Hessian has numerical smallest singular values approximately $21.62,21.66,20.75$ in the force normalization above. The largest values are approximately $145.03,293.02,609.92$. These full-Hessian numbers are diagnostics; the interval existence theorem below uses the reflected system (3).

## Infinite-source enclosure

The [certificate program](finite_beta_triangular_stationary_certificate.py) reads the saved decimal coordinates as exact centers and uses 160-bit Arb arithmetic. It retains the first 16 modular modes and bounds every remaining mode analytically. It performs no further stationary solve.

The common coefficient majorants have the form

$$
|C_m|\le K_C\frac{\rho^m}{m},\qquad
|V_m|\le K_V\frac{\rho^m}{m},
\qquad 0<\rho<1,
\tag{5}
$$

where $\rho,K_C,K_V$ are computed from the exact physical flavor exponents and their duals, using outward-rounded arithmetic. These are the geometric majorants already used by the quantile evaluator.

On the entire candidate polydisk, let $Z$ bound the modulus of every pair difference and $Y$ its imaginary part. Put

$$
t=\rho e^{2\pi Y}<1,\qquad
T_L=\frac{t^{L+1}}{1-t},\qquad
U_L=T_L\left(L+1+\frac{t}{1-t}\right).
\tag{6}
$$

Differentiating (1) gives explicit pair-tail bounds

$$
\begin{aligned}
|F_\delta-F_\delta^{[L]}|
&\le
\left[\frac{2K_C}{L+1}
+4\pi(ZK_C+K_V)\right]T_L,\\
|F_\delta'-(F_\delta^{[L]})'|
&\le8\pi K_C T_L+
8\pi^2(ZK_C+K_V)U_L.
\end{aligned}
\tag{7}
$$

The first bound also bounds each normalized force tail in (3). Twice the second bounds the reflected Jacobian tail in the maximum row-sum norm. The code adds enclosing complex rectangles to the force and every Jacobian entry before the contraction test.

For the three rank-specific polydisks, the largest force-tail bound is below $5.52\times10^{-39}$ and the largest Jacobian row-tail bound is below $1.19\times10^{-36}$. The numerical Newton residual therefore dominates the analytic truncation. All arguments stay in the common analytic source strip, and the interval sine denominators stay away from zero.

## Complex contraction certificate

Let $a^{(0)}$ be the saved center and

$$
\mathbb D_R=\{a:\max_i|a_i-a_i^{(0)}|\le R\},
\qquad R=10^{-9}.
\tag{8}
$$

Take $B$ to be the exact dyadic midpoint matrix of an Arb enclosure of the inverse center Jacobian of the truncated force. It is a fixed matrix, not a variable interval inverse inside the Newton map. The certificate encloses the actual infinite-source quantities

$$
\eta=\|Bf(a^{(0)})\|_\infty,\qquad
q=\sup_{a\in\mathbb D_R}\|I-BJ(a)\|_{\infty\to\infty}.
\tag{9}
$$

The complex rectangle used for each coordinate contains its complete disk, so the derivative enclosure covers the line segment between any two points of $\mathbb D_R$. The bounds in the [certificate data](finite_beta_triangular_stationary_certificate.json) imply:

| Rank | $\eta$ upper bound | $q$ upper bound | Distance to exact critical point |
| --- | --- | --- | --- |
| 16 | $5.186\times10^{-15}$ | $1.445\times10^{-6}$ | $5.186\times10^{-15}$ |
| 32 | $1.448\times10^{-16}$ | $5.885\times10^{-6}$ | $1.448\times10^{-16}$ |
| 64 | $2.601\times10^{-16}$ | $2.264\times10^{-5}$ | $2.601\times10^{-16}$ |

In every case,

$$
q<1,\qquad \eta+qR<R.
\tag{10}
$$

Hence the holomorphic map $a\mapsto a-Bf(a)$ is a contraction of the closed complex polydisk into itself. Banach's fixed-point theorem gives one unique reflected zero there, and its distance from the center is at most $\eta/(1-q)$, as used in the last column.

For completeness, $q<1$ at the center implies that $BJ(a^{(0)})$ is invertible; since the matrices are square, $B$ is invertible. Thus a fixed point of the preconditioned map is a zero of the actual force, rather than merely a zero after a singular projection. The resulting reflected critical point solves the entire trace-constrained system by the symmetry argument following (3). Uniqueness is asserted only within the reflected polydisk.

## Interpretation

The calculation establishes actual nearby critical points at these three ranks and original regulators. Their pair-action values are consistent with approach toward the triangular boundary value, but three ranks prove neither convergence nor a large-rank rate.

The certificate does not determine a thimble intersection number, estimate a full local integrated contribution, or control cancellation against other critical points and residues. The imaginary parts shrink toward the internal vector-zero boundary, where a uniform construction requires additional microscopic estimates. The full-rank quantile Newton problem and the physical signed connection therefore remain open.

Reproduce the existence certificate from the saved centers with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite_beta_triangular_stationary_certificate.py
~~~

The Newton diagnostic need not be rerun to reproduce this theorem.
