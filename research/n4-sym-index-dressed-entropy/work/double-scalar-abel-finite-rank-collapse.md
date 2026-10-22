# Abel collapse with a common finite-rank defect

Date: 2026-10-22. After moment contours have one common bulk matrix and a common finite-dimensional defect space, the normalized Abel–Goncharov current truncates exactly in defect degree. A current of arbitrary degree \(d\) becomes a common bulk population with at most \(H\) defect slots, with normalized coefficient mass at most \(2^H\). If both endpoints of every annular difference have the same bulk, its entire degree-\(c\) current vanishes for \(c>H\).

The products in this theorem are determinant-polarized products of moment symbols. They are not ordinary matrix multiplication. A common image space or a common coimage space suffices. Separate rank bounds on individual contour differences do not suffice.

The polynomial identity comes from [pure annular attached current](double-scalar-annular-current.md). The completed physical moment defect is [finite-rank central defect](double-scalar-finite-rank-central-defect.md), and the family to which the annular truncation applies is [central defect resummation](double-scalar-central-defect-resummation.md). Establishing one common bulk and one common defect space for the actual contour family remains a geometric hypothesis of the theorem.

## Determinant polarization

Let \(L\) and \(R\) be \(n\)-dimensional complex vector spaces. Identify an \(n\times n\) moment matrix with an element of \(L\otimes R^*\). Use the commutative graded algebra

$$
\mathscr B
=\bigoplus_{d=0}^n
\left(\bigwedge^d L\otimes\bigwedge^d R^*\right),
\qquad
(\alpha\otimes\beta)(\gamma\otimes\eta)
 =(\alpha\wedge\gamma)\otimes(\beta\wedge\eta).
\tag{1}
$$

The two exterior signs cancel when factors are interchanged. Thus ordinary commutative polynomial identities apply to these degree-one matrix symbols.

Fix compatible volume forms and let \(\operatorname{vol}\) evaluate the top-degree component. The normalization is

$$
\operatorname{vol}\!\left(\frac{M^n}{n!}\right)=\det M.
\tag{2}
$$

For an arbitrary base matrix \(T\), contour colors \(M_i\), and nonnegative integers \(k_i\) with \(\sum_i k_i=d\le n\),

$$
\boxed{
\left[\prod_i z_i^{k_i}\right]
\det\!\left(T+\sum_i z_iM_i\right)
=
\operatorname{vol}\!\left[
\frac{T^{n-d}}{(n-d)!}
\prod_i\frac{M_i^{k_i}}{k_i!}
\right].
}
\tag{3}
$$

Equation (3) is the mixed Andreief normalization. In particular, a contour block with its own \(1/k_i!\) is represented by the corresponding divided power in (3). No additional label factorial is needed.

The matrix \(T\) may contain the original Fourier-marked moment matrix and other coefficient-tracked populations. It need not be invertible. Every identity below holds before extracting their coefficients, so it preserves those marked populations.

## Common defect condition

Suppose the contour colors have the form

$$
M_i=C+E_i.
\tag{4}
$$

Any one of the following conditions is sufficient for a defect-degree bound \(H\):

* There is one subspace \(U\subseteq L\), \(\dim U\le H\), such that \(\operatorname{im}E_i\subseteq U\) for every color.
* There is one subspace \(W\subseteq R^*\), \(\dim W\le H\), containing the row space of every \(E_i\).
* More generally, every linear combination \(\sum_i z_iE_i\) has rank at most \(H\).

The first condition can be written \(E_i=U_0V_i\), with one common \(n\times H\) matrix \(U_0\). The second can be written \(E_i=U_iV_0\), with one common \(H\times n\) matrix \(V_0\). A fixed set of \(H\) possibly nonzero output rows is an instance of the first condition; a fixed set of \(H\) input columns is an instance of the second.

In particular, boundary-row entries may vary arbitrarily with the contour color: common row indices are sufficient. A residue-jet term \(U_{\rm jet}C_iV_{\rm jet}^{\mathsf T}\) plus a boundary-row term supported on one fixed row set has common image contained in the span of \(U_{\rm jet}\) and the corresponding coordinate vectors in \(L\). Its sufficient dimension is \(H_{\rm jet}+H_{\rm boundary}\), with any overlap counted only once.

Under these conditions,

$$
\boxed{
E_{i_1}\cdots E_{i_{H+1}}=0
\quad\hbox{in }\mathscr B,
}
\tag{5}
$$

