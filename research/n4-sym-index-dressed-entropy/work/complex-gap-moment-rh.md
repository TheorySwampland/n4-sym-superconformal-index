# A finite-arc moment resolvent for the gap equation

This note gives another exact formulation of the reduced scalar boundary layer, complementary to the rotated resolvent in [complex-gap-monodromy.md](complex-gap-monodromy.md). Integrating the inverse kernel once produces a Cauchy problem on one finite arc with three moment resolvents. A polynomial gauge retains the outer intercept \(B\) while making both its jump and its logarithmic monodromy constant. The resulting quadratic invariant is constant on the entire sphere and gives explicit moment and midpoint constraints.

The construction applies to a regular solution of the [finite-gap equation](complex-gap-fredholm.md), before the exponential image of the gap self-intersects. It also applies to the regular homogeneous eigenfunctions at a Fredholm resonance. A positivity identity on the imaginary arc proves that a zero-mass solution with zero intercept must vanish; this forces every high-mode resonance to be simple and source-coupled. The construction does not fix a physical occupied contour or imply the requested coefficient asymptotics.

## Integrated equation

The exact inverse kernel satisfies

$$
G(s)=-\frac{1}{32\pi}\frac{d}{ds}
\left[(s^2-8)\coth\frac{\pi s}{2}\right].
$$

For an even gap potential \(W\) on \(\Gamma_a=[-a,a]\),

$$
\operatorname{FP}\int_{\Gamma_a}G(s-t)W(t)\,dt=-B
$$

therefore integrates to

$$
\operatorname{PV}\int_{\Gamma_a}
\bigl[(s-t)^2-8\bigr]\coth\frac{\pi(s-t)}2\,W(t)\,dt
=32\pi B s,\qquad s\in\Gamma_a.
$$

The integration constant is zero by reflection symmetry. Keep the fixed mass and the second moment separate:

$$
M=\int_{\Gamma_a}W(t)\,dt=-\frac{16}{\pi},
\qquad
\mu_2=\int_{\Gamma_a}t^2W(t)\,dt.
$$

Set \(z=e^{\pi s}\), and define

$$
R_m(z)=\int_{\Gamma_a}
t^mW(t)\frac{z+e^{\pi t}}{z-e^{\pi t}}\,dt,
\qquad m=0,1,2.
$$

These are finite Cauchy transforms. No infinite-tail subtraction is needed. Their arc has endpoints \(e^{-\pi a}\) and \(e^{\pi a}\); it is simple when \(|\operatorname{Im}a|<1\).

On the arc the equation is

$$
(s^2-8)\operatorname{PV}R_0
-2s\operatorname{PV}R_1
+\operatorname{PV}R_2
=32\pi B s.
$$

With a consistent bank orientation, Plemelj gives

$$
R_m^+-R_m^-=-4i\,s^mW(s).
$$

Only this common jump relation, not its overall orientation sign, enters the following homogeneous system.

## Gauge retaining the intercept

First form the centered moment combination

$$
F_0=R_0,\qquad
F_1=R_1-sR_0,\qquad
F_2=R_2-2sR_1+s^2R_0.
$$

The jumps of \(F_1,F_2\) vanish. The remaining boundary equation is

$$
\operatorname{PV}(F_2-8F_0)=32\pi B s.
$$

Use the intercept-dependent gauge

$$
X_0=F_0,\qquad
X_1=F_1+16\pi B,\qquad
X_2=F_2-32\pi B s.
$$

Then

$$
X^- =JX^+,\qquad
J=
\begin{pmatrix}
-1&0&1/4\\
0&1&0\\
0&0&1
\end{pmatrix}.
$$

The functions \(R_m\) are single-valued off the finite arc, while \(s=\pi^{-1}\log z\) changes by \(2i\) around \(z=0\). Consequently

$$
X(s+2i)=TX(s),\qquad
T=
\begin{pmatrix}
1&0&0\\
-2i&1&0\\
-4&-4i&1
\end{pmatrix}.
$$

