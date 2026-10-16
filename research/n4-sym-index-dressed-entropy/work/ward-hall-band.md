# Next-to-highest Hall Ward coefficient

At the Hall–Littlewood boundary $q=0$, the next-to-highest grand-fugacity coefficient has a uniform exponential Wiener bound for every power partition. The proof uses its two-dimensional spectral support, the ordinary Hall–Littlewood Pieri rule, and polynomial division after cyclotomic cancellation. It complements the highest-coefficient bound of [ward-hall-coefficient.md](ward-hall-coefficient.md) and does not require a bound on an unweighted Schur operator norm.

## Statement

Use the conventions of [ward-gaussian.md](ward-gaussian.md). Let $\nu=(m_1,\ldots,m_\ell)\vdash h$, where $h\ge2$, and put

$$
z_\nu=\prod_{m\ge1}m^{n_m(\nu)}n_m(\nu)!,
\qquad
d_\nu(\xi;0,u)=[p_\nu]\mathsf R_\xi p_\nu,
\qquad
\|F\|_1=\sum_j|[u^j]F|.
$$

Then

$$
\boxed{\qquad
\left\|[\xi^{h-1}]d_\nu(\xi;0,u)\right\|_1
\le(16h^4+h)3^{h-1}
\le17h^4 3^{h-1}.
\qquad}
\tag{1}
$$

This bound is uniform in the cycle type and at every root of unity. Its contribution to the joint Wiener norm at grand-fugacity radius $\varrho$ is at most $\varrho^{h-1}(16h^4+h)3^{h-1}$.

## Spectral support

At $q=0$,

$$
\mathsf R_\xi\widetilde H_\lambda
=(\xi;u)_{\ell(\lambda)}\widetilde H_\lambda,
\qquad
\mathsf R_\xi=\sum_{k=0}^h(-\xi)^k\Delta_{e_k},
$$

where $\Delta_{e_k}$ has eigenvalue $e_k[1+u+\cdots+u^{\ell(\lambda)-1}]$. Only the two partitions

$$
C=(1^h),\qquad A=(2,1^{h-2})
$$

have length at least $h-1$. Put $t=u^{-1}$ for generic nonzero $u$, and let $P_\lambda(X;t)$ be the ordinary Hall–Littlewood basis. Scalar normalization of a basis vector and a plethystic substitution diagonal in power sums do not change a power-sum projector diagonal. Thus the projector weights may be computed as

$$
W_\lambda(t)=([P_\lambda]p_\nu)([p_\nu]P_\lambda).
\tag{2}
$$

These weights are polynomials in $t$: the transition from the Hall–Littlewood basis to the monomial basis is unitriangular over $\mathbb Q[t]$, and its inverse in each finite homogeneous degree is also polynomial. This observation establishes polynomiality before any division estimate is applied.

Write

$$
\phi_j(t)=\prod_{a=1}^j(1-t^a),
\qquad
[j]_t=1+t+\cdots+t^{j-1},
\qquad
r=n_1(\nu).
$$

The column projector has weight

$$
W_C(t)=\frac{\phi_h(t)}{z_\nu\prod_{j=1}^\ell(1-t^{m_j})}.
\tag{3}
$$

The direct factor matching in [ward-hall-coefficient.md](ward-hall-coefficient.md) proves

$$
\deg W_C=\binom h2,
\qquad
\|W_C\|_1\le3^{h-1}.
\tag{4}
$$

The Hall–Littlewood Pieri rule gives

$$
p_1 e_{h-1}=P_A+[h]_t e_h,
\qquad
P_A=p_1e_{h-1}-[h]_t e_h.
\tag{5}
$$

Indeed, adding a box to the column either extends one row, with coefficient one, or creates its $h$th row, with coefficient $[h]_t$. Since $[p_\nu]e_h=(-1)^{h-\ell}/z_\nu$, equation (5) yields

$$
[p_\nu]P_A
=\frac{(-1)^{h-\ell}}{z_\nu}(r-[h]_t).
\tag{6}
$$

When $r>0$, the factor $r$ comes from $z_\nu/z_{\nu\setminus1}=r$; when $r=0$, the $p_1e_{h-1}$ coefficient vanishes.

Under the Hall–Littlewood scalar product,

$$
\langle p_\nu,p_\nu\rangle_t
=\frac{z_\nu}{\prod_j(1-t^{m_j})},
\qquad
\langle P_\lambda,P_\lambda\rangle_t=b_\lambda(t)^{-1},
\qquad
b_\lambda(t)=\prod_i\phi_{n_i(\lambda)}(t).
$$

Consequently

