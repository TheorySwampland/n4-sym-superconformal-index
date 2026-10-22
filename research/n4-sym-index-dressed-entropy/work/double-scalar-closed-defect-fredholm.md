# Closed-defect Fredholm recombination

Date: 2026-10-22. The complete central boundary-minor family can be recentered at one actual raw reference moment. Every nonbulk central insertion then becomes a closed contour difference. All its row and column minors recombine into one finite Fredholm-minor expansion, with the original marked core kept inside a single baseline determinant. The expansion stops at the common defect dimension and preserves both raw diagonal zero sets.

This is an exact operation on the active family, including its Abel coefficients. It does not replace a far arc by an analytic angular cutoff. The baseline is a raw reference core, so its norm and the remaining far-current norm are identified explicitly below; no bound on an inverse core determinant is assumed.

The common moment family is [common central defect space](double-scalar-common-central-defect-space.md). Its polarized algebra is [Abel finite-rank collapse](double-scalar-abel-finite-rank-collapse.md), and the full resummation is [central defect resummation](double-scalar-central-defect-resummation.md). The available physical source bound is [active-family source](double-scalar-active-family-source.md).

## Raw reference baseline

Fix the actual far coordinates, source-field realization, original Fourier parameter, and retained face parameters. Every central contour color uses the same moment alphabets \(a(z),b(z)\), the same physical unmarked weight \(d\mu_0(z)\), and one common row-clearing matrix \(T\), with \(\det T=1\).

Use the completed central paths \(\gamma_i\), with

$$
\partial\gamma_i=\partial\gamma_{\rm ref}.
\tag{1}
$$

These are the inherited paths with their matching connectors and stopping prescriptions, not bare arcs at different heights. Let

$$
\mathsf M_i=\int_{\gamma_i}a(z)b(z)^{\mathsf T}\,d\mu_0(z).
\tag{2}
$$

The common clearing identity is

$$
Ta(z)=P(z)a(z)+e(z),\qquad
e(z)\in U,\qquad \dim U=H,
\tag{3}
$$

where \(U\) is the fixed boundary-row image space. The cleared weight \(P\,d\mu_0\) is holomorphic on the completed common homotopy domain. Hence

$$
T\mathsf M_i=\mathsf C+\mathsf E_i,\qquad
\mathsf E_i=\int_{\gamma_i}e(z)b(z)^{\mathsf T}\,d\mu_0(z),
\tag{4}
$$

with one common analytic bulk \(\mathsf C\).

Choose the actual raw reference moment as the new baseline:

$$
\boxed{
\mathsf C_{\rm ref}:=T\mathsf M_{\rm ref}
=\mathsf C+\mathsf E_{\rm ref},\qquad
\mathsf D_i:=T(\mathsf M_i-\mathsf M_{\rm ref}).
}
\tag{5}
$$

Then

$$
T\mathsf M_i=\mathsf C_{\rm ref}+\mathsf D_i,\qquad
\mathsf D_{\rm ref}=0.
\tag{6}
$$

Unlike \(\mathsf E_i\), every \(\mathsf D_i\) has a closed-current representation. Put

$$
\delta_i=\gamma_i-\gamma_{\rm ref},\qquad \partial\delta_i=0.
\tag{7}
$$

The cleared part has zero period on this completed difference, so

$$
\boxed{
\mathsf D_i
=\int_{\delta_i}e(z)b(z)^{\mathsf T}\,d\mu_0(z).
}
\tag{8}
$$

Its image is still contained in the same \(H\)-dimensional space \(U\). Recentring does not enlarge the defect dimension.

Taking \(\gamma_{\rm ref}\) to be the central part of the spectator circle \(R\) gives \(\mathsf D_R=0\). Every central spectator population is then part of \(\mathsf C_{\rm ref}\); no open reference boundary row remains among its nonbulk insertions. Alternatively, any other legal common-endpoint reference may be used. In that case \(\mathsf D_R\) remains, but is closed by (7).

This changes only the algebraic baseline. It does not move an original root, enlarge the positive primitive's anchor set, or assign a Fourier mark to an auxiliary slot.

## One marked generating determinant

Let \(\mathsf A_{\rm orig}(\lambda)\) be the original Fourier-marked moment contribution. It includes its actual original paths and face prescription. Other common population variables may be retained inside it. Define

$$
\mathsf B(u)
=T\mathsf A_{\rm orig}(\lambda)
+u\mathsf C_{\rm ref}.
\tag{9}
$$

The central color generator is

