# Uniform odd sewing span and a cubical compatibility condition

A specified simultaneous fixed-length sewing face has a uniformly conditioned odd tangent span. Extend the intrinsic component core hubs to the sewn surface and add one smooth collar residue source for every Ramond seam. The resulting square source module pairs invertibly with the parent beta zero modes, with bounds independent of valence and of the number of seams. The proof uses actual collar Fourier modes and the beta Dolbeault right inverse, rather than dimension counting or an assumed component-to-parent identification.

There is also an exact dimension-independent estimate for multiaffine averaging over all cut subsets. Bernoulli–Walsh orthogonality bounds all distinct mixed cutoff derivatives together, without a factor counting the subsets. This removes a possible combinatorial norm loss.

These two results do not by themselves construct a global BV-compatible odd slice. Normalizing separately on each subset does not commute with recursive sewing and averaging. A rank-one example below exhibits the exact discrepancy. Retaining coherent raw lifts and normalizing only once is a legitimate possible repair; its remaining requirements are a functorial parameter module and a lower bound for the *averaged* parent pairing matrix. The obstruction is to the separately normalized recipe, not to every possible decorated construction.

## Simultaneous fixed face

Fix a sufficiently small intrinsic cuff length \(L>0\), independently of valence. Consider a stable genus-zero sewing tree with component surfaces \(X_v\), NS seam set \(E_{\rm NS}\), and Ramond seam set \(E_{\rm R}\). This section concerns an elementary face, with no arbitrarily long added cylinder. The hyperbolic core metric on a component agrees with that on the corresponding region of the sewn core. The complete punctured metrics are uniformly comparable there to that common core metric, as established in [the grafted metric comparison](grafted-metric-comparison.md).

Use the closed beta/gamma spin domains already fixed in [the ghost-measure calculation](string-ghost-measure.md). Write

\[
\mathcal E_v=\ker D_{\beta,v},\qquad
\mathcal E=\ker D_{\beta,X},\qquad
D_\beta=\bar\partial_{K^{3/2}}.
\tag{1}
\]

Let \(F_v:\mathcal E_v\to\mathcal H_v\) be the intrinsic normalized component dual, supported away from every external cuff, with \(Q_v^\dagger F_v=I\). The core observability bound gives \(\|F_v\|\leq C\); fixed-order spatial regularity is retained. In the physical extension of these sources to the parent, preserve the invariant Serre pairing. Equivalently, include the bounded Riesz conversion between the component and parent metrics. Extending raw Hilbert coefficients without this conversion would not preserve the pairing used below.

The relevant odd dimensions are

\[
r_X=n_{\rm NS}+\tfrac12n_{\rm R}-2,
\qquad
r_X=\sum_v r_v+|E_{\rm R}|.
\tag{2}
\]

