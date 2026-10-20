# Tableau normalization of Hall path entropy

Date: 2026-10-20. Retaining the Hall valuation cannot by itself turn the raw path count into $A(U)B^b$ with $B$ independent of $U<1$. An explicit tableau family proves this even if the proposed bound includes $d^b/b!$. Its representation dimension absorbs the entropy, however. More generally, the maximal-deficit sector in which every transition loses boxes only from the first row has a dimension-normalized bound with the universal base $4$. This is a new derivation awaiting review; smaller endpoint deficits and transitions losing several rows remain outside that sector estimate.

## Two-term transition

Use $T_u$ from [the Hall width reduction](ward-hall-width.md). Let $\alpha\to\beta$ be a nonzero matrix entry of $T_u$, and let $q\geq1$ be its exact positive-loss prefix length:

$$
\alpha_i>\beta_i\quad(1\leq i\leq q),
\qquad
\alpha_i\leq\beta_i\quad(i>q).
$$

Such a prefix exists by [Bernstein straightening and horizontal-strip interlacing](ward-hall-finite-tail.md#prefix-defect). It is nonempty because the first row strictly decreases. In a contribution with insertion row $\ell$, every row before $\ell$ strictly loses and every row after $\ell$ weakly gains. Consequently

$$
\ell\in\{q,q+1\}.
\tag{1}
$$

Inverse straightening determines at most one monomial at each insertion row. The candidate exponents are $\beta_q-q+1$ and $\beta_{q+1}-q$, respectively, and their straightening signs are opposite. Since $D_1=I$, the off-diagonal coefficient must vanish at $u=1$. A nonzero entry therefore has both monomials. In particular,

$$
a=\beta_{q+1}-q\geq0,
\qquad
h=\beta_q-\beta_{q+1}+1\geq1,
$$

and its complete coefficient is

$$
\boxed{
[s_\beta]T_us_\alpha
=(-1)^q u^a(1-u^h).
}
\tag{2}
$$

This is the complete coefficient after combining all Bernstein contributions. It bounds every transition norm by $2$, but the valuation and the factor $1-u^h$ carry more information than that bound.

## First-row-loss sector

Fix $\mu=(d-b,\tau)$ with $|\tau|=b\geq1$. Consider only paths with endpoint deficit exactly $b$ and $q=1$ at every transition. For a fixed initial shape $\alpha$, the endpoint first row is $\alpha_1-b$ and all other rows are nondecreasing. Thus the common intersection is fixed:

$$
\eta=\alpha-be_1,
\qquad |\eta|=d-b.
\tag{3}
$$

If $\eta$ is not a partition, this sector is empty. Otherwise every endpoint $\beta$ in the sector has $\beta_1=\eta_1$ and $\beta/\eta$ consists entirely of the $b$ boxes added to lower rows.

At fixed path length $j$, standardize the additions at each stage in a deterministic admissible order. Recording the resulting standard tableau of $\beta/\eta$ and the composition of $b$ into the positive numbers of boxes added at the $j$ stages recovers the path. Therefore

$$
\#\{\text{such paths from }\alpha\text{ to }\beta
\text{ of length }j\}
\leq\binom{b-1}{j-1}f^{\beta/\eta}.
\tag{4}
$$

At every stage in this sector, the exponent $h$ in (2) is $\beta_1-\beta_2+1$. Along a path it strictly decreases, because the first row decreases and the second row does not decrease. Hence the factors $h_t$ are distinct positive integers, and for $0\leq U<1$,

$$
\left\|\prod_t[s_{\lambda^{(t)}}]T_us_{\lambda^{(t-1)}}\right\|_U
\leq U^{\sum_t a_t}\prod_t(1+U^{h_t})
\leq(-U;U)_\infty.
\tag{5}
$$

Summing (4) over all lengths costs only $\sum_{j=1}^b\binom{b-1}{j-1}=2^{b-1}$.

## Character-dimension identity

For the maximal-deficit endpoints in (3), the character multiplicity is exactly

$$
g_{(d-b,\tau),\alpha,\beta}=c_{\eta,\tau}^{\beta}.
\tag{6}
$$

Indeed, $\eta$ is the unique common subshape of size $d-b$, and $\alpha/\eta$ is a row of $b$ cells, with trivial skew representation. Frobenius reciprocity identifies pairing with $\operatorname{Ind}_{S_{d-b}\times S_b}^{S_d}(\mathbf1\otimes[\tau])$ as the multiplicity of $[\tau]$ in $[\beta/\eta]$. Every Pieri constituent of this induced representation has first row at least $d-b$. Larger first rows are excluded by the endpoint deficit, and equality uniquely gives $(d-b,\tau)$. This proves (6).

The ordinary branching rule gives $f^\beta\geq f^\eta f^{\beta/\eta}$. The dimension of the induced representation $\operatorname{Ind}_{S_{d-b}\times S_b}^{S_d}([\eta]\otimes[\tau])$ therefore yields

