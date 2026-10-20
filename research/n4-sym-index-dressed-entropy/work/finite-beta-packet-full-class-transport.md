# Full physical class transport at a packet collision

Date: 2026-10-20. The complementary Koszul map in [the collision quotient](finite-beta-packet-collision-quotient.md) transports the actual physical cocycle, including every lower Dolbeault component. The required preimage is explicit. A compactly supported period-gauge homotopy then makes that cocycle holomorphic in a collision chart, where its finite squared-coordinate quotient is smooth. No additional collision correction is produced by this transport.

The source unit from changing \(1-A_i\) to \(\log A_i\) is part of the transported source. Its value on the reduced fiber is insufficient for a first-normal calculation. This note gives that unit and its first jet, as well as the transition homotopies that must accompany a chartwise calculation. It does not identify an unrelated meromorphic scalar reference with the physical class.

## Convention

Let \(Y\) be a complex manifold of dimension \(n\), and let \(F=(F_1,\ldots,F_n)^T\) be holomorphic. Write

$$
\mathcal K(F)=
\left(\bigwedge^\bullet\mathcal O_Y^n,\delta_F\right),
\qquad
\deg e_i=-1,\qquad
\delta_F e_i=F_i.
\tag{1}
$$

On its Dolbeault resolution use

$$
D_F=\bar\partial+(-1)^q\delta_F
\tag{2}
$$

on Dolbeault degree \(q\), with the associated total graded product. A holomorphic canonical form is treated as the coefficient in \(K_Y\otimes\mathcal K(F)\).

For a smooth column vector \(\rho\), put

$$
R_\rho=\sum_i\rho_i e_i,\qquad
\alpha_F(\Omega,\rho)=
\Omega\exp[-D_FR_\rho]
=
\Omega e^{-\rho^TF}
\exp\!\left[-\sum_i(\bar\partial\rho_i)e_i\right].
\tag{3}
$$

The exterior part of the exponential is finite. Formula (3) is \(D_F\)-closed whenever \(\Omega\) is holomorphic. In this convention the logarithmic Koszul generators carry the minus sign displayed in (3). Equivalently, replacing the target and its generators by their negatives gives the plus-sign version.

The local physical source is holomorphic in the finite-target collision charts under consideration, as required by [the global physical construction](finite-beta-global-koszul-trace.md). A proper numerical trace below means localization in the complete compatible fiber group. A chart alone, without its boundary or transition data, does not define such a number.

## Arbitrary matrix transport

Suppose

$$
G=A F
\tag{4}
$$

for a holomorphic \(n\times n\) matrix \(A\), which need not be invertible. There is a complementary map

$$
\mathcal C_A:\mathcal K(F)\longrightarrow\mathcal K(G).
\tag{5}
$$

Where \(A\) is invertible, its degree-\(-j\) part is

$$
\mathcal C_A^{(-j)}
=\det(A)\,\bigwedge\nolimits^j A^{-T}.
\tag{6}
$$

Every matrix entry in (6) is a signed complementary minor of \(A\), so (6) defines a holomorphic map even at \(\det A=0\). For example,

$$
\mathcal C_A(1)=\det A,\qquad
\mathcal C_A(e_{F,j})
=\det A\sum_i(A^{-1})_{ji}e_{G,i},
\qquad
\mathcal C_A(e_{F,1}\cdots e_{F,n})
=e_{G,1}\cdots e_{G,n}.
\tag{7}
$$

The identities

$$
D_G\mathcal C_A=\mathcal C_A D_F,
\qquad
\mathcal C_B\mathcal C_A=\mathcal C_{BA}
\tag{8}
$$

follow first for invertible matrices and then as polynomial identities in their entries. The first identity also uses \(\bar\partial A=0\). In particular, the highest negative component is the identity, so this comparison preserves the compact top-component integral that defines the proper trace. It requires neither a regular sequence nor a reduced zero scheme.

Suppose the source has the stronger divisibility

$$
\Omega_G=\det(A)\Omega_F
\tag{9}
$$

with \(\Omega_F\) holomorphic. Set

$$
\rho_F=A^T\rho_G.
\tag{10}
$$

