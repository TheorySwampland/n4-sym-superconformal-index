# Cubic root Ward diagonal

At $q=u=\omega=e^{2\pi i/3}$, every complete Ward power-sum diagonal is obtained from a regular ordinary realization by one stable elementary Macdonald operator. Its Hall–Littlewood normal form only involves partitions in which each positive part occurs at most twice. This gives an exact generating function for the repeated-$p_1$ diagonal, a rational numerator and denominator of degree $O(\sqrt d)$ for that ordinary realization on degree $d$, and an exponential coefficient bound for repeated $p_1$. The argument below is a new derivation and remains subject to independent review.

## Telescoping curve

Use the notation of [ward-baxter-finite.md](ward-baxter-finite.md), so that $\widehat{\mathsf R}_\xi$ is diagonal in the ordinary Macdonald basis $P_\lambda(q^{-1},u)$ and has the same power-sum diagonal as the modified operator $\mathsf R_\xi$. Its row-boundary operator satisfies

$$
E_zP_\lambda
=\prod_{i\ge1}\frac{1-zq^{\lambda_i}u^{i-1}}{1-zu^{i-1}}P_\lambda.
$$

On the algebraic curve $u=q^{-2}$, the cell eigenvalue telescopes within every row:

$$
\begin{aligned}
R_\lambda(\xi;q,q^{-2})
&=\prod_{i\ge1}\prod_{j=0}^{\lambda_i-1}
\frac{1-\xi q^ju^{i-1}}{1-\xi q^{j-1}u^{i-1}}\\
&=\prod_{i\ge1}
\frac{1-(\xi/q)q^{\lambda_i}u^{i-1}}
{1-(\xi/q)u^{i-1}}.
\end{aligned}
$$

Consequently, as an identity of rational operator entries away from exceptional parameters,

$$
\boxed{\quad
\widehat{\mathsf R}_\xi\big|_{u=q^{-2}}=E_{\xi/q}.
\quad} \tag{1}
$$

The curve passes through $(q,u)=(\omega,\omega)$. The normal form below supplies a regular ordinary realization as the limit of its right side there. The regularity theorem in [ward-gaussian.md](ward-gaussian.md) identifies every power-sum diagonal of that limit with the corresponding complete modified Ward diagonal. The plethystic change of realization is singular at the root, so this does not identify the two full specialized matrices. Below, $\widehat{\mathsf R}_\xi|_{q=u=\omega}$ denotes this ordinary curve limit. No convergence of an infinite Baxter product outside its original chamber is needed for (1).

## Regular normal form

Let $P_\mu(X;t),Q_\mu(X;t)$ denote Hall–Littlewood functions and put

$$
b_\mu(t)=\prod_{r\ge1}(t;t)_{m_r(\mu)},
\qquad Q_\mu(X;t)=b_\mu(t)P_\mu(X;t).
$$