including repetitions and arbitrary choices of the colors. For a common image, the left exterior factor lies in \(\bigwedge^{H+1}U=0\). The common row-space proof uses the right exterior factor. For the general pencil condition, expand
\((\sum_i z_iE_i)^{H+1}=0\) and compare coefficients.

Multiplying (5) by arbitrary bulk, original-marked, or other matrix symbols still gives zero. Equivalently,

$$
\det\!\left(T+zC+\sum_i u_iE_i\right)
\quad\hbox{has total degree at most \(H\) in the \(u_i\)}.
\tag{6}
$$

This is a joint polarization statement, not only a bound on each separate color.

If two distinct types of defect satisfy

$$
E_i=U_0A_i+B_iV_0,\qquad
\operatorname{rank}U_0\le H_{\rm L},\quad
\operatorname{rank}V_0\le H_{\rm R},
\tag{7}
$$

then the sufficient bound is \(H=H_{\rm L}+H_{\rm R}\). Indeed every pencil in (7) has rank at most that sum. One cannot replace the sum by the maximum without another common-space identity.

For example, \(E_1=\operatorname{diag}(1,0)\) and \(E_2=\operatorname{diag}(0,1)\) each have rank one, but
\(\det(I+sE_1+tE_2)=1+s+t+st\). Their mixed degree-two product is nonzero. Likewise, the two \(2\times2\) matrix units \(e_1e_2^{\mathsf T}\) and \(e_2e_1^{\mathsf T}\) can belong respectively to a one-dimensional common image and a one-dimensional common row space, while their mixed product remains nonzero. These examples distinguish (5) from separate rank estimates.

## Normalized Abel translation

Let \(P_0=1\), and define the ordered Abel–Goncharov polynomials by

$$
P_d(x_1,\ldots,x_d)
=-\sum_{a=0}^{d-1}
(-1)^{d+a}\binom da
P_a(x_1,\ldots,x_a)x_d^{d-a}.
\tag{8}
$$

Their common-translation identity, valid in every commutative algebra over \(\mathbb C\), is

$$
\frac{P_d(C+E_1,\ldots,C+E_d)}{d!}
=
\sum_{a=0}^d
\frac{C^{d-a}}{(d-a)!}
\frac{P_a(E_1,\ldots,E_a)}{a!}.
\tag{9}
$$

