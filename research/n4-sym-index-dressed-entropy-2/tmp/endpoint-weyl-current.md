# Weyl transformation at the simultaneous endpoint

Date: 2026-10-28. Seventeenth analytic batch. Status: an exact residue transformation on the regular polar complement, with its complete-current limitation made explicit. No complete endpoint projector, vanishing theorem, or pressure estimate is proved. New derivations await independent review. The exploration entry and the relevant complete-trace input were read; no scan, unchanged proof, or certificate was rerun.

The product of the two vector-pair quotients does cancel the vector and scalar-resultant factors from the local residue density. The surviving numerator is the square of the lower-pair product. Clearing the electric row denominators simultaneously introduces a base stratum. The transformed equations with independent constant targets therefore do not define the original physical proper trace without an additional current transformation.

## Actual row and complete source

Use one original kernel copy of the admitted \((1,2,2)\) contact. Fix its simple middle root at \(\alpha\), and write the lower and upper endpoint roots as
\[
x_1,x_2,\qquad 2\alpha+y_1,2\alpha+y_2.
\]
Keep every other root as a background coordinate. The exact row factorization from [the complete end calculation](genus-two-end-estimate.md) is
\[
A_{x_i}=U_{x_i}\frac{Y(x_i)}{x_i^2},\qquad
A_{y_j}=V_{y_j}\frac{y_j^2}{X(y_j)},
\tag{1}
\]
where the row units include every same-copy and cross-copy interaction and
\[
X(t)=t^2-S_x t+P_x,\qquad
Y(t)=t^2-S_y t+P_y.
\tag{2}
\]
Here \(S_x=x_1+x_2\), \(P_x=x_1x_2\), and similarly for \(y\). The units have the physical limits \(U_{x_i}=1/2\), \(V_{y_j}=2\). They are retained as functions, not frozen at these values in the transformation below.

Put
\[
\Delta_x=x_2-x_1,\qquad \Delta_y=y_2-y_1,\qquad
\mathcal R=X(y_1)X(y_2)=\prod_{i,j}(y_j-x_i).
\tag{3}
\]
On the regular polar complement, the complete physical source has the local factor
\[
\mathcal W_N=\mathcal U\frac{\Delta_x^2\Delta_y^2}{\mathcal R}.
\tag{4}
\]
The original \(\mathcal I_1^{N-1}/N!\), logarithmic coordinate volume, reference change, and every nonsingular gamma factor remain in \(\mathcal U\) and the unchanged remaining coordinate factor.

For the proper trace one must also retain the dynamically elliptic source of [the complete original trace](../work/coherent-bethe-complement.md), or equivalently its target-dependent expression on each original generic fiber. A reference can be chosen at a simple middle root, so none of the four displayed endpoint roots meets its vector theta denominator. In a finite target strip the additional theta factors are regular on the resolved incidence graph. Denote their product with \(\mathcal U\) by \(\mathcal H\). This notation does not assert that their composition with the unresolved rational map is holomorphic at its electric base locus.

The complete Reynolds operation acts on source, gauge coordinates, and target frames together. Its physical source has the vector-square factor in (4). It does not discard the target-dependent source jets.

## Exact input and equation determinant

Use physical equations \(f_i=A_i-1\). Clear the displayed electric denominators by
\[
E_{x_i}=x_i^2f_{x_i}=U_{x_i}Y(x_i)-x_i^2,
\]
\[
E_{y_j}=X(y_j)f_{y_j}=V_{y_j}y_j^2-X(y_j).
\tag{5}
\]
Exchange covariance implies exact divided-difference interpolation
\[
E_{x_i}=a_x+b_xx_i,\qquad E_{y_j}=a_y+b_yy_j.
\tag{6}
\]
For example,
\[
b_x=\frac{E_{x_2}-E_{x_1}}{x_2-x_1},\qquad
a_x=\frac{x_2E_{x_1}-x_1E_{x_2}}{x_2-x_1}.
\tag{7}
\]
The quotients in (7) extend holomorphically across the same-side vector diagonal because their numerators are alternating. The coefficients are holomorphic functions of the two symmetric pairs and all background coordinates. No truncation of the actual theta row units is used.

