# Affine flow reciprocity without an auxiliary height

Date: 2026-10-27. Batch 52, from `8e830f4`. A deterministic path-removal partition gives a common global inversion formula for affine nonnegative flow series. On the actual depth-one graphs, this removes the cubic deficit cost in the [batch-51 flow bound](macdonald-quantitative-active-flow-band-51.md). The resulting flow cost is proportional to the number of edges, times a logarithm of the coefficient window; it does not involve an auxiliary direction separating forest circuits.

The [entry](../ENTRY.md) was reread in full, and the style-markdown skill is used. This note proves the new flow statement and checks its compatibility with the [structured graph and source budget](macdonald-quantitative-deficit-budget-51.md). It uses no numerical computation, scan, or independent review. The full-pole entropy question remains open.

## Finite partition of an affine flow set

Let \(A\) be the incidence matrix of a directed multigraph with \(V\ge1\) vertices and \(E\) edge occurrences. Parallel edges and loops are allowed, and the incidence convention is tail minus head. For an integral divergence \(\beta\), write

\[
\mathcal F_\beta
=\{x\in\mathbb Z_{\ge0}^{E}:Ax=\beta\},
\qquad K=\|\beta\|_1,
\qquad U=\frac{(V-1)K}{2}.
\tag{1}
\]

If \(\mathcal F_\beta\) is nonempty, the sum of \(\beta\) on each connected component is zero, so \(K/2\) is integral. When the set is empty, all claims below are immediate.

Fix an ordering of all simple directed paths. Given \(x\in\mathcal F_\beta\), repeatedly perform the following operation on the current flow \(x^{(i)}\) and divergence \(\beta^{(i)}\).

1. If \(\beta^{(i)}=0\), stop.
2. Choose the first simple path in the positive support of \(x^{(i)}\) whose initial vertex has positive divergence and whose final vertex has negative divergence.
3. Subtract \(\delta_i\) from every edge of the path, where \(\delta_i\) is the minimum of the initial surplus, the final deficit, and the current edge flows along the path.

Such a path exists whenever the divergence is nonzero. Indeed, the vertices reachable from a positive-divergence vertex along positive-flow edges cannot contain only nonnegative divergences: their total divergence would be positive, whereas the absence of an outgoing positive-flow edge makes it nonpositive. Erasing repetitions gives a simple path.

Each operation decreases the sum of the positive divergences by \(\delta_i\ge1\). Hence the procedure stops with a circulation \(y\), and its removed flow \(u=x-y\) satisfies

\[
Au=\beta,
\qquad u\ge0,
\qquad
\sum_i\delta_i=K/2,
\qquad
\|u\|_1\le U.
\tag{2}
\]

A simple path uses at most \(V-1\) edges and never uses a loop. Record only the pair \((u,S)\), where \(S=\operatorname{supp}y\), and let \(\Gamma_\beta\) be the set of pairs which occur. Histories are not counted.

For a support \(S\), define the pointed circulation cone

\[
C_S
=\{y\in\mathbb R_{\ge0}^{E}:Ay=0,\ y_e=0\text{ for }e\notin S\}.
\tag{3}
\]

Every support occurring in \(\Gamma_\beta\) admits a circulation positive on every edge in \(S\). Consequently its relative interior consists exactly of the circulations with support \(S\). This includes \(C_\varnothing=\{0\}\).

The crucial replay property is

\[
\boxed{
\mathcal F_\beta
=\bigsqcup_{(u,S)\in\Gamma_\beta}
\left(u+(\operatorname{relint}C_S\cap\mathbb Z^E)\right).
}
\tag{4}
\]

