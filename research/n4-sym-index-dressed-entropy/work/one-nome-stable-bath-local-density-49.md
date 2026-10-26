# Local trace density for the complete stable bath

Date: 2026-10-27. Batch 49, following commit 2c8e695. A stable exponentially decaying higher-mode bath has an actual local Gaussian limit for the first trace, with exponentially small absolute error. The proof combines the macroscopic Gaussian response from batch 46 with a new estimate for every remaining Fourier frequency. It retains all modes and uses the original Haar integral throughout.

In particular the complete bath conditioned at \(P_1=0\) has a nonzero limiting density. Positive inflated baths also give uniform bounds for the weighted trace moments needed in the actual center coarea formula. This does not evaluate the unstable first-mode integral over the whole center cycle. New deductions await separate independent review.

## Statement and uniform family

Write \(P_m=\operatorname{Tr}U^m\), with probability Haar measure on \(U(N)\). Suppose

\[
|f_m|\le C_0r_0^m,\qquad
\operatorname{Re}f_m\le b_0<1,\qquad m\ge2,
\quad 0<r_0<1.
\tag{1}
\]

Define

\[
H_N(U)=\sum_{m\ge2}\frac{f_m}{m}P_mP_{-m},
\qquad
B_\infty=\prod_{m\ge2}(1-f_m)^{-1}.
\tag{2}
\]

The product is nonzero, and the exponent converges uniformly on each finite-rank unitary group. Let \(\nu_N\) be the complex measure on \(\mathbb C\) obtained by pushing \(e^{H_N}d\mu_N\) forward under \(U\mapsto P_1(U)\).

There are constants \(A,c>0\) and \(N_0\), depending only on \(C_0,r_0,b_0\), such that \(\nu_N\) has a bounded continuous density \(g_N\) for \(N\ge N_0\), and

\[
\boxed{
\sup_{z\in\mathbb C}
\left|g_N(z)-\frac{B_\infty}{\pi}e^{-|z|^2}\right|
\le Ae^{-cN}.
}
\tag{3}
\]

No positivity of \(f_m\), of \(e^{H_N}\), or of \(g_N\) is assumed. The constants can be chosen uniformly over any family satisfying the common bounds (1). This includes the physical bath, its real part or positive real part, and sufficiently small exponentially decaying positive inflations.

In particular,

\[
\boxed{
\mathbb E_{\mu_N}\!\left[e^{H_N}\delta^{(2)}(P_1)\right]
=\frac{B_\infty}{\pi}+O(e^{-cN}).
}
\tag{4}
\]

The delta notation in (4) means evaluation of the continuous density furnished by Fourier inversion, not an informal conditioning on an event of probability zero.

## Fourier transform on a macroscopic disk

Common phase rotation of \(U\) preserves the bath. Thus the two-dimensional Fourier transform of \(\nu_N\) is radial and equals

\[
F_N(t)=\mathbb E_{\mu_N}
e^{H_N+it(P_1+P_{-1})/2}
=B_N(-t^2/4),\qquad t\ge0.
\tag{5}
\]

Here \(B_N(s)=\mathbb E[e^{H_N}I_0(2\sqrt{s}|P_1|)]\) is entire.

The proof of the [rotated complete-bath estimate](one-nome-rotated-bath-macroscopic-core-46.md) uses only exponential decay and a strict upper bound on the real parts in (1). It therefore supplies constants \(a_0,A_0,c_0,\kappa_0>0\), uniform over the present family, such that

\[
\boxed{
|F_N(t)-B_\infty e^{-t^2/4}|
\le e^{-t^2/4}
\left(A_0e^{-c_0N}+A_0e^{-\kappa_0N^2}\right),
\quad 0\le t\le a_0N.
}
\tag{6}
\]

For clarity, uniformity does not require a physical numerical certificate for every new bath. In that proof choose a common \(1<R<r_0^{-1/2}\). Its rotated Gaussian coefficients obey

