# Polar-deficit finite-jet bound

Date: 2026-10-27. Batch 58, starting from 4d1f018. The original even-chain family has a new controlled region at the opposite end from the small-component band of batch 57. If the original polar deficit is at most \(d_*\), signed graph completion leaves at most \(2d_*\) active chains and at most \(4d_*\) original letters. All other centers become exact constant-term projectors on the complete original Ward carrier.

Taking finite normal jets before estimating the source removes the growing source-contour loss. For cubic joint coefficient windows and the original quadratic-degree filter, the actual packet through deficit \(d_*\le AN\) has logarithmic norm

\[
\boxed{
O_A\!\left(N^{3/2}+N\log(N+2)+(d_*+1)^3\right).
}
\tag{1}
\]

Hence every prescribed deficit band \(d_*=o(N^{2/3})\) has subquadratic cost, including macroscopic chain populations \(c=N/2-\delta_0\) with \(\delta_0\le d_*\). A length-profile refinement also controls a band of width \(o(N^{2/3})\) above the leading pole of every uniformly bounded-length chain population. Its original deficit \(\delta_0\) may be macroscopic, as for \(N/4\) length-four chains. The full source, original Ward operator and threshold, complete \(SU\) quotient, actual inherited sides, both nome directions, and original normal projection remain present. Formula (1) and the profile refinement are valid through \(O(N)\) normal orders, with their displayed finite costs. General macroscopic-width packets and the universal entropy proposition remain unresolved.

The [entry](../ENTRY.md) was read in full, together with the current batch-57 report. The style-markdown skill is used. The companion [exact active-chain projection](macdonald-polar-deficit-active-chain-projection-58.md) supplies the signed graph identity and its normal valuation. The [finite-jet root-flow lemma](macdonald-finite-jet-root-flow-band-58.md) supplies the retained coefficient bands. The actual contour inputs are the [nested-separator recursion](macdonald-inherited-nested-separator-recursion-57.md) and [complete forest-tube realization](macdonald-growing-inherited-chain-band-57.md). No numerical calculation, old rerun, or independent review was used.

## Original normal packet

Let \(k_1,\ldots,k_c\in2\mathbb N\), \(N=\sum_i k_i\), \(m=N/2\), and

\[
\tau=-e^\nu,\qquad q=-e^\nu z,\qquad
h=1-e^{2\nu},\qquad \nu=\tfrac12\log(1-h).
\tag{2}
\]

Let \(\mathcal J_{\boldsymbol k,\mathfrak h}^G\), \(G=U,SU\), be the actual original even-chain root current, with the original-label Ward-transformed carrier \(\mathcal O_{\mathfrak h}F_0\). Its original filter-plus-mark degree is \(B\), and its actual internal factors are \(G_{k_i}\). The complete special-unitary abelian inverse is applied once.

Define

\[
\delta_0=m-c=\sum_i(k_i/2-1),
\qquad
\mathscr P_{\le d_*}^{G}
=\sum_{d=0}^{d_*}h^d
[h^d]\!\left(h^m\mathcal J_{\boldsymbol k,\mathfrak h}^{G}\right).
\tag{3}
\]

For \(d_*<m\), this is the specified initial band of the original polar projection. For larger \(d_*\), it also retains the corresponding regular normal coefficients. No new normal variable or shifted rank is used in this definition.

## Signed active-chain identity

The exact wall scalars are

\[
g_i=[h^0](hG_{k_i})
=\frac{(-1)^{k_i/2+1}}{k_i/2}\,p^{k_i^2},
\qquad
B_{k_i,k_j}(0;v)=p^{2k_i k_j}.
\tag{4}
\]

Normalize

\[
A_i=\frac{hG_{k_i}}{g_i}-1,
\qquad
D_{ij}=\frac{B_{k_i,k_j}}{p^{2k_i k_j}}-1.
\tag{5}
\]

The exact defining-period identity is the finite signed expansion

