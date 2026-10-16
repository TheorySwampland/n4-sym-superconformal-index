# Ward diagonal growth

The first grand-rank coefficient of the exact operator in [ward-gaussian.md](ward-gaussian.md) has a power-sum diagonal given by a product of Laguerre polynomials. Its joint coefficient norm grows at most as a polynomial times $\exp(C\sqrt d)$ in the external degree $d$. Conversely, already at fixed complex parameters strictly inside the unit bidisc, a sequence of these diagonal entries grows as $d^{-1/4}\exp(c\sqrt d)$. Thus a degree-linear bound for the logarithmic generator in a norm controlling power-sum diagonals is false. This leaves the desired exponential bound for the complete evaluation ratio open. These derivations await independent review.

## Exact diagonal

Put

$$
M=(1-q)(1-u),\qquad M_m=(1-q^m)(1-u^m),
$$

where the first expression is used both as a scalar and as a plethystic alphabet, with $p_m[M]=M_m$. Write a partition as $\nu=(1^{k_1}2^{k_2}\cdots)$ and put $d=|\nu|=\sum_mmk_m$. Define the ordinary Laguerre polynomial by

$$
L_k(x)=\sum_{j=0}^k\binom kj\frac{(-x)^j}{j!}.
$$

For the vertex operator

$$
D_0f[X]=\operatorname{CT}_z\operatorname{Exp}[-zX]f[X+M/z],
$$

one has

$$
\boxed{\quad
[p_\nu]D_0p_\nu
=\prod_{m\ge1}L_{k_m}(M_m/m).
\quad}
$$

Indeed, in mode $m$ the shift removes $j$ copies of $p_m$ with coefficient $\binom{k_m}{j}M_m^jz^{-mj}$, and the multiplication exponential restores those same $j$ copies with coefficient $(-1)^jp_m^jz^{mj}/(m^jj!)$. A power-sum diagonal requires this matching in every mode separately; the constant-term condition is then automatic.

Let

$$
r_\nu(\xi)=[p_\nu]\mathsf R_\xi p_\nu.
$$

The exact first coefficient established in [ward-partial-trace.md](ward-partial-trace.md) therefore becomes

$$
\boxed{\quad
[\xi]r_\nu(\xi)
=\frac{1-qu}{M}
\left[\prod_mL_{k_m}(M_m/m)-1\right].
\quad}
$$

The expression in brackets is divisible by $M$ as a polynomial in $q,u$. No limiting eigenbasis is involved.

## Uniform subexponential bound

Let $\|\cdot\|_{1,1}$ be the absolute coefficient norm in independent $q,u$ at radii one. Then, for $d\ge1$,

$$
\boxed{\quad
\bigl\|[\xi]r_\nu\bigr\|_{1,1}
\le 2d\exp\left(4\pi\sqrt{d/6}\right).
\quad}
$$

To preserve the cancellation, first divide a nonconstant single-mode factor by $M$. Since

$$
M_m/M=[m]_q[m]_u,\qquad
\|M_m/M\|_{1,1}=m^2,\qquad
\|M_m\|_{1,1}=4,
$$

one obtains

$$
\begin{aligned}
\left\|\frac{L_k(M_m/m)-1}{M}\right\|_{1,1}
&\le\frac{m^2}{4}\bigl(L_k(-4/m)-1\bigr)\\
&\le mk\,L_{k-1}(-4/m).
\end{aligned}
$$

The second inequality follows coefficientwise from $L_k(-x)-1\le kxL_{k-1}(-x)$ for $x\ge0$. Moreover,

$$
L_k(-x)\le\sum_{j\ge0}\frac{(kx)^j}{(j!)^2}
\le e^{2\sqrt{kx}}.
$$

A telescoping expansion of the product minus one now gives

$$
\left\|\frac{\prod_mL_{k_m}(M_m/m)-1}{M}\right\|_{1,1}
\le\left(\sum_mmk_m\right)
\exp\left(4\sum_m\sqrt{k_m/m}\right).
$$

