# A complete boundary row of the Hall Ward operator

At the Hall boundary $q=0$, one entire Schur row of the Ward operator has a geometric-series formula independent of the remaining Hall parameter. Its Hilbert norm and its grand-fugacity coefficient norm are uniform in the external degree. This does not give a norm bound for the full operator. A separate estimate below explains why changing to a positive Hall–Littlewood metric cannot by itself prove a subexponential full-operator bound. These derivations are new exploration and await independent review.

## Convention

On homogeneous degree $d\ge1$, use the Hall inner product for which the Schur functions are orthonormal. Retain the modified-Macdonald operator from [ward-gaussian.md](ward-gaussian.md):

$$
\mathsf R_\xi\widetilde H_\lambda[X;0,u]
=(\xi;u)_{\ell(\lambda)}\widetilde H_\lambda[X;0,u].
$$

Let $J(p_m)=-p_m$ for every $m$, let $\omega(s_\lambda)=s_{\lambda'}$, and put

$$
\widetilde{\mathsf R}_\xi=J\mathsf R_\xi J.
$$

On degree $d$, $J=(-1)^d\omega$, so $J$ is a Hall unitary involution. In the notation of [ward-baxter-finite.md](ward-baxter-finite.md), the origin specialization of this conjugated operator is $(1-\xi)(1-\xi\mathcal B_0)^{-1}$. The present result concerns every Hall parameter $u$, not only that origin.

## Exact row

For every homogeneous symmetric function $f$ of degree $d$,

$$
\boxed{\qquad
[s_{(1^d)}]\widetilde{\mathsf R}_\xi f
=(\omega f)[1-\xi].
\qquad}
\tag{1}
$$

The plethystic evaluation identity, also used in [ward-hall-coefficient.md](ward-hall-coefficient.md), is

$$
\widetilde H_\lambda[1-z;0,u]=(z;u)_{\ell(\lambda)}.
\tag{2}
$$

At $z=0$, it says that the coefficient of $s_{(d)}$ in every $\widetilde H_\lambda$ is one. Hence the coefficient of $s_{(1^d)}$ in $J\widetilde H_\lambda$ is $(-1)^d$. The left side of (1), evaluated on $f=J\widetilde H_\lambda$, is therefore $(-1)^d(\xi;u)_{\ell(\lambda)}$. Its right side has the same value because $\omega J=(-1)^dI$ on degree $d$. This proves (1) at generic $u$. Polynomial regularity of the Hall operator then extends the identity to every specialization of $u$.

The hook specialization is

$$
s_{(a,1^b)}[1-\xi]=(1-\xi)(-\xi)^b,
$$

and every nonempty nonhook Schur function vanishes at this alphabet. Taking the ordinary Hermitian adjoint in (1) gives the complete row vector

$$
\boxed{\qquad
\widetilde{\mathsf R}_\xi^*s_{(1^d)}
=(1-\overline\xi)
\sum_{k=0}^{d-1}(-\overline\xi)^k
s_{(k+1,1^{d-k-1})}.
\qquad}
\tag{3}
$$

In the original realization this is equivalently

$$
\mathsf R_\xi^*s_{(d)}
=(1-\overline\xi)
\sum_{k=0}^{d-1}(-\overline\xi)^k
s_{(d-k,1^k)}.
\tag{4}
$$

For $|\xi|<1$, orthogonality gives the exact norm

$$
\left\|\widetilde{\mathsf R}_\xi^*s_{(1^d)}\right\|^2
=|1-\xi|^2\frac{1-|\xi|^{2d}}{1-|\xi|^2}.
\tag{5}
$$

Thus, uniformly in $d\ge1$, in $u$, and in $|\xi|\le\rho<1$,

$$
\left\|\widetilde{\mathsf R}_\xi^*s_{(1^d)}\right\|
\le\frac{1+\rho}{\sqrt{1-\rho^2}}.
\tag{6}
$$

There is also a direct coefficient bound. If $L_d(\xi)$ denotes the linear functional on the left of (1), then

$$
\sum_{j\ge0}\rho^j\|[\xi^j]L_d\|
=1+\sqrt2\sum_{j=1}^{d-1}\rho^j+\rho^d
\le1+\frac{\sqrt2\rho}{1-\rho}.
\tag{7}
$$

The empty sum convention covers $d=1$. There is no $u$ dependence in this row, so adding an absolute Taylor coefficient norm in $u$ costs nothing.

## A large spectral projector

For $0<|u|<1$, let $D_u$ be the conjugated Hall zero mode with eigenvalue $u^k$ on the spectral subspace labeled by $\ell(\lambda)=k$. Equivalently,

$$
\widetilde{\mathsf R}_\xi
=\sum_{k=1}^d(\xi;u)_k\Pi_k,
$$

where $\Pi_k$ is its spectral projector. The subspace for $k=1$ is the one-dimensional span of $e_d=s_{(1^d)}$. Since the displayed identity is a polynomial in $\xi$, it may be evaluated at $\xi=u^{-1}$ even though this lies outside the radius used in the norm estimate. All terms with $k\ge2$ vanish. Applying (3) to $h_d=s_{(d)}$ therefore gives

$$
\boxed{\qquad
\Pi_1h_d=(-u^{-1})^{d-1}e_d,
\qquad \|\Pi_1\|\ge |u|^{1-d}.
\qquad}
\tag{8}
$$

Thus separate spectral projectors already have exponential norm. This does not give an exponential lower bound for the complete Ward operator: the bounded row (3) cancels these large contributions exactly.

The same row exhibits the delay that makes such cancellation possible. From the Hall Baxter identity

$$
\widetilde{\mathsf R}_\xi
=(\xi;u)_\infty\sum_{n\ge0}
\frac{\xi^nD_u^n}{(u;u)_n},
$$

and the ordinary $u$-binomial series, one obtains

$$
[e_d]D_u^nh_d=
\begin{cases}
0,&n<d-1,\\[1mm]
(-1)^{d-1}u^{n-d+1}\dfrac{(u;u)_n}{(u;u)_{n-d+1}},&n\ge d-1.
\end{cases}
\tag{9}
$$

This matrix element is uniformly bounded in $d,n$ for fixed $|u|<1$, despite the exponentially large projector in (8). Neither statement settles the norm of the full power or the full Ward operator.

## Limitation of a metric comparison

A positive Hall–Littlewood change of basis has an exponentially large inverse norm on degree $d$, even at a fixed strict real parameter $0<U<1$. This is a limitation of that comparison method, not a lower bound for the complete Ward operator.

Use the stable positive Hall–Littlewood norm

$$
\|p_\nu\|_U^2
=z_\nu\prod_{m\in\nu}(1-U^m)^{-1}.
$$

The Hall unit vector $v_d=p_1^d/\sqrt{d!}$ satisfies

$$
\|v_d\|_U=(1-U)^{-d/2}.
\tag{10}
$$

Consequently, if $A_{U,d}$ maps an orthonormal coordinate basis to a Hall–Littlewood orthonormal basis, with its output measured in the Hall norm, then

$$
\boxed{\qquad
\|A_{U,d}^{-1}\|\ge(1-U)^{-d/2}.
\qquad}
\tag{11}
$$

The same exponential obstruction survives removal of the normalization. Indeed,

$$
\|P_\lambda(U)\|_U^2=b_\lambda(U)^{-1},
\qquad
b_\lambda(U)=\prod_{r\ge1}(U;U)_{m_r(\lambda)}.
$$

There are at most $\sqrt{2d}$ distinct positive parts of a partition of $d$. With $C_U=(U;U)_\infty^{-1}$,

$$
b_\lambda(U)^{-1}\le C_U^{\sqrt{2d}}.
$$

Writing $T_{U,d}$ for the transition whose columns are the unnormalized $P_\lambda(U)$, orthogonality and (10) imply

$$
\|T_{U,d}^{-1}\|
\ge (1-U)^{-d/2}C_U^{-\sqrt{2d}/2}.
\tag{12}
$$

Thus a bound obtained by separately estimating a positive Hall–Littlewood transition and its inverse already loses an exponential factor in $d$. Equation (12) concerns the favorable positive-parameter comparison; it does not identify that basis with the inverse-parameter spectral basis of the Ward operator.

## Remaining scope

Equations (3)–(7) control one complete boundary row, including all grand-fugacity coefficients. They supply neither a bound for the other Schur rows nor a bound for a contracted character trace over all rows. A subexponential estimate for the full Hall operator at fixed $|\xi|,|u|<1$ remains open here. Such an estimate must retain cancellation in the complete functional calculus or obtain a compatible estimate for multiple evaluation insertions.
