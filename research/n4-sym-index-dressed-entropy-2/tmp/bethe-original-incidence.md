# An evaluated rank-three annular cell

Date: 2026-10-28. Twelfth analytic batch. Status: an exact zero current for a complete local cell around the physical rank-three continuous branch, including its neighboring twisted roots and its retained branch tube. The exploration entry and eleventh continuation were read in full. The derivation awaits independent review.

The divergent isolated residue in the pinned [physical current closure](../../n4-sym-index-dressed-entropy/work/finite-beta-bethe-current-closure.md), equation (23c), is not the value of the annular cell containing it. A literal subdivision of the original annular filling assigns a complete local period packet whose analytic germ is zero. Its completed continuation is therefore zero. Near the physical twist, that packet has an explicit two-tube realization:

\[
\boxed{
\frac{p_*}{2c(1-\kappa_1)}
+\left(-\frac{p_*}{2c(1-\kappa_1)}\right)=0,
\qquad \kappa_2=1.}
\tag{1}
\]

The first term is precisely the isolated Grothendieck residue. The second is the retained tube around the physical continuous branch. Their sum remains zero for generic nearby twists, including every neighboring root in the assigned cell. This does not remove the rest of the continuous branch or the original proper-face currents.

## Physical local form

Keep the full rank-three balanced equal-flavor kernel at a positive physical regulator. The pinned closure note supplies the following local form. Write

\[
a=p/v,\qquad t=a^2,\qquad
z_0=1,\quad z_1=t e^u,\quad z_2=a e^w.
\]

The point \((u,w)=(0,0)\) lies strictly inside both one-period annuli. After the common theta-denominator clearing, the exact form is

\[
\Psi_{\boldsymbol\kappa}=
\frac{p(u,w)(u-w)^2}
{f_1(u,w;\kappa_1)f_2(u,w;\kappa_2)}
\frac{du\,dw}{(2\pi i)^2},
\]
\[
f_1=u-\kappa_1 a_0(u,w)(u-w)^2,
\qquad
f_2=(u-w)^2-\kappa_2 b_0(u,w)w^2,
\tag{2}
\]

where all displayed coefficient functions are holomorphic units,

\[
p(0,0)=p_*\ne0,\qquad a_0(0,0)=c\ne0,\qquad b_0(0,0)=1.
\tag{3}
\]

These are the physical germs from equations (17), (23a) of the pinned note. The complete gamma source is in \(p\); no source term is omitted. The proof below depends only on this regular contact germ and its exact continuous branch. It therefore also applies at the rational supporting phase with the prime regulator: the order-\(144Q\) point \(a\), \(Q>5\), separates all contact points in the degree-three multiplier divisor, and the same two physical holonomies lie strictly inside the annuli.

The exact continuous branch at \(\boldsymbol\kappa=(1,1)\) implies

\[
f_2(u,w;1)=f_1(u,w;1)\,h(u,w),
\qquad
h(u,w)=u-2w+O((|u|+|w|)^2).
\tag{4}
\]

Indeed \(\partial_u f_1(0,0;1)=1\), so holomorphic division by \(f_1\) has zero remainder when \(f_2\) vanishes on its branch. The quadratic part of \(f_2\) then determines the displayed linear part of \(h\). This uses the actual continuous branch, rather than a truncated germ.

## Assignment from the original annular filling

Let \(L_i\) denote the original oriented annular two-chain in coordinate \(z_i\), with outer circle \(\mathcal A_i\), so

\[
\partial L_i=\mathcal A_i-p\mathcal A_i.
\]

Choose a sufficiently small \(R>0\), and then a fixed \(M\) large enough compared with the local coefficient bounds, with \(MR^2\ll R\). In the local logarithms define

\[
D_u=\{|u|<MR^2\},\qquad D_w=\{|w|<R\}.
\tag{5}
\]

Their closures lie inside \(L_1,L_2\). Subdivide the actual fillings as

\[
L_1=D_u+E_u,\qquad L_2=D_w+E_w.
\tag{6}
\]

The full annular period current consequently splits by the exact chain identity

\[
(\partial L_1)\times(\partial L_2)
=
(\partial D_u)\times(\partial D_w)
+(\partial D_u)\times(\partial E_w)
+(\partial E_u)\times(\partial D_w)
+(\partial E_u)\times(\partial E_w).
\tag{7}
\]

