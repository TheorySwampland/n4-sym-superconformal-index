# Complete partial current at the simultaneous endpoint

Date: 2026-10-28. Seventeenth analytic batch. Status: a new bounded relative-source cancellation and conditional zero-target current reduction at the \((1,2,2)\) end, using the established whole proper trace and complete pair-Weyl projector as inputs. New derivations await independent review. No original nonzero-target fiber is identified with an independently deformed quotient fiber. No scan or unchanged-proof review was performed.

The earlier [complement determinant calculation](endpoint-weyl-current.md) left an electric base-current question. The useful additional identity is an identity on the actual finite-target incidence graph: the apparent factor \(P_x^2/\mathcal R\) equals a product of row units divided by actual finite lower targets. This controls the relative source before the lower targets reach their physical values. After complete partial pushforward, the lower physical equations have a unique analytic symmetric graph, and every remaining physical row extends holomorphically across its collapsed endpoint. The complete upper Weyl projector then has a regular coefficient.

The resulting physical zero-target current is the current of the analytic reduced potential, with its complete transformed source. Its generic targets are not the original generic targets. The quantitative normal anchor is needed subsequently to show that this reduced current is supported on the known smooth physical curve and to estimate it.

## Input and exact relative Jacobian

For every original kernel copy \(h\in K\), retain independent lower roots \(x_{h,1},x_{h,2}\), upper deviations \(y_{h,1},y_{h,2}\), and all remaining background coordinates. Put
\[
X_h(t)=t^2-S_{x,h}t+P_{x,h},\qquad
Y_h(t)=t^2-S_{y,h}t+P_{y,h},
\]
\[
\Delta_{x,h}=x_{h,2}-x_{h,1},\qquad
\Delta_{y,h}=y_{h,2}-y_{h,1},\qquad
\mathcal R_h=\prod_{i,j}(y_{h,j}-x_{h,i}).
\tag{1}
\]
The actual row factorizations are
\[
A_{x,h,i}=U_{h,i}\frac{Y_h(x_{h,i})}{x_{h,i}^2},\qquad
A_{y,h,j}=V_{h,j}\frac{y_{h,j}^2}{X_h(y_{h,j})}.
\tag{2}
\]
Every interaction with another copy or background root is retained in these units. At the collapsed physical member \(U_{h,i}=1/2\) and \(V_{h,j}=2\).

Use the full Reynolds-grouped source and all original target frames. On the regular polar complement its scalar factor is
\[
g=\mathcal H\prod_h\frac{\Delta_{x,h}^2\Delta_{y,h}^2}{\mathcal R_h}.
\tag{3}
\]
Here \(\mathcal H\) includes the original normalization, gamma unit, the dynamic theta source, reference changes, and unchanged coordinate factors. On the actual incidence graph with all targets in a fixed small neighborhood of one, \(\mathcal H\) is holomorphic and bounded after the prescribed vector/reference grouping. This is a statement on that graph, not on the unresolved rational map at arbitrary target zero or infinity.

Define the lower cleared interpolation coefficients by
\[
x_{h,i}^2(A_{x,h,i}-1)=a_h+b_hx_{h,i},
\qquad
H_x=(b_h,a_h)_{h\in K}.
\tag{4}
\]
Let
\[
L=\frac{\partial H_x}{\partial(S_{y,h},P_{y,h})_{h\in K}}.
\tag{5}
\]
At the collapsed member this matrix is block triangular, with each diagonal block of the form
\[
\begin{pmatrix}-1/2&c_h\\0&1/2\end{pmatrix}.
\tag{6}
\]
Terms involving derivatives of a cross-copy unit carry a vanishing local polynomial factor and do not change the diagonal determinant. Consequently
\[
\det L=(-1/4)^M\quad\text{at the endpoint},\qquad M=|K|=N/d,
\tag{7}
\]
up to the fixed ordering convention. The complete matrix stays invertible on a sufficiently small actual root box. The entry \(c_h\) is retained; it need not be bounded by an absolute constant.

Consider the actual partial map whose output consists of all lower targets, all lower roots, and all background coordinates. Its active Jacobian is
\[
J_L=\det\frac{\partial(A_{x,h,i})_{h,i}}
{\partial(y_{h,j})_{h,j}}
=\pm\det L\prod_h\frac{\Delta_{x,h}\Delta_{y,h}}{P_{x,h}^2}.
\tag{8}
\]
This identity holds at arbitrary actual finite lower targets. The matrix taking the lower interpolation coefficients to the lower rows depends only on the lower roots, so no extra derivative of that matrix occurs in (8).

