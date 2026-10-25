# A holomorphic seven-cell cover for the required three-minority fraction

Date: 2026-10-25. Batch 41. Every relative stationary cell of the primitive pair \((n,k)=(3,5)\) is regular and nondegenerate throughout \(|\lambda|<1\). Each of the seven zero-coupling color words has a unique single-valued holomorphic continuation on this disk. Its eight labeled roots and their logarithms can also be continued holomorphically. In particular, the adjacent word is a well-defined stationary branch on the complete disk, without a cell-parameter detour.

The proof is an exact bounded accessory calculation, followed by two univariate Cayley–Hurwitz certificates. A degree-twenty-nine coordinate-collision factor is canceled from the stationary Jacobian norm; it is not treated as a physical degeneracy. The full eight-dimensional coefficient pencil still has only its translation kernel at zero frequency, with universal acoustic slope \(-\pi^2/2\). Nonzero-frequency Bloch stability is not proved here.

This is the first missing primitive minority count in the actual midpoint construction: the fraction \(3/8\), and its color exchange, occurs there. A doubled physical period still needs the primitive half-frequency block, so the stationary result alone does not prove the full sixteen-site frozen hypothesis. The deduction awaits separate independent review.

The [entry](../ENTRY.md) was reread in full. The Markdown style skill is used. The inputs are the [three-minority accessory target](finite-beta-three-minority-accessory-target-40.md), the [general cell count](finite-beta-varying-coupling-cell-continuation-35.md), and the [minority-size Schur identity](finite-beta-two-minority-heun-schur-reduction-39.md). The [author program](finite-beta-three-minority-stationary-cover-41.py) and [complete algebraic certificate](finite-beta-three-minority-stationary-cover-41.json) retain all accessory coefficients, discriminant factors, and exact integer Hurwitz minors. No parameter scan or independent review was added.

## A seven-state coordinate chart

Start with the constant-term gauge

\[
A(z)=z^3+az^2+bz+1.
\]

When \(a\ne0\), a common root scaling gives the more economical chart

\[
\widehat A(z)=z^3+z^2+rz+q,
\qquad r=\frac{b}{a^2},\qquad q=\frac1{a^3}.
\tag{1}
\]

This fixes common scale directly and removes the threefold gauge ambiguity. It is a coordinate choice on the same relative cells, not a reduction of the particle space.

For \(\widehat B(z)=\sum_{j=0}^5c_jz^j\), set \(c_5=1\), \(c_6=c_7=0\). The five top coefficient equations determine \(c_4,\ldots,c_0\) successively:

\[
\begin{aligned}
(j-5)(j+3-3\lambda)c_j={}&
-\bigl[d(d-8)+\lambda(16-3d)\bigr]c_{j+1}\\
&-r\bigl[d(d-8)+\lambda(8-3d)\bigr]c_{j+2}\\
&-q\bigl[d(d-8)-3\lambda d\bigr]c_{j+3},
\qquad d=j+3.
\end{aligned}
\tag{2}
\]

All denominators in this recursion are nonzero for \(|\lambda|<1\). The remaining equations are

\[
\begin{aligned}
&(7+3\lambda)q c_1+(7-5\lambda)r c_0=0,\\
&2(6+3\lambda)q c_2+(12-2\lambda)r c_1
+2(6-5\lambda)c_0=0.
\end{aligned}
\tag{3}
\]

After the explicit scalar denominators are removed, denote these polynomials by \(G_1(r,q,\lambda)\) and \(G_2(r,q,\lambda)\). Each is quadratic in \(q\) and at most cubic in \(r\). Their exact coefficients are retained in the certificate.

The resultant in \(q\) has one nonconstant factor in \(r\):

\[
\operatorname{Res}_q(G_1,G_2)=c(\lambda)F(r,\lambda),
\qquad \deg_r F=7,\quad\deg_\lambda F=19.
\tag{4}
\]

Here \(c\) is an explicit scalar factor, and \(F\) has 160 monomials. At zero coupling it is