The first term defines the cell packet

\[
J_D(\boldsymbol\kappa)=
\int_{\partial D_u\times\partial D_w}
\Psi_{\boldsymbol\kappa}.
\tag{8}
\]

This is a specified piece of the original period current. It is not assigned by declaring that every enclosed common zero has unit incidence.

At rank three the full weighted period-and-face identity is

\[
\mathcal I_3=\frac{\mathcal I_1^2}{6}
\left[
\kappa_1\kappa_2 J_{12}
+\kappa_1(1-\kappa_2)J_1
+\kappa_2(1-\kappa_1)J_2
+(1-\kappa_1)(1-\kappa_2)J_\varnothing
\right].
\tag{9}
\]

Use (7) only to refine \(J_{12}\). The three other cells and every original proper-face term in (9) are retained with their original coefficient. The local packet therefore has coefficient \(\kappa_1\kappa_2\), with no change to any complementary current.

## The local germ is zero

For sufficiently small \(\boldsymbol\kappa\), \(f_2\) has no zero in \(|u|\le MR^2\) when \(|w|=R\): its leading factor \((u-w)^2\) is separated from zero there. The first equation has one normal root

\[
u=g_1(w;\kappa_1)=\kappa_1 c w^2+O(w^3).
\tag{10}
\]

Take its ordinary one-variable residue in \(u\). Both its numerator and its remaining \(f_2\) denominator contain \(w^2\), and the quotient denominator has nonzero constant term \(1-\kappa_2\). The resulting one-form is holomorphic for \(|w|\le R\), after decreasing \(R\) if necessary. Hence

\[
\boxed{J_D(\boldsymbol\kappa)=0
\quad\text{as an analytic germ at }\boldsymbol\kappa=0.}
\tag{11}
\]

Equation (11) concerns the complete cell integral. Its common continuation, with every crossed auxiliary divisor and cell-boundary tube included, is identically zero. This conclusion does not replace continuation by direct substitution into singular isolated residues.

## Endpoint tube cancellation

Set \(\kappa_1=1-s\), \(\kappa_2=1\), with \(0<|s|\ll1\). Use the physical normal coordinate

\[
x=f_1(u,w;1),\qquad u=U(x,w).
\tag{12}
\]

Write

\[
V=U-w,\qquad
A=a_0(U,w),\qquad
H=h(U,w),\qquad
P=p(U,w)\partial_xU.
\]

Then (2), (4) become exactly

\[
\Psi_{(1-s,1)}
=
\frac{PV^2}
{[x+sAV^2]\,x\,H}\,
\frac{dx\,dw}{(2\pi i)^2}.
\tag{13}
\]

For \(|w|=R\), the two nearby normal poles are

\[
x=0,\qquad
x=x_s(w)=-s c w^2+O(w^3).
\tag{14}
\]

The other factor \(H=0\) lies at \(u=2w+O(w^2)\), outside the small \(u\)-disk on this tangent circle. The product boundary in (8) encloses both poles in (14). Ordinary one-variable contour deformation in the normal coordinate therefore gives the two tube integrals below, with their signs fixed by the original positive normal circle.

The residue at the physical branch \(x=0\) is

\[
\frac{P(0,w)}{s A(0,w)H(0,w)}\,\frac{dw}{2\pi i}.
\]

Since \(H(0,w)=-2w+O(w^2)\), its complete tangent-circle value is

\[
\boxed{\int_{\Gamma_{\rm branch}}\Psi_{(1-s,1)}
=-\frac{p_*}{2cs}.}
\tag{15}
\]

At the nearby twisted normal pole, \(x_s=-sA_sV_s^2\). Its normal residue is

\[
-\frac{P_s}
{sA_sH_s[1+s\partial_x(AV^2)_s]}\,
\frac{dw}{2\pi i}.
\]

The derivative factor tends to one at \(w=0\), and \(H_s=-2w+O(w^2)\). Thus

\[
\boxed{\int_{\Gamma_{\rm root}}\Psi_{(1-s,1)}
=\frac{p_*}{2cs}.}
\tag{16}
\]

This is exactly the local Grothendieck value in the pinned equation (23c). There is no unspecified finite term in (15) or (16): the only tangent pole in the chosen disk is at \(w=0\), and its residue depends only on the displayed leading coefficients.

