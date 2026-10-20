# Marked inner return

Date: 2026-10-20. Selecting one positive root capture and one initially inner inverse slot in the complete annular projector has a common positive coefficient: the normalized residual current is \(P_{D-2}(A-\rho)/(D-2)!\). This is an exact marked-current identity before either slot is evaluated. It identifies the coefficient of the initial-inner two-axis return while preserving all further positive captures, mixed squares, and the original source.

The plateau return is not the entire root-transport current. Moving the second original root toward that return crosses the inverse slot's initial inner-circle barrier first. Its crossing tube carries the same residual polynomial, with the opposite jump sign. Root endpoints and angular or height transitions remain explicit. The resulting residual polynomial is a postwall current with new physical slot poles; no unanchored \(P(0)\) cancellation is applicable.

The actual inverse winding weights and local four-slot residue are those of [simultaneous inverse transport](double-scalar-simultaneous-inverse-transport.md). The polynomial identity and simultaneous-anchor convention are [deficit-three endpoint fiber](double-scalar-deficit-three-endpoint-fiber.md) and [paired endpoint Ward identity](double-scalar-paired-endpoint-ward.md). The local two-axis norm is not reproved here.

## Mark before evaluating

Write \(b\) for the initial inner circle, \(C_j\) for the outer circles, and \(A_j=C_j-b\). Let \(\rho\) be the complete positive root-capture current introduced by the actual inner-circle crossing, before attachment assignments are evaluated. The normalized shifted projector is
\[
\mathcal C_D(b,\rho)
=\frac1{D!}P_D(C_1-b-\rho,\ldots,C_D-b-\rho).
\tag{1}
\]
All expressions are polarized symmetric contour currents paired with the original \(D\)-auxiliary integrand. Thus differentiation marks a slot and sums its actual label choices.

The translation identity gives
\[
\frac{\partial_b P_D(C-b)}{D!}
=-\frac{P_{D-1}(C-b)}{(D-1)!}.
\tag{2}
\]
Since \(b\) and \(\rho\) enter (1) with the same sign, its marked mixed derivative is
\[
\boxed{
\partial_b\partial_\rho\mathcal C_D(b,\rho)
=\frac{P_{D-2}(A_1-\rho,\ldots,A_{D-2}-\rho)}
{(D-2)!}.
}
\tag{3}
\]
The \(\rho\)-mark is restricted to the chosen positive capture \(\rho_{s,v}\), and the \(b\)-mark to the initially free negative-phase slot. These are distinct physical roles. The original \(D!\) already accounts for their ordered label choices; no additional \(1/2\) is introduced.

Equivalently, start from the complete positive primitive expansion
\[
\mathcal C_D
=\sum_{m=0}^D
\frac{(-1)^m\rho^m}{m!(D-m)!}P_{D-m}(A).
\tag{4}
\]
Selecting one of the \(m\) positive captures and one residual inner slot gives, with \(h=m-1\),
\[
\sum_{h=0}^{D-2}
\frac{(-1)^h\rho^h}{h!(D-h-2)!}P_{D-h-2}(A)
=\frac{P_{D-2}(A-\rho)}{(D-2)!}.
\tag{5}
\]
In particular the \(m=1\) term has positive coefficient \(P_{D-2}(A)/(D-2)!\): the negative positive-primitive sign and the negative inner-circle sign multiply.

Equations (3)–(5) mark the current without collapsing its other slots. Multiple captures at distinct roots, both scalar colors at a shared parent, and the nonzero square residue therefore remain in the residual polynomial. The identities do not replace a finite crossing by its first single-anchor slice.

## Actual plateau coefficient

