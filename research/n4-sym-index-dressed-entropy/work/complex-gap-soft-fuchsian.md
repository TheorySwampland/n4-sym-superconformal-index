# A four-cusp system at a soft gap

Date: 2026-10-20. At a regular soft endpoint, the exact moment curve lifts to an explicit rank-two Fuchsian system after the double cover of its two endpoints. Its four residues are nilpotent, and a scalar component satisfies a concrete Heun equation. This gives an actual necessary rank-two connection at a soft point, without assuming a holomorphic elliptic period map.

The construction is restricted to the soft locus. It is not yet a rank-two isomonodromic realization of the entire varying-gap Fredholm family, nor a formula identifying \(B(a)\) with a Painlevé function. Global matching to the fixed modular monodromy and to a physical integration contour remains necessary. The derivation awaits independent review.

## Constant-speed frame

Retain the notation of [complex-gap-wronskian-equation.md](complex-gap-wronskian-equation.md):

$$
q(x)=\mathcal C,\qquad
q(x')=E=M^2,\qquad
M=-\frac{16}{\pi},
$$

and

$$
\mathscr D(s)^2
=4M^6
\frac{\cosh(\pi s)+1}{\cosh(\pi s)-\cosh(\pi a)}.
\tag{1}
$$

Assume distinct exponential endpoints and a regular soft solution. The Wronskian argument proves \(\mathcal C\ne0\). Choose square roots locally and set

$$
\omega^2=\frac{E}{\mathcal C},
\qquad
e_0=\frac{x}{\sqrt{\mathcal C}},
\qquad
e_1=\frac{x'}{\sqrt E}.
$$

The two vectors are orthonormal for the complex bilinear form \(q\). Complete them by an orthonormal normal \(e_2\). Differentiating their pairings gives

$$
e_0'=\omega e_1,\qquad
e_1'=-\omega e_0+\kappa e_2,\qquad
e_2'=-\kappa e_1.
\tag{2}
$$

The determinant of the matrix of \(q\) is \(-1/4\). Computing \(\det[x,x',x'']\) in this orthonormal frame therefore yields

$$
\kappa^2
=-\frac{\mathscr D^2}{4\mathcal C E^2}
=-\omega^2
\frac{\cosh(\pi s)+1}{\cosh(\pi s)-\cosh(\pi a)}.
\tag{3}
$$

Let

$$
z=e^{\pi s},\qquad A=e^{\pi a},\qquad
P_a(z)=(z-A)(z-A^{-1}),
$$

and choose the normal orientation so that

$$
\kappa=i\omega f(s),\qquad
f(s)=\frac{z+1}{\sqrt{P_a(z)}}.
\tag{4}
$$

A change of the sign of the square root is absorbed by the orientation of \(e_2\). The square in (3) is independent of that choice.

Under a fixed identification of \(\mathfrak{so}_3(\mathbb C)\) with \(\mathfrak{sl}_2(\mathbb C)\), the frame connection has the spin lift

$$
\frac{d\psi}{ds}
=\frac{\omega}{2}
\begin{pmatrix}
-f(s)&1\\
-1&f(s)
\end{pmatrix}\psi.
\tag{5}
$$

One direct convention check starts from the traceless matrix

$$
\mathsf M(v)=
\begin{pmatrix}
v_0&v_1+iv_2\\
v_1-iv_2&-v_0
\end{pmatrix},
\qquad
\det\mathsf M(v)=-(v_0^2+v_1^2+v_2^2).
$$

Commutation with
\(\tfrac12\left(\begin{smallmatrix}i\kappa&-\omega\\
\omega&-i\kappa\end{smallmatrix}\right)\)
acts on \(v\) by the skew matrix of (2). Conjugating this rank-two matrix by a fixed diagonal matrix reverses its two off-diagonal entries and gives (5). Transposing the row-frame convention changes the overall sign of the skew connection, which is also accommodated by the constant frame choice. No variable-dependent gauge or new singularity is used here.

## Endpoint cover

Write

$$
\varrho=A^{-1}=e^{-\pi a},
\qquad
u^2=\frac{z-A^{-1}}{z-A},
\qquad
z=\frac{Au^2-A^{-1}}{u^2-1}.
\tag{6}
$$

The distinct-endpoint assumption is \(\varrho^2\ne1\). On this double cover,

$$
\sqrt{P_a(z)}
=\frac{(A-A^{-1})u}{u^2-1},
$$

and hence

$$
f(s)=\frac{u^2-\varrho}{(1-\varrho)u},
\qquad
\frac{ds}{du}
=-\frac{2(1-\varrho^2)u}
{\pi(u^2-1)(u^2-\varrho^2)}.
\tag{7}
$$

The apparent pole of \(f\) at \(u=0\) cancels the zero of \(ds/du\). Both endpoint preimages, \(u=0,\infty\), are ordinary points of the pulled-back rank-two connection.

Substitute (7) into (5), then conjugate by the constant basis with columns \((1,1)^{\mathsf T}\) and \((1,-1)^{\mathsf T}\). The result is

$$
\boxed{
\frac{d\psi}{du}
=\frac{\omega}{\pi}
\begin{pmatrix}
0&
\displaystyle\frac1{u-1}-\frac1{u+\varrho}\\[6pt]
\displaystyle\frac1{u-\varrho}-\frac1{u+1}&0
\end{pmatrix}\psi.}
\tag{8}
$$

This is a Fuchsian system with precisely four candidate poles:

$$
u=1,\quad -\varrho,\quad \varrho,\quad -1.
$$

Their residue matrices are

$$
\boxed{
\frac{\omega}{\pi}E_{12},\quad
-\frac{\omega}{\pi}E_{12},\quad
\frac{\omega}{\pi}E_{21},\quad
-\frac{\omega}{\pi}E_{21},
}
\tag{9}
$$

respectively. They are nonzero and nilpotent. Their sum is zero, and the matrix in (8) is \(O(u^{-2})\) at infinity, so infinity is ordinary in the reciprocal coordinate. The four local exponent differences are zero.

The two lifts of \(z=\infty\) are \(u=\pm1\); the two lifts of \(z=0\) are \(u=\pm\varrho\). A standard cross-ratio of these four points is

$$
\boxed{
\widehat t
=\left(\frac{1-\varrho}{1+\varrho}\right)^2
=\tanh^2\frac{\pi a}{2}.}
\tag{10}
$$

Thus the all-parabolic parameter sector identified in [complex-gap-pvi-parameter.md](complex-gap-pvi-parameter.md) has a direct connection realization on the soft locus. The construction does not establish the required isomonodromic family away from that locus.

## Scalar equation

Put

$$
g=\frac{\omega}{\pi},\qquad
F_1(u)=\frac{1+\varrho}{(u-1)(u+\varrho)},
\qquad
F_2(u)=\frac{1+\varrho}{(u-\varrho)(u+1)}.
$$

The two equations in (8) are
\(\psi_1'=gF_1\psi_2\) and
\(\psi_2'=gF_2\psi_1\). Eliminating \(\psi_2\) gives

$$
\boxed{
\psi_1''
+\left(\frac1{u-1}+\frac1{u+\varrho}\right)\psi_1'
-g^2
\frac{(1+\varrho)^2}{(u^2-1)(u^2-\varrho^2)}
\psi_1=0.}
\tag{11}
$$

This is a four-singularity Heun equation after a Möbius change of variable. Its scalar indices are \(0,0\) at \(u=1,-\varrho\), and \(0,1\) at \(u=\varrho,-1\). The latter integer shifts arise from projecting the first-order system to one component; all four rank-two monodromies are unipotent. Infinity remains an ordinary point in the system.

The coefficients depend only on \(a\) and

$$
g^2=\frac{M^2}{\pi^2\mathcal C}.
\tag{12}
$$

No \(s\)-dependent accessory function remains at a soft point.

## Global matching

Equation (8) is a necessary connection for an existing regular soft moment curve. Conversely, solving it for arbitrary \(a,g\) does not construct that curve. Its global monodromy must agree, up to a simultaneous constant conjugation and the central signs of the spin lift, with the pullback of the original modular reflection/translation representation. The prescribed moment cusp expansions and the inverse Cauchy-transform jump must also be recovered.

The fixed nilpotent residues do not make those conditions automatic. Products of local monodromies based at a common point involve connection matrices between the singularities; they cannot be replaced by products of the bare residue exponentials in four unrelated local frames.

This connection therefore supplies a concrete two-parameter global matching problem. It does not imply a polarized elliptic period map, evade the [negative-cusp obstruction](complex-gap-period-obstruction.md), or prove that a matched solution contributes to the original gauge integral.
