# Active common band

Date: 2026-10-22. The direct whole-family base difference admits a central/far completion on a bounded number of radial levels of total width \(O(\delta)\). Every auxiliary scalar denominator and product-wheel denominator has clearance \(c\delta\), including the actual endpoint connectors. The construction uses one common central reference path and keeps all original roots on their original real paths.

The key is to retain the two direct base branches separately: the \(B\) branch contains only \(B\)-colour variables, while the \((b+\rho)\) branch contains only \(b\)-colour variables and the whole positive primitive. Their central/far completion never creates a mixed \(b/B\) product. Consequently the admissible width has no factor proportional to the active rank.

This is a positive geometry theorem. It does not prove regulator transport of a graded coefficient, identify the flat active grading at two scalar radii, or move independently prescribed marked Fourier curtains. The deduction awaits independent review.

The exact whole-family base identity is [central defect resummation](double-scalar-central-defect-resummation.md), equation (11). The central common-space operation and active source are [common central defect space](double-scalar-common-central-defect-space.md) and [active family source](double-scalar-active-family-source.md).

## Direct base and physical density

Let the original roots be

$$
v_i=e^{2\pi i\xi_i},
\qquad
\xi_i\in[-L_0,L_0],
\tag{1}
$$

with their original affine trace and endpoint restrictions. Use

$$
t=e^{\delta+2\pi i(1/3+\alpha_t)},\qquad
u=e^{\delta+2\pi i(1/3+\alpha_u)},\qquad
|\alpha_t|,|\alpha_u|\le E,
\tag{2}
$$

where \(E=O(\beta)\), \(\delta>0\). All variables below retain the full density

$$
\Omega_D(Z;V)=
\prod_{a<b}Q(z_a/z_b)
\prod_{a,i}Q(z_a/v_i)
F_N(V,Z)\,d\mu(Z),
\qquad d\mu(z)=\frac{dz}{2\pi iz},
\tag{3}
$$

with

$$
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)}.
\tag{4}
$$

The original-root pair kernel, original global scalar normalization, original Fourier character and coarea remain outside (3) unchanged.

Write \(C_h\) for the positively oriented circle of logarithmic radius \(h\). Fix

$$
\boxed{
b=C_{-\delta/2},\qquad
B=C_{9\delta/8},\qquad
\epsilon=\delta/8.
}
\tag{5}
$$

The complete captured correction has the direct whole-family base representation

$$
\boxed{
\left\langle
\frac{B^D-(b+\rho)^D}{D!},\,\Omega_D
\right\rangle.
}
\tag{6}
$$

This is the whole resummed correction, not an individual fixed-central-degree summand. The positive primitive \(\rho\) remains rooted only at the original roots in (1). No unmarked central coordinate is made into a new provider.

At a fixed admissible scalar radius, the geometric construction below applies directly to (6). Using it to compare active coefficients at different scalar radii additionally requires the whole-family grading and analytic transport identity; no such transport is asserted here.

## Positive cloud and common endpoint

Choose \(\tau=c_\tau\beta>0\), and put

$$
W_\rho=L_0+E+\tau,\qquad
W=L_0+2E+3\tau.
\tag{7}
$$

The widths are chosen small enough that all central, positive and negative phase neighborhoods used below remain separated. For example, a fixed small \(L_0\) and sufficiently small \(\beta\) can ensure
\(2L_0+4E+4\tau<1/6\).

Set

$$
\boxed{
\eta=\frac{\delta}{32},\qquad
\mu=\frac{5\delta}{16}.
}
\tag{8}
$$

In logarithmic polar coordinates \(z=e^{h+2\pi i\theta}\), represent the whole positive primitive by

$$
\boxed{
\rho=\partial D_\rho,\qquad
D_\rho=
\left\{
\delta-\eta<h<\delta+\eta,\quad
|\theta-1/3|<W_\rho
\right\}.
}
\tag{9}
$$

The boundary has its full positive complex orientation, including both angular sides. Every original forward node \(tv_i,uv_i\) lies inside with radial margin \(\eta\) and angular margin at least \(\tau\).