Retain the original roots \(v,w\), one marked positive auxiliary \(x\), and one marked initially inner inverse auxiliary \(q\). The kernel's two relevant assignments are
\[
x=sv,\quad q=w/s,
\qquad\hbox{and}\qquad
x=sv,\quad q=s^2v.
\tag{6}
\]
With \(z=v/w\), their logarithmic return residues at \(z=s^{-3}\) are respectively \(+A_{4,s}\) and \(-A_{4,s}\), where
\[
A_{4,s}=R_s^3Q(s^2)^2Q(s^3).
\tag{7}
\]
The non-Fourier source on both residues is the same original full-slot source
\[
F(v,sv,s^2v,s^3v;\mathcal X).
\tag{8}
\]
The residue retains both original-root marks attached to \(v,w\); the second is not reclassified as an auxiliary. The physical-slot source is evaluated on the return configuration (8), but the raw Fourier phase stays at the original real root coordinates outside that polar projection. In particular, writing \(v=e^{2\pi i x}\), \(w=e^{2\pi i y}\), the factor \(e^{-i\lambda(x+y)}\) is never evaluated at the complex relation \(w=s^3v\).

For the equal-modulus wall \(|s|=e^\delta\), original unit-modulus roots, and initial inner radius \(b_0=e^{-\delta/2}\), the inverse and outgoing node levels are \(e^{-\delta}\) and \(e^{2\delta}\). A common terminal contour lying to one side of both levels gives
\[
c_{b_0}^- -c_{b_0}^+=1.
\tag{9}
\]
Combining the actual local residue with the marked polynomial therefore gives the plateau return current
\[
\boxed{
+A_{4,s}\,
\frac{P_{D-2}(A-\rho)}{(D-2)!},
}
\tag{10}
\]
paired with the full kernel and source on (8), and with every original normalization left in place. Formula (10) uses the logarithmic return orientation \(d\log(v/w)\); a \(d\log w\) residue at fixed \(v\) has the opposite orientation.

An initial outer circle enclosing both node levels has zero mismatch. Thus (10) identifies the initial-inner contribution, not a common contribution assigned to every radial level.

## Root crossing tube

The coefficient in (9) is the value on the original root plateau. It must not be continued through a root deformation while its clipping data are frozen.

For the initial inner circle alone, the inverse-node incidence is
\[
\chi_b^-(w)
=\mathbf1_{\{|w/s|<b_0\}}
=\mathbf1_{\{\log|w|<\delta/2\}},
\tag{11}
\]
whereas \(s^2v\) stays outside that circle when \(|v|=1\). Starting from \(|w|=1\), a radial motion toward the return \(w=s^3v\) encounters
\[
\boxed{|w|=|s|b_0=e^{\delta/2}}
\tag{12}
\]
before reaching the return radius \(e^{3\delta}\).

Let \(\mathscr R_-(v,w)\) denote the complete residue at \(q=w/s\), after the marked positive capture and before the root merger. When this pole leaves the fixed \(q\)-circle, the local period jump is
\[
J_b^{\rm after}-J_b^{\rm before}=-\mathscr R_-(v,w).
\tag{13}
\]
It is represented by the actual tube
\[
q=w/s,\qquad |w/s|=b_0
\tag{14}
\]
over the root crossing. The coefficient of this tube is the same marked residual polynomial (3), because the slot was marked before its transport.

In the orientation of (7), the return residue of the jump (13) is \(-A_{4,s}\). Hence the fixed-circle chamber beyond (12) has lost the initial plateau return; the crossing tube records exactly where it went. This is a transfer between an analytic branch and its boundary current, not deletion of the original return contribution.

One may instead move the \(q\)-cycle with the inverse pole. Then the same information is carried by the moving-cycle prescription. Neither choice permits dropping (14).

## Endpoint and transition incidence

For the complete actual negative sweep, let \(n_b(p)\) be its signed winding difference, including its initial and terminal sides. Before any root transport define the two-node mismatch
\[
m_b(v,w;s)=n_b(w/s)-n_b(s^2v).
\tag{15}
\]
The transported return coefficient is (7) multiplied by this actual weight, with the marked residual current (3). Its boundary incidence is
\[
\boxed{
dm_b
=(w/s)^*dn_b-(s^2v)^*dn_b.
}
\tag{16}
\]
Thus every initial, terminal, angular, and transition side of the prescribed sweep is pulled back at each of the two physical nodes, with the displayed opposite signs. On the constant-height initial plateau, (16) includes
\[
d\chi_b^-
=-\delta(\log|w|-\delta/2)\,d\log|w|,
\tag{17}
\]
which is precisely the crossing in (12). For a height varying with the node angle, the same pullback differentiates that height as well; its transition term is not replaced by the plateau value.

