# Quantitative widening of a massless thermal collar

At fixed inner cube and temperature, the Dirichlet reference can be moved to infinity while retaining one fixed Rényi order above one. The relative local purity-gap factorization has a uniform small norm, and the [Gaussian continuity estimate](gaussian-collar-continuity.md) converts it into a quantitative full-algebra Rényi convergence theorem.

This strengthens the fixed-collar theorem in [massless-cube-purity.md](massless-cube-purity.md). The constants below are tracked uniformly in the outer side length; this is not an appeal to pointwise covariance convergence. The result remains a free massless scalar theorem, subject to separate mathematical review.

## Statement

Fix $R,\beta>0$. Let $\rho_I$ be the massless thermal state on $\mathbb R^3$ restricted to $I=(-R,R)^3$, and let $\sigma_{I,L}$ be the local restriction of the normalized thermal Dirichlet state on $J_L=(-L,L)^3$. Write

\[
B_L=I+\mathcal R_L,
\qquad G_L=I-d_L^2,
\]

in the local reference covariance metric of $\sigma_{I,L}$. For every sufficiently small fixed $\theta>0$, there are $L_1,C<\infty$, independent of $L\geq L_1$, such that

\[
\boxed{
\mathcal R_L=G_L^{\theta/2}S_{\theta,L}G_L^{\theta/2},
\qquad
\|S_{\theta,L}\|_1\leq C L^{-(1-\theta)}.
}
\tag{1}
\]

For example, every

\[
0<\theta<\frac1{2(1+\sqrt2)}
\tag{2}
\]

is sufficient after increasing $L_1$, which may depend on $R,\beta,\theta$. This is a conservative range, not an optimal threshold.

Fix any $q=1+\epsilon$ with

\[
0<\epsilon<\frac{\theta}{2-\theta}.
\tag{3}
\]

For all sufficiently large $L$, the same order has a uniform domain margin and

\[
\boxed{
\widetilde D_q(\rho_I\Vert\sigma_{I,L})
\leq C_{R,\beta,\theta,q}L^{-q(1-\theta)}
\longrightarrow0.
}
\tag{4}
\]

For $M$ independent identical species the right side is multiplied by $M$ and the fixed order is unchanged. The one-species estimate can be summed directly; a superlinear power of the total species trace norm is unnecessary.

The algebraic part comes from the zero Matsubara boundary correction. The [separate asymptotic calculation](massless-cube-asymptotic.md) identifies its leading unweighted term as a positive constant times $L^{-1}|1\rangle\langle1|/\beta$. Nonzero Matsubara terms, including the entire momentum correction, are exponentially small. Equation (4) is a sufficient norm estimate and is not claimed to be the sharp divergence asymptotic.

## Uniform local normalization

Choose a fixed intermediate radius $s>R$ and a fixed outer size $L_*>2s$. A smooth cutoff supported in $(-s,s)^3$ and equal to one on $I$ is used for all $L\geq L_*$. Domain monotonicity of each positive Dirichlet resolvent and the Matsubara expansion imply

\[
X_{A,L}\geq X_{A,L_*}.
\tag{5}
\]

Thus inverse-position normalization of a fixed local profile is bounded by that for the fixed cube $L_*$. In particular,

\[
\|X_{A,L}^{-1/2}F|_I\|
\leq C\|F\|_{H^1((-s,s)^3)},
\tag{6}
\]

with $C$ independent of $L$. The reference momentum covariance satisfies $P_{A,L}\geq\beta^{-1}I$ for every $L$, so its inverse normalization is also uniform.

Use the boundary profiles and wall index $j$ of [massless-cube-resolvent.md](massless-cube-resolvent.md). Separate the transverse normalization factor

\[
a_j(L)=L^{-(j-1)/2}.
\tag{7}
\]

For the normalized even and odd profiles

\[
F_e=\Psi\cosh(\kappa x_j),
\qquad
F_o=\Psi\frac{\sinh(\kappa x_j)}\kappa,
\]

the fixed real cube gives, for either normalized quadrature vector,

\[
\|v_{F_v,L}^{\chi}\|
\leq C a_j(L)(1+\kappa)e^{s\kappa}
\leq C_D a_j(L)e^{D\kappa},
\quad \chi\in\{\phi,\pi\},\quad v\in\{e,o\},
\tag{8}
\]

where $D>s$ is any fixed radius. Constants in this section depend on fixed $R,s,D,L_*,\beta$, not on frequency or $L$.

## The global source retains its size factor

Take a fixed analytic-radius fraction $\rho=1/2$ and put

\[
r_a=\sin(\pi\rho/2)=2^{-1/2},
\quad r_s(L)=\sin\frac{\pi s}{2L},
\quad a(L)=\log\frac{r_a}{r_s(L)}\sim\log L,
\]