To prove it, take one input with output \(u+y\), and replace its terminal circulation \(y\) by any integral circulation \(y'\) with the same support \(S\). At step \(i\), write \(u^{(i)}\) for the part of \(u\) not yet removed. The current supports of \(u^{(i)}+y\) and \(u^{(i)}+y'\) are both \(\operatorname{supp}u^{(i)}\cup S\), so the deterministic rule chooses the same path. Every edge of that path has \(u^{(i)}_e\ge\delta_i\). If \(\delta_i\) is an endpoint demand, the same endpoint fixes it after replacement. Otherwise an original bottleneck edge has current flow exactly \(\delta_i\), so its terminal value is zero; that edge is outside \(S\), and \(u^{(i)}_e=\delta_i\) fixes the same minimum after replacement. Thus the entire procedure replays with the same removals and ends at \(y'\). This proves that each recorded fiber is exactly the displayed translate. Different fibers are disjoint because the procedure is deterministic.

The number of pieces is bounded directly by the number of distinct translations and supports:

\[
\boxed{
|\Gamma_\beta|
\le 2^E\binom{U+E}{E}.
}
\tag{5}
\]

The count includes all loops, all components, and all possible degeneracies. No bound on the number of path histories is used.

## One common inversion identity

Give the edges independent variables \(w_e\), and set

\[
H_\beta(w)=\sum_{x\in\mathcal F_\beta}w^x,
\qquad
H_{C_S}(w)=\sum_{x\in C_S\cap\mathbb Z^E}w^x.
\tag{6}
\]

Equation (4) is first an identity of convergent series for sufficiently small edge variables, and hence of rational generating functions. Stanley cone reciprocity gives

\[
H_{\operatorname{relint}C_S}(w)
=(-1)^{\dim C_S}H_{C_S}(w^{-1}).
\tag{7}
\]

Here the dimension is relative to the span of the cone. The rational-function version, including lower-dimensional cones, is Theorem 1 of Beck and Sottile, [*Irrational proofs for three theorems of Stanley*](https://franksottile.github.io/research/pdf/stanley.pdf). Only this classical cone reciprocity statement is imported; the affine partition above supplies the bounded translations.

Combining (4) and (7) gives

\[
\boxed{
H_\beta(w)
=\sum_{(u,S)\in\Gamma_\beta}
(-1)^{\dim C_S}w^uH_{C_S}(w^{-1}).
}
\tag{8}
\]

All terms use the same edgewise inversion \(w\mapsto w^{-1}\). The formula is not the generally false assertion that \(H_\beta\) is a monomial times \(H_{-\beta}(w^{-1})\). Nor does it specialize different forest cones along different auxiliary directions. Equation (8) is an identity before any physical specialization.

## Actual two-color specialization

Partition the edges into \(E_0\) zero-color occurrences and \(E_c\) colored occurrences. Assume that the zero-color graph has at most one incoming and one outgoing edge at each vertex, so its components are directed paths, directed cycles, and isolated vertices. The actual weights are

\[
w_e=-s\quad(e\in E_0),
\qquad
w_e=\epsilon_e s^{a_e}p^{-1}\quad(e\in E_c),
\qquad
\epsilon_e\in\{1,-1\},\quad |a_e|\le L,
\tag{9}
\]

with \(L\ge1\). In particular, every colored edge has nome exponent exactly \(-1\). The core has \(a_e=1\), while sparse dressing denominators already evaluated at the wall may have \(a_e=0\).

For a monomial input, consider the continued constant term

\[
T_\beta(p,s)
=p^\alpha s^\eta
\operatorname{CT}_{\mathrm{phys}}
\left[W^{-\beta}\prod_e(1-w_eW^{A_e})^{-1}\right]
=p^\alpha s^\eta H_\beta(w).
\tag{10}
\]

The independent-edge rational identity (8) continues the original defining-chamber constant term. It can be specialized directly at generic \(p,s\): a nonzero circulation has either positive colored degree after inversion, or consists of zero-color cycles with strictly positive total \(s^{-1}\)-degree. Thus no circulation-ray denominator becomes identically \(1-1\). This is the feature which removes the need for an auxiliary height.

Fix a pair \((u,S)\) in (8). Write

\[
c(u)=\sum_{e\in E_c}u_e\le U.
\]

Its prefactor has nome exponent \(\alpha-c(u)\). In the reciprocal cone, every colored flow occurrence has positive nome degree one. Therefore only colored flow vectors of total degree

\[
q\le Q:=P+|\alpha|+U
\tag{11}
\]

can contribute to the window \(|\nu|\le P\). Across all \(q\le Q\), there are at most

\[
\binom{Q+E_c}{E_c}
\tag{12}
\]

nonnegative colored vectors. Variables outside \(S\) are simply fixed to zero; using all \(E_c\) variables overcounts harmlessly.

For each fixed colored flow vector \(z\) of degree \(q\), the zero-edge equation is

\[
A_0t=-A_cz.
\tag{13}
\]

On a directed path, the edge flows are uniquely determined by prefix sums of the divergence. On a directed cycle, they are determined up to adding one common nonnegative integer to every edge. If a nonnegative solution exists, choose the unique cycle solution with minimum edge flow zero. Every edge of this minimal solution, and every path edge, has flow at most \(q\): the total positive part of \(-A_cz\) is at most \(q\). Since \(E_0\le V\), the total minimal zero flow is at most \(Vq\).

Thus the sum over zero-edge solutions is either zero or a single signed monomial times

\[
\prod_{C\in\mathscr C_0(S)}
\frac{1}{1-(-s)^{-|C|}},
\tag{14}
\]

where \(\mathscr C_0(S)\) is the collection of full directed cycles in the zero-edge subgraph on \(S\). In particular, no sum over zero-edge bases or circuit directions is required. The \(s\)-exponent \(\mu\) of the complete numerator satisfies

\[
|\mu|
\le |\eta|+LU+(L+V)Q.
\tag{15}
\]

The exact signs do not enter an absolute coefficient bound.

## Normal coefficient bound

Put \(h=1-s^2\), using the branch \(s=1\) at \(h=0\). A cycle of even length contributes a simple pole in (14); a cycle of odd length is regular. Let \(m_0\) be the number of even cycles. Then \(m_0\le V/2\), and the product (14), multiplied by \(h^{m_0}\), is analytic near zero.

There are absolute \(c,C>0\) such that each normalized cycle factor is bounded by \(C\) on

\[
|h|\le \frac{c}{V+1}.
\tag{16}
\]

For an even length \(2r\), use

\[
\frac{h}{1-(1-h)^{-r}},
\]

whose value at zero is \(-1/r\). For an odd length, use \(1/[1+(1-h)^{-|C|/2}]\). On (16), the corresponding exponential arguments have uniformly small magnitude, giving the stated bound. Cauchy's estimate then bounds the coefficient of order \(t\) in the normalized product by \(C^V[C(V+1)]^t\).

The numerator is handled by its exact finite-order binomial expansion, not by a radial estimate:

\[
[h^r]s^\mu=(-1)^r\binom{\mu/2}{r},
\qquad
\left|\binom{\mu/2}{r}\right|
\le(1+|\mu|+r)^r.
\tag{17}
\]

For a requested Laurent coefficient \([h^b]\), with \(|b|\le J\), the cleared Taylor order is \(t=b+m_0\le J+V\); a negative \(t\) gives zero. Equations (15)--(17) bound its absolute value by

\[
\exp\!\left(
C(V+J+1)
\log\bigl(2+V+J+|\eta|+LU+(L+V)Q\bigr)
\right).
\tag{18}
\]

This normal cost depends on the number of zero cycles and on \(J\), rather than on the dimension of a forest cone.

For completeness, extracting a finite nome window before the normal coefficient is legitimate here. For each reciprocal cone, all zero-edge poles are precisely those in (14), independently of \(q\). After clearing these finitely many poles, the coefficients in \(p\) are analytic in a fixed neighborhood of \(h=0\), and grow at most exponentially in \(q\) on a smaller neighborhood, by (12), (15), and the finite cycle product. The series therefore converges normally for sufficiently small \(|p|\). This supplies the common meromorphic germ on which the two coefficient extractions agree.

Combining the number of distinct pieces (5), the colored-vector count (12), and (18), gives an absolute constant \(C\) with

\[
\boxed{
\begin{aligned}
\log\left(1+\sum_{|\nu|\le P}
\left|[p^\nu h^b]T_\beta\right|\right)
\le C(E+V+J+1)\log\mathcal R,
\end{aligned}
}
\tag{19}
\]

where one may take

\[
\boxed{
\mathcal R
=2+P+|\alpha|+|\eta|+K+E+V+J+L.
}
\tag{20}
\]

Indeed \(U\le VK\), \(Q=P+|\alpha|+U\), and the argument in (18) is bounded by a fixed power of \(\mathcal R\). The same estimate, with the input Laurent coefficient norm as a multiplicative prefactor, applies to a finite Laurent sum with the stated bandwidths. The graph with no vertices is a scalar case and is treated directly, or by adjoining one isolated vertex.

## Compatibility with the completed physical assembly

The use of (19) preserves the order of operations in the exact [fixed-deficit assembly](macdonald-fixed-deficit-polar-reduction-50.md).

* First retain the completed regular-cycle operators and truncate the normalized paired dressing through its allowed normal order \(R\). The support identity then leaves at most \(2R\) active selected centers.
* Only afterward expand the regular-cycle remainders as \(\mathcal H_C=\mathcal P_C-\mathcal D_C/(1-s^{|C|})\). A \(\mathcal D_C\) term removes every zero edge in its own permutation cycle. Other zero cycles have disjoint vertices and remain permutation cycles. The new cycle center has no zero edges. Colored contractions and parallel colored edges do not change this property.
* Factor every sparse squared-ratio denominator with the original common color parameter before its specialization. At the wall, \((1-p^{-2}r^2)^{-a}=(1-p^{-1}r)^{-a}(1+p^{-1}r)^{-a}\); before the wall the analogous factors contain \(s/p\). These are colored edges of (9), including their multiplicities.
* Keep the remaining core geometric factors intact while applying (8) and then taking their normal coefficients. This avoids producing parallel zero edges by an optional product-rule differentiation. Sparse paired-dressing jets already extracted are allowed: their repeated denominators are colored.

The special-unitary scalar factor \(1/(1-p)\) can be kept outside the graph, or represented exactly as

\[
\frac1{1-p}=-\frac{p^{-1}}{1-p^{-1}}.
\tag{21}
\]

The second form adds one colored loop with \(a_e=0\) and one explicit negative nome shift. It therefore obeys the same statement, including the empty-core case. Explicit scalar cycle units and their normal jets retain the already established budget.

For deficit \(d\ge1\), the conservative batch-51 bounds consequently still apply:

\[
V\le2d,
\quad E\le4d^2+3d+1,
\quad J\le2(d+1),
\quad L\le2(d+1).
\tag{22}
\]

In fact the untouched geometric graph uses \(L=1\). The input gauge and nome bandwidths are \(O(k+D+d^2)\), and the scalar \(s\)-exponent also includes \(O(N^2)\). The explicit physical translation \(p^{N^2-n^2}\), and (21) if used, are included in \(\alpha\). Thus

\[
\log\mathcal R
\le C\log(2+N+P+D+k),
\qquad d<N/2.
\tag{23}
\]

Reciprocity enlarges only the nome window to (11), and changes the \(s\)-band through (15). Both are polynomial enlargements inside this logarithm. It does not enlarge the transverse source cutoff: the original coefficient restriction remains \(0\le a\le D\). In particular, the full source Euler majorant remains

\[
\exp\!\left(C(d+1)\sqrt{D+1}\right),
\tag{24}
\]

with the original \(D\), including the abelian inverse. No replacement \(D\mapsto d^2D\) occurs. One can apply (19) to the finite source coefficient at each \(a\le D\), with its Laurent coefficient norm, and then sum those original norms as in the batch-51 budget.

All other assembly costs in that budget are unchanged and are bounded by the quadratic logarithmic term. Therefore the new uniform estimate is

\[
\boxed{
\begin{aligned}
\|\mathcal L^G_{N,m-d}(f)\|_{P,D}
\le M_d(f)\exp\!\left(C\left[
(d+1)^2\log(2+N+P+D+k)
+(d+1)\sqrt{D+1}
\right]\right),
\end{aligned}
}
\tag{25}
\]

for both \(G=U,SU\), with the scalar baseline, complete source, and original filters retained. The case \(d=0\) follows from the already explicit highest coefficient. The established common scalar-residue weights still add only \(O(N\log(N+2))\) at quadratic scalar charge.

For quadratic nome, source, and insertion windows, the new cost is \(O((d+1)^2\log(N+2)+(d+1)N)\). Thus a prescribed band \(d\le N/\log(N+2)\) has logarithmic cost \(O(N^2/\log(N+2))=o(N^2)\), before the smaller common scalar-weight cost. More generally, any prescribed cutoff \(B_N=o(N/\sqrt{\log(N+2)})\) satisfies the same subquadratic criterion. At macroscopic \(d=cN\), this argument still allows \(O(N^2\log N)\) from flow counting and \(O(N^2)\) from the source. It therefore does not establish the full polar sum or the original entropy assertion.
