# Quantitative signed flow and a prescribed growing polar band

Date: 2026-10-27. Batch 51, from `8488b1e`. The constants in the depth-one active-center argument can be bounded uniformly in the polar deficit. The resulting estimate controls the prescribed band

\[
0\le d\le B_N,
\qquad
B_N=\left\lfloor\frac{N^{2/3}}{\log(N+2)}\right\rfloor,
\tag{1}
\]

with subquadratic logarithmic coefficient cost. This holds for the full transverse source, both physical gauge groups, the scalar baseline, and the original central or diffuse filter with any nonnegative first-mode mark. The common scalar-residue weights can also be included uniformly on this band.

The argument quantifies the actual [fixed-deficit assembly](macdonald-fixed-deficit-polar-reduction-50.md), rather than extrapolating unspecified fixed-rank constants. The companion [structured budget](macdonald-quantitative-deficit-budget-51.md) records its graph, normal-jet, source, and combinatorial sizes. The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. No numerical computation, scan, old calculation, or independent review was used.

## Uniform bound

Retain

\[
N=2m,\qquad t=-s/p,\qquad u=p^2,
\qquad h=1-s^2,\qquad q=-sz,
\qquad 0\le d<m.
\]

All currents and normal coefficients use the defining-chamber continuation. Write

\[
\mathcal L^G_{N,m-d}(f)
=[h^{-(m-d)}]\mathcal I_N^G[f(X_N)],
\qquad
\|H\|_{P,D}
=\sum_{a=0}^{D}\sum_{|\nu|\le P}|[p^\nu z^a]H|,
\tag{2}
\]

for \(G=U,SU\). For a finite polynomial \(f\) of degree at most \(k\), set

\[
M_d(f)=\sup_{0\le X\le(2d)^2}|f(X)|\quad(d\ge1),
\qquad M_0(f)=|f(0)|.
\tag{3}
\]

There is an absolute constant \(C\), independent of \(d,N,P,D,k\), such that

\[
\boxed{
\|\mathcal L^G_{N,m-d}(f)\|_{P,D}
\le M_d(f)\exp\!\left(C\mathcal B(d;N,P,D,k)\right),
}
\tag{4}
\]

where

\[
\boxed{
\begin{aligned}
\mathcal B(d;N,P,D,k)
={}&(d+1)^3\log(d+2)\\
&+(d+1)^2\log(2+N+P+D+k)\\
&+(d+1)\sqrt{D+1}.
\end{aligned}
}
\tag{5}
\]

If \(M_d(f)=0\), the corresponding insertion is zero on every residual alphabet and the left side is zero. Physical nome translations are kept before the norm is taken; they enter the logarithm in the second line of (5).

## Quantitative graph lemma

Consider a continued geometric constant term on a directed multigraph with \(V\) vertices and \(E\) edge occurrences. Parallel occurrences count separately. Its edge weights are

\[
w_e=\epsilon_e s^{a_e}p^{b_e},
\qquad \epsilon_e\in\{1,-1\},
\qquad |a_e|,|b_e|\le L,
\qquad L\ge1.
\]

Let \(A\) be the incidence matrix, and insert one monomial \(p^\alpha s^\eta W^{-\beta}\), with \(\|\beta\|_1\le K\). First interpret the geometric factors with independent edge variables in a convergence chamber, and then perform the prescribed meromorphic specialization. The actual graphs considered here have a well-defined generic specialization.

For any integer \(b\) with \(|b|\le J\), put

\[
\mathcal T_\beta
=\operatorname{CT}_{\mathrm{phys}}
\left[
p^\alpha s^\eta W^{-\beta}
\prod_e(1-w_eW^{A_e})^{-1}
\right].
\]

There is an absolute \(C\) such that

\[
\boxed{
\begin{aligned}
\log\left(1+\sum_{|\nu|\le P}
|[p^\nu h^b]\mathcal T_\beta|\right)
\le C\bigl[&E(V+1)\log(E+2)\\
&+(E+J+1)\log\mathcal R\bigr],
\end{aligned}
}
\tag{6}
\]

