# Power sum operator bound at the stationary boundary

At $u=1$, the complete Ward ratio has an exponential operator bound in the unweighted power-sum basis, jointly in the remaining Macdonald parameter $q$ and the grand fugacity $\xi$. This controls every matrix column, rather than only the diagonals in the stationary trace identity. The proof uses multiplicativity of the specialized modified Macdonald basis and cancels every $1-q^m$ denominator before taking absolute values. This is a special boundary result: [ward-power-obstruction.md](ward-power-obstruction.md) proves that a full-column exponential bound fails at $q=u=0$. The derivation remains subject to independent review.

## Statement

Use the Ward operator from [ward-gaussian.md](ward-gaussian.md),

$$
\mathsf R_\xi\widetilde H_\lambda
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}
{1-\xi q^ju^i}\widetilde H_\lambda.
$$

For a power-sum-valued series $F=\sum_{\mu,a,b}c_{\mu,a,b}p_\mu q^a\xi^b$, define

$$
\|F\|_{p,1;\rho}
=\sum_{\mu,a,b}|c_{\mu,a,b}|\rho^b,
\qquad 0\le\rho<1.
$$

Every $p_\mu$ has weight one. In particular, the norm contains no factor $z_\mu$, $z_\mu^{1/2}$, or $z_\mu^{-1}$. The coefficient ring uses nonnegative powers of $q,\xi$.

For every partition $\nu\vdash h$,

$$
\boxed{\qquad
\|\mathsf R_\xi(q,1)p_\nu\|_{p,1;\rho}
\le C(\rho)^h,
\qquad
C(\rho)=\frac{8(1+\rho)}{(1-\rho)^2}.
\qquad}
\tag{1}
$$

Equivalently, the induced column-sum norm on degree $h$ satisfies

$$
\max_{\nu\vdash h}\sum_{\mu\vdash h}
\bigl\|[p_\mu]\mathsf R_\xi(q,1)p_\nu\bigr\|_{q,1;\rho}
\le C(\rho)^h.
$$

The exact parameter exchange $\mathsf R_\xi(q,u)=\mathsf R_\xi(u,q)$ gives the same assertion at $q=1$ with the remaining parameter $u$.

## Multiplicative specialization

At generic $q$, the specialization of the modified Macdonald basis is

$$
\widetilde H_\lambda[X;q,1]
=\prod_i(q;q)_{\lambda_i}
h_{\lambda_i}\!\left[\frac{X}{1-q}\right].
\tag{2}
$$

