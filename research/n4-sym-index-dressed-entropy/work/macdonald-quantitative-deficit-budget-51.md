# Quantitative budget for the polar deficit assembly

Date: 2026-10-27. Batch 51, starting from 8488b1e. This note makes the structural constants in the depth-one fixed-deficit assembly explicit. A term at deficit \(d\) has at most \(2d\) active variables, at most \(4d^2+3d+1\) denominator occurrences in a conservative marked-edge presentation, and cleared normal order at most \(d\). Its complete source has logarithmic coefficient cost \(O((d+1)\sqrt{D+1})\).

The remaining assembly costs are bounded by \(O(d^2+d\log(2+N+D+k+d))\). Combined with the companion [quantitative continued-flow theorem](macdonald-quantitative-active-flow-band-51.md), these estimates give a prescribed band \(d\le N^{2/3}/\log(N+2)\) with subquadratic total coefficient cost. The uniform scalar-residue weights can be included.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. The exact identity being budgeted is the [fixed-deficit polar assembly](macdonald-fixed-deficit-polar-reduction-50.md). No new constant-term scan, numerical computation, old calculation, or independent review is used. All constants denoted \(C\) below are absolute unless a dependence is displayed.

## Deficit variables and order of operation

Use

\[
N=2m,\qquad 0\le d<m,\qquad j=m-d,
\qquad t=-s/p,\qquad u=p^2,\qquad h=1-s^2,\qquad q=-sz.
\tag{1}
\]

The selected singular even cycles have counts \(c_\ell\) at length \(2\ell\). Write

\[
Q=\sum_\ell(\ell-1)c_\ell,\qquad
R=\sum_\ell c_\ell-(m-d),\qquad
n=2(d-R-Q).
\tag{2}
\]

The exact assembly imposes

\[
R,Q\ge0,\qquad R+Q\le d,\qquad
\ell\le Q+1\le d+1.
\tag{3}
\]

The selected transposition count is
\(c_1=m-d+R-\sum_{\ell\ge2}c_\ell\). The scalar baseline is the sector \(n=0\), equivalently \(R+Q=d\).

First use the completed regular-cycle operator and truncate its normalized paired dressing through normal order \(R\). The exact active-subset identity then leaves at most \(2R\) selected centers. Only afterward expand the remaining regular-cycle operators as

\[
\mathcal H_C
=\mathcal P_C-\frac{\mathcal D_C}{1-s^{|C|}}.
\tag{4}
\]

This order matters. Expanding the subtractions first and assigning separate normal jets to their poles would obscure cancellations already proved in the exact assembly and would unnecessarily enlarge the active alphabet.

The expansion (4) does not add variables. An alternating evaluation can only identify or remove core variables. Therefore every resulting continued graph has

\[
\boxed{V\le n+2R=2(d-Q)\le2d.}
\tag{5}
\]

All source and normal coefficients still come from the original common convergence chamber.

## Cleared normal order

A permutation on the residual \(n\) core coordinates has at most \(e\le n/2\) even cycles. After (4), some supply explicit scalar cycle poles, while the remaining geometric graph supplies at most the complementary even-cycle poles. Their total order is at most \(e\); positive-color cycles are nonresonant at the scalar wall.

Consequently the coefficient of normal order \(R\) in the completed core can be computed after clearing at most \(h^e\), with Taylor order

\[
\boxed{J_0=R+e\le R+\frac n2=d-Q\le d.}
\tag{6}
\]

The sparse paired dressing has already been truncated through order \(R\). The extra clearing order in (6) does not activate new selected centers. It is a budget for evaluating the remaining continued graph terms and their scalar cycle units.

Normal derivatives are not extracted by setting \(h=0\) in an uncompleted integrand. The continued-flow theorem receives the geometric graph and the normal order (6), or an equivalent derivative family defined first in the original chamber.

## Denominator occurrence

Before any optional derivative expansion, the following occurrence count is sufficient.

