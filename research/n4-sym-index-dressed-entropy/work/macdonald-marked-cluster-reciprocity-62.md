# Marked cluster reciprocity

Date: 2026-10-27. Batch 62, from 8d73475. The complete inherited boundary has an exact signed ordered-cluster formula for every finite Laurent insertion. The finite charged flag jet from batch 61 is the correct insertion in that formula. The missing affine-flow step is bypassed by a universal constant-term identity: independent root denominators reduce to forests, and a leaf cancellation proves the binary cut identity on each forest.

The entry was reread in full and the style-markdown skill is used. The proof retains the full signed numerator before estimation. The companion [mixed-map and affine-flow note](macdonald-affine-flow-cut-reciprocity-62.md) records the chamber and specialization lemma; [the charged-jet convolution note](macdonald-charged-jet-convolution-62.md) gives the coassociativity and normalization. No old calculation, independent review, report edit, or commit was used.

## Universal cut functional

Let \(V\) be a nonempty finite labelled vertex set. Give each directed edge \(e=(i,j)\), \(i\ne j\), an independent parameter \(a_e\). Parallel edges are permitted. Consider

\[
H(U;a)=\frac{P(U;a)}
{\prod_{e=(i,j)}(1-a_eU_i/U_j)},
\tag{1}
\]

where \(P\) is finite Laurent in the vertex variables, with coefficients rational in the parameters and any additional scalar variables. A diagonal denominator is scalar and can be absorbed into those coefficients.

For a root-rational function supported on a vertex subset \(S\), let \(\mathsf C_S^+\) be its unit-torus constant term with all of its original internal parameters satisfying \(|a_e|<1\). Let \(\mathsf C_S^-\) be the unit-torus constant term in the chamber where all of those parameters satisfy \(|a_e|>1\). Each symbol thereafter denotes the corresponding rational continuation. The numerator is unchanged between these operations.

For an ordered binary cut \(A\sqcup B=V\), define

\[
\mathsf M_{A,B}(H)
=\mathsf C_A^+\mathsf C_B^-\,
\operatorname{CT}_{t=0}H(tU_A,U_B).
\tag{2}
\]

The scale coefficient is taken first, by Taylor-Laurent expansion at \(t=0\). Every cross denominator has scale exponent \(1\) or \(-1\). In the latter case, extract its monomial prefactor and expand the remaining denominator in positive powers of \(t\). Since the numerator has finite scale support, only finitely many Taylor coefficients can contribute. The result is a finite Laurent numerator over denominators internal to \(A\) and \(B\).

Consequently (2) is a finite sum of products of inward periods on \(A\) and outward periods on \(B\). With independent edge parameters, their mixed analytic chamber exists. In particular, every \(\mathsf M_{A,B}\) is linear over the rational parameter field. A rational scalar from a partial-fraction identity is pulled outside the operation before continuation; it need not be assigned a simultaneous small-parameter series expansion.

The empty-cut conventions give

\[
\mathsf M_{V,\varnothing}(H)=\mathsf C_V^+H,
\qquad
\mathsf M_{\varnothing,V}(H)=\mathsf C_V^-H.
\tag{3}
\]

For the first equality, the scale coefficient projects to total central charge zero, which the final vertex constant term already enforces.

The universal identity is

\[
\boxed{\qquad
\sum_{A\sqcup B=V}(-1)^{|B|}\mathsf M_{A,B}(H)=0,
\qquad V\ne\varnothing .
\qquad}
\tag{4}
\]

Neither symmetry of \(P\) nor any special Macdonald numerator is required.

## Reduction of a cycle

Suppose the denominator multigraph contains an undirected cycle. Orient its edges around that cycle. An oppositely oriented denominator can be rewritten using

\[
1-a_eU_j/U_i
=-a_eU_j/U_i\,
\bigl(1-a_e^{-1}U_i/U_j\bigr).
\tag{5}
\]

The extra factor changes only the finite Laurent numerator and a scalar coefficient. Let \(z_1,\ldots,z_r\) be the resulting monomials around the oriented cycle. Their product contains no vertex variables. The telescoping identity