$$
\mathcal Z(u,s)
=
\det\!\left(
\mathsf B(u)+\sum_i s_i\mathsf D_i
\right).
\tag{10}
$$

The variables \(u,s_i\) track unmarked populations. The original Fourier character stays only in \(\mathsf A_{\rm orig}(\lambda)\). The determinant is formed at the fixed original source fields; the physical affine Gaussian and source expectation are not replaced by ones at a new rank.

Every original central color satisfies (6), so the same Abel translation and marked-degree identities apply with \(\mathsf C_{\rm ref}\) as their bulk. All surviving central defect factors now refer to (8). This is a re-expansion of the complete family before taking a norm, not a choice of unrelated baselines for different monomials.

## Bordered insertion kernel

For \(d\ge1\), define the \(n\times d\) matrices

$$
\mathsf E(y)=\bigl[e(y_1)\ \cdots\ e(y_d)\bigr],
\qquad
\mathsf V(x)=\bigl[b(x_1)\ \cdots\ b(x_d)\bigr],
\tag{11}
$$

and the bordered minor

$$
\boxed{
\mathcal B_d(\mathsf B;x,y)
=(-1)^d
\det
\begin{pmatrix}
\mathsf B&\mathsf E(y)\\
\mathsf V(x)^{\mathsf T}&0
\end{pmatrix},
\qquad
\mathcal B_0(\mathsf B)=\det\mathsf B.
}
\tag{12}
$$

It is polynomial in the entries of \(\mathsf B,\mathsf E,\mathsf V\), and therefore is defined even when the baseline determinant vanishes.

On the set where \(\mathsf B\) is invertible, the same expression is

$$
\mathcal B_d(\mathsf B;x,y)
=\det\mathsf B\,
\det\!\left[
b(x_a)^{\mathsf T}\mathsf B^{-1}e(y_b)
\right]_{a,b=1}^d.
\tag{13}
$$

Equation (13) names the inserted kernel. Equation (12), rather than an estimate of \(\mathsf B^{-1}\), is the definition used in the current identity.

Because all columns \(e(y_b)\) lie in \(U\), one has

$$
\mathcal B_d=0\qquad(d>H).
\tag{14}
$$

The bordered minor is alternating separately in the \(y\)-columns and the \(x\)-rows. On the physical diagonal \(x_a=y_a=z_a\), both alternating zero sets remain. In the physical two-alphabet representation, these are the same two raw vector-zero factors retained in the boundary-row determinants. No reciprocal Vandermonde or separate scalar residue activity has been introduced.

## Exact finite Fredholm expansion

Let \(\delta(s)=\sum_i s_i\delta_i\) be the formal colored closed chain. The entire boundary-minor sum is

$$
\boxed{
\mathcal Z(u,s)
=
\sum_{d=0}^{\min(H,n)}
\frac1{d!}
\int_{\delta(s)^d}
\mathcal B_d\bigl(\mathsf B(u);z,z\bigr)
\prod_{a=1}^d d\mu_0(z_a).
}
\tag{15}
$$

For \(d=0\), the integral means \(\det\mathsf B(u)\). Formula (15) follows from determinant multilinearity and the rank-one representation (8). Equivalently, on the invertible set it is the finite Fredholm expansion with kernel (13); polynomial continuation then proves the bordered identity everywhere.

The normalization can be checked without an inverse. For a fixed colored occupancy \(k_i\), with \(\sum_i k_i=d\), the coefficient of \(\prod_i s_i^{k_i}\) on the right is

$$
\frac1{\prod_i k_i!}
\int_{\prod_i\delta_i^{k_i}}
\mathcal B_d\bigl(\mathsf B(u);z,z\bigr)
\prod_a d\mu_0(z_a).
\tag{16}
$$

These are exactly the original population factorials from mixed Andreief. There is no further row-subset or column-subset sum: all such cofactors are already recombined in the single bordered minor (12).

The formula uses one common kernel for every contour color. It is therefore compatible with the signed Abel cancellations before any absolute value is taken.

## Whole annular family in the same kernel

For the annular argument with endpoint \(h\) and level \(q_i\),

$$
T(\mathsf M_h-\mathsf M_{q_i})
=\mathsf D_h-\mathsf D_{q_i}
=\int_{\gamma_h-\gamma_{q_i}}
e(z)b(z)^{\mathsf T}\,d\mu_0(z).
\tag{17}
$$

The chain
\(\zeta_{h,i}=\gamma_h-\gamma_{q_i}\) is closed and is independent of the chosen reference. Thus its normalized degree-\(c\) Abel operation has the exact representation

