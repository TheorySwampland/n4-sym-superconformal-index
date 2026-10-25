# Rank pole replacement and a uniform shell bound

Date: 2026-10-25. Batch 46, baseline `91b79cd`. The exploration entry was reread in full. This note treats an arbitrary finite collection of replacements of the two-axis rank poles. It proves exact collision-preserving shell grouping, a physical-degree remainder bound, and a Wiener estimate uniform in the number and size of the replacements. The important remaining cost is consequently in the coefficients of the localized source current, rather than in these complete pole carriers.

The [all-degree Ward reduction](cumulative-all-source-rank-pole-46.md) and the [centered source transfer](cumulative-meixner-rank-transfer-46.md) motivate the construction. Its application to a complete physical source still requires coherent control of the source's Laurent coefficients and rank shifts. A finite pole classification alone does not give that control. No improved original-index entropy bound is claimed, and no numerical computation is used. The new derivation awaits separate review.

## An arbitrary replacement pattern

Let $\mathbf a=(a_b)_{b\ge1}$ be any finitely supported sequence of nonnegative integers. Set

$$
q_b=t^{a_b}u^b,\qquad A(\mathbf a)=\sum_{b\ge1}a_b,
$$

$$
\Xi_{\mathbf a}(\zeta;t,u)
=\frac1{1-\zeta}\prod_{j\ge1}\frac1{1-\zeta t^j}
\prod_{b\ge1}\frac1{1-\zeta q_b},
\qquad
S_{\mathbf a}=(t;t)_\infty\prod_{b\ge1}(1-q_b),
$$

$$
R_N^{\mathbf a}=S_{\mathbf a}[\zeta^N]\Xi_{\mathbf a}.
\tag{1}
$$

Thus the pole $\zeta=u^{-b}$ is replaced by $\zeta=(t^{a_b}u^b)^{-1}$, rather than treating the two poles as unrelated added contributions. The original two-axis carrier is $\mathbf a=0$. Assign scalar degree one to both $t$ and $u$; the physical height on this boundary is twice scalar degree. Work in the radial Laurent completion obtained by setting $t=\rho T$, $u=\rho U$ and taking coefficients in $\mathbb C[T^{\pm1},U^{\pm1}][[\rho]]$.

The pole at one has normalized residue contribution one. For $k\ge1$, the full radial shell consists of

$$
\mathcal X_k^{\mathbf a}
=\{t^k\}\ \cup\ \{t^{a_b}u^b:a_b+b=k\}.
\tag{2}
$$

It has at most $k+1$ nodes. These are distinct monomials before specialization; their numerical values may coincide at physical angular phases.

## Exact complete shell

Write $s_k=|\mathcal X_k^{\mathbf a}|$ and factor

$$
\Xi_{\mathbf a}(\zeta)
=Q_k(\zeta)\prod_{x\in\mathcal X_k^{\mathbf a}}(1-\zeta x)^{-1}.
$$

The complete level-$k$ contribution is

$$
\boxed{
F_{k,N}^{\mathbf a}
=S_{\mathbf a}
\sum_{x\in\mathcal X_k^{\mathbf a}}
\frac{x^{N+s_k-1}Q_k(x^{-1})}
{\prod_{y\in\mathcal X_k^{\mathbf a},\ y\ne x}(x-y)}.
}
\tag{3}
$$

All factors in $Q_k$ below radial level $k$ are inverted before radial expansion, and all higher factors are expanded forward. Formula (3) is the divided difference of order $s_k-1$ of $z^{N+s_k-1}Q_k(z^{-1})$. It defines the entire shell at every collision, without dividing by an angular quantity after taking an absolute norm.

For clarity, the elementary algebra behind this statement works for every integer exponent. If $s\ge1$ and $[x_1,\ldots,x_s]$ denotes a divided difference, then

$$
[x_1,\ldots,x_s]z^L=
\begin{cases}
h_{L-s+1}(x_1,\ldots,x_s),&L\ge s-1,\\
0,&0\le L<s-1,\\
(-1)^{s-1}(x_1\cdots x_s)^{-1}
h_{-L-1}(x_1^{-1},\ldots,x_s^{-1}),&L<0.
\end{cases}
\tag{4}
$$

Here $h_0=1$. Every case is a finite Laurent polynomial, including the Hermite value when nodes coincide. If all nodes have modulus $r^k$, its coefficient norm is respectively