At fixed real Fourier parameter, if the two original marked paths are \(C_v,C_w\), their actual outer boundary is
\[
\partial(C_v\times C_w)
=(\partial C_v)\times C_w-C_v\times(\partial C_w).
\tag{18}
\]
Each face carries the restriction of the same full density, mismatch (15), and residual polynomial (3). If \(C_v\) runs from \(v_-\) to \(v_+\), its first term is the difference of those two endpoint fibers; the analogous \(w\)-term has the product-chain sign in (18). The positive loop \(\rho_{s,v}\) is a family over \(v\), so its endpoint restriction is the corresponding loop over that same original endpoint. No endpoint value is reassigned to a new root.

Equations (16) and (18) together specify the root, cut, and transition faces. Intersections use their inherited oriented products. Adjacent parameter cells cancel their common faces only when both use the same marked transport. Actual outer root endpoints and the crossing tube (14) remain.

## Ordered root role pairing

The complete positive primitive sums the positive parent over the original roots, and the inverse transport sums its inverse parent over those roots. For two distinct original roots, the mixed marking therefore includes both ordered assignments \((v,w)\) and \((w,v)\). They have the same formal residual coefficient (3). Grouping the original ordered sum by unordered root pairs places both terms in each pair, with no additional \(1/2\); the original root normalization is retained.

Write \(d=\log(w/v)\), \(r=3\log s\), and let \(K_r(d)\) denote the inherited scalar polar kernel for the return at \(d=r\), expressed in the fixed original integration measure. Thus \(K_r(-d)\) is its argument-swapped scalar kernel in that same measure, not a change of the integration variable with its own Jacobian. Let \(F_{4,s}(v)\) denote the non-Fourier full-slot source on (8), with inherited original-mark bookkeeping, and let \(F_{4,s}(w)\) denote the corresponding source after the swapped assignment. Neither includes substitution of the raw original Fourier phase at a complex return. The common factor \(e^{-i\lambda(x+y)}\), at the original real root coordinates, stays outside both polar projections. On a cell where the winding values are fixed, the remaining root-pair polar density is
\[
m_b(v,w;s)K_r(d)F_{4,s}(v)
+m_b(w,v;s)K_r(-d)F_{4,s}(w).
\tag{19}
\]
Each summand carries (3), evaluated after its own physical assignment. On the original unit-root plateau both mismatch values equal one, so the scalar-source pairing is explicitly
\[
K_r(d)F_{4,s}(v)+K_r(-d)F_{4,s}(w).
\tag{20}
\]
This records the role pairing without asserting that the sum cancels.

The swapped winding is
\[
m_b(w,v;s)=n_b(v/s)-n_b(s^2w),
\qquad
dm_b(w,v;s)=(v/s)^*dn_b-(s^2w)^*dn_b.
\tag{21}
\]
Its initial crossing tube lies at \(q=v/s\), \(|v|=|s|b_0\). Hence the two ordered terms have different root-crossing faces: the first involves the motion of \(w\), and the second the motion of \(v\). Their endpoint faces are the correspondingly relabeled restrictions of (18). Root permutation symmetry identifies the complete relabeled currents; it does not erase either crossing tube or make the two source evaluations pointwise identical at fixed \((v,w)\).

## Postwall residual current

After (6), the remaining auxiliary variables interact with every physical slot \(v,sv,q,w\). On the return these are the four slots in (8), with their original marks. Consequently
\[
\frac{P_{D-2}(A-\rho)}{(D-2)!}
\tag{22}
\]
is a full postwall current containing its new seed and return poles. It is not an unanchored polynomial period and cannot be set to zero by \(P_{D-2}(0)=0\) or by deleting its inner faces.

The square correction is also preserved: selecting further positive captures from (5) still includes the fork \(\{tv,uv\}\), whose outgoing inverse pole at \(tu\,v\) differentiates the wheel zero. The marked mixed derivative does not turn this full incidence into independent pure axes.

The result establishes the common projector coefficient and the actual location and sign of its first root-crossing tube. It leaves the subsequent norm and regrouping of the residual postwall current open. The physical source, real Fourier parameter, original marks, root endpoints, and transition faces are unchanged throughout.
