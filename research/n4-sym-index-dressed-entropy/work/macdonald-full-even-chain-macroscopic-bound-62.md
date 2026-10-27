# Full even-chain bound at macroscopic normal width

Batch 62, starting from 8d73475. The actual even forward-chain current on the terminating slice \(u=p^2\) has a subquadratic joint coefficient bound for every component population, including \(c=\Theta(N)\), throughout every prescribed \(O(N)\) normal packet. The full colored bath, original Ward carrier, entire transverse \(z\) source on that slice, inherited continuation, and single \(SU\) quotient are retained. Scope clarified in batch 63: this theorem does not include an independent \(u\) source; the [independent-source defect](macdonald-independent-flavor-chain-pressure-63.md) explains why that extension cannot hold term by term.

For the original chain lengths \(k_1,\ldots,k_c\in2\mathbb N\), \(\sum_i k_i=N\), the result is

\[
\boxed{
\left\|h^c\mathcal J_{\boldsymbol k,\mathfrak h}^{G}\right\|_{J;P,D}
\le
\exp\!\left(C_A[N^{3/2}+N\log(N+2)]\right),
\quad G=U,SU,
}
\tag{1}
\]

uniformly for \(J\le AN\), \(P,D\le AN^3\), and original filter-plus-mark degree at most \(AN^2\). The \(U\) bound has no \(N^{3/2}\) source Euler term. This removes the quadratic wall cost left by the vertex-circle estimate for this entire even-chain family. It does not identify that family with every terminal geometry of the full index.

The proof first continues the same defining period to \(|p|>1\) while \(|\tau|\) is small. There only the endpoint factors pinch at \(\tau=-1\). Their rational Cauchy determinant is kept intact. The logarithm of the remaining colored and positive-source factors has positive normal order, so a finite normal packet has only \(O(N)\) added edges. Exact affine-flow reciprocity then returns the physical \(p=0\) coefficients of that same continued period. A fresh small-\(p\) torus is never substituted.

The [entry](../ENTRY.md) was read in full. The style-markdown skill is used. The inputs are the [full chain determinant and pair identity](macdonald-chain-determinant-transfer-60.md), the [complete original Ward encoding](macdonald-ward-filter-operator-53.md), the [finite-jet source estimate](macdonald-polar-deficit-finite-jet-bound-58.md), and the [affine-flow reciprocity theorem](macdonald-flow-face-reciprocity-52.md). The [signed paired-period argument](macdonald-signed-paired-period-60.md) supplies the polynomial-flow derivative implementation. The companion [elliptic endpoint-cycle calculation](macdonald-elliptic-endpoint-cycle-bound-62.md) gives a separate full-source evaluation and bound for the endpoint reference. The [full colored leading-cumulant proof](macdonald-full-colored-leading-cumulant-62.md) develops the same actual continuation chamber and analytic-test-function transfer, and evaluates the first connected coefficient at arbitrary block size. No numerical calculation, old rerun, or independent review was used.

## Original current and target norm

Keep

\[
u=p^2,\qquad \tau=-e^\nu,\qquad q=-e^\nu z,\qquad
h=1-e^{2\nu},\qquad
Z_{i,a}=\tau^aX_i,\quad 0\le a<k_i.
\tag{2}
\]

Let \(F_h(\boldsymbol X)\) be the complete original-label Ward-transformed carrier after the simple internal chain restrictions. Its original degree parameter is \(B_{\rm carr}\), and no active-rank filter is introduced. Define

\[
\begin{aligned}
g_i&=[h^0](hG_{k_i})
=\frac{(-1)^{k_i/2+1}}{k_i/2}p^{k_i^2},
\qquad a_i=\frac{hG_{k_i}}{g_i},\\
\gamma_{\boldsymbol k}
&=\prod_i\frac{(-1)^{k_i/2+1}}{k_i/2},
\qquad Q_U=1,\quad Q_{SU}=c_{\rm ab}^{-1}.
\end{aligned}
\tag{3}
\]

The actual normalized current is

\[
h^c\mathcal J_{\boldsymbol k,\mathfrak h}^{G}
=p^{N^2}\gamma_{\boldsymbol k}Q_G
\left(\prod_i a_i\right)
\operatorname{CT}_{\Gamma^0}
\left[\prod_{i<j}\widehat B_{ij}\,F_h\right],
\quad
\widehat B_{ij}=p^{-2k_i k_j}B_{k_i,k_j}.
\tag{4}
\]

