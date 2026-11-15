# KK scalar core first variation

## Result and scope

The inherited zero-momentum scalar connection has a finite, nonzero first variation for the supplied first-order core normal form:

\[
\boxed{
\left.\frac{d\mathfrak R_0^{\rm tr}}{d\Gamma}\right|_{\Gamma=0,\kappa=0}
=\frac{5905\pi^2}{3456}
=16.8634299735048\ldots,
\qquad \mathfrak R_0^{\rm tr}(0,0)=-2.
}
\tag{1}
\]

The superscript denotes the connection defined by the displayed truncated scalar ODE, with its canonical solutions normalized at infinity and its contour held in the inherited homotopy class. Equation (1) also gives its formal linear coefficient. Its phase is real for real positive $\Gamma=\gamma\omega^4$ in the conventions below.

This is not a solution of the corrected core at finite $\Gamma$, a sign theorem for the full thermal amplitude, or a finite-rank estimate. The first-order effective equation is nonuniform at its origin. No boundary condition at that origin is imposed in computing (1).

## Supplied normal form and contour

The [radial normal-form calculation](kk-radial-normal-form.md) gives, with $q=y^2$ and $\kappa=k\omega^{-1/3}$,

\[
\chi''+
\left[\frac14\left(q+\frac{\kappa^2}{q}+\frac1{q^2}\right)
+\Gamma\,\delta Q(q,\kappa)\right]\chi=0,
\tag{2}
\]

\[
\delta Q(q,\kappa)
=-\frac{237}{2q^5}
-\frac{12\kappa^4}{q^6}
-\frac{2221\kappa^2}{4q^7}
-\frac{144153}{16q^8}.
\tag{3}
\]

The present calculation uses only the $\kappa=0$ part of this supplied operator. Its algebraic derivation is separate and is recorded in the linked note and script.

The [reference normalization and ray mapping](recent-continuation-reference.md) fixes the inherited multiplier to $j=0$. Write

\[
x=q^{3/2}/3,
\qquad H_1=H_0^{(1)}(x),\qquad H_2=H_0^{(2)}(x).
\]

The canonical zero-momentum solutions on the positive ray are

\[
\psi_0^\pm
=\sqrt{\frac\pi3}\,e^{\pm i\pi/4}\sqrt q\,H_{1,2},
\qquad
\psi_1^+=\psi_0^++2i\psi_0^-.
\tag{4}
\]

The variation contour $\mathscr C_q$ goes from infinity on $\Gamma_0$ to infinity on $\Gamma_1$, clockwise through $-2\pi/3<\arg q<0$, with a finite detour around $q=0$. It is the oriented Wronskian contour of the first-variation formula, even though physical transport is expressed in the reverse direction between the two bases. The $x$ lift runs from positive infinity to negative infinity below the origin, with continuously tracked argument $0\to-\pi$.

Using the normalization of Jia–Rangamani equation (14.30), recorded in the reference note,

\[
\delta\mathfrak R_0
=-\frac12\int_{\mathscr C_q}\delta Q\,\psi_0^+\psi_1^+\,dq,
\qquad
\psi_0^+\psi_1^+=\frac{i\pi}{3}qH_1(H_1+2H_2).
\tag{5}
\]

For the decaying powers in (3), the infinity ends converge without a subtraction. At a fixed nonzero detour radius the integral is ordinary and holomorphic in the exponent of a monomial perturbation. Splitting it into separately divergent integrals ending at zero is unnecessary.

## Hankel contour moment

Define on the lifted contour

\[
I(s)=\int_{\mathscr C_x}
x^{s-1}H_1(x)[H_1(x)+2H_2(x)]\,dx.
\tag{6}
\]

For a fixed detour this is holomorphic throughout $\operatorname{Re}s<1$: the two infinity tails have size $O(|x|^{\operatorname{Re}s-2})$, while the remaining contour is compact and avoids zero. Homotopic finite detours give the same integral.

Initially take $0<\operatorname{Re}s<1$, so the small detour may be shrunk. Let

\[
M(s)=\int_0^\infty t^{s-1}J_0(t)^2\,dt
=\frac{2^{s-1}\Gamma(1-s)\Gamma(s/2)}{\Gamma(1-s/2)^3},
\qquad c_s=\cot(\pi s/2).
\tag{7}
\]