Finally,

$$
\sum_m\sqrt{k_m/m}
=\sum_m\frac{\sqrt{mk_m}}m
\le\sqrt{d\sum_{m\ge1}m^{-2}}
=\pi\sqrt{d/6},
$$

and $\|1-qu\|_{1,1}=2$ proves the bound. It applies uniformly to every cycle type of degree $d$, not only to $p_1^d$.

## Superpolynomial lower bound inside the bidisc

Fix $0<a<1$ and specialize $q=u=ia$. For $\nu=(1^d)$, set

$$
z_a=(1-ia)^2,\qquad \sqrt{-z_a}=a+i.
$$

The scalar prefactor in the first-coefficient formula has modulus one:

$$
\left|\frac{1-qu}{M}\right|
=\left|\frac{1+a^2}{(1-ia)^2}\right|=1.
$$

Perron's outer asymptotic formula for Laguerre polynomials applies because $z_a$ is outside the positive real axis. It gives

$$
L_d(z_a)
=\frac{e^{z_a/2}(-z_a)^{-1/4}}{2\sqrt\pi}
d^{-1/4}e^{2\sqrt d(a+i)}
\left(1+O_a(d^{-1/2})\right).
$$

The cited formula and its normalization are stated in [Deaño, Huertas and Marcellán, equation (3)](https://arxiv.org/html/1301.4266#S1). Consequently,

$$
\boxed{\quad
\left|[\xi]r_{(1^d)}(\xi;ia,ia)\right|
\sim
\frac{e^{(1-a^2)/2}}{2\sqrt\pi(1+a^2)^{1/4}}
d^{-1/4}e^{2a\sqrt d}.
\quad}
$$

In particular, any coefficient norm on a bidisc containing $(ia,ia)$ has a superpolynomial lower bound in $d$. This effect occurs at fixed interior radii; it is not caused by taking the tangential radii to one. The polynomial formula for $D_0$ also makes the coincident-parameter specialization legitimate despite degeneration of the modified Macdonald eigenbasis there.

The same effect holds away from parameter resonance. For $q=ia$, $u=ib$ with $a,b>0$, the argument $z=(1-ia)(1-ib)$ has negative imaginary part and $\operatorname{Re}\sqrt{-z}>0$. Perron's formula then gives a nonzero constant times $d^{-1/4}\exp(2\operatorname{Re}\sqrt{-z}\,\sqrt d)$. One may choose $a,b<1$ with no relation $q^r=u^s$ for positive integers $r,s$.

## Consequence for a generator estimate

The exact formal logarithm of the evaluation ratio is

$$
\log\mathsf R_\xi
=-\sum_{n\ge1}\frac{\xi^n(1-(qu)^n)}n
\Delta_{p_n[\mathsf B]},
$$

where $\Delta_{p_n[\mathsf B]}\widetilde H_\lambda=p_n[\mathsf B_\lambda]\widetilde H_\lambda$. At $n=1$,

$$
\Delta_{p_1[\mathsf B]}=(1-D_0)/M.
$$

The lower bound therefore excludes an estimate $\|(1-qu)\Delta_{p_1[\mathsf B]}\|\le Cd$ in any operator norm that dominates the absolute value of each power-sum diagonal entry. This includes induced weighted $\ell^1$ and $\ell^\infty$ norms in the power-sum basis, even when the weights depend on $d$. It likewise excludes a family of estimates $\|\Delta_{e_k[\mathsf B]}\|\le\binom dk C^k$ in such a norm, already at $k=1$.

This obstruction concerns the proposed generator majorant. The full desired estimate $\|r_\nu(\xi)\|\le K(\rho)^d$ for fixed $|\xi|\le\rho$ remains compatible with both bounds above. Proving it requires cancellations across the complete evaluation ratio, or a trace estimate that permits the observed subexponential growth of individual first-order diagonals. No all-order joint Wiener bound is established here.
