# Commensurate Ruijsenaars algebra and the homogeneous gauge obstruction

Date: 2026-10-23. At the physical equal-angular specialization, the elliptic Ruijsenaars shift equals the elliptic nome. Its individual covariant shifts then commute, and every usual higher Hamiltonian has an explicit expression over a central algebra of elliptic functions. This is an exact algebraic simplification of the full-source integrable representation. A nonconstant central factor nevertheless rules out a homogeneous multiplicative gauge to independent constant-coefficient shifts. The calculation supplies no signed trace estimate or coefficient-window asymptotic. These deductions await separate review.

## Full source and parameter

Keep

$$
p=e^{-\beta-i\gamma},\qquad
\beta=\frac\pi{\sqrt{15}},\qquad
\gamma=\frac\pi5,\qquad
t=e^{-\delta+2i\gamma},\qquad
v=e^{-\beta+\delta/2+3i\gamma},\qquad tv^2=p^2,
$$

including the actual regulator $\delta=\beta/N^2$. Write $\theta(z)=\theta(z;p)$. The complete index is the diagonal integral of the elliptic Cauchy kernel

$$
K_v(\mathbf y,\mathbf x)
=\prod_{i,j=1}^N\frac{\Gamma_e(vy_j/x_i;p,p)}{\Gamma_e(tvy_j/x_i;p,p)}
$$

against

$$
\omega_t(\mathbf x)
=\prod_{i\ne j}\frac{\Gamma_e(tx_i/x_j;p,p)}{\Gamma_e(x_i/x_j;p,p)}.
$$

The reflection identity retains the two equal chiral flavors exactly. The normalization and original-torus trace-class statement are already established in [the full-source elliptic trace](finite-beta-elliptic-trace-complement.md). None is modified here.

