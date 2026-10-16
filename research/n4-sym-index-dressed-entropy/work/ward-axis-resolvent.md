# Jing divided power on the Hall–Littlewood axis

At $u=0$, the complete Ward ratio is a polynomial in both $q$ and the fugacity $\xi$ on every fixed homogeneous degree. Jing's zero mode gives an exact divided-power formula, with removable apparent poles at every root of unity. At the endpoint $q=1$, the original ratio is the algebra automorphism $h_n\mapsto(1-\xi)h_n$, and its $p_\nu$ diagonal is exactly $(1-\xi)^{\ell(\nu)}$. The bound uniform on $|q|\le1$ now follows from the companion [all-mode Hall–Littlewood theorem](ward-hall-allmode.md) by exact parameter exchange. The Jing calculation below supplies a separate operator formula, but does not independently prove that norm bound. These new derivations have not undergone independent review.

## Operator convention

Work first over $\mathbb Q(q)$, with $\Lambda_d$ the degree-$d$ symmetric functions. At $u=0$, write

$$
\mathsf R_\xi\widetilde H_\lambda[X;q,0]
=(\xi;q)_{\lambda_1}\widetilde H_\lambda[X;q,0],
\qquad
(\xi;q)_r=\prod_{j=0}^{r-1}(1-\xi q^j).
$$

The modified-Macdonald zero mode is

$$
D_0(q)f[X]
=\operatorname{CT}_z\Omega[-zX]
f\!\left[X+\frac{1-q}{z}\right],
\qquad
D_0(q)\widetilde H_\lambda=q^{\lambda_1}\widetilde H_\lambda.
$$

Let $Jp_m=-p_m$ and put $B_0(q)=JD_0(q)J$ and $\widehat{\mathsf R}_\xi=J\mathsf R_\xi J$. Thus

$$
B_0(q)f[X]
=\operatorname{CT}_z\Omega[zX]
f\!\left[X+\frac{q-1}{z}\right].
$$

Here $q-1$ is a virtual alphabet: $p_m[q-1]=q^m-1$. With the ordinary Bernstein modes

$$
\mathcal B(z)=\Omega[zX]T_{-1/z}
=\sum_{n\in\mathbb Z}\mathcal B_nz^n,
$$

the exact finite identity on $\Lambda_d$ is

$$
B_0(q)=\sum_{n=0}^d q^n\mathcal B_nh_n^\perp.
$$

