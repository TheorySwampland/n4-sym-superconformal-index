# Full colored leading scalar cumulant

Batch 62, starting from `8d73475`. The actual scalar connected current of an arbitrary labeled block of even forward chains on the terminating slice \(u=p^2\) has an explicit, nonzero leading normal coefficient. The formula includes the full colored completion and the complete transverse \(z\) source on that slice. It applies when the chain population is proportional to the physical length. The slice restriction is stated explicitly here in batch 63; the formula does not assert independence of an additional independent \(u\) source.

For lengths \(k_1,\ldots,k_s\in2\mathbb N\), total length \(n=\sum_i k_i\), and the original inherited scalar period,

\[
\boxed{
[h^{s-1}]\operatorname{CT}_{\rm phys}
\sum_{G\text{ connected on }[s]}
\prod_{\{i,j\}\in E(G)}(\widehat B_{ij}-1)
=\frac{\prod_i k_i}{2^{s-1}n}
\prod_{j=1}^{s-1}(n-j),
\qquad \widehat B_{ij}=p^{-2k_i k_j}B_{ij}.
}
\tag{1}
\]

The right side is independent of \(p\) and the transverse \(z\) source on \(u=p^2\). It has logarithm \(O(n\log n)\), uniformly for all even length partitions. The companion [macroscopic bound](macdonald-full-even-chain-macroscopic-bound-62.md) controls the full finite normal packet; the [elliptic endpoint cycle bound](macdonald-elliptic-endpoint-cycle-bound-62.md) supplies its endpoint estimate. No assertion about higher connected normal coefficients is needed for (1).

The [entry](../ENTRY.md) was read in full. The style-markdown skill is used. The proof uses the exact color factorization from the [chain determinant note](macdonald-chain-determinant-transfer-60.md), an actual continuation of the original root period, and a finite signed graph expansion. No numerical calculation, old rerun, or independent review was used.

## Exact endpoint and regular factor

Keep

\[
u=p^2,\qquad \tau=-e^\nu,\qquad q=-e^\nu z,\qquad h=1-e^{2\nu},
\qquad W_i=\tau^{k_i}X_i,
\tag{2}
\]

and define

\[
Q_i(x)=\prod_{a=1}^{k_i}\theta\left(\frac{px}{\tau^aX_i};q\right).
\]

The exact normalized pair bath factors as

\[
\boxed{
\widehat B_{ij}=E_{ij}\mathcal R_{ij},
}
\qquad
E_{ij}
=\frac{\theta(X_i/X_j)\theta(W_i/W_j)}
{\theta(X_i/W_j)\theta(W_i/X_j)},
\tag{3}
\]

\[
\mathcal R_{ij}
=\tau^{-3k_i k_j}
\frac{Q_j(W_i)}{Q_j(X_i)}
\frac{Q_i(W_j)}{Q_i(X_j)}.
\tag{4}
\]

All theta functions in this note have nome \(q\), unless another nome is displayed. Both color orientations and the entire scalar power in (4) are retained.

The key distinction is analytic: in the chamber below, \(\mathcal R_{ij}\) is a normal unit on a fixed neighborhood of the unit-ratio torus, whereas \(E_{ij}\) retains the actual endpoint pinch.

## A chamber reached by the original period

Start in the original defining chamber with \(|\tau|\) sufficiently small, \(0<|p|<1\), and source small enough to separate every nonzero nome translate. After exact interval cancellation, the zero-nome colored pole families in a pair are of the forms

\[
v=\tau^a/p\quad\text{inside},
\qquad
v=p\tau^{-b}\quad\text{outside},
\qquad a,b\ge1.
\tag{5}
\]

Hold \(\tau\) small and continue \(p\) to a fixed value with \(|p|>1\). The inside poles in (5) stay inside the original unit-ratio contour and the outside poles stay outside. Choose the source uniformly smaller than the finitely many translate margins along this path. Numerator zeros encountered on the path do not require a contour change. Thus the same original unit-root period represents the continued physical germ.

Next approach \(\tau=-1\) with \(|\tau|<1\), keeping \(|p|>1\) fixed and the source sufficiently small. The colored pole families stay separated from unit ratios: their wall limits have moduli \(|p|^{-1}\) or \(|p|\). Their nonzero nome translates also stay separated. Only endpoint poles approach the unit-ratio torus.