Then the complete cocycle identity is

$$
\boxed{
\alpha_G(\Omega_G,\rho_G)
=
\mathcal C_A\,
\alpha_F(\Omega_F,A^T\rho_G).
}
\tag{11}
$$

Indeed, \(\rho_F^TF=\rho_G^TG\) and
\(\bar\partial\rho_F=A^T\bar\partial\rho_G\). For invertible \(A\), substituting (6) in every exterior component of (3) proves (11). The resulting identities are polynomial in \(A\), and therefore remain true at its singular locus. Thus (11) proves actual whole-cocycle membership in the image, rather than only divisibility of the degree-zero restriction.

For a diagonal matrix \(A=\operatorname{diag}(a_i)\), (6) is the particularly simple map

$$
e_I\longmapsto\left(\prod_{i\notin I}a_i\right)e_I.
\tag{12}
$$

No inverse of a vanishing \(a_i\) occurs in (11) or (12).

## Physical logarithmic source

Distinguish the physical Bethe multipliers \(\mathcal A_i\) from the matrix in (4). On a finite-target neighborhood of \(\mathcal A_i=1\), put

$$
f_i=1-\mathcal A_i,\qquad
\ell_i=\log\mathcal A_i,\qquad
g_i=\frac{\ell_i}{1-e^{\ell_i}}.
\tag{13}
$$

The functions \(g_i\) are holomorphic units there. The physical cocycle in the original \(f\)-complex is

$$
\alpha_f=
\Omega e^{-\rho^T\ell}
\exp\!\left[-\sum_i g_i(\bar\partial\rho_i)e_{f,i}\right].
\tag{14}
$$

Since \(\ell=\operatorname{diag}(g_i)f\), its exact image under the complementary map is

$$
\boxed{
\alpha_\ell=
\alpha_\ell(\Omega_\ell,\rho),\qquad
\Omega_\ell=
\left(\prod_i\frac{\ell_i}{1-e^{\ell_i}}\right)\Omega.
}
\tag{15}
$$

In particular, preserving the proper trace when changing targets requires the source in (15). Keeping \(\Omega\) alone would discard the target-change factor.

If a constant invertible matrix \(B\) forms the independent pair sums, pair differences, and invariant remaining logarithms,

$$
G=B\ell,
\tag{16}
$$

then

$$
\boxed{
\Omega_G=\det(B)
\left(\prod_i\frac{\ell_i}{1-e^{\ell_i}}\right)\Omega,
\qquad
\rho_G=B^{-T}\rho.
}
\tag{17}
$$

Both assertions are whole-cocycle equalities under (8), not just equalities on the Bethe fiber. Fixed determinants from source-coordinate changes must also remain in the coefficient of the canonical differential. Formula (17) uses the originally chosen \(n\) independent physical equations; changing that independent target basis is another explicit matrix transformation.

The first-normal unit is

$$
\prod_i\frac{\ell_i}{1-e^{\ell_i}}
=(-1)^n
\left[
1-\frac12\sum_i\ell_i+O(\ell^2)
\right].
\tag{18}
$$

For example, if in a fixed local normal coordinate \(h\)

$$
\ell_i=h\,a_i(q)+O(h^2),\qquad
\Omega=(\omega_0(q)+h\omega_1(q)+O(h^2))\,dh\wedge dq,
\tag{19}
$$

then the source in (17) has coefficients

$$
\begin{aligned}
\omega_{G,0}
&=\det(B)(-1)^n\omega_0,\\
\omega_{G,1}
&=\det(B)(-1)^n
\left[
\omega_1-\frac12\left(\sum_i a_i\right)\omega_0
\right].
\end{aligned}
\tag{20}
$$

This is the unit correction in the same source coordinates. A later elimination of regular equations has its own Jacobian and its derivative; both must be included in the final normal source. Equation (20) does not replace those terms. In particular, a first-jet calculation must transport the source and target together.

## Period-gauge homotopy

Let \(\rho_t=\rho_0+t\sigma\), with the holomorphic target and source held fixed. Differentiating (3) gives