Use

\[
\|R\|_{J;P,D}
=\sum_{j=0}^{J}\sum_{|a|\le P}\sum_{d=0}^{D}
\left|[h^jp^az^d]R\right|.
\tag{5}
\]

The proof first controls the anchor period in (4). The scalar factors and the original Ward carrier are then included with one shared normal and source budget.

## An accessible chamber for the same period

At small fixed \(|\tau|\), the original defining unit-root contour separates endpoint poles and both colored families. After the exact finite interval cancellation, colored inside poles have the form

\[
X_i/X_j=\tau^a/p,\qquad a\ge1,
\]

and colored outside poles have the opposite form
\(p\tau^{-a}\), \(a\ge1\), with their nonzero nome translates. Increasing \(|p|\) from its defining value through one, while \(|\tau|\) remains sufficiently small, keeps the first family inside and the second outside. Choose \(|q|\) uniformly smaller than all translate margins. The continuation crosses no gauge denominator pole. Discrete parameter coincidences can be avoided along a generic complex parameter path.

Fix now \(|p|>1\). As \(\tau\) approaches \(-1\) from \(|\tau|<1\), colored poles stay separated from a fixed annular neighborhood of the unit-ratio torus. Endpoint poles are the only pinching ones. The same statement holds on the narrow nested endpoint contours used to resolve their contacts; that annular band tends to the unit torus.

Thus the original defining germ is represented in this chamber by its ordinary unit-root period, with the full colored factor analytic near the endpoint cycle. This is a continuation of the original prescription. Returning its scalar coefficient functions to physical \(|p|<1\) later is meromorphic continuation of that germ, not a new constant-term choice.

## Exact rational endpoint and regular input

Write \(E_{ij}^{0}\) for the endpoint factor with theta functions replaced by \(1-x\):

\[
E_{ij}^{0}
=\frac{(1-X_i/X_j)(1-\tau^{k_i-k_j}X_i/X_j)}
{(1-\tau^{-k_j}X_i/X_j)(1-\tau^{k_i}X_i/X_j)}.
\tag{6}
\]

Invert the zero-source colored factors in the \(|p|>1\) chamber. The exact identity is

\[
\boxed{
\widehat B_{ij}\big|_{z=0}
=\tau^{-k_i k_j}E_{ij}^{0}\mathcal L_{ij},
}
\tag{7}
\]

where

\[
\begin{aligned}
\mathcal L_{ij}
={}&\prod_{a=1}^{k_j}
\frac{1-p^{-1}\tau^{a-k_i}X_j/X_i}
{1-p^{-1}\tau^aX_j/X_i}\\
&\times\prod_{b=1}^{k_i}
\frac{1-p^{-1}\tau^{b-k_j}X_i/X_j}
{1-p^{-1}\tau^bX_i/X_j}.
\end{aligned}
\tag{8}
\]

The factor \(\tau^{-k_i k_j}\) includes the powers from both inversions. It is essential for the leading connected coefficient.

The full theta bath is therefore

\[
\prod_{i<j}\widehat B_{ij}
=\tau^{-H}\left(\prod_{i<j}E_{ij}^{0}\right)
\mathcal L\,\mathcal S,
\quad
H=\sum_{i<j}k_i k_j,\quad
\mathcal L=\prod_{i<j}\mathcal L_{ij}.
\tag{9}
\]

Here \(\mathcal S\) is the exact positive-source correction obtained from
\(\theta(x;q)/(1-x)\), including the endpoint correction. It is not an independent approximation.

For even chain lengths, every ratio in (8) has equal numerator and denominator at \(\tau=-1\). The same height-and-parity cancellation applies separately to the positive-source theta factors. Consequently

\[
\boxed{
\log\mathcal L=O(h),\qquad
\log\mathcal S=O(h).
}
\tag{10}
\]

This is a full-source statement at a generic anchor configuration in the accessible chamber. The coefficients are analytic in the fixed neighborhood of the endpoint cycle just described.

## Sparse normal expansion with all input modes retained

For example, one orientation of the logarithm in (8) is

\[
-\sum_{m\ge1}\frac{p^{-m}}m
\bigl(\tau^{-k_i m}-1\bigr)
\left(\sum_{a=1}^{k_j}\tau^{am}\right)(X_j/X_i)^m.
\tag{11}
\]

