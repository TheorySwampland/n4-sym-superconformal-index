# Fixed-far analytic block

Date: 2026-10-22. The direct bounded-level captured correction has an exact decomposition by its actual far population. Its zero-far block vanishes. At a fixed far population \(f\), all central discrepancy insertions and any further marked-row exposure occupy one \(O(f)\)-dimensional boundary-row space. The complete block, summed over those insertions, is independent of the clearing baseline and defines a holomorphic relative period on a chosen local scalar contour chart.

This establishes the local block to which an active-scale regulator estimate can be applied. It does not identify independently reselected angular decompositions at different scalar points, or assemble the block around the full scalar torus. The deduction awaits independent review.

The bounded contour representative is [active common band](double-scalar-active-common-band.md), and its raw-kernel estimate is [active regulator bound](double-scalar-active-regulator-bound.md). The common moment operation is [common central defect space](double-scalar-common-central-defect-space.md). Reference changes at a fixed far alphabet are treated in [active degree transport](double-scalar-active-degree-transport.md).

## Whole base difference

Retain the original-root-only positive primitive \(\rho\), the full physical density \(\Omega_D\), and the exact captured correction

$$
\mathcal R_D
=\left\langle
\frac{B^D-(b+\rho)^D}{D!},\,\Omega_D
\right\rangle,
\qquad
b=C_{-\delta/2},\quad B=C_{9\delta/8}.
\tag{1}
$$

The original roots, Fourier marks, affine trace, source fields, and all original factorials are unchanged. The two powers in (1) are evaluated separately against the same density. They do not create mixed \(b/B\) products.

Use the completed central paths and their far complements from active common band:

$$
B=\gamma_B+F_B,\qquad
b=\gamma_b+F_b,\qquad
\partial\gamma_B=\partial\gamma_b=\partial\gamma_*.
\tag{2}
$$

The \(F_i\) include the negatives of the central endpoint connectors. They are actual relative currents, rather than analytic angular indicators. On the real-radius chart, their complementary circular arcs and connector sides all have angular distance at least \(W\) from the central clump. The entire positive primitive is in its separated positive-phase neighborhood.

Introduce a far marker \(x\) at the full physical current level:

$$
\boxed{
\mathcal R_D(x)
=\left\langle
\frac{(\gamma_B+xF_B)^D
-(\gamma_b+x(F_b+\rho))^D}{D!},
\,\Omega_D
\right\rangle.
}
\tag{3}
$$

This is a finite polynomial in \(x\), and \(\mathcal R_D(1)=\mathcal R_D\). Its coefficient

$$
\boxed{
\mathcal R_{D,f}
=\frac1{f!(D-f)!}
\left\langle
F_B^f\gamma_B^{D-f}
-(F_b+\rho)^f\gamma_b^{D-f},
\,\Omega_D
\right\rangle
}
\tag{4}
$$

contains exactly \(f\) actual far slots. A slot on \(\rho\) counts as one of them. No positive-primitive population from an earlier resummation is assigned to the \(B\) branch.

Equation (4), before moment clearing, defines the block. In particular, it does not require a common moment matrix to be independent of the value of \(f\).

## Conditional common moment

Polarize the \(f\) far slots and fix their actual coordinates \(Y=(y_1,\ldots,y_f)\), together with the original source fields and face parameters. Work at finite generic contour regulators. The far contour color only specifies how these same physical coordinates will later be integrated.

Use one clearing polynomial and row matrix for the union of the central light-pole pools at this fixed far population:

$$
T_f\mathsf M_i(Y)=\mathsf C_f(Y)+\mathsf E_{i,f}(Y),
\qquad i=b,B,
\qquad
\operatorname{im}\mathsf E_{i,f}\subset U_f.
\tag{5}
$$

The completed common endpoints in (2) and the holomorphy of the cleared weight give the same \(\mathsf C_f\) for both colors. Choose a fixed finite superset of the pole pool on the local chart, so that \(T_f\), its boundary-row index set, and the bound

$$
H_f:=\dim U_f\le c_0 f
\tag{6}
$$

do not jump at a provider collision. The physical common-clearing hypothesis is the one in common central defect space; it is not inferred from individual rank bounds for unrelated colors.

The original marked moment block stays in the same determinant. Far symbols in (4) remain physical contour marks. They are not inserted as extra matrices into that central determinant.

