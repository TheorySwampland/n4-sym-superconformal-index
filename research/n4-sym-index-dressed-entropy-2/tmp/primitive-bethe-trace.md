# The complete trace of the primitive Bethe period

Date: 2026-10-28. Fifteenth analytic batch, starting from `e8f2f40`. Status: an iterated-residue transfer of the complete primitive annular current to a proper target trace, using the new carried pole theorem. The supporting signed pressure remains unevaluated. This is a new derivation awaiting independent review.

The purpose of the argument is to identify the coherent current, including the terms that formerly appeared as sides and seams. It uses every pole in each actual annular integration. A residue from a denominator assigned to another coordinate cancels against that other coordinate's period translate. A residue from the current coordinate instead descends to a complete partial trace. The entire cube, rather than one selected sheet, is essential.

## Original period and pole theorem

Use exactly the supporting physical family, quotient coordinates, and normalization of [the completed original decomposition](../work/bethe-incidence-pressure.md):
\[
d=N-1,\quad z_N=1,\quad
c_N=\frac{\mathcal I_1^d}{N!},\qquad
I_N=c_N\int_{\mathcal A}\mathcal W_N\,d\mu,
\]
\[
T_i\mathcal W_N=A_i\mathcal W_N,
\qquad T_jA_i=A_i,
\qquad T_i:z_i\mapsto pz_i.
\tag{1}
\]
Retain the single primitive band in every gauge coordinate and its full product boundary
\[
C=\prod_{i=1}^d(\mathcal A_i-T_i\mathcal A_i).
\tag{2}
\]
The small outward seam displacement is the one already used in the global-chain construction. It changes the complete physical period by zero, and does not replace the original primitive band by a sum of cover sheets.

For a generic auxiliary target near $\mathbf1$, put
\[
Z_{\boldsymbol\kappa}
=\mathcal W_N\prod_i\frac{\theta_p(z_i/\kappa_i)}{\theta_p(z_i)},
\qquad
f_i=1-\kappa_iA_i,
\qquad
\Omega_{\boldsymbol\kappa}
=\frac{Z_{\boldsymbol\kappa}}{f_1\cdots f_d}\,d\mu.
\tag{3}
\]
The vector zeros cancel all added coordinate denominators. The exact period identity is
\[
J_N(\boldsymbol\kappa)
=c_N\int_C\Omega_{\boldsymbol\kappa},\qquad
J_N(\boldsymbol\kappa)
=c_N\int_{\mathcal A}Z_{\boldsymbol\kappa}\,d\mu.
\tag{4}
\]

The [coherent trace calculation](coherent-bethe-trace.md) supplies two inputs, both with the full original gamma source.

* The dynamically periodic top form
  \[
  \mathcal G_N\,d\mu
  =\mathcal W_N\prod_i\frac{\theta_p(z_iA_i)}{\theta_p(z_i)}\,d\mu
  \]
  is holomorphic on a proper Bethe-graph resolution over every finite nonzero target.
* On the actual primitive band, the carried form (3) has no physical, base, or target-end pole on that resolution, apart from the strict transforms of its actual target divisors $f_i=0$, at a generic target.

The second statement includes wrapped mixed contact profiles. It is stronger than merely proving that a cleared numerator is holomorphic before resolving its base ideal. Its proof retains the exact period carries and the omitted anchor coordinate. The common physical phase may be chosen outside the flavour torsion set without changing any earlier quantitative regulator estimate.

Choose the generic target also so that every partial target intersection on this fixed resolution is smooth, and the target divisors meet its boundary strata transversely whenever they meet them. Such targets form a dense open set: each target coordinate is a morphism to $\mathbb P^1$ after graph resolution, and its level system is basepoint-free. The finitely many exceptional constant values are excluded. The full target map is dominant and generically finite by the nonzero standard Jacobian. No smoothness or isolation is assumed at the eventual physical target $\mathbf1$.

