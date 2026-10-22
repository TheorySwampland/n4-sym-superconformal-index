# Scalar transport of the active degree

Date: 2026-10-22. The marked degree \(K=f+h\) has a controlled transport law when the complete scalar-dependent contour family uses fixed angular cuts and one uniform clearing space. Changes of the common bulk mix a degree-\(K\) coefficient only with operations whose actual exceptional degree lies between \(K\) and \(f+H\). The normalized transition mass is at most \(2^{H+1}\). The entire fixed-\(f\) block is exactly independent of this bulk choice after summing its defect degrees.

Endpoint and cut discriminants require their own retained currents. Their local full-density bookkeeping records a far/central residue transfer with one marker per physical slot. This is a formal retained-current budget conditional on one common transported physical realization, not a proved matching of conditional determinants with different core ranks or a globally flat coefficient. Local holomorphic contour charts alone do not prove that an isolated coefficient is globally meromorphic, and no outer-radius Cauchy bound is asserted here.

The grading and its factorials are [Abel marked-degree collapse](double-scalar-abel-marked-degree-collapse.md). The common clearing operation is [common central defect space](double-scalar-common-central-defect-space.md), with its determinant ideal in [Abel finite-rank collapse](double-scalar-abel-finite-rank-collapse.md). The original full-family identity is [central defect resummation](double-scalar-central-defect-resummation.md). The proved local fixed-\(f\) analytic unit is [fixed far analytic block](double-scalar-fixed-far-analytic-block.md).

## One clearing space over the scalar family

First polarize the full physical current in its far coordinates and retain their actual values and all source-field parameters. Include positive primitive slots among these far slots. For a fixed far population \(f\), choose one finite superset of the central light-pole families on the entire scalar-transport domain. Use its clearing polynomial, triangular matrix \(T\), and boundary-row index set \(\mathcal B\) for every contour color and every scalar parameter in that domain.

Assume the fixed source-domain and nonzero nome-layer margins used by the common clearing theorem. A bounded physical normal range then permits

\[
H=|\mathcal B|\le C f.
\tag{1}
\]

The degree is chosen from the union pool, not changed whenever a pole crosses a stopping path. Provider collision can reduce an actual pole degree without changing this chosen superset.

For every central color,
\[
T\mathsf M_i=\mathsf C+\mathsf E_i,\qquad
\operatorname{im}\mathsf E_i\subseteq
U_{\mathcal B}:=\operatorname{span}\{e_a:a\in\mathcal B\}.
\tag{2}
\]
All quantities may depend holomorphically on the retained far coordinates and scalar parameters. At each fixed value they use the same physical source and alphabets. The original marked matrix is transformed by the same determinant-one matrix \(T\).

The fixed row support is stable under parameter differentiation, endpoint restriction, and grouped residue operations: the other rows vanish identically, not merely at a selected parameter value. More concretely, a complete central crossing current has
\[
T\,\Delta\mathsf M_i
=\Delta\mathsf C+\Delta\mathsf E_i
=\Delta\mathsf E_i.
\tag{3}
\]
The cleared bulk weight is holomorphic on the completed crossing domain, so its closed residue current is zero. The raw crossing, including its stopping faces and source derivatives at a confluent pole, remains in the same boundary rows.

Equation (3) is the reason that an actual crossing need not introduce a new bulk population. It must be applied to the complete current, before taking norms or assigning a separate prescription to a pole summand.

## Exact change of common bulk

Let \(\eta\) mark far slots and \(w\) mark central defects. For the Abel current write
\[
\mathcal A_D(\eta,w)
=\frac1{D!}P_D(C+\eta F_i+wE_i)_{i=1}^D.
\tag{4}
\]
The \(F_i\) remain physical far-contour symbols. They are not additional matrices in the central determinant.

Suppose a second common decomposition of the same transformed central colors has
\[
C'=C+\Delta,\qquad E_i'=E_i-\Delta.
\tag{5}
\]
If both decompositions use (2), then \(\Delta\) belongs to that same common defect space. The Abel translation identity gives
\[
\boxed{
\mathcal A_D'(\eta,w)
=
\sum_{a=0}^{D}
\frac{(1-w)^a\Delta^a}{a!}\,
\mathcal A_{D-a}(\eta,w).
}
\tag{6}
\]
The same formula holds for the bounded-level difference
\[
\mathcal G_D(\eta,w)
=\frac{
(C+\eta F_B+wE_B)^D
-
(C+\eta(F_b+\Pi)+wE_b)^D}{D!},
\tag{7}
\]
where \(\Pi\) is the complete positive primitive. This is the marked version of the whole correction \([B^D-(b+\rho)^D]/D!\).

All products in (6) are polarized currents acting on the same full physical density of total degree \(D\). In particular, \(\Delta^a\mathcal A_{D-a}\) does not replace the source by a source at lower physical rank.

