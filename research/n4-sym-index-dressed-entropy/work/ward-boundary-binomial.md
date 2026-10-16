# Binomial transform for the complete boundary diagonal

The normalized row-boundary operator has an exact power-sum diagonal formula using only ordinary Hall–Littlewood projector diagonals. The formula gives an exponential fugacity-Wiener bound uniform over the entire closed parameter bidisc. As a consequence, the complete Ward ratio has a root-order-independent exponential bound on the unit-torus curve $u=q^{-2}$. The proof uses the all-mode theorem in [ward-hall-allmode.md](ward-hall-allmode.md); it does not assert a uniform two-parameter bound for the full Ward ratio. This derivation awaits independent review.

## Convention

For $\nu=(1^{k_1}2^{k_2}\cdots)\vdash h$, let $\beta\subseteq\nu$ mean a power subpartition $\beta=(1^{j_1}2^{j_2}\cdots)$ with $0\le j_m\le k_m$. Put

$$
\binom\nu\beta=\prod_m\binom{k_m}{j_m},
\qquad
z_\beta=\prod_m m^{j_m}j_m!.
$$

Write $P_\mu(X;u),Q_\mu(X;u)=b_\mu(u)P_\mu(X;u)$ for ordinary Hall–Littlewood functions and define the power-sum projector diagonal

$$
\pi_{\mu\beta}(u)=[P_\mu]p_\beta\,[p_\beta]P_\mu.
$$

The transition between $P_\mu$ and the monomial basis is unitriangular over $\mathbb Q[u]$. Thus both factors in $\pi_{\mu\beta}$, and the product itself, are polynomials in $u$.

Let $E_z$ be the normalized boundary operator from [ward-baxter-finite.md](ward-baxter-finite.md), with eigenvalue

$$
E_zP_\lambda(X;q^{-1},u)
=\prod_{i\ge1}\frac{1-zq^{\lambda_i}u^{i-1}}{1-zu^{i-1}}P_\lambda(X;q^{-1},u).
$$

Set

$$
c_k(z;u)=\frac{(-z)^ku^{k(k-1)/2}}{(z;u)_k},
\qquad c_0=1.
$$

For a scalar series in $\xi$, use $\|f\|_\rho=\sum_{r\ge0}|[\xi^r]f|\rho^r$, with $0\le\rho<1$.

## Exact formula

For every power partition $\nu$, the boundary diagonal is

$$
\boxed{\quad
[p_\nu]E_zp_\nu
=\sum_{\beta\subseteq\nu}\binom\nu\beta
\prod_m(q^m-1)^{j_m}
\sum_{\mu\vdash|\beta|}\pi_{\mu\beta}(u)c_{\ell(\mu)}(z;u).
\quad}
\tag{1}
$$

The empty subpartition contributes one. In particular, the right side has no denominator depending only on $q$ or $u$. It is regular on $|q|,|u|\le1$, $|z|<1$, including every parameter resonance.