\[
\prod_i(1+A_i)\prod_{i<j}(1+D_{ij})
=\sum_{S\subseteq[c]}\ \sum_{\mathcal G\subseteq K_c}
\left(\prod_{i\in S}A_i\right)
\left(\prod_{e\in E(\mathcal G)}D_e\right).
\tag{6}
\]

It is formed before any residue or absolute estimate. Its common wall scalar is

\[
p^{N^2}\prod_i\frac{(-1)^{k_i/2+1}}{k_i/2},
\tag{7}
\]

whose numerical modulus is at most one. The complete source and Ward carrier multiply every term of (6), and \(c_{\rm ab}^{-1}\) multiplies the whole sum in the \(SU\) case.

Let

\[
\rho(\mathcal G)=|V(\mathcal G)|-\#\{\text{nontrivial connected components of }\mathcal G\},
\qquad
w(S,\mathcal G)=|S|+\rho(\mathcal G).
\tag{8}
\]

Here \(V(\mathcal G)\) consists only of vertices incident to an edge. The companion proves that the completed inherited graph functional is divisible by \(h^{\rho(\mathcal G)}\), and each \(A_i\) supplies another \(h\). The proof keeps the full inherited contact sum: a terminal rank-\(r\) contact supplies \(h^r\), every graph edge between its remaining contact components supplies another \(h\), and \(r+e_{\rm cross}\ge\rho(\mathcal G)\).

Therefore the coefficient at original deficit \(d\) receives only

\[
\boxed{
w(S,\mathcal G)\le t:=d-\delta_0.
}
\tag{9}
\]

It vanishes if \(t<0\). For a retained term, its active chain set \(T=S\cup V(\mathcal G)\) obeys

\[
\boxed{
v:=|T|\le2t,\qquad
n:=\sum_{i\in T}k_i
\le4t+2\delta_0
\le4d-2\delta_0.
}
\tag{10}
\]

Inactive anchors occur only in the complete carrier. Their original integrals become exact partial constant-term projectors. They retain every original Fourier coefficient, Ward multiplier, internal \(\tau\)-height, and normal derivative; they do not set the carrier to its raw wall value.

The number of retained graph-and-mark choices through \(t\) is bounded by

\[
\exp\!\left(Ct\log(N+2)+Ct^2\right).
\tag{11}
\]

This is a rank truncation of the exact signed identity, not a finite cutoff of an unbounded input-size expansion.

## Why finite normal jets have a different source cost

The whole-germ contour estimate in batch 57 uses a source radius that separates all shifted heights at once. It is unnecessary for a fixed finite normal jet after the exact wall cancellation.

Consider an active terminal forest tube, with \(v\) active chains, active physical length \(n\), and contact rank \(r\). Keep the actual capture order and the fixed geometric loop ratio \(\delta=1/32\). Earlier captures have smaller loops. The complete tube alphabet has the form

\[
X_i=p^{B_i}\tau^{A_i}Z_{C(i)}
\exp\!\left(\nu v_i(\boldsymbol u)\right).
\tag{12}
\]

The paths \(v_i-v_j\) have coefficients \(0,1,-1\). Every even zero-height theta factor is

\[
1-e^{\nu L},\qquad
L=a+v_i-v_j,\quad a\in2\mathbb Z,\quad |a|\le2N.
\]

On the complete tube,

\[
|L|\le CN,\qquad |L|\ge\tfrac14\delta^r
\tag{13}
\]

for every such original pair factor. The lower bound includes dependent intersections.

After extracting

\[
1-e^{\nu L}=-\nu L\,V_L(\nu),
\qquad
V_L(\nu)=\frac{e^{\nu L}-1}{\nu L},
\tag{14}
\]

the exact height-and-parity balance cancels all powers of \(\nu\) and all source-positive wall products in each normalized pair bath. Its remaining zeroth normal coefficient is a rational function of the \(L\)'s, independent of \(p,z\). The normalized internal factor \(hG_{k_i}/g_i\) has zeroth coefficient one, also independent of the source.