$$
\begin{aligned}
\sum_\beta c_{\eta,\tau}^{\beta}f^{\beta/\eta}
&\leq\frac1{f^\eta}\sum_\beta c_{\eta,\tau}^{\beta}f^\beta\\
&=\binom db f^\tau
\leq2^b f^\mu.
\end{aligned}
\tag{7}
$$

The last inequality is the established [hook-dimension comparison](ward-hall-finite-tail.md#completion-of-the-bound). Enlarging the sum to all $\beta$ is valid by positivity. Combining (4)--(7), then summing the $p(d)$ possible initial shapes, proves the contracted path estimate

$$
\boxed{
\sum_{\substack{\text{retained paths}\\
\delta=b,\ q_t=1\ \forall t}}
g_{\mu,\alpha,\beta}
\left\|\prod_t[s_{\lambda^{(t)}}]T_us_{\lambda^{(t-1)}}\right\|_U
\leq2^{2b-1}(-U;U)_\infty\,p(d)f^\mu.
}
\tag{8}
$$

Thus this entire sector has a universal exponential tail cost. It uses representation dimension before replacing skew-tableau dimensions by factorial bounds. The [complete scalar divided-difference estimate](ward-hall-grand-valuation.md) can be applied to (8) in the same way as in the full Hall character reduction.

## Raw weighted obstruction

Fix integers $w\geq1$, $\delta\geq1$, and $\tau\vdash\delta$ with $\tau_1\leq w$. Set

$$
\lambda=(\delta+w+1,w),
\qquad
\beta=(w+1,w,\tau),
\qquad
\mu=(2w+1,\tau),
\qquad d=\delta+2w+1.
\tag{9}
$$

Every standard tableau of $\tau$ gives a path of length $\delta$ by moving one cell from the first row into the tableau's next cell, placed below row two. All intermediate shapes are partitions, their positive-loss prefix has length one, and their endpoint deficit is $\delta$. Their common intersection is $(w+1,w)$, so (6) gives $g_{\mu,\lambda,\beta}=1$.

At stage $t$ the second row remains $w$ and the new first row is $\delta+w+1-t$. Formula (2) gives the same complete transition coefficient for every tableau path at that stage. The common product is

$$
\boxed{
P_{\delta,w}(u)
=(-1)^\delta u^{\delta(w-1)}
\prod_{k=2}^{\delta+1}(1-u^k).
}
\tag{10}
$$

The exhibited family has $f^\tau$ histories and total least valuation $\delta(w-1)$. Its sum of path-product norms is at least $f^\tau U^{\delta(w-1)}$, because the polynomial following the initial power in (10) has constant coefficient one.

For fixed $w$, take the rectangles $\tau=(w^h)$, $\delta=wh$, and let $h\to\infty$. The hook formula is

$$
f^{(w^h)}
=\frac{(wh)!\prod_{i=0}^{w-1}i!}
{\prod_{i=0}^{w-1}(h+i)!}.
$$

Stirling's formula gives

$$
\lim_{h\to\infty}\bigl(f^{(w^h)}\bigr)^{1/(wh)}=w.
\tag{11}
$$

Consequently the exponential growth rate of the family's weighted norm is at least $wU^{w-1}$. These rates are unbounded as $U\uparrow1$ and $w$ is chosen accordingly. There cannot be a bound $A(U)B^\delta$ for all such raw weighted path families with one finite $B$ independent of $U<1$. The same conclusion holds for the proposed raw bound $A(U)B^\delta d^\delta/\delta!$, because for fixed $w$,

$$
\lim_{\delta\to\infty}
\left(\frac{d^\delta}{\delta!}\right)^{1/\delta}=e.
$$

This obstruction concerns the sum of the exhibited path norms. It does not assert that adding every other path with the same endpoints preserves the lower bound after signed recombination.

## Normalized family

The same family is harmless once its character dimension is retained. Filling the first row of $(2w+1,\tau)$ first and then inserting any standard tableau of $\tau$ proves $f^\mu\geq f^\tau$. Equation (10) therefore implies

$$
\boxed{
\frac{f^\tau}{f^\mu}\|P_{\delta,w}\|_U
\leq U^{\delta(w-1)}(-U^2;U)_\infty.
}
\tag{12}
$$

This gives a radius-dependent prefactor and universal base $B=1$ for the exhibited normalized family, including its full product of signed transition polynomials. The example shows why a valuation-only estimate on raw histories, even with $d^\delta/\delta!$, cannot replace a treatment that keeps the skew-tableau or representation-dimension factors.

The sector proof (8) leaves two precise gaps toward the all-tail Hall estimate: endpoint deficits $\delta<b$, where the unique-intersection/Pieri identity no longer isolates one skew multiplicity, and paths with $q_t\geq2$, where rows may lose cells after previously gaining them. Neither gap is addressed by counting raw paths more sharply.

Subsequent progress closes the smaller-deficit gap through [the induced-character contraction](ward-hall-smaller-deficit-normalization.md). Combining that identity with the fixed-depth encoding in [the bounded-loss-depth note](ward-hall-bounded-loss-depth.md) now gives a uniform exponential estimate for every fixed bound on $q_t$ and all deficits $\delta\leq b$. The remaining issue is loss depth that grows with the tail size.
