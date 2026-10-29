# A global Bethe chain with every face retained

Date: 2026-10-28. Fourteenth analytic batch. Status: an explicit global relative-chain construction and an exact standard-plus-complement current, awaiting independent review. The entry, fourteenth coordination, and earlier regular-seam counterexample were read in full. No parameter scan or recheck of the completed standard determinant theorem was performed.

The actual primitive annular cube has an explicit deformation to the full cleared Bethe level set, with its entire side boundary retained. Keeping also the deleted portions of the original corners gives an exact auxiliary-area representative at the physical twist. Every regular standard component has local coefficient \(+1\) in this specified decomposition, and its averaged value is its physical isolated residue.

The underlying oriented-component coefficient norm is
\[
\boxed{\exp(O(N\log N))=\exp(o(N^2)).}
\tag{1}
\]
This follows from an explicit chain whose component coefficients are already \(\pm1\), followed by a uniform algebraic component count. It is not inferred from a Betti number without a chain, and is not a mass or pressure bound. Every nonstandard and excess level component, side face, deleted corner, and original proper-face term remains. That complete current can cancel the standard amplitude.

## Physical datum and primitive band

Use the common regulator of [the complete standard theorem](../work/soft-regulator-pressure.md):
\[
p=q=e^{2\pi i\tau},\quad
\tau=-\frac5{24}+\frac{iP_0}{2\pi},\quad
P_0=Q\delta,\quad
\delta=\frac{2\log4}{2Q-1},
\]
\[
|x|=e^{-\delta},\quad |u|=|v|=\frac14,\quad
xuv=p^2,\quad u=v.
\tag{2}
\]
Its additional common real flavor displacement changes neither the nome nor these radii. Every standard configuration is regular and isolated on the selected sequence.

Since \(24\tau=-5+12iP_0/\pi\), the degree-twenty-four cover
\[
\widehat E=\mathbb C/(\mathbb Z+24\tau\mathbb Z)
\longrightarrow E=\mathbb C/(\mathbb Z+\tau\mathbb Z)
\tag{3}
\]
is rectangular. The original angular circle and its one-period translate lift to distinct real-algebraic ovals related by the order-twenty-four translation \(\tau\). Select the single band between them. This is the original primitive filling; no sum over all twenty-four sheets is taken.

Move the original quotient gauge circles outward by
\[
\eta_N=\frac{P_0}{100QN},\qquad |z_i|=e^{\eta_N},\qquad z_N=1.
\tag{4}
\]
The connecting slab and its period-translated corners avoid physical poles because \(\eta_N<\delta/100\). The original gamma form is holomorphic on this slab, so its integral is unchanged. The slab may be retained as a zero-valued initial transport current.

Every standard representative has vertical coordinate in \(\{0,1/N,\ldots,(N-1)/N\}\). Equation (4) puts all of them strictly inside the translated band, including horizontal configurations previously on a corner. Put
\[
B=\prod_{i=1}^d B_i,\qquad d=N-1,\qquad
C=\prod_{i=1}^d\partial B_i.
\tag{5}
\]
The orientation of \(C\) is the actual product of outer-minus-inner boundaries.

## Fixed-format boundary function

Each band has a piecewise \(C^2\) semialgebraic function
\[
g_i\le0,\qquad g_i^{-1}(0)=\partial B_i,\qquad
g_i<0\ \text{in the interior},
\tag{6}
\]
with nonzero outward normal derivative at both ovals and defining format bounded independently of \(N\).

Here is a fixed-dimensional construction. Embed the rectangular curve in a compact real-algebraic projective model, select the band component by its midpoint translate, and use the unique nearest-point collar near each boundary. If \(s\ge0\) is its inward distance, take \(g=-h(s)\), where
\[
h(s)=s-\frac{s^2}{\rho}+\frac{s^3}{3\rho^2}
\quad(0\le s\le\rho),\qquad
h(s)=\rho/3\quad(s\ge\rho).
\]
Its first two derivatives match at \(\rho\). The two collars are disjoint. Their graphs are semialgebraic in fixed dimension. The rectangular moduli stay in a compact nonsingular range and the ovals remain a fixed fraction of a period apart, so finitely many bounded-degree charts work uniformly. Product charts cost \(C^N\); no growing-dimensional triangulation is used.

