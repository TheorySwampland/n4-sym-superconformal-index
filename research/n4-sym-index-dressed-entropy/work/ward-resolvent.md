# Translation form of the full Ward ratio

The complete ratio operator of [ward-gaussian.md](ward-gaussian.md) is conjugate to one virtual-alphabet translation under the Garsia--Haiman--Tesler transform. This is an exact operator identity on a specified image space, and preserves the cancellation between numerator and denominator. It does not yet give the required joint Wiener estimate. A degree-two calculation also excludes a single normally ordered free-boson vertex as a representation of the ratio.

## Convention

Write

$$
M=(1-q)(1-u),\qquad M_m=(1-q^m)(1-u^m),\qquad
B_\lambda=\sum_{(i,j)\in\lambda}q^{j-1}u^{i-1}.
$$

The plethystic exponential is $\Omega[A]=\exp(\sum_{m\ge1}p_m[A]/m)$. Translation and multiplication are

$$
T_Af[X]=f[X+A],\qquad P_Af[X]=\Omega[AX]f[X].
$$

Here a difference $A=a-b$ is a virtual alphabet: $p_m[A]=a^m-b^m$, not $(a-b)^m$. Let

$$
\begin{aligned}
\Delta_a\widetilde H_\lambda
&=\prod_{c\in\lambda}(1-aq^{a'(c)}u^{l'(c)})\widetilde H_\lambda,\\
\mathsf R_\xi&=\Delta_\xi\Delta_{qu\xi}^{-1},\\
\mathsf N\widetilde H_\lambda
&=(-1)^{|\lambda|}q^{n(\lambda')}u^{n(\lambda)}\widetilde H_\lambda,\\
V&=\mathsf N P_{-1/M}T_1.
\end{aligned}
$$

All identities first hold over $\mathbb Q(q,u)$ and as formal series in $\xi$. The rational continuation of each homogeneous block is the one already established in [ward-gaussian.md](ward-gaussian.md).

## Full translation identity

The Garsia--Haiman--Tesler identity, in the convention of [Mellit, Theorem 6.1 and Remark 6.2](https://arxiv.org/pdf/1603.00193), is

$$
V\widetilde H_\lambda
=\Omega\left[\left(\frac1M-B_\lambda\right)X\right].
\tag{1}
$$

The sign in $\mathsf N$ matters. The source uses $Q=(q-1)(1-u)=-M$ and $D_\lambda=-1-QB_\lambda$, so its $D_\lambda/Q$ is precisely $1/M-B_\lambda$.

For two scalar monomials $a,b=O(\xi)$, put $A=a-b$. Translation of the coherent function in (1) gives

$$
\begin{aligned}
T_A V\widetilde H_\lambda
&=\Omega[A/M]\,\Omega[-AB_\lambda]\,V\widetilde H_\lambda,\\
\Omega[-AB_\lambda]
&=\prod_{c\in\lambda}
\frac{1-aq^{a'(c)}u^{l'(c)}}
{1-bq^{a'(c)}u^{l'(c)}}.
\end{aligned}
$$

Hence the whole-ratio intertwining is

$$
\boxed{\quad
T_{a-b}V=\Omega[(a-b)/M]\,V\Delta_a\Delta_b^{-1}.
\quad}
\tag{2}
$$

Taking $a=\xi$ and $b=qu\xi$ proves

$$
\boxed{\quad
G(\xi;q,u)\mathsf R_\xi
=V^{-1}T_{\xi(1-qu)}V,\qquad
G=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
\quad}
\tag{3}
$$

This is a representation of the full ratio, rather than of its first derivative at $\xi=0$. Formally displaying the conjugating gates gives

$$
G\mathsf R_\xi
=T_{-1}P_{1/M}\mathsf N^{-1}
T_{\xi(1-qu)}\mathsf N P_{-1/M}T_1,
\tag{4}
$$

subject to the image-space interpretation below.

### Domain

Let $\mathcal K$ be the finite linear span over $\mathbb Q(q,u)$ of

$$
K_\lambda[X]=\Omega[(1/M-B_\lambda)X].
$$

For generic $q,u$, these coherent functions are linearly independent: their $p_1(X)$ exponential rates $1/M-B_\lambda$ are distinct rational functions. Thus (1) identifies the polynomial symmetric-function space $\Lambda$ with $\mathcal K$. Moreover,

$$
T_{a-b}K_\lambda
=\Omega[(a-b)/M]\Omega[-(a-b)B_\lambda]K_\lambda
$$

preserves this image coefficientwise in $\xi$. Consequently (2), or (3) with $V^{-1}$ restricted to $\mathcal K[[\xi]]$, is rigorous without applying $T_{-1}$ to an arbitrary completed series.

This distinction matters for an estimate. Multiplication by $P_{-1/M}$ raises degree without bound, and $T_{-1}$ is not continuous on the unrestricted degree completion. Equation (4) therefore does not justify multiplying separate operator norms for those gates. The factors $1/M_m$ also become singular at the parameter boundary even though the final homogeneous ratio block has removable parameter resonances.

### Simultaneous generator form

Differentiating a coherent function gives

$$
V^{-1}\partial_{p_m}V\,\widetilde H_\lambda
=\frac1m\left(\frac1{M_m}-p_m[B_\lambda]\right)
\widetilde H_\lambda.
$$

Since these operators commute, (3) equivalently reads

$$
\log\mathsf R_\xi
=\sum_{m\ge1}\xi^m(1-(qu)^m)
\left(V^{-1}\partial_{p_m}V-\frac1{mM_m}\right).
\tag{5}
$$

Equation (5) keeps the vacuum subtraction inside each generator. Bounding the two terms separately would lose the cancellation that makes the final operator regular.

## Five-term limitation

The [Garsia--Mellit five-term relation](https://arxiv.org/pdf/1604.08655), with an auxiliary invertible monomial $v$, implies

$$
\mathsf N^{-1}T_{a-b}\mathsf N
=\Delta_v^{-1}T_{a/v}\Delta_v
T_{(b-a)/v}\Delta_v^{-1}T_{-b/v}\Delta_v.
\tag{6}
$$

This follows by multiplying the relation for $a$ by the inverse relation for $b$. It removes the framing operator $\mathsf N$ syntactically, but leaves four auxiliary evaluation operators. At $v=1$, $\Delta_v$ vanishes on every nonempty partition because the cell $(1,1)$ contributes $1-v$. Taking $v=a$ or $b$ reintroduces one of the original evaluation operators. The checked identities therefore do not turn (3) into a circuit consisting only of translations and multiplication by plethystic exponentials.

## Single-vertex obstruction

Consider a degree-preserving operator formed from one normally ordered free-boson vertex,

$$
\mathsf W
=\operatorname{CT}_{z}\left[
\exp\left(\sum_{m\ge1}A_m z^m p_m\right)
\exp\left(\sum_{m\ge1}B_m z^{-m}\partial_{p_m}\right)
\right],
\tag{7}
$$

where $A_m,B_m$ are arbitrary scalar functions of the parameters. Its vacuum diagonal is one. For the repeated first mode, the higher oscillators cannot contribute to the same power-sum monomial. Setting $c=A_1B_1$ gives

$$
[p_1^k]\mathsf Wp_1^k
=\sum_{j=0}^k\binom{k}{j}\frac{c^j}{j!}.
\tag{8}
$$

In particular, its first two diagonals must satisfy

$$
r_1=1+c,\qquad r_2=1+2c+\frac{c^2}{2}.
\tag{9}
$$

The exact regular specialization $q=u=0$ from [ward-partial-trace.md](ward-partial-trace.md) instead gives

$$
[p_1]\mathsf R_\xi p_1=1-\xi,\qquad
[p_1^2]\mathsf R_\xi p_1^2
=(1-\xi)\left(1-\frac\xi2\right).
\tag{10}
$$

The first identity forces $c=-\xi$. Equation (9) would then give $1-2\xi+\xi^2/2$, whereas (10) is $1-3\xi/2+\xi^2/2$. Thus (7) cannot represent $\mathsf R_\xi$, even if only its power-sum diagonal is requested. Any generic representation of this form whose final diagonal admits the regular specialization would obey the same inconsistent algebraic relation.

This obstruction also applies to finite products of ordinary Weyl gates that normal order to one vertex with the same auxiliary grading variable and no additional projections. It does not exclude multiple independent constant terms, an interacting auxiliary kernel, the full shuffle grand series of [ward-gaussian.md](ward-gaussian.md), or the coherent transform (3).

## Remaining estimate

The desired statement is still a bound of the form

$$
\left\|[p_\rho]\mathsf R_\xi p_\rho\right\|_{W(q,u;\,|\xi|\le r)}
\le C_r^{|\rho|},\qquad 0<r<1,
$$

uniformly at the parameter boundary in the sense required by the Ward coefficient argument. Equation (3) identifies the full cancellation-preserving transform to estimate. It supplies neither a norm for $V^{-1}$ on its coherent image nor a bound for the resulting power-sum diagonal. The degree-two obstruction shows why replacing that transform by a single Gaussian oscillator contraction cannot close this gap.
