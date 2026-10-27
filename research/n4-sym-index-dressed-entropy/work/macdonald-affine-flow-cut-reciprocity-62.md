# Affine flow cut reciprocity

Date: 2026-10-27. Batch 62, from `8d73475`. A charged graph-flow period has an exact finite binary-cut formula for its inversion defect. The crossing flows on each proper cut have total size at most the insertion bandwidth, independently of graph size. The formula follows from the generic forest reciprocity theorem in [marked cluster reciprocity](macdonald-marked-cluster-reciprocity-62.md). This note supplies the rational-map and specialization justification, records the graph normalization, and extracts the finite cut budget.

The entry was reread in full. The style-markdown skill is used. No numerical test, old rerun, report edit, or commit was used. The triangle calculation below is an exact algebraic example.

## Mixed constant-term map

Let \(V\) be a finite vertex set. Work first with independent denominator parameters \(a_e\), and allow rational coefficients in these parameters and any additional coefficient field. Consider rational functions of the form

\[
R(U;a)=\frac{P(U;a)}{\prod_{e}(1-a_eU_{i(e)}/U_{j(e)})},
\tag{1}
\]

where \(P\) is finite Laurent in \(U\). A factor with \(i(e)=j(e)\) is absorbed into the coefficient field. The inward constant term uses the domain \(|a_e|<1\), and the outward constant term uses \(|a_e|>1\), with all gauge circles of unit radius. Both maps retain the numerator of (1) as the same rational function; an outward map does not invert its coefficients.

For an ordered binary cut \(V=S\sqcup T\), define

\[
M_{S,T}R
=\operatorname{CT}^{\mathrm{in}}_{U_S}
\operatorname{CT}^{\mathrm{out}}_{U_T}
\operatorname{CT}_{z=0}R(zU_S,U_T;a).
\tag{2}
\]

The endpoint constant term in (2) is applied first. A crossing denominator has one of the two forms

\[
\frac1{1-azv}=\sum_{m\ge0}a^mz^mv^m,
\qquad
\frac1{1-az^{-1}v}
=-\sum_{m\ge1}a^{-m}z^mv^{-m}.
\tag{3}
\]

Every power of \(z\) contributed by a crossing denominator is nonnegative. Since the numerator is finite Laurent, extracting a fixed \(z\)-degree uses only finitely many crossing coefficients. The result is a finite sum of Laurent insertions times root denominators internal to \(S\) and \(T\).

Consequently, (2) has a nonempty analytic definition when the original internal parameters of \(S\) are small and those of \(T\) are large. The parameters are independent at this stage. The finite crossing coefficients impose no incompatible modulus requirement. On this domain ordinary contour integration is linear over the rational coefficient field. In particular,

\[
M_{S,T}(c(a)R)=c(a)M_{S,T}(R).
\tag{4}
\]

Possible parameter poles of \(c(a)\) are avoided on an open subset of this domain. Equality there extends as equality of meromorphic functions.

The cycle partial-fraction reduction used in the main proof leaves forest denominators. For each forest monomial the gauge constraints determine its edge exponents uniquely, when they are consistent, and its inward, outward, and endpoint coefficients are rational functions. This also proves rationality of (2) for the original root-rational function. Thus (4) continues as a rational identity. A scalar factor such as \(1/(1-\prod_ea_e^{\epsilon_e})\) is pulled out before rational continuation; its expansion as a parameter series is not part of the constant-term operation.