## Cleared Bethe divisor

Retain the complete physical pair product \(\mathcal W\), Cartan factor \(\mathcal I_1\), and exact multipliers \(A_i\). Use the common clearing
\[
A_i=B_i^{\rm BA}/C_i^{\rm BA},\qquad
F_i=C_i^{\rm BA}-\kappa_iB_i^{\rm BA},
\]
\[
\Psi_{\boldsymbol\kappa}
=\frac{\mathcal P}{F_1\cdots F_d}\,d\mu,\qquad
\mathcal P=\mathcal W\prod_i C_i^{\rm BA}.
\tag{7}
\]
The exact physical-pole argument makes \(\mathcal P\) holomorphic on a neighborhood of the closed shifted band. The \(F_i\) are algebraic sections on \(\widehat E^d\). Fix an algebraic Hermitian norm and set
\[
q_i(z,\boldsymbol\kappa)=\|F_i(z,\boldsymbol\kappa)\|^2.
\tag{8}
\]
This norm changes a level set, not the meromorphic form or a local residue.

Only \(O(N)\) curve coordinates are needed. On the base elliptic curve, the equal-flavor multiplier is the ratio of tangent lines at \(\alpha\) and \(-\alpha\), normalized by \(R(0)=-1\): the divisors are \(2[\alpha]+[-2\alpha]\) and \(2[-\alpha]+[2\alpha]\). Elliptic addition and the fixed-degree isogeny have fixed-degree rational charts, so each row product has degree \(O(N)\).

One useful coordinate choice is
\[
X_i=\wp(u_i-b_N),\qquad Y_i=\wp'(u_i-b_N),
\qquad b_N=\frac{\tau}{2N+1}.
\tag{9}
\]
These coordinates are finite at every standard point. For distinct standard points, \(X_i=X_j\) would imply \(u_i+u_j=2b_N\); this is impossible because the left side belongs to \(E[N]\), while \(2b_N\) has order \(2N+1\). Thus this presentation preserves the simple standard intersections.

There are only \(O(N^2)\) fixed-degree chart-validity polynomials in the original \(O(N)\) coordinates. Use realizable chart sign conditions, rather than all formal assignments of a chart to every pair. No pair-difference variable is added. Genuine section norms avoid artificial bases; if a polynomial clearing introduces an extra base set, its entire tube is retained in the excess current.

## Explicit relative chain

Choose generic positive levels \(\varepsilon_i\), and set \(h_i=q_i-\varepsilon_i^2\). Define
\[
\boxed{
\mathcal H_{\boldsymbol\kappa,\boldsymbol\varepsilon}
=\left\{(z,t)\in B\times[0,1]:
g_i\le0,\ h_i\ge0,\ (1-t)g_i+t h_i=0\quad\forall i
\right\}.}
\tag{10}
\]
Its top-dimensional part is a cooriented real \((d+1)\)-chain. Generic levels give a piecewise smooth manifold with corners on the compatible finite stratification. Chart interfaces are included with opposite signs on their two sides.

For \(t>0\),
\[
h_i=-\frac{1-t}{t}g_i\ge0,\qquad
\|F_i\|\ge\varepsilon_i.
\tag{11}
\]
Thus the whole chain avoids every individual Bethe divisor. No selected sheet is contracted along a normal ray.

The initial and final boundaries are
\[
K=C\cap\{q_i\ge\varepsilon_i^2\ \text{for all }i\},
\qquad
T=B\cap\{q_i=\varepsilon_i^2\ \text{for all }i\}.
\tag{12}
\]
Let \(S\) be the entire induced side boundary on \(\partial B\times[0,1]\), projected to \(B\), with orientation
\[
\partial\mathcal H=T-K+S.
\tag{13}
\]
The form is closed away from its divisors, so
\[
\boxed{\int_K\Psi_{\boldsymbol\kappa}
=\int_T\Psi_{\boldsymbol\kappa}+\int_S\Psi_{\boldsymbol\kappa}.}
\tag{14}
\]
Every actual band face and every intersection of such faces is retained.

Projection creates no hidden integer multiplicity. If some \(g_i<0\), the projected point determines \(t=-g_i/(h_i-g_i)\) uniquely. The remaining vertical pieces have \(g_i=h_i=0\) for all \(i\); their projection drops dimension and contributes no \(d\)-form integral.

