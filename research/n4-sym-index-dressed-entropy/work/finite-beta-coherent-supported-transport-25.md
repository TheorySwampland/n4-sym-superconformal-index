# Coherent supported transport of the physical coefficient class

Date: 2026-10-23. Batch 25. The complete physical class admits a coherent nullhomotopy away from the entire finite-target Bethe fiber after transport to the theta coefficient complex. In particular, the same-contact-component higher-overlap gap in [the batch-24 bridge](finite-beta-supported-coefficient-bridge-24.md) is closed qualitatively.

The new input is [all-degree canonical regularity](finite-beta-contact-complementary-minor-25.md). Its bound retains the canonical differential on the resolution and the forced collision zeros of each partial evaluation determinant. It applies to arbitrary selected original equation indices. Thus an ordinary smooth Koszul contraction, and every higher product used to compare contractions, can now be transported through mixed contact and collision. An adapted one-index contraction is unnecessary for this canonical construction.

The result supplies the supported class assumed by the batch-24 proper-trace theorem. After canonical trace, its restriction to an ordinary full-rank pencil thickening has a scalar representative through order \(2N-5\). This is an existence theorem at each finite rank. It gives neither a norm for that representative nor a selected nearby physical group. The new deductions await independent review.

## Actual complex and regularity input

Keep the original rank \(N\), the original torus, the balanced flavor, and the center and Weyl convention of [the theta coefficient source](finite-beta-theta-coefficient-source-class.md). The flavor can be the physical flavor or the actual auxiliary crossing of the exact pencil theorem, provided the short-period exclusion and local contact order table used by the source construction hold. No source at a different flavor is substituted.

Write

$$
\mathcal B=\mathbb P H^0(E,M),\qquad d=N-1,
\qquad \mathcal E=\det\mathcal C_*\otimes K(\sigma_*),
$$
$$
\mathcal P_{\mathcal B}=K_{\mathcal B}\otimes\mathcal E,
\qquad \mathcal S=K_{\mathcal B}\otimes\det\mathcal C_*
\simeq\mathcal O(4N-3).
\tag{1}
$$

Use a smooth common resolution \(Y\) of the ordered root model, its Bethe target graph, and its map \(p:Y\to\mathcal B\). Keeping ordered roots until the proper trace avoids selecting a labeled root downstairs at a collision. The inherited finite-cover normalization is applied exactly once in that trace. One can equivalently perform the finite canonical trace to a coefficient resolution first.

Let \(Y_U\) be the inverse image of a sufficiently small finite nonzero target polydisk about \(\mathbf1\). On the ordered model put

$$
f_i=1-A_i,\quad 1\le i\le d,
\qquad Z=\{f_1=\cdots=f_d=0\}\subset Y_U.
\tag{2}
$$

The entire target fiber \(Z\) is compact. The coefficient complex on the resolution is

$$
\mathcal A_Y=K_Y\otimes p^*\mathcal E.
\tag{3}
$$

The natural map \(p^*K_{\mathcal B}\to K_Y\) is retained. Replacing (3) by a coefficient-valued complex before taking the canonical differential would discard the gain used below.

For a local physical holomorphic source \(\Omega\), denote its actual complementary target and coefficient transport by \(\mathsf C\). The all-degree theorem proves

$$
\boxed{\mathsf C(\Omega e_I)
\text{ extends as a holomorphic canonical coefficient on }Y_U
\quad\text{for every }I\subset\{1,\ldots,d\}.}
\tag{4}
$$

The statement includes simultaneous root collision and chiral contact. To recall its precise new estimate, let \(J\) be the rows selected in a mixed evaluation determinant, let \(b_i\) be the contact order of \(B_i\), let \(E_0\) and \(E_0(J)\) be the full and selected same-level collision orders, and let \(M_\nu\) be the maximum-spanning-tree weight of the valuation hierarchy. Every Cramer summand has order at least

$$
-E_2+\sum_{i\notin J}b_i+E_0(J)+E_0+M_\nu-1.
\tag{5}
$$

Finite-target vertex balance and the integer hierarchy inequality make (5) nonnegative. This covers multiple selected indices in one contact component; it is strictly stronger for the present purpose than the coefficient-only estimate \(2E_2-\sum_{i\in I}b_i-\max_jb_j\).

The complete physical cocycle is locally a finite sum of \(\Omega e_I\) multiplied by smooth Dolbeault coefficients. Equation (4) therefore makes its transport smooth. More generally it makes the transport smooth after multiplication by any smooth expression in the physical Koszul generators on \(Y_U\). Smooth means smooth on this resolution; no descent of an arbitrary antiholomorphic root function to the singular coefficient quotient is asserted. That descent is instead supplied by the subsequent canonical current trace.