For example, its even normal divisor is regularized by \((k_i/2)(1-e^{2\nu})/(1-e^{k_i\nu})\), and its source-positive part contains \(\mathcal E(1;q)/\mathcal E(e^{k_i\nu};q)\). Both have constant coefficient one after the wall normalization. All other internal theta factors pair at their common height and parity.

Consequently, apart from the leading rational tube factor, every normalized bath or internal factor can be written formally as

\[
\exp\!\left(\sum_{j\ge1}\nu^j L_j(p,z,\boldsymbol Z,\boldsymbol u)\right).
\tag{15}
\]

There is no rank-growing Euler product at normal order zero. The complete source first enters the \(L_j\)'s, and a normal coefficient of order \(J\) uses at most \(J\) such logarithmic kernels.

## Retained Lambert kernel

For a zero-source argument \(a_0\) expanded in the chosen physical direction,

\[
\log\frac{1-a_0e^{\nu w}}{1-a_0}
=-\sum_{\ell\ge1}\frac{a_0^\ell}{\ell}
\left(e^{\nu w\ell}-1\right).
\tag{16}
\]

Thus its \(j\)-th normal coefficient, \(j\ge1\), is
\[
-\frac{w^j}{j!}\sum_{\ell\ge1}\ell^{j-1}a_0^\ell.
\tag{17}
\]

For a positive-nome factor, \(q=-e^\nu z\), the corresponding terms are

\[
-\sum_{a,\ell\ge1}
\frac{(-z)^{a\ell}a_0^{\pm\ell}}{\ell}
\left(e^{\nu\ell(a\pm w)}-1\right).
\tag{18}
\]

At source degree at most \(D\), only \(a\ell\le D\) occur. The gauge half-band of these source-positive letters is at most \(D\), and their negative \(p\)-band is at most \(CND\). Their normal coefficients grow only polynomially in \(N,D\) to the power \(j\). The \(q\)-dependence of the source itself is retained in \(a\pm w\); it is not held fixed while differentiating.

If an internal zero-source argument has negative \(p\)-height, use

\[
1-p^{-b}\sigma e^{\nu w}
=-p^{-b}\sigma e^{\nu w}
\left(1-p^b\sigma e^{-\nu w}\right),
\qquad b>0,\quad \sigma=\pm1.
\tag{19}
\]

The wall monomial cancels in its balanced class, and the remaining normal monomial is entire. The geometric series then has nonnegative \(p\)-powers. Zero-height odd arguments and the extracted \(V_L\)'s are analytic normal factors with coefficient bounds \((CN)^j\). They require no geometric source or \(p\)-band.

For a factor involving two surviving roots, orient their ratio toward the larger nested radius. Equation (16) then has nonnegative powers of that ordered root ratio. All these zero-source root directions form a directed acyclic graph.

## Finite root flow and nome band

Let \(b_{\rm ext}\) be the root charge supplied by the projected original carrier and all source-positive letters. It has half-band at most \(B+D\). A monomial contributing to the surviving-root constant term satisfies

\[
b_{\rm ext}+\sum_{i<j}m_{ij}(e_i-e_j)=0,
\qquad m_{ij}\ge0.
\tag{20}
\]

Dotting with the topological potential \(0,1,\ldots,v-1\) gives

\[
\boxed{
\sum_{i<j}m_{ij}
\le\sum_{i<j}(j-i)m_{ij}
\le(v-1)(B+D).
}
\tag{21}
\]

This is the companion flow lemma. It includes every finite source translation. It bounds each zero-source root exponent before any absolute summation.

The carrier's forest translation contributes at most \(CNB\) to its negative \(p\)-band. The source-positive letters contribute at most \(CND\), and the zero-source root flow contributes at most \(CN(v-1)(B+D)\). A sufficient enlarged \(p\)-window is therefore