## Corner correction at the endpoint

The initial boundary is the whole corner only if every \(q_i>\varepsilon_i^2\) there. Small twists permit this in the genuine clearing; it must not be assumed near \(\boldsymbol\kappa=\mathbf1\). Retain
\[
D=C-K.
\tag{15}
\]
Then
\[
\boxed{\int_C\Psi_{\boldsymbol\kappa}
=\int_T\Psi_{\boldsymbol\kappa}
+\int_S\Psi_{\boldsymbol\kappa}
+\int_D\Psi_{\boldsymbol\kappa}.}
\tag{16}
\]
The last term is the entire deleted original-corner portion. Under common continuation, every change of \(K,T,S,D\) is transported together. A directly chosen endpoint Leray cycle is not silently substituted for a continued cycle.

For a direct physical representative, average the COMPLETE weighted period-and-face identity over
\[
\mathbb D_r^d=\{|\kappa_i-1|<r\},\qquad
d\nu_r=\prod_i\frac{d^2\kappa_i}{\pi r^2}.
\tag{17}
\]
The [completed-current theorem](../work/completed-bethe-cycle.md) proves joint absolute integrability of the original corner and proper-face integrals in gauge and twist variables. Restricting a corner by the indicator of \(D\) preserves that property. The \(T,S\) currents avoid all \(F_i=0\); at fixed rank their integrands are bounded on the compact band. Their fixed-format semialgebraic fibers have uniformly finite volume, also obtainable from a Crofton count of algebraic intersections. Thus (16) can be averaged with all its pieces retained.

This is an exact original-index representative. An individual raw averaged face is not identified with a separately continued face germ.

## Unit orientation at a regular root

Let \(z_*(\boldsymbol\kappa)\) be a simple ordinary root inside \(B\). In a holomorphic trivialization, the \(F_i\) are local coordinates. Its sufficiently small component of \(T\) is a deformation of
\[
|F_1|=\varepsilon_1,\ldots,|F_d|=\varepsilon_d.
\tag{18}
\]
Use the same ordering \(1,\ldots,d\) for the original product boundary and for the coorientation in (10). At \(t=0\), outward \(dg_i\) gives the actual annular-circle orientation. At \(t=1\), it gives \(\bigwedge_i d\arg F_i\). The fixed sign \((-1)^{d(d-1)/2}\) comparing grouped radial normals with complex orientation occurs at both ends and cancels. The holomorphic coordinate change has positive real orientation determinant \(|\det_{\mathbb C}dF|^2\). Therefore this component has coefficient
\[
\boxed{+1.}
\tag{19}
\]
The coefficient comes from the explicit global chain, not from isolation or local orientation by itself. Every common-zero, nonstandard, and continuous portion of \(T\) remains as a complete level current; no isolated-root formula is applied to it.

## Exact physical standard extraction

At each fixed rank choose the twist polydisk small enough that every standard root continues holomorphically, stays inside \(B\), and has its own complete component of \(T\), uniformly on the closed polydisk.

Conservative explicit scales are available at large rank. The completed standard determinant theorem, polynomial kernel upper bound, and prime source clearance give smallest standard singular value at least \(\exp[-o(N^2)]\) after fixed row normalization. Row units and local derivatives cost \(\exp[O(N\log N)]\). Quantitative implicit-function estimates therefore permit
\[
r_N=e^{-N^3},\qquad
e^{-N^4}\le\varepsilon_i\le2e^{-N^4},
\tag{20}
\]
with generic level ratios. This uses the completed standard result as an input and improves no denominator estimate. Finite initial ranks may use smaller individual radii.

Let \(R_\sigma(\boldsymbol\kappa)\) be the exact quotient residue of one standard labeling. It is holomorphic on that polydisk. The full-period coefficient in the weighted completion is \(\prod_i\kappa_i\), so the product mean-value identity gives
\[
\boxed{
\int_{\mathbb D_{r_N}^d}
\left(\prod_i\kappa_i\right)
R_\sigma(\boldsymbol\kappa)\,d\nu_{r_N}
=R_\sigma(\mathbf1).}
\tag{21}
\]
The whole moving root is retained. This differs from averaging a fixed box that loses its root. Restoring the established quotient, Weyl, center, and \(SU(N)\) normalizations gives exactly the grouped residue \(\mathcal B_H\). The cover contributes no factor of twenty-four because only one primitive lifted band was used.