$$
\binom{L}{s-1}r^{k(L-s+1)},\quad 0,\quad
\binom{-L+s-2}{s-1}r^{k(L-s+1)}.
\tag{5}
$$

Substituting monomials for the nodes can only decrease this upper bound by merging coefficients. Thus the higher-shell collision cancellation is as explicit as the paired divided difference in batch 45.

## Exact remaining-contour degree

Cross the pole at one and every shell through $K\ge0$. Let $\mathcal E_{K,N}^{\mathbf a}$ be the remaining rank-contour coefficient, including $S_{\mathbf a}$. Then

$$
\boxed{
R_N^{\mathbf a}
=1+\sum_{k=1}^{K}F_{k,N}^{\mathbf a}
+\mathcal E_{K,N}^{\mathbf a}.
}
\tag{6}
$$

Its exact occupation-count lower bound is

$$
\boxed{
\operatorname{ord}_\rho\mathcal E_{K,N}^{\mathbf a}
\ge (K+1)(N+K+1)-\Lambda_K(\mathbf a),
}
\tag{7}
$$

where

$$
\Lambda_K(\mathbf a)
=\sum_{b=1}^{K}\min\{a_b,K+1-b\}
\le A(\mathbf a).
\tag{8}
$$

To prove (7), list all pole monomials of degree at most $K$, including the degree-zero monomial one. Let their number be $n_K$ and the sum of their degrees be $d_K$. In the outer Laurent product, these factors contribute the prefactor $\zeta^{-n_K}\rho^{-d_K}$. If $A$ is the total occupation in the inverted low factors and $B$ that in the forward high factors, then

$$
B-A-n_K=N.
$$

Every high occupation has degree at least $K+1$ and every low reciprocal occupation degree at least $-K$. Therefore the radial degree is at least

$$
-d_K+(K+1)B-KA
=(K+1)N+\sum_{\text{low pole }q}(K+1-\deg q)+A.
\tag{9}
$$

For the two-axis pole list, the sum in (9) is $(K+1)^2$. Replacing $u^b$ of degree $b$ by $t^{a_b}u^b$ of degree $b+a_b$ reduces it by exactly $\min\{a_b,K+1-b\}$ when $b\le K$, and by zero otherwise. This proves (7). It also proves local finiteness of the outer Laurent series, by bounding the occupations at every fixed radial degree.

In particular, through scalar degree $D$ it suffices to keep every shell through any $K$ satisfying

$$
(K+1)(N+K+1)>D+A(\mathbf a).
\tag{10}
$$

This is a rank-dependent finite cutoff for an arbitrary replacement pattern. The loss depends on the total displacement of the poles; it does not contain $K A(\mathbf a)$.

## Uniform Wiener bound

For a radial Laurent series define

$$
\|F\|_r=\sum_{i,j}|[t^iu^j]F|r^{i+j},
\qquad r=e^{-\tau},\quad\tau>0.
$$

All replacements move a pole monomial to larger radial degree. Hence the positive coefficient series $[\zeta^N]\Xi_{\mathbf a}$ is bounded at $|t|=|u|=r$ by the unshifted positive two-axis series. Also

$$
\|S_{\mathbf a}\|_r\le\prod_{j\ge1}(1+r^j)^2.
$$

These observations give a bound uniform in $N$ and in the entire pattern:

$$
\boxed{\|R_N^{\mathbf a}\|_{e^{-\tau}}
\le\prod_{j\ge1}\left(\frac{1+e^{-\tau j}}{1-e^{-\tau j}}\right)^2
\le e^{\pi^2/(2\tau)}.}
\tag{11}
$$

There is also a useful shell remainder estimate. Put

$$
W_{K,N}=(K+\tfrac12)N+K^2+K+\tfrac12.
$$

Using a rank contour of modulus $r^{-(K+1/2)}$ in the outer Laurent expansion gives

$$
\boxed{
\|\mathcal E_{K,N}^{\mathbf a}\|_{e^{-\tau}}
\le
\frac{\exp(7\pi^2/(6\tau))}
{(1-e^{-\tau/2})^{K+1}}
\exp\{-\tau[W_{K,N}-A(\mathbf a)]\}.
}
\tag{12}
$$