The product integral is the specialization of the [Weber–Schafheitlin formula, DLMF 10.22.57](https://dlmf.nist.gov/10.22.E57). Taking the order limit in $Y_\nu=(\cos\pi\nu\,J_\nu-J_{-\nu})/\sin\pi\nu$ gives

\[
\int_0^\infty t^{s-1}J_0Y_0\,dt=-c_sM(s),
\qquad
\int_0^\infty t^{s-1}Y_0^2\,dt=(1+2c_s^2)M(s).
\tag{8}
\]

For example, the first identity follows by differentiating the equal-order product integral and using $\psi(s/2)-\psi(1-s/2)=-\pi\cot(\pi s/2)$. The second follows from its second order limit and the trigamma reflection identity.

On the lower continuation,

\[
H_1(e^{-i\pi}t)=2H_1(t)+H_2(t),
\qquad H_2(e^{-i\pi}t)=-H_1(t).
\tag{9}
\]

The two rays in (6) therefore combine to

\[
\begin{aligned}
I(s)
={}&M(s)\left[(e^{-i\pi s}-1)(4+2c_s^2)
+2ic_s(e^{-i\pi s}+1)\right]\\
={}&-8ie^{-i\pi s/2}\sin(\pi s/2)M(s).
\end{aligned}
\tag{10}
\]

The gamma reflection formula yields the closed answer

\[
\boxed{
I(s)=-i\,2^{s+2}\pi e^{-i\pi s/2}
\frac{\Gamma(1-s)}{\Gamma(1-s/2)^4},
\qquad \operatorname{Re}s<1.
}
\tag{11}
\]

The extension to negative $s$ follows from holomorphy of the fixed-detour integral, not from assigning independent finite parts to the two divergent radial pieces. In particular,

\[
I(-2)=2\pi i,
\qquad I(-4)=-\frac{3\pi i}{8}.
\tag{12}
\]

## Application to the supplied correction

For a monomial $a_mq^{-m}$ in $\delta Q$, the change of variable $x=q^{3/2}/3$ gives

\[
q^{1-m}dq=\frac23\,3^s x^{s-1}dx,
\qquad s=\frac{4-2m}{3}.
\]

Its contribution to (5) is consequently

\[
\delta\mathfrak R_0[a_mq^{-m}]
=-\frac{ia_m\pi}{9}\,3^sI(s).
\tag{13}
\]

The two required cases are

\[
\delta\mathfrak R_0[a_5q^{-5}]
=\frac{2a_5\pi^2}{81},
\qquad
\delta\mathfrak R_0[a_8q^{-8}]
=-\frac{a_8\pi^2}{1944}.
\tag{14}
\]

Substituting $a_5=-237/2$ and $a_8=-144153/16$ gives

\[
-\frac{79\pi^2}{27}
+\frac{5339\pi^2}{1152}
=\frac{5905\pi^2}{3456},
\]

proving (1). Exact rational simplification and the displayed decimal were evaluated with Python's `Fraction` and `math.pi` through `uv run --no-project python`.

There is also a useful normalization check internal to the same formula. Setting $m=1$, $a_1=1/4$ in (13) reproduces the coefficient of $\kappa^2$ in the canonical $\mathfrak R_0(\kappa)$ recorded in the reference note, including its $e^{-i\pi/3}$ phase. Thus the orientation and Hankel phases used here agree with the inherited core convention.

## Coordinate contribution and singular perturbation

The supplied correction contains an infinitesimal coordinate contribution. With

\[
Q_0=\frac14(q+q^{-2}),
\qquad v(q)=\frac{158}{3}q^{-5},
\]

the projective variation is

\[
vQ_0'+2v'Q_0+\frac12v'''
=-\frac{237}{2q^5}-\frac{5688}{q^8}.
\tag{15}
\]

Its two moments in (14) cancel exactly. This is consistent with $v$ and the associated Liouville rescaling vanishing at the two infinity ends, preserving the canonical connection normalization. The remaining perturbation is $-53145/(16q^8)$, which gives $53145\pi^2/31104=5905\pi^2/3456$ directly. The nonzero answer is therefore not solely a coordinate artifact of the supplied normal form.

For the truncated family, the canonical infinity solutions depend analytically on $\Gamma$ near zero on any fixed exterior sector. Ordinary parameter dependence then continues them along the fixed nonzero detour. Their Wronskian has the derivative computed above even though the singularity at $q=0$ changes type when $\Gamma\ne0$. No shrinking-detour limit at fixed $\Gamma$ is used.

The actual effective expansion only controls the correction where $|\Gamma|/|q|^6\ll1$. A fixed detour obeys that condition as $\Gamma\to0$, which is enough to define this formal first-order datum. Evaluating a finite-$\Gamma$ core reflection factor, or extrapolating the positive derivative to a damping law, would require the missing controlled interior problem and the complete boundary transport. Those conclusions are not asserted here.