| Origin | Maximum occurrence count |
| --- | ---: |
| Depth-one core color denominator, including its diagonal factors | \(n^2\) |
| Remaining permutation edges | \(n\) |
| Sparse zero-source paired defects after factoring squared ratios | \(2R\) |
| Extra scalar denominator from the complete \(SU\) quotient | \(1\) |

For the third row, the total multiplicity of factors
\((1-p^{-2}\alpha)^{-a}\) in the normalized normal jet is at most \(R\). A squared ratio is factored as

\[
1-\xi^2r^2=(1-\xi r)(1+\xi r)
\tag{7}
\]

with the same original auxiliary color \(\xi\) before its specialization. Each multiplicity therefore contributes two ordinary signed directed edges. There is no separate factor proportional to the number of original paired interactions.

The geometric graph input can thus be chosen with

\[
E_0\le n^2+n+2R+1.
\tag{8}
\]

If a derivative presentation is used, a product-rule normal derivative adds at most one denominator occurrence per derivative. Allowing the entire cleared order (6) again is a conservative bound, even though some of that order has already been spent on the sparse jet. It gives

\[
\begin{aligned}
E&\le E_0+J_0\\
&\le n^2+n+2R+(d-Q)+1\\
&=n^2+3(d-Q)+1.
\end{aligned}
\]

In particular,

\[
\boxed{E\le4d^2+3d+1.}
\tag{9}
\]

The graph edge weights have nome and \(s\) exponents of absolute value at most one when the explicit cycle units are kept outside the graph: they are signed zero-color edges or signed \(s/p\) edges, together with the scalar \(1-p\) denominator. If scalar cycle factors are also included in the generic binomial bookkeeping, the safe bound is

\[
\boxed{L\le2(d+1)}
\tag{10}
\]

for their exponent size. These counts include loops and parallel edges. A zero-core scalar term requires no fictitious gauge variable.

## Weighted active-center multiplicity

The selected center of a \(2\ell\)-cycle has weight \(\ell\). Let \(b_\ell\) be the number of active centers of that weight, and set

\[
B_{\mathrm{act}}=\sum_\ell b_\ell\le2R,\qquad
L_{\mathrm{act}}=\sum_\ell\ell b_\ell.
\]

Because the active excess is at most the total excess \(Q\),

\[
\boxed{
L_{\mathrm{act}}
\le B_{\mathrm{act}}+Q
\le2R+Q\le2d,
\qquad n+L_{\mathrm{act}}\le2d-Q.
}
\tag{11}
\]

Using \((d+1)B_{\mathrm{act}}\) here would introduce an unnecessary extra power of \(d\).

The exact sum of squared center weights satisfies

\[
S_2=\sum_\ell\ell^2c_\ell
=\sum_\ell\ell c_\ell+\sum_\ell\ell(\ell-1)c_\ell
\le m+Q(Q+1).
\tag{12}
\]

Hence the scalar color-loop multiplicity is at most
\(2S_2\le N+2d(d+1)\).

For a representative active set, the total nonloop color multiplicity is at most

\[
2nL_{\mathrm{act}}
+4\sum_{\alpha<\beta}\ell_\alpha\ell_\beta
\le2L_{\mathrm{act}}(n+L_{\mathrm{act}})
\le8d^2.
\tag{13}
\]

Thus all normalized color factors needed for one active-subset representative can be treated as a product of at most

\[
\boxed{M_{\mathrm{col}}\le N+10d^2+2d}
\tag{14}
\]

unit factors at \(h=0\). Only a normal jet of order at most \(d\) is used; (14) is not a denominator count for the completed graph.

## Sparse jet presentation cost

For one normalized theta ratio, the zero-source part is

\[
\frac{1-x}{1-(1-h)x}
=(1+hu)^{-1},\qquad u=\frac{x}{1-x}.
\tag{15}
\]

The coefficient of order \(a\) uses \(u^a\), not the original large power of the denominator. For a product of \(M_{\mathrm{col}}\) such unit factors, the coefficient sum of the rational presentation at order \(a\) is bounded by
\(\binom{M_{\mathrm{col}}+a-1}{a}\).
The denominators of the \(u\)'s remain inside the continued graph; they are not assigned coefficient norm one.