This is the $q$-Bernstein convention in [Bartlett–Warnaar, Section 3.1](https://people.smp.uq.edu.au/OleWarnaar/pubs/BW.pdf), following Jing. In particular, $B_0(q)|_{\Lambda_d}$ has polynomial matrix entries of degree at most $d$. The diagonal conjugation $J$ leaves every power-sum matrix diagonal unchanged.

## Exact divided power

The finite $q$-binomial theorem gives, for $0\le k\le d$,

$$
\boxed{
[\xi^k]\widehat{\mathsf R}_\xi
=\frac{\prod_{j=0}^{k-1}(B_0(q)-q^j)}{(q;q)_k}
\quad\text{on }\Lambda_d.
}
$$

Indeed, on an eigenvector with eigenvalue $q^r$, the right side is

$$
\frac{\prod_{j=0}^{k-1}(q^r-q^j)}{(q;q)_k}
=(-1)^kq^{\binom{k}{2}}{r\brack k}_q
=[\xi^k](\xi;q)_r.
$$

It vanishes for $k>r$, so the complete fugacity series truncates at $k=d$. This statement is initially an equality of matrices over $\mathbb Q(q)$; it does not mean that the scalar denominators may be bounded separately near roots of unity.

In fact, each matrix entry of the divided power is a polynomial in $q$. To see the cancellation without estimating its size, use

$$
\widetilde H_\lambda[X;q,0]
=q^{n(\lambda')}Q'_{\lambda'}[X;q^{-1}].
$$

This follows from the modified Hall–Littlewood specialization and the $q,t$ transpose symmetry. The specialization is recorded in [Blasiak–Haiman–Morse–Pun–Seelinger, equation (5)](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/raising-operator-formula-for-macdonald-polynomials/55EA8BBC411F28719611D8D5207BD4DA). The transition matrix from $Q'_\mu$ to Schur functions is unitriangular over $\mathbb Z[q^{-1}]$. Consequently the modified-Macdonald transition matrix, and its inverse, have Laurent-polynomial entries in $q$. The spectral formula therefore makes each coefficient of $\mathsf R_\xi$ Laurent polynomial. The divided-power expression is regular at $q=0$, because $(q;q)_k|_{q=0}=1$. Hence no negative power remains.

Moreover,

$$
\boxed{
\deg_q[\xi^k]\mathsf R_\xi|_{\Lambda_d}
\le kd-\frac{k(k+1)}2
\le\frac{d(d-1)}2.
}
$$

The first inequality follows by dividing the degree-$\le kd$ numerator by the degree-$k(k+1)/2$ polynomial $(q;q)_k$. Thus all root-of-unity singularities in the displayed quotient are removable. This algebraic cancellation alone supplies no uniform estimate for the coefficients of the quotient.

## Finite normal ordering

Let

$$
\mathcal V_q(z)=\Omega[zX]T_{(q-1)/z}.
$$

Commuting an annihilation factor past a creation factor gives

$$
\mathcal V_q(z_i)\mathcal V_q(z_j)
=\frac{1-z_j/z_i}{1-qz_j/z_i}
:\mathcal V_q(z_i)\mathcal V_q(z_j):.
$$

Therefore every ordinary power has the exact formula

$$
B_0(q)^r f[X]
=\operatorname{CT}_{z_1,\ldots,z_r}
\left[
\prod_{i<j}\frac{1-z_j/z_i}{1-qz_j/z_i}
\right]
\Omega\!\left[X\sum_i z_i\right]
f\!\left[X+(q-1)\sum_i z_i^{-1}\right].
$$

Each denominator is expanded in nonnegative powers of $z_j/z_i$ for $i<j$. On a polynomial input of degree $d$, this constant term is finite. Creation and annihilation have equal total degree at most $d$; across any initial segment of the ordered variables, the sum of the nonnegative kernel exponents crossing the segment is at most $d$. Thus no individual kernel exponent exceeds $d$.

This formula preserves the cancellations inside $B_0(q)^r$. Combining it with the divided-power formula is exact, but leaves cancellations between different values of $r$. Taking absolute values before this combination does not eliminate $(q;q)_k$ and does not prove the desired unit-circle estimate.

## Endpoint at one

Since $B_0(1)=1$, define the polynomial matrix

$$
A(q)=\frac{B_0(q)-1}{q-1}.
$$

Differentiating the vertex expression at $q=1$ gives

$$
A(1)=\sum_{m\ge1}h_mp_m^\perp
=\sum_{m\ge1}m h_m\frac{\partial}{\partial p_m}.
$$

The sum is finite on each polynomial. It is a derivation. For $H(z)=\sum_{n\ge0}h_nz^n=\Omega[zX]$,

$$
A(1)H(z)=H(z)(H(z)-1).
$$

Since $H(z)^{-1}=E(-z)$, this is equivalent to $A(1)e_n=e_n$ for every $n\ge1$. Thus $A(1)$ is the Euler derivation in the elementary generators.

Writing $[j]_q=(q^j-1)/(q-1)$ in the divided power and then setting $q=1$ yields

$$
[\xi^k]\widehat{\mathsf R}_\xi\big|_{q=1}
=\frac{(-1)^k}{k!}
\prod_{j=0}^{k-1}(A(1)-j).
$$

It follows on the whole polynomial ring that

$$
\boxed{
\widehat{\mathsf R}_\xi\big|_{q=1}:
e_n\longmapsto(1-\xi)e_n,
\qquad
\mathsf R_\xi\big|_{q=1}:
h_n\longmapsto(1-\xi)h_n.
}
$$

The two formulas differ by $J$; indeed $Je_n=(-1)^nh_n$. In the Jing frame the equivalent generating-function formula is

$$
\widehat{\mathsf R}_\xi H(z)
=\frac{H(z)}{1+\xi(H(z)-1)}.
$$

In the original frame, $\mathsf R_\xi H(z)=1+(1-\xi)(H(z)-1)$. Taking its logarithm shows that $\mathsf R_\xi p_m$ is $(1-\xi)p_m$ plus terms indexed by proper refinements of the one-part partition $(m)$. Multiplicativity then gives

$$
\boxed{
[p_\nu]\mathsf R_\xi p_\nu\big|_{q=1,u=0}
=(1-\xi)^{\ell(\nu)}.
}
$$

For the absolute fugacity coefficient norm $\|\sum_k a_k\xi^k\|_\rho=\sum_k|a_k|\rho^k$,

$$
\left\|[p_\nu]\mathsf R_\xi p_\nu\big|_{q=1,u=0}\right\|_\rho
=(1+\rho)^{\ell(\nu)}
\le(1+\rho)^{|\nu|}.
$$

This is an exact statement for the complete fugacity polynomial, for every $\rho\ge0$.

## Boundary estimate and route limitation

The exact transpose symmetry of modified Macdonald polynomials and of the cell product is

$$
\widetilde H_\lambda[X;q,u]
=\widetilde H_{\lambda'}[X;u,q],
\qquad
R_\lambda(\xi;q,u)=R_{\lambda'}(\xi;u,q).
$$

Relabeling the common eigenbasis therefore gives the operator identity $\mathsf R_\xi(q,u)=\mathsf R_\xi(u,q)$, and hence $d_\nu(\xi;q,0)=d_\nu(\xi;0,q)$. The all-mode theorem in [ward-hall-allmode.md](ward-hall-allmode.md), with its universal constant $C=2048$, thus proves

$$
\sup_{|q|\le1}
\sum_{k=0}^d\rho^k
\left|[\xi^kp_\nu]\mathsf R_\xi p_\nu\right|
\le[2C^2(1+\rho)]^d,
\qquad \nu\vdash d.
$$

The same theorem gives the joint coefficient estimate

$$
\sum_{j,k\ge0}|[q^j\xi^k]d_\nu(\xi;q,0)|\rho^k
\le
\sqrt{(d+1)\left(1+\binom d2\right)}
[2C^2(1+\rho)]^d.
$$

Its polynomial factor comes from the degree bounds above and Parseval followed by Cauchy–Schwarz. This settles the uniform axis diagonal bound for every cycle type; it does not settle the independent complex $(q,u)$ bound.

The available Jing normal ordering does not independently establish this estimate: it controls powers before the divided-power subtraction, whereas the subtraction is exactly where the cyclotomic denominators cancel. The endpoint automorphism and polynomial removability alone do not imply a generic unit-circle norm bound.

## Refined Cauchy limitation

The determinant in [Betea–Wheeler–Zinn-Justin, Corollary 2, equation (51)](https://arxiv.org/abs/1405.7035) inserts the weight $(v;q)_{N-\ell(\lambda)}$ in an ordinary Hall–Littlewood Cauchy sum. Its normalized weight at $v=\xi q^{1-N}$ is

$$
\frac{(\xi q^{1-N};q)_{N-\ell(\lambda)}}
{(\xi q^{1-N};q)_N}
=\frac{1}{(\xi;q^{-1})_{\ell(\lambda)}}.
$$

This has the inverse Pochhammer weight. Replacing $q$ by $q^{-1}$ also changes the Hall–Littlewood basis, so the determinant cannot be transferred unchanged to the present complete ratio. It may still be useful after an additional operator transformation, but the displayed identity alone does not supply that transformation or an independent norm proof.