Write \(T=T_{\rm std}+T_{\rm rem}\). The geometrically assigned decomposition is
\[
\boxed{I_N=\sum_H\mathcal B_H+\mathfrak R_N,}
\tag{22}
\]
with
\[
\begin{aligned}
\mathfrak R_N=\frac{\mathcal I_1^d}{N!}
\int_{\mathbb D_{r_N}^d}d\nu_{r_N}\bigg[
&\left(\prod_i\kappa_i\right)
\left(\int_{T_{\rm rem}}\Psi_{\boldsymbol\kappa}
+\int_S\Psi_{\boldsymbol\kappa}
+\int_D\Psi_{\boldsymbol\kappa}\right)\\
&+\sum_{J\subsetneq[d]}
\left(\prod_{i\in J}\kappa_i\right)
\left(\prod_{j\notin J}(1-\kappa_j)\right)
\int_{C_J}\Psi_{\boldsymbol\kappa}\bigg].
\end{aligned}
\tag{23}
\]
The zero-valued initial slab current from (4) may also be retained to keep the original unshifted contour explicit. No proper-face term is deleted because its coefficient vanishes at \(\boldsymbol\kappa=\mathbf1\).

Equation (23) constructs the remainder from actual level, face, and corner currents; it does not define it merely by subtracting a chosen residue from the index.

## Integer coefficient bound

The coefficient norm is the sum of absolute integer coefficients in this specified oriented semialgebraic component representation. It is neither a simplicial norm nor coordinates in an arbitrary integral homology basis, and is not an integral of \(|\Psi|\).

The format has:

* A fixed number of real curve coordinates per particle.
* Rational elliptic-addition formulas in those same coordinates, without \(O(N^2)\) pair-coordinate variables.
* Polynomially many chart and row conditions, of degree \(N^{O(1)}\), including rank or boundary tests.
* Real ambient dimension \(O(N)\), even after adding the homotopy and all twist variables.
* At most \(C^N\) primitive-corner, proper-face, and fixed-dimensional chart choices.

The uniform quantifier-free bound of [Gabrielov–Vorobjov, Theorem 1](https://www.math.purdue.edu/~gabriea/GV03.pdf) is \((Cs^2D)^k\), for \(s\) polynomials of degree at most \(D\) in \(k\) real variables. The uniform [Barone–Basu sign-condition bound](https://arxiv.org/abs/1104.0636) controls realizable chart selections with the same linear-in-\(k\) exponent. These uniform estimates avoid an asymptotic in \(s\) whose constants grow without control in \(k\).

With \(s=N^{O(1)}\), \(D=N^{O(1)}\), and \(k=O(N)\), the actual chain and boundary families have at most \(\exp(O(N\log N))\) connected oriented pieces. Their coefficients were already fixed to \(\pm1\) by (10)–(16), before this count. Chart interfaces cancel with opposite signs; keeping them before cancellation preserves the same bound. Selecting the standard connected components does not subdivide the other components or enlarge their coefficients. This proves (1) for the stated representation.

No singly exponential full triangulation theorem is used. The earlier [normal-ray counterexample](cyclic-incidence-chain-limit.md) does not apply to (10): no selected sheet is contracted while its regular seam is dropped. Every side boundary belongs to the displayed identity.

## Remaining pressure and incidence

Equation (22) gives a unit-weight standard part in one fully specified original-index current representative. It does not determine a cap-free prescription obtained by expanding the entire complement in another residue basis. The side and deleted-corner currents can carry compensating standard amplitudes; that net incidence remains unevaluated.

The scales (20) are deliberately small. Even the elementary twist-area bound can cost \(\exp(O(N^4))\). A subquadratic integer coefficient norm therefore gives no pressure bound for (23). Full gamma amplitudes, distances from retained divisors, and signed cancellation remain essential.

The completed standard sum keeps its inherited positive basic pressure. The signed rate of the actual complement (23) is unknown. No full-index lower bound, four-charge coefficient extraction, or universal entropy conclusion follows here.
