# Highest Hall Ward coefficient and Schur obstruction

At the Hall–Littlewood boundary $q=0$, the highest grand-fugacity coefficient of the Ward diagonal has an explicit formula for every power partition. Its joint cancellation at all roots of unity gives a uniform exponential coefficient bound. This covers one coefficient for every cycle type, complementing the all-coefficient results for single cycles and mixed parts $1,2$ in [ward-root-hall.md](ward-root-hall.md).

The same calculation rules out an unweighted Schur operator norm as a route to the full boundary estimate: the highest exterior operator has norm at least $\sqrt{h!}$ in degree $h$. Schur positivity of the lower exterior operators also fails, already in degree six. Neither obstruction disproves a bound for the normalized power-sum diagonals themselves.

## Highest coefficient as a rank one operator

Retain the conventions of [ward-gaussian.md](ward-gaussian.md). On homogeneous degree $h$, at $q=0$,

$$
\mathsf R_\xi\widetilde H_\lambda
=(\xi;u)_{\ell(\lambda)}\widetilde H_\lambda,
\qquad
\mathsf R_\xi=
\sum_{k=0}^h(-\xi)^k\Delta_{e_k},
$$

where $\Delta_{e_k}$ has eigenvalue $e_k[1+u+\cdots+u^{\ell(\lambda)-1}]$. Only the column partition $\lambda=(1^h)$ has a nonzero eigenvalue for $\Delta_{e_h}$, namely $u^{\binom h2}$.

The evaluation identity

$$
\widetilde H_\lambda[1-z;0,u]=(z;u)_{\ell(\lambda)}
$$

also identifies its projection functional. For any homogeneous symmetric function $f$ of degree $h$,

$$
[z^h]f[1-z]=(-1)^h[s_{(1^h)}]f.
$$

Indeed, $s_\mu[1-z]$ vanishes unless $\mu$ is a hook, and only the column hook has degree $h$ in $z$. Consequently

$$
[s_{(1^h)}]\widetilde H_\lambda
=\mathbf1_{\lambda=(1^h)}u^{\binom h2}.
$$

It follows, first at generic $u$ and then by polynomial continuity, that

$$
\boxed{\qquad
\Delta_{e_h}f
=\bigl([s_{(1^h)}]f\bigr)\widetilde H_{(1^h)}.
\qquad}
\tag{1}
$$

Write $\phi_h(u)=\prod_{a=1}^h(1-u^a)$. The column function is

$$
\boxed{\qquad
\widetilde H_{(1^h)}[X;0,u]
=\phi_h(u)h_h\!\left[\frac{X}{1-u}\right].
\qquad}
\tag{2}
$$

For a direct derivation, in the ordinary Hall–Littlewood basis $P_{(1^h)}=e_h$, and its integral form is $J_{(1^h)}=\phi_h(t)e_h$. Substitute this into the modified convention

$$
\widetilde H_\lambda[X;0,u]
=u^{n(\lambda)}J_\lambda\!\left[\frac{X}{1-u^{-1}};0,u^{-1}\right].
$$

The identities $\phi_h(u^{-1})=(-1)^hu^{-h(h+1)/2}\phi_h(u)$ and $e_h[-A]=(-1)^hh_h[A]$ give (2), including its normalization.

Let $\nu=(m_1,\ldots,m_\ell)\vdash h$, and set

$$
z_\nu=\prod_{m\geq1}m^{n_m}n_m!,
\qquad
 d_\nu(\xi;0,u)=[p_\nu]\mathsf R_\xi p_\nu.
$$

The Schur coefficient of the column in $p_\nu$ is the sign character $(-1)^{h-\ell}$. Expanding the complete function in (2) therefore gives

$$
\boxed{\qquad
[\xi^h]d_\nu(\xi;0,u)
=(-1)^\ell
\frac{\phi_h(u)}{z_\nu\prod_{j=1}^{\ell}(1-u^{m_j})}.
\qquad}
\tag{3}
$$

The quotient is polynomial. The next argument both proves its divisibility directly and bounds its coefficients uniformly in the cycle type.

## Matching the cyclotomic factors

Order the parts increasingly, $m_1\leq\cdots\leq m_\ell$, and put $h_j=m_1+\cdots+m_j$, with $h_0=0$. The integer interval $(h_{j-1},h_j]$ has length $m_j$, so it contains exactly one multiple $a_j=k_jm_j$ of $m_j$. The intervals are disjoint, making the selected integers $a_j$ distinct. Moreover

$$
1\leq k_j=\left\lfloor\frac{h_j}{m_j}\right\rfloor\leq j.
$$

Pair the denominator factor $1-u^{m_j}$ with the numerator factor $1-u^{a_j}$. This gives the exact polynomial factorization

$$
\frac{\phi_h(u)}{\prod_j(1-u^{m_j})}
=
\prod_{j=1}^{\ell}[k_j]_{u^{m_j}}
\prod_{\substack{1\leq a\leq h\\a\notin\{a_1,\ldots,a_\ell\}}}(1-u^a),
\qquad
[k]_w=1+w+\cdots+w^{k-1}.
\tag{4}
$$

Let $\|F\|_1=\sum_a|[u^a]F|$ be the Wiener norm on the unit circle. The first factors in (4) have norm $k_j$, and every remaining binomial has norm $2$. Hence