The exact product of the lower rows gives, on the finite-target incidence graph,
\[
\boxed{
\frac{P_{x,h}^2}{\mathcal R_h}
=\frac{U_{h,1}U_{h,2}}{A_{x,h,1}A_{x,h,2}}.}
\tag{9}
\]
Combining (3), (8), and (9), the full relative source per ordered partial lift is
\[
\boxed{
\frac g{J_L}
=\pm\frac{\mathcal H}{\det L}
\prod_h
\frac{\Delta_{x,h}\Delta_{y,h}U_{h,1}U_{h,2}}
{A_{x,h,1}A_{x,h,2}}.}
\tag{10}
\]
It is holomorphic and bounded on the actual finite-target graph, including the ordinary and nested projective ratio charts. This is stronger than cancelling the ratio in (9) only after restricting the lower targets to one.

## No additional electric base term in the partial operation

The ambient current is the [complete original proper trace](../work/coherent-bethe-complement.md). Its complete partial-fiber construction retains all other target divisors and every transported face. The partial map used in (8) is proper after the same compact graph resolution: its outputs are actual lower Bethe coordinates and unchanged compact gauge coordinates. It is dominant because (8) is nonzero on the regular complement. Changing which root coordinates are retained does not change the pole statement for the complete carried form.

Perform this partial operation with all remaining original target denominators present. In particular, upper ordered sheets retain their upper target labels and equation frames. The bare trace of an alternating upper volume form is not substituted for this full operation.

For the global carried partial operation one may keep the fixed-target source from the original trace theorem. On every complete generic remaining target fiber it equals the dynamic source used in (3), so the complete generic traces agree exactly and their holomorphic extensions agree. This is not an assertion that an individual first-normal-jet term can be discarded. Thus no statement about the dynamic source at target zero or infinity is needed for this local finite-target reduction; the original carried faces are kept until that remaining residue is taken.

Equation (10) gives a direct control of the partial density. At a regular partial value, its absolute per-sheet coefficient is bounded. The sum has at most the ordinary partial-map degree times that bound. Critical and exceptional source sets have zero top-form measure. The change-of-variables expression with the bounded coefficient (10) therefore gives an absolutely continuous partial pushforward near the electric base, rather than a measure concentrated on it. Equivalently, the contribution of a shrinking neighborhood of that base to a smooth compactly supported target test form tends to zero. The remaining target poles are retained throughout; this assertion removes no residue belonging to one of those divisors.

This is the needed base-term exclusion. It is not an inference from the value of the source on an exceptional divisor. It uses the full actual partial Jacobian and controls its relative density on all nearby finite lower targets.

The existing complete pair-Weyl zero-target projector is applied with source and target frames together. The bounded coefficient in (10) is what permits this finite grouping and the centered lower-target operation without a new electric singularity. At a reflection-fixed projective ratio, the physical lower equation has \(Y_h(x)=x^2/U_h\); for nonzero projective \(x\), no opposite electric gap is zero. Its reflection-normal coefficient is consequently regular. The nested opposite-pair charts introduce no additional reflection-fixed divisor; they are included in the full finite pushforward. All \(M\) pairs are treated independently before the finite quotient is identified.

## Exact lower physical graph

Set all lower physical targets to one inside that complete current. By (7), the lower cleared equations have the unique analytic graph
\[
(S_{y,h},P_{y,h})_h
=\Psi((S_{x,h},P_{x,h})_h,\text{background}).
\tag{11}
\]
The exact extension of the remaining rows follows by analytic division, as also obtained in the endpoint target calculation. Extend the lower unit to an analytic function \(U_h(t)\) at the endpoint roots. On (11),
\[
U_h(t)Y_h(t)-t^2=X_h(t)C_h(t),
\qquad C_h(0)=-1/2
\tag{12}
\]
at the collapsed member. The quotient is analytic and a unit there. Evaluating (12) at an upper root gives
\[
-y_{h,j}^2=X_h(y_{h,j})C_h(y_{h,j}),
\qquad
\boxed{A_{y,h,j}=-V_{h,j}C_h(y_{h,j}).}
\tag{13}
\]
Every upper row is therefore holomorphic and nonzero on the whole lower graph, including its nested \(P_x=0\) limit. Its endpoint value is one.

The constant term of (12) gives
\[
\boxed{\frac{P_{y,h}}{P_{x,h}}=\frac{C_h(0)}{U_h(0)},}
\tag{14}
\]
an analytic unit. Thus the middle-row factor \((P_{x,h}/P_{y,h})^2\) extends as well. Every other row has only the already factored local contacts, so it also extends on (11). Local logarithms of all remaining physical rows are analytic near the collapsed endpoint.

The dynamic theta source now composes these analytic actual rows. Hence its full normal dependence is retained in an analytic source on (11). No derivative is replaced by a derivative of the physical source value alone.

## Sequential physical limit and the reduced current