\[
A_L=(1+\sqrt2)\rho L=:a_cL,
\qquad a_c=\frac{1+\sqrt2}{2}.
\tag{9}
\]

The tensor Taylor construction in [massless-cube-purity.md](massless-cube-purity.md) now uses the fixed inner approximation cube $(-s,s)^3$ and complex coordinate disks corresponding to radius $\rho L$. Let $r_e=0$ and $r_o=1$. The analytic bound is

\[
\sup|\mathcal F_v|\leq C a_j(L)L^{r_v}e^{A_L\kappa}.
\tag{10}
\]

The extra factor $L$ for the normalized odd profile is necessary: $|\sinh(\kappa z)/\kappa|\leq|z|e^{\kappa|z|}$ and $|z|\leq\rho L$. Its ordinary local norm in (8), in contrast, has no such factor.

The degree-$N$ finite Dirichlet approximant consequently satisfies

\[
\|v_{F_v,L}^{\chi}-v_{N,L}^{\chi}\|
\leq C a_j(L)L^{r_v}e^{A_L\kappa}(N+1)e^{-a(L)N}.
\tag{11}
\]

The derivative estimate is uniform: the apparent factor $r_s(L)^{-1}$ from differentiating the Taylor tail is multiplied by $du/dx=O(L^{-1})$, and their product remains bounded on the fixed cube. The global $L^2$ norm obeys

\[
\|F_{v,N}\|_{L^2(J_L)}
\leq C a_j(L)L^{3/2+r_v}e^{A_L\kappa}r_a^{-3N},
\quad
\Omega_N\leq\frac{\sqrt3\pi(N+1)}{2L}.
\tag{12}
\]

The shrinking Dirichlet gap must not be bounded by a fixed inverse in the thermofield source norm. Instead use the exact elementary inequalities

\[
\sqrt{h\sinh(\beta h)}\leq\sqrt\beta\,h e^{\beta h/2},
\qquad
\sqrt{h^{-1}\sinh(\beta h)}\leq\sqrt\beta\,e^{\beta h/2}.
\tag{13}
\]

They follow from $\sinh t\leq te^t$ and hold down to $h=0$ by continuity. Combining (12)–(13) with the exact top-only purification source gives

\[
\begin{aligned}
\|G_{\phi,L}^{-1/2}v_{N,L}^{\phi}\|
&\leq C a_j(L)L^{1/2+r_v}e^{A_L\kappa}(N+1)e^{b_*N},\\
\|G_{\pi,L}^{-1/2}v_{N,L}^{\pi}\|
&\leq C a_j(L)L^{3/2+r_v}e^{A_L\kappa}(N+1)e^{b_*N},
\end{aligned}
\tag{14}
\]

where one fixed permissible value is

\[
b_*=3\log(1/r_a)+\frac{\beta\sqrt3\pi}{4L_*}.
\]

The polynomial and size factors in (14) are the reason a fixed-collar bound cannot simply be declared uniform in $L$.

## Frequency- and size-adapted starting degree

Put $a_0(L)=a(L)/2$ and $b_1=b_*+1$. After increasing $L_*$ if necessary, (11) is bounded with the decay rate $a_0(L)$ and (14) with the growth rate $b_1$, using constants uniform for $L\geq L_*$. Let $\ell=L/L_*$ and choose

\[
N_{\kappa,v}(L)=
\left\lceil
\frac{(A_L-D)\kappa+r_v\log\ell}{a_0(L)}
\right\rceil.
\tag{15}
\]

Take $L$ large enough that $A_L>D$. Equation (11) at this degree has ordinary error at most $C a_j(L)e^{D\kappa}$. Hence the starting approximant obeys the same ordinary bound by (8).

Its source cost has exponential frequency scale

\[
E_L=A_L+\frac{b_1(A_L-D)}{a_0(L)}.
\tag{16}
\]

The extra size factor generated by the logarithm in (15) is

\[
\exp\left(\frac{b_1r_v\log\ell}{a_0(L)}\right),
\]

which is bounded uniformly in $L$ because $a_0(L)\sim(\log L)/2$. It therefore adds no power of $L$ to (14).

Apply spectral interpolation to the starting vector and to its subsequent telescoping differences. For fixed $\theta$ satisfying (2), sufficiently large $L$ has

\[
\theta<\frac{a_0(L)}{a_0(L)+b_1},
\qquad
\Lambda_L=D+\theta(E_L-D)\leq L/2.
\tag{17}
\]

Indeed, the first right side tends to one, and

\[
\frac{\Lambda_L}{L}\longrightarrow\theta a_c<1/4
\]

under (2). The telescoping geometric denominator is uniformly bounded away from zero after increasing $L_1$. Consequently,

