# Lower bound for retained Hall path entropy

Date: 2026-10-20. There are explicit initial shapes and characters with tail size $\delta$ for which the width expansion has $\delta^\delta$ distinct retained upper-row histories of length $\delta$. Even with both endpoint shapes fixed, there are $\delta!$ such histories. Thus a uniform $C^\delta$ bound on raw upper-row path count is impossible. This does not obstruct a bound of size $\exp(O(\delta\log(\delta+1)))$, a dimension-normalized estimate, or signed recombination of the grouped transition polynomials. The construction is a new derivation, not independently reviewed.

## Construction

Fix $\delta\geq1$, set $M=2\delta+1$, and define

$$
\lambda_i=M(\delta+2-i),\qquad 1\leq i\leq\delta+1,
\qquad
d=|\lambda|=\frac{M(\delta+1)(\delta+2)}2.
\tag{1}
$$

For every word $(k_1,\ldots,k_\delta)\in\{2,\ldots,\delta+1\}^\delta$, let

$$
\lambda^{(t)}
=\lambda-te_1+\sum_{s=1}^{t}e_{k_s},
\qquad 0\leq t\leq\delta.
\tag{2}
$$

All these shapes are strict partitions. The first adjacent gap is at least $M-2\delta=1$, and every other adjacent gap is at least $M-\delta>0$. Every transition lowers the first row by one. Only the first row loses boxes relative to $\lambda$, so every endpoint $\beta=\lambda^{(\delta)}$ has

$$
d-|\lambda\cap\beta|=\delta.
\tag{3}
$$

Different words give different complete upper-row histories, since $\lambda^{(t)}-\lambda^{(t-1)}=-e_1+e_{k_t}$ recovers each letter. Hence there are exactly $\delta^\delta$ histories in this constructed family.

## Complete transition coefficient

Consider one step $\alpha\to\beta=\alpha-e_1+e_k$, with $k\geq2$, in (2). Retain the Bernstein expansion and width-off-diagonal operator from [the width note](ward-hall-width.md):

$$
D_u=\sum_{r\geq0}u^rB_rh_r^\perp,
\qquad
T_u=D_u-\operatorname{diag}(u^{\alpha_1}).
$$

Inverse straightening at insertion row $\ell=1$ gives

$$
r=\beta_1=\alpha_1-1,
\qquad
\nu=(\beta_2,\beta_3,\ldots).
$$

The gaps in (1) ensure $\alpha_i\geq\nu_i\geq\alpha_{i+1}$, so $\alpha/\nu$ is a horizontal $r$-strip and this contribution has positive sign. Insertion row $\ell=2$ gives

$$
r=\beta_2-1,
\qquad
\nu=(\alpha_1,\beta_3,\beta_4,\ldots).
$$

This is also a horizontal $r$-strip removal, and the straightening sign is negative. Insertion in any row $\ell\geq3$ would require $\beta_2=\nu_2-1\leq\alpha_2-1$, whereas the present move has $\beta_2\geq\alpha_2$. No other insertion row is possible. Thus the complete transition coefficient, after combining every Bernstein contribution, is

$$
\boxed{
[s_\beta]T_us_\alpha
=u^{\alpha_1-1}-u^{\beta_2-1}\ne0.
}
\tag{4}
$$

The two exponents are distinct because $\alpha_1>\beta_2$. Thus each history in (2) is an actual nonzero Schur path in the width expansion, rather than a history allowed only by necessary prefix conditions. All histories have the same width sequence $(\lambda_1,\lambda_1-1,\ldots,\lambda_1-\delta)$.

## Character retention

Set $\mu=(d-\delta,\delta)$. For every endpoint $\beta$ in (2),

$$
\boxed{g_{\mu,\lambda,\beta}=1.}
\tag{5}
$$

To prove this, put $\eta=\lambda\cap\beta=\lambda-\delta e_1$. Since $|\eta|=d-\delta$, it is the unique common subshape of that size. The skew shape $\lambda/\eta$ is one row of $\delta$ cells. The skew shape $\beta/\eta$ is a horizontal $\delta$-strip: its additions to distinct rows occupy disjoint column intervals, since the initial adjacent row gaps are $M>\delta$.

