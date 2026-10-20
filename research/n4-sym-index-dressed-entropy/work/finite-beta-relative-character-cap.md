# A physical relative cap for the dual character

Date: 2026-10-20. A change of period representative of the actual rank-three Bethe base cluster has a finite, nonzero scalar-capture counterterm. The term is an ordinary normal-crossing residue when the second twist differs from one, extends holomorphically to both twists equal to one, and compensates the change of the selected finite-target residue. The original annular cut realizes this transport by crossing the physical scalar divisor once.

This gives an explicit relative-cycle boundary contribution beyond the holomorphy of the source over the finite Bethe target. It also distinguishes a dual-character weighting of inverse sheets from a complete physical current: the weighting alone omits this cap. The result is local and does not construct the all-rank proper group or estimate its total contribution. The new deductions await independent review.

## Physical local form

Use the full physical kernel and quotient coordinates of [the current-closure note](finite-beta-bethe-current-closure.md). At rank three,

$$
p=e^{-\beta-i\pi/5},\qquad
a=e^{-\delta/2-4\pi i/5},\qquad
t=a^2,\qquad v=p/a,\qquad
\delta=\frac{\beta}{9},\qquad \beta=\frac{\pi}{\sqrt{15}}.
\tag{1}
$$

The calculation also applies to the nearby positive regulator values for which the same local units remain nonzero. At the actual scalar cluster put

$$
z_0=1,\qquad z_1=te^u,\qquad z_2=ae^w.
\tag{2}
$$

Retain the normalized two-form

$$
\Omega=\mathcal W(z_1,z_2)
\frac{d\log z_1\wedge d\log z_2}{(2\pi i)^2}.
$$

The exact local factorizations are

$$
\begin{aligned}
\Omega&=\frac{H(u,w)}u\,\frac{du\wedge dw}{(2\pi i)^2},\\
A_1&=a_0(u,w)\frac{(u-w)^2}{u},\\
A_2&=b_0(u,w)\frac{w^2}{(u-w)^2},
\end{aligned}
\tag{3}
$$
$$
H(0,0)=H_0\ne0,\qquad
a_0(0,0)=c\ne0,\qquad
b_0(0,0)=1,\qquad
\partial_wb_0(0,0)=-2c.
\tag{4}
$$

These are factorizations of the full gamma/theta expressions. The last identity follows from the actual continuous Bethe branch; it is equation (23b) of the current-closure note. In its notation \(H_0=p_0(0,0)\).

Define

$$
\Psi_{\boldsymbol\kappa}
=\frac{\Omega}{(1-\kappa_1A_1)(1-\kappa_2A_2)},
\qquad
\Phi_{\kappa_2}=\frac{\Omega}{1-\kappa_2A_2}.
\tag{5}
$$

Let \(T_1\) replace \(z_1\) by \(pz_1\). The exact physical period identities give \(T_1^*\Omega=A_1\Omega\) and \(T_1^*A_i=A_i\). Therefore

$$
\boxed{
T_1^*\Psi_{\boldsymbol\kappa}
-\kappa_1^{-1}\Psi_{\boldsymbol\kappa}
=-\kappa_1^{-1}\Phi_{\kappa_2}.
}
\tag{6}
$$

At an ordinary finite-target residue, or a complete local residue on the resolved finite-target chart, the right side has one denominator fewer and no source pole. Its top residue there is zero. Thus the residue weight transforms by the expected character \(\kappa_1^{-1}\). Equation (6) also identifies exactly where this argument fails on a relative boundary: the partial form \(\Phi_{\kappa_2}\) can retain a physical source pole.

## Scalar capture

Take the residue of the partial form on the actual scalar divisor \(u=0\). For \(w\ne0\), equation (3) gives \(A_2(0,w)=b_0(0,w)\), so

$$
\operatorname{Res}_{u=0}\Phi_{\kappa_2}
=
\frac{H(0,w)}{1-\kappa_2b_0(0,w)}
\frac{dw}{2\pi i}.
\tag{7}
$$

By (4), there is a unique holomorphic function \(w_c(\kappa_2)\) near \(\kappa_2=1\) with

$$
b_0(0,w_c(\kappa_2))=\kappa_2^{-1},
\qquad
w_c(\kappa_2)=\frac{\kappa_2-1}{2c}
+O((\kappa_2-1)^2).
\tag{8}
$$

The resulting iterated residue is

$$
\boxed{
C(\kappa_2)
=-\frac{H(0,w_c(\kappa_2))}
{\kappa_2\,\partial_w b_0(0,w_c(\kappa_2))},
\qquad
C(1)=\frac{H_0}{2c}=:C_0\ne0.
}
\tag{9}
$$

This is a holomorphic function of \(\kappa_2\) near one. It is not restricted to the special slice \(\kappa_2=1\).

For \(\kappa_2\ne1\) sufficiently close to one, the point

$$
x_c(\kappa_2)=(u,w)=(0,w_c(\kappa_2))
\tag{10}
$$

