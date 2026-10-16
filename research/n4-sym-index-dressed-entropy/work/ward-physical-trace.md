# Full physical trace permutation

The full physical activity trace has an exact permutation symmetry after multiplication by explicit scalar products. The arbitrary-activity Gaussian Ward theorem supplies both denominator fugacities $s,h$ through the activity, while the spectral operator retains modified Macdonald parameters $(q,u)$. Imposing $sh=quz$ gives the full $U(N)$ superconformal-index Haar letter. Exchanging a Macdonald parameter with the third numerator fugacity also changes the activity; its vacuum-normalized covariance remains bounded at fixed strict $(s,h)$ radii. No convergence estimate is claimed.

## Trace and symmetric integral

Define

$$
\begin{aligned}
T(\xi;q,u;s,h,z)
&=\operatorname{Tr}_{\Lambda}\left(\Psi_{\mathbf c}\mathsf R_\xi(q,u)\right),
&c_m=A_m&=\frac{s^m+h^m-(sh)^m-z^m}{1-z^m},\\
F(z;s,h)&=\prod_{m\geq1}\frac{1-z^m}{(1-s^m)(1-h^m)}
=\frac{(z;z)_\infty}{(s;s)_\infty(h;h)_\infty},
&G(\xi;q,u)&=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
\end{aligned}
$$

The modified Macdonald parameters of $\mathsf R_\xi$ are $(q,u)$, and its eigenvalue is the full ratio in [ward-gaussian.md](ward-gaussian.md). Let

$$
I_N(q,u,z;s,h)
=\int_{U(N)}
\exp\left[
\sum_{m\geq1}\frac{f_m}{m}
\operatorname{Tr}(U^m)\operatorname{Tr}(U^{-m})
\right]dU,
\qquad
f_m=1-\frac{(1-q^m)(1-u^m)(1-z^m)}{(1-s^m)(1-h^m)},
$$

with normalized Haar measure and $I_0=1$. The fugacities are initially independent. On the balancing locus $sh=quz$, this is the full physical $U(N)$ letter, with $(q,u,z)=(x_1,x_2,x_3)$ and $(s,h)$ the two denominator fugacities. The existing arbitrary-activity Gaussian Ward identity gives

$$
\boxed{\quad
\frac{G(\xi;q,u)}{F(z;s,h)}\,T(\xi;q,u;s,h,z)
=\sum_{N\geq0}\xi^N I_N(q,u,z;s,h).
\quad}
\tag{1}
$$

This is an identity of formal series in $(\xi,q,u,z,s,h)$. It also identifies each fixed-rank analytic contour integral when all five fugacity moduli are less than one, including physical balanced specializations in this chamber. It does not assert convergence of the grand-rank sum throughout $|\xi|<1$.

For completeness, put $M_m=(1-q^m)(1-u^m)$ and $b_m=-c_m$. The Gaussian contraction gives

$$
a_m=\frac{b_m}{1+b_m}
=\frac{z^m-s^m-h^m+(sh)^m}{(1-s^m)(1-h^m)}
=1-\frac{1-z^m}{(1-s^m)(1-h^m)},
\qquad
\prod_m(1+b_m)^{-1}=F(z;s,h).
$$

Its rank-$N$ constant-term kernel is

$$
\frac{F(z;s,h)}{N!}
\left(\frac{1-qu}{(1-q)(1-u)}\right)^N
\operatorname{CT}_{x}
\left[
\prod_{i\ne j}\frac{(1-x_i/x_j)(1-qux_i/x_j)}{(1-qx_i/x_j)(1-ux_i/x_j)}
\exp\left(\sum_{m\geq1}\frac{M_ma_m}{m}p_m(x)p_m(x^{-1})\right)
\right].
$$

Extract the Haar Vandermonde $\prod_{i\ne j}(1-x_i/x_j)$. The remaining exponent has coefficient

$$
1-M_m+M_ma_m
=1-\frac{(1-q^m)(1-u^m)(1-z^m)}{(1-s^m)(1-h^m)}=f_m.
$$

The omitted diagonal terms contribute

$$
\exp\left(-N\sum_{m\geq1}\frac{q^m+u^m-(qu)^m}{m}\right)
=\left(\frac{(1-q)(1-u)}{1-qu}\right)^N,
$$

which cancels the displayed rank prefactor. Thus that constant term is exactly $F(z;s,h)I_N$. Summing in rank and applying the established normalization by $G$ proves (1). No new positive-$s$ spectral identity is needed: the original theorem permits arbitrary mode activities, and the displayed choice supplies the second denominator directly.

