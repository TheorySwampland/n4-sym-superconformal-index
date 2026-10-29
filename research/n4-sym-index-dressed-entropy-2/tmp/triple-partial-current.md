# Partial source at the triple middle contact

Date: 2026-10-28. Eighteenth bounded analytic batch, baseline `609ebb4`. Status: a new exact finite-target partial-Jacobian cancellation and analytic extension of the remaining rows and dynamic source. The complete \(S_3\) original-current projector remains open. New derivations await independent review. The exploration entry was reread in full. No delegation, scan, unchanged-proof review, or certificate rerun was performed. Work stopped at the announced resource threshold.

The scalar pole cancels against the actual partial Jacobian before any target is specialized. This gives a bounded relative source on every retained finite-target opening, including independent openings in all kernel copies. It does not by itself identify the physical current with a three-root symmetric quotient current.

## Actual finite-target cancellation

For each \(h\in K\), put the two simple endpoints at \(0\) and \(2\alpha+u_h\), and the three middle roots at \(\alpha+v_{h,1},\alpha+v_{h,2},\alpha+v_{h,3}\). All other root and center variables remain. Write
\[
P_h=\prod_{j=1}^3v_{h,j},\qquad
\Delta_h=\prod_{i<j}(v_{h,i}-v_{h,j}),\qquad M=|K|=N/d.
\tag{1}
\]
The complete local factorization from [the end-source calculation](genus-two-end-estimate.md) has the exact form
\[
A_{0,h}=U_h\frac{u_h}{P_h^2},\qquad
g=\mathcal H\prod_h\frac{\Delta_h^2}{u_h}.
\tag{2}
\]
The lower endpoint row unit \(U_h\) includes every interaction with the other copies and background roots. It is nonzero at the collapsed physical member. The source coefficient \(\mathcal H\) retains the original normalization and the complete source/reference/target factors. On the resolved graph over a small finite-target strip it is holomorphic and bounded after the established full source grouping.

Take the actual partial map with active input \((u_h)_h\), active output \((A_{0,h})_h\), and every middle-root and background coordinate retained. Define
\[
C_{hk}=\delta_{hk}U_h+u_h\partial_{u_k}U_h.
\tag{3}
\]
Its exact active Jacobian is
\[
\boxed{
J_{\mathrm{part}}
=\det\frac{\partial(A_{0,h})_h}{\partial(u_k)_k}
=\left(\prod_hP_h^{-2}\right)\det C.}
\tag{4}
\]
At the collapsed member, \(C\) is diagonal with entries \(U_h\). Thus \(\det C\ne0\) on a sufficiently small actual root box. Cross-copy derivatives are retained in (3), rather than set to zero away from that member.

On the full actual finite-target graph, not only at the physical target,
\[
\frac{P_h^2}{u_h}=\frac{U_h}{A_{0,h}}.
\tag{5}
\]
The full per-sheet relative source is therefore
\[
\boxed{
\frac{g}{J_{\mathrm{part}}}
=\frac{\mathcal H}{\det C}
\prod_h\frac{\Delta_h^2U_h}{A_{0,h}}.}
\tag{6}
\]
For finite targets bounded away from zero, every coefficient in (6) is bounded on the complete local resolved chart cover. No inverse opening radius remains. In particular, if \(|\mathcal H|\le H_N\), \(|U_h|\le U_N\), \(|A_{0,h}|\ge a>0\), and \(|\det C|^{-1}\le D_N\) on that cover, then
\[
\boxed{
\left|\frac{g}{J_{\mathrm{part}}}\right|
\le H_ND_N(U_N/a)^M\prod_h|\Delta_h|^2.}
\tag{7}
\]
This is an actual partial-density estimate. The original remaining target denominators, their labels, and every transported face remain in the complete partial operation. Bare pushforward of an alternating ordered volume form is not substituted for that operation.