where one may take

\[
\mathcal R
=2+P+|\alpha|+|\eta|
+L(V+1)(K+E+J+1)+E+J.
\tag{7}
\]

The same estimate, multiplied by the input Laurent coefficient norm, holds for a finite sum of monomials obeying these bandwidth bounds. The essential dependence is \(EV\log E\), not an unspecified graph constant.

## Forest cone and auxiliary height

The underlying flow series is

\[
\sum_{\substack{x\ge0,\ x\in\mathbb Z^E\\Ax=\beta}}v^x.
\tag{8}
\]

Use the rational vertex-cone identity and the small generic lower-bound perturbation from the [fixed-graph proof](macdonald-fixed-rank-signed-window-bound-49.md). The perturbation preserves all integer points and resolves degenerate flow vertices. Incidence-matrix bases are forests; their tangent cones are unimodular. Consequently (8) is a sum of at most \((E+1)^V\) terms

\[
\frac{v^{u_B(\beta)}}{\prod_{e\notin B}(1-v^{c_{B,e}})}.
\tag{9}
\]

The numerator is an integral forest flow with

\[
\|u_B(\beta)\|_1\le VK.
\tag{10}
\]

Each circuit vector \(c_{B,e}\) has entries in \(\{0,1,-1\}\) and support at most \(V+1\). Loops are single-coordinate circuits. Across all forest bases, the number of possible circuit vectors is at most

\[
\mathcal C\le(2E+1)^{V+2}.
\tag{11}
\]

This crude count follows by choosing an ordered sequence of at most \(V+1\) signed edge occurrences; it overcounts every circuit and is sufficient.

Choose integers \(\rho_e\) in \(\{1,\ldots,T\}\), with

\[
T=2(2E+1)^{V+2},
\]

such that \(\rho\cdot c\ne0\) for every circuit in (11). Such a choice exists: for each fixed nonzero circuit, conditioning on all but one coordinate gives at most one forbidden value of the remaining coordinate, so its probability of vanishing is at most \(1/T\). The union bound is strictly below one. In particular,

\[
\log T\le C(V+1)\log(E+2).
\tag{12}
\]

Set \(v_e=w_e e^{\rho_e\varepsilon}\) before specializing the separate cone terms. This resolves their artificial \(1-1\) denominators. A cone has at most \(E\) factors, so at most \(E\) auxiliary Taylor derivatives are needed to recover its constant Laurent coefficient in \(\varepsilon\). The negative powers cancel in the complete rational identity, as in the defining-chamber continuation.

The circuit auxiliary exponents have magnitude at most \((V+1)T\), while the translated numerator exponent has magnitude at most \(TVK\). An auxiliary derivative therefore costs a polynomial in these quantities. For example, differentiating \((1-x)^{-1}\) by \(x\partial_x\) gives a sum of fixed binomial powers; at derivative order \(j\), its coefficient sum divided by \(j!\) is at most \(2^j\). The normalized collapsed factor \(t/(e^t-1)\) has uniformly bounded Taylor coefficients on a fixed disk about zero. Distributing at most \(E\) derivatives among at most \(E+1\) factors adds at most an exponential in \(E\).

Thus auxiliary specialization produces a rational presentation whose total coefficient size is at most

\[
(E+1)^V
\bigl[C T(V+1)(K+1)\bigr]^{CE},
\tag{13}
\]

with total remaining binomial denominator multiplicity at most \(2E\). Its numerator translations in \(p,s\), excluding \(\alpha,\eta\), have size at most \(CL(V+1)(K+E)\). Equations (12)--(13) account for the first term of (6). No numerical search for the auxiliary heights is required.

## Normal coefficient and signed nome window

Every denominator remaining after auxiliary specialization has the form

\[
(1-\sigma p^b s^a)^{-r},
\qquad |a|,|b|\le L(V+1),
\tag{14}
\]

