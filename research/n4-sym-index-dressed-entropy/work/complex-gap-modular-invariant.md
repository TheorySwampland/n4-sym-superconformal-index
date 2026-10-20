# Modular monodromy and the gap discriminant

Date: 2026-10-20. The three-component jump system of the reduced full-kernel gap problem is, projectively, the symmetric-square representation of the modular group. Its invariant quadratic form is a rational function whose only variable coefficient is the derivative of the outer intercept. An explicit upper kernel then gives a positive lower bound for the squared soft-edge function on every regular imaginary-gap interval before matter touching, excluding all such soft solutions. The associated binary quadratic form has a generically elliptic discriminant cover; the resolvent itself is not asserted to be algebraic.

The input is the exact [rotated resolvent](complex-gap-monodromy.md) and the [mass-normalized Fredholm equation](complex-gap-fredholm.md). The initial global argument uses a real straight gap \(a[-1,1]\), \(a>0\), on a regular Fredholm branch. It then continues analytically only while the stated cut and pole prescription remains valid. These deductions concern the reduced boundary-layer problem, not a contributing saddle of the original finite-fugacity integral. They await independent review.

## Modular coordinate

Write

$$
c=\frac{\pi}{6},\qquad w=e^{cs},\qquad
\zeta=e^{i\pi/3},\qquad
Y(w)=
\begin{pmatrix}H(w)\\H(\zeta w)\\H(\zeta^2w)\end{pmatrix}.
$$

Oddness of \(H\) gives the exact rotation relation

$$
Y(\zeta w)=P Y(w),\qquad
P=
\begin{pmatrix}
0&1&0\\0&0&1\\-1&0&0
\end{pmatrix}.
\tag{1}
$$

In particular \(P^3=-I\). The three reflection jumps are

$$
J_0=
\begin{pmatrix}
-1&3&-3\\0&1&0\\0&0&1
\end{pmatrix},\quad
J_1=
\begin{pmatrix}
1&0&0\\3&-1&3\\0&0&1
\end{pmatrix},\quad
J_2=
\begin{pmatrix}
1&0&0\\0&1&0\\-3&3&-1
\end{pmatrix}.
\tag{2}
$$

They obey \(P J_0P^{-1}=J_2\) and \(P^2J_0P^{-2}=J_1\).

For a \(2\times2\) matrix \(g=\left(\begin{smallmatrix}\alpha&\beta\\\gamma&\delta\end{smallmatrix}\right)\), use the symmetric-square convention

$$
\operatorname{Sym}^2g=
\begin{pmatrix}
\alpha^2&2\alpha\beta&\beta^2\\
\alpha\gamma&\alpha\delta+\beta\gamma&\beta\delta\\
\gamma^2&2\gamma\delta&\delta^2
\end{pmatrix}.
\tag{3}
$$

Set

$$
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
V=ST,
$$

$$
C=
\begin{pmatrix}
1&3&1\\-1&1&1\\-1&-1&1
\end{pmatrix},
\qquad
C^{-1}=
\begin{pmatrix}
\frac12&-1&\frac12\\
0&\frac12&-\frac12\\
\frac12&-\frac12&1
\end{pmatrix}.
\tag{4}
$$

Direct multiplication gives

$$
\boxed{
C^{-1}(-J_0)C=\operatorname{Sym}^2S,\qquad
C^{-1}(-P)C=\operatorname{Sym}^2V.
}
\tag{5}
$$

Since \(-J_0\) and \(-P\) differ from the physical jump and rotation by scalar signs, (5) identifies their **projective** representation. It does not silently change the signs of the original linear jump problem.

The matrices \(S,T\) generate \(SL_2(\mathbb Z)\): applying integer translations and \(S\) to a primitive first column is the Euclidean algorithm, after which a determinant-one matrix is upper triangular and is a translation up to sign. The kernel of the symmetric-square representation on this group is \(\{\pm I\}\). Thus (5) realizes exactly \(PSL_2(\mathbb Z)\), rather than an unspecified infinite reflection group.

The other two jump lifts can be chosen as