The [Nazarov–Sklyanin normal form, equations (25)–(26)](https://arxiv.org/html/1212.2960v3#S1.SS6), with the parameter inversion used in [ward-baxter-finite.md](ward-baxter-finite.md), is

$$
E_z
=\sum_{k\ge0}
\frac{(-z)^ku^{k(k-1)/2}}{(z;u)_k}
\sum_{\ell(\mu)=k}q^{|\mu|}Q_\mu(X;u)P_\mu^{*_{q^{-1},u}}.
\tag{2}
$$

In each homogeneous degree, only $|\mu|$ up to that degree contributes. The differential adjoint in (2) is obtained by replacing

$$
p_m\longmapsto m\chi_m\partial_{p_m},
\qquad
\chi_m=\frac{1-q^{-m}}{1-u^m}.
$$

On $u=q^{-2}$ one has $\chi_m=(1+q^{-m})^{-1}$. At $q=\omega$ this has the finite value

$$
\chi_m^{(3)}=
\begin{cases}
-\omega^{-m},&3\nmid m,\\
1/2,&3\mid m.
\end{cases}
\tag{3}
$$

Hall–Littlewood $P_\mu$ is polynomial in its parameter. If some $m_r(\mu)\ge3$, then $b_\mu(\omega)=0$ and $Q_\mu(X;\omega)=0$. Such summands therefore vanish in the regular limit of (2); the differential adjoint has no compensating pole. Write

$$
\mathcal P_3=\{\mu:m_r(\mu)\le2\text{ for every }r\ge1\},
\qquad
F_k(z)=\frac{(-z)^k\omega^{k(k-1)/2}}{(z;\omega)_k}.
$$

Taking $z=\omega^2\xi$ gives the exact finite-degree identity

$$
\boxed{\quad
\widehat{\mathsf R}_\xi\big|_{q=u=\omega}
=\sum_{\mu\in\mathcal P_3}
F_{\ell(\mu)}(\omega^2\xi)\,
\omega^{|\mu|}Q_\mu(X;\omega)
P_\mu\!\left(m\chi_m^{(3)}\partial_{p_m};\omega\right).
\quad} \tag{4}
$$

The notation in the last factor means substitution in the power-sum expansion of $P_\mu$, not in an ordinary monomial expansion. Formula (4) retains the complete parameter cancellation before estimating any term.

## Rational degree

Among partitions in $\mathcal P_3$ of length $k$, the smallest size is

$$
n_{\min}(k)=\left\lfloor\frac{(k+1)^2}{4}\right\rfloor.
$$

Indeed, one fills the part sizes $1,2,\ldots$ twice each, with one final part if $k$ is odd. Hence the maximum possible length at size at most $d$ is

$$
K_d=\left\lfloor\sqrt{4d+1}-1\right\rfloor\le2\sqrt d.
$$

Every denominator $(z;\omega)_k$ in (4) divides $(z;\omega)_{K_d}$. Its numerator has degree $k$, and multiplication by the quotient of these denominators contributes degree $K_d-k$. Thus

$$
\boxed{\quad
(\omega^2\xi;\omega)_{K_d}
\widehat{\mathsf R}_\xi\big|_{\Lambda_d,q=u=\omega}
\text{ is an operator polynomial of degree at most }K_d.
\quad} \tag{5}
$$

The statement applies to every power-sum diagonal. Each of the three possible finite poles has order at most $\lceil K_d/3\rceil$. Both numerator and denominator degree are therefore $O(\sqrt d)$ for the complete ordinary realization, and hence for every complete Ward power-sum diagonal. No degree bound for the full modified matrix is inferred from the singular plethystic change.

## Exact repeated power formula

Set

$$
D_d(\xi)=[p_1^d]\mathsf R_\xi p_1^d\big|_{q=u=\omega},
\qquad
c_\mu=[p_1^{|\mu|}]P_\mu(X;\omega),
\qquad
(d)_n=\frac{d!}{(d-n)!}.
$$

When the differential operator in (4) acts on $p_1^d$, only its $p_1^n$ coefficient contributes, with $n=|\mu|$. To recover the output coefficient of $p_1^d$, only the $p_1^n$ coefficient of $Q_\mu$ can then contribute. Since $\omega\chi_1^{(3)}=-1$, one obtains

$$
\boxed{\quad
D_d(\xi)
=\sum_{n=0}^d(d)_n(-1)^n
\sum_{\substack{\mu\in\mathcal P_3\\|\mu|=n}}
F_{\ell(\mu)}(\omega^2\xi)\,b_\mu(\omega)c_\mu^2.
\quad} \tag{6}
$$

The empty partition contributes one. The square in this formula is an algebraic square, without complex conjugation. For example, $D_0=1$ and

$$
D_1(\xi)=\frac{1-\xi}{1-\omega^2\xi}.
$$

Summing (6) in the external degree gives the exponential generating function

$$
\boxed{\quad
\sum_{d\ge0}D_d(\xi)\frac{s^d}{d!}
=e^s\sum_{\mu\in\mathcal P_3}
(-s)^{|\mu|}
F_{\ell(\mu)}(\omega^2\xi)\,b_\mu(\omega)c_\mu^2.
\quad} \tag{7}
$$

This identity is initially formal in $s$; the estimate below proves that it is entire in $s$ for every fixed $|\xi|<1$.

## Exponential coefficient bound

Write $\|\cdot\|_\rho$ for the absolute coefficient norm in $\xi$ at $0\le\rho<1$. Define

$$
A_\rho=\max\left(1,\frac{\rho}{\sqrt3(1-\rho)}\right).
$$

Then for every $d\ge0$,

$$
\boxed{\quad
\|D_d\|_\rho
\le
\exp\!\left[
\left(\pi\sqrt{\frac23}+2\log A_\rho\right)\sqrt d
\right]
(1+12e^2)^d.
\quad} \tag{8}
$$

To prove the estimate, use the transformed Hall–Littlewood function

$$
Q'_\mu[X;t]=Q_\mu\!\left[\frac{X}{1-t};t\right]
=\sum_{\lambda\vdash n}K_{\lambda\mu}(t)s_\lambda[X],
\qquad n=|\mu|.
$$

The coefficients $K_{\lambda\mu}(t)$ are nonnegative integral polynomials, by the Lascoux–Schützenberger charge formula; see the proof in [Nelsen and Ram](https://arxiv.org/abs/math/0401298). At $t=1$, $Q'_\mu[X;1]=h_\mu[X]$. Therefore

$$
\left|[p_1^n]Q'_\mu[X;\omega]\right|
\le[p_1^n]h_\mu[X]
=\frac1{\prod_i\mu_i!}.
$$

Undoing the plethystic substitution multiplies this coefficient by $(1-\omega)^n$. For $\mu\in\mathcal P_3$ of length $k$, one has $|b_\mu(\omega)|=3^{k/2}$. Consequently

$$
|b_\mu(\omega)c_\mu^2|
=\frac{|[p_1^n]Q_\mu(X;\omega)|^2}{|b_\mu(\omega)|}
\le\frac{3^{n-k/2}}{\prod_i\mu_i!^2}.
\tag{9}
$$

For $n>0$, the elementary inequality $r!\ge(r/e)^r$ and convexity give

$$
\prod_i\mu_i!^2
\ge e^{-2n}\left(\frac nk\right)^{2n}
\ge\left(\frac{n}{4e^2}\right)^n,
\tag{10}
$$

where the last step uses $k\le2\sqrt n$. Also,

$$
\|F_k(\omega^2\xi)\|_\rho
\le\left(\frac{\rho}{1-\rho}\right)^k.
$$

Combining this inequality with (9)–(10), the contribution of each size-$n$ partition in (6) is at most

$$
(d)_n\left(\frac{12e^2}{n}\right)^nA_\rho^{2\sqrt n}
\le\binom dn(12e^2)^nA_\rho^{2\sqrt d}.
$$

The last inequality uses $n!\le n^n$. The elementary partition bound

$$
p(n)\le\exp\!\left(\pi\sqrt{\frac{2n}{3}}\right)
$$

follows by bounding the logarithm of Euler's partition product at $e^{-a}$ by $\pi^2/(6a)$ and optimizing $an+\pi^2/(6a)$. Sum the preceding estimate over $n$, replace $p(n)$ by its bound at $d$, and use the binomial theorem. This proves (8).

For any fixed $\rho<1$, the subexponential factor in (8) can be absorbed into a degree-exponential constant. The estimate concerns the exact cubic specialization and the full fugacity series. It does not by itself control independent complex $q,u$ coefficient norms in a neighborhood of that root.