Set \(e=(a_x,b_x,a_y,b_y)\). The row relation \(f=B e\) has the block determinant
\[
\boxed{\det B=\frac{\Delta_x\Delta_y}{P_x^2\mathcal R}.}
\tag{8}
\]
The symmetric input change has
\[
\boxed{
dx_1\wedge dx_2\wedge dy_1\wedge dy_2
=\frac{dS_x\wedge dP_x\wedge dS_y\wedge dP_y}
{\Delta_x\Delta_y}.}
\tag{9}
\]
Thus the local Grothendieck residue transformation at every regular common zero away from the displayed discriminants and polar divisors gives the transformed numerator
\[
\frac{\mathcal H\Delta_x^2\Delta_y^2}{\mathcal R}
\frac1{\Delta_x\Delta_y}\frac1{\det B}
=\boxed{\mathcal H P_x^2.}
\tag{10}
\]
Equation (10) is a residue transformation, with its transformed cycle and equation frame. It is not a pointwise identity between products of four meromorphic denominator factors.

Each of the four regular \(S_2\times S_2\) lifts gives this same quotient residue after the input and target orientations are transformed together. Their complete sum has the corresponding multiplicity four. The original Weyl normalization remains unchanged; a normalized Reynolds average does not silently delete the multiplicity of the finite pushforward.

For \(M=N/d\) independent kernel copies, the row and input transformations are block diagonal in these displayed endpoint coordinates even though the coefficient functions depend on all copies. Therefore
\[
\boxed{
\text{transformed numerator}
=\mathcal H\prod_{h\in K}P_{x,h}^2,
\qquad \deg(\text{regular finite quotient})=4^M.}
\tag{11}
\]
The remaining independent equations, original SU frame, omitted reference row, and every background variable are retained. Choosing the omitted row at a simple middle root allows all four endpoint rows in each copy to be used in (5).

## The electric base stratum remains

The matrix in (8) is not an invertible holomorphic matrix at the full contact. Consequently the usual local residue transformation on the complement does not identify an arbitrary independent constant-target deformation of \(e\) with the original proper trace.

Indeed, write the original target equations as \(f_i=\eta_i\). Their cleared equations are exactly
\[
E_{x_i}^{\eta}=E_{x_i}-x_i^2\eta_{x_i},\qquad
E_{y_j}^{\eta}=E_{y_j}-X(y_j)\eta_{y_j}.
\tag{12}
\]
The interpolated target corrections in (12) depend on the root coordinates. They are not independent constants in \((a_x,b_x,a_y,b_y)\). At unequal targets they are covariant only when the entire target-label orbit is transformed with the roots. The target-dependent proper-source factors undergo the same transformation.

At \(P_x=P_y=0\), both pairs have a root at zero. The corresponding cleared rows in (5) vanish at that shared root. Their values alone forget the finite ratio between the electric numerator and denominator. That ratio is restored by the ordinary and nested contact graph charts of the end calculation. It is not recovered by the vector quotient alone.

The physical current therefore uses the strict proper-transform assignment of (12), including every chart and face above this base stratum. Replacing it by independent constant targets for \(e\), or by the saturation of the physical ideal without a residue-current law, can change the assigned current. The complement calculation (10) supplies neither replacement.

## Radial discrepancy test

After two genuinely regular normal equations have been eliminated, (10) leaves a source proportional to
\[
P^2\,dS\wedge dP
\tag{13}
\]
in the two remaining symmetric variables. In the secondary chart \(S=Pa\), its input Jacobian gives
\[
P^2\,dS\wedge dP=P^3\,da\wedge dP.
\tag{14}
\]
If the two actual remaining equations have the common radial leading order \(P^2\), dividing their product leaves a possible \(dP/P\) residue. Thus even that positive cubic source power is exactly compatible with a finite nonzero radial current. Establishing the actual target jet is necessary before asserting a vanishing or saturation rule; it cannot be inferred from (14).

The same comparison applies independently in all \(M\) copies. A product of positive source powers does not remove the corresponding product of radial residues. Coupled background and retained soft equations must remain in the residual map.

## Complete-current requirement and stopping point

To turn (11) into the desired projector or bound, a further theorem must evaluate the original zero-target current of the transformed equations (12) over the complete resolved graph. It must retain the target-dependent source, all \(4^M\) Weyl sheets, all independent opening variables, the base faces, and every attached component. It may then compare that complete physical current with a saturated residual deformation, but cannot assume their equality at nonzero target.

No such theorem or complete residual estimate was obtained here. The exact determinant calculation rules out the proposed inference that vector grouping and the visible source zero already delete the simultaneous contact. It leaves a specific residual current, rather than a pressure bound or an independently localized endpoint contribution. Further representation changes are stopped until an actual estimate for that residual current is available.