There is also a sharper immediate cancellation. Factor
\[
C=\operatorname{diag}(U_h)(I+B),\qquad
B_{hk}=u_h\partial_{u_k}\log U_h.
\tag{7a}
\]
All lower row-unit values cancel from (6):
\[
\boxed{
\frac{g}{J_{\mathrm{part}}}
=\frac{\mathcal H}{\det(I+B)}
\prod_h\frac{\Delta_h^2}{A_{0,h}}.}
\tag{7b}
\]
The inherited small root boxes and logarithmic row-unit derivative bound make \(\|B\|\le1/2\) after a fixed reduction of the box. Hence \(|\det(I+B)|^{-1}\le2^M\). On the fixed finite-target strip this proves
\[
\boxed{
\left|\frac{g}{J_{\mathrm{part}}}\right|
\le \sup|\mathcal H|\,e^{CN}\prod_h|\Delta_h|^2
\le |\mathcal Z_H|\exp[C N\mathfrak p+C N\log(N+e)],}
\tag{7c}
\]
where \(\mathfrak p=1+Y+\log(NT+e)\), using the inherited complete-source unit bound and the original finite frame factors. The exponent is subquadratic in the admitted compact/transition region. This estimates the actual partial source; it is not an estimate of the remaining \(S_3\) current.

## Full analytic extension after the lower physical target

The lower physical equations are
\[
U_h(u,v,b)u_h-P_h^2=0.
\tag{8}
\]
Their derivative in \((u_h)_h\) is \(C\), so they have a unique local analytic graph. Equation (8) itself gives the exact factorization
\[
\boxed{u_h=P_h^2W_h(v,b),\qquad
W_h=1/U_h\big|_{\text{graph}},}
\tag{9}
\]
where every \(W_h\) is an analytic unit. These functions depend on all copies and all background variables.

For each middle root,
\[
\boxed{
\frac{u_h}{v_{h,j}}
=v_{h,j}\prod_{k\ne j}v_{h,k}^2\,W_h.}
\tag{10}
\]
Thus every apparent quotient \(u_h/v_{h,j}\) is analytic on a full neighborhood in the remaining variables, including simultaneous and hierarchical vanishing of the three middle deviations.

The upper endpoint row has a regular unit times
\[
\frac{\prod_j(u_h-v_{h,j})^2}{u_h}
=\frac{P_h^2}{u_h}
\prod_j\left(1-\frac{u_h}{v_{h,j}}\right)^2.
\tag{11}
\]
Equations (9)–(10) make this an analytic unit. The middle rows contain the same regular quotients \(1-u_h/v_{h,j}\); their vector interactions are analytic functions of the middle differences. The remaining outside rows have no additional local electric divisor after the full contact cluster has been factored. Hence every remaining actual row extends analytically and nonvanishingly across the lower graph. At the physical member its value is one, so its local logarithm is analytic.

The dynamically elliptic source therefore composes analytic actual rows on this full neighborhood. Its normal dependence is retained, including the graph dependence of \(W_h\), all other row units, and every dynamic theta factor. This is stronger than an extension of the source value restricted to the physical curve. For the global carried operation the original fixed-target source may be retained; it agrees with the dynamic source on each complete generic remaining fiber, and the equal complete traces have the same holomorphic extension.

## The unresolved complete \(S_3\) operation

For one middle triple, the symmetric input coordinates are
\[
e_1=v_1+v_2+v_3,\qquad
e_2=v_1v_2+v_1v_3+v_2v_3,\qquad
e_3=v_1v_2v_3.
\tag{12}
\]
Their input Jacobian is the Vandermonde, up to orientation. If \(\Phi(e,b)\) is the reduced invariant potential, its actual ordered gradient obeys
\[
G_v=J_e^{\mathsf T}\nabla_e\Phi.
\tag{13}
\]
On the regular complement, the input and gradient interpolation determinants cancel the \(\Delta^2\) in (6). The full regular quotient has degree \(6^M\), and all these sheets must remain with their original target frames and normalization.

This regular-complement identity does not establish the complete zero-target current law at the triple diagonal. The already established two-root projector cannot simply be invoked unchanged for \(S_3\). A full proof must control the grouped three-root interpolation at the triple diagonal, the original unequal targets and their source jets, and every attached component and face before a component is localized. It must then show that the physical zero-target current equals the proposed symmetric potential current; equality of their generic target fibers is not available.

No such complete \(S_3\) projector was proved in this bounded task. The normal anchor assumed by the parent task does not replace it. Accordingly, (6)–(11) establish the bounded actual partial source and full analytic remaining-row extension, but not a complete \((3,1,1)\) packet estimate. The derivation stops at this explicit current gap.
