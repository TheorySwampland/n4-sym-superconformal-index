# Hall normalization at bounded loss depth

Date: 2026-10-20. A fixed bound on the number of rows that may lose boxes at one transition suffices for an exponential character estimate with a radius-independent base, including every retained endpoint deficit. The argument combines [the tableau normalization](ward-hall-tableau-normalization.md) with [the smaller-deficit contraction](ward-hall-smaller-deficit-normalization.md), retaining skew-tableau dimensions through the character sum. It is a new derivation awaiting review. The base depends on the permitted loss depth; the unbounded-depth problem remains open.

## Statement

Write $\mu=(d-b,\tau)$ with $|\tau|=b\geq1$, and fix an integer $K\geq1$. A nonzero Hall transition $\alpha\to\beta$ has exact positive-loss prefix length $q$:

$$
\alpha_i>\beta_i\quad(1\leq i\leq q),
\qquad
\alpha_i\leq\beta_i\quad(i>q).
$$

Consider all retained paths for which every transition has $q\leq K$, including the length-zero contribution. Their endpoint intersection deficit may be any $0\leq\delta\leq b$. Let $X_\mu^{[K]}$ denote their contribution to the complete Hall trace expansion, with the original scalar divided differences retained. Then

$$
\boxed{
\|X_\mu^{[K]}\|_{\rho,U}
\leq C(\rho,U)B_K^b p(d)f^\mu,
\qquad B_K=2(1+8K4^K),
\qquad 0\leq\rho,U<1,
}
\tag{1}
$$

where

$$
C(\rho,U)=
\frac{(-\rho;U)_\infty}
{(U;U)_\infty(\rho U;U)_\infty}.
$$

Here $f^\lambda=\dim S^\lambda$, and $p(d)$ counts partitions of $d$. The base $B_K$ is independent of degree, tail size, and radii. At $K=1$, [the sharper first-row argument](ward-hall-smaller-deficit-normalization.md) has base $6$, with an additional radius prefactor $(-U;U)_\infty$; the purpose of (1) is to include all fixed loss depths.

## Path encoding

Fix the initial shape $\alpha$, an endpoint $\beta$ of deficit $1\leq\delta\leq b$, and a path length $1\leq j\leq\delta$. Put

$$
\eta=\alpha\cap\beta,
\qquad |\eta|=d-\delta.
$$

Every row strictly below row $K$ is nondecreasing along the path. Hence $\alpha/\eta$ is supported in the first $K$ rows. In the lower rows define the skew shape

$$
\theta=\beta_{>K}/\alpha_{>K},
\qquad L=|\theta|\leq\delta.
$$

The cumulative prefix losses

$$
P_r(t)=\sum_{i=1}^r\bigl(\alpha_i-\lambda_i^{(t)}\bigr)
$$