For \(i=b,B\), let \(h_b=-\delta/2\), \(h_B=9\delta/8\). Define the completed central path \(\gamma_i\) by the following ordered pieces:

1. The radial connector at angle \(-W\), from height \(\mu\) to \(h_i\).
2. The central arc at height \(h_i\), from angle \(-W\) to \(W\).
3. The radial connector at angle \(W\), from height \(h_i\) to \(\mu\).

Let \(\gamma_*\) be the central arc at height \(\mu\), from \(-W\) to \(W\). Then

$$
\boxed{
\partial\gamma_b=\partial\gamma_B=\partial\gamma_*
=e^{\mu+2\pi iW}-e^{\mu-2\pi iW}
}
\tag{10}
$$

as oriented zero-currents. Define the complete far/interface chain

$$
\boxed{F_i=C_{h_i}-\gamma_i,\qquad i=b,B.}
\tag{11}
$$

It contains the complementary circular arc and the negatives of the two connectors. It is a relative chain, with \(\partial F_i=-\partial\gamma_*\), not a newly declared closed circle. Equations (10)–(11) are exact chain identities for the same source germ.

Every point of \(F_i\) has angular distance at least \(W\) from the central angle, including its connectors. No analytic far indicator is inserted into the density.

## No mixed-colour branch

Apply the same central clearing operation to the two same-endpoint moment paths. When its stated common-domain hypotheses hold, their cleared moments have one bulk \(C\) and discrepancies \(E_b,E_B\). The two direct branches then have the forms

$$
(C+E_B+F_B)^D,
\qquad
(C+E_b+F_b+\rho)^D.
\tag{12}
$$

Every marked coefficient and every subsequent common-bulk cancellation is extracted from these two powers separately. In particular:

* A \(B\)-branch product uses only \(B\)-colour central and far paths, together with the common central bulk.
* A \((b+\rho)\)-branch product uses only \(b\)-colour central and far paths, the common central bulk, and \(\rho\).

No \(b\)-colour factor and \(B\)-colour factor occur together in one product merely because the two branch values are subtracted. The binomial marked-degree reduction preserves this support property. This is the geometric fact which permits the common reference height \(\mu\).

The raw discrepancies \(E_i\) retain their original moment paths \(\gamma_i\), all row polynomials, weights and source values. Equality of the cleared bulk along \(\gamma_i\) and \(\gamma_*\) uses the actual common pole-clearing theorem. The present construction does not declare the uncleared homotopy between those paths pole-free.

## Scalar clearance on every auxiliary face

Within each colour, all central and far pieces occupy the band

$$
\begin{aligned}
b\text{-colour}:&\quad
-\delta/2\le h\le5\delta/16,\\
B\text{-colour}:&\quad
5\delta/16\le h\le9\delta/8.
\end{aligned}
\tag{13}
$$

Both bands have width \(13\delta/16<\delta\). The common central path belongs to both bands. Hence every pair from the same branch and colour, including pairs of connectors, has

$$
\operatorname{dist}
\left(\log|z/w|,\{\delta,-\delta\}\right)
\ge\frac{3\delta}{16}.
\tag{14}
$$

This is independent of the number of labels on those paths and independent of their angles.

The remaining cases are as follows.

| Pair or face | Clearance mechanism |
| --- | --- |
| Original root / original root | Radial difference zero; scalar radial gap \(\delta\). |
| Original root / \(b\)-colour path | \(|h|\le\delta/2\); scalar radial gap at least \(\delta/2\). |
| Original root / \(B\)-colour circular arc | Height \(9\delta/8\); forward radial gap \(\delta/8\). |
| Original root / \(B\)-colour connector | Both angular coordinates are central; scalar phases near \(\pm1/3\) stay separated. |
| \(\rho/\rho\) | Radial span \(2\eta=\delta/16\); scalar radial gap at least \(15\delta/16\). |
| \(\rho\) / \(b\)-height circular arc | Radial difference \(3\delta/2\pm\eta\); distance from \(+\delta\) at least \(15\delta/32\). |
| \(\rho/\gamma_*\) | Radial difference lies in \([21\delta/32,23\delta/32]\); scalar radial gap at least \(9\delta/32\). |
| Original root / horizontal side of \(\rho\) | Radial distance from its forward pole is \(\eta=\delta/32\). |
| Original root / angular side of \(\rho\) | Angular distance from every forward provider is at least \(\tau\). |