The common defect ideal annihilates products of degree greater than \(H\). Thus \(a>H\) contributes zero. More precisely, if an old coefficient has defect degree \(j\), then
\[
\Delta^a\,(\text{old degree-}j\text{ coefficient})=0
\quad\text{when }a+j>H.
\tag{8}
\]
Extracting the coefficient with \(f\) far slots and \(h\) displayed defect marks gives
\[
\boxed{
\mathcal A'_{D;f,h}
=
\sum_{a=0}^{H}\frac{\Delta^a}{a!}
\sum_{b=0}^{\min(a,h)}
(-1)^b\binom ab\,
\mathcal A_{D-a;f,h-b}.
}
\tag{9}
\]
Terms violating \(a+h-b\le H\) vanish.

The actual exceptional degree of a surviving term on the right is
\[
K_{\rm actual}=f+(h-b)+a.
\]
Consequently
\[
\boxed{
K=f+h\le K_{\rm actual}\le f+H.
}
\tag{10}
\]
With (1) and \(f\le K\), this is a window \([K,C'K]\), not a window extending to the total auxiliary degree.

Keep \(\Delta^a/a!\) as its normalized defect operation. The scalar coefficient mass in (9) is at most
\[
\sum_{a=0}^{H}2^a=2^{H+1}-1.
\tag{11}
\]
This is a coefficient bound, not an absolute norm for the raw defect operation.

At \(w=1\), every term with \(a>0\) in (6) vanishes. Therefore
\[
\boxed{
[\eta^f]\mathcal A_D'(\eta,1)
=[\eta^f]\mathcal A_D(\eta,1),
}
\tag{12}
\]
and likewise for (7). The whole fixed-\(f\) block is invariant under a change of common bulk; individual \(h\)-coefficients generally are not.

## Flat connection for the bulk choice

Introduce a formal variable \(v\) for total physical degree and set \(\mathscr A=\sum_Dv^D\mathcal A_D\). Equation (6) is
\[
\mathscr A'
=\exp\!\bigl[v(1-w)\Delta\bigr]\mathscr A.
\tag{13}
\]
The exponential truncates in the common defect ideal. Infinitesimally, a change only of the common bulk frame obeys
\[
d\mathcal A_D=(1-w)\,d\Delta\,\mathcal A_{D-1},
\qquad
\nabla=d-v(1-w)\,d\Delta.
\tag{14}
\]
This translation connection is flat because its coefficients commute and \(d^2\Delta=0\). It describes changes of splitting, not the separate physical derivative of the source.

Successive changes compose by adding their \(\Delta\)'s. If all changes use the one space in (2), the nilpotence bound stays \(H\), independently of the number of stopping walls or local charts. One must not multiply an independent \(2^H\) loss for every change.

If two clearing matrices are compared, first apply their relative determinant-one row transformation to the entire generating matrix, including the original marked contribution. The difference of the two resulting bulks lies in the sum of the transformed old and new boundary spaces. Its dimension is at most the sum of their dimensions. Choosing the uniform clearing superset at the outset avoids a growing union along the transport.

## Holomorphic bounded-level chart

For the common radial scalar transport, fix phase bases \(t_0,u_0\) and write
\[
t=t_0e^\lambda,\qquad u=u_0e^\lambda,\qquad
b=e^{-\lambda/2},\qquad
B=e^{9\lambda/8}.
\tag{15}
\]
The positive primitive has its inherited narrow contour about the nodes at level \(\lambda\). Choose its logarithmic boundaries at \((1-c)\lambda\) and \((1+c)\lambda\), with sufficiently small fixed \(c>0\). These boundaries depend holomorphically on \(\lambda\); on the positive real slice the logarithmic half-width is \(c\lambda\).

At the canonical phase bases, a common central reference level is
\[
r_*(\lambda)=e^{5\lambda/16}.
\tag{16}
\]
More generally, with fixed local logarithm branches, the common endpoints may be taken at
\[
z_\pm(t,u)=e^{\pm iW}
\exp\!\left[\frac5{32}
\bigl(\log t+\log u-4\pi i/3\bigr)\right].
\tag{17}
\]

For a roof of logarithmic level \(a\lambda\), parameterize its central arc by \(z=e^{a\lambda+i\theta}\), with \(\theta\) in one fixed interval. Join each endpoint to the common reference endpoint by linear interpolation of the logarithms. Both the arc and these endpoint connectors depend holomorphically on \(\lambda\), and all completed central colors have the same boundary.

For real positive \(\lambda\), the angular cuts stay fixed. On a sufficiently small complex chart the same parametrizations remain inside their fixed angular margins. The three levels \(b,B,\rho\) have bounded coefficients of \(\lambda\); no sequence of \(K\lambda\) or \(D\lambda\) radial levels is introduced.

On each pole-free product chart, integration of the full holomorphic source over these parametrized relative currents gives a holomorphic coefficient family. Neighboring charts are joined using the actual complete crossing currents. Equation (3) puts every central crossing discrepancy into the uniform nonbulk space. Far-only crossings retain their physical far slots and their full coupled residue current.

This gives a holomorphic local realization of the grading and a controlled continuation between such charts. It does not remove scalar discriminants from the parameter plane.

## Marked endpoint and cut current

The boundary bookkeeping must also retain the markers. Let \(\gamma^{\rm c}\) and \(\gamma^{\rm f}\) be complementary pieces of one closed contour, completed to a common pair of reference endpoints. If \(L=\partial\gamma^{\rm c}=-\partial\gamma^{\rm f}\), then
\[
\partial(\gamma^{\rm c}+\eta\gamma^{\rm f})
=(1-\eta)L.
\tag{18}
\]
This boundary cancels at \(\eta=1\); it generally does not cancel for the marked generating current.

The relative current therefore includes the boundary component \((1-\eta)L\), its scalar-transport prism, and all their product faces. Equivalently, retain the pair consisting of the chain and its displayed boundary. Tensor products retain every higher-codimension corner. These are part of the transported marked current, not omitted endpoint errors.

When a scalar pole crosses a shared far/central endpoint, the local Cauchy identity transfers the same full residue current \(R_i\) from one piece to the other. The cleared central bulk has zero pole residue, so the surviving central return is nonbulk. At the physical-current level the transfer is
\[
F_i\longmapsto F_i-R_i,\qquad
E_i\longmapsto E_i+R_i,
\tag{19}
\]
with the sign reversed for the opposite crossing orientation. Its marked contribution is
\[
\boxed{(w-\eta)R_i.}
\tag{20}
\]
The captured slot and its actual source value remain present. Equations (19)–(20) are exact local boundary bookkeeping for the same full density. They do not identify the adjacent fixed-\(f\) conditional determinants, whose central core ranks differ, and do not prove a globally flat coefficient. Formula (19) does not turn an uncaptured far contour into a matrix; a moment defect interpretation would require the same complete residue operation and a common transported physical realization.

Unlike a common-bulk shift, the bookkeeping expression (20) is homogeneous in total nonbulk degree. It exchanges the far and defect descriptions of one physical exceptional slot. An iterated endpoint or product-corner residue carries one such degree for each captured slot. This gives a formal active-slot budget for the retained full-density currents, although \(f\) and \(h\) separately can change; compatibility with adjacent conditional determinants remains an additional requirement.

Any comparison of adjacent classifications must use the union clearing pool of a common transported block. An isolated face may have fewer geometrically far coordinates; recomputing \(H\) from that face alone would discard inherited providers. Conditional on such a common physical realization, the bookkeeping retains an \(O(K)\) budget. This note does not construct that global matching.

This is also why bare far arcs are insufficient. Already an integral of \(H(z,\lambda)/(z-p(\lambda))\) over an open arc can acquire logarithmic monodromy when \(p(\lambda)\) crosses an endpoint. Its jump is the full residue evaluation. The marked endpoint currents in (18)–(20) retain that jump; freezing the angular coordinates does not make it disappear.

## Scalar Cauchy with the retained correction

Choose a scalar continuation domain with cuts and small excisions around every relevant discriminant. Its oriented boundary must include the outer contour, any inner contour, the banks of the continuation cuts, and the small boundaries around scalar and endpoint/cut discriminants. On a branch where the transported coefficient \(I_K\) is holomorphic,
\[
I_K(\lambda_0)
=\frac1{2\pi i}
\int_{\partial\Omega}
\frac{I_K(\lambda)}{\lambda-\lambda_0}\,d\lambda.
\tag{21}
\]
The discontinuities on cut banks are precisely the retained physical and boundary crossing currents. This is coefficientwise Cauchy for the completed relative family. It is not the assertion that \(I_K\) has only isolated physical scalar poles.

For a target radial scale \(\lambda_K\asymp\beta K/N\), the bounded charts (15) fit the fixed source width when their maximum scale is a sufficiently small multiple of \(\beta\). The bulk-frame conversion uses only the window (10), so this scale is comparable, up to fixed constants, to the scale of every resulting exceptional operation. Its transition coefficient cost is controlled by (11). Endpoint transfers have the formal budget described above, conditional on one common transported physical realization.

The remaining inner boundary, polar currents, and endpoint/cut discontinuities in (21) still require their actual estimates or cancellations. An outer-radius estimate alone is not a bound for the original coefficient. The established conclusions here are the exact common-space gauge law and local fixed-\(f\) analytic compatibility. The \(O(K)\) budget for a complete continuation is formal and conditional on one common transported physical realization; no global matching or globally flat coefficient is proved. All displayed current identities retain the original source and Fourier marks.