Write \(C_f,E_{i,f}\) for the corresponding moment symbols, evaluated by the inherited determinant polarization at fixed \(Y\). Then (4) becomes the exact finite sum

$$
\boxed{
\begin{aligned}
\mathcal R_{D,f}
={}&\sum_{h=0}^{\min(H_f,D-f)}
\frac1{f!\,h!\,(D-f-h)!}\\
&\quad\operatorname{Ev}_f
\left[
C_f^{D-f-h}
\left\{
F_B^f E_{B,f}^{\,h}
-(F_b+\rho)^f E_{b,f}^{\,h}
\right\}
\right].
\end{aligned}
}
\tag{7}
$$

Here \(\operatorname{Ev}_f\) means the conditional central determinant operation followed by the actual far integration and the original source expectation. It includes the unchanged marked-root population extraction, original Fourier character, and physical affine Gaussian. Formula (7) is notation for this conditional operation; it does not posit a contour-independent scalar \(C_f\) before the far coordinates are fixed.

The factorials follow directly from the ordinary binomial powers in (3). A product with \(h>H_f\) vanishes because all its defect columns have image in the same \(H_f\)-dimensional space. The difference in braces keeps its two branch colors separate. Thus the common-band product-face guards remain available after the reduction.

## Marked row belongs to the same budget

The original marked moment can be cleared on its unchanged original path \(A\):

$$
T_f\mathsf A_{\rm orig}
=\mathsf A_{\rm clr}+\mathsf E_{A,f},
\qquad
\operatorname{im}\mathsf E_{A,f}\subset U_f.
\tag{8}
$$

Its Fourier character remains in both terms of (8). In particular, an unmarked auxiliary does not acquire a Fourier mark, and an exposed original root does not lose its mark.

If the source estimate requires exposing \(j\) rows from \(\mathsf E_{A,f}\) in a summand of (7), the common-image determinant identity gives

$$
h+j\le H_f.
\tag{9}
$$

This is one joint row-space bound. It is stronger than adding separate upper bounds for marked and unmarked row exposure. Retain each raw marked row on \(A\); only its cleared analytic moment enters any later signed-core Fourier deformation.

Consequently the number of exceptional physical directions after both operations obeys

$$
\boxed{
K=f+h+j\le f+H_f\le(1+c_0)f.
}
\tag{10}
$$

If a particular representation uses a fixed number of copies of each exposed coordinate, its explicit alphabet has the corresponding fixed multiple of (10). The common central population \(D-f-h\) remains inside the signed core and does not enter the active count.

## Exact zero-far cancellation

For \(f=0\), there is no positive primitive and no far light provider. All auxiliary central paths and original roots remain in the central phase neighborhood. The scalar pole phases are near \(1/3\) and \(-1/3\), while ratios of two central coordinates stay in the separated neighborhood of phase zero.

The complete product homotopy between \(\gamma_B\) and \(\gamma_b\), with the common endpoints in (2), is therefore scalar-pole-free. The regular physical source is holomorphic on its stated collar. Each one-variable relative homotopy has fixed endpoints; its connector terms are already included in \(\gamma_i\). No original-root path or endpoint is moved.

Equivalently, the common clearing has degree zero:

$$
H_0=0,\qquad T_0=I,\qquad
\mathsf M_B=\mathsf M_b=\mathsf C_0.
\tag{11}
$$

The original marked moment block is the same on the two sides. Thus

$$
\boxed{
\mathcal R_{D,0}
=\frac1{D!}
\left\langle\gamma_B^D-\gamma_b^D,\Omega_D\right\rangle
=0.
}
\tag{12}
$$

This includes the empty-degree case. It is a cancellation of the complete central block before taking an absolute value. It does not follow by artificially attaching a positive primitive to the \(B\) branch.

Every nonzero term of (3) therefore has \(f\ge1\). Its \(f\) actual far coordinates supply the geometric far population, and (10) charges all exposed central directions to that same population.

## Full block under a baseline change

At fixed actual \(Y\), another central baseline may have

$$
C_f'=C_f+\Delta_f,\qquad
E_{i,f}'=E_{i,f}-\Delta_f.
\tag{13}
$$

The physical moments \(C_f+E_{i,f}\) are unchanged. Therefore the complete sum over \(h\) in (7) is unchanged exactly. Keeping a separate formal marker \(w\) on the defects would give