The partial projections used below also need dominance; full-map dominance alone would not imply it. For this physical map, every combined map
\[
(A_1,\ldots,A_i,[z_{i+1}],\ldots,[z_d])
\tag{4a}
\]
is dominant. Here $[z_j]$ denotes the point of the remaining elliptic curve; $z_j$ is only its local multiplicative coordinate. Thus the resolved map has target $(\mathbb P^1)^i\times E^{d-i}$ and is proper. Fix generic spectators and put the first $i$ particles at distinct small displacements $t_j$ from the anchor scalar pole $2\alpha$. The actual pair multiplier has a simple pole at $2\alpha$ and is a nonzero analytic function at zero. Thus $A_j=c_j(t)/t_j$ with $c_j$ holomorphic and nonzero, and the first $i$ logarithmic gauge derivatives have diagonal entries $-1/t_j+O(1)$ and bounded off-diagonal entries. Their determinant is nonzero on a punctured small chart. This proves (4a). The rank-defect locus of (4a) is proper; a generic partial target fiber cannot have a whole component inside it by the dimension theorem. Hence every component of the partial fiber is generically finite over the remaining gauge-coordinate base.

## Cancellation of a wrong denominator

First integrate the $z_1$ annular boundary, retaining all poles of (3). The carried pole theorem says that every surviving pole belongs to some $f_j=0$. At a generic remaining gauge point these are ordinary simple one-variable poles; collisions are treated by their full residue trace and subsequent continuation.

Consider a pole arising from $f_j$ with $j\ne1$. On its divisor,
\[
T_j Z_{\boldsymbol\kappa}
=\kappa_jA_jZ_{\boldsymbol\kappa}
=Z_{\boldsymbol\kappa}.
\tag{5}
\]
All denominators and their gauge derivatives are invariant under every period translation. The set of $z_1$ poles inside its fixed primitive band is also unchanged by $T_j$, because the entire meromorphic function $A_j$ is unchanged. Thus the sum of these $z_1$ residues, including all branches and multiplicities, is invariant under $T_j$.

The remaining contour contains the full difference $\mathcal A_j-T_j\mathcal A_j$. The wrong-denominator contribution therefore cancels exactly between those two corners. This cancellation is performed before discarding any pole or selecting any local sheet. It remains valid for the complete residue at a one-variable collision, by meromorphic continuation from simple poles.

Only residues of $f_1$ survive the complete remaining corner sum.

## Descent of the correct partial residue

On $f_1=0$, the same identity gives $T_1Z_{\boldsymbol\kappa}=Z_{\boldsymbol\kappa}$. Hence the complete residue form along this divisor is invariant under the first gauge period. Roots crossing the two boundaries of its chosen primitive band are identified with equal residues. Its complete sum therefore descends to the quotient elliptic coordinate $E_1$.

For fixed remaining gauge variables, the resulting partial target fiber is compact in $E_1$, including its resolved ends. The complete partial trace is single-valued across projection ramification. To see why no new pole appears there, use the proper resolved fiber: away from its remaining target divisors the residue form is holomorphic by the carried pole theorem and adjunction. Its proper pushforward is holomorphic. Equivalently, pushing it forward as a current gives a locally finite, $\bar\partial$-closed current of holomorphic top degree, whose coefficient is holomorphic. The entire fiber is necessary for this conclusion.

The remaining genuine poles are the restrictions of $f_2,\ldots,f_d$. The partial form still has the exact covariance
\[
T_j\operatorname{Res}_{f_1=0}\Omega_{\boldsymbol\kappa}
=\kappa_jA_j\operatorname{Res}_{f_1=0}\Omega_{\boldsymbol\kappa}
\quad(j>1),
\tag{6}
\]
understood on the partial cover. This is not a claim that $A_j$ becomes a single-valued scalar on the projection base. The complete cover and all its branches remain in the next integration.

## Iteration on the whole cover

After $i-1$ steps, work on the resolved partial fiber
\[
f_1=\cdots=f_{i-1}=0
\]
with the first $i-1$ gauge coordinates already quotiented. For fixed $z_{i+1},\ldots,z_d$, its remaining $z_i$ part is a compact bordered complex curve over the actual $z_i$ annulus. Apply the ordinary one-dimensional residue theorem on this whole curve.

A residue from $f_j$ with $j>i$ is invariant under the still-unperformed $T_j$, by (5) on that additional divisor. Its entire remaining $j$-corner difference cancels. A residue from $f_i$ is invariant under $T_i$, descends in the next elliptic coordinate, and gives the next proper partial trace. Generic transversality and the carried pole theorem prevent a separate physical or target-end residue from entering this step. Every intermediate ramification and every previously resolved base component remains in the complete trace.