Every positive normal coefficient cancels the apparent \(1/m\): a differentiated exponential difference supplies a factor \(m\). Thus its order-\(j\) coefficient, \(j\ge1\), is a sum of parity-resolved terms

\[
\sum_{m\ge1}
P_{j,ij,\epsilon}(m)(\epsilon p^{-1})^m(X_j/X_i)^m,
\tag{12}
\]

where \(\epsilon=\pm1\), \(\deg P_{j,ij,\epsilon}\le j-1\), and the polynomial coefficients have size at most \((C(N+1))^{Cj}\). The finite original interval sums and chain-label choices add only a polynomial factor per retained normal order.

The positive-source logarithm has terms of the form

\[
-\sum_{r,m\ge1}\frac{q^{rm}}m
\sum_{\text{original theta occurrences}}
\varepsilon_\alpha
\left(A_\alpha^m+A_\alpha^{-m}\right),
\tag{13}
\]

with \(A_\alpha=p^{b_\alpha}\tau^{a_\alpha}X_i/X_j\), \(|b_\alpha|\le1\), and \(|a_\alpha|\le N\). At the wall the signed sum cancels exactly. Every retained positive normal coefficient again supplies a factor \(m\). Retaining source order through \(D\) forces

\[
rm\le D.
\tag{14}
\]

These source terms therefore have finite total gauge bandwidth and physical nome bandwidth at most \(D\), up to harmless fixed constants. Their normal coefficients are polynomially bounded in \(N+D+J+2\). The relation \(q=-e^\nu z\) is included: its extra normal slope is \(rm\), already bounded by (14).

By (10), a joint normal coefficient through order \(J\) in \(\mathcal L\mathcal S\) contains at most \(J\) logarithmic occurrences in total. In particular,

\[
E_{\rm col}\le J,\qquad
\deg P_{\rm flow}\le J,
\tag{15}
\]

for the unbounded zero-source edges (12). All their positive indices are still summed. The source-positive occurrences are finite Laurent marks with total gauge and nome bandwidth \(O(D)\). Their coefficient norm and combinatorial choice count are at most

\[
\bigl(C(N+D+J+2)\bigr)^{CJ}.
\tag{16}
\]

No input-mode cutoff has been imposed on (12). Their continuation is the next step of the argument.

## Untouched endpoint determinant

The rational Cauchy identity gives

\[
\boxed{
\prod_{i<j}E_{ij}^{0}
=\left(\prod_i(1-\tau^{k_i})\right)
\det_{i,j}
\frac1{1-\tau^{k_j}X_j/X_i}.
}
\tag{17}
\]

Each permutation term has exactly one directed zero-nome edge entering and leaving every original vertex, including loops. A directed zero-edge cycle \(C\) has total exponent

\[
K_C=\sum_{i\in C}k_i>0.
\tag{18}
\]

Keep these denominators intact while expanding (12)--(13). In particular, do not differentiate them into parallel zero edges.

The endpoint functional with its explicit numerator in (17) is normal-holomorphic on analytic Laurent insertions. For a monomial insertion, its edge equations have a unique solution on a path and one common free integer on a cycle; each cycle contributes at most one simple pole \(1/(1-\tau^{K_C})\). The numerator has \(c\) normal zeros and there are at most \(c\) cycles. This proves holomorphy for finite Laurent insertions. Uniform exponential decay of Fourier coefficients extends it to insertions analytic in a fixed annular neighborhood.

It follows that the normal packet through \(J\) uses only the insertion jets through \(J\) in (10). This justifies the finite normal expansion before the remaining endpoint period. The argument is made in the accessible chamber, where the colored insertion is analytic on that neighborhood; it is not a pointwise Taylor expansion across a colored pinch.

## Exact flow continuation to physical nome coefficients

After selecting the finite source and original carrier data, a permutation term of (17) together with (12) is a polynomially weighted affine-flow constant term. It has

\[
V\le c,\qquad E_0=c,\qquad E_{\rm col}\le J,
\tag{19}
\]

and total external positive charge bounded by

\[
B_{\rm flow}\le C(B_{\rm carr}+D+J+1).
\tag{20}
\]

Shifting a colored index from \(m\ge1\) to a nonnegative variable changes only this polynomial bandwidth and a finite nome translation.

Apply the common independent-edge inversion from the affine-flow reciprocity theorem before physical specialization. If \(E=E_0+E_{\rm col}\), its number of translation/support pieces is at most

