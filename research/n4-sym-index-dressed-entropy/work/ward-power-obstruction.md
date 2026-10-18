# Power sum column obstruction at the origin

The complete Ward ratio does not admit a degree-exponential operator norm in the unweighted power-sum basis, even at $q=u=0$. The obstruction concerns complete matrix columns and leaves the desired matching power-sum diagonal estimate open. It also shows that the stationary boundary theorem in [ward-power-stationary.md](ward-power-stationary.md) cannot extend to a full operator norm throughout the parameter bidisc. The argument below is an exact character estimate followed by a normal-order inversion; it does not rely on a numerical asymptotic. The result remains subject to independent review.

## Statement

For a homogeneous symmetric function $f=\sum_{\mu\vdash k}a_\mu p_\mu$, write

$$
\|f\|_p=\sum_{\mu\vdash k}|a_\mu|.
$$

Every power-sum monomial has weight one. For a fixed $0<\rho<1$, define the complete fugacity coefficient norm

$$
T_k(\rho)
=\sum_{j\ge0}\rho^j
\bigl\|[\xi^j]\mathsf R_\xi(0,0)p_1^k\bigr\|_p,
\qquad
M_h(\rho)=\max_{0\le k\le h}T_k(\rho).
$$

The sum in $T_k$ is finite. Put

$$
B_a(h)=\binom{h+a-1}{h}.
$$

For every integer $N\ge1$ and $h\ge0$,

$$
\boxed{\qquad
M_h(\rho)
\ge
\frac{\rho^N N^h}
{2^h(N!)^2B_{N^2}(h)^{3/2}B_{N^4}(h)^{1/2}}.
\qquad}
\tag{1}
$$

In particular, along $h=N^4$,

$$
\boxed{\qquad
\log M_h(\rho)
\ge\frac h4\log h-2h\log2
-O(\sqrt h\log h)+h^{1/4}\log\rho.
\qquad}
\tag{2}
$$

Consequently no constant $C(\rho)$ can satisfy

$$
\|\mathsf R_\xi(0,0)p_\nu\|_{p;\rho}
\le C(\rho)^{|\nu|}
\quad\text{for all partitions }\nu.
$$

The repeated single-cycle inputs $p_1^k$ already violate such a bound. Equation (2) is a bound for the maximum over $k\le h$; it does not assert the same lower bound for each individual degree $h$.

## Schur projection as a character norm

Let $P_{\le N}$ be the linear projection onto the Schur functions with at most $N$ rows. For fixed degree $h$, define a class function on the symmetric group $S_h$ by

$$
F_N(g)
=\sum_{\substack{\lambda\vdash h\\\ell(\lambda)\le N}}
f^\lambda\chi^\lambda(g),
$$

where $f^\lambda=\chi^\lambda(1)$ is the dimension of the irreducible representation. All group expectations below use the uniform probability measure on $S_h$.

The Frobenius formula and $p_1^h=\sum_{\lambda\vdash h}f^\lambda s_\lambda$ give

$$
P_{\le N}p_1^h
=\sum_{\mu\vdash h}\frac{F_N(\mu)}{z_\mu}p_\mu.
$$

A conjugacy class of cycle type $\mu$ has probability $1/z_\mu$. Hence

$$
\|P_{\le N}p_1^h\|_p
=\mathbb E|F_N|
=\|F_N\|_{L^1(S_h)}.
\tag{3}
$$

## Second moment lower bound

Put $d_\lambda=s_\lambda(1^N)$. Evaluating $p_1^h=\sum f^\lambda s_\lambda$ on the alphabet of $N$ ones gives

$$
N^h=\sum_{\ell(\lambda)\le N}f^\lambda d_\lambda.
$$

The Cauchy identity gives the exact generating series

$$
\sum_{h\ge0}z^h
\sum_{\substack{\lambda\vdash h\\\ell(\lambda)\le N}}d_\lambda^2
=(1-z)^{-N^2},
$$

and therefore $\sum d_\lambda^2=B_{N^2}(h)$. Character orthogonality and Cauchy–Schwarz imply

$$
\boxed{\qquad
\|F_N\|_2^2
=\sum_{\ell(\lambda)\le N}(f^\lambda)^2
\ge\frac{N^{2h}}{B_{N^2}(h)}.
\qquad}
\tag{4}
$$

## Fourth moment upper bound

For a permutation $g$, let $c(g)$ denote its number of cycles. If $\ell(\lambda)\le N$, the Frobenius coefficient formula gives

$$
\chi^\lambda(g)
=[x_1^{\lambda_1+N-1}\cdots x_N^{\lambda_N}]
\det(x_i^{N-j})_{i,j=1}^N\,p_{\operatorname{type}(g)}(x_1,\ldots,x_N).
$$

The determinant has $N!$ signed monomials. Each power sum has nonnegative coefficients and value $N$ at $(1,\ldots,1)$, so the coefficient sum of their product is $N^{c(g)}$. Thus

$$
|\chi^\lambda(g)|\le N!N^{c(g)}.
\tag{5}
$$

Every $d_\lambda$ is a positive integer for $\ell(\lambda)\le N$. Consequently $\sum f^\lambda\le N^h$, and (5) gives

$$
|F_N(g)|\le N!N^{h+c(g)}.
$$

The elementary cycle-count identity

$$
\mathbb E a^{c(g)}
=\frac{a(a+1)\cdots(a+h-1)}{h!}
=B_a(h)
$$