\[
c_m\ge\frac{1-b_0}{1+|f_m|},
\qquad
\sum_{m\ge2}(R^m+R^{-m})
\sqrt{\frac{|f_m|}{m c_m}}<\infty
\tag{7}
\]

with common bounds. The determinant prefactor and the Gaussian-field tail are uniformly bounded by those same sums. Replacing their sum by a common positive upper bound, at least one, also covers a zero bath. The explicit small disk in that proof then gives one common \(a_0>0\). Thus (6) is a specialization of the established argument, rather than a Gaussian approximation asserted for the remaining Fourier interval.

## A trace-class majorant after the angle shift

For \(u\ge0\) deform every eigenangle by

\[
\phi_u(\theta)=\theta-iu\sin\theta.
\tag{8}
\]

Take \(u\le u_*\), where \(u_*>0\) is fixed sufficiently small below. This is a homologous contour inside a common product annulus. The complete bath is holomorphic there: (1) controls its full series when \(r_0e^{2u_*}<1\).

Let \(H_{N,u}\) be the bath evaluated on the shifted eigenvalues. Set

\[
X_k=P_k/\sqrt{k},\qquad k\ge1,\qquad
d_1=0,\quad d_k=\operatorname{Re}f_k\quad(k\ge2).
\tag{9}
\]

There exist fixed constants \(C_1,C_2,C_3\), a positive summable sequence \(w_k=e^{-\alpha k}\), a real scalar \(b(u)\), and a vector \(\tau(u)\in\ell^2\) such that, pointwise on the original unitary group,

\[
\boxed{
\operatorname{Re}H_{N,u}
\le X^*D_uX+2N\operatorname{Re}[\tau(u)^*X]+N^2b(u),
}
\tag{10}
\]

\[
D_u=\operatorname{diag}(d_k+C_1u w_k),\qquad
\|\tau(u)\|\le C_2u^2,\qquad |b(u)|\le C_3u^4.
\tag{11}
\]

The diagonal perturbation in (11) is trace class. Replacing it by a positive scalar times the infinite identity would not give the determinant prefactor used below.

Here is a direct analytic proof of (10)–(11), including the powers of \(u\). On the annulus \(R^{-1}\le|z|\le R\), write

\[
q_{\pm m}(u,z)=
z^{\pm m}\exp\!\left[\pm\frac{mu}{2i}(z-z^{-1})\right]
=\sum_{k\in\mathbb Z}a_{\pm m,k}(u)z^k.
\tag{12}
\]

Choose \(R>1\) and then \(u_*>0\) so that
\(r_0R^2e^{2s_Ru_*}<1\), where \(s_R=(R+R^{-1})/2\).
Choose \(0<\alpha<2\log R\). Cauchy's estimate on the two boundary circles implies weighted coefficient bounds

\[
\begin{aligned}
\sum_{k\ne0}|k|\,|a_{\pm m,k}(u)|^2e^{\alpha|k|}
&\le C_R R^{2m}e^{2ms_Ru},\\
\sum_{k\ne0}|k|\,
|a_{\pm m,k}(u)-a_{\pm m,k}(0)|^2e^{\alpha|k|}
&\le C_R u^2m^2R^{2m}e^{2ms_Ru}.
\end{aligned}
\tag{13}
\]

Since \(m\ge2\), both the zeroth-order coefficient and the first \(u\)-derivative of the constant coefficient vanish. Taylor's formula therefore gives

\[
|a_{\pm m,0}(u)|
\le C_Ru^2m^2R^m e^{ms_Ru}.
\tag{14}
\]

In the normalized traces, the nonconstant part of (12) is a linear form in \(X_k,\overline{X_k}\). Weighted Cauchy–Schwarz and (13) bound it, and its difference from the unshifted form, by a constant times
\((\sum_k w_k|X_k|^2)^{1/2}\).
Expand the product of the two shifted traces in each term \(f_m/m\).
Its quadratic difference is bounded by \(C_1u\sum_k w_k|X_k|^2\) after summing over \(m\).
Its linear part has the form in (10), with coefficient norm \(O(u^2)\) by (14).
Its scalar part is \(O(N^2u^4)\).
All three sums converge uniformly because of the strict inequality preceding (13).

