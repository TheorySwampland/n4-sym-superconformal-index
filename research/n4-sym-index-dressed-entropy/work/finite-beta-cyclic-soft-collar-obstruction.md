# Boundary and source test for a cyclic soft collar

Date: 2026-10-22. The available hard tube, radial quartic, common cyclic symmetry, and proper theta coefficient model do not by themselves construct a quantitative common support for retained wall modes. Two explicit local calculations identify the missing input. A complete local critical group can retain an inverse angular-locking coefficient in its physical-source analogue. Separately, even a cubic gradient model with a uniformly invertible hard Hessian can have exponentially large soft multiplicity after elimination.

These are obstruction examples for proposed general arguments, not counterexamples to the actual Bethe trace. The actual source is highly constrained, and its first invariant angular jet is now a concrete place to test an additional cancellation. No common physical isolating collar is proved here. The deductions await independent review.

## Actual interface

The [sublinear soft-set construction](finite-beta-cyclic-sublinear-soft-set.md) retains a transpose-invariant set of characters and gives a complementary determinant product of logarithmic size \(O(k\log k)\). The contemplated retained dimension and source radius obey

$$
D\le C\sqrt{k}\log k,\qquad DH=O(k),\qquad
\rho_k\ge \exp[-C(H+\log^2(k+1))].
\tag{1}
$$

Here \(D\) denotes retained dimension, while the order of a selected cyclic character will be denoted \(d\). A prospective source-jet budget \(J=O(kr)\), for \(r\) retained pairs, has acceptable size in the remaining wall region, as explained in the [single-pair source calculation](finite-beta-wall-single-mode-toric-trace.md). These quantitative statements concern the hard graph and the source before localizing the remaining target.

The [actual quartic calculation](finite-beta-wall-soft-quartic.md) supplies a nonzero radial quartic at the specified deep-wall crossings. The [exact vertex formula](finite-beta-cyclic-soft-mode-vertex.md) retains every mixed momentum-conserving interaction. The actual symmetry of several pairs is one common cyclic group.

The [theta coefficient model](finite-beta-theta-coefficient-source-class.md) already supplies a proper marked zero scheme, a globally injective auxiliary multiplication block, the complete physical source transport, and extension across finite-target contact. Its auxiliary infinity is empty. The remaining issue is the support of the particular packet group and the norm of its full class there. Properness of the entire marked zero scheme does not say that the connected piece reached from a packet remains within the hard tube.

## A balanced torus is not a closing boundary

Consider the invariant radial potential

$$
V_0(x,y)=\mu xy+\beta x^2y^2,\qquad \beta\ne0.
\tag{2}
$$

On a balanced torus \(|x|=|y|=\rho\), the quartic gradient can dominate a sufficiently small mass. At \(\mu=0\), however, both coordinate axes are critical. At \(\mu\ne0\), the critical set contains

$$
xy=-\frac{\mu}{2\beta}.
\tag{3}
$$

Its local pieces run to the side boundary of a polydisk. Consequently a distinguished torus avoiding the target zero set does not give an isolating boundary for the whole critical group.

Declaring the axis ends to be a relative boundary is an additional operation on the source class. If \(A\) is the added boundary, a relative representative requires its restriction to \(A\) to be exact, together with a specified primitive and compatible overlap data. In a mapping-cone notation this is a pair \((\alpha,\eta)\) satisfying \(D\alpha=0\) and \(\iota^*\alpha=D\eta\). The boundary primitive contributes to the proper pairing. It cannot be omitted merely because an axis has become a toric divisor.

## An exact complete-group residue

Add the first symmetric locking term and set the mass to zero:

$$
V(x,y)=\beta x^2y^2+\gamma(x^d+y^d),
\qquad d>4,\quad \beta\gamma\ne0.
\tag{4}
$$

This potential has the common \(C_d\) action \((x,y)\mapsto(\zeta x,\zeta^{-1}y)\) and inversion \((x,y)\mapsto(y,x)\). Put

$$
F=\partial_xV=2\beta xy^2+d\gamma x^{d-1},\qquad
G=\partial_yV=2\beta x^2y+d\gamma y^{d-1},
$$
$$
t=xy,\qquad a=\frac{d\gamma}{2\beta},\qquad
\mathcal A=\mathbb C\{x,y\}/(F,G).
\tag{5}
$$

The origin is isolated. Its local intersection multiplicity follows by factoring the two targets:

$$
\begin{aligned}
\dim\mathcal A
&=I_0\bigl(x(y^2+ax^{d-2}),y(x^2+ay^{d-2})\bigr)\\
&=1+(d-2)+(d-2)+4=2d+1.
\end{aligned}
\tag{6}
$$

The final summand is four because the initial terms \(y^2,x^2\) have no common projective zero. In the local algebra,

$$
xy^2=-ax^{d-1},\qquad x^2y=-ay^{d-1},
$$
$$
t^3=a^2t^{d-1},\qquad
t^3=0,\qquad
x^d=y^d=-\frac{t^2}{a}.
\tag{7}
$$