Every nonconstant source-positive theta factor supplies at least one power of \(h\). Through source degree \(D\), its mode choices and the remaining Taylor coefficients are bounded by powers of \(D+d+1\). The direct selection argument from the sparse-jet identity gives, uniformly through normal order \(d\), a presentation cost bounded by

\[
(d+1)^2
\left[C(M_{\mathrm{col}}+d+1)(D+1)^2\right]^d.
\tag{16}
\]

The paired Schur source starts at order \(h^2\). Its trace polynomial has coefficient sum at most

\[
4S_2+4L_{\mathrm{act}}(n+L_{\mathrm{act}})
\le C(N+d^2+1).
\tag{17}
\]

For source mode \(\nu\) even,

\[
\frac{z^\nu(1-v^{\nu/2})^2}
{\nu(1-v^{\nu/2}z^\nu)}
=\frac1\nu\sum_{a\ge1}z^{a\nu}
\left(v^{(a-1)\nu/2}
-2v^{a\nu/2}
+v^{(a+1)\nu/2}\right).
\tag{18}
\]

At source degree at most \(D\), all powers of \(v\) in (18) are at most \(D\). Their normal coefficients are bounded by powers of \(D+d+1\); source divisor counts contribute at most a polynomial in \(D+1\). Since each activated logarithmic factor costs at least two normal powers, exponentiating through order \(d\) adds only
\(\exp(O(d\log(2+N+D+d)))\).

Combining (14)--(18), including the active-subset Möbius sum of at most \(2^{2R}\) terms, yields the uniform presentation estimate

\[
\boxed{
\log \mathcal J_{\mathrm{sparse}}
\le C d\log(2+N+D+d).
}
\tag{19}
\]

This estimate concerns the finite Laurent coefficients multiplying the rational graph basis. The graph denominator multiplicity is still the one in (8)--(9).

The sparse source numerator has nome and gauge bandwidth \(O(D+d)\). The full core numerator
\(\prod_{i,k}(1-pW_i/W_k)\) has coefficient norm at most \(2^{n^2}\) and bandwidth \(O(n^2)\). After any alternating core identifications, these bounds do not increase. Together with an insertion of degree \(k\), one may use input bands

\[
\boxed{
T_p\le C(D+d^2+1),\qquad
T_{\mathrm{gauge}}\le C(k+D+d^2+1).
}
\tag{20}
\]

The finite source numerator has \(s\)-power band \(O(D+d^2+1)\). The original-rank scalar power of \(s\), of size \(O(N^2)\), is kept separately below.

## Complete source with explicit color count

The core's complete depth-one relative source is

\[
\log\mathcal B_n^U
=\sum_{\nu\ge1}
\frac{z^\nu(1+p^\nu)(1-(-s)^\nu)(1-(-s/p)^\nu)}
{\nu(1-(-sz)^\nu)}
X_\nu(W).
\tag{21}
\]

Expand the geometric source denominator before the plethystic exponential. There are at most \(8n^2\) Euler letters per source level. For the full \(SU\) source, including the abelian inverse, \(8(n^2+1)\) is sufficient.

At total source degree \(D\), every nome or gauge exponent is bounded by \(D\) in the appropriate total band, and the \(s\)-exponent lies between zero and \(2D\). Indeed a letter at source level \(a\) has an \(s\)-exponent at most \(2a\). Thus the coefficient at each source degree is a finite Laurent polynomial in the gauge and nome variables and a finite polynomial in \(s\).

For \(R_z=e^{-\eta}\), a safe absolute coefficient majorant is

\[
\prod_{a\ge1}(1-R_z^a)^{-8(n^2+1)}.
\]

The elementary inequality
\((e^{\eta b}-1)^{-1}\le(\eta b)^{-1}\) gives logarithm at most

\[
\frac{4\pi^2(n^2+1)}{3\eta}.
\]

Removing the source weights through degree \(D\) and optimizing \(\eta\) proves

