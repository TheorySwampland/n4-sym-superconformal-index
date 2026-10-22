# Global phase stability of the two-scalar saddle

Date: 2026-10-23. The full real four-phase Hessian of the formal two-scalar saddle is negative definite at every positive transverse charge pair. This extends the diagonal and nearby-ratio calculation in [double-scalar-geometry.md](double-scalar-geometry.md) to the entire geometric face parametrized in [double-scalar-transverse-entropy.md](double-scalar-transverse-entropy.md). The common scalar phase is also a submersion everywhere on that face, so its rational level sets are globally dense.

These statements settle local formal stability and rational-phase availability. They do not show dominance on the complete fugacity torus, a nonzero physical joint scalar residue, or an exact-index coefficient asymptotic. The derivation awaits independent review.

## Actual geometric parametrization

Use the unique positive maximizing core from the global transverse theorem:

\[
q_1=q_2=q=t/2,\quad q_3=z,\quad
j_1=X-z,\quad j_2=Y-z,\qquad X,Y>0.
\tag{1}
\]

Write

\[
\begin{gathered}
D=2t+1,\qquad 0<2z<t,\qquad
A=\frac{tz(D+2z)}{2(t+1)},\qquad \kappa=\sqrt A,\\
w=q-z>0,\qquad g=q^2+A,\qquad
d=\frac{t+2z}{2(D+2z)},\qquad c=1-2d=\frac{t+1}{D+2z}.
\end{gathered}
\tag{2}
\]

The transverse sum and product are

\[
X+Y=\frac{t^2}{2}+\frac{z(3t+2-2tz)}{t+1},\qquad
XY=\frac{D^2z(t+2z)}{2(t+1)}.
\tag{3}
\]

The corresponding formal additive potentials are the actual ones of the canonical geometric problem:

\[
\Delta_1=\Delta_2=d,\quad
\Delta_3=d\frac{q-i\kappa}{z-i\kappa},\quad
\sigma=-d\frac{q-i\kappa}{j_1+i\kappa},\quad
\tau=-d\frac{q-i\kappa}{j_2+i\kappa}.
\tag{4}
\]

They obey \(\Delta_3=c+\sigma+\tau\), the balance relation \(\sum_i\Delta_i-\sigma-\tau=1\), and the prescribed positive angular decays. We study

\[
\mathcal F=-\frac{\pi i\Delta_1\Delta_2(1+\sigma+\tau-\Delta_1-\Delta_2)}{\sigma\tau}
\tag{5}
\]

in the four independent coordinates \((\Delta_1,\Delta_2,\sigma,\tau)\). A phase variation is real in these additive coordinates, holding their imaginary parts fixed. The linear change to the four independent index coordinates is invertible, so definiteness is unchanged by that coordinate choice.

## Sheet identities in the inverse potentials

The charge-sheet equation and the definition of \(A\) give

\[
(j_1+i\kappa)(j_2+i\kappa)
=-2(z-i\kappa)(q-i\kappa)^2.
\tag{6}
\]

Indeed, its imaginary part is \(j_1+j_2=2(q^2+2qz-A)\), and its real part is the sheet equation \(2q^2z+j_1j_2=(4q+2z+1)A\). Thus (4) implies the useful exact identities

\[
\boxed{
\frac1{\sigma\tau}=-\frac{2(z-i\kappa)}{d^2},\qquad
\frac{\Delta_3-d}{\sigma\tau}=-\frac{2w}{d}.
}
\tag{7}
\]

The inverse period imaginary parts are

\[
\Im\frac1\sigma=-\frac{\kappa(X+w)}{dg},\qquad
\Im\frac1\tau=-\frac{\kappa(Y+w)}{dg}.
\tag{8}
\]

The remaining stationarity identities are

\[
\frac{d^2(c+\tau)}{2\sigma^2\tau}=X,\qquad
\frac{d^2(c+\sigma)}{2\sigma\tau^2}=Y.
\tag{9}
\]

They follow either by substituting (3)–(4), or by differentiating (5) and using the real physical charge reconstruction. Together (7) and (9) prove stationarity in all four real phase directions: each first derivative of \(\mathcal F\) is purely imaginary. No phase-maximization assumption is used in the Hessian argument.

## Full Hessian matrix

Use orthonormal electric variations

\[
\delta\Delta_1=(e_++e_-)/\sqrt2,\qquad
\delta\Delta_2=(e_+-e_-)/\sqrt2.
\]

Electric exchange symmetry decouples \(e_-\). Direct differentiation of (5), followed by (7)–(9), gives

\[
\boxed{
-\Re D^2\mathcal F
=\frac{2\pi\kappa}{d}
\begin{pmatrix}1&0\\0&\mathsf M\end{pmatrix}
}
\tag{10}
\]

in the ordered coordinates \((e_-,e_+,\delta\sigma,\delta\tau)\), where

\[
\mathsf M=
\begin{pmatrix}
3&\dfrac{\sqrt2(wX+w^2-g)}{g}&\dfrac{\sqrt2(wY+w^2-g)}{g}\\[2mm]
\dfrac{\sqrt2(wX+w^2-g)}{g}&\dfrac{2X(X+w)}{g}&C\\[2mm]
\dfrac{\sqrt2(wY+w^2-g)}{g}&C&\dfrac{2Y(Y+w)}{g}
\end{pmatrix},
\qquad C=\frac{4cz}{d}=\frac{8z(t+1)}{t+2z}.
\tag{11}
\]

