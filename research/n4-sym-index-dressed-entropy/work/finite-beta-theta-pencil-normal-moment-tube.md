# Low angular moment in an ordinary tube around the pencil

Date: 2026-10-22. The global low-moment estimate for a two-character theta pencil persists in an ordinary neighborhood in the full coefficient space. The neighborhood has polynomial Fubini–Study radius. Arbitrary root collisions are allowed. This supplies an ambient moment bound; it neither isolates the physical Bethe group nor bounds its normal residue. The deduction awaits independent review.

## Setup

Use the fixed flat torus, constant-curvature degree-\(N\) theta line, cyclic subgroup of order \(k\), and reduced quotient height \(H\) of [the pencil-moment theorem](finite-beta-theta-pencil-low-moment.md). Normalize its two distinct-character sections by

\[
\sup_E\|Q_0\|=\sup_E\|Q_1\|=1.
\tag{1}
\]

Take any section of the same line of the form

\[
q=aQ_0+bQ_1+R,
\qquad \max(|a|,|b|)=1,
\qquad \sup_E\|R\|\le k^{-1}.
\tag{2}
\]

The remainder need not transform by a cyclic character or solve a Bethe equation. Let \(A\) be the torus area, \(d\nu=dA/A\), and \(r\) the longer reduced quotient-lattice basis length. Then

\[
r^2\le\frac{4AH}{3k}.
\tag{3}
\]

All zero measures below include multiplicities.

## Stable noncancellation

The nearby noncancellation step of the pencil theorem gives, for every point \(z\) on the universal cover, an anchor \(z_*\) such that

\[
|z-z_*|\le2r,
\qquad \|aQ_0(z_*)+bQ_1(z_*)\|\ge2/k.
\tag{4}
\]

Indeed the nontrivial relative character separates the two tested values by at least \(4/k\). Equation (2) therefore gives

\[
\|q(z_*)\|\ge1/k,
\qquad \sup_E\|q\|\le2+1/k\le3.
\tag{5}
\]

In particular \(q\) is not the zero section. Write \(u=\log\|q\|\) and \(f=\log3-u\ge0\). The curvature inequality is unchanged:

\[
\Delta u\ge-2\pi N/A.
\tag{6}
\]

The disk submean inequality at the anchor, using
\(B(z,r)\subset B(z_*,3r)\), gives

\[
\int_{B(z,r)}f\,dA
\le9\pi r^2
\left[\log(3k)+\frac{9\pi Nr^2}{4A}\right].
\tag{7}
\]

Integrate over the original torus. Periodic convolution contributes exactly \(\pi r^2\int_E f\,dA\) on the left. Equations (3) and (7) prove

\[
\boxed{
\int_E(\log3-\log\|q\|)\,d\nu
\le9\log(3k)+27\pi\frac Nk H.
}
\tag{8}
\]

This argument remains valid through multiple roots: their positive Dirac masses strengthen (6), and the logarithm is locally integrable.

For any fixed nontrivial angular character \(\chi\), with \(\Delta\chi=-\lambda_\chi\chi\), Poincaré–Lelong and integration by parts now give

\[
\boxed{
|\widehat\mu_q(\chi)|
\le\frac{A\lambda_\chi}{2\pi N}
\left[9\log(3k)+27\pi\frac Nk H\right].
}
\tag{9}
\]

The statement is uniform over every perturbation in (2). For \(N=3k\) and \(H=o(k)\), the right side tends to zero.

## Ordinary projective radius

Equip \(V=H^0(E,L)\) with the normalized-area \(L^2\) metric, and let \(W=\operatorname{span}(Q_0,Q_1)\). The unitary cyclic action makes the two distinct-character endpoints orthogonal. Their supremum normalization also gives \(\|Q_j\|_2\le1\).

For this fixed torus there is a constant \(C_E\) such that

\[
\|v\|_\infty\le C_E\sqrt N\,\|v\|_2
\qquad(v\in V).
\tag{10}
\]

One elementary proof uses a normal holomorphic frame on a disk of radius \(cN^{-1/2}\). The constant-curvature metric changes by a bounded factor on this disk; the holomorphic area submean bound then gives (10). The argument is uniform over the flat characteristic of the line bundle. It requires no assertion that the Bergman density is exactly constant.

For a projective point near \(\mathbb P(W)\), choose a representative

\[
q=S+T,\qquad S\in W,\quad T\perp W,\quad \|S\|_2=1.
\tag{11}
\]

With the angular Fubini–Study convention, its distance \(d\) to the line satisfies \(\|T\|_2=\tan d\). Write \(S=aQ_0+bQ_1\), and set \(M=\max(|a|,|b|)\). Orthogonality gives

\[
1=|a|^2\|Q_0\|_2^2+|b|^2\|Q_1\|_2^2
\le2M^2,
\qquad M\ge1/\sqrt2.
\tag{12}
\]

Divide (11) by \(M\). The pencil coefficients then have maximum modulus one, while

\[
\|T/M\|_\infty
\le\sqrt2 C_E\sqrt N\tan d.
\tag{13}
\]

Thus, for a sufficiently small fixed \(c_E>0\), the whole ordinary tube

\[
\boxed{
d_{\rm FS}([q],\mathbb P(W))\le\frac{c_E}{k\sqrt N}
}
\tag{14}
\]

satisfies (9). The radius has no quotient-height exponential loss.

## Source consequence and remaining support question

The [auxiliary-flavor source bound](finite-beta-auxiliary-flavor-source-bound.md) applies its Fourier inequality to arbitrary divisor configurations, prior to using the Bethe equation to remove the completion defect. Therefore its smoothed completed pair-energy estimate also holds throughout (14): the distinguished positive Fourier mode is controlled by (9), and all remaining positive mass has the same bound as on the pencil. For \(N=3k\), the positive-mode contribution is at most \(C(H+\log k)^2\).

This consequence concerns the periodic completed energy. Converting it into the original gamma source requires the actual same-flavor target equation and the stated contact or unsmoothing control. The [reduced source norm theorem](finite-beta-pencil-source-norm-24.md) separately controls the exact pencil's determinant-line norm; (14) alone does not extend that theorem to normal jets.

The remaining geometric task is to place the complete relevant nearby physical fiber in a quantitatively controlled region and retain its supported source and normal pairing. The polynomial radius in (14) supplies no target-boundary exclusion, no global gluing of local collars, and no bound for a normal residue operator.