$$
\frac{d}{dt}\alpha_F(\Omega,\rho_t)
=
D_F\left[
-R_\sigma\alpha_F(\Omega,\rho_t)
\right].
\tag{21}
$$

Consequently

$$
\boxed{
\alpha_F(\Omega,\rho_1)-\alpha_F(\Omega,\rho_0)
=D_F H_F,\qquad
H_F=-\int_0^1R_\sigma
\alpha_F(\Omega,\rho_t)\,dt.
}
\tag{22}
$$

This formula has no division by the target functions. It is smooth across the complete zero scheme.

To use (22) globally, choose a local period lift on a collision chart \(V\) and a smaller chart \(V_0\Subset V\). Take a smooth cutoff equal to one on \(V_0\), supported in \(V\), and modify the period coordinates by \(\sigma=-\chi\rho\) in this local frame. Extend this modification by zero outside \(V\). The difference \(\sigma\) is a globally defined section of the corresponding local target frame on its support; on another lift the modification and its homotopy are transported by the same source transition. It therefore changes the global cocycle by the compactly supported exact term (22).

The new period coordinates vanish on \(V_0\), where

$$
\alpha_F(\Omega,0)=\Omega.
\tag{23}
$$

One need not choose a single period lift on an entire compact continuous component. Local flattenings on an atlas are sufficient; their differences on overlaps carry the explicit homotopies (22). The composition identity (8) transports changes of target frame. This retains the transition data responsible for global period terms.

The gauge homotopies are also compatible with the singular complementary map. If \(\sigma_F=A^T\sigma_G\), then the same exterior-algebra identity used in (11) gives

$$
\mathcal C_A H_F=H_G.
\tag{24}
$$

Thus local gauge flattening can be performed before or after the complete class transport. The trace equality does not require a period coordinate to descend as an ordinary smooth function through a branched quotient.

## Pair square quotient

At a collision of \(k\) independent pairs, use the source coordinates

$$
u_{+,r}=b_r+d_r,\qquad
u_{-,r}=b_r-d_r,\qquad
x_r=d_r^2.
\tag{25}
$$

After removing common translation and the redundant logarithmic target, the exact pair symmetry gives

$$
G=(h(b,x),d_1L_1(b,x),\ldots,d_kL_k(b,x)).
\tag{26}
$$

The remaining coordinates are included in \(b\). Choose the original independent multiplier set with its fixed reference particle outside the colliding pairs. Pair swaps then permute that set, so the unit in (17) is invariant under each swap. Including that unit and every fixed coordinate determinant, the actual transported source is therefore

$$
\Omega_G=
\left(\prod_r d_r^2\right)
U(b,x)\,db\wedge dd_1\wedge\cdots\wedge dd_k,
\tag{27}
$$

with \(U\) holomorphic and even in every \(d_r\). Other choices of independent targets give the same conclusion after retaining their explicit frame transformation. The order-two factors in (27) are the physical vector zeros, not an assumed cancellation of a restricted determinant.

Put

$$
F=(h,L_1,\ldots,L_k),\qquad
A=\operatorname{diag}(1,\ldots,1,d_1,\ldots,d_k).
\tag{28}
$$

The full physical cocycle has the holomorphic preimage (11), with

$$
\Omega_F=
\left(\prod_r d_r\right)
U(b,x)\,db\wedge dd,
\qquad
\rho_F=A^T\rho_G.
\tag{29}
$$

Although \(d_r\rho_{G,r}\) can involve \(\bar d_r\), invariance alone would not make it a smooth function of \(x_r=d_r^2\). Formula (22) resolves this issue: flatten the original local period coordinates in the collision chart. Then both \(\rho_G\) and \(\rho_F\) vanish there, and the entire preimage is the holomorphic form in (29).

For the finite map

$$
\pi:(b,d)\longmapsto(b,x=d^2),\qquad \deg\pi=2^k,
\tag{30}
$$

write

$$
\overline F=(h(b,x),L(b,x)),\qquad
\overline\Omega=U(b,x)\,db\wedge dx.
\tag{31}
$$

Then

$$
F=\pi^*\overline F,\qquad
\boxed{\Omega_F=2^{-k}\pi^*\overline\Omega.}
\tag{32}
$$

