# Period-map obstruction for the finite-arc moment system

This note gives exact projective coordinates for the [finite-arc moment system](complex-gap-moment-rh.md), and separates a valid local cusp construction from an invalid global upper-half-plane interpretation. It concerns the regular inverse-potential problem, with nonzero mass \(M=-16/\pi\), before the exponential gap arc self-intersects. No scalar differential equation or numerical root search is used.

The main obstruction is local at the ordinary off-arc point \(z=-1\): both projective factors lie on the real boundary of the modular upper half-plane. A choice of one factor on a smaller domain can still produce a local period map, but the jump representation alone neither selects that domain nor constrains the off-axis endpoint.

## Factor coordinate

Use the notation of the moment note:

$$
x=(X_0,X_1,X_2-4X_0),\qquad
d^2=\mathcal C=x_1^2-x_0x_2.
$$

Fix either square root \(d\), independently of \(z\). The two roots of

$$
x_0r^2-2x_1r+x_2=0
$$

give the unordered projective pair

$$
\boxed{\quad
\tau_\pm=\frac{i(X_1\pm d)}{2X_0}.
\quad}
$$

The alternative chart

$$
\tau_\pm=\frac{i(X_2-4X_0)}{2(X_1\mp d)}
$$

removes the apparent \(0/0\) singularity when appropriate. The factors are meromorphic functions on a chosen logarithm branch away from the finite arc. Their jumps are

$$
\boxed{
T:\tau_\pm\longmapsto\tau_\pm+1,
\qquad
J:\tau_\pm^-=-\frac1{\tau_\mp^+}.}
$$

The involution \(J\) exchanges the two labels when \(d\) is held fixed. Ignoring this exchange would give an incorrect scalar continuation law unless \(d=0\).

These statements follow directly from

$$
T:(x_0,x_1,x_2)\mapsto
(x_0,x_1-2ix_0,x_2-4ix_1-4x_0)
$$

and

$$
J:(x_0,x_1,x_2)\mapsto(x_2/4,x_1,4x_0).
$$

At a regular endpoint \(W=0\), the two banks coincide, so \(X_2=8X_0\). Whenever \(X_0\ne0\) there,

$$
\tau_+\tau_-=-1.
$$

For \(d\ne0\) the two factors remain distinct: the endpoint involution fixes their unordered pair and exchanges them through \(S(\tau)=-1/\tau\). If \(X_0=0\) at the endpoint, the projective pair is \(\{0,\infty\}\), with the same exchange property. Thus no fixed-labeled factor is a scalar developing map with the original generators \(S,T\) on the original slit problem. One would have to retain the label exchange or introduce additional covering data. When \(d=0\), the factors coincide and this particular obstruction disappears; the upper-half-plane obstruction below still applies.

They establish projective continuation data. They do not assert that either factor takes values in the upper half-plane.

## Reciprocal fixed point

Put

$$
A(z)=R_1(z)+16\pi B,
\qquad s=\pi^{-1}\log z.
$$

Then

$$
\tau_\pm=-\frac{is}{2}+\frac{i(A\pm d)}{2R_0}.
$$

The moment reflection identities are

$$
R_0(1/z)=-R_0(z),\quad
A(1/z)=A(z),\quad
R_2(1/z)=-R_2(z).
$$

On reciprocal logarithm branches \(s\leftrightarrow-s\), they imply

$$
\tau_\pm(1/z)=-\tau_\pm(z).
$$

Near \(z=-1\), use the logarithm branch with \(s=i\) at that point. The reciprocal map now lifts to \(s\leftrightarrow2i-s\), so

$$
\tau_\pm(2i-s)=1-\tau_\pm(s).
$$

The exponential image of the straight gap does not contain \(-1\) when \(|\operatorname{Im}a|<1\). All three \(R_m\) are therefore analytic in a neighborhood of this point.

If \(d\ne0\), the constant invariant and reflection give

$$
R_0(-1)=R_2(-1)=0,\qquad A(-1)=\pm d.
$$

At \(s=i\), this means

$$
(x_0,x_1,x_2)=(0,A,-2iA),\qquad A\ne0.
$$