This argument also handles the same-sign quadratic terms introduced by the complex shift. It does not identify them with a Hermitian mode coupling; it bounds their real part by the specified positive trace-class diagonal.

Shrink \(u_*\), if necessary, so that

\[
D_u\le\beta I,\qquad
\beta=\frac{1+\max\{b_0,0\}}2<1,
\qquad 0\le u\le u_*.
\tag{15}
\]

Moreover \(\sup_{u\le u_*}\operatorname{Tr}(D_u)_+<\infty\).
The [actual negative-direction Haar inequality](one-nome-negative-quadratic-rate-47.md) consequently gives a rank-independent \(C_*>0\) such that

\[
\mathbb E_{\mu_N}
e^{X^*D_uX+2N\operatorname{Re}(\eta^*X)}
\le C_*\exp\!\left[\frac{N^2\|\eta\|^2}{1-\beta}\right]
\tag{16}
\]

for every \(\eta\in\ell^2\) occurring here. The exact inverse could give a sharper rate; the displayed scalar bound is sufficient. The determinant factor remains finite because (11), rather than \(\beta I\), is used in that factor.

## Every exterior macroscopic frequency

Under (8) the Fourier factor has modulus

\[
\begin{aligned}
\left|
\exp\!\left[\frac{it}{2}(P_1(\phi_u)+P_{-1}(\phi_u))\right]
\right|
&=\exp\!\left[-t\sum_j\sin\theta_j\sinh(u\sin\theta_j)\right]\\
&\le
\exp\!\left[-\frac{tuN}{2}+\frac{tu}{2}\operatorname{Re}P_2\right].
\end{aligned}
\tag{17}
\]

The [full angle-deformation estimate](centered-haar-linear-fourier-cutoff-48.md) bounds the Vandermonde distortion together with the Jacobian by \(e^{u^2N^2/2}\). Its proof applies without the coarea polynomial as well: each pair costs at most \(e^{u^2}\), and each angle Jacobian at most \(e^{u^2/2}\).

Put \(a=t/N\). The additional linear vector in (16) is

\[
\eta_F=\frac{au}{2\sqrt2}e_2,\qquad
\|\eta_F\|^2=\frac{(au)^2}{8}.
\tag{18}
\]

Equations (10), (16), and (17) imply

\[
|F_N(t)|
\le C_*
\exp\!\left\{
N^2\left[-\frac{au}{2}+\frac{u^2}{2}
+C_4u^4+C_5(au)^2\right]\right\},
\tag{19}
\]

where \(C_4,C_5\) are fixed positive constants. This bound estimates the signed Fourier transform after its actual contour shift.

Fix any \(a_0>0\), and choose \(w>0\) sufficiently small that

\[
\frac{w}{a_0}\le u_*,
\qquad
\frac{w^2}{2a_0^2}+C_4\frac{w^4}{a_0^4}+C_5w^2
\le\frac w4.
\tag{20}
\]

Such a choice exists because the left side is \(O(w^2)\). For every \(t\ge a_0N\), use the frequency-dependent shift

\[
u=\frac{w}{a}=\frac{wN}{t}.
\tag{21}
\]

It stays in the same holomorphic annulus, and (19) gives the uniform estimate

\[
\boxed{
|F_N(t)|\le C_*e^{-wN^2/4},
\qquad t\ge a_0N.
}
\tag{22}
\]

This closes the intermediate Fourier gap left by a fixed-shift estimate that starts only at a sufficiently large multiple of \(N\). It does not assert integrability of the constant bound (22) over an infinite interval.

## Integrable far tail