\[
\begin{aligned}
F(r,0)={}&-4940128569600000\,
(r-1)(r^2+1)(r^2+2r-1)(9r^2-10r+3).
\end{aligned}
\tag{5}
\]

All seven values are distinct. The adjacent word is the real root

\[
r_{\rm adj}(0)=\sqrt2-1.
\tag{6}
\]

This is preferable to the invariant \(ab\), which coincides on several distinct zero-coupling words and produces artificial repeated roots already at \(\lambda=0\).

## Chart clearance

The leading coefficient of \(F\) is

\[
\begin{aligned}
\operatorname{LC}_rF={}&405(\lambda-6)(\lambda+1)(\lambda+2)(\lambda+4)
(3\lambda-7)^4(5\lambda+6)Q(\lambda)^2,\\
Q(\lambda)={}&525\lambda^5-1285\lambda^4-6499\lambda^3
+12397\lambda^2+6790\lambda-12600.
\end{aligned}
\tag{7}
\]

Every explicit linear factor is nonzero in the open disk. For the quintic, the Cayley transform \(\lambda=(1-h)/(1+h)\), after choosing its overall sign, is

\[
2304h^5+70992h^4+185192h^3+121536h^2+22504h+672.
\tag{8}
\]

Its five leading Hurwitz minors are

\[
\begin{gathered}
70992,\quad12867131520,\quad1450512511580160,\\
31043502755112960000,\quad20861233851435909120000.
\end{gathered}
\]

They are all positive. Thus every root of (8) has negative real part, which means every root of \(Q\) satisfies \(|\lambda|>1\). Therefore (7) never vanishes in the open disk.

The constant-term-gauge family is finite and proper on compact subsets of this disk by the existing weighted cell theorem. None of its cells can lose the chart (1). If \(a\to0\) but \(b\not\to0\), then \(r=b/a^2\) would escape and force the leading coefficient (7) to vanish. The remaining possibility \(a=b=0\) gives \(A=z^3+1\). Cubic rotation then forces a monic degree-five solution \(B\) to contain only degrees congruent to two modulo three, contradicting \(B(0)\ne0\). This excludes chart loss, including at a hypothetical stationary collision. Consequently the degree-seven chart retains every relative cell throughout the disk.

## Stationary Jacobian norm

Write

\[
G_i=A_i(\lambda)q^2+B_i(r,\lambda)q+C_i(r,\lambda).
\]

Eliminating \(q^2\) gives

\[
A_2G_1-A_1G_2=L(r,\lambda)q+D(r,\lambda).
\tag{9}
\]

Thus \(q=-D/L\) wherever this primitive-coordinate chart is valid. The apparent failure of this formula must be separated from a stationary critical point.

Let

\[
J=\partial_rG_1\,\partial_qG_2
-\partial_qG_1\,\partial_rG_2.
\]

At a generic stationary point, differentiating the elimination identity gives

\[
J=-\frac{c(\lambda)\,\partial_rF}{L}.
\]

Taking the product over all seven relative states yields the exact norm identity

\[
\boxed{
\operatorname{Norm}(J)
=\frac{c(\lambda)^7\operatorname{Disc}_rF}
{(\operatorname{LC}_rF)^3\operatorname{Res}_r(F,L)}.
}
\tag{10}
\]

This identity extends through a failure of the coordinate formula \(q=-D/L\), since it is the determinant of multiplication by the original two-variable Jacobian in the full finite accessory algebra.

The discriminant of \(F\) has degree 144 in \(\lambda\). Besides explicit linear factors, it contains a degree-twenty-nine factor squared and one even degree-forty-eight factor. The squared degree-twenty-nine factor also occurs in \(\operatorname{Res}(F,L)\) and cancels in (10). It represents coincidence of the primitive coordinate \(r\), not merger of the underlying two-variable cells.

After exact cancellation, (10) has the form