The choice of gauge is essential here: it makes the translation homogeneous without setting \(B=0\).

Writing

$$
x=(X_0,X_1,X_2-4X_0)^{\mathsf T}
$$

makes the jump especially simple:

$$
x_0^-=x_2^+/4,\qquad x_1^-=x_1^+,\qquad x_2^-=4x_0^+.
$$

In the symmetric-square convention \(x=(u^2,uv,v^2)\), the two transformations lift projectively to

$$
\mathsf J=
\begin{pmatrix}0&1/2\\2&0\end{pmatrix},
\qquad
\mathsf T=
\begin{pmatrix}1&0\\-2i&1\end{pmatrix}.
$$

For the projective coordinate \(\tau=i(v/u)/2\), these act as

$$
\tau\longmapsto-\frac1\tau,\qquad
\tau\longmapsto\tau+1.
$$

Thus the constant transformation group is a symmetric-square realization of the modular group. This describes the continuation data; it does not establish a holomorphic period map, an elliptic fibration, or a theta-function solution for arbitrary \(a\).

## Constant quadratic invariant

Both transformations preserve

$$
\mathcal C=X_1^2-X_0X_2+4X_0^2=x_1^2-x_0x_2.
$$

Substituting the moment definitions cancels every logarithm:

$$
\boxed{
\mathcal C(z)=
\bigl(R_1(z)+16\pi B\bigr)^2
-R_0(z)R_2(z)+4R_0(z)^2.}
$$

The jump equations make \(\mathcal C\) continuous across the finite arc. If \(W\) has the regular finite-gap square-root endpoint behavior, each \(R_m\) remains bounded there; the same is true for a soft solution with \(W\) starting at power \(3/2\). Hence the possible endpoint singularities of \(\mathcal C\) are removable.

At zero and infinity,

$$
(R_0,R_1,R_2)(\infty)=(M,0,\mu_2),
\qquad
(R_0,R_1,R_2)(0)=(-M,0,-\mu_2).
$$

Liouville's theorem therefore gives the exact global identity

$$
\boxed{
\bigl(R_1+16\pi B\bigr)^2-R_0R_2+4R_0^2
=256\pi^2B^2-M\mu_2+4M^2.}
$$

Unlike the [forward-density invariant](complex-gap-modular-invariant.md), this inverse-potential invariant is constant even for a generic finite-gap solution with a hard exterior density edge: \(W\) itself still vanishes as a square root.

## Reflection and fixed-point constraint

Reflection symmetry gives

$$
R_m(1/z)=(-1)^{m+1}R_m(z).
$$

At \(z=-1\), provided this point lies off the arc, \(R_0=R_2=0\). Consequently

$$
\boxed{
\bigl(R_1(-1)+16\pi B\bigr)^2
=256\pi^2B^2-M\mu_2+4M^2.}
$$

The point \(z=1\) is the image of the gap midpoint. Its principal values obey \(\operatorname{PV}R_0=\operatorname{PV}R_2=0\); \(R_1\) has no jump there, and the two banks of \(R_0\) equal \(\mp2iW(0)\). Thus

$$
\boxed{
\bigl(R_1(-1)+16\pi B\bigr)^2
=\bigl(R_1(1)+16\pi B\bigr)^2-16W(0)^2.}
$$

These relations retain \(B\) and a genuine density datum. They are necessary global constraints, not substitutes for the full singular-integral equation.

For an imaginary gap \(a=ih\), \(0<h<1\), the regular real Fredholm branch has \(W(ix)=i\,w(x)\) with \(w\) real and even. Then

$$
\int_{-h}^{h}w(x)\,dx=\frac{16}{\pi},
\qquad
\mu_2=\int_{-h}^{h}x^2w(x)\,dx,
$$

and

$$
R_1(-1)=-\int_{-h}^{h}
x\tan\frac{\pi x}{2}\,w(x)\,dx,
\qquad
R_1(1)=\int_{-h}^{h}
x\cot\frac{\pi x}{2}\,w(x)\,dx.
$$

