# Node Euler matrix at fixed rank

The full normalized node Euler matrix has a coefficient-majorant operator bound independent of the mark degree at every fixed native rank. Thus its source base can be chosen as $D=1$. The elementary bound proved here has a background exponential in $N^2$, which does not establish zero physical pressure. At rank one, the entire matrix and its norm are explicit. At rank two, exact rational matrices and their full coefficient majorants have been computed through mark degree four.

The object is the matrix $P_{N,r}$ from [the enlarged Littlewood source](ward-node-enlarged-littlewood-source.md), with the independent graded $\mathfrak S_r^L\times\mathfrak S_r^R$ action. Throughout,

$$
\overline P_{N,r}(Q,U)_{\alpha\beta}
=\sum_{a,b\ge0}
\left|[q^au^b](P_{N,r})_{\alpha\beta}\right|Q^aU^b.
\tag{1}
$$

The norm is the operator norm in the orthonormal Schur basis. It is taken after coefficientwise absolute values, not after evaluating the signed matrix at positive parameters. The following derivations await review.

## Rank-one matrix

For $r\ge1$, write $\alpha_k=(r-k,1^k)$, $0\le k<r$. The rank-one homology in [the degree-zero fiber note](ward-node-degree-zero-fiber.md) is

$$
\Lambda(q\,\mathrm{Std}_r^R)
\otimes\Lambda(u\,\mathrm{Std}_r^L)
\otimes\Lambda(qu\,\mathbf1).
$$

Since $\Lambda^k\mathrm{Std}_r$ is the irreducible representation of shape $\alpha_k$, its Euler multiplicity matrix is exactly

$$
\boxed{
(P_{1,r})_{\alpha_k,\alpha_l}
=(1-qu)(-u)^k(-q)^l,
\qquad 0\le k,l<r.
}
\tag{2}
$$

Every entry having a nonhook label is zero. Consequently its full coefficient majorant is a nonnegative rank-one matrix:

$$
\overline P_{1,r}(Q,U)
=(1+QU)\,(U^k)_{0\le k<r}(Q^l)_{0\le l<r}^{\mathsf T}.
\tag{3}
$$

In particular,

$$
\boxed{
\|\overline P_{1,r}(Q,U)\|
=(1+QU)
\sqrt{\frac{1-U^{2r}}{1-U^2}}
\sqrt{\frac{1-Q^{2r}}{1-Q^2}}
\le\frac{1+QU}{\sqrt{(1-U^2)(1-Q^2)}}.
}
\tag{4}
$$

The vacuum is separate:

$$
P_{1,0}=Z_1(q,u)
=\frac{1-qu}{(1-q)(1-u)}
=1+\sum_{a\ge1}q^a+\sum_{b\ge1}u^b.
\tag{5}
$$

Thus all $r\ge0$ satisfy a bound with source base one and background

$$
A_1(Q,U)
=\max\left\{
Z_1(Q,U),
\frac{1+QU}{\sqrt{(1-U^2)(1-Q^2)}}
\right\}.
\tag{6}
$$

For a matching cycle type $\nu\vdash r$, the determinant formula for exterior powers of the standard representation also gives

$$
v_\nu^{\mathsf T}P_{1,r}v_\nu
=(1-qu)
\frac{\prod_{m\in\nu}(1-q^m)(1-u^m)}
{(1-q)(1-u)}.
\tag{7}
$$

The denominators in (7) divide the numerator for every nonempty $\nu$. Equation (4), together with $\|v_\nu\|^2=z_\nu$, bounds the normalized matching-cycle Wiener norm uniformly in $r,\nu$. No absolute dimension estimate for the tensor power is used.

## Uniform source bound at each rank

For all $N,r\ge0$ and strict $0\le Q,U<1$, define

$$
\mathfrak A_N(Q,U)
=\left[
\frac{(1+QU)\sqrt{(1+Q)(1+U)}}
{(1-Q)^{3/2}(1-U)^{3/2}}
\right]^{N^2}.
\tag{8}
$$