This is the multiplicative specialization in [Bergeron, equation (3.3)](https://bergeron.math.uqam.ca/wp-content/uploads/2022/08/AIM_notes.pdf), together with $h_n[1/(1-q)]=(q;q)_n^{-1}$.

The cell product telescopes separately along each row:

$$
R_\lambda(\xi;q,1)
=\prod_i\frac{1-\xi}{1-\xi q^{\lambda_i}}.
$$

Thus $\mathsf R_\xi(q,1)$ is an algebra homomorphism, determined by

$$
\mathsf R_\xi h_n\!\left[\frac{X}{1-q}\right]
=\frac{1-\xi}{1-\xi q^n}
h_n\!\left[\frac{X}{1-q}\right]
\quad(n\ge1),
\qquad \mathsf R_\xi1=1.
\tag{3}
$$

The identity is first over $\mathbb Q(q)[[\xi]]$. The denominator-free formula below extends its action to every $|q|\le1$.

Put

$$
H(z)=\sum_{n\ge0}h_n\!\left[\frac{X}{1-q}\right]z^n
=\exp\left(\sum_{m\ge1}\frac{p_mz^m}{m(1-q^m)}\right).
$$

Expanding the scalar denominator in (3), including its constant term at $n=0$, gives

$$
\mathsf R_\xi H(z)
=(1-\xi)\sum_{K\ge0}\xi^K H(q^Kz).
\tag{4}
$$

The quotient by $H(z)$ cancels the cyclotomic denominators. With

$$
[K]_w=1+w+\cdots+w^{K-1},\qquad[0]_w=0,
$$

define

$$
\boxed{\qquad
B(z)=\frac{\mathsf R_\xi H(z)}{H(z)}
=(1-\xi)\sum_{K\ge0}\xi^K
\exp\left(-\sum_{m\ge1}\frac{p_m[K]_{q^m}z^m}{m}\right).
\qquad}
\tag{5}
$$

Every coefficient in $z,\xi$ on the right is polynomial in $q$. Since $B(0)=1$, its formal logarithm is well defined. Multiplicativity and (4) imply

$$
\boxed{\qquad
\mathsf R_\xi p_n
=p_n+n(1-q^n)[z^n]\log B(z).
\qquad}
\tag{6}
$$

Equations (5)–(6) give the cancellation needed for the joint coefficient estimate. Estimating $H$ itself on $|q|=1$ would not give a finite bound.

## Banach algebra estimate

Adjoin the variable $z$ to the preceding coefficient norm, with radius $r\in(0,1)$. Thus

$$
\left\|\sum_{j\ge0}F_jz^j\right\|_r
=\sum_{j\ge0}\|F_j\|_{p,1;\rho}r^j.
$$

Multiplication is submultiplicative. Since $\|[K]_{q^m}\|_{q,1}=K$, the exponent in the $K$th summand of (5) has norm at most

$$
K\sum_{m\ge1}\frac{r^m}{m}=-K\log(1-r).
$$

Therefore

$$
\left\|
\exp\left(-\sum_{m\ge1}\frac{p_m[K]_{q^m}z^m}{m}\right)-1
\right\|_r
\le(1-r)^{-K}-1.
$$

The exact identity $(1-\xi)\sum_{K\ge0}\xi^K=1$ gives

$$
B(z)-1=(1-\xi)\sum_{K\ge1}\xi^K
\left[
\exp\left(-\sum_{m\ge1}\frac{p_m[K]_{q^m}z^m}{m}\right)-1
\right].
$$

For $r<1-\rho$, summing the geometric series yields

$$
\begin{aligned}
\|B-1\|_r
&\le(1+\rho)\sum_{K\ge1}\rho^K
\bigl((1-r)^{-K}-1\bigr)\\
&=\frac{(1+\rho)\rho r}
{(1-\rho)(1-\rho-r)}.
\end{aligned}
\tag{7}
$$

Choose

$$
r=\frac{(1-\rho)^2}{4(1+\rho)}.
\tag{8}
$$

Then $r\le(1-\rho)/4$, so (7) is at most $\rho/3\le1/3$. Consequently the logarithm converges absolutely in this Banach algebra and

$$
\|\log B\|_r
\le\sum_{j\ge1}\frac{\|B-1\|_r^j}{j}
\le\log(3/2)<\frac12.
$$

By coefficient extraction and $\|1-q^n\|_{q,1}=2$, equation (6) now gives

$$
\|\mathsf R_\xi p_n\|_{p,1;\rho}
\le1+2n r^{-n}\log(3/2)
\le1+n r^{-n}
\le(2/r)^n.
\tag{9}
$$

The last inequality uses $r\le1$ and $n+1\le2^n$ for $n\ge1$. For $\nu=(\nu_1,\ldots,\nu_\ell)$, multiplicativity and submultiplicativity give

$$
\|\mathsf R_\xi p_\nu\|_{p,1;\rho}
\le\prod_{i=1}^{\ell}\|\mathsf R_\xi p_{\nu_i}\|_{p,1;\rho}
\le(2/r)^{|\nu|},
$$

which is (1).

## Diagonal and endpoint

Equation (6) expresses $\mathsf R_\xi p_n$ as a sum of $p_n$ and its proper refinements. Its coefficient on $p_n$ can be read from the term of (5) linear in $p_n$. The identity

$$
(1-\xi)\sum_{K\ge0}\xi^K[K]_{q^n}
=\frac{\xi}{1-\xi q^n}
$$

gives

$$
[p_n]\mathsf R_\xi p_n
=\frac{1-\xi}{1-\xi q^n}.
$$

A proper refinement increases the number of power-sum factors, so multiplicativity implies the known stationary diagonal

$$
[p_\nu]\mathsf R_\xi(q,1)p_\nu
=\prod_{m\in\nu}\frac{1-\xi}{1-\xi q^m}.
$$

The column bound is stronger than this diagonal identity because it also controls every refinement coefficient. At $q=1$, (5) remains absolutely convergent in the chosen Banach algebra and the factor $1-q^n$ in (6) vanishes. Hence the complete operator satisfies

$$
\mathsf R_\xi(1,1)=I.
$$

## Limitation of the operator norm

The multiplicative specialization (2) is the feature that lets a bound for one generator control every input partition. For independent $q,u$, the modified Macdonald basis is not multiplicative. More decisively, [ward-power-obstruction.md](ward-power-obstruction.md) proves superexponential growth of complete unweighted power-sum columns already at $q=u=0$. A single vertex bound such as $\|D_0|_{\Lambda_h}\|\le5^h$ therefore cannot be upgraded to a degree-exponential bound for the complete ratio throughout the bidisc. The remaining independent-parameter problem must retain the matching diagonal or use a different sufficient estimate that avoids this full-column obstruction.
