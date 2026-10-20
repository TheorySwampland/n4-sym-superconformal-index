# Hall character bound for every tail

Date: 2026-10-20. The all-mode Hall–Littlewood multiplication estimate implies the full joint coefficient bound for every character shape on the Hall boundary. The exponential cost depends only on the number of boxes below the first row, with a universal base independent of the strict parameter radii. The proof first bounds the total absolute Hall spectral weight of an induced character, then uses the Bernstein first-row formula and the representation dimension. Applying this spectral bound to the polynomial contracted powers of the Hall zero mode supplies the analytic bridge to the complete Ward ratio. This is a new derivation, dependent on the committed all-mode theorem, and remains subject to independent review.

## Statement

For a partition $\mu\vdash d$, put

$$
\mu=(d-b,\tau),
\qquad |\tau|=b,
\qquad f^\mu=\dim[\mu].
$$

There is no restriction on $b$ other than that $\mu$ is a partition. Let

$$
X_\mu(\xi;0,u)
=\operatorname{Tr}_{\Lambda_d}
\bigl(\mathsf K_\mu\mathsf R_\xi(0,u)\bigr),
\qquad
\mathsf K_\mu p_\nu=\chi^\mu(\nu)p_\nu,
$$

and use the joint Taylor coefficient norm

$$
\|F\|_{\rho,U}
=\sum_{a,n\ge0}|[\xi^a u^n]F|\,\rho^aU^n.
$$

For every $0\le\rho,U<1$,

$$
\boxed{
\|X_\mu(\xi;0,u)\|_{\rho,U}
\le
\frac{(-\rho;U)_\infty}
{(1-U)(\rho;U)_\infty}
\;p(d)f^\mu B^b,
\qquad
B=16C^2=2^{26},
\quad C=2048.
}
\tag{1}
$$

The notation is $(a;v)_r=\prod_{j=0}^{r-1}(1-av^j)$, and $p(d)$ is the partition number. The prefactor is finite at every strict pair of radii. Exact parameter exchange gives the corresponding estimate on the other Hall axis.

The input is the [all-mode Hall–Littlewood estimate](ward-hall-allmode.md): for generic $|t|=1$, with

$$
b_\lambda(t)=\prod_{r\ge1}\prod_{j=1}^{m_r(\lambda)}(1-t^j),
\qquad
\mathsf B_n=\operatorname{diag}_{\lambda\vdash n}|b_\lambda(t)|,
$$

the matrix of multiplication by $p_m$ in the $P_\lambda(X;t)$ basis satisfies

$$
\mathcal T_m
=\sqrt{|1-t^m|}\,
\mathsf B_{n+m}^{-1/2}M_{p_m}\mathsf B_n^{1/2},
\qquad
\|\mathcal T_m:\Lambda_n\longrightarrow\Lambda_{n+m}\|
\le C^m\sqrt{n+m}.
\tag{2}
$$

No new estimate at a root of unity is required below.

## Induced character identity

For a homogeneous symmetric function $F$ of degree $d$, define $\mathsf K_F$ by its Frobenius character:

$$
F=\sum_{\nu\vdash d}\chi_F(\nu)\frac{p_\nu}{z_\nu},
\qquad
\mathsf K_Fp_\nu=\chi_F(\nu)p_\nu.
$$

Fix $0\le k\le d$ and $\sigma\vdash k$. The induced character with Frobenius image $h_{d-k}s_\sigma$ obeys the exact operator identity on $\Lambda_d$

$$
\boxed{
\mathsf K_{h_{d-k}s_\sigma}
=\sum_{\nu\vdash k}
\frac{\chi^\sigma(\nu)}{z_\nu}
M_{p_\nu}p_\nu^\perp.
}
\tag{3}
$$

Here $p_m^\perp=m\partial_{p_m}$ is the ordinary Hall adjoint, and $p_\nu^\perp$ is the product of these operators. To verify (3), act on $p_\rho$. The scalar supplied by its $\nu$ term is

$$
\frac{M_{p_\nu}p_\nu^\perp p_\rho}{z_\nu p_\rho}
=\prod_{m\ge1}\binom{m_m(\rho)}{m_m(\nu)}.
$$

This selects a collection of cycles of total size $k$ on which the character $\chi^\sigma$ is evaluated. The other cycles carry the trivial character of $S_{d-k}$, which is exactly the induced-character formula.

Let $\Pi_\lambda(t)$ denote the rank-one coordinate projection onto $P_\lambda(X;t)$ in degree $d$, and define the total absolute spectral mass

$$
\mathcal M_F(t)
=\sum_{\lambda\vdash d}
\left|
\operatorname{Tr}\bigl(\Pi_\lambda(t)\mathsf K_F\bigr)
\right|.
\tag{4}
$$

The next estimate retains the small size $k$ of the nontrivial induced factor:

$$
\boxed{
\mathcal M_{h_{d-k}s_\sigma}(t)
\le
p(d-k)C^{2k}f^\sigma
\binom{d+k-1}{k}.
}
\tag{5}
$$