$$
\left\|[\xi^h]d_\nu\right\|_1
\leq \frac{2^{h-\ell}\prod_jk_j}{z_\nu}
\leq\frac{2^{h-\ell}\ell!}{z_\nu}.
\tag{5}
$$

There are $\ell!/\prod_mn_m!$ distinct orderings of the parts of $\nu$. They are among the $\binom{h-1}{\ell-1}$ compositions of $h$ into $\ell$ positive parts. Dropping the extra positive factor $\prod_jm_j$ in $z_\nu$ gives

$$
\frac{2^{h-\ell}\ell!}{z_\nu}
\leq2^{h-\ell}\binom{h-1}{\ell-1}
\leq\sum_{r=1}^h2^{h-r}\binom{h-1}{r-1}
=3^{h-1}.
$$

Thus, for every nonempty cycle type,

$$
\boxed{\qquad
\left\|[\xi^h]d_\nu(\xi;0,u)\right\|_1
\leq\frac{2^{h-\ell(\nu)}\ell(\nu)!}{z_\nu}
\leq3^{h-1}.
\qquad}
\tag{6}
$$

At any grand-fugacity radius $\varrho$, this coefficient contributes at most $\varrho^h3^{h-1}$ to the joint $(\xi,u)$ norm. The proof has no root-order constant and does not divide by a small value of $1-u^m$ on the unit circle.

At $u=1$, (3) vanishes unless $\nu=(1^h)$, and in that remaining case its value is $(-1)^h$. This exhibits cancellation that would be lost by separately bounding its Schur components.

## Failure of an unweighted Schur norm

Equation (1) sends the column Schur function to $\widetilde H_{(1^h)}$ and annihilates every other Schur basis vector. Formula (2) shows that

$$
\widetilde H_{(1^h)}[X;0,1]=p_1^h.
$$

Indeed, in its power-sum expansion the coefficient of $p_\nu$ has a zero of order $h-\ell(\nu)$ at $u=1$, unless $\nu=(1^h)$; for that partition the coefficient tends to one. The Schur expansion is

$$
p_1^h=\sum_{\mu\vdash h}f^\mu s_\mu,
$$

where $f^\mu$ is the number of standard tableaux of shape $\mu$. Therefore the nonzero column sum of $\Delta_{e_h}$ at $u=1$ is $\sum_\mu f^\mu$. Character orthogonality gives $\sum_\mu(f^\mu)^2=h!$, so

$$
\|\Delta_{e_h}\|_{\ell^1(s)\to\ell^1(s)}
\geq\sqrt{h!},
\qquad
\boxed{\quad
\|\Delta_{e_h}\|_{\ell^2(s)\to\ell^2(s)}=\sqrt{h!}.
\quad}
\tag{7}
$$

The maximum row sum is $\max_\mu f^\mu\geq\sqrt{h!/p(h)}$, where $p(h)\leq2^{h-1}$ is the number of partitions. It also grows faster than $C^h$ for every fixed $C$. An entrywise Wiener majorant dominates evaluation at $u=1$, so none of these unweighted Schur norms can supply the desired uniform exponential all-cycle estimate. Equation (6) demonstrates why this failure is compatible with a small normalized power-sum diagonal.

## Failure of Schur positivity

The lower exterior operators are not uniformly Schur positive either. At $q=0$, the standard zero-mode identity is

$$
D_0f[X]
=\operatorname{CT}_z\operatorname{Exp}[-zX]
 f\!\left[X+\frac{1-u}{z}\right],
\qquad
\Delta_{e_1}=\frac{1-D_0}{1-u}.
$$

The Schur coproduct and the hook specialization

$$
s_{(a,1^b)}[1-u]=(-u)^b(1-u)
\quad(a\geq1,b\geq0)
$$

with all other nonempty shapes vanishing give the exact operator expansion

$$
\boxed{\qquad
\Delta_{e_1}
=\sum_{a\geq1,\ b\geq0}
(-1)^{a+1}u^b e_{a+b}s_{(a,1^b)}^\perp.
\qquad}
\tag{8}
$$

Only finitely many terms act in a fixed homogeneous degree. The adjoint is with respect to the Hall scalar product.

Apply (8) to $s_{(2,2,2)}$ and extract $s_{(3,3)}$. Since multiplication by $e_r$ adds a vertical $r$-strip and the target has two rows, only $r\leq2$ is possible. For $r=1$, removing that strip from $(3,3)$ leaves $(3,2)$, which is not contained in $(2,2,2)$. For $r=2$, the intermediate partition is $(2,2)$, and $(2,2,2)/(2,2)$ is a horizontal two-box strip. Thus only $(a,b)=(2,0)$ contributes, with sign $-1$ and coefficient one. Consequently

$$
\boxed{\qquad
[s_{(3,3)}]\Delta_{e_1}s_{(2,2,2)}=-1.
\qquad}
\tag{9}
$$

This is a coefficient identity for every $u$, so restricting to real parameters does not restore this proposed Schur positivity. The calculation concerns the operator on arbitrary Schur input, rather than the special positive inputs of Delta-conjecture formulas.

## Remaining scope

The highest grand-fugacity coefficient is uniformly controlled for every cycle type, while the complete diagonal is already controlled for the cycle families stated in [ward-root-hall.md](ward-root-hall.md). Intermediate coefficients for unrestricted mixed cycles still require a different cancellation estimate. The Schur norm and positivity obstructions exclude two direct majorants; they do not refute such an estimate after the matching-cycle normalization is retained. All results in this note concern $q=0$ only and await independent review.