The commuting elliptic Ruijsenaars operators and their kernel identity are given in [Rains–Rosengren, equations (3.1)–(3.5)](https://arxiv.org/html/2503.18057v1#S3). The normalized convention below includes the usual factor $t^{\binom{k}{2}}$ of [Ren–Huang, equation (6)](https://arxiv.org/html/2604.00924v2#S2). The theta quasi-periodicity used in the derivation follows directly from its product definition.

## Individual commuting shift

Let $T_i$ replace $x_i$ by $px_i$, and put

$$
a(z)=\frac{\theta(tz)}{\theta(z)},\qquad
A_i(\mathbf x)=\prod_{j\ne i}a(x_i/x_j),\qquad
X_i=A_iT_i.
\tag{1}
$$

Since $\theta(pz)=-z^{-1}\theta(z)$,

$$
a(pz)=t^{-1}a(z),\qquad a(z/p)=t a(z).
\tag{2}
$$

Consequently

$$
T_jA_i=tA_i\quad(i\ne j),\qquad
T_iA_i=t^{-(N-1)}A_i.
\tag{3}
$$

In particular,

$$
\boxed{X_iX_j=X_jX_i\qquad(i\ne j).}
\tag{4}
$$

This is special to the commensurate specialization $q=p$. It does not hold for the separate summands of a generic elliptic Ruijsenaars operator.

Define the even elliptic pair function

$$
B(z)=a(z)a(z^{-1})
=\frac{\theta(tz)\theta(t/z)}{\theta(z)\theta(z^{-1})},\qquad
B_{ij}=B(x_i/x_j).
\tag{5}
$$

Equation (2) proves $B(pz)=B(z)$. Thus every $B_{ij}$ commutes with every $T_k$ and every $X_k$ as an element of the meromorphic difference algebra. This uses the multiplicative elliptic curve $\mathbb C^*/p^{\mathbb Z}$; it does not impose an extra periodicity condition on the physical source.

## Higher Hamiltonian over the elliptic center

Use

$$
\mathcal D^{(k)}
=t^{\binom{k}{2}}
\sum_{|I|=k}
\prod_{i\in I,\ j\notin I}a(x_i/x_j)
\prod_{i\in I}T_i.
\tag{6}
$$

For any subset $I$, repeated use of (3) gives

$$
\prod_{i\in I}X_i
=t^{\binom{k}{2}}
\left(\prod_{i\in I}A_i\right)
\prod_{i\in I}T_i.
$$

The internal pair factors in $\prod_{i\in I}A_i$ are precisely $\prod_{i<j\in I}B_{ij}$. Hence

$$
\boxed{
\mathcal D^{(k)}
=\sum_{|I|=k}
\left(\prod_{i<j\in I}B_{ij}^{-1}\right)
\prod_{i\in I}X_i.
}
\tag{7}
$$

All coefficients in (7) belong to the elliptic center and the $X_i$ commute. Commutativity of the whole Hamiltonian family is therefore elementary in this specialized algebra. At $k=N$, equation (7) agrees with

$$
\mathcal D^{(N)}=t^{\binom N2}T_1\cdots T_N.
$$

The same calculation also gives, for every positive integer $r$,

$$
X_i^r=t^{-(N-1)\binom r2}A_i^rT_i^r.
\tag{8}
$$

At exact fifth-root flavor, $t^5=1$, the scalar prefactor in $X_i^5$ is one. This does not make $X_i^5$ a scalar: its factor $A_i^5$ remains nonconstant. At the physical regulator, the prefactor is retained exactly by (8).

## Why this does not supply a free-particle gauge

A tempting next step would be a nonzero homogeneous meromorphic multiplier $G$ such that

$$
G^{-1}X_iG=\lambda_iT_i,
\qquad \lambda_i\in\mathbb C^*,
\tag{9}
$$

with all $\lambda_i$ independent of $\mathbf x$. This is impossible for $N\ge2$ at the physical parameters.

Suppose $G(c\mathbf x)=c^dG(\mathbf x)$ on a chosen local cover. Multiplying all equations (9), using (3), and acting on the constant function gives

$$
\prod_i\lambda_i
=t^{\binom N2}p^d\prod_{i<j}B_{ij}.
\tag{10}
$$

The left side is constant. The right side is not. Indeed $\theta(t)\ne0$ at the physical parameters, while $\theta(z)\theta(z^{-1})$ has a double zero at $z=1$. Thus $B(z)$ has a double pole at $z=1$. Keeping all other ratios generic, $\prod_{i<j}B_{ij}$ has a genuine pole as $x_1/x_2\to1$. No cancellation removes it. This contradicts (10).

The nonvanishing condition $\theta(t)\ne0$ follows without numerical approximation. Theta zeros occur at $t=p^m$ with $m\in\mathbb Z$. For $0<\delta\le\beta/4$, equality of moduli would require $m=\delta/\beta\in(0,1/4]$, impossible. At $\delta=0$, equality of moduli forces $m=0$, whereas $t=e^{2\pi i/5}\ne1$.

Equation (10) rules out the specified homogeneous scalar gauge. It does not rule out a nonhomogeneous gauge on a larger covering space, an integral spectral transform, a matrix gauge, or a regrouping with residues. Such constructions would have to retain the fixed homogeneous degree or determinant-one constraint explicitly.

## Precise spectral gap

The central elliptic variables in (7) are not numbers on the physical contour. Replacing them by values at a selected Bethe configuration would discard part of the source. Likewise, the elementary commutativity (4) does not prove that the full Cauchy operator is diagonal in a bounded basis of simultaneous $X_i$ eigenfunctions.

There is an independent convergence issue in the literature. Rains–Rosengren establish the elliptic-Macdonald kernel decomposition coefficientwise in the elliptic nome; immediately after their Corollary 4.5 they state that analytic convergence of its full generalized-partition sum has not been investigated. Ren–Huang use this formal expansion for index computations. Thus a termwise spectral pressure argument at the fixed physical $p$ requires an additional convergence and rank-uniform summability result even before its signed asymptotics are considered. This observation does not invalidate the exact smooth-kernel trace on the original torus.

The genuinely new algebraic input is (7), which exposes the residual elliptic center when the angular nomes agree. It may help formulate a direct-integral or matrix-valued spectral representation. At present no estimate for that representation, no cancellation of the full signed trace, and no implication for the universal coefficient-window claim follow.
