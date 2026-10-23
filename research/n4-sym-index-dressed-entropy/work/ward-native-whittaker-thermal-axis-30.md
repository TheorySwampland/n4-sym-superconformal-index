# Complete Whittaker thermal face

Date: 2026-10-23. On the full native face $u=0$, the paired $p_1$ thermal packet has a joint $(q,h)$ coefficient bound at every strict pair of radii, with a rank-independent common prefactor and a polynomial geometric-gap source base. The original thermal bath and every determinant layer are retained. The proof uses the exact finite $q$-Whittaker forward and reverse hops, whose coefficients become positive after one scalar division per hop. Symmetry gives the same result on $q=0$. This is a codimension-one face theorem; it does not establish the generic native-corner estimate. The derivation awaits separate review.

## Exact finite hop

Use ordinary Macdonald polynomials $P_\nu(X;h,0)$ in $N$ variables, padded to $N$ rows. Their normalized finite Gram coefficient is

$$
g_{N,\nu}(h,0)
=\prod_{i=1}^{N-1}(h;h)_{\nu_i-\nu_{i+1}}.
\tag{1}
$$

Let $M_N$ be multiplication by $p_1$ and $A_N$ its finite bilinear adjoint. For a legal addition $\lambda=\nu+\mathbf1_i$, specialization of [the exact paired Pieri formula](ward-node-paired-pieri-amplification.md) gives

$$
\boxed{
(M_N)_{\lambda\nu}
=\begin{cases}
1,&i=1,\\
1-h^{\nu_{i-1}-\nu_i},&i>1.
\end{cases}
}
\tag{2}
$$

Every exponent in the second line is positive because the addition is legal. Indeed, at $u=0$ only the nearest upper row survives in the Pieri product.

The norm ratio in (1) cancels that upper factor before any estimate. The exact reverse entry is

$$
\boxed{
(A_N)_{\nu\lambda}
=(M_N)_{\lambda\nu}\frac{g_{N,\lambda}}{g_{N,\nu}}
=\begin{cases}
1-h^{\nu_i-\nu_{i+1}+1},&i<N,\\
1,&i=N.
\end{cases}
}
\tag{3}
$$

For $N=1$, both entries are one. Thus every nonzero entry of each complete matrix is either one or $1-h^a$ with an integer $a\ge1$. The finite lower boundary has not been replaced by a stable adjoint.

## Complete bath and positive normalization

The native scalar normalization and density specialize to

$$
W_N(h,0)=1,
\qquad
D_{N,\nu}(h,0)=\frac1{(h;h)_{\nu_N}}.
\tag{4}
$$

Therefore the original thermal packet is exactly

$$
\boxed{
\mathcal S_{N,r}(q,h,0)
=\sum_{\ell(\nu)\le N}
\frac{q^{|\nu|}}{(h;h)_{\nu_N}}
(A_N^rM_N^r)_{\nu\nu}.
}
\tag{5}
$$

Each entry of $M_N/(1-h)$ and $A_N/(1-h)$ has a nonnegative Taylor series: it is either $(1-h)^{-1}$ or $[a]_h=1+h+\cdots+h^{a-1}$. The bath factor in (5) also has nonnegative coefficients. At any fixed thermal degree only finitely many partitions occur, and each matrix word has finite length. It follows, before taking norms, that

$$
\boxed{
\frac{\mathcal S_{N,r}(q,h,0)}{(1-h)^{2r}}
\in\mathbb Z_{\ge0}[[q,h]].
}
\tag{6}
$$

The exponent $2r$ corresponds to all $r$ forward and $r$ reverse hops. It is not replaced by $r$: [the finite source example](ward-native-coxeter-heat-source-30.md) has $\mathcal S_{3,3}(0,h,0)/(1-h)^3=6+h-h^2$.

Fix $0<Q,H<1$, and put

$$
L(H)=\frac{1+H}{1-H}.
\tag{7}
$$

Using (6), the coefficient norm of the complete signed packet obeys