\[
\boxed{
\sum_{e=0}^{D}
\|[z^e]\mathcal B_n^\star\|_{\ell^1(p,s,W)}
\le
\exp\!\left(C\sqrt{n^2+1}\sqrt{D+1}\right)
\le e^{C(d+1)\sqrt{D+1}}.
}
\tag{22}
\]

Here \(\mathcal B_n^{SU}\) includes the source part of the abelian inverse; for a zero core only that inverse is needed. Numerator Euler factors are covered by the same majorant.

For an explicit normal jet, the identity

\[
[h^b]s^M=(-1)^b\binom{M/2}{b}
\]

and \(0\le M\le2D\) give an additional factor at most

\[
(J+1)(D+J+1)^J
\tag{23}
\]

through order \(J\). Alternatively, the finite \(s\)-band can be passed directly to the continued-flow estimate, which handles its own auxiliary and normal derivatives. No uniform-in-\(d\) source constant is inferred from the previous fixed-deficit theorem: the explicit Euler count in (21)--(22) supplies it.

The scalar zero-source abelian inverse is

\[
\frac{(1+s)(1+s/p)}{1-p}.
\tag{24}
\]

It adds only the scalar denominator counted in (8), a fixed numerator, and its retained finite normal jet. The same source and graph budgets therefore apply to the zero-core \(SU\) terms without introducing \(SU(0)\).

## Cycle and scalar assembly cost

The long-cycle type is a partition of \(Q\), with \(R+Q\le d\). Therefore

\[
\#\mathcal T_d(N)
\le(d+1)^2p(d)
\le(d+1)^2
\exp\!\left(\pi\sqrt{\frac{2d}{3}}\right)
\tag{25}
\]

for \(d\ge1\). The last estimate follows directly from the partition Euler product and the same geometric-series inequality used above. A cruder exponential-in-\(d\) count would also suffice.

Active weight types satisfy \(\sum b_\ell\le2R\). Their number is at most
\(\binom{2d+d+1}{d+1}\le2^{3d+1}\).
Their embedding multiplicity is bounded by

\[
\prod_\ell\binom{c_\ell}{b_\ell}
\le(N+1)^{2R}\le(N+1)^{2d}.
\tag{26}
\]

The active Möbius sum costs at most \(2^{2d}\). Expanding the remaining \(\mathcal H_C\)'s costs at most \(2^{n/2}\le2^d\). The sum over core permutations is divided by its exact \(n!\); a uniform graph bound therefore requires no extra factorial cost.

The numerical selected-cycle coefficient

\[
\frac1{\prod_\ell(2\ell)^{c_\ell}c_\ell!}
\]

does not increase the estimate. The physical monomial is \(p^{N^2-n^2}\); it enlarges the requested core window to radius at most \(P+N^2\).

For the explicit scalar cycle units

\[
U_\ell(h)=\frac h{1-(1-h)^\ell},
\qquad \ell\le d+1,
\]

take \(|h|\le1/[8(d+1)]\). Their denominators divided by \(h\) stay within a fixed relative distance of \(\ell\), and \(|U_\ell|\le2/\ell\le1\) for \(\ell\ge2\). Thus any required Taylor coefficient of their product is bounded by
\([8(d+1)]^J\).
The original-rank scalar factor

\[
(1-h)^{-\left(\binom N2-\binom n2\right)/2}
\]

through order \(d\) costs at most
\((d+1)(1+N^2+d)^d\).
Optional product-rule allocations among at most \(E_0\) factors cost at most
\((E_0+d+1)^d\).

Finally, on a core compact alphabet, \(X_n\in[0,(2d)^2]\). A degree-\(k\) insertion has Fourier coefficient norm at most

\[
(2k+1)^{(n-1)/2}M_d(f)
\]

when \(n\ge1\), and magnitude \(|f(0)|\) when \(n=0\). Combining this with (19), (22), (25)--(26), the core numerator, and the scalar jets gives the non-flow budget

