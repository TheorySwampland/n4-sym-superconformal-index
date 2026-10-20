# A Wronskian equation for the complex gap

Date: 2026-10-20. The finite-arc moment system determines more than its constant quadratic invariant. Its Wronskian has a scalar sign jump, controlled endpoint poles and fixed asymptotic normalization. These properties determine the Wronskian up to one accessory parameter on a generic regular gap, and determine it completely at a soft endpoint. Together with the forward quadratic invariant, this gives an explicit scalar third-order differential equation for the three moment components.

This is a necessary equation for the reduced full-kernel boundary-layer problem. It does not construct an admissible off-axis gap or prove participation in the original finite-fugacity contour. The deductions below await independent review.

## Moment curve and derivative

Use the [finite-arc moment system](complex-gap-moment-rh.md), with

$$
M=-\frac{16}{\pi},\qquad z=e^{\pi s},\qquad
R_m(z)=\int_{\Gamma_a}t^mW(t)
\frac{z+e^{\pi t}}{z-e^{\pi t}}\,dt,
$$

and write

$$
\begin{aligned}
X_0&=R_0,\\
X_1&=R_1-sR_0+16\pi B,\\
X_2&=R_2-2sR_1+s^2R_0-32\pi Bs.
\end{aligned}
$$

Every prime in this note is differentiation with respect to \(s\), including when a function is expressed in \(z\). Define the moment curve

$$
x=
\begin{pmatrix}
X_0\\ X_1\\ X_2-4X_0
\end{pmatrix},
\qquad
q(x)=x_1^2-x_0x_2,
\qquad
\mathcal C=256\pi^2B^2-M\mu_2+4M^2.
\tag{1}
$$

The exact inverse invariant states \(q(x)=\mathcal C\). Its symmetric bilinear form has matrix

$$
Q_{\rm m}=
\begin{pmatrix}
0&0&-1/2\\
0&1&0\\
-1/2&0&0
\end{pmatrix},
\qquad \det Q_{\rm m}=-\frac14.
\tag{2}
$$