\[
\boxed{
\begin{aligned}
\|G_{\phi,L}^{-\theta/2}v_{F_v,L}^{\phi}\|
&\leq C_\theta a_j(L)L^{\theta(1/2+r_v)}e^{\Lambda_L\kappa},\\
\|G_{\pi,L}^{-\theta/2}v_{F_v,L}^{\pi}\|
&\leq C_\theta a_j(L)L^{\theta(3/2+r_v)}e^{\Lambda_L\kappa},
\qquad \Lambda_L\leq L/2.
\end{aligned}
}
\tag{18}
\]

These are estimates in the changing reference's actual local purity gap, with constants uniform in $L$. The input to the interpolation is the ordinary fixed-region bound (8), not the much larger complex-disk norm.

## Rescaled boundary sum

Rescale the continuous transverse momentum by $t=Lk$ and set

\[
K=L\kappa=
\left[
\left(\frac{2\pi nL}{\beta}\right)^2
+\sum_{a<j}\left(\frac{\pi\ell_a}{2}\right)^2+|t|^2
\right]^{1/2}.
\tag{19}
\]

The transverse normalization and Fourier measure combine to

\[
a_j(L)^2\,d^{3-j}k=L^{-2}d^{3-j}t.
\tag{20}
\]

The coefficients become

\[
c_e(\kappa)=\frac{L}{K(e^{2K}+1)},
\qquad c_o(\kappa)=\frac{K}{L(e^{2K}-1)}.
\tag{21}
\]

Use (18) and $\nu_n^2\leq K^2/L^2$. The four weighted trace contributions have the following size factors, multiplied by uniformly summable functions of $K$:

| Quadrature and parity | Size factor | A sufficient remaining weight |
| --- | --- | --- |
| Position, even | $L^{-1+\theta}$ | $K^{-1}e^{-K}$ |
| Position, odd | $L^{-3+3\theta}$ | $(1+K)e^{-K}$ |
| Momentum, even | $L^{-3+3\theta}$ | $Ke^{-K}$ |
| Momentum, odd | $L^{-5+5\theta}$ | $K^2(1+K)e^{-K}$ |

The $\beta^{-1}$ and Fourier normalization constants are fixed and absorbed into the bound. At $n=0,j=1$, $K=|t|$ has two transverse continuous dimensions, so the only inverse-power weight is integrable. At every other infrared endpoint there is a Matsubara or transverse gap. The scaled mixed mode count is uniform for $L\geq L_1$, since its Matsubara spacing is at least $2\pi L_1/\beta$ and the other spacings are fixed. This proves a uniform upper bound on every sum in the table.

The nonzero Matsubara part is exponentially small: $K\geq2\pi|n|L/\beta$, and one can spend half the remaining exponential on this lower bound and use the other half for the uniform transverse integral. Polynomial factors do not change that conclusion. The zero-frequency term has exactly zero momentum correction; the upper momentum bounds in the table are only convenient majorants.

Since $0<\theta<1$, the last three size factors are smaller than $L^{-1+\theta}$ as $L\to\infty$. Summing the complete signed rank-one expansion proves (1). All actual finite symplectic restrictions inherit the same fractional trace budget by the contraction argument of [massless-cube-purity.md](massless-cube-purity.md).

## Fixed-order Rényi convergence

Equation (1) implies $\|S_{\theta,L}\|\to0$, and the momentum difference gives a lower covariance bound $B_L\geq bI$ with a single $b>0$ for $L\geq L_1$. Thus the domain estimate at the fixed order (3) eventually has, for example, $T_{q,F,L}\leq(1+\epsilon^2)I/2$, uniformly over actual finite restrictions.

The [Gaussian continuity theorem](gaussian-collar-continuity.md) retains the exact linear cancellation in the normalized Petz determinant and yields

\[
\widetilde D_q(\rho_I\Vert\sigma_{I,L})
\leq C\|S_{\theta,L}\|_q^q.
\tag{22}
\]

The constant is uniform once $\theta,q,b$ and a small upper bound on $\|S_{\theta,L}\|$ are fixed. Since $\|S\|_q\leq\|S\|_1$, (1) proves (4). For independent species, retain the exact direct-sum Schatten budget or sum the one-species estimate; then (22) is extensive.

The rate in (4) is deliberately nonoptimal. It proves local approximation in a fixed above-one Rényi order, which is stronger than unweighted covariance or ordinary relative-entropy convergence. The explicit leading zero-mode covariance does not by itself identify the leading Rényi asymptotic, because the local modular weight and its cancellations still matter.

## Scope

The fixed-collar theorem and this widening estimate establish a concrete finite-volume reference approximation mechanism for the massless four-dimensional free scalar. The reference's global Dirichlet spectral gap is allowed to close; its source cost is tracked rather than assumed uniform. No construction or comparison for interacting SYM follows without controlling the interacting local state and its appropriate weighted norms. The original polynomial thermal-bounce proposition remains unresolved.
