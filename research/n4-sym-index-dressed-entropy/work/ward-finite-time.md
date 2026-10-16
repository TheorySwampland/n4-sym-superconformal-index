# Full Ward bound in a stable parameter domain

The complete Ward evaluation ratio has an exponential power-sum diagonal bound, including its joint Wiener norm, on every parameter polydisc contained in $Q^2+U^2<1$. The proof sums the full grand-rank series before estimating the ratio; it does not invert a separately bounded elementary operator. The exponent below is sharper for the required diagonal than the Hall operator estimate in [ward-elementary-norm.md](ward-elementary-norm.md). The domain does not reach the parameter limit $Q,U\uparrow1$, so the fixed-radius estimate required for the main problem remains open. These derivations await independent review.

## Statement

Use the operator and normalization from [ward-gaussian.md](ward-gaussian.md):

$$
\mathsf R_\xi\widetilde H_\lambda
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}\widetilde H_\lambda,
\qquad
G(\xi;q,u)=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
$$

For a partition $\nu=(1^{k_1}2^{k_2}\cdots)$ of $d\ge1$, put

$$
r_\nu(\xi;q,u)=[p_\nu]\mathsf R_\xi p_\nu.
$$

Choose inner and outer radii satisfying

$$
0\le Q<Q_+<1,\qquad 0\le U<U_+<1,
\qquad Q_+^2+U_+^2<1,
\qquad 0\le\rho<1.
$$

Define

$$
\delta(x,y)=
\begin{cases}
(1-x)(1-y),&x+y\le1,\\[1mm]
\dfrac{1-x^2-y^2}{2},&x+y\ge1,
\end{cases}
\qquad
H(x,y)=\prod_{m\ge1}\delta(x^m,y^m)^{-1},
$$

and

$$
J(\rho;Q,U)=(-\rho;Q)_\infty(-\rho U;U)_\infty,
\qquad
D_+=(1+Q_+)(1+U_+),\qquad\delta_+=\delta(Q_+,U_+).
$$

The product defining $H$ is finite on the stated domain. For the absolute Taylor coefficient norm in the three independent variables,

$$
\boxed{
\|r_\nu\|_{\rho,Q,U}
\le
\frac{2\sqrt d\,H(Q_+,U_+)J(\rho;Q,U)}
{(1-\rho)(1-Q/Q_+)(1-U/U_+)}
\exp\left(\frac{2D_+}{\delta_+}d\right).
}
$$

In particular this has the form $A K^d$, with

$$
K=2\exp\left(\frac{2(1+Q_+)(1+U_+)}{\delta(Q_+,U_+)}\right),
$$

because $2\sqrt d\le2^d$ for $d\ge1$. The prefactor and degree exponent are independent of the partition $\nu$ and of grand rank. The degree-zero diagonal is identically one.

## Exact Haar representation

Write

$$
M_m=(1-q^m)(1-u^m),\qquad c_m=1-M_m=q^m+u^m-(qu)^m.
$$

The exact shuffle identity gives

$$
G(\xi;q,u)\mathsf R_\xi
=\sum_{N\ge0}\xi^N\mathsf A_N.
$$

Let $z$ denote the eigenvalues of a Haar-distributed unitary matrix of size $N$, and set

$$
V_N(z)
=\exp\left(-\sum_{m\ge1}\frac{p_m(z)}m p_m\right)
\exp\left(\sum_{m\ge1}M_m\overline{p_m(z)}\,\partial_{p_m}\right).
$$

Extracting the Haar Vandermonde from the paired shuffle kernel gives the exact identity

$$
\boxed{
\mathsf A_N
=\mathbb E_{U(N)}\left[
\exp\left(\sum_{m\ge1}\frac{c_m}{m}|p_m(z)|^2\right)V_N(z)
\right].
}
$$

Indeed, the kernel divided by the Haar Vandermonde is

$$
\exp\left(\sum_{m\ge1}\frac{c_m}{m}(|p_m(z)|^2-N)\right),
$$

while its scalar prefactor is $\exp(N\sum_m c_m/m)$. Their rank-dependent scalar factors cancel before any absolute value is taken. The formula stays in the original equal-circle constant-term chamber $|q|,|u|<1$.

Diagonal extraction in each oscillator is a Laguerre polynomial:

$$
[p_\nu]V_N(z)p_\nu
=\prod_{m\ge1}
L_{k_m}\left(\frac{M_m}{m}|p_m(z)|^2\right),
\qquad
L_k(x)=\sum_{j=0}^k\binom kj\frac{(-x)^j}{j!}.
$$

## Gaussian moment envelope

Haar power-sum moments obey

$$
\mathbb E_{U(N)}|p_\lambda(z)|^2\le z_\lambda.
$$

To see this, expand $p_\lambda$ in Schur functions. Haar orthogonality retains only partitions of length at most $N$, whereas the full symmetric-group character orthogonality sum is $z_\lambda$. Expanding a nonnegative quadratic exponential therefore proves

$$
\mathbb E_{U(N)}
\exp\left(\sum_{m\ge1}\frac{\gamma_m}{m}|p_m(z)|^2\right)
\le\prod_{m\ge1}(1-\gamma_m)^{-1}
$$

whenever $0\le\gamma_m<1$ and the product on the right converges. This bound is uniform in $N$.

There is a sharper deformation of the same comparison, proved in [ward-elementary-norm.md](ward-elementary-norm.md). For the normalized paired Hall–Littlewood measure $\mu_{N,T}$, $0\le T<1$, specialization from the stable Hall–Littlewood Hilbert space is a contraction, because its finite $P_\lambda$ norm is the stable norm times