Here is a uniform product estimate justifying (12). The degree-zero pole costs at most $(1-r^{1/2})^{-1}$. The $t$-axis poles on both sides of the contour cost at most two copies of
$P_{1/2}(r)=\prod_{j\ge0}(1-r^{j+1/2})^{-1}$. The shifted $u$ poles with $b>K$ cost at most one more such copy, because $a_b+b\ge b$. There are at most $K$ remaining $u$ poles, each costing at most $(1-r^{1/2})^{-1}$ regardless of its displacement. Finally,

$$
\log P_{1/2}(e^{-\tau})\le\frac{\pi^2}{3\tau},
\qquad \log\|S_{\mathbf a}\|_{e^{-\tau}}\le\frac{\pi^2}{6\tau}.
$$

The radial prefactor is
$(K+1/2)N+\sum_{\deg q\le K}(K+1/2-\deg q)$.
Its unshifted value is $W_{K,N}$, and its decrease under replacement is at most $A(\mathbf a)$. This proves (12). The same proof works with coefficientwise geometric majorants, so (12) is a Wiener bound, not merely a pointwise contour estimate.

Since $F_{K,N}^{\mathbf a}=\mathcal E_{K-1,N}^{\mathbf a}-\mathcal E_{K,N}^{\mathbf a}$, equation (12) also bounds each complete shell without estimating separate colliding residues. For fixed $\tau$ and $K=O(N)$, its product prefactor has logarithm $O(N)$; all area-scale growth must come from source coefficients or their pole-displacement budgets.

## Application to a localized source trace

A finite diagonal polynomial on Hall–Littlewood multiplicities has the form

$$
B(m_1,m_2,\ldots)
=\sum_{\mathbf a}c_{\mathbf a}(t,u)
\prod_b t^{a_bm_b}.
\tag{13}
$$

Under the geometric multiplicity weight $u^{|\lambda|}\zeta^{\ell(\lambda)}$, its trace is exactly

$$
\operatorname{Tr}(u^{\mathsf D}L_\zeta B)
=\frac1{(\zeta u;u)_\infty}
\sum_{\mathbf a}c_{\mathbf a}(t,u)
\prod_b\frac{1-\zeta u^b}{1-\zeta t^{a_b}u^b}.
\tag{14}
$$

After the $t$-reference factor is included, (14) is a finite linear combination of the pole carriers (1). The normalization change from $S=(t;t)_\infty(u;u)_\infty$ is

$$
P_{\mathbf a}=\frac S{S_{\mathbf a}}
=\prod_{a_b>0}\frac{1-u^b}{1-t^{a_b}u^b},
\qquad
\boxed{\|P_{\mathbf a}\|_{e^{-\tau}}\le e^{\pi^2/(4\tau)}.}
\tag{15}
$$

This estimate is also uniform in the pattern: every $b$ occurs at most once, and the numerator and denominator are majorized by the full products in $r^b$. Exact bulk centering is the identity $\sum_{\mathbf a}c_{\mathbf a}P_{\mathbf a}=0$ for a nonempty normalized source coefficient. When it holds, its rank coefficient can be written as

$$
\sum_{\mathbf a}c_{\mathbf a}P_{\mathbf a}
(R_N^{\mathbf a}-1).
\tag{16}
$$

Thus the vacuum cancellation can be preserved before the shell norm.

The obstruction in applying this immediately to all physical source jets is explicit. The Ward algorithm can also produce a Laurent coefficient $t^iu^j\zeta^s$ multiplying (14). Such a term has remainder bound

$$
\operatorname{ord}_\rho
\bigl[t^iu^j\mathcal E_{K,N-s}^{\mathbf a}\bigr]
\ge (K+1)(N+K+1)
-\bigl[(K+1)s+A(\mathbf a)-i-j\bigr].
\tag{17}
$$

The source's own physical degree adds to the right side. Formula (17) is the exact budget to control coherently. Normal-ordering a large falling-factorial occupation polynomial separately can introduce negative $t$ powers of quadratic size, even though the original polynomial and the complete current are regular. Likewise a positive rank shift $s$ costs $(K+1)s$. Neither cost is controlled merely by knowing the locations of the finite mixed poles.

The [whole-vertex estimate](cumulative-meixner-rank-transfer-46.md#finite-vertex-product-at-complex-phase) avoids taking those falling-factorial coefficients apart. What is still required is a representation of the complete centered physical source whose sum of coefficients and budget in (17) remain controlled through the rank-dependent shell cutoff. Equations (7), (12), and (15) show that the resulting complete pole carriers would themselves introduce only the stated uniform costs. They do not establish that missing source representation or a new $N^2$ upper rate.