## Exact parameter exchange

The right side of (1) is symmetric in $(q,u,z)$. In particular,

$$
\boxed{\quad
T(\xi;q,u;s,h,z)
=\frac{(z;z)_\infty}{(u;u)_\infty}
\frac{(\xi u;u)_\infty}{(\xi z;z)_\infty}
T(\xi;q,z;s,h,u).
\quad}
\tag{2}
$$

The trace on the right uses modified Macdonald parameters $(q,z)$ and the transformed insertion

$$
\Psi_{\mathbf c'}p_m
=\frac{s^m+h^m-(sh)^m-u^m}{1-u^m}p_m.
$$

Equivalently, the single normalized expression

$$
\frac{(\xi z;z)_\infty}{(z;z)_\infty}
T(\xi;q,u;s,h,z)
$$

is symmetric in $(q,u,z)$ at fixed $(s,h)$. The prefactor in (2) is independent of $s$, and the balance $sh=quz$ is preserved by the exchange.

Keeping $\Psi_{\mathbf c}$ unchanged would not be this identity. As $u\to1$ with $s,h$ fixed away from one, $c'_m$ becomes singular. However, this is not by itself an obstruction: the transformed vacuum trace cancels its reciprocal Euler-product prefactor. Define

$$
\mathcal T(\xi;q,u;s,h,z)=F(z;s,h)^{-1}T(\xi;q,u;s,h,z).
$$

Then (2) becomes the simpler identity

$$
\boxed{\quad
\mathcal T(\xi;q,u;s,h,z)
=\frac{(\xi u;u)_\infty}{(\xi z;z)_\infty}
\mathcal T(\xi;q,z;s,h,u).
\quad}
\tag{3}
$$

Indeed, the single-oscillator formula for a normally ordered vertex $e^{\alpha p_m}e^{\beta\partial_{p_m}}$ uses, after vacuum normalization, only $c'_m/(1-c'_m)$, and

$$
\frac{c'_m}{1-c'_m}
=\frac{s^m+h^m-(sh)^m-u^m}{(1-s^m)(1-h^m)}.
$$

At $|s|\leq S<1$, $|h|\leq H<1$, and $|u|\leq1$, its modulus is at most $(1+S^m)(1+H^m)/((1-S^m)(1-H^m))$. The unnormalized vacuum factor is exactly $F(u;s,h)$, which cancels $(u;u)_\infty^{-1}$ in (2). The useful remaining target is a bound for the normalized trace together with its exchange Pochhammer factor. Bounded covariance does not imply a bounded normalized trace, as the next exact example shows.

## First-order prefactor cancellation

Set $s=h=0$ and write $\mathcal T_{\mathrm{sw}}=\mathcal T(\xi;q,z;0,0,u)$. The exchanged activity and its covariance are

$$
c'_m=-\frac{u^m}{1-u^m},
\qquad
\frac{c'_m}{1-c'_m}=-u^m.
$$

Let $D_0(q,z)$ be the vertex constant-term operator from [ward-partial-trace.md](ward-partial-trace.md). The normalized oscillator trace gives