$$
\boxed{
\operatorname{Pol}_{\mathsf B(u)}
\!\left[
\frac{P_c(\mathsf D_h-\mathsf D_{q_1},\ldots,
\mathsf D_h-\mathsf D_{q_c})}{c!}
\right]
=
\int_{P_c(\zeta_{h,1},\ldots,\zeta_{h,c})/c!}
\mathcal B_c\bigl(\mathsf B(u);z,z\bigr)
\prod_a d\mu_0(z_a).
}
\tag{18}
$$

Here \(\operatorname{Pol}_{\mathsf B(u)}\) is determinant polarization with the remaining baseline slots, in the normalization of (3) of the finite-rank-collapse note. The difference of the \(h=p\) and \(h=b\) expressions uses this same bordered kernel. It vanishes for \(c>H\).

Equations (15) and (18) apply to the entire surviving central polynomial in the active family. The positive primitive, actual far coordinates, and their full coupled source remain external parameters at this step. When the reference is \(\gamma_R\), the central spectator deviation is zero, so every nonbulk central factor in that family is one of the closed insertions represented here.

The normalized Abel coefficient bounds remain those already proved: at most \(2^H\) for the translated central family, and at most \(2^c\) for the expanded endpoint difference at a surviving degree \(c\). Recombining the minors does not add a population-sized cofactor enumeration.

## Reference complement and far current

There is an exact current identity that locates the remaining reference piece. Let \(F_i\) be the completed far complement of \(\gamma_i\) in the corresponding full circle \(C_i\):

$$
C_i=\gamma_i+F_i.
\tag{19}
$$

Since all central paths have the same boundary, \(F_i-F_{\rm ref}\) is closed. Thus nonreference far color differences, as well as all central color differences in (8), have closed representatives after the actual adjacent cuts have been completed.

The reference far path \(F_{\rm ref}\) itself can remain relative. At the full contour-symbol level,

$$
u\gamma_{\rm ref}+zF_{\rm ref}
=(u-z)\gamma_{\rm ref}+zC_{\rm ref}^{\rm circle}.
\tag{20}
$$

This is an exact bulk-marker countershift: a closed full circle replaces the far reference path, while the compensating central term remains in the same coefficient extraction. It does not assign a far-support indicator to an analytic function.

For the physical active family, far slots are physical coordinates, not additional matrices in a fixed central determinant. Accordingly, applying (20) inside a single determinant requires a species-coherent moment representation of the unchanged full density, including the affine Gaussian and every cross pair factor. Without that additional representation, (20) remains a valid full-current identity with its counterterm explicit. It is not a license to absorb a far coordinate into the core after applying a Hall–Littlewood functional to a different alphabet.

The unconditional determinant mechanism established here is (5)–(18): all nonbulk central boundary insertions are closed, and their whole minor family is recombined. The actual reference far path and unmatched stopping faces retain their original currents.

## Norm interface and preserved source

Two concrete analytic inputs now suffice to use this representation.

First, one needs a joint estimate for the bordered baseline family (12) on the chosen source collar, after the original field expectation and physical Fourier contraction. The baseline contains the raw reference moment \(\mathsf C_{\rm ref}\), rather than only the cleared analytic bulk \(\mathsf C\). Therefore the cleared-core source estimate is not transferred merely by renaming the matrix. A legal reference path with an actual-path estimate, or a retained finite-row estimate of that baseline, supplies the needed input. No lower bound for \(\det\mathsf B\) is required.

Second, one needs a signed norm or a verified closed-circle realization for the remaining physical far current together with the closed insertion cycles in (15)–(18). A closed sector boundary alone is not automatically a full-circle product. A Hall–Littlewood estimate can be used only after the actual joint contours and holomorphic insertion domain have been established for the designated alphabet, including the reference complement and any true stopping curtain.

Every formula is pointwise in the unchanged source fields, far coordinates, original Fourier parameter, and external face parameters. The original marked moment matrix stays inside (9). The physical enlarged-trace Gaussian, affine scalar, full-\(N\) source, and collective insertion remain in their original field representation and are integrated afterward. Differentiated or limiting face currents act on the same finite identity and retain the prescribed grouped regulator limit.

The affirmative reduction is therefore a single closed-insertion bordered determinant for the entire central boundary-minor family, with exact normalization, rank truncation, and raw zeros. It removes the open central reference pieces from the nonbulk operator while keeping the baseline and remaining far-current estimates as explicit, separate norm inputs.