For an explicit normal deformation, first choose an inner radius \(r_{\rm in}\ll |c|R^2\). On \(|w|=R\), the disk \(|u|\le r_{\rm in}\) contains neither nearby normal pole and its integral is zero. Enlarging its radius to \(MR^2\), while keeping \(MR^2\ll R\), crosses precisely the two poles in (14). Their tube values (15)–(16) cancel. This is the retained local branch cap needed to accompany the isolated root tube.

Multiplication by the physical factor \(\mathcal I_1^2/6\) and the coefficient \(\kappa_1\kappa_2\) in (9) preserves the exact zero.

## Neighboring twisted root

The cancellation is not confined to the special path \(\kappa_2=1\). For \(\boldsymbol\kappa\) near \((1,1)\), Weierstrass preparation gives

\[
f_1=U_1(u,w)[u-g_1(w)],
\]
\[
f_2=U_2(u,w)[u-g_-(w)][u-g_+(w)],
\tag{17}
\]

where \(U_1,U_2\) are units, and

\[
g_1=O(w^2),\qquad
g_-=(1-\sqrt{\kappa_2})w+O(w^2),\qquad
g_+=(1+\sqrt{\kappa_2})w+O(w^2).
\tag{18}
\]

Use the branch of \(\sqrt{\kappa_2}\) near one. At \(\kappa_2=1\), \(g_-\) is the physical continuous branch. Shrinking the twist neighborhood relative to the fixed \(R\) makes \(g_1,g_-\) lie inside the normal contour on \(|w|=R\), while \(g_+\) remains outside.

Set

\[
\mathcal V(u,w)=
\frac{p(u,w)(u-w)^2}
{U_1(u,w)U_2(u,w)[u-g_+(w)]}.
\]

For generic parameters, the sum of the two normal residues is the exact divided difference

\[
\boxed{\frac{\mathcal V(g_1,w)-\mathcal V(g_-,w)}
{g_1-g_-}\,\frac{dw}{2\pi i}.}
\tag{19}
\]

It extends holomorphically through every equality \(g_1=g_-\) away from \(w=0\). These are precisely the neighboring ordinary twisted roots relevant to this cell.

It also extends through \(w=0\). Write \(g_i=wq_i\) and \(u=wv\). Since \(q_1,q_-\) are close to zero and \(q_+\) is close to two,

\[
\mathcal V(wv,w)=w\,\mathcal T(v,w),
\]

with \(\mathcal T\) holomorphic on a common neighborhood of \(q_1,q_-\). Equation (19) becomes

\[
\frac{\mathcal T(q_1,w)-\mathcal T(q_-,w)}
{q_1-q_-}\,\frac{dw}{2\pi i},
\]

which is holomorphic even where \(q_1=q_-\). Its integral around the complete tangent circle is zero. Therefore

\[
\boxed{
\int_{\Gamma_{\rm root}+\Gamma_{\rm branch}}
\Psi_{\boldsymbol\kappa}=0}
\tag{20}
\]

through the complete local common continuation. If individual tubes meet during a parameter motion, their sum is retained via (19); no isolated-root value is assigned at that meeting.

The calculation evaluates the full local current, not merely the coefficient of its singular twist term.

## Scope of the incidence statement

The cell packet is attached to the original period current by the chain refinement (6)–(9), and its zero germ (11) fixes its completed value. Equations (15)–(20) exhibit an endpoint representative with an explicitly cancelling branch cap. This supplies a concrete example where the positive local Grothendieck orientation does not imply a nonzero original annular-cell weight.

The branch tube is a proper face of the refined local cell. It is not identified here with one particular original \(J_1\) or \(J_2\) in (9). Those original proper-face currents, the other three period cells, and every continuation term belonging to them remain in the exact complement. No coefficient in (9) is discarded because it vanishes at \(\boldsymbol\kappa=\mathbf1\).

The continuous branch exits the local cell through its tangent boundary. Its exterior segment and global incidence are not evaluated. The disk sizes depend on the fixed rank-three physical regulator and local coefficients; no rank-uniform deletion is proved. The calculation also does not establish the original incidence of the basic grid. It gives an exact completed local cancellation at the physical resonant common-zero mechanism, while preserving the rest of the original period-and-face packet.