The projective root polynomial has roots \(r=\infty\) and \(r=-i\). Consequently

$$
\boxed{\quad
\{\tau_+(-1),\tau_-(-1)\}
=\{\infty,\tfrac12\},\qquad d\ne0.
\quad}
$$

This identity is independent of \(a\), \(B\), and the higher moments.

For \(d=0\), the two factors coincide. With \(u=s-i\), the function \(R_0\) is odd in \(u\), while \(A\) is even and \(A(0)=0\). Thus

$$
\tau=\frac{1-iu}{2}+\frac{iA(u)}{2R_0(u)}.
$$

The quotient \(A/R_0\) is odd and meromorphic. Since \(R_0\) is not identically zero when \(M\ne0\), it has a finite order of vanishing at this point. The odd quotient either vanishes at \(u=0\) or has a pole there. After removal of any common projective zero,

$$
\boxed{\quad
\tau(-1)\in\{\tfrac12,\infty\},\qquad d=0.
\quad}
$$

In particular, the value is \(1/2\) whenever \(R_0\) has a simple zero.

## Consequence for a polarized period map

Neither factor can be a holomorphic map to

$$
\mathbb H=\{\tau:\operatorname{Im}\tau>0\}
$$

on a neighborhood containing \(z=-1\). Both possible limiting values are in \(\mathbb R\cup\{\infty\}\), the boundary of \(\mathbb H\). The same statement holds after any fixed real Möbius transformation, including every modular transformation. Exchanging the two factors does not change it.

The conclusion also rules out a map from a full punctured neighborhood of \(-1\) into \(\mathbb H\) whose singularity is only the displayed meromorphic extension. Composing such a map with a Cayley map to the unit disk would give a bounded holomorphic function with a removable singularity and a boundary value at the removed point. The maximum principle would force it to be constant, which is incompatible with its interior disk values.

There is a complementary obstruction at the two ends. As \(z\to0\) or \(z\to\infty\) in a sector of bounded argument,

$$
\begin{aligned}
\tau_\pm(z)
&=\frac{\log z}{2\pi i}
-\frac{i(16\pi B\pm d)}{2M}+O(z),
&&z\to0,\\
\tau_\pm(z)
&=\frac{\log z}{2\pi i}
+\frac{i(16\pi B\pm d)}{2M}+O(z^{-1}),
&&z\to\infty.
\end{aligned}
$$

Their imaginary parts tend to \(+\infty\) at zero and to \(-\infty\) at infinity. A fixed real Möbius transformation preserves or globally reverses the sign of the imaginary part according to the sign of its determinant. In either case, a fixed factor, either factor labeling, or a fixed real projective gauge cannot turn the full problem into one upper-half-plane period map covering both ends.

This excludes the direct interpretation of the displayed factor coordinates as global polarized elliptic periods. It does not exclude a different construction with additional analytic data, a restricted domain, or an auxiliary covering and extra cuts. The modular matrices alone do not supply those choices.

## Negative cusp obstruction

The opposite cusp signs also give an obstruction that does not depend on the factor formula. Suppose a holomorphic map \(\tau\) from the universal cover of a punctured disk \(0<|u|<\epsilon\) takes values in \(\mathbb H\) and has monodromy

$$
\tau(\log u+2\pi i)=\tau(\log u)+k,
\qquad k\in\mathbb R.
$$

Then

$$
F(u)=\tau(u)-\frac{k\log u}{2\pi i}
$$

is single-valued and holomorphic on the punctured disk. Its Laurent coefficient \(F_0\) is the circular mean of \(F\), even if the isolated singularity is essential. Therefore

$$
\frac1{2\pi}\int_0^{2\pi}
\operatorname{Im}\tau(re^{i\theta})\,d\theta
=-\frac{k}{2\pi}\log r+\operatorname{Im}F_0.
$$

The left side is positive. If \(k<0\), the right side tends to \(-\infty\) as \(r\downarrow0\), a contradiction.