\[
\begin{aligned}
\operatorname{Norm}(J)=\kappa\,
\frac{
(\lambda-4)^2(\lambda-2)^2(\lambda-15)^4(\lambda-1)^5
(3\lambda-5)^5(3\lambda-4)^6(\lambda+6)^8(5\lambda+7)^{12}
\,C(\lambda^2)}{
(\lambda-6)^3(\lambda+4)^3(5\lambda+6)^3
(\lambda+1)^4(\lambda+2)^4(3\lambda-7)^{12}Q(\lambda)^7},
\end{aligned}
\tag{11}
\]

where \(\kappa\ne0\) is rational and \(C(u)\) is an explicitly retained integer polynomial of degree twenty-four. No squared coordinate factor remains. Its complete coefficient list, the exact rational normalization in (11), and all canceled factors are in the certificate.

## Critical disk certificate

Apply the Cayley map \(u=(1-h)/(1+h)\) to \(C\). The resulting polynomial

\[
\widehat C(h)=(1+h)^{24}
C\!\left(\frac{1-h}{1+h}\right)
\tag{12}
\]

has positive leading coefficient after an immaterial overall sign choice. All twenty-four leading Hurwitz minors are strictly positive integers. The certificate records every integer, rather than a sampled root plot. By the Hurwitz criterion, every root of \(\widehat C\) has negative real part. Therefore

\[
\boxed{C(u)=0\quad\Longrightarrow\quad |u|>1.}
\tag{13}
\]

The Cayley polynomial has full degree twenty-four; no root at \(u=-1\) is lost. Combining (7)–(13), every factor in the stationary Jacobian norm is nonzero for \(|\lambda|<1\). Hence all seven stationary points are simple throughout that disk.

The disk statement is the appropriate conclusion. A separate exact Routh count for \(C(1-h)\) gives two roots of \(C\) with \(\operatorname{Re}u<1\), although they remain outside \(|u|\le1\). Thus the larger half-plane mechanism that worked in the five-site problem does not automatically extend to this stationary cover.

## Holomorphic continuation and physical dimension

The original eight-degree cell polynomial has no nonzero multiple root on a stationary solution. The resonance argument excludes zero roots and coefficient escape inside the disk. Equation (11) now additionally excludes stationary degeneracy on every relative branch. The resulting finite degree-seven relative-cell cover is unramified over the simply connected unit disk. It is therefore the disjoint union of seven holomorphic branches, one for each zero-coupling word.

Each branch has eight simple nonzero physical roots. These roots can be labeled holomorphically, and each labeled root has a holomorphic logarithm. All separation and inverse bounds are uniform on each compact subdisk, with constants depending on that subdisk and the branch.

The gauge in (1) is transverse to common root scaling. Its stationary Jacobian is the seven-dimensional relative Jacobian of an eight-dimensional coefficient problem. Consequently the full zero-frequency matrix has rank seven and precisely the common translation kernel. The [universal acoustic identity](finite-beta-quasipolynomial-bloch-pencil-38.md) gives

\[
\mu_{\rm ac}(J(\theta))
=-\frac{4\pi^2}{8}\theta+O(\theta^2)
=-\frac{\pi^2}{2}\theta+O(\theta^2).
\tag{14}
\]

This does not eliminate any nonzero-frequency optical direction. The remaining target is the full \(3\times3\) Schur determinant, or equivalently the acoustic-factor-removed full determinant, on these seven now well-defined branches. The [cleared Schur recurrence](finite-beta-three-minority-cleared-schur-41.md) supplies a bounded representation without a degree-forty-nine branch-norm expansion.

## Consequence and limit

The actual midpoint fractions include the primitive ratio \(3/8\). Their prescribed larger period can contain repeated copies of the primitive eight-site cell. In a doubled period, the zero-frequency block contains both primitive frequencies zero and one half. Equation (14) settles only the first. Nonvanishing at one half, and then throughout \(0<\theta<1\), is still required before the full frozen hypothesis can be used in the global inverse theorem.

Thus the stationary discriminant and its monodromy are resolved on the complete open disk for the first required odd minority count. The nonzero-frequency Bloch condition, the exterior coarse-path portion near \(\lambda=1\), and the subsequent physical inverse remain separate open steps.