The midpoint value of \(x\cot(\pi x/2)\) is understood by continuity. In particular,

$$
\mathcal C
=\bigl(R_1(1)+16\pi B\bigr)^2+16w(0)^2\geq0.
$$

This is a reality constraint for the reduced imaginary-gap branch, not a claim that \(w\), the exterior density, or a full complex saddle has positive mass everywhere.

## Positive invariant on the entire imaginary arc

The positivity extends from the midpoint to every interior point of the imaginary gap. Write \(s=ix\), \(W(ix)=i\,w(x)\), with \(w\) real and even. On the arc,

$$
\operatorname{PV}R_0(e^{\pi ix})=iA(x),
\qquad A(x)\in\mathbb R.
$$

The principal value of \(R_1\) is real, while that of \(R_2\) is imaginary. Hence \(X_1\), whose jump already vanished, is real. The gap equation gives

$$
X_2=8iA(x).
$$

Plemelj gives the two banks \(X_0=iA(x)\pm2w(x)\). In either bank,

$$
\boxed{
\mathcal C=X_1(x)^2+4A(x)^2+16w(x)^2.}
$$

For the next implication, allow the real mass \(M\) to be arbitrary; the derivation of the invariant is unchanged. If an even real imaginary-gap solution has \(M=0\) and \(B=0\), its value at infinity is \(\mathcal C=0\). The pointwise sum of squares then forces \(w(x)=0\) throughout the gap. Therefore

$$
\boxed{
M=B=0,\quad G*W=-B\text{ on the imaginary gap}
\quad\Longrightarrow\quad W=0}
$$

within the regular finite-gap endpoint class. No positivity of the function \(w\) was assumed.

## Simplicity and source coupling

At a high-mode Fredholm resonance, take a real kernel vector \(\phi\) of \(I-\mathcal T_h\), using the symmetric operator in [complex-gap-resonance-sequence.md](complex-gap-resonance-sequence.md). Set

$$
c_0=0,\qquad
c_n=i(D^{-1/2}\phi)_n\quad(n\geq2).
$$

It defines a nonzero \(W(ix)=i\,w(x)\) with zero mass. Because \(g\) is analytic for \(h<1\), the null-vector equation forces exponential Chebyshev decay; this \(W\) automatically has the regular square-root endpoint class used by the invariant. The high-mode equations are satisfied, and the zeroth equation supplies a real intercept

$$
B=\frac{1}{2\pi h}\langle\phi,\beta_h\rangle,
\qquad
(\beta_h)_n=
2\pi h^2(D^{-1/2})_{nn}\mathsf M_{n0}(ih).
$$

If the source coupling vanished, then \(M=B=0\), contradicting the preceding uniqueness statement. Thus every nonzero kernel vector has nonzero coupling to \(\beta_h\).

A kernel of dimension at least two would contain a nonzero vector orthogonal to this one source vector, also impossible. Consequently every high-mode resonance has a one-dimensional kernel and is source-coupled. The strict positive derivative form established in the resonance note makes each crossing transverse. Each is therefore a simple pole of the fixed-mass solution and of \(B\), not merely a singularity of an unforced operator.

## What remains

The finite-arc system packages the full inverse kernel into a Cauchy problem with explicit endpoint, moment, and logarithmic data. Its modular continuation group and constant quadratic constraint offer a route to a differential or automorphic formulation. Its real-arc positivity proves simplicity and source coupling throughout the accumulating resonance sequence.

The complementary [upper-kernel reality theorem](complex-gap-modular-invariant.md#upper-kernel-reality) excludes every regular soft solution on \(a=ih\), \(0<h<1\), including branches after the first resonance. With \(\widetilde R_0(s)=R_0(e^{\pi s})\), it also identifies the forward/inverse bridge \(H(2i)=3i\,\widetilde R_0'(0)/(2\pi)\). The remaining gap problem therefore needs a different complex endpoint or contour continuation. Neither representation yet determines that continuation or supplies the signed-coefficient estimate required by the research question.