For $k=0$, the right side is interpreted as $p(d)$, and (5) is the identity $\mathsf K_{h_d}=I$. The case $d=k=0$ has the same interpretation.

## Hall adjunction and multiplication

For $\nu=(\nu_1,\ldots,\nu_r)\vdash k$, write

$$
A_{\lambda\kappa}^{\nu}
=[P_\lambda]p_\nu P_\kappa,
\qquad
|\lambda|=d,\quad|\kappa|=d-k.
$$

The Hall–Littlewood scalar product is bilinear and satisfies

$$
\langle P_\lambda,P_\kappa\rangle_t
=\frac{\delta_{\lambda\kappa}}{b_\lambda(t)},
\qquad
M_{p_m}^{*t}=\frac{p_m^\perp}{1-t^m}.
$$

Consequently

$$
[P_\kappa]p_\nu^\perp P_\lambda
=A_{\lambda\kappa}^{\nu}
\frac{b_\kappa(t)}{b_\lambda(t)}
\prod_{i=1}^r(1-t^{\nu_i}).
\tag{6}
$$

The absence of complex conjugation in (6) matters. After taking absolute values, the contribution of the pair $(\lambda,\kappa)$ to the diagonal of $M_{p_\nu}p_\nu^\perp$ is bounded by

$$
|A_{\lambda\kappa}^{\nu}|^2
\left|\frac{b_\kappa(t)}{b_\lambda(t)}\right|
\prod_{i=1}^r|1-t^{\nu_i}|.
$$

Define

$$
\mathcal T_\nu
=\mathcal T_{\nu_r}\cdots\mathcal T_{\nu_1}
=\left(\prod_{i=1}^r\sqrt{|1-t^{\nu_i}|}\right)
\mathsf B_d^{-1/2}M_{p_\nu}\mathsf B_{d-k}^{1/2}.
$$

Summing the preceding absolute bound gives

$$
\sum_{\lambda\vdash d}
\left|
\operatorname{Tr}
\bigl(\Pi_\lambda M_{p_\nu}p_\nu^\perp\bigr)
\right|
\le\|\mathcal T_\nu\|_{\mathrm{HS}}^2.
\tag{7}
$$

Every intermediate degree in this multiplication is at most $d$. Hence (2) implies

$$
\|\mathcal T_\nu\|_{\mathrm{HS}}^2
\le p(d-k)\|\mathcal T_\nu\|^2
\le p(d-k)C^{2k}d^{\ell(\nu)}.
\tag{8}
$$

This Hilbert–Schmidt norm belongs to the multiplication map from degree $d-k$ to degree $d$, after the Hall normalization in (2). It is not a Hilbert–Schmidt estimate for the zero mode or for the Ward ratio.

Combining (3), (7), (8), and $|\chi^\sigma(\nu)|\le f^\sigma$ yields

$$
\mathcal M_{h_{d-k}s_\sigma}(t)
\le p(d-k)C^{2k}f^\sigma
\sum_{\nu\vdash k}\frac{d^{\ell(\nu)}}{z_\nu}.
$$

The last sum is $\binom{d+k-1}{k}$, as follows by taking the coefficient of $z^k$ in

$$
\exp\left(d\sum_{m\ge1}\frac{z^m}{m}\right)
=(1-z)^{-d}.
$$

This proves (5).

## First-row extraction

The Bernstein creation formula gives

$$
s_\mu=s_{(d-b,\tau)}
=\sum_{j=0}^b(-1)^j h_{d-b+j}e_j^\perp s_\tau,
\qquad
e_j^\perp s_\tau
=\sum_{\substack{\sigma\subseteq\tau\\
\tau/\sigma\text{ vertical}\\
|\sigma|=b-j}}s_\sigma.
\tag{9}
$$

For each fixed $j$, the sum of the dimensions of the displayed $\sigma$ is at most $f^\tau$. Indeed, the full branching identity is

$$
f^\tau
=\sum_{\substack{\sigma\subseteq\tau\\|\sigma|=b-j}}
f^\sigma f^{\tau/\sigma},
$$

and every skew tableau dimension in that sum is a positive integer. Inserting (5) into (9), and using monotonicity in $k\le b$, gives

$$
\mathcal M_{s_\mu}(t)
\le
(b+1)p(d)C^{2b}f^\tau
\binom{d+b-1}{b}.
\tag{10}
$$

Two elementary comparisons convert this into the desired representation normalization. First,

$$
\frac{\binom{d+b-1}{b}}{\binom db}
=\prod_{r=0}^{b-1}\frac{d+r}{d-r}
\le\binom{2b-1}{b}
\le4^b,
\qquad d\ge b\ge1.
\tag{11}
$$

The product decreases with $d$, so evaluating it at $d=b$ proves the first inequality. Second, the hook-length formula with $n=d-b$ gives

