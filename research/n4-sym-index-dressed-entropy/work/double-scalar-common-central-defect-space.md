# Common defect space for central contour colors

Date: 2026-10-22. All completed central contour colors can use one pole-clearing row operation. Their analytic bulk moments then coincide, while every remaining color discrepancy occupies the same finite set of boundary rows. This supplies the common defect-space hypothesis needed to truncate the signed Abel polynomial before expanding its many central contour colors.

The conclusion is a whole-family algebraic interface, not a norm for a raw boundary current. The source, original Fourier-marked subset, affine trace scalar, and stopping faces remain in the same operation. The new deduction awaits independent review.

The complete circle family is [central defect resummation](double-scalar-central-defect-resummation.md). The exact row operation and its raw currents are [boundary row source](double-scalar-boundary-row-source.md). The resulting polynomial truncation is [Abel finite-rank collapse](double-scalar-abel-finite-rank-collapse.md), and its far-slot version is [Abel marked-degree collapse](double-scalar-abel-marked-degree-collapse.md).

## One physical family before color expansion

Retain the universal \(p,b,q_i,R,B\) circles of the resummed identity, with their original coefficients and factorials. Do not yet expand the signed Abel polynomial into independently estimated circle monomials.

First complete every adjacent auxiliary angular cut, including the connecting faces and the prescribed scalar tubes. Choose a common central angular interval and common reference endpoints. The central representative of each contour color \(i\) is a path \(\gamma_i\), with the endpoint connectors required to satisfy

$$
\partial\gamma_i=\partial\gamma_*.
\tag{1}
$$

The paths need not have the same height. Their differences may contain actual pole tubes or stopping-face pieces. The relation (1) concerns their complete inherited currents. Replacing them by bare arcs with different endpoints would change the analytic bulk and invalidate the collapse below.

Now polarize the full symmetric physical current in its far slots and hold their actual coordinates \(Z\) fixed. This includes the positive primitive slots; their number is denoted by \(m\). Let \(q\) denote the total number of far and positive physical slots in this conditional operation. The central one-variable source is the same physical function of \(Z\) for every color. It does not depend on the arbitrary name of the contour on which a far coordinate was integrated.

Keep the original source-field realization fixed until the moment identity is formed. The collective insertion and the original field expectation are applied afterward. Any auxiliary-field representation needed for the enlarged central trace scalar is retained as well. In particular, the original marked trace condition does not set the enlarged core trace to zero.

## A single clearing operator

Let \(\mathcal U\) be one fixed central homotopy domain containing all these paths and their completed deformations. Use a finite clearing polynomial \(P(z;Z)\) for the union of the actual light-pole families that can occur in this domain. It is enough to include a fixed finite superset of that pool, so its degree and the boundary-row index set do not jump at a provider collision or a stopping wall.

The existing light-source construction gives degrees

$$
d_++d_-=d\le Cq,
\tag{2}
$$

provided the physical mass-normal range and nonzero nome-layer guards of that construction hold on \(\mathcal U\). This is the same fixed-domain hypothesis used for the source estimate. No individual narrow contour gap enters the degree count.

Let \(a_i(z)\) and \(b_j(w)\) be the two moment alphabets of the enlarged central core. The common triangular row matrix \(T(Z)\), with determinant one, satisfies

$$
e_i(z;Z)=\sum_rT_{ir}(Z)a_r(z)-P(z;Z)a_i(z),
\qquad e_i=0\quad(i\notin\mathcal B),
\tag{3}
$$

where \(\mathcal B\) consists of at most \(d\) fixed boundary rows. Neither \(T\), \(P\), nor \(\mathcal B\) is chosen separately for individual contour monomials.

For the unmarked central moment matrix on color \(i\), the exact identity is

$$
T\mathsf M_i=\mathsf Y_i+\mathsf E_i,
\tag{4}
$$

with

$$
(\mathsf Y_i)_{ab}
=\int_{\gamma_i}P(z)a_a(z)b_b(w)\,d\mu_0,
\qquad
(\mathsf E_i)_{ab}
=\int_{\gamma_i}e_a(z)b_b(w)\,d\mu_0.
\tag{5}
$$

The measure \(d\mu_0\) is the original unmarked physical one-variable weight at these fixed fields and far coordinates. It contains no original-root Fourier mark. All light factors and source coefficients remain unchanged.

Because the cleared weight is holomorphic on \(\mathcal U\), the completed same-endpoint deformation gives

$$
\mathsf Y_i=\mathsf Y_*
\qquad\hbox{for every central color }i.
\tag{6}
$$

Any pole tube in the raw deformation has zero period for this holomorphic cleared weight. Adjacent artificial angular faces cancel with their original orientations. Actual original-root endpoint faces are external parameters; the original-root coordinates have not moved.

Thus, putting \(\mathsf C=\mathsf Y_*\), every transformed central moment has the form