On the dense ordinary locus the transport is a chain map. Both sides of its chain identity extend smoothly by (4), so

$$
D_{\sigma}\mathsf C(\gamma)=\mathsf C(D_f\gamma)
\tag{6}
$$

for every source-multiple smooth expression used below. The off-shell target matrix, its mark cofactor, and the logarithmic source unit remain exactly those of the original source construction.

## Explicit contraction on the complement

Let \(\alpha\) be the globally descended physical cocycle of [Koszul source descent](finite-beta-koszul-source-descent.md), with its inherited center convention. It is a finite sum of local physical source forms times smooth coefficients, and \(D_f\alpha=0\). Work on \(Y_U\setminus Z\), where

$$
u=\frac{\sum_{i=1}^{d}\overline{f_i}e_i}
{\sum_{i=1}^{d}|f_i|^2},
\qquad \delta_f u=1.
\tag{7}
$$

The original ordered target frame is fixed here. An arbitrary smooth Hermitian metric gives the same construction in any other globally specified physical target frame. Put

$$
\eta=\bar\partial u,\qquad
B=(1+\eta)^{-1}=\sum_{j=0}^{d}(-\eta)^j,
\qquad H=uB.
\tag{8}
$$

The inverse is a finite exterior sum. With the total grading convention \(D_f=\bar\partial+(-1)^q\delta_f\), one has

$$
D_fu=1+\eta,\qquad D_f\eta=0,
\qquad \boxed{D_fH=1.}
\tag{9}
$$

Indeed \(D_f^2u=0\) gives the second identity, and the third follows by differentiating \(uB\). Hence the complete cocycle has the explicit global primitive

$$
h_f=H\alpha,\qquad D_fh_f=\alpha
\quad\text{on }Y_U\setminus Z.
\tag{10}
$$

All coefficients of (7)--(10) are smooth on the complement, including along contact divisors outside \(Z\). The denominator in (7) is positive there. Its derivatives need not be bounded as the fiber is approached; no such bound is used for this qualitative construction.

Now set

$$
\beta=\mathsf C\alpha,\qquad h=\mathsf C h_f.
\tag{11}
$$

Every term in \(h_f\) has exterior degree at most \(d\) and is a smooth multiple of one of the source terms in (4). Thus \(h\) is regular on the entire resolved complement, including its mixed contact locus. Equations (6) and (10) prove

$$
\boxed{D_\sigma h=\beta\quad\text{on }Y_U\setminus Z.}
\tag{12}
$$

This is a global nullhomotopy of the entire transported class. It does not infer global exactness from the local one-index primitives.

## Higher overlap and period compatibility

There is also an explicit answer to the higher-overlap issue when chartwise contractions are preferred. If \(H_0,\ldots,H_p\) are degree-\(-1\) expressions obtained as in (8), all satisfying \(D_fH_i=1\) in a common physical frame, the graded Leibniz rule gives

$$
D_f(H_0\cdots H_p\alpha)
=\sum_{j=0}^{p}(-1)^j
H_0\cdots\widehat H_j\cdots H_p\alpha.
\tag{13}
$$

For \(p=1\), this is the filler for the difference of two primitives. For higher \(p\), it is exactly the alternating overlap compatibility. The exterior rank makes the construction finite. Equation (4) transports every term in (13), including those with two or more original equation indices from the same contact component. The latter were the uncontrolled terms in batch 24.

The physical period descent already supplies one global \(\alpha\) on the ordered resolution. If local period gauges are changed instead, the finite interpolation formula in [full class transport](finite-beta-packet-full-class-transport.md) supplies their homotopies. Every coefficient in those formulas is again a physical source multiplied by a smooth exterior expression. Therefore (4) also transports the gauge homotopies, their products with (8), and their higher simplex comparisons. No restriction to one gauge direction per contact component is required after passing to the canonical complex (3).

For the finite root quotient, perform the inherited canonical trace on the complete pair \((\beta,h)\). The trace commutes with the total differential, so it preserves (12) and (13). If a finite equivariant intermediate cover is used, averaging these complete expressions over its deck group is an equivalent way to obtain invariant data. This operation does not insert a new stabilizer factorial or change the original center normalization.

## Supported class and proper trace

The cocycle together with its explicit nullhomotopy defines