Thus a nontrivial translational cusp of an \(\mathbb H\)-valued holomorphic map must have positive translation. In the real modular representation of this problem, a positive local loop at \(z=0\) acts by \(T\), while a positive local loop in \(u=1/z\) at infinity acts by \(T^{-1}\). The infinity cusp is negative. Hence this real monodromy representation itself cannot support a global polarized elliptic period map on the full four-punctured sphere. This statement is independent of which inverse-moment factors are considered.

An orientation-preserving real Möbius conjugacy does not change the sign of a parabolic cusp. An orientation-reversing real gauge reverses both cusp signs and leaves a negative cusp at the other end. Finite holomorphic covering multiplies each local translation by a positive ramification index and does not repair the obstruction.

## Valid local cusp

Exponentiating a factor cancels the logarithm exactly:

$$
\boxed{\quad
q_\pm(z)=e^{2\pi i\tau_\pm(z)}
=z\exp\left[-\pi\frac{R_1(z)+16\pi B\pm d}{R_0(z)}\right].
\quad}
$$

Near \(z=0\),

$$
q_\pm(z)=
\exp\left[\frac{\pi(16\pi B\pm d)}M\right]z
\,\bigl(1+O(z)\bigr).
$$

The coefficient is finite and nonzero. Hence each factor is an actual \(\mathbb H\)-valued holomorphic cusp germ on the universal cover of a sufficiently small punctured disk: \(|q_\pm|<1\) there, and its monodromy is \(\tau_\pm\mapsto\tau_\pm+1\). This construction works for every regular complex endpoint covered by the moment representation; it supplies no endpoint selection condition.

The exact reciprocal relation is

$$
q_\pm(1/z)=q_\pm(z)^{-1}.
$$

For \(d\ne0\), at \(z=-1\) the factor with finite projective value has \(q=-1\), whereas the factor with projective value \(\infty\) has an essential singularity: its exponent has a genuine finite-order pole because \(A\pm d\ne0\) there and \(R_0\) vanishes. Thus the cusp germ cannot be extended through this regular point by simply declaring its exponential to be a global elliptic parameter.

Any domain on which one factor remains in \(\mathbb H\) must stop at a real-value locus or avoid it. Away from zeros of \(X_0\), the exact pointwise condition is

$$
\boxed{\quad
\operatorname{Im}\tau_\pm
=\frac{\operatorname{Re}\bigl[(X_1\pm d)\overline{X_0}\bigr]}
{2|X_0|^2}>0.
\quad}
$$

The continuation matrices do not establish this real inequality, identify its connected domain, or tie that domain to the physical occupied contour.

## Imaginary-arc selection

The imaginary-gap reality class makes the limitation particularly explicit. Let \(a=ih\), \(W(ix)=iw(x)\), and use the real quantities of the moment note:

$$
X_0=u+iA_0,\qquad u=\pm2w(x),\qquad X_1\in\mathbb R,
$$

with

$$
d^2=X_1^2+4A_0^2+16w(x)^2.
$$

For a nonzero real solution, \(d>0\). Wherever \(w(x)\ne0\),

$$
\operatorname{Im}\tau_\pm
=\frac{(X_1\pm d)u}{2(u^2+A_0^2)}.
$$

Since \(d>|X_1|\) at such a point, the two factors lie in opposite half-planes. Exactly one is in \(\mathbb H\): it is \(\tau_+\) when \(u>0\), and \(\tau_-\) when \(u<0\). Reversing the bank reverses \(u\) and the preferred label, consistently with the \(J\) jump.

At every zero of \(w\), both projective factors lie on the real boundary. If \(A_0\ne0\), this follows directly from the displayed formula. If \(A_0=0\), then \(X_0=X_2=0\), so the roots are \(\{0,\infty\}\), again on the boundary. Consequently a strictly upper-half-plane selection cannot cover a sign-changing imaginary-gap potential, or any interior zero of it, without meeting a real-value wall. This is a restriction on the proposed period-map description; it is not a positivity requirement on the original gap potential.

For an off-axis gap, the real sum-of-squares identity used in this last section is absent. The general inequality above is then the available criterion. No condition on the complex endpoint follows from the modular representation without additional information about the moments or the physical contour.