Reversing a denominator orientation replaces its parameter by \(a_e^{-1}\). The inward and outward prescriptions still refer to the original \(a_e\). This convention is necessary in the forest proof and preserves the one-variable identity used there. That identity is also the factorable-denominator case of [Xin's reciprocity theorem, Theorem 3.5](https://arxiv.org/abs/math/0504425).

The resulting generic forest theorem is

\[
\boxed{\sum_{S\sqcup T=V}(-1)^{|T|}M_{S,T}R=0,
\qquad |V|>0.}
\tag{5}
\]

The [main proof](macdonald-marked-cluster-reciprocity-62.md) establishes (5) by cycle reduction and leaf elimination. The preceding construction shows that this is an identity of well-defined rational maps, including when partial-fraction coefficients have different parameter-series chambers.

## Physical specialization

Only the summed rational identity (5) is specialized to repeated parameters \(a_e=x\) or \(y\). Individual forest terms can have singular coefficients on this diagonal, because their scalar cycle products can specialize to one. No individual-term specialization is required.

For the original complete pair kernel, each un-reduced mixed map already factors into a finite crossing jet and separate inward and outward block periods. Its specialization therefore exists as a rational function of \(x,y\): each block period has its own nonempty defining chamber, and their rational continuations are multiplied after the endpoint extraction. There is no requirement that the inward and outward blocks share one analytic chamber in the specialized variables.

In the notation of [batch 61](macdonald-completed-cluster-reciprocity-61.md), the identities

\[
g(r;x^{-1},y^{-1})=g(r;x,y),
\qquad b(x^{-1},y^{-1})=-b(x,y)
\tag{6}
\]

identify the outward block period with the physical reciprocal block functional. The factor \((-1)^{|T|}\) in (5) is precisely the change of its vertex factor \(b^{|T|}\). This justifies the specialization used in the marked convolution inverse, with insertion coefficients held fixed.

## Graph normalization

Let \(G=(V,E)\) be connected, with \(n=|V|\ge1\), \(e=|E|\), and arbitrarily oriented incidence matrix \(A_G\), whose tail entry is \(+1\). Let \(\beta\in\mathbb Z^V\) satisfy \(\sum_i\beta_i=0\). Define

\[
L_{G,\beta}(t)
=\sum_{A_Gq=\beta}\prod_{e\in E}t_e^{|q_e|},
\qquad
B=\frac12\sum_i|\beta_i|.
\tag{7}
\]

The sum is initially defined for all \(|t_e|<1\), and then rationally continued. Reorienting an edge does not change it. It is convenient to use the normalized bilateral propagator

\[
\Phi_t(r)=\frac{1-t^2}{(1-tr)(1-t/r)}.
\tag{8}
\]

Its inward, outward, and zero-endpoint expansions are respectively

\[
\begin{aligned}
\Phi_t(r)_{\mathrm{in}}&=\sum_{q\in\mathbb Z}t^{|q|}r^q,\\
\Phi_t(r)_{\mathrm{out}}&=-\sum_{q\in\mathbb Z}t^{-|q|}r^q,\\
\Phi_t(r)_{r=0}&=\sum_{m\ge1}(t^m-t^{-m})r^m.
\end{aligned}
\tag{9}
\]

Apply (5) to \(U^{-\beta}\prod_{e\in E}\Phi_{t_e}(U_{\mathrm{tail}(e)}/U_{\mathrm{head}(e)})\). For a proper cut \(V=S\sqcup T\), orient every crossing edge from \(S\) to \(T\), which is allowed by the symmetry of (8). Write \(E(S)\), \(E(T)\), and \(\delta(S)\) for the internal and crossing edge sets, and let \(e_T=|E(T)|\).

For a positive crossing assignment \(m\in\mathbb Z_{>0}^{\delta(S)}\), define residual charges

\[
\beta^S_i(m)=\beta_i-\sum_{\substack{e\in\delta(S)\\e\text{ incident to }i}}m_e
\quad(i\in S),
\qquad
\beta^T_j(m)=\beta_j+\sum_{\substack{e\in\delta(S)\\e\text{ incident to }j}}m_e
\quad(j\in T).
\tag{10}
\]

An induced graph can be disconnected. Its \(L\)-function is defined by the same incidence constraint as (7); it vanishes unless the residual charge sums to zero on every connected component. A graph with no edges contributes one only when all its charges vanish.

Set

\[
\begin{aligned}
\mathcal C_{S,T}(\beta;t)
={}&(-1)^{|T|+e_T}
\sum_{\substack{m_e\ge1\ (e\in\delta(S))\\
\sum_{e\in\delta(S)}m_e=\beta(S)}}
\left[\prod_{e\in\delta(S)}(t_e^{m_e}-t_e^{-m_e})\right]\\
&\hspace{10mm}\cdot
L_{G[S],\beta^S(m)}(t_{E(S)})
L_{G[T],\beta^T(m)}(t_{E(T)}^{-1}),
\qquad \beta(S)=\sum_{i\in S}\beta_i.
\end{aligned}
\tag{11}
\]

The sign \((-1)^{e_T}\) comes from the outward edge expansion in (9), and \((-1)^{|T|}\) comes from (5). The two improper cuts contribute the original and reciprocal whole-graph periods. Hence the exact charged cut equation is

\[
\boxed{
L_{G,\beta}(t)+(-1)^{n+e}L_{G,\beta}(t^{-1})
+\sum_{\varnothing\ne S\subsetneq V}\mathcal C_{S,V\setminus S}(\beta;t)=0.
}
\tag{12}
\]

In particular, if \(d=e-n+1\), its inversion defect is

\[
L_{G,\beta}(t^{-1})-(-1)^dL_{G,\beta}(t)
=(-1)^d\sum_{\varnothing\ne S\subsetneq V}\mathcal C_{S,V\setminus S}(\beta;t).
\tag{13}
\]

This gives a finite sum of smaller induced-graph periods and their reciprocals. Repeated use of the binary equation terminates because each block has fewer vertices. The marked convolution argument in the main note performs this iteration directly at the complete-kernel level and identifies its operators with the ordered jets of batch 61.

## Cut budget

For a connected graph and a proper cut, \(k=|\delta(S)|\ge1\). Every contributing assignment in (11) obeys

\[
\boxed{k\le\sum_{e\in\delta(S)}m_e=\beta(S)\le B.}
\tag{14}
\]

The equality follows by summing the flow-divergence equation over \(S\). The upper bound follows from the definition of \(B\). Therefore the cut has no contribution when \(\beta(S)<k\). Otherwise the number of crossing assignments before internal component-charge constraints are imposed is exactly

\[
\binom{\beta(S)-1}{k-1}.
\tag{15}
\]

Each Laurent monomial in its crossing weight has total absolute parameter exponent at most \(\beta(S)\le B\). This bound is independent of \(n\) and \(e\). After coloring edges by \(x\) or \(y=x/p\), the crossing factor shifts the nome exponent by at most \(B\).

There is no fixed cutoff on the insertion bandwidth. Equation (12) holds for every integral charge \(\beta\), and linearity gives the corresponding identity for every finite Laurent insertion. A full formal source whose coefficients are finite Laurent insertions is retained coefficientwise; each coefficient has its own finite budget \(B\). This does not assert convergence of an unextracted infinite source sum.

If every proper cut satisfies \(|\beta(S)|<|\delta(S)|\), all terms in (13) vanish. Thus

\[
L_{G,\beta}(t^{-1})=(-1)^{e-n+1}L_{G,\beta}(t)
\tag{16}
\]

throughout this strict cut domain. A sufficient condition is that the edge connectivity of \(G\) exceed \(B\). The vacuum is the case \(B=0\), and (16) recovers the homogeneous fan reciprocity from batch 61.

## Triangle example

Orient the triangle as \(1\to2\to3\to1\), with weights \(a,b,c\). For \(\beta=(2,-2,0)\), every flow is \(q=(k+2,k,k)\), so

\[
L_{G,\beta}=\frac{a^2+b^2c^2}{1-abc}+abc,
\qquad
L_{G,\beta}(t)+L_{G,\beta}(t^{-1})
=(a-a^{-1})(bc-b^{-1}c^{-1}).
\tag{17}
\]

Only \(S=\{1\}\) and \(S=\{1,3\}\) contribute. Their terms are

\[
-b^{-1}(a-a^{-1})(c-c^{-1}),
\qquad
-c(a-a^{-1})(b-b^{-1}),
\tag{18}
\]

whose sum is the negative of the defect in (17). For \(\beta=(1,-1,0)\), the bandwidth is one whereas every proper triangle cut has two edges. All proper-cut terms vanish, and the exact formula \(L=(a+bc)/(1-abc)\) has \(L(t^{-1})=-L(t)\), as predicted by (16).