More explicitly, choose \(\epsilon>0\) with \(|p|>e^{4\epsilon}\), and then choose \(|q|\) sufficiently small. For \(h\) near zero, the denominators in (4) are nonzero whenever

\[
e^{-2\epsilon}<|X_i/X_j|<e^{2\epsilon}.
\tag{6}
\]

Hence every \(\mathcal R_{ij}\) is normal-holomorphic on this fixed annular neighborhood, and

\[
\mathcal R_{ij}(0)=1.
\tag{7}
\]

The endpoint contour deformation can be performed wholly inside (6). Its restricted zero-nome monomials are powers of \(\tau\), whose modulus envelope tends to one. Choose nested target root radii within \((e^{-\epsilon},1)\), and then take \(|\nu|\) small enough that their spacing dominates this endpoint envelope. Positive nome translates remain below the deformation band and negative translates remain above it. Every regular color factor is analytic throughout this actual endpoint deformation.

This constructs a useful chamber of the same continued period. It does not replace the physical contour by a new unit contour in the region \(|p|<1\). The resulting coefficient identity is continued back as a meromorphic identity of the original germ.

## Endpoint connected contact as a diagonal functional

For a nonempty labeled set \(C\), let

\[
U_C^E=\sum_{G\text{ connected on }C}\prod_{\{i,j\}\in E(G)}(E_{ij}-1),
\qquad n_C=\sum_{i\in C}k_i.
\tag{8}
\]

For a singleton, set \(U_C^E=1\). If \(F_h\) is analytic in the annular neighborhood (6), the complete endpoint current satisfies

\[
\boxed{
\operatorname{CT}_{\rm end}\left[U_C^E F_h\right]
=h^{|C|-1}\gamma_C\,
\operatorname{CT}_{Y}F_0(X_i=Y\text{ for }i\in C)
+O(h^{|C|}),
}
\tag{9}
\]

where

\[
\boxed{
\gamma_C
=(-1)^{|C|-1}(|C|-1)!
\frac{\prod_{i\in C}k_i}{2^{|C|-1}n_C}.
}
\tag{10}
\]

This is a diagonal evaluation statement for an analytic carrier, not only a scalar endpoint moment. The companion [elliptic endpoint cycle bound](macdonald-elliptic-endpoint-cycle-bound-62.md) gives the full-source cycle representation and its higher finite jets.

To prove it, first observe that \(E_{ij}-1=O(h^2)\) at separated roots. The first normal derivative vanishes: the endpoint slopes in the two numerator factors and the two denominator factors have equal sums, and their wall theta arguments agree because the lengths are even. Nome derivatives cancel there as well.

In a terminal endpoint contact flag of rank \(r\), each complete contact supplies a factor \(h\). If \(r<|C|-1\), connectedness leaves at least \(|C|-1-r\) cross-component endpoint edges. Their pointwise order is \(h^2\). The terminal contribution therefore starts at least at

\[
h^{r+2(|C|-1-r)},
\]

which is higher than \(h^{|C|-1}\). Only full-rank endpoint contacts contribute to (9).

A completed endpoint contact concatenates two chains exactly. Its scalar residue is

\[
r^E_{k,l}
=-Q^{-2}\frac{\theta(\tau^k)\theta(\tau^l)}{\theta(\tau^{k+l})},
\qquad Q=(q;q)_\infty.
\tag{11}
\]

The remaining endpoint baths telescope to those of the concatenated chain. A complete concatenation of all chains in \(C\) thus has scalar

\[
(-1)^{|C|-1}Q^{-2(|C|-1)}
\frac{\prod_{i\in C}\theta(\tau^{k_i})}{\theta(\tau^{n_C})}.
\tag{12}
\]

There are \((|C|-1)!\) actual complete ordered concatenations. They are the cyclic orders of the labeled blocks, written with the final surviving root first. With a fixed increasing elimination order, deleting each active block into its immediate preceding surviving block gives the corresponding unique contact history. Each history has the ordinary positive inward residue incidence; the scalar sign is already in (12).

At the wall,

\[
\theta(\tau^{k};q)=\frac{k}{2}h\,Q(0)^2+O(h^2).
\tag{13}
\]