To prove (1), use the [Nazarov–Sklyanin normal form, equations (25)–(26)](https://arxiv.org/html/1212.2960v3#S1.SS6), in the normalization recorded in [ward-baxter-finite.md](ward-baxter-finite.md):

$$
E_z=\sum_\mu c_{\ell(\mu)}(z;u)
q^{|\mu|}Q_\mu(X;u)P_\mu^{*_{q^{-1},u}}.
\tag{2}
$$

The adjoint replaces $p_m$ by $m(1-q^{-m})(1-u^m)^{-1}\partial_{p_m}$. Fix $\mu\vdash n$ and write $a_{\mu\beta}=[p_\beta]P_\mu$. A diagonal contribution from (2) must differentiate by $p_\beta$ and then multiply by the same $p_\beta$, for some $\beta\subseteq\nu$, $|\beta|=n$. That contribution is

$$
c_{\ell(\mu)}q^n b_\mu a_{\mu\beta}^2
\prod_m\left[m\frac{1-q^{-m}}{1-u^m}\right]^{j_m}
\frac{k_m!}{(k_m-j_m)!}.
\tag{3}
$$

Hall–Littlewood adjunction gives

$$
b_\mu a_{\mu\beta}^2
=\frac{\pi_{\mu\beta}(u)}{z_\beta}
\prod_m(1-u^m)^{j_m}.
\tag{4}
$$

Substituting (4) into (3) cancels every Hall–Littlewood denominator. The identities $q^n=\prod_mq^{mj_m}$ and $k_m!/[j_m!(k_m-j_m)!]=\binom{k_m}{j_m}$ give (1). The derivation is initially generic; polynomiality of $\pi$ and the nonvanishing of $(z;u)_k$ on the stated domain give continuation to all remaining points.

## Uniform bound

The arbitrary-cycle argument in [ward-hall-allmode.md](ward-hall-allmode.md) proves

$$
\sum_{\mu\vdash n}|\pi_{\mu\beta}(u)|\le C_0^n,
\qquad |u|=1,
\qquad C_0=2C_{\mathrm{HL}}^2,
\qquad C_{\mathrm{HL}}=2048.
\tag{5}
$$

The same bound holds for $|u|\le1$. Indeed, the sum on the left is the maximum, over scalar phases $|\epsilon_\mu|=1$, of $|\sum_\mu\epsilon_\mu\pi_{\mu\beta}(u)|$. Each such polynomial is bounded by $C_0^n$ on the unit circle, hence on the disc.

For $|u|\le1$, $|\alpha|\le1$, and $k\ge0$,

$$
\|c_k(\alpha\xi;u)\|_\rho
\le\left(\frac\rho{1-\rho}\right)^k.
$$

Define

$$
A_\rho=\max\left(1,\frac\rho{1-\rho}\right),
\qquad D_\rho=C_0A_\rho.
$$

Since $\ell(\mu)\le|\mu|$, equations (1) and (5) imply the more precise product estimate

$$
\boxed{\quad
\|[p_\nu]E_{\alpha\xi}p_\nu\|_\rho
\le\prod_{m\ge1}\left(1+|q^m-1|D_\rho^m\right)^{k_m}
\le(1+2D_\rho)^h,
\qquad |q|,|u|,|\alpha|\le1.
\quad}
\tag{6}
$$

The final inequality uses $|q^m-1|\le2$ and $1+2D^m\le(1+2D)^m$. The estimate is uniform in the cycle type, the parameters, and every root order. The explicit constant is deliberately conservative.

For example, repeated $p_1$ gives the finite binomial transform

$$
[p_1^h]E_zp_1^h
=\sum_{n=0}^h\binom hn(q-1)^n
\sum_{\mu\vdash n}\pi_{\mu,(1^n)}(u)c_{\ell(\mu)}(z;u).
\tag{7}
$$

For a single cycle, only the empty and full subpartitions occur:

$$
[p_m]E_zp_m
=1+(q^m-1)\sum_{\mu\vdash m}\pi_{\mu,(m)}(u)c_{\ell(\mu)}(z;u).
\tag{8}
$$

These identities retain the vanishing factors $q^m-1$ before estimating the remaining terms.

## Complete Ward ratio on a torus curve

Let $d_\nu(\xi;q,u)=[p_\nu]\mathsf R_\xi p_\nu$ be the complete Ward diagonal. In the ordinary Macdonald realization, row telescoping on $u=q^{-2}$ gives

$$
\widehat{\mathsf R}_\xi=E_{\xi/q}.
\tag{9}
$$

This is the $k=2$ case of the finite-product identity in [ward-root-joint.md](ward-root-joint.md). The power-diagonal equality between ordinary and modified realizations is valid generically and extends by regularity. Taking $|q|=1$ in (9) and using (6) proves

$$
\boxed{\quad
\|d_\nu(\xi;q,q^{-2})\|_\rho
\le(1+2C_0A_\rho)^h,
\qquad |q|=1.
\quad}
\tag{10}
$$

This includes both equal primitive cubic-root pairs, and also arbitrary root orders and irrational phases on that curve. The constant in (10) is independent of the order. It is stronger than the fixed-order cubic estimate as a uniformity statement, although its numerical constant is much larger.

For $u=q^{-k}$ with $k>2$, the Ward ratio is a product of $k-1$ boundary operators. A product of diagonal bounds does not bound the diagonal of a product. The common-similarity argument in [ward-boundary-operator.md](ward-boundary-operator.md) controls that separate issue for fixed $k$. A uniform estimate as $k$ grows, or for independent $q,u$ on the full torus, still requires additional cancellation.