$$
\frac{\operatorname{Tr}(\Psi_{\mathbf c'}D_0(q,z))}
{\operatorname{Tr}\Psi_{\mathbf c'}}
=\exp\left(\sum_{m\geq1}\frac{(1-q^m)(1-z^m)u^m}{m}\right)
=\frac{(1-qu)(1-zu)}{(1-u)(1-qzu)}.
$$

The first coefficient of the full ratio operator is $[\xi]\mathsf R_\xi(q,z)=((1-qz)/((1-q)(1-z)))(D_0(q,z)-1)$. Therefore

$$
\begin{aligned}
[\xi]\mathcal T_{\mathrm{sw}}
&=\frac{1-qz}{(1-q)(1-z)}
\left(\frac{(1-qu)(1-zu)}{(1-u)(1-qzu)}-1\right)\\
&=\frac{u(1-qz)}{(1-u)(1-qzu)}
=\frac{u}{1-u}-\frac{qzu}{1-qzu}.
\end{aligned}
$$

Thus the normalized trace itself diverges as $u\to1$ at fixed strict $q,z$, although every covariance $-u^m$ is bounded. The first term cancels exactly against $[\xi](\xi u;u)_\infty=-u/(1-u)$ in (3). Keeping the denominator factor as well gives the finite original coefficient

$$
\begin{aligned}
[\xi]\mathcal T(\xi;q,u;0,0,z)
&=\frac{z}{1-z}-\frac{qzu}{1-qzu}\\
&=\frac{z(1-qu)}{(1-z)(1-quz)}.
\end{aligned}
$$

An estimate based on connected contributions must therefore retain the product $(\xi u;u)_\infty\mathcal T_{\mathrm{sw}}$, or the full exchange combination in (3), before taking absolute values. Separating the exchange prefactor from the normalized trace loses a cancellation already at first order.

## Single-denominator specialization

Setting $s=0$ in the independent-fugacity identity recovers the earlier activity $c_m=(h^m-z^m)/(1-z^m)$ and vacuum factor $F(z;0,h)=(z;z)_\infty/(h;h)_\infty$. At $s=z=0$, the insertion is exactly $h^D$. Equation (3) then maps its vacuum-normalized scalar trace to one with Macdonald parameter zero and non-geometric activity. A neighborhood estimate would require control as both the activity and the formerly zero Macdonald parameter vary.

The earlier product slice remains valid at $s=0,h=u$:

$$
T(\xi;q,u;0,u,z)
=\frac{(z;z)_\infty(\xi u;u)_\infty}
{(u;u)_\infty(\xi z;z)_\infty}.
$$

For general $s$ at $h=u$, the exchanged activity is $c'_m=s^m$, so the exchanged trace is the scalar trace $\operatorname{Tr}(s^D\mathsf R_\xi(q,z))$. There are corresponding slices with $h=q$ or with $s,h$ interchanged.

## Product form of the interaction

The oscillator calculation can also be kept as an exact product. Write $(x;s,h)_\infty=\prod_{j,k\geq0}(1-xs^jh^k)$ and $(1;s,h)'_\infty=\prod_{(j,k)\ne(0,0)}(1-s^jh^k)$. Set

$$
\begin{aligned}
W(x)&=
\frac{(x;s,h)_\infty(qux;s,h)_\infty(qzx;s,h)_\infty(uzx;s,h)_\infty}
{(qx;s,h)_\infty(ux;s,h)_\infty(zx;s,h)_\infty(quzx;s,h)_\infty},\\
K&=
\frac{(1;s,h)'_\infty(qu;s,h)_\infty(qz;s,h)_\infty(uz;s,h)_\infty}
{(q;s,h)_\infty(u;s,h)_\infty(z;s,h)_\infty(quz;s,h)_\infty}.
\end{aligned}
$$

Both are symmetric in $(q,u,z)$, and the exact rank integral is

$$
I_N=\frac{K^N}{N!}\operatorname{CT}_{x_1,\ldots,x_N}
\prod_{i\ne j}W(x_i/x_j).
\tag{4}
$$

This follows directly from the Haar letter, since $W(x)=(1-x)\exp(\sum_m f_mx^m/m)$ and $K=\exp(\sum_m f_m/m)$. At $s=0$, it reduces to the original single-$h$ product, and the extra oscillator factor is

$$
\Phi(x)=\prod_{k\geq0}\frac{\mathscr F(h^{k+1}x)}{\mathscr F(zh^kx)},
\qquad
\mathscr F(x)=\frac{(1-x)(1-qux)}{(1-qx)(1-ux)},
$$

so that $W(x)=\mathscr F(x)\Phi(x)$ and $K=((1-qu)/((1-q)(1-u)))\Phi(1)$ on that slice. The double product retains the complete positive-$s$ activity. It is an interacting constant-term formula, not a Fredholm determinant identity.

On the physical balancing locus $sh=quz$, define the elliptic gamma function by $\Gamma_e(v;s,h)=(sh/v;s,h)_\infty/(v;s,h)_\infty$. Then

$$
K=(s;s)_\infty(h;h)_\infty
\Gamma_e(q;s,h)\Gamma_e(u;s,h)\Gamma_e(z;s,h),
$$

and, after pairing the ordered ratios $x_i/x_j$ and $x_j/x_i$,

$$
\prod_{i\ne j}W(x_i/x_j)
=\prod_{i\ne j}
\frac{\Gamma_e(qx_i/x_j;s,h)\Gamma_e(ux_i/x_j;s,h)\Gamma_e(zx_i/x_j;s,h)}
{\Gamma_e(x_i/x_j;s,h)}.
$$

Thus (4) also reproduces the elliptic-gamma form of the full balanced Haar integral.

The underlying geometric-temperature oscillator trace appears in [Koshida, Proposition 2.3, equation (2.23)](https://arxiv.org/pdf/2001.04607). For the present mode-dependent activity, the same elementary calculation replaces the geometric covariance by $(s^m+h^m-(sh)^m-z^m)/((1-s^m)(1-h^m))$. Koshida's periodic observable formula retains an additional pair interaction; the determinant conclusion of Proposition 1.7 concerns the Schur specialization and does not establish a determinant for (4).

## Source comparison and scope

Equation (2) is derived from the already established Ward constant term, rather than imported from a topological-vertex identification. The preferred-direction formula of [Fukuda–Ohkubo–Shiraishi, Theorem 5.11](https://arxiv.org/pdf/1903.05905) compares horizontal and vertical intertwiner matrix elements at fixed deformation parameters $(q,t)$, with specified monomial and double-product factors. It does not itself exchange an independent activity fugacity with $q$ or $t$, and no identification of its complete intertwiner insertion with $\Psi_{\mathbf c}\mathsf R_\xi$ has been established here.

There is an exact match to the types of Koshida's first and third observable families, but the needed combination is an inverse product. With ordinary Macdonald parameter $t=u^{-1}$, define

$$
\begin{aligned}
\mathcal E_\lambda(v)
&=\prod_{i\geq1}(1+v q^{\lambda_i}u^{i-1}),\\
\mathcal G_\lambda(v)
&=\prod_{i\geq1}\frac{(v q^{\lambda_i}u^{i-1};q)_\infty}
{(v q^{\lambda_i}u^i;q)_\infty}.
\end{aligned}
$$

The first generates elementary symmetric functions; the second generates the one-row dual Macdonald functions on the alphabet $\{q^{\lambda_i}u^i\}_{i\geq1}$. A rowwise product calculation gives

$$
\boxed{\quad
R_\lambda(\xi;q,u)
=\frac{(\xi;q)_\infty(\xi u;u)_\infty}
{\mathcal E_\lambda(-\xi)\mathcal G_\lambda(q\xi)}.
\quad}
$$

Indeed, multiplying the two denominator factors combines $1-\xi q^{\lambda_i}u^{i-1}$ with its shifted $q$-Pochhammer. Dividing by the corresponding empty-partition product recovers the cell ratio. [Koshida, equations (1.12) and (5.26)](https://arxiv.org/pdf/2001.04607) provide periodic moment formulas for the observable families, not a Fredholm identity for this inverse product with the present mode-dependent insertion. The substitution $t=u^{-1}$ is formal here; it is outside the positive probabilistic chamber when $0<u<1$.

The Carlsson–Nekrasov–Okounkov vertex also matches a specific matrix element. In the convention of [Carlsson–Rodriguez-Villegas, equation (3.0.20) and Theorem 3.0.1](https://arxiv.org/pdf/1603.09267), put $M=(1-q)(1-u)$ and

$$
\Gamma(a)=\mathcal P_{(a^{-1}-1)/M}\mathcal T_{1-aqu},
\qquad
\mathcal P_Bf[X]=\operatorname{Exp}[BX]f[X],
\quad
\mathcal T_Cf[X]=f[X+C].
$$

Its vacuum entry is $(\Gamma(a)\widetilde H_\lambda,1)_*=\widetilde H_\lambda[1-aqu]$. Consequently

$$
R_\lambda
=\frac{(\Gamma(\xi/(qu))\widetilde H_\lambda,1)_*}
{(\Gamma(\xi)\widetilde H_\lambda,1)_*}.
$$

This is a quotient of vacuum entries. The cited vertex trace evaluates diagonal Ext entries, so replacing those entries by this quotient would change the trace. Its elementary normally ordered thermal identity does retain the physical activity:

$$
\frac{\operatorname{Tr}(\Psi_{\mathbf c}\mathcal P_B\mathcal T_C)}
{\operatorname{Tr}\Psi_{\mathbf c}}
=\exp\left(\sum_{m\geq1}\frac{p_m[B]p_m[C]}m
\frac{c_m}{1-c_m}\right),
\qquad
\frac{c_m}{1-c_m}
=\frac{s^m+h^m-(sh)^m-z^m}{(1-s^m)(1-h^m)}.
$$

This explains the useful covariance in (3), but does not replace $\mathsf R_\xi$ by a single Ext vertex.

In the original physical variables, $h=quz/s$. Equation (1) is first proved with all fugacities independent and then restricted to $sh=quz$ in an admissible analytic chamber, or in a formal parametrization respecting that balance. Substituting $quz/s$ is not a formal specialization at $s=0$ with fixed nonzero $q,u,z$. The exact positive-$s$ identity is established above; the remaining unresolved issue is the required uniform trace or coefficient estimate, including the coupled physical limits.