The implication \(t^3=0\) uses that \(1-a^2t^{d-4}\) is a unit in the local ring. Direct differentiation then gives

$$
\begin{aligned}
\det\operatorname{Hess}V
={}&-12\beta^2t^2
+2\beta d(d-1)\gamma(x^d+y^d)
+d^2(d-1)^2\gamma^2t^{d-2}\\
={}&-4(2d+1)\beta^2t^2\quad\text{in }\mathcal A.
\end{aligned}
\tag{8}
$$

Normalize the local Grothendieck residue by \((2\pi i)^{-2}\) and the target order \(F,G\). The Hessian residue equals the local multiplicity. This standard normalization is, for example, equation \(2.10\) in [Varchenko's critical-set paper](https://armj.math.stonybrook.edu/html-articles/Files-2015-2024/15-20/). Equations (6)--(8) prove

$$
\boxed{
\operatorname{Res}_0\frac{t^2\,dx\wedge dy}{FG}
=-\frac1{4\beta^2},\qquad
\operatorname{Res}_0\frac{x^d\,dx\wedge dy}{FG}
=\operatorname{Res}_0\frac{y^d\,dx\wedge dy}{FG}
=\frac1{2d\beta\gamma}.
}
\tag{9}
$$

This residue is the trace of the complete origin group, of multiplicity \(2d+1\). Under a small mass or target perturbation it is the sum over every nearby branch in that group. Thus the inverse \(gamma\) is not caused by omitting nearby radial companions.

Every bounded boundary enclosing the origin meets the \(x\)-axis. At such a point,

$$
(F(x,0),G(x,0))=(d\gamma x^{d-1},0).
\tag{10}
$$

If the boundary lies in \(|x|,|y|\le R_0\), its target gap is at most \(d|\gamma|R_0^{d-1}\). A radial coefficient bounded below cannot improve this estimate. Taking an arbitrarily flat \(gamma\), such as \(e^{-e^k}\), is compatible with uniform analytic upper bounds but defeats the target-gap and residue bounds under consideration. No such flatness is asserted for the actual physical locking coefficient.

## A concrete invariant-source test

The invariant ring is generated by \(t=xy,X=x^d,Y=y^d\). Equations (7) give

$$
\mathcal A^{C_d}\simeq\mathbb C[t]/(t^3),\qquad
X=Y=-t^2/a.
\tag{11}
$$

The equality of dimensions here also follows from (9): \(t^2\ne0\), so the three displayed classes are independent. For an invariant holomorphic source, write its only potentially surviving terms as

$$
\Sigma=s_0+s_1t+s_2t^2+s_X X+s_Y Y+\text{higher invariant monomials}.
\tag{12}
$$

All higher invariant monomials vanish in (11). For \(d\ge7\),

$$
\boxed{
\operatorname{Res}_0\frac{\Sigma\,dx\wedge dy}{FG}
=-\frac{s_2}{4\beta^2}
+\frac{s_X+s_Y}{2d\beta\gamma}.
}
\tag{13}
$$

Here the constant and \(t\) residues vanish. There are low-order exceptions, so that vanishing must not be asserted for all \(d>4\). With \(R_j=\operatorname{Res}_0[t^j/(FG)]\), the complete values are

| Character order | \(R_0\) | \(R_1\) | \(R_2\) |
| --- | --- | --- | --- |
| \(d=5\) | \(-a^4/(4\beta^2)\) | \(-a^2/(4\beta^2)\) | \(-1/(4\beta^2)\) |
| \(d=6\) | \(-a^2/(4\beta^2)\) | (0) | \(-1/(4\beta^2)\) |
| \(d\ge7\) | (0) | (0) | \(-1/(4\beta^2)\) |

For a direct verification, the other critical points have

$$
t^{d-4}=a^{-2},\qquad x^d=y^d=-t^2/a,
\qquad \det\operatorname{Hess}V=4\beta^2d(d-4)t^2.
\tag{14}
$$

There are \(d\) such points for each of the \(d-4\) values of \(t\). The leading target forms are \(d\gamma x^{d-1},d\gamma y^{d-1}\), so there is no common target zero at infinity. The Euler--Jacobi residue vanishing in numerator degree below \(2d-4\) gives

$$
R_j=-\frac1{4\beta^2(d-4)}
\sum_{t^{d-4}=a^{-2}}t^{j-2},\qquad j=0,1,2.
\tag{15}
$$

The root-of-unity sum proves the table. The polynomial global residue and its compactification are discussed in [Cattani--Dickenstein--Sturmfels, *Residues and Resultants*](https://arxiv.org/html/alg-geom/9702001v1).

The same calculation identifies the cap that would be needed to remove the pole in (9). The sum of the \(x^d\)-source residues at all the outer points is

$$
\sum_{\text{outer}}\frac{x^d}{\det\operatorname{Hess}V}
=-\frac1{2d\beta\gamma}.
\tag{15a}
$$

Thus the complete global residue vanishes, while the local group and its complementary cap each have opposite \(gamma^{-1}\) poles. The outer points have \(|x|=|y|=|a|^{-1/(d-4)}\). As \(gamma\to0\), they leave every bounded affine neighborhood. A compactification contains the required cancellation, but obtaining a mild norm for a local relative cap is additional information. Properness alone does not give it.

Equation (13) identifies a possible physical escape from the obstruction. It is enough in this model to prove a quantitative divisibility or controlled ratio for

$$
s_X+s_Y\quad\text{relative to}\quad\gamma.
\tag{16}
$$

It is not necessary to divide each individual source coefficient separately. In inversion-symmetric frames the two source coefficients agree, so inversion alone does not make their sum vanish. The test concerns the source after the actual hard graph, its determinant, the target-unit homotopy, and the complete period transport have been included.

The coefficient-source identity

$$
\overline U_e=\int_0^1d\operatorname{Nm}_D(B-tF)[e],dt,
\qquad \operatorname{Nm}_D(B-F)=\operatorname{Nm}_D(B),
\tag{17}
$$

is an actual constraint and may be relevant to (16). No derivation of (16) from (17) is currently available. The source shift equation by itself fixes noninvariant character sectors; the degree-\(d\) invariant sector is in the cyclic difference operator's kernel. Thus the shift equation alone does not force the required angular divisibility.

## Cubic equations do not bound the soft jet order

There is a separate issue from the size of \(gamma\). Let \(u_1=x,v_1=y\), and introduce \(u_i,v_i\) for \(2\le i\le M\), multipliers \(\lambda_i,\eta_i\) for \(1\le i<M\), and two variables \(s,t_0\). Consider the cubic polynomial potential

$$
\begin{aligned}
\Phi={}&-s t_0+sxy+\beta t_0xy\\
&+\sum_{i=1}^{M-1}\lambda_i(u_{i+1}-u_i^2)
+\sum_{i=1}^{M-1}\eta_i(v_{i+1}-v_i^2)
+\gamma(u_M^2+v_M^2).
\end{aligned}
\tag{18}
$$

At the origin the Hessian on every variable except \(x,y\) is invertible. It consists of constant multiplier-pair blocks, the \((s,t_0)\) block, and a bounded terminal diagonal correction when \(|\gamma|\le1\). Its inverse is bounded independently of \(M\).

The exact hard equations give

$$
u_i=x^{2^{i-1}},\qquad v_i=y^{2^{i-1}},\qquad
t_0=xy,\qquad s=\beta xy.
\tag{19}
$$

The remaining multipliers are obtained by a bounded backward recursion on a fixed smaller disk. Hence the actual Schur-reduced potential is exactly

$$
\boxed{
\Phi_{\rm red}=\beta x^2y^2+\gamma(x^{2^M}+y^{2^M}).
}
\tag{20}
$$

The original dimension is \(4M\), the original potential degree is three, the retained dimension is two, and the origin multiplicity after elimination is \(2^{M+1}+1\). The hard analytic radius can be chosen independent of \(M\). This explicitly separates regular hard elimination from a degree bound for the retained germ.

The example can preserve the same kind of cyclic and inversion symmetry. Take \(k=2^b\), \(M\ge b\), and assign charges \(2^{i-1},-2^{i-1}\) to \(u_i,v_i\), charges \(-2^i,2^i\) to \(\lambda_i,\eta_i\), and zero charges to \(s,t_0\). Every term in (18) is \(C_k\)-invariant because \(k\mid2^M\). Inversion exchanges the two chains. Choosing \(M=\Theta(k)\) leaves dimension \(O(k)\), with only one retained pair, but the first locking degree is exponential in \(k\).

Thus a generic cubic degree bound in \(O(k)\) variables permits exponential post-elimination order even with perfect hard conditioning and nonzero radial quartic. A generic effective Łojasiewicz or Bézout estimate cannot be silently replaced by order \(O(kr)\). If one instead applies such a bound directly in retained dimension \(D\), its degree must be a bound for the actual eliminated germ, which is precisely the quantity not supplied by the original cubic presentation.

## What a successful common support must add

The proper theta model makes a global alternative meaningful, but its source line of degree \(4N-3\) and geometric budget at most \(86^N\) do not identify the local packet projection. A projector to one proper component can require high-order local data, and a connected physical component can leave the region where the hard source norm is known. The nonphysical marked component carries zero transported class, but that fact does not trivialize an arbitrary relative boundary of a physical component.

There are three concrete routes that remain compatible with these calculations:

* Prove a quantitative actual locking and mixed-resonance estimate that closes the retained support within the hard tube, with target vanishing order and source order \(O(kr)\).
* Prove a physical source identity that cancels the residue obstruction. In the first single-pair model the test is (16), including the complete source transport. A coupled version would constrain the corresponding invariant local algebra.
* Construct a complete-component relative class in the proper coefficient model, including the boundary primitive and its norm, and prove that all of its nonzero physical contribution lies in a region with the required subquadratic source bound.

The first two do not require estimating every individual locking coefficient if the relevant invariant residue or source ideal can be controlled directly. The third does not require local isolation, but it does require an actual relative cap. No generic compactness, low-degree presentation, or balanced radial torus supplies any of these missing statements.