has \(w_c\ne0\). The two divisors \(u=0\) and \(1-\kappa_2A_2=0\) meet transversely there. Thus (9) is the ordinary Leray residue on the small positively oriented torus around these two divisors. Its order of capture is fixed: first the physical scalar divisor, then the remaining Bethe denominator.

At this point \(A_1\) has a pole. In the original full form \(\Psi_{\boldsymbol\kappa}\), the factor \(1-\kappa_1A_1\) cancels the scalar pole, so its local two-dimensional residue on this capture torus is zero. Multiplication by \(A_1\), which occurs in \(T_1^*\Psi\), restores that pole. Equation (6) gives its exact coefficient:

$$
\boxed{
\operatorname{Res}_{x_c}
T_1^*\Psi_{\boldsymbol\kappa}
=-\kappa_1^{-1}C(\kappa_2),
\qquad
\operatorname{Res}_{x_c}\Psi_{\boldsymbol\kappa}=0.
}
\tag{11}
$$

The orientation in (11) is the scalar-first Leray orientation used in (7). Reversing the cut motion reverses both the capture orientation and this signed contribution.

## Location of the boundary

The capture point lies over

$$
A_1=\infty,\qquad A_2=\kappa_2^{-1}.
\tag{12}
$$

It therefore lies outside the region addressed by [finite-target source regularity](finite-beta-finite-target-regularity.md), even though its limit is the same unresolved base cluster as a finite-target branch.

The weighted chart makes the distinction explicit. Set

$$
u=w^2q.
$$

With the \(dq\wedge dw\) orientation, (3) becomes

$$
\Omega
=\frac{H(w^2q,w)}q
\frac{dq\wedge dw}{(2\pi i)^2},
\qquad
A_1=\frac cq+O(w),
\qquad
1-A_2=2w(c-q)+O(w^2).
\tag{13}
$$

The finite-target region has \(q\ne0,\infty\), where the physical source is holomorphic. The scalar capture approaches \(q=0\). The physical source has a pole there, consistent with \(A_1=\infty\). In particular, the local regularity theorem does not assert that this boundary source is holomorphic.

On the special slice \(\kappa_2=1\), the leading form of the partial current is

$$
\Phi_1
=
\left[\frac{H_0}{2q(c-q)}+O(w)\right]
\frac{dq\wedge dw}{w(2\pi i)^2}.
\tag{14}
$$

Here the expansion is taken on fixed small \(q\)-circles avoiding \(q=c\). Its scalar-capture residue at \(q=0\) is \(C_0\). The value at the coalesced point is assigned by the holomorphic continuation (9) of the normal-crossing capture, not by an arbitrary choice of a residue order at the unresolved common zero.

## Actual period cut

Start with the physical one-period product cell

$$
|p|<|z_1|<1,\qquad |p|<|z_2|<1.
$$

Keep the second coordinate cut fixed and move the first outer radius from \(1\) to

$$
\rho=e^{-3\delta/2}.
\tag{15}
$$

The new first-coordinate cell is \(|p|\rho<|z_1|<\rho\). Since \(\rho<|t|\), the representative \(z_1=t\) leaves through the outer face and \(z_1=pt\) enters through the inner face. The same statement holds for sufficiently small neighborhoods of these representatives. The first radial wall crosses the physical scalar divisor \(z_1=t\) once. Its local capture multiplicity is therefore one, with the sign determined by the direction of the wall motion.

This is an actual change of the physical period cut. It is not a declaration that the original gauge contour can cross the scalar divisor without a residue. The swept wall and its scalar-capture boundary are retained. Further global pieces crossed by the deformation are outside the local calculation.

The inversion partner from [continuous-branch grouping](finite-beta-continuous-branch-grouping.md) is

$$
J(t,a)=(p/t,v).
\tag{16}
$$

Its first coordinate remains in both cells. Indeed,

$$
|p|\rho<|p/t|<\rho
$$

follows from \(\beta>5\delta/2\), which holds at \(\delta=\beta/9\). Thus this particular cut change moves the scalar representative while leaving its specified inversion partner in place.

The local relative-chain interpretation of (6) is now concrete. On the finite-target face of the swept cell, the source transport supplies the character \(\kappa_1^{-1}\). On the physical scalar face, the remaining denominator is \(1-\kappa_2A_2\), and its small linking torus is precisely the capture torus in (10)–(11). The latter has unit incidence because the scalar wall is crossed once. Omitting it would change the relative current.

For \(\kappa_2\ne1\), this can be checked entirely in the normal-crossing coordinates \(u\) and \(v=1-\kappa_2A_2\). Localize the second face to a small \(v\)-circle. Sweeping the first cut across \(u=0\) then adds the product of that circle with the small \(u\)-circle once, by the one-variable residue theorem. This is the specified scalar-first relative chain; it does not assign a multiplicity to an arbitrary separately selected inverse group.

## Compensation with the partner

On the slice \(\kappa_2=1\), the isolated resolved finite-target residue of the scalar cluster is