$$
\begin{aligned}
\|\mathcal S_{N,r}(q,h,0)\|_{Q,H}
&\le(1+H)^{2r}
\left\|\frac{\mathcal S_{N,r}}{(1-h)^{2r}}\right\|_{Q,H}\\
&=L(H)^{2r}\mathcal S_{N,r}(Q,H,0).
\end{aligned}
\tag{8}
$$

Equivalently, every factor has $(1+H^a)/(1-H^a)\le L(H)$, and a complete paired path has at most $2r$ nonconstant factors. Equation (6) keeps the positive normalization explicit and avoids any unproved positivity of the original signed packet.

## Positive-real pairing and exact vacuum mass

At real $H\in(0,1)$, the finite Whittaker pairing is positive and multiplication by $p_1$ has operator norm at most $N$. Consequently each normalized state satisfies

$$
0\le(A_N^rM_N^r)_{\nu\nu}(H)
=\frac{\|p_1^rP_\nu\|_{N;H,0}^2}{\|P_\nu\|_{N;H,0}^2}
\le N^{2r}.
\tag{9}
$$

The vacuum mass in (5) is elementary without a bath cutoff. Write $b=\nu_N$ and $d_i=\nu_i-\nu_{i+1}$, so

$$
|\nu|=Nb+\sum_{i=1}^{N-1}i d_i.
$$

Summing each nonnegative gap and then using the $q$-binomial identity for $b$ gives

$$
\begin{aligned}
\mathcal S_{N,0}(Q,H,0)
&=\prod_{i=1}^{N-1}(1-Q^i)^{-1}
\sum_{b\ge0}\frac{Q^{Nb}}{(H;H)_b}\\
&=\frac1{(Q;Q)_{N-1}(Q^N;H)_\infty}\\
&=\frac1{(Q;Q)_N(Q^NH;H)_\infty}.
\end{aligned}
\tag{10}
$$

All determinant layers are included in the last infinite product. Combining (8)–(10) proves the full fixed-radius theorem

$$
\boxed{
\|\mathcal S_{N,r}(q,h,0)\|_{Q,H}
\le
\frac{\bigl(N^2L(H)^2\bigr)^r}
{(Q;Q)_N(Q^NH;H)_\infty}
\le
\frac{\bigl(N^2L(H)^2\bigr)^r}
{(Q;Q)_\infty(H;H)_\infty}.
}
\tag{11}
$$

The proof also supplies convergence of the positive series in (6), because its real value is bounded by (9)–(10) times $(1-H)^{-2r}$. Thus no convergence assertion in (8) is circular.

For $N=1$, the source is identically one on the unitary torus and

$$
\mathcal S_{1,r}(q,h,0)=\frac1{(q;h)_\infty},
$$

independently of $r$. Its joint coefficient norm equals its positive-real evaluation, so (11) holds with a stronger exact rank-one formula.

## Symmetric face and scope

The fully contracted Haar kernel

$$
\frac1{(h;h)_\infty}
\exp\left[\sum_{m\ge1}\frac1m
\left(1-\frac{(1-q^m)(1-u^m)}{1-h^m}\right)p_mp_{-m}\right]
$$

is symmetric under $q\leftrightarrow u$. Therefore (11) also gives

$$
\boxed{
\|\mathcal S_{N,r}(0,h,u)\|_{H,U}
\le
\frac{\bigl(N^2L(H)^2\bigr)^r}
{(U;U)_N(U^NH;H)_\infty}.
}
\tag{12}
$$

This is a complete vacuum source estimate in the alternative finite Macdonald presentation, with a rank-independent prefactor bound and no factorial source loss. At $H=e^{-c/\theta}$, the extra source base is $L(H)^2=4\theta^2/c^2+O(\theta)$, so its deterioration is polynomial. Equations (11)–(12) hold at radii fixed independently of $N$ and for every source degree $r$.

The generic physical corner requires both $q$ and $u$ nonzero and near the unit circle. There the nearest-row formulas (2)–(3) acquire the full mixed row factors, and the positive normalization in (6) is not established. No extension to that corner or to the universal entropy-window equality follows from the two face bounds.