\[
\boxed{
P_{\rm eff}=P+C N^2(B+D+1)+C N^2.
}
\tag{22}
\]

The numerical constant can be fixed uniformly. Internal zero-source \(p\)-kernels after (19) have nonnegative powers, so none can exceed this window and return to a retained coefficient through an unrecorded negative band. At fixed source degree and root charge, all zero-source root sums are finite by (21).

There is no negative source band in this forward-chain family. The actual recursion crossed only zero-nome constraints; the source-positive theta expansions and the rewritten Ward inverses have nonnegative source degree. The argument retains both signs of nome translation through the original contour identity, rather than deleting negative translations from an arbitrary cycle.

## Finite-jet coefficient lemma

For an active tube, let

\[
\mathcal L
=C(N+1)^8(P+D+B+J+2)^4,
\tag{23}
\]

with a sufficiently large universal constant. This deliberately coarse polynomial dominates the window (22), the flow bound (21), the integer slopes, and the number of theta occurrences.

After restricting source-positive summation to \(a\ell\le D\), zero-source root exponents by (21), and internal positive \(p\)-exponents by (22), equations (17)--(18) imply

\[
\|L_j\|_{\rm retained}\le\mathcal L^j,\qquad j\ge1.
\tag{24}
\]

Indeed, a positive-source kernel has at most \(O((D+1)^2)\) pairs \((a,\ell)\), and \(\ell(a+|w|)\le C(N+1)(D+1)\). A zero-source kernel has at most its polynomial retained band, with coefficient bounded by \(|w|^j\ell^{j-1}\). The at most \(O(N^2)\) original theta occurrences are absorbed into (23). All discarded terms lie outside a rigorously retained source, root, or positive \(p\)-band; no cancellation with an unbounded negative band is assumed.

The coefficient bound for \(\exp(\sum_{j\ge1}\mathcal L^j\nu^j)\) is at most \((C\mathcal L)^J\) through order \(J\). This follows, for example, by evaluating its nonnegative series at \(|\nu|=(2\mathcal L)^{-1}\). The same estimate includes the entire normal monomials in (19), internal chain prefactors, and the regular factors (14).

The leading rational tube factor is bounded separately by

\[
\boxed{
\exp\!\left(Cnv\,[r+\log(N+2)]\right).
}
\tag{25}
\]

There are at most \(Cnv\) theta occurrences in the active graph, and (13) supplies the bound. This factor has no source or \(p\)-coefficient cost.

For a product of differences \(D_e\), use the exact finite expansion into products of normalized \(B_e\)'s inside the complete tube. It has at most \(2^{|E(\mathcal G)|}\le\exp(Cv^2)\) terms. Marked differences \(A_i\) add at most \(2^{|S|}\). Every summand retains all original pole and zero factors relevant to that summand; the whole residue is still integrated on the complete original tube. This step is used only for a norm after the exact graph valuation and rank truncation have been proved.

Thus the active bath and marked scalar factors, through all finite normal orders \(0\le j\le J\), have retained coefficient cost bounded by

\[
\exp\!\left(
Cnv[r+\log(N+2)]+Cv^2+CJ\log\mathcal L
\right).
\tag{26}
\]

The logarithmic Jacobian \(\nu^r\), its conversion to \(h^r\), and the triangular tube homotopy remain those of the actual batch-57 cycle. Converting finite \(\nu\)-jets to \(h\)-jets adds at most \(CJ\log(J+2)\), already covered by (26).

## Original Ward carrier and abelian quotient

The assembled original gauge Fourier norm is at most \((2B+1)^{N-1}\). The inactive-center projector removes frequencies and cannot increase that norm. Each retained Ward inverse has source coefficient norm at most \(D+1\); there are at most \(N-1\) inverses. Negative charge is rewritten as \(-q^k/(1-q^k)\), \(k>0\), so it does not introduce negative source degree.