\[
\boxed{
\log C_{\mathrm{assembly}}
\le C\left[
(d+1)^2
+(d+1)\log(2+N+D+k+d)
+(d+1)\sqrt{D+1}
\right].
}
\tag{27}
\]

The insertion factor \(M_d(f)\) is kept separately. Formula (27) contains no hidden fixed-\(d\) constant.

## Quantitative flow interface and prescribed band

The companion [quantitative active-flow theorem](macdonald-quantitative-active-flow-band-51.md) uses fundamental circuits to control the auxiliary specialization. Its logarithmic flow cost is bounded in terms of

\[
E(V+1)\log(E+2)
\]

and a term of size \(E+J\) times the logarithm of the finite window and input bands. Applying (5)--(10), (20), and (27) gives an absolute \(C\) such that, for \(M_d(f)>0\),

\[
\boxed{
\log\!\left(
1+\frac{\|\mathcal L^\star_{N,m-d}(f)\|_{P,D}}{M_d(f)}
\right)
\le C\left[
(d+1)^3\log(d+2)
+(d+1)^2\log(2+N+P+D+k)
+(d+1)\sqrt{D+1}
\right],
\quad \star=U,SU.
}
\tag{28}
\]

For \(d\ge1\),
\(M_d(f)=\sup_{0\le X\le(2d)^2}|f(X)|\);
for \(d=0\), set \(M_0(f)=|f(0)|\).
If this quantity is zero, the relevant coefficient is zero and the normalized inequality is unnecessary.

Fix \(L\) and take \(P,D,k\le LN^2\). For sufficiently large even \(N\), put

\[
B_N=\left\lfloor\frac{N^{2/3}}{\log(N+2)}\right\rfloor<m.
\tag{29}
\]

For insertions \(f_{N,d}\) with \(M_d(f_{N,d})\le1\), equation (28) implies

\[
\boxed{
\log\!\left(
1+\sum_{d=0}^{B_N}
\|\mathcal L^\star_{N,m-d}(f_{N,d})\|_{P,D}
\right)
=O_L\!\left(
\frac{N^2}{\log^2(N+2)}
+\frac{N^{5/3}}{\log(N+2)}
\right)
=o(N^2).
}
\tag{30}
\]

The literal original central and diffuse filters, with any nonnegative first-mode mark and total degree at most \(LN^2\), satisfy the required compact bound. Their normalization remains \(N^2\), and the scalar baseline is included.

## Uniform scalar-residue weight

The scalar-residue weights already have a common bound over every polar order, not merely over a fixed deficit. For scalar charge \(Q_N\), they are

\[
w_j(Q_N)
=\frac{(Q_N/2+1)_{j-1}}{(j-1)!},
\qquad 1\le j\le m,
\tag{31}
\]

with the common scalar \(-(-1)^{Q_N}p^{Q_N}/2\). If \(|Q_N|\le LN^2\), then

\[
|w_j(Q_N)|
\le
\frac{(1+|Q_N|/2+m)^{j-1}}{(j-1)!},
\]

and therefore

\[
\boxed{
\sum_{j=1}^{m}|w_j(Q_N)|
\le e^{C_LN\log(N+1)}.
}
\tag{32}
\]

This estimate is simultaneous in all \(j\). It applies to the selected growing band in (30) without any exchange of fixed-deficit constants. The monomial \(p^{Q_N}\) enlarges the nome window by at most \(LN^2\), which remains within the regime of (28)--(30).

Thus the same prescribed band, after the actual scalar-residue weights are included, has logarithmic cost at most the right side of (30) plus \(O_L(N\log(N+1))\), still \(o(N^2)\).

## Scope

The quantified bookkeeping and continued-flow estimate control the first \(B_N+1\) polar layers counted downward from the highest pole. This is a prescribed growing partial band on the terminating slice \(u=p^2\), with the full source, the original filters, all scalar baselines in the band, and both physical gauge normalizations.

The layers below that band have not been summed or bounded by this argument. No complete-pole estimate, independent-\(u\) extension, or entropy conclusion is asserted.