Thus NS sewing has no new odd direction, while each Ramond seam has one. These are the geometric gluing directions of [Witten, section 6.4.5](https://arxiv.org/html/1209.5461#S6.SS4.SSS5).

## A quantitative collar projection

Choose disjoint standard core collars about the sewn cuffs. In a conformal cylindrical coordinate \(w=s+iy\), with \(y\) of period \(L\), the beta coefficient has Fourier orders

\[
q(w)=\sum_r a_re^{-2\pi r w/L}.
\tag{3}
\]

At an NS port the positive orders begin at \(r=1/2\). At a component Ramond port the \(L^2\) domain excludes the constant mode, so its positive orders begin at \(r=1\). On a sewn finite Ramond collar, the constant mode is allowed and is retained separately below.

The conformal normal width of a fixed proper hyperbolic collar is bounded below independently of small \(L\), while the Fourier decay rate is proportional to \(1/L\). Choose fixed nested bands with

\[
0<d_0<d_1<d_2<d_3
\]

in such a collar, and a cutoff equal to zero near the cuff and one on the component hub support. Parseval gives the mode estimate

\[
\|q\|_{[-d_1,-d_0]}
\leq C\exp\!\left[-{2\pi r_{\min}(d_2-d_1)\over L}\right]
\|q\|_{[-d_3,-d_2]}.
\tag{4}
\]

The metric factors and normal derivatives of the cutoff on these fixed proper bands are uniformly bounded. Since all seam collars are disjoint, summing squared estimates gives

\[
\|D_\beta E_\chi q_0\|
\leq\varepsilon_L\|q_0\|,
\qquad
\varepsilon_L\leq Ce^{-c/L},
\quad q_0\in\mathcal E_0:=\bigoplus_v\mathcal E_v.
\tag{5}
\]

Here \(E_\chi\) cuts off component beta fields before the seam and extends them to the parent. The constant in (5) contains no seam-count factor. The cutoff is one on the support of every component hub.

Serre duality with the negative gamma gap gives

\[
D_\beta D_\beta^\dagger\geq\tfrac12,
\qquad
R_\beta=D_\beta^\dagger(D_\beta D_\beta^\dagger)^{-1},
\qquad \|R_\beta\|\leq\sqrt2.
\tag{6}
\]

Consequently the exact parent holomorphic projection gives a gluing map

\[
T=P_\beta E_\chi
=(I-R_\beta D_\beta)E_\chi:\mathcal E_0\to\mathcal E,
\qquad
\|T-E_\chi\|\leq\sqrt2\varepsilon_L.
\tag{7}
\]

Core metric comparison and the retained collar mass give a lower bound for \(E_\chi\). Hence \(T\) is bounded below and above for one sufficiently small fixed \(L\), uniformly over the tree. This is a genuine global holomorphic correction, not an assumption that cutoff beta fields remain holomorphic.

## NS component matching

Let \(F_{\rm prod}\) be the physical extension by zero of the component dual hubs. The invariant Serre pairing gives exactly

\[
E_\chi^\dagger F_{\rm prod}=I_{\mathcal E_0},
\tag{8}
\]

because the cutoff is one on every source support. Equations (7)–(8) imply

\[
B:=T^\dagger F_{\rm prod}=I+O(\varepsilon_L).
\tag{9}
\]

For only NS seams, (2) makes \(T\) onto. Put \(G=T^\dagger T\), with \(cI\leq G\leq CI\), and choose the parent orthonormal inclusion \(Q=T G^{-1/2}\). Then

\[
Q^\dagger F_{\rm prod}=G^{-1/2}B,
\qquad
F_{\rm sew}=F_{\rm prod}B^{-1}G^{1/2}.
\tag{10}
\]

Thus \(F_{\rm sew}\) is a normalized parent dual with a uniformly bounded operator norm, still supported in the original component hubs. Its coordinate conversion is obtained once on the parent surface. No product of condition numbers along tree depth occurs.

## Ramond residue matching

The component block (7) remains bounded below for mixed seams, but has codimension \(k_R=|E_{\rm R}|\). On each full Ramond collar write its constant beta coefficient as \(a_{0,e}\), and use

\[
r_e(q)=\sqrt L\,a_{0,e},\qquad
r(q)=(r_e(q))_{e\in E_{\rm R}}.
\tag{11}
\]

This is a fixed-face normalization, not the long-cylinder normalization. Parseval on the disjoint finite collars gives \(\|r(q)\|\leq C\|q\|\).

A reverse collar construction proves that these are the missing directions. On the side belonging to one component, split (3) into the modes decaying toward the removed puncture, the opposite-going modes, and the Ramond constant. Remove the opposite-going modes and the constant with a cutoff before reattaching the semi-infinite component cusp. Extend the decaying part along that cusp. Denote the resulting nonholomorphic component field by \(q_{\rm pre,v}\).

The opposite-going modes are exponentially small in the transition band relative to the deep band on the other side of the seam. The constant contributes a norm bounded by \(C|r_e(q)|\). Therefore the direct-sum defect is

\[
\|D_\beta q_{\rm pre}\|
\leq\varepsilon_L\|q\|+C\|r(q)\|.
\tag{12}
\]

Apply (6) componentwise and put \(Sq=\bigoplus_vP_{\beta,v}q_{\rm pre,v}\). Reassembly by (7) obeys

\[
\|q-TSq\|
\leq C\varepsilon_L\|q\|+C\|r(q)\|.
\tag{13}
\]

To check (13), the pre-extension agrees with \(q\) outside the seam bands. In the omitted central bands, the two nonconstant halves are exponentially small by the two-sided version of (4), while the constant part is bounded by (11). The component holomorphic corrections cost at most \(\sqrt2\) times (12), and the parent projection is a contraction. These estimates use disjoint bands, so their constants are independent of the number of seams.

The pre-extension equals \(q\) on every component hub support. With

\[
A_0q=F_{\rm prod}^\dagger q,
\]

normalization of each component hub and (12) give

\[
\|Sq-A_0q\|
\leq C\varepsilon_L\|q\|+C\|r(q)\|,
\tag{14}
\]

where component beta coordinates are taken in their orthonormal frames. Combining (13)–(14) and reducing the fixed \(L\) if necessary gives

\[
\boxed{
\|q\|\leq C\bigl(\|A_0q\|+\|r(q)\|\bigr),
\qquad q\in\mathcal E.}
\tag{15}
\]

The reverse inequality follows from bounded source norms and collar Parseval. By (2),

\[
A=(A_0,r):\mathcal E\longrightarrow
\mathcal E_0\oplus\mathbb C^{k_R}
\tag{16}
\]

is a square isomorphism with \(\sigma_{\min}(A)\geq c\) and \(\|A\|\leq C\). This proves the residue block's lower bound instead of assuming a favorable Schur complement.

Each functional (11) has a smooth collar-supported source representative. In a Ramond cylinder frame, take a local supertranslation step whose derivative integrates to one, and multiply it by the fixed normalization \(L^{-1/2}\). The Serre pairing with beta selects \(\sqrt L a_0\); all nonzero Fourier modes integrate to zero. This source has bounded fixed-order spatial norms on the fixed collar. It is the derivative of a *local* step with different limiting values on the two sides, not the Dolbeault derivative of a globally defined compactly supported gamma field. Otherwise its pairing with all parent beta zero modes would vanish.

Let \(K_{\rm sew}\) consist of the component hubs and these \(k_R\) sources. Their supports can be chosen in disjoint component and seam regions. Equations (15)–(16) give

\[
\boxed{
F_{\rm sew}=K_{\rm sew}(Q^\dagger K_{\rm sew})^{-1},
\qquad Q^\dagger F_{\rm sew}=I,
\qquad\|F_{\rm sew}\|\leq C.}
\tag{17}
\]

The determinant conversion costs at most \(C^{r_X}=e^{O(n)}\). The complete Ramond \(G_0\delta(\beta_0)\), Berezinian and zero-mode pairing are still the factors established in [the Ramond sewing kernel](ramond-sewing-kernel.md); the rescaling in (11) does not replace them or introduce an inverse-picture map.

## Exact normalization and a genuine path

On one specified face, the intrinsic parent hub \(F_\chi\) and (17) lie in the same affine space of normalized right inverses. Thus

\[
F_t=(1-t)F_\chi+tF_{\rm sew},\qquad0\leq t\leq1,
\tag{18}
\]

is uniformly normalized, bounded, and has a bounded derivative. For a common source module with analysis map \(A\), write \(T=AQ\), \(b=A\beta\), \(g=AG\), and a normalized coefficient map \(\Lambda\) satisfying \(\Lambda T=I\). The actual odd pullback factor is

\[
\exp\{-\eta^T\Lambda g-(d\eta)^T\Lambda b
-\eta^T(d\Lambda)b\}.
\tag{19}
\]

Its fiber integral contains

\[
\delta^r(\Lambda b)
\prod_{\alpha=1}^r
\bigl[(\Lambda g)_\alpha+((d\Lambda)b)_\alpha\bigr].
\tag{20}
\]

Only the \(r\) physical odd coordinates are integrated, not every redundant source label. For a raw coefficient matrix \(\Xi\), normalization is \(\Lambda=(\Xi T)^{-1}\Xi\). Its delta-function determinant and top-supercurrent determinant cancel exactly. Derivatives of a genuine span change remain in \(d\Lambda\); they are not annihilated by the delta constraint. Equation (19) must be combined with the full finite action, mixed contact term and even \(b\)-insertions, rather than interpreted as the full string measure by itself.

Thus (18) supplies a geometrically transverse interpolation on each simultaneous face. It does not yet make the interpolations agree on every corner.

## Bernoulli control of every cut subset

At a body surface, let \(E\) be a set of disjoint short geodesics in a fixed interval \([L,L+\delta)\), with \(L+\delta<2\operatorname{arsinh}1\). The collar theorem makes these candidate seams disjoint. For each subset \(S\subseteq E\), let \(F_S\) be a normalized frame on the parent obtained by cutting \(S\), using the component intrinsic hubs, and sewing with the required residue sources. The fixed-face theorem supplies a uniform bound \(\|F_S\|\leq C\); using lengths in the fixed short interval changes only constants.

For independent Bernoulli variables with probabilities \(t_e\), set

\[
w_S(t)=\prod_{e\in S}t_e\prod_{e\notin S}(1-t_e),
\qquad
F(t)=\sum_{S\subseteq E}w_S(t)F_S.
\tag{21}
\]

This remains normalized and bounded. Freeze the endpoint data and write \(v_e=t_e(1-t_e)\), \(v_I=\prod_{e\in I}v_e\). Bernoulli–Walsh Parseval gives the exact operator identity

\[
\boxed{
\sum_{I\subseteq E}v_I(\partial_IF)^\dagger\partial_IF
=\mathbb E_t(F_S^\dagger F_S),}
\tag{22}
\]

and the analogous row identity. Indeed the orthonormal centered product indexed by \(I\) has vector-valued Fourier coefficient \(\sqrt{v_I}\,\partial_IF\); applying Parseval to \(F_Su\) for every \(u\) proves (22). In particular,

\[
\sum_e v_e(\partial_eF)^\dagger\partial_eF
\leq\mathbb E(F_S^\dagger F_S)-F^\dagger F\leq C^2I.
\tag{23}
\]

Choose a smooth flat plateau cutoff \(\rho\) with

\[
|\rho'|^2\leq C_\rho\rho(1-\rho),
\qquad
t_e=\rho\!\left({L+\delta-\ell_e\over\delta}\right).
\tag{24}
\]

The usual cutoff constructed from \(e^{-1/s}\) and \(e^{-1/(1-s)}\) has this property: the ratio extends by zero at the endpoints and has a finite interior maximum. Distinct mixed derivatives in the normalized seam variables \(s_e=(L+\delta-\ell_e)/\delta\) then satisfy

\[
\boxed{
\sum_{I\subseteq E}C_\rho^{-|I|}
(\partial_{s_I}F)^\dagger\partial_{s_I}F\leq C^2I,}
\tag{25}
\]

again with the row version. No factor \(2^{|E|}\) appears, even though all cut subsets occur. These are the distinct derivatives relevant to exterior parameters; repeated derivatives of one cutoff require the corresponding ordinary cutoff regularity bounds.

The geometric seam-length map also has a collective bound in the *punctured* WP norm:

\[
\sum_{e\in E}|d\ell_e(\nu)|^2\leq C_L\|\nu\|_{\rm WP,*}^2.
\tag{26}
\]

To obtain it, use the actual inverse-grafting tangent from [the grafted-rigging calculation](string-grafted-rigging.md): \(k=-h g_T-2\operatorname{Re}\phi\), with bounded core \(H^1\) norm of \(h\), bounded holomorphic \(\phi\) norm, and \((\Delta-2)h=0\) away from the external seams. Fixed-collar elliptic and holomorphic trace estimates bound the traces of \(k\) on the disjoint candidate geodesics. The first variation \(d\ell_e=\tfrac12\int_{\gamma_e}k(\dot\gamma_e,\dot\gamma_e)\,ds\) then proves (26). This uses the derived differential of grafting, not pointwise metric comparison alone.

Combining (23)–(26) controls the cutoff-weight contribution to the WP derivative of (21) collectively. If the endpoint frames themselves have a common collective moduli-derivative bound, their averaged derivative satisfies the same bound by Jensen. Such endpoint transport must still include the component odd-coordinate and rigging maps; (22) does not establish those maps by itself.

## Exact corner failure of the normalized recipe

If the sewing operation were affine in one common representative-independent odd-coordinate module, (21) would have exact recursive corner restrictions: at \(t_e=1\), only subsets containing \(e\) survive, their weights split between the two components, and sewing distributes over the sums. At \(t_e=0\), the seam disappears. Flatness in (24) would then make changes in the candidate seam set smooth.

Separately normalized endpoint frames do not automatically provide this affine module. Let

\[
\mathcal N(R)=R(Q^\dagger R)^{-1}.
\tag{27}
\]

Even in rank one, take the component normalized frame \(F(t)=(1,t)^T\), the parent pairing \(Q^\dagger=(1,0)\), and the sewing extension

\[
J=\begin{pmatrix}1&a\\0&1\end{pmatrix},\qquad0<a<1.
\]

Then the actual normalized sewn interpolation and the interpolation of normalized sewn endpoints are respectively

\[
\mathcal N(JF(t))=\begin{pmatrix}1\\t/(1+at)\end{pmatrix},
\qquad
(1-t)\mathcal N(JF(0))+t\mathcal N(JF(1))
=\begin{pmatrix}1\\t/(1+a)\end{pmatrix}.
\tag{28}
\]

All matrices are uniformly conditioned. With the order **actual sewn interpolation minus interpolated normalized endpoints**, the second component differs by

\[
\boxed{{a\,t(1-t)\over(1+a)(1+at)}.}
\tag{29}
\]

It vanishes at the vertices and is nonzero inside the face. This is a difference of constraint spans, not merely a basis change within the same span. The exact delta/supercurrent determinant cancellation therefore does not identify the two pseudoforms.

The geometric origin of this possibility is precise. Two component core-supported representatives can differ by \(D_\gamma v\) with \(v\) nonzero and holomorphic on their external rigged collars. Extending the sources across a seam need not extend this primitive to a parent exact field. The induced parent odd tangent can consequently depend on the component rigging correction. A full relative construction in which these collar primitives vanish, or in which their odd boundary-coordinate data are transported explicitly, would remove this particular ambiguity; ordinary \(Q_v^\dagger F_v=I\) does not.

## What retaining raw lifts can repair

The example does not rule out normalized rational interpolation. For any invertible column matrix \(R\),

\[
\mathcal N(AR)=\mathcal N(A).
\tag{30}
\]

Therefore, if coherent raw sewing lifts \(A_S\) live in one functorial parameter module, one may first form \(A(t)=\sum_Sw_SA_S\) and normalize once. Raw corner factorization then survives changes of component odd bases through the full Berezinian and (19). This is a legitimate possible repair to (28), not a forbidden operation.

Its required analytic condition is

\[
\sigma_{\min}\!\left(Q^\dagger\sum_Sw_SA_S\right)\geq c>0
\tag{31}
\]

uniformly in the seam set. Endpoint transversality (17) alone does not imply (31): raw pairing matrices may have different phases or orientations and cancel in their average. Aligning them independently to the identity returns to (21) and need not preserve raw recursive sewing.

A fixed finest-tree decoration can retain raw component coordinates locally, but it introduces a further compatibility question when the candidate seam set changes. A coarser component's raw coordinate conversion may still depend on the hidden refinement even when that seam's weight is zero. Its disappearance is not guaranteed to be killed by flatness of the weight. One must prove that the full decorated rigging maps identify these descriptions, or give a controlled transition between them. This is the remaining functorial datum; no such datum is inferred from the norm bound on a single face.

## A positive repair of averaged transversality

There is an intrinsic repair of the cancellation in (31). For each raw square endpoint module \(A_{0,S}:\mathcal D_S\to\mathcal H\) supplied by (17), put

\[
K_S=A_{0,S}A_{0,S}^\dagger,\qquad
K(t)=\sum_Sw_S(t)K_S,\qquad
H(t)=Q^\dagger K(t)Q.
\tag{32}
\]

The parameter spaces \(\mathcal D_S\) need not be identified to add these positive operators on the common parent source space. Uniform endpoint transversality gives

\[
0\leq K(t)\leq C^2I,\qquad
H(t)\geq c^2I.
\tag{33}
\]

Define

\[
F_K=KQH^{-1}.
\tag{34}
\]

This is a normalized right inverse with a uniform norm. Moreover, at a vertex, writing \(M=Q^\dagger A_0\),

\[
\mathcal N(A_0A_0^\dagger Q)
=A_0M^\dagger(MM^\dagger)^{-1}
=A_0M^{-1}
=\mathcal N(A_0).
\tag{35}
\]

Thus the positive recipe preserves the physical endpoint span and its exact normalized frame. It removes the averaged pairing cancellation without introducing extra odd integration variables.

The cutoff derivative bounds also survive. Apply (22)–(25) to the bounded self-adjoint endpoint operators \(K_S\). Differentiating (34) at fixed \(Q\) gives

\[
\dot F_K=(I-F_KQ^\dagger)\dot KQH^{-1}.
\tag{36}
\]

The row and column square-function bounds for \(\dot K\), together with (33), yield the corresponding bounds for \(\dot F_K\), and a Hilbert–Schmidt trace bound \(O(r_X)\). The already controlled \(\dot Q\) terms and any verified endpoint derivatives can be added by the ordinary differentiated right-inverse formula. Thus positivity repairs both the average Gram bound and its first collective derivative, rather than merely regularizing individual endpoints.

The remaining question is now a concrete cotangent restriction identity. Write \(J\) for the physical extension from component source spaces to the parent, suppressing the separately retained Ramond gluing block. At a sewing face, the positive operator family can sew linearly as \(K_{\rm parent}=JK_{\rm child}J^\dagger\). The physical component odd frame is nevertheless

\[
F_{\rm child}=K_{\rm child}Q_{\rm child}
(Q_{\rm child}^\dagger K_{\rm child}Q_{\rm child})^{-1}.
\tag{37}
\]

Its rank is the component odd dimension; \(K_{\rm child}\) may have larger range after averaging. The parent positive source \(JK_{\rm child}J^\dagger Q_{\rm parent}\) need not lie in \(\operatorname{Ran}(JF_{\rm child})\). Its component-exact residual is

\[
\boxed{
\mathcal R=
(I-F_{\rm child}Q_{\rm child}^\dagger)
K_{\rm child}(I-Q_{\rm child}Q_{\rm child}^\dagger)
J^\dagger Q_{\rm parent}.}
\tag{38}
\]

The insertion of \(I-Q_{\rm child}Q_{\rm child}^\dagger\) is exact because
\((I-F_{\rm child}Q_{\rm child}^\dagger)K_{\rm child}Q_{\rm child}=0\).
If the cotangent restriction \(J^\dagger Q_{\rm parent}\) took values in \(\operatorname{Ran}Q_{\rm child}\), (38) would vanish. Then the positive parent frame and the physical sewn component frame would differ only by an invertible odd basis change, which the complete measure handles. On a finite sewing collar the restriction contains opposite-going Fourier modes and, in a Ramond channel, the separately matched residue. The fixed-face parametrix controls those terms but does not make the nonconstant defect identically zero.

A positive rank-one example shows that this residual is not a formal possibility only. Take \(Q_{\rm child}=Q_{\rm parent}=e_0\), \(f_0=(1,0)^T\), \(f_1=(1,1)^T\),

\[
K(t)=(1-t)f_0f_0^\dagger+tf_1f_1^\dagger
=\begin{pmatrix}1&t\\t&t\end{pmatrix},
\qquad
J=\begin{pmatrix}1&a\\0&1\end{pmatrix}.
\tag{39}
\]

Then \(F_{\rm child}=(1,t)^T\), while the normalized positive parent source and the physically sewn normalized child have second components

\[
{t(1+a)\over1+(2a+a^2)t},\qquad
{t\over1+at},
\tag{40}
\]

respectively. With the order **positive parent minus sewn child**, the difference is

\[
{a\,t(1-t)\over[1+(2a+a^2)t](1+at)}\ne0
\qquad(0<t<1).
\tag{41}
\]

All Gram matrices remain uniformly positive, and the endpoints agree. The extra range of \(K(t)\) is its variance direction: \(K-F_{\rm child}F_{\rm child}^\dagger=\operatorname{diag}(0,t(1-t))\). Integrating an extra odd variable along this direction would change the odd dimension and is not a repair of the physical sewing measure.

The positive construction therefore removes the average Gram condition (31), but leaves the explicit relative cotangent defect (38). A successful coherent construction can address that defect by transporting the full odd boundary rigging, by a bounded relative projection, or by a controlled BV correction. The norm and measure cancellation already proved do not themselves set it to zero.

The results proved here are the simultaneous NS/R span estimate (17), the collective cubical derivative identities (22)–(26), and the positive average construction (32)–(36). They supply uniformly controlled physical endpoints and a globally meaningful average with no subset-count loss. Equations (38)–(41) isolate the remaining corner restriction problem after positivity, rather than attributing it to an arbitrary ill-conditioned Gram matrix. The full finite density, its scalar normalization, and the relative odd-rigging transport remain separate inputs. No complete BV cycle or planar-current holomorphy verdict follows yet.