The quotient cocycle is holomorphic, hence smooth, in the flattened collision chart. Finite trace on the canonical form multiplies the pullback in (32) by \(2^k\), canceling its displayed denominator. This remains valid at ramification: the identity is the holomorphic finite trace, not division by the Jacobian at \(d_r=0\). In neighboring unramified charts one can transport the cocycles and the overlap homotopies; at the branch chart (32) supplies their holomorphic extension.

The transition region can be made entirely unramified, including its normal directions. Suppose regular quotient coordinates \((t,y)\) put the curve at \(y=0\), with

$$
x_r(t,0)=c_rt,\qquad
c_0=\min_r|c_r|>0,\qquad
M=\max_r\sup\|\partial_yx_r\|.
\tag{32a}
$$

Here the supremum is taken on a fixed sufficiently small coordinate neighborhood; replace \(M\) by \(\max(1,M)\) if necessary. For a transition annulus \(\delta\le|t|\le2\delta\), choose the full normal support inside

$$
\|y\|<\frac{c_0\delta}{2\max(1,M)}.
\tag{32b}
$$

The mean-value estimate along the normal segment gives
\(|x_r(t,y)-c_rt|\le M\|y\|\), and hence
\(|x_r(t,y)|\ge c_0\delta/2\) throughout that annulus. Every \(x_r\) is therefore nonzero there, so the entire finite covering over the transition region is étale. Nonvanishing of a single common difference on the curve would not suffice.

Choose the inner region with flattened period gauge to contain \(|t|\le\delta\) on the whole normal support, and make the gauge transition only in the annulus just described. Every ramification divisor meeting this support is then contained in the inner region, where the representative is already the holomorphic form (32). This construction needs no smoothing of a current pushed through the branch locus. If the quantitative coordinate estimates give \(M/c_0\le e^{O(k\log k)}\), with the remaining chart radii and \(\delta\) bounded below by \(e^{-O(k\log k)}\), the normal radius can likewise be chosen of order \(e^{-O(k\log k)}\). This last scale statement uses those derivative and chart estimates; it is not a rank-uniform estimate supplied by finite trace alone.

Together, (11), (22), and (32) prove the complete proper-class comparison

$$
\boxed{
\operatorname{Tr}^{\mathrm{proper}}_{\,h,dL}
[\alpha_G^{\mathrm{physical}}]
=
\operatorname{Tr}^{\mathrm{proper}}_{\,h,L}
[\overline\alpha^{\mathrm{transported}}],
}
\tag{33}
$$

where \(\overline\alpha\) has local representative \(\overline\Omega\) in each flattened collision chart and carries the transported transition homotopies. There is no residual factor \(2^k\), no discarded lower-degree physical term, and no extra term caused by choosing the local period gauge.

The right side of (33) is a statement about the transported global or relative class. Replacing it by the scalar form \(\overline\Omega\) on every chart while deleting its overlap homotopies would be a different operation. In a proper calculation those homotopies are retained in the same way as the original physical period descent.

## Scope

Equation (33) concerns the complete local Weyl orbit, including all sign branches and any embedded structure of the labeled equations. The complementary map is defined before passing to the reduced curve. It supplies no identity for an arbitrarily selected labeled branch. Proper support or the compatible relative boundary remains necessary on both sides.

A meromorphic scalar reference chosen away from the collision can have a pole in a direction transverse to the curve, even when its restriction is finite. Such a pole is not an obstruction to (11) or (33): those identities use the holomorphic physical source and its explicit transported class. Comparing a chosen scalar reference with that class is a separate first-normal and overlap calculation. In particular, the source in (17), the quotient in (32), the regular-elimination Jacobian, and their first derivatives determine the relevant local data; removing a zero only from a restricted normal determinant does not.

The companion [quotient normal-jet calculation](finite-beta-packet-quotient-normal-jet.md) computes this off-curve correction, including the regular-elimination Jacobian. It uses the whole-class transport here to retain the physical source and the annular transition homotopies.

These are algebraic and Dolbeault deductions for the physical class under the stated holomorphic source and exact pair-symmetry hypotheses. They require no additional numerical certificate and await independent review.