and the sum of its powers is at most \(2E\). No such denominator is identically zero. Those with \(b=0\) have total wall pole order at most \(2E\), so a fixed requested order \(|b_{\mathrm{target}}|\le J\) requires Taylor order at most \(2E+J\) after clearing these poles.

For a translated numerator, the exact coefficient

\[
[h^t](1-h)^{\lambda/2}
=(-1)^t\binom{\lambda/2}{t}
\]

is bounded by \((1+|\lambda|+t)^t\). Hence large signed flow offsets cause polynomial factors and Laurent shifts, rather than a radial exponential in the insertion degree.

For \(b\ne0\), expand (14) in \(s^a-1\) before extracting the normal coefficient. Through total Taylor order \(2E+J\), this raises the total power of the resulting factors \(1-\sigma p^b\) to at most \(4E+J\). Coefficient distributions and normalized \(b=0\) factors cost at most

\[
\exp\!\left(C(E+J+1)\log\mathcal R\right).
\tag{15}
\]

Negative nome powers in a denominator are inverted algebraically. This leaves fixed factors \((1\pm p^a)^{-r}\), \(a\ge1\), and additional Laurent translations bounded by \(CL(V+1)(K+E+J+1)\). For total denominator multiplicity \(H\le4E+J\), the cumulative absolute coefficient norm through degree \(Q\) is bounded by

\[
\binom{Q+H}{H}\le(Q+H+1)^H.
\tag{16}
\]

Indeed, each \((1-p^a)^{-1}\) is coefficientwise bounded by \((1-p)^{-1}\) after absolute values. Only a window enlarged by the explicitly bounded Laurent translations can contribute. Combining (12)--(16) proves (6).

All these operations act on the continued rational flow function. Expanding a transported gauge contour anew on a compact torus is not used.

## Structured active graph budget

The exact batch-50 cycle budget is

\[
n=2(d-R-Q),\qquad R+Q\le d,
\qquad n+\text{active centers}\le2d.
\tag{17}
\]

This includes zero-core terms and all normal jets. The companion budget proves that, after expanding the finitely many regular-cycle remainders and the sparse normal dressing, one may use

\[
\boxed{
V\le2d,\qquad
E\le4d^2+3d+1,\qquad
J\le2(d+1),\qquad
L\le2(d+1).
}
\tag{18}
\]

The edge count retains the \(n^2\) core color edges, the remaining zero-color cycle edges, the signed ordinary edges obtained from sparse squared-ratio factors, their required multiplicities, and the special-unitary scalar denominator. The bounds on \(J,L\) are conservative; the physical selected-cycle Taylor order is only \(R\le d\).

The input nome and gauge bandwidths are at most \(C(k+D+d^2)\). The scalar \(s\)-exponent also includes the explicit order-\(N^2\) Cauchy prefactor. The physical nome translation is \(p^{N^2-n^2}\), with the full abelian correction included for \(SU\). Thus the logarithm of \(\mathcal R\) in (7) is bounded by

\[
C\log(2+N+P+D+k),
\tag{19}
\]

because \(d<m=N/2\). Equations (6) and (18)--(19) give the first two terms of (5), uniformly in \(d\).

The remaining assembly costs are smaller. The numbers of cycle types, active-center patterns, and Möbius terms have logarithm \(O(d\log(d+2))\). Exact active-center multiplicities, scalar normal jets, and sparse source jets have logarithmic cost

\[
O\bigl(d\log(2+N+D+k+d)\bigr).
\tag{20}
\]

The core numerator contributes at most \(e^{Cn^2}\), and the compact Fourier support of a degree-\(k\) insertion costs at most \((2k+1)^{(n-1)/2}M_d(f)\). All are absorbed in the first two lines of (5).

The complete rank-\(n\) physical source has at most \(8n^2\) Euler letters at each source level; the abelian inverse adds at most eight. Its full coefficient sum through degree \(D\) is bounded by

\[
\exp\!\left(C(n+1)\sqrt{D+1}\right).
\tag{21}
\]

