# A bounded relative correction of odd sewing

The relative cotangent defect in [the odd sewing-span calculation, Eq. (38)](string-odd-sewing-span.md#a-positive-repair-of-averaged-transversality) can be removed exactly for the current child frame, without changing its physical sewn span. The correcting map transports the primitive's collar germ. It is bounded uniformly over simultaneous fixed-length seams and composes strictly when intermediate frames are the corresponding physically sewn frames, including the Ramond gluing columns.

This is an actual correction of the defective source extension, rather than an assumption that the defect vanishes. The corrected operation is frame dependent. It must be applied after choosing the child frame; it need not distribute over averages of corrections built from different child frames. The result therefore supplies an associative nonlinear sewing operation on positive source decorations, while the global interpolation into the interior of every elementary vertex remains a separate compatibility problem.

## The absolute and relative primitive

Let \(D=D_\gamma\) be the closed negative-weight gamma Dolbeault operator, \(Q\) the orthonormal beta cokernel inclusion, and \(G\) its reduced inverse. The previously fixed convention gives

\[
GD=I,\qquad DG=I-QQ^\dagger,\qquad GQ=0,
\qquad \|G\|\leq\sqrt2.
\tag{1}
\]

Use a core-supported normalized dual \(F\), with \(Q^\dagger F=I\), and define the constrained homotopy

\[
G_F=G(I-FQ^\dagger).
\tag{2}
\]

Its exact identities are

\[
\boxed{
G_FD=I,\qquad DG_F=I-FQ^\dagger,\qquad G_FF=0.}
\tag{3}
\]

The negative-weight gap and local elliptic estimate bound \(G_F:L^2\to H^1\) by a constant depending on the established bound for \(F\), with no valence factor.

Let \(U\) be the external coordinate regions together with reserved collar buffers. If an absolute-exact source \(a\) is supported outside \(U\), its unique primitive \(v=Ga\) is holomorphic on \(U\). Its collar trace

\[
b=\tau_Uv
\tag{4}
\]

is precisely the obstruction to taking that primitive to vanish on the sewing collars. The negative-weight kernel is zero, so there is no global holomorphic primitive available to adjust this trace freely.

The direct-sum trace space \(\mathcal B\) consists of the allowed holomorphic gamma Hardy modes on the boundary circles, with their \(H^{1/2}\) norm. NS and R monodromy are retained. The Ramond constant mode is a separate finite block. The gap, trace theorem, and disjoint collars give a bounded map \(\tau_UG_F\) on core-supported sources. On a smaller circle inside a reserved analytic collar the nonconstant coefficients have the positive exponential level slack already established in [the ghost boundary calculation](string-ghost-boundary.md).

There is an explicit bounded extension \(\operatorname{Ext}:\mathcal B\to H^1\) whose restriction to \(U\) is the prescribed holomorphic germ. In a cylindrical coordinate \(\tau\geq0\) pointing into \(U\), a decaying mode \(a_re^{-r\tau-ir\theta}\) can be extended to \(\tau<0\) as \(\chi(\tau)a_re^{r\tau-ir\theta}\). The cutoff is fixed, and the two pieces agree in trace. The Ramond constant uses a cutoff constant. Define

\[
E_b=D\operatorname{Ext}b.
\tag{5}
\]

Then \(E_b\) is supported outside \(U\),

\[
\|E_b\|\leq C_L\|b\|_{H^{1/2}},\quad
Q^\dagger E_b=0,\quad
GE_b=\operatorname{Ext}b,\quad
\tau_UGE_b=b.
\tag{6}
\]

These identities are exact in the closed Sobolev domain. If smooth profiles with fixed-order spatial bounds are needed, reserve an extra analytic collar and cut off the actual holomorphic continuation of the primitive there. This consumes part of the positive level slack. The Sobolev projection below and the smooth buffered implementation should not be confused with an arbitrary smooth extension operator on unweighted boundary distributions.

For arbitrary core-supported \(a\), set \(p=Q^\dagger a\), \(v=G_Fa\), and \(b=\tau_Uv\). The formula

\[
P_{\rm rel}a=a-E_b
\tag{7}
\]

preserves absolute cohomology, and

\[
P_{\rm rel}a-Fp
=D(v-\operatorname{Ext}b),\qquad
(v-\operatorname{Ext}b)|_U=0.
\tag{8}
\]

Since the trace of \(G_FE_b\) is \(b\), (7) is idempotent on the Sobolev source space. It is a bounded relative projection. The removed source is not negligible: its primitive carries the odd boundary-coordinate data (4).

Applied to the old defect \(\mathcal R\), where \(Q^\dagger\mathcal R=0\), equations (4)–(8) isolate it as

\[
\mathcal R=\mathcal R_{\rm rel}+E_{b_{\mathcal R}},
\qquad b_{\mathcal R}=\tau_UG\mathcal R.
\tag{9}
\]

The relative part extends across the seam as an exact source. The entire nontrivial sewn effect is the explicit collar term. Its operator norm is bounded; on an \(O(n)\)-dimensional odd input module its squared Hilbert–Schmidt norm is \(O(n)\). No new odd integration variables are introduced by this finite-rank map into the boundary space.

## A frame-dependent sewing chain map

Use direct sums when several components are involved. Let \(E\) extend gamma primitives to the sewn surface with fixed collar cutoffs, and let \(J\) extend the corresponding core source profiles. Define the collar commutator

\[
C=D_{\rm p}E-JD_{\rm c}.
\tag{10}
\]

On an identified collar it is multiplication by the cutoff derivative, with the fixed spin-bundle identification. It is an order-zero map on primitives. It must be kept in this commutator form; estimating the two unbounded derivative terms separately would lose the estimate.

For the *current* child frame \(F\), define

\[
\boxed{
J_F^{\rm rel}=J+CG_F
=JFQ^\dagger+D_{\rm p}EG_F.}
\tag{11}
\]

The two expressions are equal by (3). The bounded commutator expression supplies its norm; the split expression supplies its algebra. In particular,

\[
\boxed{
J_F^{\rm rel}D_{\rm c}=D_{\rm p}E,
\qquad
J_F^{\rm rel}F=JF,
\qquad
Q_{\rm p}^\dagger J_F^{\rm rel}
=(Q_{\rm p}^\dagger JF)Q^\dagger.}
\tag{12}
\]

The last identity means that the pulled-back parent cotangent lies exactly in the child beta zero-mode space:

\[
(I-QQ^\dagger)(J_F^{\rm rel})^\dagger Q_{\rm p}=0.
\tag{13}
\]

Thus the defect vanishes for the corrected extension. The middle identity in (12) is equally important: the actual physical sewn odd frame is unchanged. Only the extension of the unused/exact directions is altered. The correction is the collar term in (9), with the sign fixed by requiring the first chain-map identity in (12).

## Positive source sewing without changing the odd span

Let \(K\geq0\) be the current child positive source decoration, and put

\[
H=Q^\dagger KQ>0,\qquad
F=KQH^{-1}.
\tag{14}
\]

Its Schur decomposition is

\[
K=FHF^\dagger+V,
\qquad V\geq0,\qquad Q^\dagger V=0,
\tag{15}
\]

where \(V=K-KQH^{-1}Q^\dagger K\). Define the corrected sewn decoration by

\[
K_{\rm p}=J_F^{\rm rel}K(J_F^{\rm rel})^\dagger
\tag{16}
\]

before adding any new Ramond columns. Equations (11), (15) imply the exact decomposition

\[
K_{\rm p}
=JFH(JF)^\dagger
+D_{\rm p}EGV G^\dagger E^\dagger D_{\rm p}^\dagger.
\tag{17}
\]

The second term is positive and parent-exact. It contributes nothing to \(K_{\rm p}Q_{\rm p}\) or the parent Gram. Therefore normalization of (16) gives precisely the normalization of the physical sewn frame \(JF\). The positive variance directions that caused the earlier defect have been made parent-exact instead of being treated as extra odd moduli.

For a Ramond seam, append its smooth geometric collar source \(R_e\) and a positive definite covariance for its one genuine odd parameter. The physical span becomes

\[
\operatorname{Ran}[JF,(R_e)_e].
\tag{18}
\]

The simultaneous component/residue estimate of [the sewing-span theorem](string-odd-sewing-span.md#ramond-residue-matching) gives its uniform transversality. Its normalized frame is obtained once from the complete parent Gram. The exact \(\beta_0\) delta, supercurrent, odd-coordinate Berezinian and restricted Ramond kernel remain those of [the Ramond sewing calculation](ramond-sewing-kernel.md). Equation (16) changes no Ramond zero-mode normalization and adds no inverse-picture operation.

## Strict composition on a sewn tree

Consider \(A\to B\to C\). Let \(F_B\) span the physically sewn old frame \(J_{BA}F_A\) and any Ramond columns added at the first step. Then

\[
G_{F_B}J_{BA}F_A=0,
\qquad G_{F_B}R_{BA}=0.
\tag{19}
\]

Using (11) and \(G_{F_B}D_B=I\),

\[
G_{F_B}J_{F_A,BA}^{\rm rel}=E_{BA}G_{F_A}.
\tag{20}
\]

Consequently

\[
\begin{split}
J_{F_B,CB}^{\rm rel}J_{F_A,BA}^{\rm rel}
&=J_{CB}J_{BA}F_AQ_A^\dagger
+D_CE_{CB}E_{BA}G_{F_A}\\
&=J_{F_A,CA}^{\rm rel},
\end{split}
\tag{21}
\]

provided the simultaneous cutoff identifications are \(J_{CA}=J_{CB}J_{BA}\), \(E_{CA}=E_{CB}E_{BA}\). Scalar cutoffs on disjoint seams can be fixed with precisely this property. Old Ramond columns are transported by \(J_{CB}\), because the second identity in (19) kills their correction; new Ramond columns are appended. Thus the same formula holds with all genuine gluing parameters retained.

Only raw-span equality is used in (19), not equality of normalization matrices. The delta/supercurrent/Berezinian cancellation therefore remains valid through arbitrary invertible intermediate odd basis changes. This proves associativity of the nonlinear operation (14)–(18) whenever each intermediate frame is computed from the *current sewn decoration*.

The norm is estimated directly on all finest components, not by multiplying one-step constants. On the simultaneous cut complex, \(G_{F_A}\) is block diagonal, and the transition bands of \(E_{CA},J_{CA},C_{CA}\) are disjoint. Hence

\[
\|E_{CA}\|+\|J_{CA}\|+\|C_{CA}\|\leq C_L,
\qquad
\|J_{F_A,CA}^{\rm rel}\|\leq C_L,
\tag{22}
\]

under the fixed uniform input frame bound. The synthesis of all Ramond columns has the same bound by disjoint supports. Thus no factor \(C_L^{\rm depth}\) arises from reassociating a specified tree. A positive decoration with operator norm \(O(1)\) and trace \(O(n)\) keeps those bounds under this simultaneous map.

For variations, differentiate the bounded expression:

\[
\nabla J_F^{\rm rel}
=\nabla J+(\nabla C)G_F+C\nabla G_F,
\tag{23}
\]

\[
\nabla G_F
=(\nabla G)(I-FQ^\dagger)
-G\bigl((\nabla F)Q^\dagger+F\nabla Q^\dagger\bigr).
\tag{24}
\]

The actual rigged transport and moving-collar bounds in [the grafted-rigging calculation](string-grafted-rigging.md), together with the existing collective \(G,F,Q\) estimates, control these square functions on a common domain. In (23), \(\nabla C\) is differentiated as the order-zero collar commutator. Its two formal derivative terms are not independently bounded operators. These statements control the corrected sewing of a family for which the uniform input frame and collective derivative bounds hold; they do not provide such bounds for an arbitrary unconstructed global family.

## A reference-independent decorated complex

The same mechanism has an intrinsic description before choosing \(F\). On one oriented collar, retain primitive fields \((v_L,v_R)\), source fields \((a_L,a_R)\), and a gamma jump \(b\). The two differentials are

\[
d_0(v_L,v_R)=(Dv_L,Dv_R,v_R-v_L),
\qquad
d_1(a_L,a_R,b)=a_R-a_L-Db.
\tag{25}
\]

Let \(\chi_L+\chi_R=1\). The sewing maps are

\[
J_0v=\chi_Lv_L+\chi_Rv_R,
\qquad
J_1(a,b)=\chi_La_L+\chi_Ra_R+(D\chi_R)b.
\tag{26}
\]

Direct differentiation gives \(J_1d_0=DJ_0\). Thus an exact source is sewn as exact if its boundary primitive is retained. The corresponding cotangent pairing contains the boundary term

\[
\langle q,J_1(a,b)\rangle
=\sum_{v=L,R}\langle\chi_vq,a_v\rangle
+\langle(D\chi_R)^\dagger q,b\rangle.
\tag{27}
\]

Dropping that last term recreates the old defect.

Restriction of a global field gives \(R\) with \(JR=I\). The usual two-patch homotopy can be written explicitly as

\[
H_1(a,b)=(\chi_Rb,-\chi_Lb),\qquad
H_2(c)=(\chi_Rc,-\chi_Lc,0),
\tag{28}
\]

and obeys \(RJ-I=dH+Hd\). For disjoint seams these constructions have bounded overlap and commute. They give a genuine bounded chain equivalence between the decorated cut complex and the parent Dolbeault complex, with exact higher-corner consistency. The global physical odd cohomology remains finite dimensional; the boundary modes cancel in the seam quotient. Scalar cutoffs preserve NS/R monodromy, and Ramond constant modes are not discarded.

An individual component relative quotient is larger. With primitives required to vanish on \(U\), it has the bounded split sequence

\[
0\longrightarrow\mathcal B
\longrightarrow\mathcal H_{\rm rel}^1
\longrightarrow\mathcal E_{\rm abs}
\longrightarrow0.
\tag{29}
\]

For sources supported off \(U\), a core frame \(F\) gives coordinates

\[
p=Q^\dagger a,
\qquad
b=\tau_UG(a-Fp).
\tag{30}
\]

Changing the reference frame shears the boundary coordinate by the explicitly bounded trace of the frame difference. Hence a finite-rank section of (29) is additional odd-rigging data, not a consequence of absolute frame normalization alone. Restricting one parent finite module into every cut complex and resewing gives exact all-subset coherence, but the resulting child modules can depend on the parent and its complement. It does not yet produce intrinsic lower-valence vertices.

## What is resolved and what is still required

For the current child frame, (11)–(17) remove the relative cotangent defect exactly and preserve the physical sewn span. Equations (19)–(22) make the corrected operation associative with all Ramond directions and give a single simultaneous norm bound. Equations (25)–(28) explain the correction as genuine odd boundary-rigging transport rather than a determinant cancellation.

There remains an ordering requirement: first choose or average the child decoration \(K\), compute its frame \(F\), and then form \(J_F^{\rm rel}\). The formula need not distribute over a Bernoulli average of endpoint corrections constructed from different frames. Thus the result does not turn the earlier subset average automatically into a recursive BV section. It supplies the correct nonlinear sewing operation and the exact decorated complex in which a coherent interpolation must be built.

Completing the global construction still requires a family of intrinsic lower-valence decorated sections whose boundary restrictions use this nonlinear sewing operation, with a collective interpolation/chain-mass bound. One cannot replace that requirement by the coherent restriction of a parent-dependent module. The finite-action estimate, external-state normalization, and full pseudoform remain inputs as before. The new exact chain-map repair is established; a complete global BV cycle and the planar-current holomorphy verdict are not.

## The precise boundary-extension target

The remaining requirement can be posed without demanding that sewing distribute over averages. On a collar of a corner with \(k\leq n-3\) short seams, use boundary coordinates \(x_e\geq0\). The nonlinear operation above supplies positive face data \(K_e\) on \(x_e=0\), with agreeing restrictions on intersecting faces whenever the lower-valence data are themselves compatible. Seek an intrinsic positive extension \(\widetilde K\) satisfying the exact equalities

\[
\widetilde K|_{x_e=0}=K_e
\tag{31}
\]

and, in the common WP/rigged transport,

\[
0\leq\widetilde K\leq CI,\qquad
Q^\dagger\widetilde KQ\geq cI,\qquad
\operatorname{Tr}\widetilde K\leq Cn,
\tag{32}
\]

\[
\sum_a(\nabla_a\widetilde K)^\dagger\nabla_a\widetilde K\leq CI,
\qquad
\sum_a\nabla_a\widetilde K(\nabla_a\widetilde K)^\dagger\leq CI,
\tag{33}
\]

with constants independent of \(k\). A direct \(e^{Cn}\) bound on the complete pulled-back pseudoform could replace (33), but an ordinary value bound cannot. Equations (32)–(33) would pass to the normalized frame by the differentiated positive right-inverse formula, and the existing exterior/Bargmann estimate would then bound the full derivative correction.

Convex extension preserves the inequalities in (32). General smooth or Lipschitz extension does not supply (33); its derivative constants can accumulate with the number of faces. A partition construction or harmonic extension therefore needs an additional quantitative argument before it closes the sewing program. The exact boundary equality in (31) also excludes replacing the nonlinear sewn face by an average of its separately normalized vertices.

The geometric structure most directly available for such an argument is the family of disjoint collar commutators \(C_e\). Their direct-sum row and column bounds are uniform, and each exact boundary correction has the form \(C_eG_F\) with its current constrained inverse. What has not been shown is that an intrinsic extension realizing all face conditions can arrange its normal derivatives through these commutators with one collectively controlled family of current frames, while preserving (31) at every corner. That is a concrete next calculation; it is not a consequence of associative sewing or convexity alone.