$$
R_*(\kappa_1,1)=\frac{C_0}{1-\kappa_1}.
\tag{17}
$$

This is equation (23c) of the current-closure note. Its inversion partner has residue \(-R_*(\kappa_1,1)\), exactly, by equations (40)–(42) of the continuous-branch grouping note.

Moving only the scalar representative through its period changes the finite-target term to \(\kappa_1^{-1}R_*\). If the scalar cap is omitted, the two represented finite-target terms therefore leave

$$
\kappa_1^{-1}R_*-R_*
=\frac{C_0}{\kappa_1}.
\tag{18}
$$

The capture term (11) supplies exactly the missing compensation:

$$
\boxed{
\kappa_1^{-1}R_*-R_*
-\kappa_1^{-1}C_0=0.
}
\tag{19}
$$

This is a finite physical boundary counterterm, not a new pole in the complete local group. The character factor differs from one by \(O(\kappa_1-1)\), but it multiplies a selected residue of order \((\kappa_1-1)^{-1}\). Their product has the nonzero limit \(C_0\).

Moreover, the capture itself is jointly holomorphic:

$$
B_{\mathrm{cap}}(\kappa_1,\kappa_2)
=-\kappa_1^{-1}C(\kappa_2),
\qquad
B_{\mathrm{cap}}(1,1)=-C_0\ne0.
\tag{20}
$$

For sufficiently small independent circles about \((1,1)\), Cauchy's formula gives

$$
\boxed{
\frac1{(2\pi i)^2}
\oint\!\oint
\frac{B_{\mathrm{cap}}(\kappa_1,\kappa_2)}
{(\kappa_1-1)(\kappa_2-1)}
\,d\kappa_1\,d\kappa_2
=-C_0.
}
\tag{21}
$$

Thus averaging the twists does not remove this selected residue-transport correction. This does not contradict the vanishing proper-face averages in [compact twist averaging](finite-beta-compact-twist-average.md). Those are direct compact-current terms with their prescribed coefficients. Equation (21) concerns a boundary contribution introduced when one changes a period cut and its inverse-sheet representatives; the complete transport retains compensating terms as in (19).

## Dual character and relative cell

There is a simple chain calculation explaining why character weighting alone does not select an analytic family of caps. It concerns the minimal flat extension of the residue character to an elliptic coordinate; the physical source away from its Bethe fiber is not assumed to be a closed form with this constant character.

Let \(A\) denote the physical angular loop and \(B\) the \(p\)-period loop of an elliptic coordinate. At the fiber \(A_i=\kappa^{-1}\), the source period character is \(\kappa^{-1}\), so its dual has holonomies

$$
\rho(A)=1,\qquad \rho(B)=\kappa.
\tag{22}
$$

The cellular complex of the torus with these dual coefficients has one vertex, edges \(e_A,e_B\), and an oriented face \(e_{AB}\). With a fixed compatible orientation its boundary maps are

$$
\boxed{
\partial e_A=0,\qquad
\partial e_B=(\kappa-1)e_0,\qquad
\partial e_{AB}=(1-\kappa)e_A.
}
\tag{23}
$$

For \(\kappa\ne1\), this complex is acyclic. In the relative pair obtained by retaining the \(A\)-loop as boundary, the fundamental cell has boundary \((1-\kappa)A\). Filling the unit \(A\)-cycle by that cell requires

$$
\frac{e_{AB}}{1-\kappa}.
\tag{24}
$$

Over the local analytic ring \(\mathbb C\{\kappa-1\}\), the class of \(e_A\) is a nonzero torsion class annihilated by \(\kappa-1\). It cannot be filled by a coefficient holomorphic at the resonance. This calculation does not prohibit an analytic residue-completed period. It shows why such a completion must retain additional relative data instead of inferring an analytic cap from the dual character alone.

For \(d\) coordinates the product cell complex is the Koszul complex

$$
\partial=\sum_{i=1}^d(\kappa_i-1)\,\iota_{e_{B_i}}
$$

tensored with the exterior algebra of the \(A\)-edges. The physical class \(e_{A_1}\wedge\cdots\wedge e_{A_d}\) is annihilated by every \(\kappa_i-1\). Its analytic module is supported at the joint resonance, rather than furnishing a locally free family of absolute twisted homology classes.

Equations (9)–(21) exhibit the corresponding issue inside the actual physical kernel: a relative scalar boundary carries a nonzero finite term. The calculation determines its incidence and its compensating role for one concrete cut change. Constructing the complete proper inverse group in arbitrary rank still requires all such boundaries and the source gluing on that group.

The [Poincaré trace-family construction](finite-beta-poincare-trace-family.md) treats source gluing separately and gives a positive holomorphic-frame result over a finite map to a Stein target neighborhood. That result does not assert that the physical relative cap disappears. The [basic cut comparison](finite-beta-basic-cut-comparison.md) treats quantitative separation for the basic orbit and the effect of retaining or omitting the capture above.
