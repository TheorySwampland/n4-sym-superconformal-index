# Backward theta circuit and winding normal form

Date: 2026-10-27. Batch 48, starting from `410cdb5`. On the long source divisor \(qt^\ell=1\), \(N<2\ell\), every physically oriented primitive circuit in the exact specialized Frobenius current has nome winding one. The only genuine second-layer circuit consists of \(\ell\) forward first-layer edges, one forward \(pt\) edge, and one backward \(q/(pt)\) edge. This gives a finite critical alphabet and an explicit two-path normal form, retaining the physical orientation lost in the attempted batch-47 exclusion.

The ordered first-layer path residue of an isolated such mixed circuit has no source pole. For positive path lengths its remaining second-layer contact residue is actually \(O(1-qt^\ell)\). This calculation does not commute arbitrary overlapping contact residues with the path contraction. The [companion current-support theorem](macdonald-specialized-residue-support-48.md) independently proves cancellation off the canonical long-block variety in the complete signed residue. The remaining global problem is the signed contraction of contacts attached to that variety.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the exact [physical theta representation](macdonald-direct-specialized-source-reduction-47.md) and [cycle normalization](macdonald-specialized-cycle-normalization-47.md). No numerical computation or previous check is rerun.

## Actual current and physical orientation

Keep

\[
u=p^2,\qquad z=\frac q{pt},\qquad
S=1-qt^\ell,\qquad 2\le\ell\le N<2\ell.
\tag{1}
\]

At the source divisor, \(p,t\) are generic and independent, \(q=t^{-\ell}\), and \(|q|<1\). The defining physical chamber before continuation is
\(0<|p|,|t|<1\), \(0<|q|<|pt|\). With \(\theta(x)=\theta(x;q)\), the exact specialized period is a finite signed permutation sum

\[
\mathcal I_N^U[F]
=\frac{P_N}{N!}\sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)
\operatorname{CT}_{\rm phys}
F(Z)H_N(Z)
\prod_iK_\alpha(Z_i/Z_{\sigma(i)}),
\tag{2}
\]

where

\[
K_\alpha(v)=\frac{\theta(\alpha tv)}{\theta(\alpha)\theta(tv)},
\qquad
H_N=\prod_{i\ne j}\frac{\theta(pZ_i/Z_j)}{\theta(ptZ_i/Z_j)}.
\tag{3}
\]

The scalar \(P_N\) is the exact one in the normalization note. The auxiliary \(\alpha\) is chosen away from its scalar zeros and poles. Equation (2) is an identity of the physical current established in its defining chamber, then continued; no new contour is assigned at (1).

For any denominator \(\theta(av;q)\), its two physical products are

\[
\theta(av;q)^{-1}
=\prod_{n\ge0}(1-avq^n)^{-1}
\prod_{n\ge0}(1-q^{n+1}/(av))^{-1}.
\tag{4}
\]

The second sequence reverses the gauge orientation. Thus a directed elementary pole carries one of the weights

\[
\begin{array}{c|c|c}
\text{type}&\text{weight}&\text{nome exponent}\\ \hline
A&tq^n&n\\
\overline A&q^{n+1}/t&n+1\\
B&ptq^n&n\\
\overline B&q^{n+1}/(pt)&n+1
\end{array}
\qquad n\ge0.
\tag{5}
\]

The \(A\)-edge in one summand belongs to the permutation \(\sigma\); choosing \(\overline A\) reverses that edge. The second-layer edges come from the full root product \(H_N\). Their physical signs are not replaced by an arbitrary integer translate of a common forward orientation.

## Winding budget

Take a primitive directed denominator circuit with distinct vertices and at most \(N\) edges. Let \(a_+,a_-,b_+,b_-\) be its four edge counts, and let \(k\) be the sum of the nonnegative nome exponents in (5). Its closing equation is

\[
t^{a_+-a_-+b_+-b_-}
p^{b_+-b_-}q^k=1.
\tag{6}
\]

At (1), generic independence of \(p,t\) implies

\[
b_+=b_-=:b,
\qquad a_+-a_-=\ell k.
\tag{7}
\]

Every reversed edge uses at least one unit of nome winding, so

\[
k\ge a_-+b.
\tag{8}
\]

The number of edges is consequently

\[
L=a_++a_-+2b=\ell k+2a_-+2b\le N<2\ell.
\tag{9}
\]

There is no nonempty circuit with \(k=0\): (8) forces \(a_-=b=0\), and then (7) forces \(a_+=0\). Equation (9) excludes \(k\ge2\). Hence

\[
\boxed{k=1,\qquad a_-+b\le1.}
\tag{10}
\]