$$
S_1=V^2SV^{-2}
=\begin{pmatrix}-1&-2\\1&1\end{pmatrix},
\qquad
S_2=VSV^{-1}
=\begin{pmatrix}-1&-1\\2&1\end{pmatrix}.
\tag{6}
$$

For example \(S_0S_1\), with \(S_0=S\), has trace \(-3\). Its two eigenvalues are \((-3\pm\sqrt5)/2\); taking the symmetric square recovers the collision eigenvalues

$$
1,\qquad \frac{7+3\sqrt5}{2},\qquad
\frac{7-3\sqrt5}{2}.
\tag{7}
$$

The same representation contains a parabolic word:

$$
C^{-1}(J_0P)C
=\operatorname{Sym}^2(SV)
=\operatorname{Sym}^2T
=
\begin{pmatrix}
1&2&1\\0&1&1\\0&0&1
\end{pmatrix}.
\tag{8}
$$

Here \(SV=-T\), which has the same symmetric square as \(T\). The matrix in (8) has one Jordan block of length three. This is compatible with quadratic logarithmic expressions in a rank-three representation; hyperbolic endpoint monodromy and parabolic tail monodromy are different words in the same group.

## Invariant on the complete cut plane

The invariant form is

$$
Q=
\begin{pmatrix}
1&-\frac32&\frac32\\
-\frac32&1&-\frac32\\
\frac32&-\frac32&1
\end{pmatrix},
\qquad
J_j^{\mathsf T}QJ_j=P^{\mathsf T}QP=Q.
\tag{9}
$$

Let

$$
\mathcal F(w)=Y(w)^{\mathsf T}QY(w).
\tag{10}
$$

For a real gap the occupied contour consists of the two exterior real rays. Their rotated images are disjoint away from zero and infinity. Equation (9) removes every jump of \(\mathcal F\). The only remaining finite singularities can occur at the twelve rotated endpoints.

The gap density is inversion symmetric, so \(H(1/w)=-H(w)\). Hence

$$
Y(1/w)=R Y(w),\qquad
R=\begin{pmatrix}-1&0&0\\0&0&1\\0&1&0\end{pmatrix},
\qquad R^{\mathsf T}QR=Q.
\tag{11}
$$

Consequently \(\mathcal F(\zeta w)=\mathcal F(w)\) and \(\mathcal F(1/w)=\mathcal F(w)\). Put \(z=w^6=e^{\pi s}\) and \(A=e^{\pi a}\). The endpoints descend to just \(z=A,A^{-1}\).

The asymptotic density \(v(t)=|t|/\pi^2+B+o(1)\) and the convergent resolvent formula give, as \(s\to+\infty\) from the upper side,

$$
Y(e^{cs})=
-6i\left(\frac{s}{\pi^2}+B\right)
\begin{pmatrix}1\\1\\1\end{pmatrix}
+\frac1{\pi^2}
\begin{pmatrix}-18\\-6\\6\end{pmatrix}
+o(1).
\tag{12}
$$

The errors in (12), obtained from the compact-gap inverse-kernel representation, decay exponentially up to polynomial factors. The quadratic and linear logarithmic terms in (10) cancel. Therefore

$$
\mathcal F(\infty)=-\frac{144}{\pi^4}.
\tag{13}
$$

Inversion gives the same value at zero. Jump invariance extends the bounded limit to the other sectors.

Write the right endpoint coefficient of the gap potential as

$$
W(s)=\mathcal A(a)\sqrt{a-s}
+O((a-s)^{3/2}),
\qquad
\mathcal A(a)=
\frac{2\sqrt2\,M}{\pi a^{3/2}}\mathcal S(a),
\qquad M=-\frac{16}{\pi}.
\tag{14}
$$

The exterior density then starts as

$$
v(a+u)=-\frac{\mathcal A(a)}{4\pi\sqrt u}+O(1).
\tag{15}
$$

Near that endpoint only the first component of \(Y\) is singular. Since the Cauchy part of \(\operatorname{csch}(c(s-t))\) is \(1/[c(s-t)]\),