$$
\boxed{T\mathsf M_i=\mathsf C+\mathsf E_i,
\qquad
\operatorname{im}\mathsf E_i
\subseteq\operatorname{span}\{e_a:a\in\mathcal B\}.}
\tag{7}
$$

Here \(e_a\) on the right denotes a standard coordinate vector, not the Laurent function in (3). Equivalently, \(\mathsf E_i=U_{\mathcal B}V_i\) with the same \(n\times d\) inclusion matrix \(U_{\mathcal B}\) for every color. The unrestricted matrices \(V_i\) retain the raw paths, all singular weights, and every stopping prescription.

Equation (7) is stronger than asserting \(\operatorname{rank}\mathsf E_i\le d\) separately. Separate low ranks do not bound the dimension of their joint span and would not justify high-degree cancellation.

## Stopping face remains in the boundary rows

Form (4) at finite generic regulators and with the common finite realization of the clipped currents. It holds pointwise in every outer parameter. The common index set \(\mathcal B\) is fixed throughout the chosen parameter family.

Apply the inherited outer current to the complete identity, including the parameter dependence of \(T\), \(P\), and the physical source. Endpoint restrictions and stopping-face derivatives therefore act on the same equality. The functions \(e_i\) outside \(\mathcal B\) vanish identically in all parameters, so their restrictions and derivatives remain zero. Likewise, the holomorphic bulk relation (6) is an identity of the completed family, rather than a pointwise bound to be differentiated later.

This does not assert bounded total variation for separately clipped pole tubes. If a boundary value is defined through a grouped limit, the identities are used at finite regulator first and passed through that same grouped limit. An independently indented or independently differentiated summand is not substituted.

When a retained discrepancy is expressed instead by a complete pole-jet residue matrix, all colors can use the same union of pole jets. A common row or common column space then suffices. If both types of defects occur, their dimensions add; they are not replaced by the larger of the two dimensions. The row construction (7) already gives one common space of size \(d=O(q)\) for the whole cleared-path family.

## Determinantal color algebra

Let \(\mathsf A(\lambda)\) denote the original Fourier-marked moment contribution, including any other common coefficient variables. It need not equal \(\mathsf C\). Since \(\det T=1\), applying the same row operation to the full generating matrix does not change its determinant.

For arbitrary scalar color variables \(u_i\), the determinant

$$
\det\left(T\mathsf A(\lambda)
+z\mathsf C+\sum_i u_i\mathsf E_i\right)
\tag{8}
$$

has total degree at most \(d\) in the \(u_i\). More than \(d\) selected defect columns have their images in the same \(d\)-dimensional space and hence have zero determinant. This argument holds for every original-marked matrix and every common central population.

Moment symbols are evaluated by this determinant polarization; they are not multiplied as ordinary matrices. In that evaluation, the Abel common-translation identity becomes

$$
\frac{P_D(C+E_1,\ldots,C+E_D)}{D!}
=
\sum_{a=0}^{\min(D,d)}
\frac{C^{D-a}}{(D-a)!}
\frac{P_a(E_1,\ldots,E_a)}{a!}.
\tag{9}
$$

If \(h\) and every \(q_i\) have the same bulk, the annular arguments \(h-q_i\) consist entirely of discrepancies. Their degree-\(c\) Abel operation therefore vanishes for \(c>d\) in this common determinant. This conclusion is obtained before taking absolute values or expanding the central colors into assignments.

With \(f\) marked far slots retained, the corresponding total nonbulk degree is at most \(f+d\). The marked-degree identity makes the surviving exceptional polynomial depend only on the first \(f+d\) contour levels. Its many remaining central slots keep the single bulk factor \(C^{D-f-h}/(D-f-h)!\). The exact coefficient bounds are given in the two linked Abel-collapse notes.

## Order of the global operation

The useful order is fixed by the current identities:

1. Retain the whole resummed Abel family with universal circle colors and its original factorials.
2. Complete the adjacent angular cuts and all inherited side currents, then polarize far slots while holding their full coordinates and source values.
3. Apply one clearing matrix to every central color and use the common holomorphic bulk (7).
4. Perform the signed Abel cancellation and the determinant defect-degree truncation.
5. Only then choose norm estimates or occupancy-dependent broad contour representatives for the surviving exceptional colors, retaining their complete currents.

If distinct monomials are first assigned unrelated broadened paths or unrelated source norms, there need not be one set of color matrices to which (9) applies. That premature operation would destroy the cancellation being used here. Conversely, the exact common-bulk identity does not depend on the number of original narrow circle levels; their analytic parts all deform to the same \(\gamma_*\).

The surviving boundary minors still have the raw determinant representation of boundary row source. They expose at most \(d\) actual coordinates, preserve both vector-zero sets, and keep their original factors and normalizations. They are not replaced by separate scalar activities.

The established result is a common \(O(q)\)-dimensional discrepancy space for the complete central contour family, including its stopping currents. Together with the Abel identities it removes a combinatorial cost proportional to the total central population. A uniform analytic bound for the resulting raw exceptional current and the physical enlarged-core source remains a separate step.