Normal source jets through order at most \(d\) add a factor no larger than \((d+1)(D+d+1)^d\). The large inactive alphabet does not supply a large Euler-product background: its normalized paired dressing is one at the wall, and a jet of order \(R\) activates at most \(2R\) centers. Its source cost is already in (20). This is why (21) costs \(d\sqrt D\), rather than \(N\sqrt D\).

The estimates retain the complete special-unitary abelian jets, including the zero-core sector. Combining the exact assembly, (6), and (18)--(21) proves (4). At \(d=0\), the explicit highest coefficient from batch 50 gives the same bound directly.

## Prescribed band

Fix \(L_0>0\), take \(P,D,k\le L_0N^2\), and allow a family \(f_{N,d}\) with \(M_d(f_{N,d})\le1\). The cutoff (1) satisfies \(B_N<m\) for all sufficiently large even \(N\). Equations (4)--(5), summed over this band, give

\[
\boxed{
\begin{aligned}
\log\left(1+\sum_{d=0}^{B_N}
\|\mathcal L^G_{N,m-d}(f_{N,d})\|_{P,D}\right)
\le C_{L_0}\left(
\frac{N^2}{\log^2(N+2)}
+\frac{N^{5/3}}{\log(N+2)}
+\log(N+2)\right)
=o(N^2).
\end{aligned}
}
\tag{22}
\]

This is a prescribed growing band through all sufficiently large even ranks. More generally, the budget (5) specifies the permitted tradeoff; no diagonal choice involving unknown constants is needed.

The ordinary carriers

\[
T_k\left(\frac{2X}{(2d)^2}-1\right)
\]

have compact norm one when \(d\ge1\), and the scalar baseline uses \(|f(0)|\le1\) at \(d=0\). The original literal central and diffuse filters, with any nonnegative normalized first-mode mark, also have \(M_d\le1\) throughout the band. Their degree remains the original \(K+r\), which may be quadratic in \(N\). Thus (22) applies to the requested insertions without changing their filter or normalization.

## Uniform scalar-residue weight

For integer scalar charge \(q_N\), the established normal weights are

\[
w_j(q_N)
=\frac{(q_N/2+1)_{j-1}}{(j-1)!},
\qquad 1\le j\le m,
\tag{23}
\]

with common factor \(-(-1)^{q_N}p^{q_N}/2\). The [source-basis formula](macdonald-polar-quotient-source-basis-45.md) applies uniformly to every pole order. Directly,

\[
|w_j(q_N)|
\le\frac{(1+|q_N|/2+j)^{j-1}}{(j-1)!},
\qquad
\sum_{j=1}^{m}|w_j(q_N)|
\le e^{C_{L_0}N\log(N+2)}
\quad\text{if }|q_N|\le L_0N^2.
\tag{24}
\]

This is a common bound over the entire selected growing band, not a collection of fixed-deficit estimates. The common monomial enlarges the nome window by at most \(|q_N|\), so the quadratic-window hypothesis is preserved. Consequently the partial scalar residue

\[
\mathcal R^G_{N,q_N,B_N}
=-\frac{(-1)^{q_N}p^{q_N}}2
\sum_{d=0}^{B_N}
w_{m-d}(q_N)\,
\mathcal L^G_{N,m-d}(f_{N,d})
\tag{25}
\]

satisfies

\[
\boxed{
\log\left(1+\|\mathcal R^G_{N,q_N,B_N}\|_{P,D}\right)
\le C_{L_0}\left(
\frac{N^2}{\log^2(N+2)}
+\frac{N^{5/3}}{\log(N+2)}
+N\log(N+2)\right)
=o(N^2).
}
\tag{26}
\]

The result is uniform for \(|q_N|,P,D,k\le L_0N^2\) and \(M_d(f_{N,d})\le1\), for both gauge groups.

This controls a growing group of highest polar layers and their correctly weighted partial residue. It does not include the remaining pole orders, does not extend away from the terminating relation \(u=p^2\), and does not settle the original entropy assertion. The estimate is a proved quantitative bound within the stated derivation; its sharpness and larger deficit ranges are not claimed.