follows, for example, by inserting the largest label into an existing cycle or making it a new singleton. Applying it with $a=N^4$ proves

$$
\boxed{\qquad
\|F_N\|_4^4
\le(N!)^4N^{4h}B_{N^4}(h).
\qquad}
\tag{6}
$$

Hölder interpolation gives $\|F_N\|_2\le\|F_N\|_1^{1/3}\|F_N\|_4^{2/3}$. Combining (3), (4), and (6) yields

$$
\boxed{\qquad
\|P_{\le N}p_1^h\|_p
\ge
\frac{N^h}
{(N!)^2B_{N^2}(h)^{3/2}B_{N^4}(h)^{1/2}}.
\qquad}
\tag{7}
$$

This is a lower bound on a Schur projection. The next step is needed to transfer it to the Ward operator; the two operators are not the same.

## Normal order inversion

At $q=u=0$, [ward-baxter-finite.md](ward-baxter-finite.md) gives

$$
\mathsf R_\xi=(1-\xi)(1-\xi D_0)^{-1}.
$$

Set $A_N=D_0^N$, including $A_0=I$. Then

$$
\mathsf R_\xi=(1-\xi)\sum_{N\ge0}\xi^NA_N.
\tag{8}
$$

The normally ordered constant-term formula from [ward-gaussian.md](ward-gaussian.md) specializes to

$$
A_N=
\frac1{N!}\operatorname{CT}_{z_1,\ldots,z_N}
\prod_{i\ne j}(1-z_i/z_j)
\exp\left(-\sum_{m\ge1}\frac{p_m(z)p_m(X)}m\right)
\exp\left(\sum_{m\ge1}p_m(z^{-1})\partial_{p_m(X)}\right).
$$

Expand the creation factor by the dual Cauchy identity and the translation factor by the Schur coproduct. Finite-variable Schur orthogonality gives the exact finite identity on every homogeneous degree,

$$
\boxed{\qquad
A_N
=\sum_{\ell(\lambda)\le N}
(-1)^{|\lambda|}s_{\lambda'}s_\lambda^\perp.
\qquad}
\tag{9}
$$

Here $s_\lambda^\perp$ is the Hall adjoint of multiplication by $s_\lambda$, and $\omega s_\lambda=s_{\lambda'}$. Applying (9) to $e^{tp_1}$ gives

$$
A_Ne^{tp_1}
=e^{tp_1}\sum_{h\ge0}\frac{(-t)^h}{h!}
\omega P_{\le N}p_1^h,
\tag{10}
$$

because $s_\lambda^\perp e^{tp_1}=f^\lambda t^{|\lambda|}e^{tp_1}/|\lambda|!$. Multiplying by $e^{-tp_1}$ and extracting $t^h$ yields

$$
(-1)^h\omega P_{\le N}p_1^h
=\sum_{k=0}^h\binom hk(-p_1)^{h-k}A_Np_1^k.
\tag{11}
$$

The involution $\omega$ is a sign on every power-sum monomial, while multiplication by a power of $p_1$ preserves the unweighted coefficient norm. Therefore

$$
\|P_{\le N}p_1^h\|_p
\le\sum_{k=0}^h\binom hk\|A_Np_1^k\|_p.
\tag{12}
$$

Writing $R_j=[\xi^j]\mathsf R_\xi$, equation (8) gives $A_N=\sum_{j=0}^NR_j$. Since $0<\rho<1$,

$$
\|A_Np_1^k\|_p
\le\sum_{j=0}^N\|R_jp_1^k\|_p
\le\rho^{-N}T_k(\rho).
$$

Consequently (12) implies

$$
M_h(\rho)
\ge\rho^N2^{-h}\|P_{\le N}p_1^h\|_p.
\tag{13}
$$

Combining (7) with (13) proves (1).

## Growth rate and scope

Take $h=N^4$. Then

$$
B_{N^4}(h)=\binom{2h-1}{h}\le4^h,
$$

while

$$
\log B_{N^2}(h)=O(\sqrt h\log h),
\qquad
\log(N!)=O(h^{1/4}\log h).
$$

Substitution in (1) gives (2). If every $T_k(\rho)$ were bounded by $C(\rho)^k$, then $M_h(\rho)\le\max(1,C(\rho))^h$, contradicting (2). This also produces an unbounded sequence of individual degrees $k$ with superexponential column growth, although the proof locates them through the maximum over $k\le h$.

Every joint coefficient norm in $q,u$ dominates its $q^0u^0$ contribution. Thus the obstruction also rules out a full-column estimate $A(\rho,Q,U)K(\rho)^h$ with finite degree-independent prefactor $A$, even at fixed strict parameter radii $Q,U<1$.

The argument does not claim superexponential growth for a prescribed off-diagonal entry such as $[p_2^{h/2}]\mathsf R_\xi p_1^h$. It proves growth of the sum of the absolute coefficients in a column. Nor does it obstruct the matching diagonal: the origin theorem in [ward-baxter-finite.md](ward-baxter-finite.md) still gives

$$
\bigl\|[p_\nu]\mathsf R_\xi(0,0)p_\nu\bigr\|_\rho
\le\frac{1+\rho}{1-\rho},
$$

uniformly in $\nu$. The contrast precisely rules out replacing the desired diagonal estimate by a uniform exponential bound on the whole unweighted power-sum operator.