\[
2^E\binom{U+E}{E},
\qquad U\le(V-1)B_{\rm flow}+E.
\tag{21}
\]

More explicitly, with incidence matrix \(A\), external divergence \(\delta\), and independent edge variables \(w\), the exact identity used is

\[
H_\delta(w):=\sum_{\substack{x\ge0\\Ax=\delta}}w^x
=\sum_{(u,S)\in\Gamma_\delta}
(-1)^{\dim C_S}w^uH_{C_S}(w^{-1}),
\qquad
C_S=\{x\ge0:Ax=0,\ x_e=0\ (e\notin S)\}.
\]

The path-removal partition bounds \(\|u\|_1\) by \(U\) and gives (21). It includes disconnected graphs, isolated vertices, loops, and lower-dimensional circulation cones. If the external charges do not balance on a connected component, the corresponding flow set is empty.

This is inversion of every edge variable, not partial inversion of only the colored edges. Under the physical specialization, \(w_0=\tau^{k_i}\) becomes \(\tau^{-k_i}\), and \(w_{\rm col}=\epsilon p^{-1}\) becomes \(\epsilon p\). Every colored edge therefore has positive physical \(p\)-degree. Each zero-edge cycle has a positive sum \(K_C\) before inversion and the negative sum \(-K_C\) afterward. It never has zero total exponent, even when it is a disconnected component or a one-vertex loop. A circulation containing a colored edge has strictly positive reciprocal \(p\)-degree. Hence no circulation ray specializes identically to \(1-1\).

For a physical nome window through \(P\), a sufficient reciprocal colored-flow window is

\[
Q_{\rm flow}
\le C\bigl(P+N^2+D+U+J+1\bigr).
\tag{22}
\]

This includes the original \(p^{N^2}\) translation and the finite source shifts; additional scalar-factor shifts are included below. There are at most
\(\binom{Q_{\rm flow}+E_{\rm col}}{E_{\rm col}}\) colored flow vectors. At each one, zero-edge paths are uniquely determined and a zero-edge cycle has one free common flow. Its geometric sum is \(1/(1-\tau^{-K_C})\).

The edge exponents \(k_i\) need not be equal. They are positive and at most \(N\), so minimal zero flows and their resulting \(\tau\)-exponents have polynomial bounds in \(N,Q_{\rm flow},U\). This is the only extension of the equal-exponent display in the original reciprocity note; its path/cycle proof is unchanged.

The zero-cycle series is summed as the rational function \(1/(1-\tau^{-K_C})\). It is not replaced by an outward endpoint prescription. One can first sum the reciprocal graph at small \(p\) and \(|\tau|>1\), where these geometric series converge, and then use the independent-edge rational identity to continue it. Equivalently, sum each zero cycle rationally before specializing \(\tau\). If a cycle is rewritten with positive exponent, its exact sign and monomial are retained:

\[
\frac1{1-\tau^{-K_C}}=-\frac{\tau^{K_C}}{1-\tau^{K_C}}.
\]

After multiplication by the endpoint numerator, the normal pole is removable as described below. Thus the continued inward class is fixed by the original \(|p|>1,\ |\tau|<1\) defining constant term and the rational identity, rather than by any new choice of root contours in the reciprocal chamber.

The polynomial weights in (12) are Euler derivatives in colored edge variables. Applying them to the independent-edge inversion identity gives polynomials in translated colored flows of total degree at most \(J\). They do not differentiate the zero-edge cycle denominators. Their coefficient and evaluation costs are polynomial-to-the-\(O(J)\), as in the signed paired-period proof.

Finally retain the numerator \(\prod_i(1-\tau^{k_i})\) from (17). It cancels the at most \(c\) simple normal poles of the zero cycles. Normal coefficients through \(J\) of the remaining cycle units and polynomially bounded \(\tau\)-powers have cost

\[
\bigl(C(N+P+D+B_{\rm carr}+J+2)\bigr)^{C(c+J)}.
\tag{23}
\]

The permutation count, (16), (21), and the colored-vector count have the same scale. All equalities started in the original convergent chamber and continued as rational functions before the physical \(p=0\) expansion. Thus this estimate concerns the inherited physical coefficient germ.

Combining them gives the anchor-period estimate

\[
\boxed{
\left\|
\operatorname{CT}_{\Gamma^0}
\left[\prod_{i<j}\widehat B_{ij}\,F_h\right]
\right\|_{J;P,D}
\le
\mathcal W(F)\,
\bigl(C(N+P+D+B_{\rm carr}+J+2)\bigr)^{C(c+J)},
}
\tag{24}
\]