Frobenius reciprocity and the restriction rule therefore give

$$
\begin{aligned}
\left\langle [\lambda]\otimes[\beta],
\operatorname{Ind}_{S_{d-\delta}\times S_\delta}^{S_d}
(\mathbf1\otimes\mathbf1)\right\rangle
&=
\dim\operatorname{Hom}_{S_\delta}
\left(\mathbf1,[\lambda/\eta]\otimes[\beta/\eta]\right)\\
&=1.
\end{aligned}
\tag{6}
$$

The last equality is Pieri's rule for the horizontal strip $\beta/\eta$. On the other hand,

$$
h_{d-\delta}h_\delta
=\sum_{a=0}^{\delta}s_{(d-a,a)}.
\tag{7}
$$

The intersection selection rule in [the fixed-tail note](ward-hall-finite-tail.md) excludes every $a<\delta$ from pairing with $[\lambda]\otimes[\beta]$, because their tail sizes are smaller than the endpoint deficit (3). Equations (6) and (7) force (5).

## Fixed endpoint

Restrict (2) to words in which every letter $2,\ldots,\delta+1$ occurs exactly once. The $\delta!$ permutations all have the same endpoint

$$
\beta=\lambda-\delta e_1+\sum_{i=2}^{\delta+1}e_i,
\tag{8}
$$

and all are retained by (5). Here $\beta/\eta$ consists of $\delta$ isolated cells in distinct rows and columns, and its skew representation is the regular representation of $S_\delta$. More generally, for every $\tau\vdash\delta$,

$$
g_{(d-\delta,\tau),\lambda,\beta}=f^\tau.
\tag{9}
$$

Indeed, replacing the second trivial representation in (6) by $[\tau]$ gives multiplicity $f^\tau$. Every constituent $\gamma$ of $h_{d-\delta}s_\tau$ has $\gamma_1\geq d-\delta$. Constituents with a larger first row are excluded by endpoint deficit. Equality forces $\gamma_{i+1}=\tau_i$ for every $i$, because the horizontal-strip inequalities give $\gamma_{i+1}\leq\tau_i$ and both tails have size $\delta$. Thus only $(d-\delta,\tau)$ survives, proving (9).

## Scope

The construction proves

$$
\log N_\delta\geq\delta\log\delta,
\qquad
\log N_\delta^{\mathrm{fixed\ endpoint}}
\geq\log(\delta!)
=\delta\log\delta-\delta+O(\log(\delta+1)).
$$

It identifies the sharpest plausible scale for a raw upper-history bound as at least $\exp(\Theta(\delta\log\delta))$. It does not prove that this scale is an upper bound. The complete factors (4) retain their powers of $u$, and summing histories within their common width sequence may create further cancellation. Moreover, the degree in (1) grows as $\delta^3$, and the representation dimension in the desired character estimate is not divided out here. No lower bound on the dimension-normalized grand trace follows from path count alone.

For this explicit family the retained $u$-valuation is particularly strong. At every step $\beta_2-1\geq M\delta-1$, and $\alpha_1-1>\beta_2-1$. Therefore every path product has valuation at least

$$
\delta(M\delta-1)=2\delta^3+\delta^2-\delta,
$$

and, for $0\leq U<1$, the sum of the coefficient norms of the path products in this family is at most

$$
\boxed{
\delta^\delta 2^\delta U^{\delta(M\delta-1)}.
}
\tag{10}
$$

For every fixed $U<1$ this is uniformly bounded as $\delta$ varies, and tends to zero as $\delta\to\infty$. Hence the superexponential raw count of this family is overwhelmed by its transition valuation at every fixed strict Hall radius. Multiplication by the common scalar divided-difference bound introduces the already established radius prefactor and at most a fixed-base exponential factor in $\delta$; it does not change that conclusion.