$$
W_\lambda(t)
=\frac{z_\nu b_\lambda(t)}{\prod_j(1-t^{m_j})}
\bigl([p_\nu]P_\lambda\bigr)^2.
$$

Here $b_C=\phi_h$ and $b_A=(1-t)\phi_{h-2}$. In particular,

$$
\boxed{\qquad
W_A(t)
=\frac{(1-t)\phi_{h-2}(t)(r-[h]_t)^2}
{z_\nu\prod_j(1-t^{m_j})}
=\frac{(1-t)(r-[h]_t)^2W_C(t)}
{(1-t^{h-1})(1-t^h)}.
\qquad}
\tag{7}
$$

Equation (2) already proves that the full quotient in (7) is polynomial, including when the two displayed denominator factors have common roots.

## Polynomial division bound

For polynomials $f=(1-t^L)g$, with $L\ge1$, one has

$$
\boxed{\qquad
\|g\|_1\le\frac1L\|t\partial_t f\|_1
\le\frac{\deg f}{L}\|f\|_1.
\qquad}
\tag{8}
$$

To prove it, fix a residue $0\le a<L$ and write $f_{a+jL}=[t^{a+jL}]f$, and similarly for $g$. The coefficient relation is $f_{a+jL}=g_{a+jL}-g_{a+(j-1)L}$, with the latter coefficient zero for $j=0$. Finite support gives $\sum_{j\ge0}f_{a+jL}=0$, so

$$
g_{a+jL}=-\sum_{i>j}f_{a+iL}.
$$

Therefore

$$
\sum_{j\ge0}|g_{a+jL}|
\le\sum_{i\ge1}i|f_{a+iL}|
\le\frac1L\sum_{i\ge0}(a+iL)|f_{a+iL}|.
$$

Summing over the residues proves the first inequality in (8); the second follows coefficientwise. The zero polynomial case is immediate.

Apply this estimate to

$$
F(t)=(1-t)(r-[h]_t)^2W_C(t).
$$

Because $0\le r\le h$ and $\|[h]_t\|_1=h$, equation (4) gives

$$
\|F\|_1\le2(r+h)^2\|W_C\|_1
\le8h^2 3^{h-1},
\qquad
\deg F\le D:=\binom h2+2h-1.
\tag{9}
$$

Polynomiality in (7) implies that $F$ is divisible by the product $(1-t^{h-1})(1-t^h)$. The first quotient $F/(1-t^{h-1})$ is therefore polynomial and still divisible by $1-t^h$. Two successive applications of (8) yield

$$
\|W_A\|_1
\le\frac{D}{h-1}\frac{D-(h-1)}h\|F\|_1.
$$

For $h\ge2$,

$$
\frac{D}{h-1}=\frac{h+4}2+\frac1{h-1}\le2h,
\qquad
\frac{D-(h-1)}h=\frac{h+1}2\le h.
$$

It follows that

$$
\boxed{\qquad
\|W_A\|_1\le16h^4 3^{h-1}.
\qquad}
\tag{10}
$$

This proof bounds polynomial coefficients after exact cancellation and does not estimate the reciprocal of a small number on the unit circle.

## Ward coefficient

The two nonzero eigenvalues of $\Delta_{e_{h-1}}$ are

$$
e_{h-1}[1+u+\cdots+u^{h-2}]
=u^{\binom{h-1}2},
\qquad
e_{h-1}[1+u+\cdots+u^{h-1}]
=u^{\binom{h-1}2}[h]_u.
$$

Hence the exact next-to-highest coefficient is

$$
\boxed{\qquad
[\xi^{h-1}]d_\nu(\xi;0,u)
=(-1)^{h-1}u^{\binom{h-1}2}
\left(W_A(u^{-1})+[h]_uW_C(u^{-1})\right).
\qquad}
\tag{11}
$$

Inversion of the variable and multiplication by a monomial preserve the Laurent Wiener norm, while $\|[h]_u\|_1=h$. Combining (4), (10), and (11) proves (1). Regularity of the Ward operator, established in [ward-gaussian.md](ward-gaussian.md), ensures that the Laurent expression in (11) is a polynomial in $u$; cancellation of the negative powers does not increase its norm.

## Scope

The result controls an entire coefficient band for unrestricted mixed cycles, independently of any estimate for the full Ward diagonal. Its polynomial prefactor can be absorbed into a fixed exponential constant. The argument suggests extending the finite spectral support calculation to coefficients $[\xi^{h-r}]$ with fixed defect $r$, but no uniform result for growing defect follows from this note. Every assertion here concerns $q=0$ only and awaits independent review.
