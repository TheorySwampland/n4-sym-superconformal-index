# Growth of the centered super-Macdonald normalization

The scalar normalization in [ward-super-projector.md](ward-super-projector.md) admits an explicit polynomial growth rate in the Durfee side. On a fixed auxiliary Diophantine torus, a safe bound is an exponential of $O_*(r^4)$, multiplied by the already identified degree factor $(d+1)^{r^2}$. Thus this scalar part costs only $\exp(O_*(\log^4 d))$ when $r=O(\log d)$. This does not estimate the dual functional in the projector formula.

## Fixed torus

Put $Q=e^{-\alpha}$, $U=e^{-\beta}$, with $\alpha,\beta>0$, and assume that a fixed $c_0>0$ satisfies

$$
|m\alpha-n\beta|\geq\frac{c_0}{m+n}
\qquad(m,n\geq0,\ m+n>0).
\tag{1}
$$

All constants below may depend on $Q,U,c_0$, but not on the Durfee side $r$, the degree $d$, or the partition. The notation $C_*$ may denote different such positive constants in different inequalities. Parameters range over the complete torus $|q|=Q,\ |u|=U$.

## Uniform segment estimate

For integers $k,a,L\geq0$, consider

$$
P_{a,L,k}(q,u)=\prod_{j=0}^{L-1}(1-q^{a+j}u^{-k}).
$$

Exclude the single zero factor with $a+j=k=0$. Then

$$
\boxed{
\frac{1}{C_*(k+1)}
\leq |P_{a,L,k}(q,u)|
\leq \exp\bigl(C_*(k+1)^2\bigr).
}
\tag{2}
$$

The bounds are uniform over the segment location and length. They also hold after exchanging $q,Q,\alpha$ with $u,U,\beta$.

For the upper bound, any segment is bounded by

$$
\prod_{m\geq0}(1+Q^mU^{-k}).
$$

Split at $J=\lceil\beta k/\alpha\rceil+1$. The logarithm of the first $J$ factors is at most $J(\log2+\beta k)$, while the remaining logarithms have a uniformly bounded geometric sum. This gives the upper bound in (2).

For the lower bound, any segment is bounded below by

$$
\prod_{\substack{m\geq0\\(m,k)\ne(0,0)}}
\min\{1,|1-e^{-\alpha m+\beta k}|\}.
\tag{3}
$$

When $k=0$, the nonzero factors have product bounded below by $(Q;Q)_\infty>0$. For $k\geq1$, choose the nonnegative integer $m_0$ nearest to $\beta k/\alpha$. Its distance obeys

$$
|\alpha m_0-\beta k|
\geq\frac{c_0}{m_0+k}
\geq\frac{c_*}{k+1}.
$$

Consequently the $m_0$ factor in (3) is at least $c_*/(k+1)$. Every other distance is at least $\alpha/2$; on the positive side these distances increase by $\alpha$, while on the negative side only finitely many factors can be smaller than one. Their product has a positive lower bound depending only on $\alpha$. This proves (2). Taking absolute values before this argument is legitimate because

$$
|1-q^m u^{-k}|\geq|1-Q^mU^{-k}|.
$$

## Ordinary finite-variable factor

Recall

$$
D_r(\gamma;q,u^{-1})
=\prod_{i=1}^r
\frac{(u^{-(r-i+1)};q)_{\gamma_i}}
{(q u^{-(r-i)};q)_{\gamma_i}}.
$$

Each numerator and denominator is a segment from (2), with $k\leq r$. Summing the logarithmic bounds over $k=1,\ldots,r$ gives

$$
\boxed{
|D_r(\gamma;q,u^{-1})|
+|D_r(\gamma;q,u^{-1})|^{-1}
\leq\exp\bigl(C_*(r+1)^3\bigr),
}
\tag{4}
$$

uniformly over every partition $\gamma$ of length at most $r$. The exchanged factor $D_r(\gamma;u,q^{-1})$ satisfies the same estimate. No arm or leg length enters (4).

## Centered hook product

Let $\lambda\vdash d$ have Durfee side $r\geq1$, let

$$
s=(\lambda'_1-r,\ldots,\lambda'_r-r),
\qquad c=(qu)^{-1},
\qquad \bar b_\lambda=c^{-|s|}b_\lambda(q,u^{-1}).
$$

Separate the diagram into its $r^2$ core cells, its east part, and its south part. In each east row, the leg length is at most $r-1$. Grouping consecutive cells with the same leg length gives at most $r$ ratios of segments of the form (2). Across all east rows there are at most $r^2$ such ratios, each costing at most $\exp(C_*(r+1)^2)$, in either direction.

For each south cell, remove its factor $c$. The remaining factor is

$$
\frac1c\frac{1-q^a u^{-l-1}}{1-q^{a+1}u^{-l}}
=\frac{1-q^{-a}u^{l+1}}{1-q^{-a-1}u^l}.
$$

Here $a\leq r-1$. Grouping each south column by $a$ therefore gives at most $r^2$ ratios of the exchanged segments. The removed powers are exactly $c^{|s|}$. The combined east and centered south factor, and its inverse, are bounded by

$$
\exp\bigl(C_*(r+1)^4\bigr).
\tag{5}
$$

A core factor is

$$
u^{-1}\frac{u^{l+1}-q^a}{u^l-q^{a+1}}.
$$

For two nonnegative exponents $m,n$, not both zero, (1) implies

$$
|U^n-Q^m|
\geq\frac{c_*}{m+n}\max(U^n,Q^m).
$$

The maxima in the numerator and denominator of a core factor differ by only a fixed factor depending on $Q,U$. Hence the core factor and its inverse are at most $C_*(a+l+2)\leq C_*(d+1)$. Multiplication over the $r^2$ core cells, followed by (5), proves

$$
\boxed{
|\bar b_\lambda|+|\bar b_\lambda|^{-1}
\leq\exp\bigl(C_*(r+1)^4\bigr)(d+1)^{r^2}.
}
\tag{6}
$$

## Consequence for the finite projector formula

With the notation of [ward-super-projector.md](ward-super-projector.md), the centered norm and the scalar coefficient of the double dual action are respectively

$$
\frac{D_eD_s}{\bar b_\lambda},
\qquad
\frac{\bar b_\lambda}{D_e^2D_s^2}.
$$

Their absolute values and reciprocals are bounded by

$$
\exp\bigl(C_*(r+1)^4\bigr)(d+1)^{r^2}.
\tag{7}
$$

In particular, for any fixed $K$, taking $r\leq K\log(d+2)$ makes the logarithm of (7) $O_*(\log^4(d+2))$. This is subexponential on the partition-number scale $\exp(\Theta(\sqrt d))$.

Only the scalar factors have been controlled. Neither the two block functionals nor the super-Macdonald source polynomial is bounded by (7), and the contribution of the complementary spectral shapes is not asserted to be small. In particular, for the trivial character every spectral projector has contracted trace one.
