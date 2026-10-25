# Exact half-frequency stability for all seven three-minority cells

Date: 2026-10-25. Batch 42. Every one of the seven primitive \((n,k)=(3,5)\) cell branches has an invertible Bloch matrix at \(\theta=1/2\) throughout \(|\lambda|<1\). Together with the [stationary-cover theorem](finite-beta-three-minority-stationary-cover-41.md), this proves that the actual doubled sixteen-site cell has only its common translation kernel at zero frequency. The completed [all-frequency theorem](finite-beta-three-minority-all-frequency-bloch-42.md) extends this result to every intervening primitive frequency. The exterior coarse-path portion remains separate.

The proof is an exact univariate Cayley–Hurwitz certificate for the complete seven-branch norm. All eight physical directions per branch, both primitive blocks of the doubled cell, and the acoustic factor are retained. No frequency or coupling scan is used. The deduction awaits separate independent review.

## Full polynomial retained

The [cached cleared Schur matrix](finite-beta-three-minority-cleared-schur-41.md) was evaluated in its complete seven-dimensional accessory algebra. Clearing scalar coupling denominators once, before polynomial multiplication, avoids the repeated rational simplification that stalled the earlier expansion. The full result is

\[
\det H_\theta=sP_H(s,\lambda),\qquad s=\theta(1-\theta),\qquad
P_H=\sum_{j=0}^7p_j(\lambda)s^j,
\qquad p_7=\det K.
\tag{1}
\]

Every \(p_j\) is retained as a seven-vector in the basis
\(1,r,q,r^2,rq,q^2,q^3\). The [program](finite-beta-three-minority-bloch-polynomial-42.py) and [coefficient artifact](finite-beta-three-minority-bloch-polynomial-42.json) contain the complete result. Exact scalar division removes the known Schur denominator and \(\theta(1-\theta)\); exact reflection conversion produces the degree-seven polynomial in \(s\). Its common denominator has degree 89 in \(\lambda\), and its numerator degree is at most 96. These are coordinate expressions in the accessory algebra, not new physical poles.

The physically normalized nonacoustic determinant is \(P=P_H/\det K\). The multiplication map \(K\) is invertible on each regular branch.

## Complete half-frequency norm

At the single exact frequency \(s=1/4\), form

\[
\boxed{
R(u)=\prod_{\alpha=1}^{7}P_\alpha(1/4,\lambda)
=\frac{\operatorname{Norm}(P_H(1/4,\lambda))}
{\operatorname{Norm}(p_7(\lambda))},
\qquad u=\lambda^2.
}
\tag{2}
\]

Both norms are determinants of multiplication on the complete seven-state algebra. Scalar clearing gives numerator degrees 1708 and 1610 before cancellation. Their exact gcd has degree 1610, leaving a polynomial of degree 98 in \(\lambda\) and no nonconstant denominator. Every odd coefficient vanishes exactly. Thus \(R\) is a degree-49 polynomial in \(u\), up to a nonzero rational normalization. It is irreducible over \(\mathbb Q\). The seven states include the chiral pairs; they have not been omitted in passing to \(u\).

The [half-frequency program](finite-beta-three-minority-half-frequency-42.py) and [complete certificate](finite-beta-three-minority-half-frequency-42.json) retain every coefficient and every decisive integer below.

## Disk certificate

Apply the Cayley map

\[
\widehat R(h)=(1+h)^{49}
R\!\left(\frac{1-h}{1+h}\right).
\tag{3}
\]

After an overall sign and rational-content normalization, \(\widehat R\) has positive leading coefficient. All 49 leading Hurwitz minors are strictly positive integers. The full integers are stored in the certificate; their signs are not inferred from a numerical root plot.

The Hurwitz criterion therefore gives \(\operatorname{Re}h<0\) for every zero of \(\widehat R\), equivalently

\[
\boxed{R(u)=0\quad\Longrightarrow\quad |u|>1.}
\tag{4}
\]

The transform has full degree, so no root at \(u=-1\) is lost. A zero of any branch determinant would be a zero of the norm. Since the cells themselves are regular on the open coupling disk by batch 41,

\[
\boxed{\det J_{\lambda,\alpha}(1/2)\ne0
\quad\text{for every }|\lambda|<1\text{ and every relative word }\alpha.}
\tag{5}
\]

This is a strict open-disk cell statement. Polynomial zero exclusion at the boundary does not assert regular cells at \(\lambda=\pm1\).

## Doubled period and frequency extension

A doubled primitive period retains the two eight-dimensional blocks at frequencies \(\theta/2\) and \((\theta+1)/2\). At doubled frequency zero, the first block has exactly its translation kernel by batch 41; the second is invertible by (5). The full sixteen-dimensional matrix consequently has rank fifteen and only the common translation mode. Its acoustic slope is the universal value \(-4\pi^2/16\).

For a nonzero doubled frequency, both primitive frequencies move away from these two settled values. The completed [all-frequency theorem](finite-beta-three-minority-all-frequency-bloch-42.md) uses (1), the degree-forty-nine complete branch norm, and forty-nine coefficient-positive polynomial Hurwitz minors to settle that entire interval on the open coupling disk. The resulting [compact-path inverse bound](finite-beta-three-minority-compact-path-inverse-42.md) includes both primitive blocks. The exterior actual-path spectral condition remains open.