Only the \(\rho\)/\(b\)-connector case requires a further angular check. A connector has angle \(\pm W\), whereas a point of \(\rho\) has angle in \(1/3+[-W_\rho,W_\rho]\). For either scalar colour, the possible forward phase mismatch is bounded below by

$$
\boxed{W-W_\rho-E=2\tau.}
\tag{15}
$$

The opposite scalar phase is separated by the fixed phase-neighborhood assumption. Thus this pair is clear even when its radial difference passes through \(\delta\).

For the \(B\)-connector/root case in the table, the central angular difference is at most \(W+L_0\), uniformly away from both scalar phases by the same small-width assumption. There is no \(\rho/B\)-colour pair to check in (12).

It follows, for \(\delta\le c\tau\), that every scalar denominator of the full raw pair kernel on these products obeys

$$
\boxed{
|1-tz/w|,\quad |1-uz/w|,\quad
|1-tw/z|,\quad |1-uw/z|
\ge c_0\delta.
}
\tag{16}
$$

The assertion includes all Cartesian products of horizontal arcs, radial connectors and their endpoint restrictions. Coincident variables produce vector zeros, not new scalar poles.

## Whole primitive on the same domain

The contour in (9) represents the entire positive provider pool in the \((b+\rho)\) branch. A \(b\)-height slot has forward scalar images at height \(\delta/2\), below \(D_\rho\). A positive slot in \(D_\rho\) has forward images near height \(2\delta\) and inverse images near zero, both outside \(D_\rho\). The endpoint connectors of a completed \(b\)-colour slot cannot add a provider to \(D_\rho\), by (15).

The common central reference path likewise has forward images near height \(21\delta/16\), above the cloud; its other images have the wrong radius or phase. Therefore enlarging the original narrow positive loops to the single full boundary (9) crosses no unintended provider in this branch.

This is a simultaneous full-density identity for \(\rho^m\). The mutual positive-positive factors remain present and have the guard in the table. At colliding root nodes or \(t=u\), the same whole contour gives the grouped continuation; no separate simple-pole estimate is needed.

## Product-wheel clearance

Every displayed root, auxiliary path and common central reference lies in

$$
-\delta/2\le h\le9\delta/8.
\tag{17}
$$

Its total radial span is \(13\delta/8<2\delta\). The product-wheel divisors have radial logs \(\pm2\delta\). Hence, even without using the no-mixing property,

$$
\boxed{
\operatorname{dist}
\left(\log|z/w|,\{2\delta,-2\delta\}\right)
\ge\frac{3\delta}{8}.
}
\tag{18}
$$

Consequently the corresponding factors \(1-tu\,z/w\) and \(1-tu\,w/z\) also have lower bound \(c\delta\). This guard is retained if a later exact Cauchy/core factorization places a reciprocal product-wheel factor in its external multiplier. It is not inferred from the two first-layer scalar guards alone.

## Original root and Fourier face

All original-root coordinates in (1) remain real. Their hard interval, affine trace, coarea, and original Fourier factor

$$
\exp\!\left(2\pi i\lambda\sum_i\xi_i\right)
\tag{19}
$$

are unchanged. No auxiliary variable is added to this trace.

The positive rectangle (9) is fixed using the entire original interval. It does not follow individual roots by an independently chosen contour. Thus (16) remains valid when any original coordinate is restricted to either hard endpoint, and on intersections with its original trace or other retained faces. Those restrictions keep the same full density and orientations.