are nondecreasing in $t$ and lie in $[0,\delta]$, by [prefix monotonicity](ward-hall-finite-tail.md#prefix-defect). For each of the first $K$ cuts, there are at most $\binom{\delta+j}{j}$ such integer sequences. These $K$ sequences determine every intermediate entry in the first $K$ rows. Thus their joint count is at most

$$
\binom{\delta+j}{j}^{K}\leq4^{K\delta}.
\tag{2}
$$

For the lower rows, standardize the cells added at each stage in a deterministic admissible order. The resulting standard tableau of $\theta$, together with the weak composition of $L$ into the numbers of cells added at the $j$ stages, recovers the lower-row history. Its count is at most

$$
\binom{L+j-1}{j-1}f^\theta
\leq\binom{L+j-1}{j-1}f^{\beta/\eta}.
\tag{3}
$$

The last inequality follows by filling the part of $\beta/\eta$ in the first $K$ rows in one fixed standard order before filling $\theta$. The cells in those first rows form an order ideal of the skew-tableau poset, so every standard tableau of $\theta$ extends in this way.

Every complete transition is a difference of two monomials by [the two-term identity](ward-hall-tableau-normalization.md#two-term-transition). Its coefficient norm at $U\leq1$ is therefore at most $2$. Summing (2)--(3) with this transition weight over all permitted lengths gives

$$
\begin{aligned}
\sum_{\substack{\text{paths }\alpha\to\beta\\q_t\leq K}}
\left\|\prod_t T_{\lambda^{(t)},\lambda^{(t-1)}}\right\|_U
&\leq4^{K\delta}f^{\beta/\eta}
\sum_{j=1}^{\delta}2^j\binom{L+j-1}{j-1}\\
&\leq4^{K\delta}f^{\beta/\eta}\,
2^{\delta}\binom{L+\delta}{\delta-1}\\
&\leq(8\,4^K)^{\delta}f^{\beta/\eta}.
\end{aligned}
\tag{4}
$$

This count permits invalid combinations of upper and lower histories; they only increase the bound. It does not replace $f^{\beta/\eta}$ by a factorial estimate.

## Intersection contraction

For the fixed intersection $\eta$, induction from $S_{d-b}\times S_b$, Pieri's rule, and Frobenius reciprocity give

$$
g_{\mu,\alpha,\beta}
\leq\sum_{\substack{\kappa\subseteq\eta\\|\kappa|=d-b}}
\sum_{\rho,\sigma\vdash b}
c_{\kappa,\rho}^{\alpha}
c_{\kappa,\sigma}^{\beta}
g_{\tau,\rho,\sigma}.
\tag{5}
$$

The ordinary branching rule gives $f^{\beta/\eta}\leq f^\beta/f^\eta$. Use this inequality in (5), enlarge the endpoint sum to all partitions, and take induction dimensions and Kronecker dimensions. The result is

$$
\begin{aligned}
\sum_{\substack{\beta:\alpha\cap\beta=\eta}}
g_{\mu,\alpha,\beta}f^{\beta/\eta}
&\leq\binom db\frac{f^\tau}{f^\eta}
\sum_{\substack{\kappa\subseteq\eta\\|\kappa|=d-b}}
f^\kappa f^{\alpha/\kappa}.
\end{aligned}
\tag{6}
$$

This is the dimension sum isolated in [the smaller-deficit normalization](ward-hall-smaller-deficit-normalization.md). Restrict a standard tableau of $\alpha/\kappa$ to its $\delta$ cells in $\alpha/\eta$ and its $b-\delta$ cells in $\eta/\kappa$. The two standardized restrictions and the subset of labels assigned to the first piece recover the tableau, so

$$
f^{\alpha/\kappa}
\leq\binom b\delta
f^{\alpha/\eta}f^{\eta/\kappa}.
$$

The branching identity $\sum_{\kappa\vdash d-b}f^\kappa f^{\eta/\kappa}=f^\eta$ cancels the remaining common-subshape sum in (6). Thus

$$
\boxed{
\sum_{\substack{\beta:\alpha\cap\beta=\eta}}
g_{\mu,\alpha,\beta}f^{\beta/\eta}
\leq\binom b\delta\binom db f^\tau f^{\alpha/\eta}
\leq2^b\binom b\delta f^\mu f^{\alpha/\eta}.
}
\tag{7}
$$

The final step is [the established hook-dimension comparison](ward-hall-finite-tail.md#completion-of-the-bound). It holds throughout the partition range $d-b\geq\tau_1$ and does not require $b$ fixed. At $\delta=b$, (7) recovers the maximal-intersection contraction; its new content is the complete smaller-deficit range.

## Removal word

For a fixed initial $\alpha$, sum over all possible intersections $\eta$ with $|\alpha/\eta|=\delta$ supported in the first $K$ rows. Standard tableaux of $\alpha/\eta$ correspond to chains removing the $\delta$ cells from $\alpha$ in decreasing label order. Recording the row removed at each step determines the chain, hence its endpoint $\eta$ and its tableau. There are at most $K^\delta$ such row words. Therefore

$$
\sum_{\substack{\eta\subseteq\alpha\\|\alpha/\eta|=\delta\\
\alpha/\eta\text{ in first }K\text{ rows}}}
f^{\alpha/\eta}\leq K^\delta.
\tag{8}
$$

Combining (4), (7), and (8), then summing the $p(d)$ initial partitions, bounds the contribution of each positive deficit by

$$
\sum_{\substack{\text{retained paths of deficit }\delta\\q_t\leq K}}
g_{\mu,\alpha,\beta}
\left\|\prod_t T_{\lambda^{(t)},\lambda^{(t-1)}}\right\|_U
\leq2^b\binom b\delta(8K4^K)^\delta p(d)f^\mu.
\tag{9}
$$

In (9), the deficit in the sum is the fixed value $\delta$, with $1\leq\delta\leq b$. Summing the binomial bound over all positive deficits and adding the diagonal cost $p(d)f^\mu$ gives

$$
\begin{aligned}
\sum_{\substack{\text{retained paths}\\q_t\leq K}}
g_{\mu,\alpha,\beta}
\left\|\prod_t T_{\lambda^{(t)},\lambda^{(t-1)}}\right\|_U
&\leq\left[1+2^b\bigl((1+8K4^K)^b-1\bigr)\right]p(d)f^\mu\\
&\leq\bigl[2(1+8K4^K)\bigr]^b p(d)f^\mu.
\end{aligned}
\tag{10}
$$

The scalar divided-difference estimate is at most $C(\rho,U)$ for $\rho<1$, proving (1). The [entire fugacity estimate](ward-hall-grand-valuation.md) also gives

$$
\|X_\mu^{[K]}\|_{\rho,U}
\leq B_K^b p(d)f^\mu
\frac{\max(1,\rho)^b}{(U;U)_b}
(-\rho(1+U);U)_\infty,
\qquad 0\leq\rho<\infty,\quad0\leq U<1.
\tag{11}
$$

## Remaining scope

For every fixed $K$, all endpoint deficits now have a universal exponential tail cost, including transitions in which rows can gain cells and later lose them within the first $K$ rows. The common-subshape sum at $\delta<b$ creates only the binomial factor in (7), so smaller deficits are no longer a separate obstruction for this sector.

The remaining limitation is unbounded loss depth. The argument does not make the base uniform as $K\to\infty$: its upper-prefix encoding costs $4^{K\delta}$, and its removal-word sum costs $K^\delta$. Taking $K=b$ covers every retained path but loses the desired fixed exponential base. A weighted or signed replacement for these two factors is still required for the full all-tail Hall estimate.