\[
\boxed{
\frac1{\prod_{i=1}^r(1-z_i)}
=\frac1{1-\prod_{i=1}^rz_i}
\sum_{j=1}^r
\frac{z_1\cdots z_{j-1}}
{\prod_{i\ne j}(1-z_i)}
}
\tag{6}
\]

therefore removes one denominator from each summand. The scalar \(1-\prod_i z_i\) is nonzero over the field of independent edge parameters. Repeating (6) terminates at a finite sum whose denominator graphs are forests. The argument also removes cycles consisting of two parallel edges.

Every mixed functional (2) respects this rational identity by parameter-field linearity. It is therefore enough to prove (4) for a forest denominator and one Laurent monomial in its numerator.

Independent parameters are essential at this step. After identifying many edge weights, a cycle product can become identically one; applying (6) directly at that specialization would be invalid. The specialization is performed only after the complete rational identity has been proved.

## Cancellation on a forest

For a connected forest component, a monomial with nonzero total charge has zero contribution to every cut functional. Otherwise choose one root vertex and use its variable together with the independent edge ratios as coordinates. This is a unimodular monomial change of variables. The monomial becomes a product of powers of the edge ratios, and the root-variable constant term is one.

For one edge ratio \(r\), write its resulting one-variable rational factor as \(q_e(r)\). Let

\[
A_e=\operatorname{CT}^{+}_r q_e,\qquad
B_e=\operatorname{CT}^{-}_r q_e,\qquad
T_{e,0}=\operatorname{CT}_{r=0}q_e,\qquad
T_{e,\infty}=\operatorname{CT}_{r=\infty}q_e .
\tag{7}
\]

The inward and outward prescriptions include complementary nonzero finite poles. The residue theorem, including the poles at zero and infinity, gives

\[
\boxed{A_e+B_e=T_{e,0}+T_{e,\infty}.}
\tag{8}
\]