where \(\mathcal W(F)\) is the already assembled finite Fourier, source, and normal coefficient cost of the original carrier, with the same shared budgets. Equation (24) uses no quadratic-dimensional unrestricted zero-edge cone: its zero graph is a permutation graph and its colored edge count is at most \(J\).

## Original carrier and scalar restoration

For the original bounded filter and normalized mark, apply the actual original-label Ward operator before chain restriction. The compact Fourier estimate bounds its assembled gauge coefficients by \(\exp(O(N\log(N+2)))\). It has at most \(N-1\) Ward inverses. Their retained source coefficients cost at most \((D+1)^{N-1}\), with the negative-charge rewrite included. Internal chain substitutions have normal slope at most \(CN B_{\rm carr}\). Their \(O(N)\) jets add polynomial-to-the-\(O(N)\) cost.

Consequently, under the windows of (1),

\[
\mathcal W(F)\le\exp(O_A(N\log(N+2))).
\tag{25}
\]

This keeps the literal original threshold, original rank, and all original-label coefficients. No raw paired-filter value or absolute polynomial-basis norm is used. Terminal neutrality permits the scalar specialization from batch 60, but it is not required for (24).

The normalized internal factors \(a_i\) have wall value one. Their finite-jet logarithmic kernels satisfy the same global polynomial estimates established in batch 58. Source-positive negative nome shifts are bounded by the original source degree. The single complete \(SU\) inverse has its fixed wall Euler cost \(\exp(C\sqrt{D+1})\); its higher normal coefficients have positive-order Lambert bounds. It is applied once.

To convolve these scalar factors with (24), retain the entire negative nome translation band before truncating. The enlarged window is still polynomial in \(N,P,D,B_{\rm carr},J\), of the type (22), and enters only a logarithm in (23). There is one normal budget and one source budget for the whole product, rather than a maximal independent budget for every factor.

The coefficient \(|\gamma_{\boldsymbol k}|\le1\), and the original incidence/history and chain-choice counts are \(\exp(O(N\log(N+2)))\). These facts prove (1).

## Full connected scalar packet

For the genuine scalar giant block, let \(M_A\) be the full normalized bath moment for a subset \(A\), and set

\[
C_B=\sum_{\pi\in\Pi(B)}
(-1)^{|\pi|-1}(|\pi|-1)!\prod_{A\in\pi}M_A,
\qquad k_B=h^{1-|B|}C_B.
\tag{26}
\]

The exact rank valuation gives the holomorphy of \(k_B\). Apply the common polynomial estimate above to the product of disjoint subset moments, allocating one total normal and source budget. The partition count and its factorial coefficient add only \(\exp(O(N\log(N+2)))\). To retain \(k_B\) through \(J\), retain the completed \(C_B\) through \(J+|B|-1=O(N)\).

Thus, uniformly also for \(|B|=\Theta(N)\),

\[
\boxed{
\sum_{j=0}^{J}\sum_{|a|\le P}\sum_{d=0}^{D}
\left|[h^jp^az^d]k_B\right|
\le\exp(O_A(N\log(N+2))).
}
\tag{27}
\]

This bounds the already-signed giant scalar state left by batch 61, including its full source and requested normal packet. It does not estimate individual Newton-recursion branches, which can have much larger intermediate coefficients.

## Original projection and scope

The original rank-\(N\) normal coordinate satisfies

\[
h^{N/2}\mathcal J_{\boldsymbol k,\mathfrak h}^{G}
=h^{N/2-c}\left(h^c\mathcal J_{\boldsymbol k,\mathfrak h}^{G}\right).
\tag{28}
\]

Therefore every original polar layer and every prescribed \(O(N)\) extension of its finite jet inherits (1), with no sublinear restriction on the original or relative deficit. The full source, physical nome windows, complete \(SU\) quotient, and original projection remain as specified.

The improvement comes from an exact defining-chamber continuation and signed determinant/flow completion. It does not claim that the large chronological or vertex-tube supremum is smaller than previously found.

This closes the finite coefficient norm for the whole even forward-chain family considered in batches 57--61, including its macroscopic connected blocks. Other terminal neutral geometries, the complete index assembly, and the universal four-charge entropy assertion are not settled by this family bound.
