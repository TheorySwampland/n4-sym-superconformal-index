# HHL matching moment and local-block obstruction

Date: 2026-10-25. Batch 38. The all-shape HHL decomposition fixes the total multiplicity of each generator in every positive endpoint cone, independently of the gauge used to construct it. The same first-moment identity gives a uniform obstruction to a natural local repair: rearranging the smallest labels inside one fixed proper block, while keeping the rest of the filling fixed, does not produce positive cones block by block even for a column. Thus a general HHL matching must mix such blocks. These are structural constraints on a prospective proof; they do not disprove the complete endpoint cone or packet positivity.

## Ordinary grading

For \(\lambda\vdash n\), write
\[
\partial_{p_1}^{n-2}\widetilde H_\lambda[X;h,t]
=\widetilde A_\lambda s_2+\widetilde B_\lambda s_{11}.
\tag{1}
\]
Native reversal relates this to the vector in [the all-shape HHL reduction](ward-native-hhl-vertical-pair-reduction-37.md):
\[
(A_\lambda,B_\lambda)
=u^{n(\lambda)}
(\widetilde A_\lambda(h,u^{-1}),\widetilde B_\lambda(h,u^{-1})).
\]
The native cone is equivalent to an ordinary-graded positive cone
\[
\boxed{
(\widetilde A,\widetilde B)
=\widetilde C(1,1)+\widetilde R(1,h)+\widetilde S(1,t),
\qquad
\widetilde C,\widetilde R,\widetilde S\in\mathbb Z_{\ge0}[h,t].
}
\tag{2}
\]
For example, the coefficients obtained by reversing a native cone are
\(\widetilde C=t^{n(\lambda)}C(h,t^{-1})\),
\(\widetilde R=t^{n(\lambda)}R(h,t^{-1})\), and
\(\widetilde S=t^{n(\lambda)-1}S(h,t^{-1})\).
These initially have Laurent expressions. Since their sum is the positive polynomial \(\widetilde A\), their nonnegative coefficients preclude any negative exponent. The reverse implication is identical using the second component. Evaluating at \((1,1)\) preserves each generator's total multiplicity.

## First-moment identity

Set \(D_\lambda=\widetilde B_\lambda-\widetilde A_\lambda\). The filling proof in batch 37 gives three ordinary-graded primitive vectors:
\[
w(1,1),\qquad w(1,h),\qquad
W(h^{a(c)},t^{\ell(c)+1}).
\tag{3}
\]
The first comes from a nonattacking, nonvertical marked pair; the second from an attacking pair; the third from a vertically adjacent marked pair whose upper cell is \(c\). For every unordered pair of cells there are exactly \((n-2)!\) fillings of the other labels. Each scalar weight in (3) evaluates to one for an individual filling.

The primitive component differences vanish at \((h,t)=(1,1)\). Therefore derivatives of the scalar weights do not contribute to the first derivatives of \(D_\lambda\). It follows that
\[
\begin{aligned}
\partial_h D_\lambda(1,1)
&=(n-2)!\left(
\#\{\text{attacking pairs}\}
-\sum_{c:\,d(c)\in\lambda}a(c)\right),\\
\partial_t D_\lambda(1,1)
&=(n-2)!\sum_{c:\,d(c)\in\lambda}(\ell(c)+1).
\end{aligned}
\tag{4}
\]