The central/far connectors in (10)–(11) cancel exactly when the two portions of a colour are recombined. They remain explicitly in every partially polarized term. Likewise, the four sides of \(\rho\) are retained in every product and on every parameter face.

For newly exposed marked rows, apply the common row operation first on the original real moment path \(A\):

$$
T\mathsf M_A=\mathsf Y_A+\mathsf E_A.
\tag{19a}
$$

Keep the raw boundary-row current \(\mathsf E_A\) on \(A\). Deform only the pole-cleared analytic matrix \(\mathsf Y_A\) in the large Gaussian/Fourier source estimate. This exact order leaves every newly exposed marked coordinate real, so the real-root and endpoint guards above apply to it. It introduces no new marked-root curtain into the active raw current.

This construction does not independently move an original marked Fourier curtain. If a caller already has marked-root paths outside the real domain (1), their joint pole prescription and all their faces require their own check. The scalar clearance proved here must not be assigned to such additional paths by analogy. The available signed-core operation may keep its own completed Fourier tails internally without changing these external real-root coordinates.

A possible holomorphic germ for the common reference endpoints is

$$
z_{*,\pm}(t,u)=
\exp\!\left[
\pm2\pi iW+
\frac5{32}\left(\operatorname{Log}t+\operatorname{Log}u-\frac{4\pi i}{3}\right)
\right].
\tag{19b}
$$

On the equal-modulus slice it has height \(5\delta/16\) and a common angular shift of size at most \(5E/16\). One may join these shifted endpoints to the former endpoints by short arcs at the reference height. Those arcs have the same radial guards as \(\gamma_*\), and enlarge the central angular allowance only by \(O(E)\). This records an available endpoint germ; the exact scalar-transport seams and the identification of transported grades remain separate from the present real-\(\delta\) geometry.

## Physical source width and adaptive radius

The actual radial span in (17) is \(13\delta/8\), independent of the number of physical slots. The regular physical source has the established ratio-annulus margin once this span is smaller than its original available width, for example when

$$
\frac{13\delta}{8}<\beta-2\delta
\tag{20}
$$

with a strict reserved margin. Choosing \(\delta\le c_{\mathrm{src}}\beta\) sufficiently small supplies such a margin for the original full-\(N\) source and collective insertion. Their slot count and normalization are unchanged.

For active degree \(1\le K\le\kappa N\), set

$$
\boxed{\delta_K=c_*\beta\,\frac KN.}
\tag{21}
$$

Choose \(c_*\kappa\) small enough that
\(\delta_K\le\min(c\tau,c_{\mathrm{src}}\beta)\). Then every contour above is legal at \(\delta=\delta_K\), its total width is \(O(\beta)\), and all denominators in (16), (18) have clearance \(c\delta_K\). There is no \(K\delta_K\) extent or multiplicity-dependent radial staggering.

There are only the original real level, the two base levels, the common reference level, and the two horizontal positive-cloud levels. Each path has a fixed finite number of pieces. Expanding their products into those pieces costs at most \(C^K\) for \(O(K)\) active coordinates, while retaining the original factorials and orientations.

The unscaled alternative \(\delta_K=c_*K/N\) fits this physical source tube only with an extra condition \(K/N\lesssim\beta\). It is not uniformly admissible up to a fixed sparse fraction \(\kappa\) as \(\beta\downarrow0\).

## Scope of the compression

The construction is for the direct whole-family difference (6), followed by a common central operation which respects the branch structure (12). It is not a source-universal compression of the canonical unrestricted attached \(P_D\) fiber. In particular, it does not claim to represent an isolated row alphabet reaching radius \(t^D\) inside this band. The [fixed-radius fiber obstruction](double-scalar-fixed-radius-fiber-source.md) therefore remains intact.

The result supplies a bounded-level, all-auxiliary-face representative with a legal active-scale scalar radius and unchanged full source. The exact identification of graded active coefficients across scalar radii, their dense scalar transport, and the resulting raw-kernel budget are separate operations. No estimate for those operations is inferred solely from the geometric guards above.