After the forest substitution, a carrier monomial has an integer normal height of magnitude at most \(CNB\), in addition to the retained source degree and bounded tube path variables. Its finite normal jets therefore cost only a further polynomial in \(N,B,D,J\) to the power \(J\). Altogether the complete carrier contributes

\[
\boxed{
\exp\!\left(C(N+J)\log\mathcal L\right).
}
\tag{27}
\]

This retains the original history-dependent multiplier and every spectator normal derivative. No evaluation of the raw filter at the wall replaces the operator.

The only source-positive wall product left outside the balanced normal factors is the single complete \(SU\) abelian inverse

\[
c_{\rm ab}^{-1}
=\frac{\theta(\tau/p;q)\theta(\tau;q)}
{(q;q)_\infty^2\theta(p;q)}.
\tag{28}
\]

At \(\nu=0\), its zero-source part has one geometric \(p\)-denominator and finitely many Laurent monomials. After taking coefficient absolute values, the source-positive part is bounded by a fixed Euler product, for example
\[
\prod_{a\ge1}(1-z^a)^{-8}.
\tag{29}
\]

Its coefficients through \(D\) have norm at most \(\exp(C\sqrt{D+1})\). This follows directly by evaluating the product at \(z=e^{-1/\sqrt{D+1}}\); its logarithm is \(O(\sqrt{D+1})\). The geometric \(p\)-factor costs only a polynomial in \(P_{\rm eff}+D+2\). All higher normal coefficients of (28) are controlled by the same retained Lambert-kernel argument. Thus full \(SU\) division, performed before extraction, adds

\[
\exp\!\left(C\sqrt{D+1}+C(J+1)\log\mathcal L\right).
\tag{30}
\]

The unitary bound is no larger. No \(c\)-dependent Euler power is inserted into (29).

## Actual coefficient bound

Take a packet through original normal deficit \(d_*\), and include only the exact retained terms (9). For every such term,

\[
v\le2d_*,\qquad n\le4d_*,\qquad r\le d_*.
\tag{31}
\]

The actual nested-separator recursion applied to its active graph has at most \((1+O(nv))^v\) terminal histories. Its inherited side labels and both nome exclusions are unchanged by the graph expansion; inactive centers have already been integrated by exact projectors. Combine that history count with (11), (26), (27), and (30). The common wall scalar (7) has modulus at most one in its coefficients and only translates the \(p\)-window by \(N^2\), which was allowed in (22).

For every fixed \(A\), uniformly over all even-chain decompositions of \(N\), all original Ward histories in this geometry, and

\[
P,D\le AN^3,\qquad B\le AN^2,\qquad 0\le d_*\le AN,
\tag{32}
\]

the actual original-coordinate packet satisfies

\[
\boxed{
\begin{aligned}
&\sum_{d=0}^{d_*}\sum_{|a|\le P}\sum_{b=0}^{D}
\left|
[p^az^b h^d]\,
h^{N/2}\mathcal J_{\boldsymbol k,\mathfrak h}^{G}
\right|\\
&\qquad\le
\exp\!\left(
C_A N^{3/2}
+C_A N\log(N+2)
+C_A(d_*+1)^3
\right),\qquad G=U,SU.
\end{aligned}
}
\tag{33}
\]

For \(d_*=0\), terms with no active chain are interpreted directly as the full carrier projected on every center; no active bath estimate is needed. For \(d_*<\delta_0\), the packet is identically zero.

The uniform polynomial in (23) has logarithm \(O_A(\log(N+2))\) under (32). The tube cost in (25) is \(O(d_*^3+d_*^2\log(N+2))\). If \(d_*\le\log(N+2)\), the second term is absorbed by \(N\log(N+2)\); otherwise it is absorbed by \(d_*^3\). All graph, mark, active-history, and finite-jet counts fit in the same exponent. This proves (33) for the entire \(O(N)\)-order packet, not only for a fixed leading coefficient.