Taking the complete ratio in (12) proves (10), including its source independence. All concatenating anchor offsets are even sums of original lengths, so all their anchors tend to the same \(Y\); the analytic carrier therefore gives the diagonal evaluation in (9). Full-rank connected residues of a disconnected endpoint graph vanish, so the same calculation applies to the connected sum (8).

## Normal truncation before the endpoint period

The chamber argument also supplies a finite-jet legitimacy statement. The endpoint period maps a normal-holomorphic analytic carrier on (6) to a normal-holomorphic germ. In its exact endpoint deformation, every contact has nonnegative normal order and the separated base periods are holomorphic. Complete multiple residues are retained in this statement.

Consequently, for every finite \(J\), an analytic regular factor may be Taylor-expanded modulo \(h^{J+1}\) before the endpoint period is applied. Its remainder still has order \(h^{J+1}\) afterward. There is no negative endpoint normal power that could lower that order. Scalar regularized chain factors \(hG_k\) can be included without changing the assertion.

This justifies finite sparse expansions of the colored and source factors in this actual chamber. The companion [macroscopic proof](macdonald-full-even-chain-macroscopic-bound-62.md) applies its affine-flow estimate after this truncation. The present lemma does not itself estimate coefficient norms, and it does not discard derivatives of the analytic carrier at higher normal orders.

## First regular edge

Let \(\mathcal E_r(x)=x\partial_x\log\theta(x;r)\). From (4), the first normal coefficient is

\[
\boxed{
\mathcal R_{ij}
=1+hL_{ij}(v)+O(h^2),
\qquad
L_{ij}(v)
=\frac{k_i k_j}{2}
\left[3-\mathcal E_{q_0^2}(p^2v^2)
-\mathcal E_{q_0^2}(p^2/v^2)\right],
\quad q_0=-z.
}
\tag{14}
\]

Indeed, at the wall \(Q_j(x)\) is the product of equal numbers of \(\theta(px/X_j)\) and \(\theta(-px/X_j)\). The identity \(\theta(x;q)\theta(-x;q)=\theta(x^2;q^2)\) combines their logarithmic derivatives. Differentiating \(Q_j(W_i)/Q_j(X_i)\) gives \(k_i k_j\mathcal E_{q_0^2}(p^2v^2)\) in the \(\nu\)-coordinate. All parameter derivatives of \(Q_j\) itself cancel in that ratio at \(W_i=X_i\). The other orientation gives the inverse-ratio term, and \(\nu=-h/2+O(h^2)\) gives (14).

For \(|p|>1\) and sufficiently small \(|q_0|\), the inverted arguments \(p^{-2}v^{\pm2}\) lie in the ordinary theta annulus on \(|v|=1\). There,

\[
\operatorname{CT}_v\mathcal E_{q_0^2}(p^{-2}v^{\pm2})=0,
\qquad
\mathcal E_r(x^{-1})=1-\mathcal E_r(x).
\]

It follows that

\[
\boxed{\operatorname{CT}_vL_{ij}(v)=\frac{k_i k_j}{2}.}
\tag{15}
\]

This is the complete regular-edge mean in the continued chamber. Using the opposite Laurent annulus at \(|p|<1\) without its inherited colored contacts would give a different mean. The continuation above is what fixes (15) for the original scalar current.

## Signed endpoint partition and quotient tree

Use the finite identity

\[
\widehat B_{ij}-1
=(E_{ij}-1)+(\mathcal R_{ij}-1)
+(E_{ij}-1)(\mathcal R_{ij}-1).
\tag{16}
\]

It represents a connected graph by endpoint edges and regular edges, allowing both on a pair. Let \(\pi\) be the partition into connected components of its endpoint-edge subgraph. If \(r=|\pi|\), the endpoint components supply at least normal order \(s-r\), by (9). At least \(r-1\) regular edges are needed to connect them, and each has an explicit factor \(h\).

At order \(h^{s-1}\), there are therefore exactly \(r-1\) regular edges. They form a tree on the blocks of \(\pi\). There is no regular edge within an endpoint block and no higher regular jet at this order. Equation (9) collapses each endpoint block to one anchor while retaining its exact coefficient \(\gamma_C\).