The first bracket telescopes geometrically. Same-row attacking pairs contribute \(\sum_i\binom{\lambda_i}{2}=n(\lambda')\). In each nonbottom row of length \(r\), attacks against the row below contribute \(\binom r2\): an upper cell in column \(j\) attacks the \(j-1\) lower cells to its left. The arms of that same nonbottom row sum to \(\binom r2\). These two contributions cancel. In a column of height \(k\), the vertical weights in the second line sum to \(1+\cdots+(k-1)=\binom k2\). Thus
\[
\boxed{
\partial_h D_\lambda(1,1)=(n-2)!n(\lambda'),
\qquad
\partial_t D_\lambda(1,1)=(n-2)!n(\lambda).
}
\tag{5}
\]
This is a complete polynomial first-moment identity at every shape and size, obtained without a coefficient scan.

## Fixed matching multiplicity

For any cone (2),
\[
D_\lambda=(h-1)\widetilde R+(t-1)\widetilde S,
\qquad
\widetilde A=\widetilde C+\widetilde R+\widetilde S.
\]
Since \(\widetilde A(1,1)=\widetilde B(1,1)=n!/2\), equation (5) determines all three ungraded multiplicities:
\[
\boxed{
\begin{aligned}
R(1,1)&=(n-2)!n(\lambda'),\\
S(1,1)&=(n-2)!n(\lambda),\\
C(1,1)&=(n-2)!\left[\binom n2-n(\lambda)-n(\lambda')\right].
\end{aligned}
}
\tag{6}
\]
The bracket in the last line counts unordered pairs of cells that share neither their row nor their column. Consequently it is nonnegative. These are necessary capacities for every positive gauge, including a gauge not built from the particular HHL decomposition. They are also satisfied by any signed polynomial gauge, since (5) is an identity.

The capacities suggest the appropriate global scale: row and column pairs together use \((n-2)![n(\lambda)+n(\lambda')]\) units, while the remaining geometric cell pairs supply the equal-degree capacity. They do not assert that the corresponding original HHL marked-pair classes themselves have positive cones.

## Proper column block

Fix integers \(2\le m<n\), put \(k=n-m>0\), and consider the single column \(\lambda=(1^n)\). In reading order from top to bottom, put all \(m\) smallest labels in the last \(m\) positions. Fix both the positions and the filling of the remaining \(k\) larger labels. Let the \(m\) low labels vary through every permutation within the bottom block.

For the first component, use the multiset \(\{1,1,3,\ldots,m\}\) inside this block; for the squarefree component sum, use \(\{1,2,\ldots,m\}\). As in the batch-37 coefficient extraction, define \(A_{m,k}\) as the repeated-label weight sum and \(A_{m,k}+B_{m,k}\) as the squarefree sum. Strip off their common fixed outside weight. There is no inversion statistic in a column, and the internal major index is
\[
\operatorname{maj}_{m,k}(w)
=\sum_{j=1}^{m-1}(k+j)\mathbf1_{w_j>w_{j+1}}.
\tag{7}
\]
All outside comparisons have constant weight: in particular, the last outside label is greater than every low label, so the descent at the boundary is fixed. Hence stripping off the common weight does not discard a comparison that depends on \(w\).

Pairing the two smallest values gives
\[
B_{m,k}-A_{m,k}
=\sum_{j=1}^{m-1}(t^{k+j}-1)P_j(t),
\qquad
P_j(1)=(m-2)!.
\tag{8}
\]
Here \(P_j\) sums the weights with the two equal smallest values in positions \(j,j+1\), with their own comparison omitted. Nonadjacent marked positions have equal lift weights and contribute zero to the difference. Equation (8) follows for the complete block and does not make a large-\(n\) approximation.

At \(t=1\),
\[
A_{m,k}(1)=B_{m,k}(1)=\frac{m!}{2},
\]
while
\[
\begin{aligned}
(B_{m,k}-A_{m,k})'(1)
&=(m-2)!\sum_{j=1}^{m-1}(k+j)\\
&=\frac{m!}{2}\left(1+\frac{2k}{m}\right)
>\frac{m!}{2}.
\end{aligned}
\tag{9}
\]

**Obstruction theorem.** The complete proper-block vector \((A_{m,k},B_{m,k})\) has no positive cone (2).

Indeed, both components have \(h\)-degree zero. Positivity in (2) therefore forces \(\widetilde R=0\), since \(h\widetilde R\) would otherwise produce an \(h\)-dependent term in \(B_{m,k}\). The remaining identity would be
\[
A_{m,k}=\widetilde C+\widetilde S,
\qquad
B_{m,k}=\widetilde C+t\widetilde S,
\]
which implies
\[
(B_{m,k}-A_{m,k})'(1)=\widetilde S(1)
\le A_{m,k}(1).
\]
This contradicts (9). Multiplication by the fixed outside monomial does not repair the failure: the component difference vanishes at \(t=1\), so its first derivative receives no extra term from that monomial. Equivalently, positivity forces the cone coefficients to share the monomial factor appearing in \(A_{m,k}\), allowing it to be canceled.

For example, at \(m=2\) the normalized block is exactly \((1,t^{k+1})\), but (9) proves the obstruction for every larger block as well. No finite choice of the number of low labels avoids it uniformly in column height.

The full column vector does have the established positive cone: its ordinary-graded form is a positive polynomial times \((1,t)\). There is no contradiction. The complete construction mixes different positions and outside fillings of the smallest labels, whereas the class in (7) freezes them. The theorem rules out a proof requiring every such fixed-outside class to have a positive cone. It does not rule out a succession of local moves that changes the class.

## Independent row-column ansatz

A related obstruction explains the limit of applying the hook's separate row and column inversion description directly to all shapes. Let
\[
Z_\lambda(h,t)=\sum_{\pi:\lambda\overset{\sim}{\longrightarrow}[n]}
h^{\operatorname{inv}_{\rm row}(\pi)}t^{\operatorname{inv}_{\rm col}(\pi)},
\tag{10}
\]
where row inversions use left-to-right order and column inversions use top-to-bottom order. A zero-weight filling is a linear extension of the order generated by those two directions.

Every nonhook partition contains a \(2\times2\) square. Its upper-right and lower-left cells are incomparable in this order: a directed path never decreases the column index or moves upward. Therefore this finite partial order has at least two linear extensions, and
\[
[h^0t^0]Z_\lambda\ge2
\qquad\text{for every nonhook }\lambda.
\tag{11}
\]
By contrast,
\[
[h^0t^0x_1\cdots x_n]\widetilde H_\lambda=1.
\tag{12}
\]
This last fact follows directly from the HHL statistics. At weight zero there are no descents and no attacking inversions, so each row increases. The last entry of an upper row is smaller than the first entry of the row below: for an upper row of length at least two this is an attacking comparison, and for length one it follows from the vertical comparison in the first column. Thus the entire reading word increases, giving exactly one standard filling.

Equations (11)--(12) show that the two independent inversion counts in (10) cannot give the full Macdonald weight for any nonhook. A column transformation in a general shape must retain the extra cross-row comparisons and arm corrections, or transform them into another nontrivial interaction. The hook geometry avoids this obstruction because its row-column order is a chain.

## Consequence

Equation (6) supplies exact global capacities for the all-shape matching problem. Equations (7)--(9) prove that these capacities can fail inside a fixed proper low-label block, even when the full endpoint is positive. Equations (10)--(12) rule out the bare independent row-column inversion extension beyond hooks. A viable general construction must group across block locations and retain the interactions generated by a \(2\times2\) square. No all-shape cone or complete all-source thermal theorem is asserted here.