One proof uses
\[
G_d(x;x_1,\ldots,x_d)
=\sum_{a=0}^d(-1)^a\binom da
P_a(x_1,\ldots,x_a)x^{d-a}.
\]
The recurrence gives \(G_d'=dG_{d-1}\) and \(G_d(x_d)=0\). Translating the argument and every node by the same constant preserves these defining relations, yielding (9). Thus the identity applies to (1) without a matrix-commutation assumption.

Every \(P_a(E_1,\ldots,E_a)\) is homogeneous of defect degree \(a\). Combining (5) and (9) proves the exact collapse

$$
\boxed{
\frac{P_d(M_1,\ldots,M_d)}{d!}
=
\sum_{a=0}^{\min(d,H)}
\frac{C^{d-a}}{(d-a)!}
\frac{P_a(E_1,\ldots,E_a)}{a!}
\quad\hbox{in }\mathscr B.
}
\tag{10}
$$

The order of the contour colors is retained: the degree-\(a\) term uses the first \(a\) colors of the original ordered polynomial. No permutation of contour levels is assumed.

Pairing (10) with \(T^{n-d}/(n-d)!\) and applying (3) gives the exact mixed-determinant identity with all original marked populations. It holds even when \(d\) is much larger than \(H\). The remaining \(d-a\) common-bulk slots are absorbed into the same determinant; they are not asserted to vanish.

## Coefficient mass

For a composition \(n_1+\cdots+n_\ell=a\), put \(s_j=n_1+\cdots+n_j\). The normalized expansion is

$$
\frac{P_a(E_1,\ldots,E_a)}{a!}
=
\sum_{\substack{\ell\ge1\\n_1+\cdots+n_\ell=a\\n_j\ge1}}
(-1)^{a+\ell}
\prod_{j=1}^{\ell}\frac{E_{s_j}^{n_j}}{n_j!},
\qquad a\ge1.
\tag{11}
$$

There are \(2^{a-1}\) ordered compositions. Each displayed normalized colored block product has coefficient of modulus one. The total scalar coefficient mass in the truncated expansion (10) is therefore at most

$$
\boxed{
1+\sum_{a=1}^{\min(d,H)}2^{a-1}
=2^{\min(d,H)}\le2^H.
}
\tag{12}
$$

There is no remaining \(\binom da\) or \(d!\): the population factorials in (9) already absorbed the label assignments. This bound concerns the normalized colored expansion before optional merging of identical contour labels.

Equation (12) removes a combinatorial dependence on all \(d\) contour colors. It does not bound the defect entries, the physical field expectation, or the minors of a large moment matrix. Any subsequent minor enumeration can still have a cost depending on \(H\log(n+1)\); the algebra does not replace that analytic step by a scalar coefficient bound.

## Same-bulk annular truncation

Suppose the endpoint moment and every level moment share the same bulk:

$$
M_h=C+E_h,\qquad M_i=C+E_i,
\tag{13}
$$

and include \(E_h\) in the same joint defect space as all \(E_i\). Then

$$
\mathsf A_c(h)
:=\frac1{c!}P_c(M_h-M_1,\ldots,M_h-M_c)
=\frac1{c!}P_c(E_h-E_1,\ldots,E_h-E_c).
\tag{14}
$$

The right side is homogeneous of defect degree \(c\). Hence

$$
\boxed{\mathsf A_c(h)=0\quad\hbox{for }c>H}
\tag{15}
$$

in determinant polarization, including with arbitrary original-marked and other spectator populations. The bound applies to the entire annular degree, not merely the number of a particular color.

For \(c\le H\), a useful normalized expansion is

$$
\mathsf A_c(h)
=
\sum_{a=0}^c
(-1)^a
\frac{E_h^{c-a}}{(c-a)!}
\frac{P_a(E_1,\ldots,E_a)}{a!}.
\tag{16}
$$

Its normalized coefficient mass is at most \(2^c\), by the same composition count. This avoids expanding each difference power separately.

For two endpoints \(p,b\) sharing the common bulk and joint defect space, set
\(\mathsf D_c=\mathsf A_c(p)-\mathsf A_c(b)\). The endpoint-independent term in (16) cancels, giving

$$
\boxed{
\mathsf D_c
=
\sum_{a=0}^{c-1}
(-1)^a
\frac{E_p^{c-a}-E_b^{c-a}}{(c-a)!}
\frac{P_a(E_1,\ldots,E_a)}{a!},
\qquad
\mathsf D_c=0\quad(c>H).
}
\tag{17}
$$

Keeping each endpoint difference as one operation costs at most \(2^{c-1}\) normalized terms. Expanding it into its two endpoints costs at most \(2^c\). Summing over all surviving \(1\le c\le H\) therefore costs at most \(2^{H+1}-2\) in the expanded version, independently of the original maximal annular degree.

The common bulk in (13) is necessary for this conclusion. If the bulk depends on the contour color, then \(M_h-M_i\) retains a bulk difference and need not belong to the finite-rank defect space. Individual finite-rank clearings of separate colors do not establish (15).

## Physical source and scope

The theorem is pointwise in all retained source-field variables, far auxiliary coordinates, contour-face parameters, and the original Fourier parameter. The common spaces may vary with those external parameters, provided that at each fixed parameter value they are common to every relevant color and have the stated uniform dimension. A single parameter-independent basis is not required for the algebraic truncation.

The original Fourier-marked matrix remains in \(T\) in (3). Unmarked contour colors remain unmarked. Any additional physical trace Gaussian, collective insertion, and original source expectation must be retained in the moment representation before applying the finite identity; the theorem does not replace them by a source at another rank. Linear integration or coefficient extraction afterward preserves the identity whenever the original operations are defined.

For the physical application, the moment colors must already come from the same actual weight and alphabets after the source representation and contour clearing. The same clearing operation must be used across colors. All adjacent angular cuts and their connectors must be completed before a contour difference is assigned to the common residue-jet or boundary-row space. Otherwise an uncancelled endpoint integral can supply a bulk difference rather than a finite-rank defect.

Thus (10) and (15)–(17) are genuine exact collapse theorems under a common-space hypothesis. They preserve the full marked determinant and reduce the remaining combinatorics to \(H\). They do not prove that a proposed contour family has that common space, or supply the physical signed estimate for the surviving \(H\)-defect terms.
