# General NS Gram bound by fixed caps

The explicit all-NS Gram quotient has an exponential upper bound throughout the fixed-length elementary vertex region:

\[
\boxed{\mathfrak G_n(X,f)
=\frac{\det G_b(X)}{\det G_\beta(X)}
\prod_{i=1}^n|f_i'(0)|^{-1}\leq e^{C_Ln}.}
\tag{1}
\]

The argument uses a smooth compactification with identical caps and a compatible metric on the puncture divisor. A compact Deligne–Riemann–Roch isometry converts the ratio to four ordinary determinants on that capped sphere. The two ghost determinants have a uniform gap. The matter spin determinant needs only an upper bound. For the scalar determinant, a graph comparison controls the product of its possibly small eigenvalues. Thus a scalar spectral gap, a bounded-cuff pants decomposition, and an estimate of each puncture radius separately are unnecessary.

The exact determinant-line identity and its sphere-section normalization are recorded in [the cap Deligne comparison](string-cap-deligne.md). This note supplies its geometric and analytic bounds. The result is restricted to all-NS scalar normalization; it does not estimate a nonlinear odd slice, a Ramond zero-mode map, or the thermal current.

## Fixed smooth compactification

Let \(X\) be the punctured uniformization of an elementary genus-zero bordered surface with every boundary length \(L\) and nonperipheral systole at least \(L\). Its grafted coordinate on an end is

\[
w=s+iy,\quad y\sim y+L,\qquad
\xi=e^{-2\pi w/L}.
\tag{2}
\]

Choose the same rotational cap at every end. In the boundary collar first smooth the bordered-to-flat transition using a fixed profile; it can have curvature between a fixed negative constant and zero. Keep a fixed inner band with the original curvature \(-1\). After a fixed flat band, close the cylindrical end with a smooth cap of nonnegative curvature. In proper radial distance its metric has the form

\[
ds^2+h(s)^2dy^2,
\qquad h(0)=1,\ h'(0)=0,
\quad h(R)=0,\ h'(R)=-2\pi/L,
\]

with \(h''\leq0\) on the cap and the usual smooth polar behavior at the tip. The profile is fixed once \(L\) is fixed. Its total curvature is \(2\pi\). Expressed in the original holomorphic coordinate \(\xi\), the cap metric is \(\widehat\rho(\xi)|d\xi|^2\); near the matching cylinder,

\[
\widehat\rho(\xi)=C_L^{\rm cyl}|\xi|^{-2},
\qquad C_L^{\rm cyl}=(L/2\pi)^2.
\tag{3}
\]

The conformal surface is still the original compactified sphere \(\overline X\); only its auxiliary metric has changed. Denote the resulting smooth metric by \(\widehat g\).

The closed surfaces \((\overline X,\widehat g)\) have uniformly bounded geometry, with constants depending only on \(L\). Their curvature and all its derivatives are bounded. A point in the core farther than a fixed distance from an attachment has a uniformly embedded ball: any shorter nontrivial loop stays in the original hyperbolic core and has length bounded below by the bordered systole, including the peripheral class represented by a length-\(L\) boundary. Every other point lies in a fixed cap-plus-collar model at a positive distance from its inner boundary. The collars are disjoint. These two cases give a uniform injectivity radius for the capped metric. Also

\[
c_L n\leq\widehat A:=\operatorname{Area}(\overline X,\widehat g)
\leq C_L n.
\tag{4}
\]

Here and below constants with the same letter can change between displays. No bound on the diameter is used.

## Compatible divisor metric and ghost gap

Put \(D=\sum_i p_i\) and let \(s_D\) be the canonical section of \(\mathcal O(D)\). On the cap use the holomorphic frame \(e_i=1/\xi_i\), so \(s_D=\xi_i e_i\), and define

\[
\|e_i\|_D^2
=\frac{\widehat\rho(\xi_i)}{C_L^{\rm cyl}}.
\tag{5}
\]

On the matching cylinder this is \(|\xi_i|^{-2}\), so \(\|s_D\|_D=1\). Extend that equality over the rest of the surface. This is a smooth Hermitian metric on \(\mathcal O(D)\). Its curvature is zero outside the caps and equals the tangent-bundle curvature on each cap. Its degree is one per cap, as required by the total curvature \(2\pi\).

The negative-weight compact ghost bundles are

\[
E_c=T\otimes\mathcal O(-D),\qquad
E_\gamma=T^{1/2}\otimes\mathcal O(-D).
\tag{6}
\]

On a cap, the metric on \(E_c\) in its local holomorphic frame is the constant \(C_L^{\rm cyl}\). Its curvature is therefore zero there. On the unchanged hyperbolic core its curvature is negative with fixed magnitude. The gamma bundle has curvature \(-\tfrac12\) times the tangent curvature on each nonnegatively curved cap, and half the negative tangent curvature on the core. It too has nonpositive curvature everywhere, with fixed negative magnitude on the inner core.

The Bochner identity consequently gives, for either bundle and a consistent fixed operator scale,

\[
\|\bar\partial_Eu\|^2
\geq\|\partial_Eu\|^2
+c_L\|u\|^2_{\rm inner\ core}.
\tag{7}
\]

The caps and the intervening smoothed collars are fixed domains attached to fixed inner bands. The elementary local Poincaré inequality with an anchoring band gives

\[
\|u\|^2_{\rm cap+collar}
\leq C_L\left(\|u\|^2_{\rm inner\ band}
+\|\nabla_Eu\|^2_{\rm cap+collar+band}\right).
\tag{8}
\]

One may prove (8) in a fixed local frame by subtracting the average on the band and using the ordinary Poincaré inequality; the frame metric and connection have fixed bounded coefficients. Summing over the disjoint ends adds no valence factor. Since (7) also bounds \(\|\partial_Eu\|\) by \(\|\bar\partial_Eu\|\), the full connection energy is bounded by a fixed multiple of the latter. Equations (7)–(8) prove

\[
\boxed{\bar\partial_E^*\bar\partial_E\geq\delta_L>0
\quad(E=E_c,E_\gamma).}
\tag{9}
\]

This is a gap for the puncture-vanishing compact bundles in (6), not for the compact unpunctured \(T\) and \(T^{1/2}\) bundles. The latter still have their three and two holomorphic sections. The determinant-line calculation does not remove them by asserting (9).

By compact Serre duality, the nonzero spectra in (9) equal those on

\[
Q_b=K^2(D),\qquad Q_\beta=K^{3/2}(D),
\tag{10}
\]

after deleting their \(n-3\) and \(n-2\) holomorphic zero modes. Fixed operator-scale factors throughout this note have logarithm \(O_L(n)\).

## Cusp and cap Gram comparison

Let \(G_k\) denote the hyperbolic Gram form on \(H^0(K^k(D))\), for \(k=2,3/2\), and let \(\widehat G_k\) use \(\widehat g\) and (5). Then

\[
\boxed{c_LG_k\leq\widehat G_k\leq C_LG_k
\quad(k=2,3/2).}
\tag{11}
\]

On the original compact core this follows from the fixed-factor comparison between the punctured hyperbolic metric, the bordered metric, and its fixed smoothing. The divisor section has norm one there.

For the ends, write a holomorphic section near a puncture as

\[
q=\sum_{j\geq0}d_j\xi^{j-1}(d\xi)^k.
\]

In the cylinder coordinate its Fourier frequencies are \(j+k-1\), so they are bounded below by \(1\) for \(b\) and by \(1/2\) for NS beta. The hyperbolic lower barrier \(g_*\geq(s+a_L)^{-2}|dw|^2\) and Parseval bound its hyperbolic tail by a constant times

\[
\sum_{j\geq0}|d_j|^2
\int_0^\infty e^{-\kappa_js}(s+a_L)^{2k-2}\,ds,
\qquad
\kappa_j=4\pi(j+k-1)/L.
\tag{12}
\]

The squared norm on a fixed inward conformal band of length \(\ell_L>0\) is bounded below by

\[
c_L\sum_{j\geq0}|d_j|^2
\frac{e^{\kappa_j\ell_L}-1}{\kappa_j}.
\tag{13}
\]

The ratio of the coefficients in (12) and (13) is bounded uniformly in \(j\). For \(k=3/2\), the numerator integral is \(a_L/\kappa_j+1/\kappa_j^2\); for \(k=2\), it is \(a_L^2/\kappa_j+2a_L/\kappa_j^2+2/\kappa_j^3\).

On the cap, \(q\) is a smooth section of \(K^k(D)\), whose coefficient in the frame \((d\xi)^ke_i\) is \(\sum_jd_j\xi^j\). Its squared-norm density is \((C_L^{\rm cyl})^{-1}|\sum_jd_j\xi^j|^2\widehat\rho^{\,2-k}d^2\xi\). This is Euclidean Bergman density for \(k=2\) and a fixed smooth weighted density for \(k=3/2\). Both are rotational and bounded, so their norm is at most

\[
C_L\sum_{j\geq0}\frac{|d_j|^2}{j+1},
\tag{14}
\]

which is again bounded by (13). Thus both full norms are bounded above by a fixed multiple of the common core norm, and both dominate a fixed multiple of it. Summing over the disjoint collars proves (11).

The local maps \(f_i\) have not changed, so their derivatives are identical on both sides. Taking determinants in the same polynomial bases gives

\[
e^{-C_Ln}\widehat{\mathfrak G}_n
\leq\mathfrak G_n\leq
e^{C_Ln}\widehat{\mathfrak G}_n.
\tag{15}
\]

This comparison retains the primary puncture factors; it does not estimate them separately.

A fixed additional stub multiplies every local derivative by the same fixed number. Its effect on (1) is another constant to the power \(n\), so the conclusion also holds with any one fixed stub convention.

## Determinant estimate on bounded-geometry spheres

Here is the spectral fact needed for the smooth cap identity. Let a family of closed connected surfaces have bounded geometry, area \(A\), and a fixed-rank Laplace-type operator with bounded local connection and potential coefficients. A uniform local heat parametrix gives

\[
H(t):=\operatorname{Tr}e^{-tP}
=a_{-1}t^{-1}+a_0+O(At),\qquad0<t\leq1,
\tag{16}
\]

where \(|a_{-1}|+|a_0|\leq CA\), and \(H(1)\leq CA\). The constants are independent of the number of charts: the pointwise remainder is uniform and its integral is proportional to area. A partition by embedded normal-coordinate balls with bounded overlap supplies the same statement directly.

If \(h=\dim\ker P\), Mellin splitting at \(t=1\) gives

\[
\log\det{}'P
=O(A+h)-\int_1^\infty\frac{H(t)-h}{t}\,dt.
\tag{17}
\]

The \(O(A+h)\) here is a two-sided bound, obtained by integrating the remainder in (16) and the explicit first two heat terms. Thus every nonnegative operator in this class with \(h=O(A)\) has

\[
\log\det{}'P\leq CA.
\tag{18}
\]

If its nonzero spectrum has a fixed lower bound, the large-time integral is at most \(CA\), giving a matching lower bound. This immediately applies to the two ghost operators in (9).

For the scalar Laplacian, a fixed lower bound for the first positive eigenvalue is not needed. The next argument proves instead

\[
\lambda_j\geq c(j/A)^2
\quad\text{whenever }0<\lambda_j\leq\lambda_*,
\tag{19}
\]

where \(\lambda_*\) is a fixed small constant and \(j\geq1\) counts positive scalar eigenvalues with multiplicity.

Choose a maximal fixed-radius net and join nearby centers. The resulting connected graph has \(N\leq CA\) vertices and uniformly bounded degree. Map a smooth function to its averages on the covering balls. Uniform local Poincaré inequalities and bounded overlap give

\[
\|u\|_{L^2}^2\leq C\sum_i|u_i|^2+C\|\nabla u\|_{L^2}^2,
\qquad
\sum_{i\sim j}|u_i-u_j|^2\leq C\|\nabla u\|_{L^2}^2.
\tag{20}
\]

On a scalar eigenspace with eigenvalues at most sufficiently small \(\lambda_*\), the first estimate makes the averaging map injective and bounds its norm below. The variational principle then compares its eigenvalues from below with a fixed multiple of the graph eigenvalues.

To bound the latter, choose any spanning tree and follow its depth-first traversal. This gives a path of \(2N-1\) vertices. Pulling a graph function back to that path is injective, increases its squared norm, and uses each tree edge twice; its path energy is at most twice the graph energy. The variational principle and the explicit path spectrum therefore give

\[
\lambda_j^{\rm graph}\geq\tfrac12\lambda_j(P_{2N-1})
\geq c j^2/N^2.
\tag{21}
\]

Combining (20) and (21) proves (19). In particular the estimate covers long chains of cells.

There are at most \(CA\) eigenvalues below \(\lambda_*\), by the heat trace at time one. Their contribution to the large-time integral in (17) is bounded by

\[
C A+\sum_{j=1}^{M}\max\{0,-\log\lambda_j\}
\leq CA+2\sum_{j=1}^{M}\log(CA/j)
\leq C'A,
\tag{22}
\]

using (19) and the factorial bound. Eigenvalues above \(\lambda_*\) contribute at most \(C H(1)\leq CA\). It follows that

\[
\boxed{\det{}'\widehat\Delta_0\geq e^{-C_Ln}.}
\tag{23}
\]

For the spin bundle \(K^{1/2}\) on the sphere there is no holomorphic zero mode, since it has degree \(-1\). Its ordinary Dolbeault Laplacian is nonnegative and satisfies the same local heat bounds. Equation (18) gives precisely the needed direction,

\[
\boxed{\det\widehat\Delta_{1/2}\leq e^{C_Ln}.}
\tag{24}
\]

No lower spin determinant bound is asserted. Small positive spin eigenvalues only improve the upper bound in (24).

## Applying the compact determinant-line identity

Use the ordinary Quillen convention in which the squared norm of a cohomology frame is its squared \(L^2\) norm divided by the nonzero Dolbeault determinant. The compact identity proved in [the cap Deligne comparison](string-cap-deligne.md), with the divisor metric (5), is

\[
\widehat{\mathfrak G}_n
=C_0 C_{\rm cap}^{\,n}
\frac{\widehat D_b}{\widehat D_\beta}
\left(\frac{\widehat A\,\widehat D_{1/2}}
{\widehat D_0}\right)^5.
\tag{25}
\]

The constants depend on fixed normalization and cap choices, not on moduli or valence. The fixed-dimensional sphere cohomology is included in this identity: the compact \(c\) and \(\gamma\) modes enter through the successive puncture exact sequences, and the scalar constant mode supplies \(\widehat A\). In the prescribed polynomial bases the two Vandermonde determinants cancel. There is no freely chosen normalization at each valence and no inserted factorial.

The ghost gap (9) and heat estimate (17) give

\[
e^{-C_Ln}\leq\widehat D_b,\widehat D_\beta
\leq e^{C_Ln}.
\tag{26}
\]

Equations (4), (23), (24), and (26) bound the right side of (25) by \(e^{C_Ln}\); the fixed power \(\widehat A^5\) is absorbed into that exponential. Finally (15) proves (1).

Together with the already established [all-NS spectral ratio](string-spectral-factor.md), this gives an exponential upper bound for the scalar conversion \(R_{\rm gh}=(D_\gamma/D_c)\mathfrak G_n\) on the fixed-length elementary region. It closes that specified normalization factor. The conclusion is neither a uniform bound for all off-shell oscillator operators nor a complete Type-II supermoduli measure estimate.