The already established \(\exp(O(N\log N))\) count of actual Ward histories and the choices of chain lengths can be included without changing (33). Each history retains its own original-label insertion.

## Length-profile refinement

The proof retains more information than the coarse mass bound \(n\le4d_*\). Suppose \(d_*\ge\delta_0\), put \(t_*=d_*-\delta_0\), and order the chain lengths decreasingly. Define

\[
\boxed{
M_{\boldsymbol k}(t)
=\sum_{i=1}^{\min(c,2t)}k_{(i)},
\qquad M_{\boldsymbol k}(0)=0.
}
\tag{34}
\]

Every retained term has active length at most \(M_{\boldsymbol k}(t_*)\), active population at most \(2t_*\), and contact rank at most \(t_*\). The same proof, before replacing those quantities by \(O(d_*)\), gives the stronger bound

\[
\boxed{
\begin{aligned}
\log\|\mathscr P_{\le d_*}^{G}\|_{P,D}
\le C_A\bigl[
&N^{3/2}+N\log(N+2)+t_*^2\\
&+M_{\boldsymbol k}(t_*)\,t_*
\bigl(t_*+\log(N+2)\bigr)
\bigr].
\end{aligned}
}
\tag{35}
\]

The norm is the actual joint coefficient sum in (33). The term \(t_*^2\) includes the signed graph count, while the profile term is the complete rational tube cost. All source, carrier, and normal-jet costs remain \(O_A(N^{3/2}+N\log N)\).

If all chain lengths are at most a fixed even \(L\), then \(M_{\boldsymbol k}(t)\le2Lt\), and (35) reduces to

\[
\boxed{
\log\|\mathscr P_{\le \delta_0+t_*}^{G}\|_{P,D}
\le C_{A,L}\left[
N^{3/2}+N\log(N+2)+(t_*+1)^3
\right].
}
\tag{36}
\]

For \(t_*<\log(N+2)\), the additional \(t_*^2\log(N+2)\) is absorbed by \(N\log(N+2)\); otherwise it is absorbed by \(t_*^3\). Thus every \(t_*=o(N^{2/3})\) gives a subquadratic band above that family's leading pole \(h^{-c}\), with no restriction that \(\delta_0\) be small. Because \(c\ge N/L\), these bands lie inside the original polar projection for all sufficiently large ranks.

For example, when all chains have length four, \(c=N/4\) and \(\delta_0=N/4\). Equation (36) controls the actual original layers at deficits \(N/4,\ldots,N/4+t_*\), including every inherited graph and contact generated there. This is a macroscopic original deficit location, with a growing sublinear width. It is not a claim about a macroscopic width of layers.

## New macroscopic-population band

If \(d_*=o(N^{2/3})\), the right side of (33) is \(\exp(o(N^2))\). The nonzero terms may have

\[
c=N/2-\delta_0,\qquad 0\le\delta_0\le d_*,
\tag{37}
\]

so the original chain population is macroscopic. The result covers every retained graph on its active chains, including dense cycles, multiple contacts, and the genuine fixed poles produced by earlier colored captures.

The gain comes from two completed operations: the signed graph identity removes inactive interactions before taking norms, and the finite normal jet removes a rank-growing source product before source extraction. A termwise absolute estimate of all original pair interactions would lose both cancellations.

For the original polar projection, simply restrict (3) to \(d<m\). In particular \(\mathscr P_{\le d_*}^G\), with \(d_*<m\), is already a polynomial in the unchanged \(h\) coordinate and has the coefficient bound (33) on the original \(O(N^{-2})\) normal disk. No whole-germ bound on that disk follows from this finite-jet theorem.

This gives both a uniform high-pole band and a length-profile band for the actual even-chain family, complementing the small-\(c\) whole-current band of batch 57. It does not control macroscopic-width normal packets, every unbounded chain-length profile, or other neutral geometries. Those gaps still prevent a conclusion about the universal entropy claim.
