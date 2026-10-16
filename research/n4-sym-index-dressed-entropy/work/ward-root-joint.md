# Complete Ward diagonal at an equal root pair

For every fixed primitive root $\zeta$ of order $L\ge3$, the complete Ward diagonal at $q=u=\zeta$ has an exact finite-product normal form and an exponential bound in the external degree, for every power partition. Both its numerator degree and its denominator degree in the grand fugacity are $O_L(\sqrt h)$. The proof keeps the joint-root cancellation inside Hall–Littlewood normal operators before taking a norm. It does not estimate singular Macdonald spectral projectors.

The constants below depend on $L$. In particular, this result does not prove a bound uniform over roots of growing order, nor a joint coefficient bound in independent $q,u$. The derivation is new and awaits independent review.

## Convention

Use the complete ratio from [ward-gaussian.md](ward-gaussian.md):

$$
\mathsf R_\xi\widetilde H_\lambda
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}\,
\widetilde H_\lambda,
\qquad
d_\nu(\xi;q,u)=[p_\nu]\mathsf R_\xi p_\nu,
\qquad h=|\nu|.
$$

For a scalar series, $\|f\|_\rho=\sum_{r\ge0}|[\xi^r]f|\rho^r$, where $0\le\rho<1$. On symmetric functions, use the positive Hermitian Hall norm

$$
\|p_\nu\|_{\mathrm H}^2=z_\nu.
$$

For an operator on the finite homogeneous space $\Lambda_h$, use the operator Wiener norm

$$
\|A\|_{\rho,\mathrm{op}}
=\sum_{r\ge0}\rho^r\|[\xi^r]A\|_{\mathrm H\to\mathrm H}.
$$

Let $P_\mu(X;t),Q_\mu(X;t)$ denote ordinary Hall–Littlewood functions, with

$$
Q_\mu=b_\mu(t)P_\mu,
\qquad
b_\mu(t)=\prod_{r\ge1}\prod_{j=1}^{m_r(\mu)}(1-t^j).
$$

Call $\mu$ $L$-restricted when $m_r(\mu)<L$ for every $r$. Put

$$
K_L(h)=\max\{\ell(\mu):|\mu|\le h,\ \mu\text{ is }L\text{-restricted}\}.
$$

Writing $k=(L-1)a+b$ with $0\le b<L-1$, the least possible size of a restricted partition of length $k$ is

$$
\mathcal E_L(k)=\frac{(L-1)a(a+1)}2+b(a+1).
$$

Thus $K_L(h)=\max\{k:\mathcal E_L(k)\le h\}$ and

$$
K_L(h)\le\sqrt{2(L-1)h}.
$$

## Finite product through the root

In the ordinary Macdonald realization from [ward-baxter-finite.md](ward-baxter-finite.md), the row-boundary operator has eigenvalue

$$
E_zP_\lambda(q^{-1},u)
=\prod_{i\ge1}\frac{1-zq^{\lambda_i}u^{i-1}}{1-zu^{i-1}}P_\lambda(q^{-1},u).
$$

For any positive integer $k$, restrict to the curve $u=q^{-k}$. On each row, a finite product telescopes:

$$
\prod_{j=0}^{\lambda_i-1}
\frac{1-\xi u^{i-1}q^j}{1-\xi u^{i-1}q^{j+1-k}}
=\prod_{a=1}^{k-1}
\frac{1-\xi u^{i-1}q^{\lambda_i-a}}{1-\xi u^{i-1}q^{-a}}.
$$

Consequently, for generic $q$ on this curve,

$$
\boxed{\qquad
\widehat{\mathsf R}_\xi
=\prod_{a=1}^{k-1}E_{\xi/q^a}.
\qquad}
$$

The product is empty for $k=1$, consistently with the identity on $qu=1$. In particular, $k=L-1$ gives a curve through $q=u=\zeta$ and requires only $L-2$ factors. At the fourth and cubic roots,

$$
\widehat{\mathsf R}_\xi\big|_{q=u=i}
=\mathcal E_{-i\xi}\mathcal E_{-\xi},
\qquad
\widehat{\mathsf R}_\xi\big|_{q=u=\omega}
=\mathcal E_{\omega^2\xi},
\qquad \omega^3=1, \omega\ne1.
$$