For example, the antisymmetric electric Hessian is \(\pi i\Delta_3/(\sigma\tau)\), whose real part is \(-2\pi\kappa/d\). The symmetric electric entry is \(\pi i(4d-\Delta_3)/(\sigma\tau)\), with real part \(-6\pi\kappa/d\). The mixed symmetric-electric/first-period entry is

\[
-\sqrt2\pi i d\left[\frac1{\sigma\tau}
-\frac{\Delta_3-d}{\sigma^2\tau}\right].
\]

Its real part is the corresponding entry of (10)–(11). Finally, \(\mathcal F_{\sigma\sigma}=-4\pi iX/\sigma\) at the stationary point, and \(\mathcal F_{\sigma\tau}=-\pi i d^2c/(\sigma^2\tau^2)\), giving the period block. These formulas retain the full four-phase Hessian, including the electric-period mixing.

## Positive determinant factorization

The diagonal entries of the lower two-by-two period block \(\mathsf P\) are positive because \(X,Y,w,g>0\). Eliminating \(X+Y\) and \(XY\) with (3) gives

\[
\boxed{
\det\mathsf P
=\frac{8z}{t(t+2z)^2}
\left[(t-2z)^2+4t^3(t+1)+8t^3z+16tz^2(t+1)\right]>0.
}
\tag{12}
\]

The complete determinant likewise factors as

\[
\boxed{
\det\mathsf M
=\frac{8z(2t+2z+1)}{t(t+1)(t+2z)^2}
\left[4t^4+16t^3z+8t^3+32t^2z+3t^2+12tz-4z^2\right]>0.
}
\tag{13}
\]

Every term in the square bracket is positive except the last one, and \(0<2z<t\) gives \(12tz-4z^2>10tz>0\). Thus \(\mathsf P\) is positive definite. Its Schur complement in \(\mathsf M\) is the positive scalar \(\det\mathsf M/\det\mathsf P\). Therefore \(\mathsf M\) is positive definite. Since the prefactor in (10) is positive, this proves

\[
\boxed{\Re D^2\mathcal F<0\quad\text{for every }X,Y>0.}
\tag{14}
\]

In particular the complex Hessian is nonsingular: for a complex symmetric Hessian, a negative-definite real part is its negative-definite Hermitian part, which rules out a complex null vector. On each compact transverse-charge set, continuity supplies a strictly positive uniform phase margin. The factorization can be verified by expanding the symmetric polynomials in \(X,Y\) and substituting (3); exact symbolic expansion gives zero residual in (12) and (13).

## Angular boundary degeneration

There is no ratio-independent positive lower margin. At fixed \(t>0\), send \(z\downarrow0\), choosing \(X\ge Y\). Equation (3) gives

\[
X=\frac{t^2}{2}+O_t(z),\qquad
Y=\frac{D^2}{t(t+1)}z+O_t(z^2),\qquad
\kappa=\sqrt{\frac{tD}{2(t+1)}}\sqrt z\,[1+O_t(z)].
\tag{15}
\]

The \((e_+,\delta\sigma)\) block of \(\mathsf M\) tends to

\[
\begin{pmatrix}3&\sqrt2t\\\sqrt2t&2t(t+1)\end{pmatrix},
\]

whose determinant is \(2t(2t+3)>0\). The remaining diagonal entry is \(4D^2z/[t^2(t+1)]+O_t(z^2)\), and its two off-diagonal entries are \(O_t(z)\). Elementary Schur-complement perturbation therefore yields

\[
\lambda_{\min}(-\Re D^2\mathcal F)
=\frac{2\pi\kappa}{d}
\left[\frac{4D^2}{t^2(t+1)}z+O_t(z^2)\right]
\asymp_t z^{3/2}.
\tag{16}
\]

The exchange \(X\leftrightarrow Y\) gives the other angular boundary. Thus the theorem covers every fixed positive ratio, but a contour argument uniform as an angular charge tends to zero must account for this shrinking Gaussian scale.

## Rational common phase throughout the face

Both zero-decay scalars have the same real additive phase \(d\). The global inverse theorem makes \(t,z\) real analytic in \(X,Y\). Away from \(X=Y\), the Jacobian of \((X,Y)\mapsto(X+Y,XY)\) is nonzero, and the inverse Jacobian in the transverse theorem is nonzero. Also

\[
\frac{\partial d}{\partial z}=\frac{t+1}{(2t+1+2z)^2}>0.
\tag{17}
\]

Hence \(d(X,Y)\) is a submersion off the diagonal. On the diagonal, write \(t=(r^2-1)/2\), \(z=(r-1)^3/[4(r+1)]\), \(r>1\). Then

\[
d=\frac{r-1}{3r-1},\qquad \frac{dd}{dr}=\frac2{(3r-1)^2}>0.
\tag{18}
\]

The radial diagonal direction therefore remains noncritical. Thus \(d\) is a submersion on the entire positive transverse quadrant. Every nonempty open transverse set has an interval as part of its phase image, and consequently contains points with rational \(d\). At those points both scalar fugacities are the same root of unity.

This removes a geometric obstruction to joint rational-phase extraction at arbitrary angular ratios. It does not supply the required nonzero double-scalar current or its coupled tail bound. Local phase stability, rationality, and the exact geometric Legendre value remain separate from dominance and cancellation in the original signed integral.