$$
\frac{\binom db f^\tau}{f^\mu}
=\prod_{j=1}^{\tau_1}
\left(1+\frac{\tau'_j}{n-j+1}\right)
\le\prod_{j=1}^{\tau_1}2^{\tau'_j}
=2^b.
\tag{12}
$$

The denominators are positive because $n\ge\tau_1$. Thus (12) applies even when $b>d/2$. Using $b+1\le2^b$ for $b\ge1$ in (10) proves

$$
\boxed{
\mathcal M_{s_\mu}(t)
\le p(d)f^\mu(16C^2)^b
\qquad\text{at every generic }|t|=1.
}
\tag{13}
$$

When $b=0$, the character is trivial and $\mathsf K_\mu=I$, so the left side is exactly $p(d)$. This covers that case without the estimates (11) and (12).

## Polynomial contracted power

The [Hall zero mode](ward-hall-width.md) in the Bernstein realization is

$$
D_u=J\mathscr D_0J
=\sum_{r=0}^d u^r B_rh_r^\perp
\quad\text{on }\Lambda_d,
\qquad Jp_m=-p_m.
\tag{14}
$$

It has polynomial matrix entries of degree at most $d$. Define

$$
T_{\mu,j}(u)
=\operatorname{Tr}_{\Lambda_d}(\mathsf K_\mu D_u^j),
\qquad j\ge0.
\tag{15}
$$

For every fixed $j$, this is a polynomial in $u$, of degree at most $jd$.

At generic $u\ne0$, the eigenbasis of $D_u$ is obtained from the Hall–Littlewood $P_\lambda(X;u^{-1})$ basis by an invertible power-sum-diagonal transformation and a separate scalar normalization of each vector. This follows from

$$
\widetilde H_\lambda(X;0,u)
=u^{n(\lambda)}b_\lambda(u^{-1})
P_\lambda\!\left[\frac{X}{1-u^{-1}};u^{-1}\right]
$$

and the conjugation $J$. Every power-sum-diagonal transformation commutes with $\mathsf K_\mu$. Hence the trace of $\mathsf K_\mu$ against an individual eigenbasis projection is unchanged by these transformations. The eigenvalue of $D_u$ on the resulting vector indexed by $\lambda$ is $u^{\ell(\lambda)}$.

When $|u|=1$ is generic, these eigenvalues have absolute value one. Equation (13) therefore proves, uniformly in $j$,

$$
|T_{\mu,j}(u)|
\le p(d)f^\mu B^b.
\tag{16}
$$

Each $T_{\mu,j}$ is polynomial, so continuity extends (16) to the entire unit circle and the maximum principle extends it to the closed unit disc. Cauchy's coefficient estimate then gives

$$
\boxed{
\|T_{\mu,j}\|_U
:=\sum_{n\ge0}|[u^n]T_{\mu,j}|U^n
\le\frac{p(d)f^\mu B^b}{1-U},
\qquad j\ge0.
}
\tag{17}
$$

This step applies the maximum principle to the complete contracted power. It does not apply it to an individual spectral projector, whose entries may have negative powers of $u$.

## Complete Ward ratio

Write $\mathcal R_\xi=J\mathsf R_\xi(0,u)J$. The exact Hall functional calculus is

$$
\mathcal R_\xi
=\frac{(\xi;u)_\infty}{(\xi D_u;u)_\infty}
=(\xi;u)_\infty
\sum_{j\ge0}\frac{\xi^jD_u^j}{(u;u)_j}.
\tag{18}
$$

It holds first as a formal series in $\xi$ over $\mathbb Q(u)$. The contracted form is

$$
X_\mu(\xi;0,u)
=(\xi;u)_\infty
\sum_{j\ge0}\frac{\xi^jT_{\mu,j}(u)}{(u;u)_j},
\tag{19}
$$

because $J$ commutes with $\mathsf K_\mu$. At strict radii, (17) gives absolute convergence in the joint coefficient norm. The factors satisfy

$$
\|(\xi;u)_\infty\|_{\rho,U}
\le(-\rho;U)_\infty,
\qquad
\|(u;u)_j^{-1}\|_U=\frac1{(U;U)_j}.
$$

Thus

$$
\|X_\mu\|_{\rho,U}
\le
\frac{p(d)f^\mu B^b}{1-U}
(-\rho;U)_\infty
\sum_{j\ge0}\frac{\rho^j}{(U;U)_j}.
$$

The elementary $U$-binomial identity

$$
\sum_{j\ge0}\frac{\rho^j}{(U;U)_j}
=\frac1{(\rho;U)_\infty}
$$

proves (1). The absolute summation here occurs after the character contraction and after the polynomial power estimate (17).

## Scope

The bound includes every tail shape, every loss depth, and the full grand-fugacity series. Its base $B$ is independent of $d$, $b$, $\rho$, and $U$. It closes the universal-tail-base estimate on the Hall boundary.

The result does not give a bound for the operator norm of the complete Ward ratio and is compatible with the [complex operator obstruction](ward-hall-complete-complex-operator-obstruction.md). It also does not assert positivity of the character trace coefficients. The independent complex two-parameter Macdonald neighborhood, and therefore the original entropy proposition, require additional work.