For a regular edge between two blocks \(C,D\), summing its possible original endpoints gives \(n_Cn_D\) times the common kernel in (14) divided by \(k_i k_j\). Integrating leaves of the quotient tree and using (15) supplies the edge weight \(n_Cn_D/2\). The weighted Cayley identity then gives the tree sum

\[
2^{-(r-1)}n^{r-2}\prod_{C\in\pi}n_C.
\tag{17}
\]

For \(r=1\), this expression is interpreted as one, which is also its displayed value.

Thus the complete leading scalar coefficient is exactly

\[
\begin{aligned}
\kappa_B
&=\sum_{\pi\in\Pi([s])}
2^{-(|\pi|-1)}n^{|\pi|-2}
\prod_{C\in\pi}n_C\gamma_C\\
&=\frac{\prod_i k_i}{2^{s-1}}
\sum_{\pi\in\Pi([s])}
(-1)^{s-|\pi|}n^{|\pi|-2}
\prod_{C\in\pi}(|C|-1)!.
\end{aligned}
\tag{18}
\]

All colored contributions have been included through the analytic regular factor and its actual scalar mean. This is not a truncation to selected zero-color contacts.

The signed cycle-count identity

\[
\sum_{\pi\in\Pi([s])}
(-1)^{s-|\pi|}x^{|\pi|}\prod_{C\in\pi}(|C|-1)!
=x(x-1)\cdots(x-s+1)
\tag{19}
\]

now evaluates (18) and proves (1). The proof holds on an open small-source chamber of the same defining period. Meromorphic continuation therefore proves the full-source identity for the inherited physical germ, including the region used for physical coefficient extraction.

## Macroscopic size and actual scalar pole

Since \(n\ge2s\), every factor in (1) is positive. The connected valuation \(h^{s-1}\) is therefore sharp for the actual scalar current at every size. A convenient uniform bound is

\[
0<\kappa_B
\le\frac{\prod_i k_i}{2^{s-1}}n^{s-2},
\qquad
\log(1+\kappa_B)=O(n\log(n+2)).
\tag{20}
\]

For \(s\) dimers, \(n=2s\), the explicit value is

\[
\boxed{\kappa_{2,\ldots,2}=\frac{(2s-1)!}{s\,s!}.}
\tag{21}
\]

Restoring the original internal factors and the pair normalization gives the actual giant connected scalar sector

\[
\mathcal J_B^{U,\mathrm{conn}}
=\left(\prod_iG_{k_i}\right)
p^{2\sum_{i<j}k_i k_j}\operatorname{CT}_{\rm phys}U_B.
\]

Using \([h^{-1}]G_k=(-1)^{k/2+1}p^{k^2}/(k/2)\), its leading pole is

\[
\boxed{
[h^{-1}]\mathcal J_B^{U,\mathrm{conn}}
=(-1)^{n/2+s}\frac2n
\left(\prod_{j=1}^{s-1}(n-j)\right)p^{n^2}.
}
\tag{22}
\]

This includes the original physical nome translation. For \(SU\), multiply (22) by the complete wall abelian inverse. For an exact anchor-independent original Ward carrier \(F_h\), multiply by its actual value \(F_h|_{h=0}\); no raw filter wall value is substituted. Original flag incidences and Weyl normalization are restored separately.

For scalar carrier one, the unitary source window has only source degree zero. The special-unitary wall inverse has a fixed Euler-product source cost \(\exp(O(\sqrt{D+1}))\) and a polynomial finite nome-window cost. Thus the actual leading scalar connected sector, for either gauge group, has logarithmic finite-window norm

\[
O\left(n\log(n+2)+\sqrt{D+1}+\log(P+n^2+D+2)\right).
\tag{23}
\]

For an original scalar Ward carrier with the established assembled Fourier and depth bounds, its finite source window adds at most \(O(N\log(N+B+D+2))\). In particular cubic source and nome windows, quadratic filter degree, and a macroscopic giant block still give a subquadratic bound for this leading sector.

Equation (22) is a statement about the giant connected sector of the chain current. Other set partitions and higher normal coefficients can contribute to the same pole in the full physical index. Their control is not inferred merely from the nonvanishing or the rate in (20)--(23).