Then

$$
\boxed{
\|\overline P_{N,r}(Q,U)\|
\le\mathfrak A_N(Q,U)
\qquad(r\ge0).
}
\tag{9}
$$

The proof retains the Schur multiplicity matrix, but majorizes the terms of the node complex before using its differential. It therefore gives a quadratic rank background.

Let $\mathcal H_{N,r}$ be the span of the degree-$r$ polynomial characters $s_\gamma(Z)$ with $\ell(\gamma)\le N$, inside normalized $L^2(U(N))$. These Schur characters are orthonormal. Define

$$
S_{N,r}(T):\Lambda_r\longrightarrow\mathcal H_{N,r},
\qquad
s_\lambda\longmapsto s_\lambda[Z\mid TZ],
\qquad 0\le T<1,
\tag{10}
$$

where the right side is the positive supersymmetric Schur function. Its Schur matrix has nonnegative entries:

$$
s_\lambda[Z\mid TZ]
=\sum_{\mu,\nu}T^{|\nu|}
c_{\mu,\nu}^{\lambda}s_\mu(Z)s_{\nu'}(Z).
\tag{11}
$$

For the original source $s_\lambda[(1-t)Z]$, the corresponding coefficient of $t^{|\nu|}$ has the common sign $(-1)^{|\nu|}$. Hence (10) is exactly its Schur coefficient majorant at $|t|=T$.

The supersymmetric Cauchy identity gives the kernel of $S_{N,r}(T)S_{N,r}(T)^*$ by extracting balanced degree $r$ from

$$
\begin{aligned}
\sum_\lambda
s_\lambda[Z\mid TZ]\,
\overline{s_\lambda[W\mid TW]}
&=K_N(Z,W)\,G_T(Z,W),\\
K_N(Z,W)
&=\prod_{i,j=1}^N(1-z_i\overline w_j)^{-1},\\
G_T(Z,W)
&=\prod_{i,j=1}^N
\frac{(1+Tz_i\overline w_j)^2}
{1-T^2z_i\overline w_j}.
\end{aligned}
\tag{12}
$$

Each homogeneous part $K_{N,d}$ is the kernel of an orthogonal projection. To bound (12), work on the full eigenvalue torus with its normalized Weyl measure. Multiplication by any monomial $z^{\mathbf a}$ is unitary on this $L^2$ space. A monomial $z^{\mathbf a}\overline w^{\mathbf b}K_{N,d}(Z,W)$ therefore defines an operator of norm at most one, even when the monomial does not preserve the symmetric subspace.

All monomial coefficients of $G_T$ are nonnegative. At fixed degree $r$, only finitely many of them occur in (12), so there is no boundary-kernel convergence issue. Their total is bounded by

$$
G_T(1^N,1^N)
=\left(\frac{(1+T)^2}{1-T^2}\right)^{N^2}
=\left(\frac{1+T}{1-T}\right)^{N^2}.
$$

It follows that

$$
\boxed{
\|S_{N,r}(T)\|
\le
\left(\frac{1+T}{1-T}\right)^{N^2/2},
\qquad r\ge0.
}
\tag{13}
$$

Now replace the Euler signs in the node background by ordinary dimensions. The resulting positive representation series is

$$
W_N^+(Q,U)
=\operatorname{Sym}(Q\,\operatorname{End}V)
\otimes\operatorname{Sym}(U\,\operatorname{End}V)
\otimes\Lambda(QU\,\operatorname{End}V).
\tag{14}
$$

Its character multiplier, compressed to $\mathcal H_{N,r}$, has a nonnegative Schur matrix $B_{N,r}^+(Q,U)$. Its norm is at most its character supremum, and the latter is bounded by its dimension:

$$
\|B_{N,r}^+(Q,U)\|
\le
\left[\frac{1+QU}{(1-Q)(1-U)}\right]^{N^2}.
\tag{15}
$$

Euler-character integration and (11) give the entrywise inequality

$$
0\le\overline P_{N,r}(Q,U)
\le
S_{N,r}(U)^{\mathsf T}
B_{N,r}^+(Q,U)
S_{N,r}(Q).
\tag{16}
$$

This follows coefficient by coefficient from the free graded terms of the complex; it assumes neither vanishing nor positivity of its higher homology. Operator norms are monotone under entrywise domination of nonnegative matrices. Combining (13), (15), and (16) proves (9).

For the enlarged matrix $\Phi_N=P_N\prod_{a,b}(1-f_ag_b)$, the exterior Cauchy coefficient in degree $k$ is the transpose-permutation matrix $\omega_k$, with the scalar sign $(-1)^k$. The multiplication map has squared norm $\binom rk$, as proved in the enlarged-source note. Its Littlewood–Richardson coefficients are nonnegative, so the same coefficient-majorant argument gives

$$
\boxed{
\|\overline\Phi_{N,r}(Q,U)\|
\le\sum_{k=0}^r\binom rk\mathfrak A_N(Q,U)
=2^r\mathfrak A_N(Q,U).
}
\tag{17}
$$

For $N=1$, $\mathfrak A_1$ in this transfer can be replaced by the sharper $A_1$ from (6).

## Exact rank-two computation

The reproducible calculation is [ward_node_rank_two_matrix.py](ward_node_rank_two_matrix.py), with exact rational output and full coefficient majorants in [ward_node_rank_two_matrix.json](ward_node_rank_two_matrix.json). It uses independent symbolic $q,u$ and computes both $P_{2,r}$ and $\Phi_{2,r}$ for $0\le r\le4$. Run it with

```sh
uv run --with sympy python research/n4-sym-index-dressed-entropy/work/ward_node_rank_two_matrix.py --max-r 4 --cutoff 10
```

Here is the finite constant-term method. Put $w=z_1/z_2$ and

$$
\mathscr K(w)
=\frac{(1-quw)(1-qu/w)}
{(1-qw)(1-q/w)(1-uw)(1-u/w)}.
\tag{18}
$$

For $n\ge0$, its Laurent coefficient is $a_n=A_q q^n+A_u u^n$, where

$$
A_q=
\frac{q(1-u)(1-q^2u)}
{(1-q^2)(q-u)(1-qu)},
\qquad A_u=A_q(u,q).
\tag{19}
$$

The Haar factor is $\tfrac12(1-w)(1-w^{-1})$. Its weighted moments are therefore

$$
\begin{aligned}
H_0&=A_q(1-q)+A_u(1-u),\\
H_n&=-\frac12\left[
A_q(1-q)^2q^{n-1}
+A_u(1-u)^2u^{n-1}\right],
\qquad n\ge1.
\end{aligned}
\tag{20}
$$

The apparent singularity at $q=u$ cancels in the final rational functions. Define the symmetric Laurent polynomial

$$
R_{\alpha\beta}(w)
=s_\alpha[(1-u)(w+1)]
s_\beta[(1-q)(w^{-1}+1)].
$$

Then the exact matrix entry is

$$
(P_{2,r})_{\alpha\beta}
=Z_1(q,u)^2
\sum_{n=-r}^r
[w^n]R_{\alpha\beta}(w)\,H_{|n|}.
\tag{21}
$$

The source Schur polynomials are evaluated by Jacobi–Trudi. Their complete functions have the explicit coefficients

$$
h_k[(1-t)(w+1)]
=(1-t)(1+w^k)
+(1-t)^2\sum_{j=1}^{k-1}w^j,
\qquad k\ge1.
\tag{22}
$$

The enlarged matrices are obtained by exact Littlewood–Richardson convolution with $\sum_\gamma(-1)^{|\gamma|}s_\gamma(F)s_{\gamma'}(G)$.

The unmarked entry simplifies to

$$
\begin{aligned}
P_{2,0}=B_2(q,u)
&=\frac1{(1-q)(1-q^2)}
+\frac1{(1-u)(1-u^2)}
-1+\frac{qu}{(1-q)(1-u)}\\
&=\operatorname{Hilb}\mathbb C[\operatorname{Sym}^2\{xy=0\}].
\end{aligned}
\tag{23}
$$

For one mark, the exact answer exhibits cancellation before absolute values:

$$
\begin{aligned}
P_{2,1}
&=Z_1(q,u)(1-q^2u-qu^2+q^2u^2)\\
&=Z_1(q,u)
-\frac{q^2u}{1-q}
-\frac{qu^2}{1-u}
-q^2u^2.
\end{aligned}
\tag{24}
$$

The supports in the last line are disjoint. Its full coefficient-majorant norm is exactly

$$
\boxed{
\overline P_{2,1}(Q,U)
=Z_1(Q,U)
+\frac{Q^2U}{1-Q}
+\frac{QU^2}{1-U}
+Q^2U^2.
}
\tag{25}
$$

In the exact calculations for $1\le r\le4$, every $P_{2,r}$ entry has denominator dividing $(1-q)(1-u)$, and

$$
(\Phi_{2,r})_{\alpha\beta}
=(-1)^r\mathbf1_{\beta=\alpha'}B_2(q,u)
+\frac{R_{\alpha\beta}(q,u)}{(1-q)(1-u)}
\tag{26}
$$

for a polynomial $R_{\alpha\beta}$. Also $(P_{2,r})_{(r),(r)}=P_{2,1}$ in every one of these degrees. These are exact finite-degree findings; no all-$r$ stabilization assertion is made.

Equations (23) and (26) make the full coefficient majorants computable without truncating the parameter tail. For a polynomial divided by $(1-q)(1-u)$, each coefficient is a rectangular prefix sum of its numerator coefficients. It becomes constant after each numerator degree, so the absolute-value tails are geometric. The coefficients of $B_2$ are one when both exponents are positive, while its axis coefficient at exponent $a$ is $\lfloor a/2\rfloor+1$. After the finite numerator support, each axis in (26) is therefore affine in $\lfloor a/2\rfloor$, with an explicitly bounded finite sign-change region. The script sums its remaining absolute tail exactly.

The table reports numerical operator norms of those full, exact majorant matrices:

| $r$ | $\|\overline P_{2,r}\|$, $Q=U=0.5$ | $\|\overline\Phi_{2,r}\|$, $Q=U=0.5$ | $\|\overline P_{2,r}\|$, $Q=U=0.9$ | $\|\overline\Phi_{2,r}\|$, $Q=U=0.9$ |
|---:|---:|---:|---:|---:|
| 0 | 5.33333 | 5.33333 | 185.26316 | 185.26316 |
| 1 | 3.56250 | 2.89583 | 34.23610 | 181.49926 |
| 2 | 4.28311 | 4.23148 | 62.19487 | 211.32130 |
| 3 | 4.76736 | 5.61871 | 90.23074 | 261.04041 |
| 4 | 5.18801 | 8.34059 | 122.49169 | 357.32383 |

The rational majorants are exact; the displayed operator norms are rounded numerical evaluations. Every majorant was checked against the absolute value of the independently extracted signed coefficients through bidegree $(10,10)$. At $q=u=0$, the original matrix reduces to the expected diagonal projection onto shapes of length at most two. The JSON includes the ordered Schur labels, signed rational entries, exact majorant rational entries, and coefficient lists. Only those lists are truncated.

## Remaining rank estimate

Equations (9) and (17) exclude a failure of every finite source base at a fixed rank. The original Euler source already admits $D=1$, and the enlarged source admits base two, uniformly over the strict parameter radii after allowing a parameter-dependent background.

The unresolved condition is the growth of that background as $N\to\infty$. Bound (8) has $\log\mathfrak A_N=O_{Q,U}(N^2)$, whereas the physical criterion needs $o(N^2)$. The rank-one result and the exact rank-two coefficient cancellations do not supply that missing large-rank estimate. In particular, neither the numerical table nor the fixed-rank bound establishes a physical zero-pressure domain.