This is also the one-variable reciprocity identity in [Xin, Theorem 3.5](https://arxiv.org/pdf/math/0504425). It applies to a finite Laurent numerator; no vanishing at either endpoint is assumed.

Color each vertex by its membership in \(A\) or \(B\). In the forest edge coordinates, the mixed functional factors into edge values. For an edge oriented from its row vertex to its column vertex, the matrix of these values is

\[
M_e=
\begin{pmatrix}
A_e&T_{e,0}\\
T_{e,\infty}&B_e
\end{pmatrix},
\tag{9}
\]

with colors \(A,B\) in that order. The two cross entries come directly from the scale expansion in (2). Although that expansion uses one scale for the entire cut, the subsequent constant terms in independent edge variables force the contributing edge exponents separately. Thus it yields exactly the product of the appropriate endpoint entries in (9).

Give an \(A\)-colored vertex weight \(1\) and a \(B\)-colored vertex weight \(-1\). If a leaf is the row vertex of its edge, summing its color gives

\[
A_e-T_{e,\infty}=T_{e,0}-B_e,
\tag{10}
\]

independent of its parent's color. If it is the column vertex, the corresponding equality is

\[
A_e-T_{e,0}=T_{e,\infty}-B_e.
\tag{11}
\]

Remove the leaf and multiply by that common scalar. Continue until only one vertex remains; its color sum is \(1-1=0\). An isolated vertex gives the same cancellation immediately. This proves (4) for each forest term, and (6) proves it for every root-rational function (1).

## Specialization to the complete kernel

Use

\[
\begin{aligned}
\mathcal I_N[F](x,y)
&=\frac1{N!}\operatorname{CT}_{\mathrm{in}}
F(U)\frac{\Delta_N(U)D_{y/x}(U)}{D_x(U)D_y(U)},\\
b(x,y)&=\frac{x-y}{(1-x)(1-y)},\\
g(r;x,y)
&=x^2\frac{(1-r)(1-r^{-1})(1-(y/x)r)(1-(y/x)r^{-1})}
{(1-xr)(1-xr^{-1})(1-yr)(1-yr^{-1})}.
\end{aligned}
\tag{12}
\]

Here \(g=x^2k=\Psi\) in [the batch-61 convention](macdonald-completed-cluster-reciprocity-61.md#charged-boundary-jet), and

\[
g(0;x,y)=1,\qquad
g(r;x^{-1},y^{-1})=g(r;x,y),\qquad
b(x^{-1},y^{-1})=-b(x,y).
\tag{13}
\]

Apply (4) to \(F(U)\prod_{i<j}g(U_i/U_j;x,y)\), first replacing its directed-root denominator parameters by independent variables. Use precisely the original directed presentation in (12): every independent parameter specializes to \(x\) or \(y\), and the inward chamber has both small. Insert these independent parameters before any orientation reversal that rewrites a factor using \(x^{-1}\) or \(y^{-1}\). Its numerator remains finite Laurent, with \(x,y\) in the coefficient field. After proving the identity, set the denominator parameters to their physical values.

This specialization is taken in the complete sum, never in the individual forest partial fractions. Each unreduced cut functional has a finite cross Taylor jet followed by an inward block period and an outward block period. Each block period has its own regular generic rational specialization. No common small-\(x,y\) chamber for both blocks is required: their rational continuations are multiplied after the endpoint factorization. Thus apparent singularities in the auxiliary forest decomposition cancel before specialization.

For a labelled block \(S\), define the unnormalized functionals

\[
\mu_S[F]
=b^{|S|}\operatorname{CT}_{\mathrm{in},S}
F(U_S)\prod_{i<j\in S}g(U_i/U_j),
\tag{14}
\]

and let \(\mu_S^\vee\) be the same continued functional evaluated at \((x^{-1},y^{-1})\), with \(F\) held fixed. Equation (13) gives

\[
\mu_S^\vee[F]
=(-1)^{|S|}b^{|S|}
\operatorname{CT}_{\mathrm{out},S}
F(U_S)\prod_{i<j\in S}g(U_i/U_j).
\tag{15}
\]

The outward period in (15) is the actual reciprocal rational continuation. It is not a new choice of unit-torus period at the original parameters.

For a binary cut, put

\[
\Delta_{A,B}F
=\operatorname{CT}_{t=0}
\left[
F(tU_A,U_B)
\prod_{\substack{i\in A\\j\in B}}
g(tU_i/U_j;x,y)
\right].
\tag{16}
\]

Multiplying (4) by \(b^N\) now proves the exact binary inverse identity

\[
\boxed{
\sum_{A\sqcup B=[N]}
(\mu_A\otimes\mu_B^\vee)\Delta_{A,B}F=0,
\qquad N>0.
}
\tag{17}
\]

The empty-block functional is the identity. The two empty-cut terms in (17) are \(\mu_N[F]+\mu_N^\vee[F]\).

## Exact ordered-cluster boundary

For an ordered labelled set partition \(\pi=(B_1,\ldots,B_k)\), write \(n_a=|B_a|\). Introduce \(t_1,\ldots,t_{k-1}\), set \(c_a=t_a\cdots t_{k-1}\), \(c_k=1\), and define

\[
\operatorname{Jet}_{\pi}F
=\operatorname{CT}_{t_1,\ldots,t_{k-1}}
\left[
F(c_av_i:i\in B_a)
\prod_{a<b}\prod_{\substack{i\in B_a\\j\in B_b}}
g\!\left(\frac{c_a}{c_b}\frac{v_i}{v_j};x,y\right)
\right],
\tag{18}
\]

expanding every cross factor at zero. This is exactly the finite flag operator of batch 61.

Iterating the binary cut is coassociative: every ordered pair of distinct blocks contributes its cross factor once, and a unimodular change of scale variables gives (18) for either parenthesization. Finiteness of the charged jet makes these coefficient extractions legitimate. The full argument is given in [the charged-jet convolution note](macdonald-charged-jet-convolution-62.md).

Solving (17) for \(\mu_N^\vee\) and iterating strictly smaller nonempty blocks yields

\[
\mu_N^\vee[F]
=\sum_{\pi=(B_1,\ldots,B_k)}
(-1)^k
(\mu_{B_1}\otimes\cdots\otimes\mu_{B_k})
\operatorname{Jet}_{\pi}F,
\tag{19}
\]

where the sum includes the one-block partition. This is a finite recursion in the rank.

Let

\[
\mathcal C_S[F]
=\operatorname{CT}_{\mathrm{in},S}F\,K_{|S|},
\qquad
\mathcal C_S=|S|!\,\mathcal I_{|S|},
\qquad
\mu_S=x^{|S|^2}\mathcal C_S .
\tag{20}
\]

Since \(\mu_N^\vee=x^{-N^2}N!\mathcal I_N^\vee\), equations (19)--(20) prove

\[
\boxed{
\begin{aligned}
\mathcal B_N[F](x,y)
&:=\mathcal I_N[F](x,y)
+x^{-2N^2}\mathcal I_N[F](x^{-1},y^{-1})\\
&=\frac1{N!}
\sum_{\substack{\pi=(B_1,\ldots,B_k)\\k\ge2}}
(-1)^k x^{-2\sum_{a<b}n_an_b}
\bigl(\mathcal C_{B_1}\otimes\cdots\otimes\mathcal C_{B_k}\bigr)
\operatorname{Jet}_{\pi}F .
\end{aligned}}
\tag{21}
\]

All block periods on the right are original inward periods followed by their inherited rational continuation. Every block has rank strictly smaller than \(N\). The insertion on the left is held fixed in the reciprocal term.

For \(F=1\), every flag jet is one, and grouping labelled partitions by their ordered block sizes recovers the vacuum composition formula of batch 61. For charged \(F\), the full finite jet is essential; projecting only the initial cluster degrees would discard the rank-two boundary term already exhibited there.

## Finite budget and physical scope

For a total-charge-zero monomial \(U^\lambda\), put \(B=\frac12\sum_i|\lambda_i|\). If \(q_{ij}\ge0\) are the selected cross Taylor degrees for a flag, its \(j\)-th scale equation is

\[
\sum_{\substack{a\le j<b\\i\in B_a,\ l\in B_b}}q_{il}
=-\sum_{a\le j}\sum_{i\in B_a}\lambda_i .
\tag{22}
\]

The right side must be nonnegative and is at most \(B\). Summing these equations gives

\[
\sum_{\text{cross }(i,l)}q_{il}
\le \sum_{j=1}^{k-1}
\left(-\sum_{a\le j}\sum_{i\in B_a}\lambda_i\right)
\le(k-1)B.
\tag{23}
\]

Thus (21) is finite for every insertion coefficient. Each Taylor coefficient of \(g\) is Laurent polynomial in \(x,y\); after \(y=x/p\), a degree-\(q\) coefficient has nome bandwidth at most \(q\) and no intrinsic pole at \(x=-1\). If the insertion coefficients are normal-holomorphic, a partition term has antipodal pole order at most

\[
\sum_{a=1}^k\left\lfloor\frac{n_a}{2}\right\rfloor .
\tag{24}
\]

This retains the possible top-order \(2+2\) boundary contribution at rank four.

Every fixed coefficient of the complete relative physical source is a finite Laurent insertion, so (17)--(21) apply coefficientwise to the full source. The original polynomial filter remains inside \(F\) at its original degree. The physical scalar \((-p)^{N^2}\) and the single original special-unitary factor \(\mathcal A^{-1}\) multiply the complete identity; the block periods are not separately replaced by lower-rank special-unitary indices.

Equation (21) proves the marked ordered-cluster formula that was left open in batch 61. It does not by itself bound the total coefficient norm of all flag jets and block periods in the prescribed quadratic source and nome windows. The estimate (23) can grow with the number of blocks, and the complete signed assembly must still be controlled before an entropy conclusion is drawn.

## Bounded diagnostic

Before the proof, one exact rank-three diagnostic used \(x=1/3\), \(y=1/5\) and charges \((1,-1,0)\), \((1,1,-2)\), \((2,-2,0)\), and \((2,1,-3)\). The three-edge Fourier convolution reduces to a sum over one integer flow; splitting at \(0,\lambda_1,-\lambda_2\) leaves two geometric tails. The flag side is finite by (23). All four rational differences were exactly zero. This single-CPU calculation took about \(0.2\) seconds and was not a scan; the proof above does not depend on it. The [preserved diagnostic script](macdonald-marked-cluster-rank-three-diagnostic-62.py) and [recorded result](macdonald-marked-cluster-rank-three-diagnostic-62.json) retain that calculation without a rerun.