Continue through $i=d$. The surviving terms are exactly the full generic ordinary target fiber, with the standard ordered Grothendieck orientation. At a simple root the value is
\[
\operatorname{Res}_{\mathbf z_*}\Omega_{\boldsymbol\kappa}
=\frac{Z_{\boldsymbol\kappa}(\mathbf z_*)}
{\det_{i,j}\bigl[z_j\partial_{z_j}(1-\kappa_iA_i)\bigr](\mathbf z_*)}.
\tag{7}
\]
There is no extra Weyl or center quotient: the original prefactor $c_N$ and the original ordered quotient coordinates are unchanged.

Thus the exact transfer is
\[
\boxed{
J_N(\boldsymbol\kappa)
=c_N\sum_{\mathbf z_*:\ A_i(\mathbf z_*)=\kappa_i^{-1}}
\operatorname{Res}_{\mathbf z_*}\Omega_{\boldsymbol\kappa}
=:\mathcal T_N(\boldsymbol\kappa).}
\tag{8}
\]
The sum is the complete proper generic-fiber trace. On that fiber $Z_{\boldsymbol\kappa}=\mathcal G_N$, so the finite-target proper pushforward identifies its holomorphic extension across target discriminants and non-isolated fibers.

Perform every wrong-denominator cancellation as an identity of complete period-covariant meromorphic residue currents before separately integrating collision terms. Fubini for the original carrier alone would not justify separating potentially divergent partial residues. The common target-area prescription is linear and period-equivariant, because every auxiliary divisor is periodic. It introduces no asymmetric boundary-value delta term.

There is also a nonsingular starting domain for the original corners. On the displaced physical torus, every $A_i$ is bounded: the contact heights $\pm\alpha,\pm2\alpha$ remain off that torus and the initial displacement is much smaller than the scalar radial gap. All its period-translated corners have the same multipliers. Thus sufficiently small nonzero targets with
\[
|\kappa_i|<\bigl[2\sup_{\mathcal A}|A_i|\bigr]^{-1}
\]
avoid every auxiliary pole on the entire original corner family. The theta source is holomorphic there, although it need not be bounded as $\kappa_i\to0$. The preceding residue calculation applies at generic targets in this open domain with the stated coherent grouping. Both $J_N$ and the complete proper trace are holomorphic on the connected finite target torus $(\mathbb C^*)^d$, so (8) extends by the identity theorem to the centered domain near $\mathbf1$.

At fixed rank the complete corner family also has the joint target/gauge absolute integrability proved in [the fixed-domain calculation](coherent-standard-cap.md). This recovers the exact averaged original contour through its auxiliary crossing sets. It is unnecessary, and generally false, to require every auxiliary denominator to avoid every corner at every point of the centered disk. No separately continued small-target face germ is substituted for an averaged singular face.

## Physical limit and retained complement

Both sides of (8) extend holomorphically to a centered target polydisk. Centered mean value, or direct continuation to $\boldsymbol\kappa=\mathbf1$, gives
\[
\boxed{I_N=\mathcal T_N(\mathbf1).}
\tag{9}
\]
The right side is the value of the complete proper trace, not an isolated-root formula applied to a continuous physical component.

Each standard root remains isolated at the selected physical regulator and has its ordinary holomorphic local continuation. Its value is the already evaluated $\mathcal B_H$. Therefore the actual original remainder has the trace expression
\[
\boxed{
\mathfrak R_N
=\left[\mathcal T_N(\boldsymbol\kappa)
-\sum_H\widetilde{\mathcal B}_H(\boldsymbol\kappa)\right]_{
\boldsymbol\kappa=\mathbf1}.}
\tag{10}
\]
Equation (10) groups the entire nonstandard, excess, and colliding physical fiber. It is the value of the original geometric remainder because (8) was derived from its full primitive period. In comparing with the earlier $H/K/T/S/D$ decomposition, its side, deleted-corner, proper-face, and transport pieces have been assembled by the explicit wrong-denominator cancellation and complete partial traces; they were not individually set to zero.

A selected irreducible continuous curve is not automatically a separate summand of (10). If it meets other components, all nearby roots approaching their shared ends must be retained unless a genuine proper-packet separation or exact projector has been proved. The independent integer-cover basic cap remains a different representative with value $-b_N$; no componentwise zero-pressure assertion follows from (8).

The full nonstandard trace in (10) has not been bounded at rate $P_0$ or evaluated. Equation (9) concerns the equal-nome supporting family only. It does not perform the independent fourth-charge extraction or decide the universal entropy equality.