Before using the permutation structure, the three possibilities are exactly

* \(a_+=\ell\), \(a_-=b=0\): an \(\ell\)-cycle of forward \(A\)-edges with exactly one extra \(q\)-shift;
* \(a_+=\ell+1\), \(a_-=1\), \(b=0\): \(\ell+1\) forward \(A\)-edges and one backward \(\overline A\)-edge, with no additional nome shift;
* \(a_+=\ell\), \(a_-=0\), \(b=1\): \(\ell\) forward \(A\)-edges, one \(B\)-edge, and one \(\overline B\)-edge, with no additional nome shift.

The middle possibility is absent in a single summand of (2). The first-layer graph is a disjoint union of permutation cycles. A directed circuit using only its edges must traverse a whole permutation cycle with a consistent orientation. Reversing exactly one edge cannot give such a circuit. This also holds for a permutation two-cycle, where the two native directed edges have opposite incidence and mixed reversal makes them parallel. A diagonal permutation entry is a scalar and gives no divisor (1) for \(\ell\ge2\).

Thus the actual source-critical primitive alphabet in each exact permutation summand is

\[
\boxed{
\begin{array}{ll}
\text{pure circuit:}&\ell-1\text{ edges of weight }t,
\text{ one edge of weight }tq;\\[2pt]
\text{mixed circuit:}&\ell\text{ edges of weight }t,
\text{ one edge of weight }pt,
\text{ one edge of weight }q/(pt).
\end{array}
}
\tag{11}
\]

The mixed circuit has exactly \(\ell+2\) vertices and therefore does not fit when \(N<\ell+2\). Higher theta translates cannot occur on a primitive circuit critical for this divisor. Closed walks with larger total winding can still repeat or combine the circuits (11); they are not additional primitive types. In particular, (11) does not exclude connected unions of overlapping mixed circuits.

This is a statement about the critical directed part of the actual denominator graph. Other theta and gamma factors remain in the continued relative bath. They are not discarded or assigned a uniform norm on the ground that they do not form a new primitive circuit.

## Two-path orbit

Cut the two second-layer edges of a primitive mixed circuit. The remaining first-layer edges form two directed paths, possibly of length zero. Write their lengths as

\[
a,b\ge0,\qquad a+b=\ell.
\tag{12}
\]

Up to reversing the naming of the paths and a common scale, its orbit is

\[
\begin{aligned}
X&=(x,tx,\ldots,t^ax),\\
Y&=(y,ty,\ldots,t^by),
\qquad y=pt^{a+1}x.
\end{aligned}
\tag{13}
\]

The last backward edge closes because

\[
\frac q{pt}\,t^by
=qt^{a+b}x=x
\quad\text{on }S=0.
\]

This records both the first-nome height and the integer winding. In particular the two paths lie at different \(p\)-heights; they are not generally a single canonical \(\ell\)-string.

For generic remaining coordinates, the orbit (13) contains a canonical \(\ell\)-string only if

\[
\max(a,b)\ge\ell-1,
\quad\text{equivalently}\quad
\min(a,b)\le1.
\tag{14}
\]

Indeed generic independence of \(p,t\) prevents a \(t\)-string from mixing the two different \(p\)-heights, and the two path populations are \(a+1\) and \(b+1\). The companion current-support theorem therefore forces the completed primitive contribution with \(2\le a,b\le\ell-2\) to cancel off the canonical-block variety. It does not isolate one residue flag or discard overlaps where other coordinates complete a long block.

## Exact path telescope

There is also a direct residue calculation in the specialized theta current. First take the simple forward first-layer path residues, leaving their centers independent. Put \(r=x/y\). The complete second-layer interaction of the two paths is

\[
\begin{aligned}
\mathscr H_{a,b}(r)
&=\prod_{i=0}^{a}\prod_{j=0}^{b}
\frac{\theta(pt^{i-j}r)\theta(pt^{j-i}/r)}
{\theta(pt^{i-j+1}r)\theta(pt^{j-i+1}/r)}\\
&=\prod_{j=0}^{b}
\frac{\theta(pt^{-j}r)}{\theta(pt^{a+1-j}r)}
\frac{\theta(pt^{j-a}/r)}{\theta(pt^{j+1}/r)}.
\end{aligned}
\tag{15}
\]

The second line is an exact telescope, before the source wall is imposed. It retains both orientations. Write

\[
w=pt^{a+1}r.
\]

The forward \(B\)-contact is \(w=1\). For \(a,b\ge1\), so that \(a,b<\ell\), the first product in (15) has exactly one denominator zero there, namely its \(j=0\) factor. Its numerator contains