$$
\frac{(T;T)_N}{(T;T)_{N-\ell(\lambda)}}\le1.
$$

Consequently

$$
\int\exp\left(\sum_m a_m|p_m(z)|^2\right)d\mu_{N,T}(z)
\le\prod_m\left(1-\frac{ma_m}{1-T^m}\right)^{-1}
$$

for $a_m\ge0$ and $ma_m<1-T^m$. The right side is exactly the supremum over $N$, since every fixed finite norm increases to its stable norm. In particular,

$$
\int\exp\left(\frac{1-T}{2}\sum_{m=1}^d\frac{|p_m(z)|^2}{m^2}\right)d\mu_{N,T}(z)
\le\frac{4^d}{\binom{2d}{d}}\le2\sqrt d.
$$

Thus averaging a normal vertex can remove the factor exponential in $N\sqrt d$ produced by a pointwise bound $|p_m(z)|\le N$. The full-ratio proof below uses the Haar case $T=0$ with an additional quadratic weight.

## Diagonal estimate uniform in rank

Fix $x,y$ with $x^2+y^2<1$. Direct minimization gives

$$
\min_{|q|\le x,\,|u|\le y}\operatorname{Re}((1-q)(1-u))
=\delta(x,y)>0.
$$

For completeness, minimizing first over $u$ gives $\operatorname{Re}(1-q)-y|1-q|$. On $|q|=x$, writing $r=|1-q|\in[1-x,1+x]$ gives

$$
\operatorname{Re}(1-q)-yr
=\frac{(r-y)^2+1-x^2-y^2}{2},
$$

which yields the two cases in $\delta$. Set

$$
\delta_m=\delta(x^m,y^m),\qquad\delta=\delta_1,
\qquad D=(1+x)(1+y).
$$

Then $\delta_m\ge\delta>0$, $\operatorname{Re}c_m\le1-\delta_m$, and $|M_m|\le D$. Moreover $1-\delta_m\le x^m+y^m+(xy)^m$, which proves the convergence of $H(x,y)$.

The elementary inequality

$$
|L_k(w)|\le\sum_{j=0}^k\frac{k^j|w|^j}{(j!)^2}
\le e^{2\sqrt{k|w|}}
$$

and Cauchy–Schwarz imply, with $X_d(z)=\sum_{m=1}^d|p_m(z)|^2/m^2$,

$$
\left|[p_\nu]V_N(z)p_\nu\right|
\le\exp\left(2\sqrt D\sum_m\sqrt{mk_m}\frac{|p_m(z)|}{m}\right)
\le e^{2\sqrt{Dd}\sqrt{X_d(z)}}.
$$

Young's inequality with $\epsilon=\delta/2$ gives

$$
2\sqrt{Dd}\sqrt{X_d}\le\epsilon X_d+\frac{2D}{\delta}d.
$$

Apply the Haar moment envelope with

$$
\gamma_m=1-\delta_m+\frac{\epsilon}{m}\mathbf1_{m\le d}.
$$

These coefficients lie in $[0,1)$. Their product satisfies

$$
\prod_{m\ge1}(1-\gamma_m)^{-1}
=H(x,y)\prod_{m=1}^d\left(1-\frac{\epsilon}{m\delta_m}\right)^{-1}
\le H(x,y)\frac{4^d}{\binom{2d}{d}}
\le2\sqrt d\,H(x,y).
$$

Therefore, for every $N\ge0$,

$$
\boxed{
\sup_{|q|\le x,\,|u|\le y}
\left|[p_\nu]\mathsf A_Np_\nu\right|
\le2\sqrt d\,H(x,y)\exp\left(\frac{2(1+x)(1+y)}{\delta(x,y)}d\right).
}
$$

The entire dependence on $N$ has disappeared. This is the finite-time estimate needed to sum the grand-rank series.

## Joint Wiener summation

The coefficients $[p_\nu]\mathsf A_Np_\nu$ are holomorphic in the open parameter bidisc. Cauchy summation from $(Q_+,U_+)$ to $(Q,U)$ multiplies their uniform bound by

$$
\frac1{(1-Q/Q_+)(1-U/U_+)}.
$$

Summing over $N$ then costs only $(1-\rho)^{-1}$. Finally,

$$
\|G^{-1}\|_{\rho,Q,U}
\le\prod_{j\ge0}(1+\rho Q^j)\prod_{j\ge1}(1+\rho U^j)
=J(\rho;Q,U).
$$

The Wiener norm is submultiplicative, so multiplication by $G^{-1}$ proves the stated theorem. No enlargement of the $\xi$ radius is needed: the coefficient estimate is already uniform in grand rank.

## Boundary of the argument

The exact condition for positivity of the worst quadratic gap over a parameter polydisc is $Q^2+U^2<1$. When $Q+U\ge1$, the diagonal exponent in the theorem is

$$
\frac{2(1+Q)(1+U)}{\delta(Q,U)}
=\frac{4(1+Q)(1+U)}{1-Q^2-U^2}.
$$

It diverges as the circle $Q^2+U^2=1$ is approached, and the scalar factor $H(Q,U)$ can diverge there as well. Outside this domain, some $q,u$ on the polydisc have $\operatorname{Re}M_1\le0$, so the positive Gaussian envelope used here ceases to be summable. This is a restriction of the estimate, not a singularity claim for the regular operator $\mathsf R_\xi$.

The complete joint Wiener bound is therefore established in a nontrivial two-parameter domain, with the full fugacity radius $\rho<1$. Extending it to strict parameter radii tending independently to one still requires a cancellation mechanism beyond this positive Haar comparison.