Whole-trace holomorphy allows the lower targets to reach their physical values first, with the other original targets still generic. The preceding complete partial operation is used for this limit. Equation (10) excludes an additional current concentrated on its electric base. Equation (13) shows that, on the resulting analytic lower graph, a fixed generic upper target has no root at the collapsed endpoint: every upper physical row tends to one there.

Consequently the remaining current can first be computed on the polar complement, with its actual upper target divisors, and then continued to the upper physical target. On the complement the ordinary residue transformation is exact. The complete proper trace supplies its holomorphic continuation. An extra term existing only at the final physical target would contradict that holomorphy; all approaching upper roots are already part of the continued partial trace.

Apply the complete upper pair-Weyl projector before identifying its symmetric quotient. In the complement formula, the lower symmetric input Jacobian cancels the remaining \(\prod_h\Delta_{x,h}\) in (10). The upper gradient interpolation cancels \(\prod_h\Delta_{y,h}\). Thus the reduced source is analytic, with only the retained unit and frame factors. No inverse \(P_{x,h}\) survives this complete operation.

The physical logarithmic Bethe equations are gradients. After (11), their restriction is the gradient of the restricted physical potential. The coordinate derivative of \(\Psi\) is an analytic invertible matrix at the endpoint; it changes the remaining equation and source frames together. This yields an analytic reduced potential \(\Phi\), with its complete analytic source \(\omega_{\mathrm{red}}\), such that
\[
\boxed{
\text{physical zero-target current near the simultaneous end}
=\text{complete zero-target current of }(d\Phi,\omega_{\mathrm{red}}).}
\tag{15}
\]
Equation (15) is an identity inside the already assigned whole proper trace, before a curve component is localized. It retains all original generic roots and faces through the partial pushforward and every product-Weyl sheet through the finite projector. It does not identify the nonzero fibers of the original Bethe map with the nonzero fibers of \(d\Phi\).

For clarity, its reduced source can be kept in the explicit form
\[
\boxed{
\omega_{\mathrm{red}}
=c_{\mathrm{frame}}\,
\frac{\det D_{S_x,P_x}\Psi}{\det L}
\left(\prod_h U_{h,1}U_{h,2}\right)
\mathcal H\,\mathcal U_{\log}\,
\bigwedge_h(dS_{x,h}\wedge dP_{x,h})\wedge d b.}
\tag{16}
\]
Here \(b\) denotes every remaining background variable. The original finite pushforward multiplicity, orientation, SU and reference factors are retained in \(c_{\mathrm{frame}}\); no new normalization is imposed. The factor \(\mathcal U_{\log}\) is the exact product of the analytic equation units converting \(A_i-1\) to \(\log A_i\), together with the unchanged remaining frame units. The block triangular chain rule for the restricted potential has determinant \(\det D_{S_x,P_x}\Psi\), which explains that factor in (16).

Every factor in (16) is analytic on a full neighborhood in the remaining symmetric and background variables. In particular, (12) and (14) hold away from the physical curve as identities on the lower graph. The dynamic source therefore retains its full normal dependence. The complete Reynolds operation cancels the prescribed anchor-vector divisions before these analytic functions are differentiated. After the admitted normal rank statement permits actual normal target coordinates, their Cauchy derivatives are derivatives of (16), including its dynamic-source, graph, and equation-frame dependence. They are not inferred from the restriction of (16) to the curve.

## Conditional localization and quantitative cost

The exact lower transformation, source cancellation, and base-term exclusion above do not assume a nonzero normal constant. To localize the resulting current to a single physical curve, a separate rank statement is necessary.

Under the quantitative normal anchor requested for this batch, the transformed adjugate calculation supplies a nonzero reduced normal coefficient at the endpoint. If this establishes that \(d\Phi\) has precisely the one tangent kernel of the known physical curve, the analytic implicit-function theorem shows that its supported physical zero set is that curve alone in a neighborhood. Then (15) gives the desired local current projector: the original \(M\)-dimensional ratio fiber has no additional assigned component.

All algebraic multiplicities remain. The regular product quotient has degree \(4^M\), and the original Weyl, reference, center, and cover normalization is unchanged. The factors \(U_{h,i}\), \(A_{x,h,i}^{-1}\), and \((\det L)^{-1}\) have logarithmic cost \(O(NP+N\log(N+e))\) on the controlled root boxes, with \(P=C\{1+Y+\log(NT+e)\}\). This is subquadratic in the admitted region. The complete-source bound and the quantitative normal anchor control the reduced source and its normal jet through the actual analytic coordinate and equation maps; the electric base transformation introduces no new inverse opening-radius cost.

The complete packet bound still uses the global level and first-normal-jet estimate after these local charts are joined to the full family. This note supplies the simultaneous-end current reduction and the absence of an extra electric base term. It does not independently prove the global packet estimate or establish the normal-anchor hypothesis on an actual infinite-rank collection.