\[
\theta(t^{-\ell};q)
=\theta\!\left(\frac q{1-S};q\right)
=O(S),
\tag{16}
\]

coming from \(j=b-1\). All other displayed factors at this isolated contact are generic units. The reversed closing pole of the original cycle has already canceled in the telescope: no separate uncanceled factor \(S^{-1}\) remains. Consequently

\[
\boxed{
\operatorname{Res}_{w=1}\mathscr H_{a,b}(r)\frac{dw}{w}
=O(S),\qquad a,b\ge1.
}
\tag{17}
\]

For \(a=0\) or \(b=0\), the apparently colliding numerator and denominator factors telescope further. The relevant one-sided quotient is

\[
\frac{\theta(wt^{-(\ell+1)};q)}{\theta(w;q)},
\]

so its \(w=1\) residue is regular in \(S\), rather than possessing a source pole. The opposite orientation gives the same conclusion after exchanging the two paths.

Thus an ordered residue flag that contracts the forward paths first, then the mixed contact, has no \(S^{-1}\) coefficient, provided the remaining factors are regular at that isolated flag. In the positive-length case it has the stronger order (17). Every finite Laurent insertion, including either literal original filter and finite marks, is holomorphic at the nonzero orbit coordinates and cannot lower that order. This is an exact meromorphic calculation in the actual specialized integrand, not a pointwise \(u\to p^2\) limit of an old relative period.

## Remaining current lemma

Equations (11), (13), and (15) give the critical mixed-circuit normal form with its physical integer winding. They do not establish that an arbitrary complete transported residue may be evaluated by the ordered flags used in (17). Additional second-layer poles can intersect those paths; overlapping circuits can require confluent residues and derivatives before the telescope is applied.

The companion theorem removes completed currents off the canonical-block variety. What remains is a signed current supported on that variety, including boundary splits (14) and overlapping attachments. To obtain the full rank identity, it is enough to prove the following further statement: in the physical continuation of (2), the complete source-residue sum on every such attached stratum equals its forward-forest contraction, with all backward second-layer residues and their confluences included. The telescope would then remove the mixed correction, leaving the known pure-cycle normalization and the physical residual current.

That signed forest-contraction statement is not proved here. No global relative-cycle identification, arbitrary-rank contact vanishing, or actual growing-family coefficient bound is promoted from the isolated order (17). The separate confluence of the pure source families at the normal wall is also unchanged.

## Current degree and a possible next criterion

At a generic isolated canonical block, its \(\ell-1\) transverse equations form a regular sequence. The ordinary local complex residue can therefore be represented by a Coleff–Herrera factor of bidegree \((0,\ell-1)\), schematically

\[
\mu_{\rm block}
=\bar\partial\frac1{g_1}\wedge\cdots\wedge
\bar\partial\frac1{g_{\ell-1}},
\qquad g_i=Z_i-t^ix.
\tag{18}
\]

This local representation does not yet describe the entire physically transported current before the spectator real cycles are integrated. Capturing \(d\) spectator poles adds a tangential residue factor of bidegree \((0,d)\) and changes the dimension of the remaining real integration cycle. Schematically such a term is

\[
\mu_{\rm block}\wedge
\bar\partial\frac1{w_1}\wedge\cdots\wedge
\bar\partial\frac1{w_d},
\tag{19}
\]

paired with a smaller residual cycle. All these terms can contribute to the same scalar period, but they have not been assembled into a single fixed-bidegree \((0,\ell-1)\) complex residue current before that pairing.

The canonical-block ideal annihilates both (18) and (19). Thus the support theorem does not exclude a tangential residue supported in higher codimension inside the block variety. For example \(\mu_{\rm block}\wedge\bar\partial(1/w)\) has codimension \(\ell\) and antiholomorphic degree \(\ell\); it is consistent with that annihilator and need not vanish by a dimension count.

The dimension principle for pseudomeromorphic currents states that a current of antiholomorphic degree \(p\) supported in codimension greater than \(p\) vanishes; see [Andersson–Wulcan, *Direct images of semi-meromorphic currents*, Proposition 2.4(2)](https://www.numdam.org/article/AIF_2018__68_2_875_0.pdf). To use it here, one would first have to construct the complete physical source-residue current, before spectator real-cycle pairing, as a pseudomeromorphic current of fixed degree \((0,\ell-1)\), with the required extension property across attached strata. Neither its scalar meromorphic dependence nor canonical-ideal annihilation supplies those hypotheses.

Consequently the dimension principle is a conditional next criterion, not a current proof of the missing cancellation. Showing that the captured terms (19) assemble into the fixed-degree object would itself resolve a substantial part of the same physical transport problem. No such assembly or standard extension property is asserted in this batch.