$$
C_f'+wE_{i,f}'
=C_f+wE_{i,f}+(1-w)\Delta_f,
\tag{14}
$$

which explains why a particular defect degree is frame-dependent. At \(w=1\), this ambiguity disappears.

For scalar continuation, the natural local unit is \(\mathcal R_{D,f}\), with its full finite \(h\)-sum and any joint marked-row exposure retained. A separate active degree \(K=f+h+j\) is useful for estimating the size of its raw representation; it is not asserted to be an invariant physical scalar coefficient.

Baseline invariance concerns the conditional moment splitting at the same actual far coordinates. It does not identify two different choices of geometric angular cut or two independently reselected reference-endpoint decompositions.

## Local analytic scalar chart

Fix a small scalar phase patch about \(t=u=e^{2\pi i/3}\) and choose branches

$$
\lambda_t=\log t-\frac{2\pi i}{3},
\qquad
\lambda_u=\log u-\frac{2\pi i}{3},
\qquad
\lambda=\frac{\lambda_t+\lambda_u}{2}.
\tag{15}
$$

For the equal real-radius slice, \(\lambda=\delta\). A holomorphic continuation of the three logarithmic levels is

$$
h_b=-\frac{\lambda}{2},\qquad
h_B=\frac{9\lambda}{8},\qquad
\mu=\frac{5\lambda}{16}.
\tag{16}
$$

The common reference endpoints are

$$
p_\pm(t,u)
=e^{\pm2\pi iW}
\exp\!\left[
\frac5{32}
\left(\log t+\log u-\frac{4\pi i}{3}\right)
\right].
\tag{17}
$$

Use fixed angular parameter intervals for every arc and the complete connector from each roof endpoint to \(p_\pm\). On the real-radius slice these are the actual fixed angular cuts of (2). On its complex neighborhood the paths are their chosen holomorphic continuations; their physical arguments can shift by the imaginary parts of (16). Shrink the patch within the unused angular margins, so that every far arc and connector remains outside a fixed smaller central neighborhood.

Equivalently, at a fixed positive base radius one may hold the roof contours constant on a sufficiently small complex neighborhood and continue only the prescribed common endpoints. The strict common-band and angular guards persist locally. These are choices of a local analytic contour chart, not a claim that a prescription involving \(|t|\) or \(\arg t\) is holomorphic.

The positive primitive is continued with its whole boundary and original anchor pool. The finite clearing pool and matrix are chosen analytically on the same chart. All source fields are held fixed until the moment equality is formed. At a finite source cutoff and finite generic regulator, every coefficient in (4) is an integral of a holomorphic differential over this compact holomorphic family of relative paths. Parameter differentiation may be performed under these integrals. Hence

$$
\boxed{
(t,u)\longmapsto\mathcal R_{D,f}(t,u)
\quad\hbox{is holomorphic on this chosen local chart.}
}
\tag{18}
$$

The original grouped face limit and source expectation can be passed through this statement when their supplied local uniform bounds hold. The finite polynomial coefficient extraction, central determinant identity, and \(h\)-sum commute with that operation.

Thus one may evaluate the full local block on the admissible active-radius slice

$$
\delta_f=c_1\beta f/N,
\qquad f\ge1,
\tag{19}
$$

using (10) in the raw-kernel and source bounds there. Equation (18) does not identify this value with the value at another scalar radius.

## Scope of scalar assembly

A relative period can acquire endpoint or cut-discriminant contributions when a scalar pole crosses one of its moving endpoint chains. Even when the full unmarked function is meromorphic, an individual marked relative period can have an endpoint logarithmic continuation. A complete scalar Cauchy deformation must retain these induced currents, in addition to the physical scalar-pole strata and every radial or angular edge.

Freezing the actual endpoints while moving to the analytic reference in (17) also requires the full bridge current. Over a large ratio of exterior radii, that bridge need not stay in the branch band of width \(13\delta/16\); the common-band guard is not automatically a bridge guard.

No global scalar-torus matching or bound for these additional scalar-edge currents is proved here. The established local structure is the exact fixed-\(f\) physical block (4), its common-row reduction (7)–(10), zero-far cancellation (12), clearing-baseline invariance of the full insertion sum, and local analyticity (18) for the chosen completed contour family.