Use instead one fixed \(0<u_f<u_*\) at sufficiently large frequency. On that fixed annulus the complete bath obeys
\(|e^{H_{N,u_f}}|\le e^{C_fN^2}\).
The two-cluster Haar argument in the [linear cutoff theorem](centered-haar-linear-fourier-cutoff-48.md), without its coarea factor, gives

\[
|F_N(t)|
\le
e^{C_f'N^2}
\left(\frac{\pi^2N}{2u_ft}\right)^{N^2/4},
\qquad t\ge\frac{\pi^2N}{4u_f}.
\tag{23}
\]

For any prescribed \(\eta>0\), choose a sufficiently large fixed \(C_f''\). Integrating (23) proves, for all sufficiently large integers \(N\),

\[
\int_{C_f''N}^{\infty}t|F_N(t)|\,dt
\le e^{-\eta N^2}.
\tag{24}
\]

On the finite interval \(a_0N\le t\le C_f''N\), equation (22) gives a bound \(O(N^2)e^{-wN^2/4}\).
Together with (6) and the elementary Gaussian tail, this yields

\[
\boxed{
\int_0^\infty t
\left|F_N(t)-B_\infty e^{-t^2/4}\right|dt
\le Ae^{-cN}.
}
\tag{25}
\]

Every frequency and every physical bath mode is included. In particular, no extension of the small-disk Gaussian formula was assumed outside its proved domain.

## Fourier inversion and positive domination

For sufficiently large \(N\), (23) makes the two-dimensional Fourier transform integrable. Fourier inversion therefore defines the bounded continuous density

\[
g_N(z)=\frac1{(2\pi)^2}
\int_{\mathbb R^2}e^{-i\xi\cdot z}F_N(|\xi|)\,d^2\xi.
\tag{26}
\]

The inverse transform of \(e^{-|\xi|^2/4}\) is
\(\pi^{-1}e^{-|z|^2}\). Equation (25) proves (3) uniformly in \(z\), hence (4).

There is a useful domination consequence for actual coarea integrals. Let \(b_m\ge0\) be an exponentially decaying bath with \(\sup b_m<1\), and choose positive exponentially decaying \(a_m\) and \(\epsilon>0\) such that \(b_m+\epsilon a_m<1\) with a uniform margin. Put

\[
E_a(U)=\sum_{m\ge2}\frac{a_m}{m}|P_m|^2,\qquad
H_b(U)=\sum_{m\ge2}\frac{b_m}{m}|P_m|^2.
\tag{27}
\]

Applying (4) to the positive inflated bath gives

\[
\sup_{N\ge N_0}
\mathbb E_{\mu_N}
\left[e^{H_b+\epsilon E_a}\delta^{(2)}(P_1)\right]<\infty.
\tag{28}
\]

Since \(E_a^k\le k!\epsilon^{-k}e^{\epsilon E_a}\), one also has

\[
\boxed{
\mathbb E_{\mu_N}
\left[E_a^k e^{H_b}\delta^{(2)}(P_1)\right]
\le C\,k!\epsilon^{-k}.
}
\tag{29}
\]

The same estimate controls \(|P_2|^{2k}\), after using the positive \(m=2\) term of \(E_a\). Thus the coarea factor \(N^2-|P_2|^2\) and analytic transformed-bath remainders can be estimated against an actual positive constrained measure with rank-independent moment bounds.

These inequalities also hold for the centered coarea evaluation: apply the positive bounds first to an approximate identity at \(P_1=0\), then use the established coarea continuity for sufficiently large rank. Equivalently, small complex inflations of the bath satisfy the same uniform Fourier estimates, so differentiation under Fourier inversion gives continuous densities for the moment insertions.

The unstable physical coefficient \(f_1\) has not been added to the bath in this theorem. Its contribution belongs to the center integral. Equations (3)–(29) supply its local constrained input; contributions from other center radii still require their own signed asymptotic or complete suppression estimate.