$$
\boxed{
[\beta,h]\in\mathbb H_Z^0(Y_U,\mathcal A_Y|_{Y_U}).}
\tag{14}
$$

This is the mapping-cone description of cohomology with support: a cocycle on the space and a compatible primitive on the complement. The corresponding support triangle is [Stacks Project, Section 20.21](https://stacks.math.columbia.edu/tag/0A39). In particular, (14) contains the support datum, rather than only a class whose local coefficients happen to be regular.

Choose \(\chi\) equal to one on a neighborhood of the entire compact \(Z\), with compact support in \(Y_U\). Because \(1-\chi\) vanishes near \(Z\), the product \((1-\chi)h\) extends smoothly by zero across \(Z\). The representative

$$
\beta_c=\beta-D_\sigma((1-\chi)h)
\tag{15}
$$

vanishes outside the support of \(\chi\), by (12), and extends by zero across the boundary of \(Y_U\). It is a compactly supported realization of the extension of (14) to \(Y\). Its literal smooth support is a chosen neighborhood of \(Z\); the exact support datum remains the pair in (14).

Two choices of cutoff give cohomologous representatives, with their explicit difference the differential of \((\chi'-\chi)h\). Two choices of contraction are compared by (13), so the supported lift obtained from the original physical localization is independent of these auxiliary choices. Period choices are compared by the transported period homotopies above. The construction retains the original physical class; it does not replace it by an arbitrary section on the marked zero scheme.

The perfect projection formula and canonical trace give

$$
Rp_*\bigl(K_Y\otimes p^*\mathcal E\bigr)
\longrightarrow K_{\mathcal B}\otimes\mathcal E.
\tag{16}
$$

Here \(\mathcal E\) is a bounded locally free complex, so the perfect hypothesis is immediate; the projection formula is [Stacks Project, Lemma 21.50.1](https://stacks.math.columbia.edu/tag/0943). Equivalently, push forward every Dolbeault component of (15) as a current, with the inherited finite-cover and center normalization. Properness and compact support make the pushforward defined, and its differential is the coefficient target differential by the projection formula.

Consequently the actual physical class determines

$$
\boxed{\beta_{\mathcal B}\in
\mathbb H^0(\mathcal B,\mathcal P_{\mathcal B})}
\tag{17}
$$

with coherent physical support. Its class is zero away from the transported physical fiber, including on the part of an extraneous marked component disjoint from that fiber. Equation (17) supplies the previously conditional input to the supported trace theorem of batch 24.

## Ordinary pencil restriction and remaining quantitative problem

Let \(\mathscr L\subset\mathcal B\) be the actual full-rank theta pencil at its own auxiliary flavor, and let

$$
\mathscr L_r=(\mathscr L,\mathcal O_{\mathcal B}/\mathcal I^{r+1}).
\tag{18}
$$

Trace first, and then take the ordinary derived restriction of (17). The coefficient complex is locally free term by term, so this restriction is its ordinary tensor product with \(\mathcal O_{\mathscr L_r}\). The already established vanishing theorem in [the physical pencil interface](finite-beta-pencil-physical-source-interface-23.md) now gives, without a remaining supported-class hypothesis,

$$
\boxed{
0\le r\le2N-5
\quad\Longrightarrow\quad
Li_r^*\beta_{\mathcal B}
\text{ has a representative in }
H^0(\mathscr L_r,\mathcal S|_{\mathscr L_r}).}
\tag{19}
$$

This assertion does not identify the ordinary coefficient thickening with a thickening on the resolution. It also does not separate a pencil from another physical component meeting it: the full physical support is retained before restriction.

The new result removes a qualitative obstruction. Three quantitative issues remain substantive.

* The canonical gains in (5) prove nonnegative valuation, without a uniform metric bound for the resulting coefficients or the finite canonical trace. The reduced-pencil norm \(\exp[CN(H+\log N)]\) does not yet control those normal coefficients.
* The contraction (7) divides by the actual target norm off \(Z\). Constructing a uniformly controlled complete nearby group still requires a target collar and source bounds on it. Compactness of the whole fiber is not a quantitative collar around the selected pencil or its coupled Darboux completion.
* The actual nearby normal multiplicity and required ordinary jet order remain unknown globally. The local \((xy)^2\) model and its parameter-dependent division settle one inversion chart. They do not prove that the complete proper nearby physical trace factors through the range \(r\le2N-5\) of (19).

Thus the next trace estimate can start from an actual coherent supported coefficient class. It still has to control the full nearby group, its source norm, and its normal functional. Neither the finite benchmark nor the universal coefficient-window entropy equality follows from (19).