The upper-kernel formula in [complex-gap-modular-invariant.md](complex-gap-modular-invariant.md#upper-kernel-reality) gives a general derivative bridge. Indeed,

$$
(L*W)(s)
=-\frac9{8\pi}(R_1-sR_0)',
$$

while the integrated inverse kernel gives

$$
(G*W)(s)
=-\frac1{32\pi}
\bigl[R_2-2sR_1+(s^2-8)R_0\bigr]'.
$$

In \(H_+=L*W-6iG*W-6iB\), the derivative of the intercept gauge cancels the last constant exactly. Therefore

$$
\boxed{
H_+(s)=\frac{3i}{16\pi}
\bigl[X_2'-8X_0'+6iX_1'\bigr].}
\tag{3}
$$

First take a real regular gap and \(0<\operatorname{Im}s<2\). The three upper resolvents at \(s,s+2i,s+4i\) lie in the same pole-free upper strip. The exact logarithmic translation of \(X\) then yields

$$
Y(s)=
\begin{pmatrix}H_+(s)\\H_+(s+2i)\\H_+(s+4i)\end{pmatrix}
=\frac{3i}{16\pi}
\begin{pmatrix}
-4&6i&1\\
4&2i&1\\
4&-2i&1
\end{pmatrix}
x'(s).
\tag{4}
$$

These identities subsequently continue with the same pole prescription. Direct multiplication with the forward invariant matrix gives

$$
\boxed{
Y^{\mathsf T}Q_{\rm f}Y
=-\frac9{16\pi^2}\,q(x').}
\tag{5}
$$

Let

$$
c_a=\cosh(\pi a),\qquad
\zeta(s)=\cosh(\pi s),\qquad
\Xi=c_a+\pi^2\sinh(\pi a)B'(a).
$$

The evaluated forward invariant consequently says

$$
\boxed{
E(s):=q(x'(s))
=M^2\frac{\zeta(s)-\Xi}{\zeta(s)-c_a}.}
\tag{6}
$$

The two quadratic identities retain different information: \(\mathcal C\) contains \(B\) and \(\mu_2\), while \(\Xi\) contains the shape derivative \(B'(a)\).

## Scalar Wronskian

Define

$$
\mathscr D(s)=\det[x(s),x'(s),x''(s)].
\tag{7}
$$

The finite-arc jump of \(x\) is the constant reflection

$$
x^-=
\begin{pmatrix}
0&0&1/4\\
0&1&0\\
4&0&0
\end{pmatrix}x^+.
$$

It has determinant \(-1\). Differentiating the constant jump relation gives

$$
\mathscr D^-=-\mathscr D^+.
\tag{8}
$$

The logarithmic translation has determinant one, including after the fixed change from \(X\) to \(x\). Thus
\(\mathscr D(s+2i)=\mathscr D(s)\): the determinant is a function of \(z\), even though its individual moment components contain \(\log z\).

Reflection of the finite Cauchy transforms gives, on corresponding branches,

$$
x(-s)=\operatorname{diag}(-1,1,-1)x(s).
$$

The derivative signs then imply

$$
\mathscr D(-s)=-\mathscr D(s).
\tag{9}
$$

At \(z\to\infty\), write \(b_0=16\pi B\). The leading moment terms are

$$
x(s)=
\begin{pmatrix}
M\\
b_0-Ms\\
\mu_2-4M-2b_0s+Ms^2
\end{pmatrix}
+O\!\left(z^{-1}(1+|\log z|^2)\right).
$$

Their determinant gives

$$
\mathscr D(\infty)=-2M^3.
\tag{10}
$$

At \(z\to0\), the corresponding polynomial is

$$
x(s)=
\begin{pmatrix}
-M\\
b_0+Ms\\
-\mu_2+4M-2b_0s-Ms^2
\end{pmatrix}
+O\!\left(z(1+|\log z|^2)\right),
$$

so

$$
\mathscr D(0)=2M^3.
\tag{11}
$$

The error and its first two \(s\)-derivatives vanish in these determinant limits. Since the determinant is single-valued around the punctures and bounded there, the apparent logarithmic singularities are removable.

At either endpoint of a generic regular gap, use a local coordinate \(u\) vanishing at that endpoint. The constant reflection jump splits \(x\) into an analytic part and a part in its fixed one-dimensional negative eigenspace:

$$
x(u)=A(u)+u^{1/2}v\,f(u),
\tag{12}
$$

where \(A,f\) are analytic and \(v\) is a fixed vector. The apparently most singular determinant term contains \(v\) in both differentiated columns and vanishes. Thus

$$
\mathscr D(u)=O(u^{-3/2}).
\tag{13}
$$

The same conclusion follows by expanding the first three half-integer terms explicitly. At a soft endpoint the half-integer part starts at \(u^{3/2}\), so the sharper bound is

$$
\mathscr D(u)=O(u^{-1/2}).
\tag{14}
$$

## Global determinant formula

Put

$$
A=e^{\pi a},\qquad
P_a(z)=(z-A)(z-A^{-1})=z^2-2c_a z+1.
$$

Initially take \(a>0\) real. Choose \(\sqrt{P_a(z)}\sim z\) at infinity, with its cut on the finite interval \([A^{-1},A]\). It has value \(-1\) at zero.

Equations (8) and (13) imply that

$$
\mathscr D(z)P_a(z)^{3/2}
$$

has no jump and no endpoint singularity. It is entire in the finite plane, including zero, and grows at most cubically at infinity. Hence it is a polynomial of degree at most three. Equations (9)–(11) make it reciprocal with the same leading and constant coefficient \(-2M^3\). Therefore a single accessory parameter \(\nu=\nu(a)\) gives the exact formula

$$
\boxed{
\mathscr D(z)
=-2M^3
\frac{(z+1)(z^2-2\nu z+1)}
{P_a(z)^{3/2}}.}
\tag{15}
$$

Equivalently,

$$
\boxed{
\mathscr D(s)^2
=4M^6
\frac{(\zeta(s)+1)(\zeta(s)-\nu)^2}
{(\zeta(s)-c_a)^3}.}
\tag{16}
$$

The argument does not assume that the three components themselves are algebraic. Only their determinant has the scalar sign jump (8).

At a soft endpoint, (14) makes
\(\mathscr D(z)\sqrt{P_a(z)}\) an entire polynomial of degree at most one. Its two fixed cusp limits determine it completely:

$$
\boxed{
\mathscr D_{\rm soft}(z)
=-2M^3\frac{z+1}{\sqrt{P_a(z)}},
\qquad
\mathscr D_{\rm soft}(s)^2
=4M^6\frac{\zeta(s)+1}{\zeta(s)-c_a}.}
\tag{17}
$$

Thus softness imposes both

$$
\Xi=c_a,\qquad \nu=c_a.
\tag{18}
$$

The first equality follows from the exact shape identity; the second follows independently from the determinant's improved endpoint order. These identities continue to regular complex gaps with simple exponential image and the same finite-arc prescription. For the strip \(|\operatorname{Im}a|<1\), the contour is simple; points where the Fredholm inverse is singular are excluded.

## Differential equation

For any three vectors, the determinant of their Gram matrix is \(\det Q_{\rm m}\) times the square of their coordinate determinant. Differentiating \(q(x)=\mathcal C\) and using (6) gives

$$
\left(
\langle x^{(j)},x^{(k)}\rangle
\right)_{j,k=0}^2
=
\begin{pmatrix}
\mathcal C&0&-E\\
0&E&E'/2\\
-E&E'/2&q(x'')
\end{pmatrix}.
$$

Consequently

$$
\boxed{
\mathscr D^2
=4E^3+\mathcal C(E')^2-4\mathcal C E\,q(x'').}
\tag{19}
$$

On a patch where \(\mathcal C E\mathscr D\ne0\), set

$$
\gamma=\frac{\mathscr D'}{\mathscr D}.
$$

The three vectors in (7) are independent. Differentiating that determinant fixes the coefficient of \(x''\) in \(x'''\) to be \(\gamma\). Pairing the remaining coefficients with \(x,x'\), and using (19), gives

$$
\boxed{
x'''=\alpha x+\beta x'+\gamma x'',}
\tag{20}
$$

where

$$
\alpha=\frac{\gamma E-\tfrac32 E'}{\mathcal C},
$$

$$
\beta=
\frac{E''}{2E}
-\frac{(E')^2}{4E^2}
-\frac{E}{\mathcal C}
+\frac{\mathscr D^2}{4\mathcal C E^2}
-\frac{\gamma E'}{2E}.
\tag{21}
$$

Thus each of \(x_0,x_1,x_2\) satisfies the same scalar equation. The coefficients are explicit rational functions of \(z\), with parameters \(a,\Xi,\nu,\mathcal C\), after using \(\partial_s=\pi z\partial_z\). Zeros of \(E\) and \(\mathscr D\) can give apparent singularities of this scalar choice of cyclic coordinate; they are not automatically singularities of the original moment vector.

There is also a useful degenerate constraint. If \(\mathcal C=0\), (19) still holds without division and gives \(\mathscr D^2=4E^3\). Comparing (6) and (16) as rational functions of \(\zeta\) yields

$$
(\zeta-\Xi)^3=(\zeta+1)(\zeta-\nu)^2.
$$

All roots must therefore agree:

$$
\boxed{\mathcal C=0\quad\Longrightarrow\quad \Xi=\nu=-1.}
\tag{22}
$$

In particular a regular soft point with \(c_a\ne-1\) necessarily has \(\mathcal C\ne0\). The exceptional value \(c_a=-1\) is the first matter collision or one of its translates, outside the regular pre-collision situation.

## Soft equation

At a regular soft point put

$$
k=\frac{M^2}{\mathcal C},\qquad
r(s)=\frac{d}{ds}
\log\frac{e^{\pi s}+1}{\sqrt{P_a(e^{\pi s})}}.
$$

An equivalent formula is

$$
r(s)=
\frac{\pi}{2}\tanh\frac{\pi s}{2}
-\frac{\pi}{2}
\frac{\sinh(\pi s)}{\cosh(\pi s)-c_a}.
\tag{23}
$$

Substituting (17) into (20)–(21) gives

$$
\boxed{
x'''-r(s)x''
-k\,\frac{c_a+1}{\cosh(\pi s)-c_a}\,x'
-k\,r(s)x=0.}
\tag{24}
$$

The free local curvature of a constant-norm, constant-speed curve has disappeared: global analyticity fixed it through the Wronskian.

At \(s=a\), the indices of (24) are \(0,1,3/2\), agreeing with the soft moment behavior. At \(s=i\), the Wronskian has a simple zero and the scalar equation has an apparent singularity with indices \(0,1,3\). It does not impose a local quantization of \(k\). To check this, put \(u=s-i\) and \(L=1+c_a\). Then

$$
r(s)=\frac1u+
\left(\frac{\pi^2}{12}-\frac{\pi^2}{2L}\right)u+O(u^3),
$$

and the equation becomes

$$
x'''-r x''
+\frac{kL}{\cosh(\pi u)+c_a}x'
-krx=0.
$$

For a power series \(x=\sum_{n\ge0}a_nu^n\), the only initial constraint is \(a_2=-ka_0/2\). The constant coefficient cancels identically, leaving \(a_0,a_1,a_3\) free; all subsequent coefficients are determined recursively. There is no local logarithm condition selecting \(a\) or \(k\).

The remaining conditions are global. A solution must have the prescribed two cusp expansions, the fixed modular reflection and translation matrices in the original moment basis, the correct finite-arc jump density, and the required endpoint and occupied-contour prescription. Solving the differential equation with arbitrary \(a,k\) does not establish these conditions. Nor does the modular monodromy by itself turn one projective factor into a holomorphic upper-half-plane period map; the [period obstruction](complex-gap-period-obstruction.md) records that distinction.

The [soft Fuchsian connection](complex-gap-soft-fuchsian.md) makes this matching problem more explicit: the constant-speed frame lifts, on the endpoint double cover, to a rank-two system with four nilpotent residues and a concrete scalar Heun equation.

## Diagnostic

[complex_gap_wronskian.py](complex_gap_wronskian.py) computes the first three moment derivatives directly from the full-kernel Chebyshev solution. It fits \(\nu\) at one exterior complex point, then tests the same determinant formula and the differential equation at two other points. Its stored [output](complex_gap_wronskian.json) uses 64 modes and 320 gap nodes at \(a=0.2,0.5,0.8,0.3+0.7i\).

Across these samples, the fitted \(\nu\) varies by less than \(1.8\times10^{-15}\) in relative terms; the constant invariant, derivative invariant and squared Wronskian discrepancies are below \(4.5\times10^{-15}\). The normalized differential-equation residual is below \(2.1\times10^{-13}\). These are floating-point normalization checks, not certified enclosures, a soft-point search, or a contour-participation test.

The previously established [imaginary-gap exclusion](complex-gap-modular-invariant.md#upper-kernel-reality) remains in force. Equation (24) and its spin lift provide a new global matching problem for genuinely complex gaps; they do not reopen the excluded imaginary segment or settle the original signed-coefficient proposition.