$$
H(e^{cs})
=\frac{\mathcal A(a)}{4c\sqrt{a-s}}+O(1).
\tag{16}
$$

In particular

$$
\operatorname*{res}_{s=a}\mathcal F(e^{cs})
=-\frac{9\mathcal A(a)^2}{4\pi^2}.
\tag{17}
$$

The potential cross terms cannot introduce a fractional-power singularity into \(\mathcal F\): it has no jump by (9). Its local growth is at most a simple pole, so the isolated singularity is meromorphic. The reflected and rotated endpoints obey the same conclusion.

A rational function of \(z\), bounded at zero and infinity, invariant under \(z\mapsto1/z\), and with at most simple poles at \(A,A^{-1}\), must consequently have the form

$$
\mathcal F(w)
=-\frac{144}{\pi^4}
+K(a)\frac{z}{(z-A)(z-A^{-1})}.
\tag{18}
$$

Matching (17) gives

$$
K(a)=-\frac{9\mathcal A(a)^2}{2\pi}\sinh(\pi a).
\tag{19}
$$

The exact shape identity \(MB'(a)=\mathcal A(a)^2/4\) therefore evaluates the entire invariant:

$$
\boxed{
\mathcal F(e^{cs})
=-\frac{144}{\pi^4}
+\frac{144}{\pi^2}
\frac{\sinh(\pi a)B'(a)}
{\cosh(\pi s)-\cosh(\pi a)}.
}
\tag{20}
$$

This first proves (20) on a regular real-gap branch. It continues as an identity of analytic germs in \(a,s\) where the gap, the occupied contour and all rotated resolvents have the same continued pole prescription. It does not prescribe passage through a matter pole or a Fredholm resonance.

## Discriminant cover

In modular coordinates \(f=C^{-1}Y=(f_0,f_1,f_2)^{\mathsf T}\),

$$
C^{\mathsf T}QC=
\begin{pmatrix}0&0&2\\0&-4&0\\2&0&0\end{pmatrix},
\qquad
\Delta=f_1^2-f_0f_2=-\frac{\mathcal F}{4}.
\tag{21}
$$

Define

$$
\Xi(a)=\cosh(\pi a)+\pi^2\sinh(\pi a)B'(a).
\tag{22}
$$

Equation (20) is equivalently

$$
\boxed{
\Delta(z)=\frac{36}{\pi^4}
\frac{z^2-2\Xi(a)z+1}
{z^2-2\cosh(\pi a)z+1}.
}
\tag{23}
$$

The two roots of \(f_0t^2-2f_1t+f_2\), wherever this expression is used in a finite chart, are

$$
t_\pm=\frac{f_1\pm\sqrt{\Delta}}{f_0}.
\tag{24}
$$

Under (3) they transform by \(t\mapsto(\gamma+\delta t)/(\alpha+\beta t)\). Thus splitting these two roots introduces the square root of the rational function (23). Its algebraic cover has the model

$$
\boxed{
y^2=
\bigl(z^2-2\Xi(a)z+1\bigr)
\bigl(z^2-2\cosh(\pi a)z+1\bigr).
}
\tag{25}
$$

When the four roots are distinct, (25) is a genus-one curve. This assertion follows directly from the degree-two cover of the sphere with four simple branch points. The curve records the discriminant of the binary quadratic form; it is not an algebraic formula for \(Y\), \(H\), or \(t_\pm\).

At a regular soft endpoint, \(\mathcal S(a)=0\), and the shape derivative gives \(B'(a)=0\). Equations (20) and (23) reduce to

$$
\mathcal F=-\frac{144}{\pi^4},
\qquad
\Delta=\frac{36}{\pi^4}.
\tag{26}
$$

The cover (25) degenerates to the square of one quadratic. Conversely, on the regular branch with \(a\ne0\) and \(\sinh(\pi a)\ne0\), a constant invariant implies \(B'(a)=0\), hence the necessary soft-edge condition. No sufficiency for the global occupied contour follows.

The modular representation and the elliptic discriminant identify more structure than the local collision exponents alone. They still do not imply that \(t_\pm\) take values in a particular half-plane, define periods of an elliptic fibration, or have a known theta-function expression. Those analytic and contour properties require proof.

## Upper-kernel reality

The forward invariant gives an obstruction on **every regular imaginary-gap interval** \(a=ih\), \(0<h<1\), including the intervals beyond the first Fredholm pole. The needed reality property follows from an explicit kernel, without selecting an occupied contour by numerical continuation.

Use the Fourier convention \(\widehat f(k)=\int_{\mathbb R}e^{iks}f(s)\,ds\). On the original real-gap solution,

$$
\widehat{\operatorname{PV}\operatorname{csch}(cs)}(k)
=6i\tanh(3k),\qquad
\widehat G(k)=\frac{k\cosh(3k)}{8\pi\sinh^3k}.
$$

Their product is

$$
\frac{3ik}{4\pi}\bigl(4+3\operatorname{csch}^2k\bigr).
$$

The distributional transform
\(\widehat{s\coth(\pi s/2)}=-2\operatorname{csch}^2k\), with its finite-part prescription fixed by the displayed function, therefore yields

$$
H_{\rm PV}(s)=-\frac3\pi W'(s)+(L*W)(s),
\qquad
L(s)=\frac9{8\pi}\frac{d}{ds}
\left[s\coth\frac{\pi s}{2}\right].
\tag{27}
$$

The constant \(B\) has zero convolution with the odd principal-value kernel. The large-\(|s|\) limit of \(L*W\) is \(-18\operatorname{sgn}(s)/\pi^2\), agreeing with (12); no undetermined polynomial is added in (27).

On the exterior real rays, \(W'=0\) and the upper boundary value is \(H_+=H_{\rm PV}-6iv\). Since \(v=G*W+B\), analytic continuation into the upper strip gives

$$
H_+(s)=\int_{-a}^{a}K_+(s-t)W(t)\,dt-6iB,
\qquad
K_+=L-6iG.
\tag{28}
$$

The useful explicit form is

$$
\boxed{
K_+(s)=\frac{3i}{8\pi}(s-3i)\coth\frac{\pi s}{2}
-\frac{3i}{32}(s-2i)(s-4i)
\operatorname{csch}^2\frac{\pi s}{2}.}
\tag{29}
$$

At \(s=2im\), its double-pole coefficient is
\(3i(m-1)(m-2)/(2\pi^2)\), and its simple-pole coefficient is zero. In particular the apparent poles at \(2i\) and \(4i\) are removable, both with value \(3i/(8\pi^2)\). Thus \(K_+\) is holomorphic throughout \(0<\operatorname{Im}s<6\). Equation (28), initially proved from the exterior boundary, is an identity of holomorphic functions in this strip for a real gap.

At the fixed point \(s=2i\), the right side of (28) remains well-defined for every continued straight gap with \(|\operatorname{Im}a|<1\). The Fredholm inverse is meromorphic in \(a\); consequently this expression continues meromorphically through the strip around its isolated Fredholm poles. The scalar identity obtained by setting \(s=0\) in (20),

$$
-H_+(2i)^2
=-\frac{144}{\pi^4}
+\frac{144}{\pi^2}
\frac{\sinh(\pi a)B'(a)}{1-\cosh(\pi a)},
\tag{30}
$$

continues with it. Here its initial real-gap derivation uses \(H(0)=0\) and \(H(4i)=H(2i)\). Meromorphic continuation of the scalar identity avoids any new assumption about the shape of the exterior contour after a resonance.

For \(a=ih\), \(0<h<1\), the Fredholm system is real after the fixed phase normalization:

$$
W(ix)=i\,w(x),\qquad w(x)\in\mathbb R,\qquad B(ih)\in\mathbb R.
$$

The measure \(W(t)\,dt=-w(x)\,dx\) is real on that gap. Equation (29) has purely imaginary values at every imaginary argument in its regular upper strip. Hence (28) proves

$$
H_+(2i)\in i\mathbb R,\qquad -H_+(2i)^2\geq0.
\tag{31}
$$

This requires no sign condition on \(w\).

Writing \(\dot B(h)=dB(ih)/dh\), equations (30) and (31) now imply

$$
\boxed{
\dot B(h)\geq\frac1{\pi^2}\tan\frac{\pi h}{2}.}
\tag{32}
$$

The shape identity \(\dot B(h)=32\mathcal S(ih)^2/(\pi^3h^3)\) gives the quantitative nonvanishing theorem

$$
\boxed{
\mathcal S(ih)^2
\geq\frac{\pi h^3}{32}\tan\frac{\pi h}{2}>0,
\qquad 0<h<1,}
\tag{33}
$$

at every regular point of the even mass-normalized imaginary-gap family. In particular there is **no regular soft endpoint anywhere on this imaginary segment**, rather than only before its first resonance. At a Fredholm pole the normalized solution is not regular; (33) does not turn a singular point into a solution. The [resonance sequence](complex-gap-resonance-sequence.md) analyzes those points separately.

For comparison with the finite-arc moment system, let
\(\widetilde R_m(s)=R_m(e^{\pi s})\). Evenness in (29) gives

$$
H_+(2i)
=\frac{3i}{16\pi}\widetilde R_2'(0)
-\frac{3i}{8\pi}R_1(1)-6iB.
$$

Differentiating the integrated gap equation at its midpoint yields

$$
\widetilde R_2'(0)-8\widetilde R_0'(0)-2R_1(1)=32\pi B.
$$

Thus the two formulations have the exact bridge

$$
\boxed{H_+(2i)=\frac{3i}{2\pi}\widetilde R_0'(0).}
\tag{34}
$$

The derivative is the finite-part midpoint value; its two banks agree because \(W'(0)=0\). Formula (34) is supplementary. The reality proof above uses the regular kernel (29) and does not need to differentiate a singular Cauchy integral.

## Diagnostic and remaining problem

[complex_gap_forward_invariant.py](complex_gap_forward_invariant.py) evaluates \(H(e^{2ic})\) directly from the exterior density and compares \(-H(e^{2ic})^2\) with (20) at \(s=0\). The equality \(\mathcal F(1)=-H(e^{2ic})^2\) uses \(H(1)=0\) and \(H(e^{4ic})=H(e^{2ic})\). The stored [diagnostic](complex_gap_forward_invariant.json) uses real gaps \(a=0.2,0.5,0.8\). Its relative discrepancies are below \(5\times10^{-12}\). This is a floating-point check of normalization, not an enclosure or a saddle certificate.

The same script evaluates (28) from the compact gap alone, using the even part

$$
\frac{K_+(2i-t)+K_+(2i+t)}2
=\frac{3i}{8\pi^2}
\left[
\frac{2x}{\tanh x}-\left(\frac{x}{\sinh x}\right)^2
\right],
\qquad x=\frac{\pi t}{2}.
$$

Its removable value at \(x=0\) is \(3i/(8\pi^2)\). With 64 modes and 320 gap nodes, the upper-kernel invariant discrepancies at the three real gaps and at \(h=0.5,0.9,0.99\) are below \(5.2\times10^{-12}\). A separate [post-resonance diagnostic](complex_gap_forward_invariant_postpole.json) uses \(h=0.99998\), 1024 modes and 3584 nodes. It gives \(\mathcal S\simeq-1096.7467202\), \(H_+(2i)\simeq23.8237991i\), and relative invariant discrepancy \(5.96\times10^{-9}\). At 512 modes the same discrepancy was \(7.72\times10^{-5}\), with visible weighted coefficient tail; the refinement was needed for this endpoint-sensitive quantity. These are exploratory consistency checks only. The nonvanishing theorem (33) does not rely on them.

The remaining global problem can now retain the exact modular jumps and the one-parameter discriminant data simultaneously. A solution must leave the regular straight imaginary-gap segment before the first matter collision: that entire segment is excluded by (33). Complex gap directions or a changed contour topology still require \(B(a)\), a regular soft point with its admissible occupied contour, and a lift to the finite-fugacity integral. None of the present identities controls the original signed four-charge coefficients.