The notation $\mathcal E$ here denotes the finite root limit defined next. Because the plethystic change from ordinary to modified Macdonald functions can be singular at the root, these formulas are used as an ordinary realization of the complete diagonals. Equality of all power-sum diagonals holds generically and survives the limit; no equality of the two full specialized matrices is assumed.

## Regular root normal form

The [Nazarov–Sklyanin normal form, equations (25)–(26)](https://arxiv.org/html/1212.2960v3#S1.SS6), with the parameter inversion used in [ward-baxter-finite.md](ward-baxter-finite.md), is

$$
E_z
=\sum_\mu
\frac{(-z)^{\ell(\mu)}u^{\binom{\ell(\mu)}2}}{(z;u)_{\ell(\mu)}}
q^{|\mu|}Q_\mu(X;u)P_\mu^{*_{q^{-1},u}}.
$$

Multiplication by $Q_\mu$ acts after the differential operator. On degree $h$, only $|\mu|\le h$ appears. The adjoint replaces each $p_m$ in $P_\mu$ by

$$
m\frac{1-q^{-m}}{1-u^m}\partial_{p_m}.
$$

Along $u=q^{-(L-1)}$, its ratio has the root limit

$$
\chi_m
=\lim_{q\to\zeta}\frac{1-q^{-m}}{1-q^{-(L-1)m}}
=
\begin{cases}
-\zeta^{-m},&L\nmid m,\\
1/(L-1),&L\mid m.
\end{cases}
$$

In particular $|\chi_m|\le1$. The Hall–Littlewood $P_\mu$ has polynomial coefficients in its parameter. Its differential operator therefore has a finite limit. Moreover, $Q_\mu(X;\zeta)=0$ if some row multiplicity is at least $L$. Thus define

$$
\begin{aligned}
c_j(z)&=\frac{(-z)^j\zeta^{\binom j2}}{(z;\zeta)_j},\\
P_\mu^{*\chi}&=P_\mu\bigl(p_m=m\chi_m\partial_{p_m};\zeta\bigr),\\
\mathcal E_z
&=\sum_{\mu\ L\text{-restricted}}
c_{\ell(\mu)}(z)\zeta^{|\mu|}Q_\mu(X;\zeta)P_\mu^{*\chi},\\
\mathcal R^{(L)}_\xi
&=\prod_{a=1}^{L-2}\mathcal E_{\zeta^{-a}\xi}.
\end{aligned}
$$

Every sum is finite on a homogeneous input. Taking the generic diagonal identity to the root and using the regularity theorem of [ward-gaussian.md](ward-gaussian.md) proves

$$
\boxed{\qquad
d_\nu(\xi;\zeta,\zeta)
=[p_\nu]\mathcal R^{(L)}_\xi p_\nu.
\qquad}
$$

This is the cancellation-preserving root formula. There is no limiting spectral projector, parameter derivative, or denominator depending only on a resonance parameter.

## Generating formula in external degree

For independent formal variables $x_m,y_m$, define

$$
\mathcal K_L(\mathbf x,\mathbf y;\xi)
=\left.
\left(\prod_{a=1}^{L-2}\mathcal E_{\zeta^{-a}\xi}\right)
\exp\left(\sum_{m\ge1}x_mp_m\right)
\right|_{p_m=y_m}.
$$

The normal form above makes this an explicit series of polynomial differential operators. For $\nu=(1^{a_1}2^{a_2}\cdots)$,

$$
d_\nu(\xi;\zeta,\zeta)
=\left(\prod_m a_m!\right)
[\mathbf x^{\mathbf a}\mathbf y^{\mathbf a}]
\mathcal K_L(\mathbf x,\mathbf y;\xi).
$$

In particular, with $\epsilon_x=(x,0,0,\ldots)$ as a power-sum specialization,

$$
\boxed{\qquad
\mathcal K_L(\epsilon_x,\epsilon_y;\xi)
=\sum_{h\ge0}d_{(1^h)}(\xi;\zeta,\zeta)\frac{(xy)^h}{h!}.
\qquad}
$$

For the fourth root this can be written without an operator product. Set $z=-i\xi$, $w=-\xi$, and

$$
\chi_m=
\begin{cases}
i,&m\equiv1\pmod4,\\
1,&m\equiv2\pmod4,\\
-i,&m\equiv3\pmod4,\\
1/3,&m\equiv0\pmod4.
\end{cases}
$$

Then the preceding repeated-$p_1$ generating function equals

$$
\begin{aligned}
e^{xy}\sum_{\lambda,\mu\ 4\text{-restricted}}
&c_{\ell(\lambda)}(z)c_{\ell(\mu)}(w)
i^{|\lambda|+|\mu|}
Q_\lambda[\epsilon_y;i]P_\mu[\epsilon_{ix};i]\\
&\times
\left.
P_\lambda\bigl(p_m=m\chi_m\partial_{p_m}
 +ix\mathbf1_{m=1};i\bigr)Q_\mu(p;i)
\right|_{p=\epsilon_y}.
\end{aligned}
$$

It follows by moving the exponential through the first differential operator. The coefficient of $(xy)^h$ only uses $|\lambda|,|\mu|\le h$, so the formula is formally well defined in every degree. The [cubic calculation](ward-root-cubic.md) gives a simpler one-sum formula and a smaller constant for repeated $p_1$.

## Square-root rational degree

On $\Lambda_h$, every normal term has $\ell(\mu)\le K_L(h)$. Hence

$$
(z;\zeta)_{K_L(h)}\mathcal E_z\big|_{\Lambda_h}
$$

is an operator polynomial of degree at most $K_L(h)$ in $z$: the numerator of the term indexed by $\mu$ has degree
$\ell(\mu)+K_L(h)-\ell(\mu)=K_L(h)$.

Set

$$
\mathcal D_{L,h}(\xi)
=\prod_{a=1}^{L-2}(\zeta^{-a}\xi;\zeta)_{K_L(h)}.
$$

Then

$$
\boxed{\quad
\mathcal D_{L,h}(\xi)d_\nu(\xi;\zeta,\zeta)
\text{ is a polynomial of degree at most }(L-2)K_L(h).
\quad}
$$

The denominator itself has the same degree bound. In particular,

$$
(1-\xi^L)^{(L-2)\lceil K_L(h)/L\rceil}
d_\nu(\xi;\zeta,\zeta)
$$

is polynomial. This improves the linear pole-order estimate of [ward-root.md](ward-root.md) to $O_L(\sqrt h)$ at an equal root pair, including $q=u=i$.

## Hall multiplication estimate

If $f\in\Lambda_n$, multiplication obeys

$$
\boxed{\quad
\|M_f:\Lambda_{h-n}\to\Lambda_h\|_{\mathrm H\to\mathrm H}
\le\sqrt{\binom hn}\,\|f\|_{\mathrm H}.
\quad}
$$

Here is an elementary proof that also allows mixed cycle lengths. Use the orthonormal occupation basis $e_{\mathbf a}=p_{\mathbf a}/\sqrt{z_{\mathbf a}}$. In the product, the structure coefficient from occupations $\mathbf b,\mathbf c$ to $\mathbf a=\mathbf b+\mathbf c$ is

$$
\sqrt{\frac{z_{\mathbf a}}{z_{\mathbf b}z_{\mathbf c}}}
=\sqrt{\prod_m\binom{a_m}{b_m}}.
$$

For each output of degree $h$, the sum of the squares of these coefficients over inputs of degree $n$ is

$$
[t^n]\prod_m(1+t^m)^{a_m}\le\binom hn.
$$

Indeed, choosing an occupation block of weight $m$ selects all $m$ labeled units in that block, giving an injection into the $n$-subsets of $h$ units. Weighted Cauchy–Schwarz at each output, followed by summation over the output, proves the estimate.

Let $S_\chi$ be the algebra map $p_m\mapsto\chi_mp_m$. Since $|\chi_m|\le1$, it contracts the Hall norm. The Hermitian adjoint of $P_\mu^{*\chi}$ is multiplication by $S_{\overline\chi}\overline{P_\mu}$. Thus, for $n=|\mu|\le h$,

$$
\|Q_\mu P_\mu^{*\chi}\|_{\Lambda_h\to\Lambda_h}
\le\binom hn\|Q_\mu\|_{\mathrm H}\|P_\mu\|_{\mathrm H}.
$$

## Restricted Hall–Littlewood norm

Put $Q'_\mu(X;t)=Q_\mu[X/(1-t);t]$. Its Schur coefficients are the Kostka–Foulkes polynomials, which have nonnegative coefficients by the [Lascoux–Schützenberger positivity theorem](https://leclercb.users.lmno.cnrs.fr/alain-francais.pdf), and $Q'_\mu(X;1)=h_\mu(X)$. Since Schur functions are Hall orthonormal,

$$
\|Q'_\mu(X;\zeta)\|_{\mathrm H}\le\|h_\mu\|_{\mathrm H}.
$$

The substitution $X\mapsto X(1-\zeta)$ multiplies $p_\alpha$ by $\prod_{m\in\alpha}(1-\zeta^m)$, whose modulus is at most $2^{\ell(\alpha)}\le2^n$. Therefore

$$
\|Q_\mu(X;\zeta)\|_{\mathrm H}\le2^n\|h_\mu\|_{\mathrm H}.
$$

If $k=\ell(\mu)$, the Hall norm squared $\|h_\mu\|_{\mathrm H}^2$ counts nonnegative $k\times k$ integer matrices having both row and column margins $\mu$. This follows directly by extracting the margins from the ordinary Cauchy kernel $\prod_{i,j}(1-x_iy_j)^{-1}$. Forgetting the margins retains only the total sum $n$, so for $n\ge1$,

$$
\|h_\mu\|_{\mathrm H}^2
\le\binom{n+k^2-1}{n}.
$$

For an $L$-restricted partition, $k^2\le2(L-1)n$. Consequently

$$
\|h_\mu\|_{\mathrm H}^2\le2^{(2L-1)n}.
$$

Define

$$
\beta_L=\max\left(1,\frac1{2\sin(\pi/L)}\right),
\qquad B_L=2^{2L+1}.
$$

Every nonzero factor in $b_\mu(\zeta)$ has modulus at least $2\sin(\pi/L)$. There are exactly $k$ such factors, whence

$$
\boxed{\quad
\|Q_\mu\|_{\mathrm H}\|P_\mu\|_{\mathrm H}
=\frac{\|Q_\mu\|_{\mathrm H}^2}{|b_\mu(\zeta)|}
\le B_L^n\beta_L^k.
\quad}
$$

For $L=3,4$, one can take $\beta_L=1$. The matrix-counting step is what removes the factorial growth: bounded row multiplicity forces the number of matrix positions to be $O_L(n)$.

## Cyclotomic scalar norm

The phase factors in $c_k$ should be grouped before taking their norm. Write $k=Lr+s$, $0\le s<L$. Then

$$
(z;\zeta)_k=(1-z^L)^r(z;\zeta)_s.
$$

For $1\le s<L$, put

$$
V_{L,s}(z)=\prod_{j=s}^{L-1}(1-z\zeta^j),
\qquad
J_{L,s}(\rho)=\frac{\|V_{L,s}\|_\rho}{1-\rho^L},
\qquad J_{L,0}(\rho)=1.
$$

Since $\deg V_{L,s}<L$, the different monomials of $V_{L,s}$ occupy distinct residue classes modulo $L$ after multiplication by $(1-z^L)^{-r-1}$. There is no cancellation between these classes, and the denominator coefficients within each class are positive. Thus the exact scalar Wiener norm is

$$
\boxed{\quad
\|c_k(\alpha\xi)\|_\rho
=\rho^k(1-\rho^L)^{-r}J_{L,s}(\rho),
\qquad |\alpha|=1.
\quad}
$$

This retains the cyclotomic grouping. For an explicit bound define

$$
\begin{aligned}
J_L(\rho)&=\max_{0\le s<L}
J_{L,s}(\rho)(1-\rho^L)^{s/L},\\
T_L(\rho)&=\max\left(1,\beta_L\rho(1-\rho^L)^{-1/L}\right),\\
A_L(\rho)&=\pi\sqrt{2/3}+\sqrt{2(L-1)}\log T_L(\rho).
\end{aligned}
$$

In particular, $J_L(\rho)\ge1$ and

$$
\beta_L^k\|c_k(\alpha\xi)\|_\rho
\le J_L(\rho)T_L(\rho)^k.
$$

The weaker estimate $\|c_k\|_\rho\le[\rho/(1-\rho)]^k$ also follows factor by factor, but discards the exact root cancellation.

## Complete diagonal bound

Apply the normal form, the Hall multiplication bound, and the restricted Hall–Littlewood estimate. Since $p(n)\le\exp(\pi\sqrt{2n/3})$ and $k\le K_L(h)$,

$$
\begin{aligned}
\|\mathcal E_{\alpha\xi}|_{\Lambda_h}\|_{\rho,\mathrm{op}}
&\le J_L(\rho)T_L(\rho)^{K_L(h)}
\sum_{n=0}^h\binom hn B_L^n p(n)\\
&\le J_L(\rho)e^{A_L(\rho)\sqrt h}(1+B_L)^h.
\end{aligned}
$$

The operator Wiener norm is submultiplicative. Multiplying the $L-2$ factors therefore proves, for every power partition $\nu\vdash h$,

$$
\boxed{\quad
\|d_\nu(\xi;\zeta,\zeta)\|_\rho
\le J_L(\rho)^{L-2}
\exp\bigl((L-2)A_L(\rho)\sqrt h\bigr)
(1+2^{2L+1})^{(L-2)h}.
\quad}
$$

Indeed, $p_\nu/\sqrt{z_\nu}$ is a Hall unit vector, so every complete power-sum diagonal coefficient is bounded by the corresponding operator coefficient norm. The subexponential factor can be absorbed into a fixed exponential in $h$.

At $q=u=i$, this gives the explicit all-cycle bound

$$
\|d_\nu(\xi;i,i)\|_\rho
\le J_4(\rho)^2e^{2A_4(\rho)\sqrt h}\,513^{2h}.
$$

The estimate is deliberately coarse. Its content is the exponential scale for the complete diagonal in arbitrary degree and arbitrary cycle type. The much smaller near-root values in [ward-root.md](ward-root.md) are consistent with this theorem. As a normalization check, the two degree-two diagonals obtained from $\mathcal E_{-i\xi}\mathcal E_{-\xi}$ agree symbolically with the explicit generic formulas in [ward-gaussian.md](ward-gaussian.md) after setting $q=u=i$.

## Two primitive roots of the same order

The same construction applies when $q_0,u_0$ are any two primitive roots of the same order $L$. Choose the unique $k\in\{1,\ldots,L-1\}$ with $u_0=q_0^{-k}$, and approach on $u=q^{-k}$. The finite product has $k-1$ factors. Its differential parameters become

$$
\chi_m=
\begin{cases}
(1-q_0^{-m})/(1-u_0^m),&L\nmid m,\\
1/k,&L\mid m.
\end{cases}
$$

They satisfy $|\chi_m|\le H_L:=\max(1,1/\sin(\pi/L))$. Consequently $S_\chi$ has Hall norm at most $H_L^n$ on degree $n$, which replaces $B_L$ by $B_LH_L$ in the proof. Use $u_0$ in the Hall–Littlewood functions and in the exact cyclotomic scalar norm. Every stated conclusion then holds with $L-2$ replaced by $k-1$ and $1+B_L$ replaced by $1+B_LH_L$. In particular, all complete diagonals have an exponential bound and numerator and denominator degrees at most $(k-1)K_L(h)$. The case $k=1$ is exactly the identity on $q_0u_0=1$.

## Scope

The equal fourth-root and cubic-root collisions now have complete all-degree formulas, square-root rational degree, and exponential fugacity-Wiener bounds for every cycle type. The proof also applies to every fixed pair of primitive roots of the same order. It establishes neither a uniform constant as $L\to\infty$ nor a norm in independent $q,u$ variables; the exact cyclotomic scalar formula and the unsimplified normal expansion retain the structure that a future uniform argument would need.
