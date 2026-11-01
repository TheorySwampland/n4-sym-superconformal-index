# Thermal contour and a logarithmic complex-frequency window

The second time derivative of the two-sided current response has an exact, absolutely convergent contour representation in terms of the contact-free Euclidean divided difference. Its contour lies a fixed positive distance from the real retarded-frequency axis. This replaces a total-variation estimate for the real spectral remainder by a uniform remainder estimate on a complex-frequency segment of logarithmic length.

The result is a transfer criterion for a physical-strip asymptotic expansion. Establishing the required estimate for exact SYM remains a dynamical task; the theorem does not continue the correlator through the bounce corridor.

## Exact contour formula

Use the notation of [Euclidean strip transfer](euclidean-strip-transfer.md), with \(\beta=1\), a positive measure

\[
d\mu_h(\nu)=\frac{\nu\rho_h(\nu)}\pi\,d\nu,
\]

and the twice-subtracted Euclidean response \(g_h(s)\). Fix distinct \(s_1,s_2>0\), and put

\[
H_h(Q)=g_h[Q^2,s_1,s_2]
=\int_{[0,\infty)}
\frac{d\mu_h(\nu)}
{(\nu^2+Q^2)(\nu^2+s_1)(\nu^2+s_2)}.
\tag{1}
\]

Assume the finite positive weighted moment needed for this integral. Choose

\[
0<\sigma<2\pi,
\qquad \mathcal L_\sigma=\{Q=\sigma+it:t\in\mathbb R\},
\]

oriented upward. Define \(D_h=C_h''\). Then, throughout \(|\operatorname{Im}z|<1/2\),

\[
\boxed{
D_h(z)=-\frac1{2\pi i}
\int_{\mathcal L_\sigma}
\frac{Q^2(Q^2-s_1)(Q^2-s_2)\cosh(Qz)}{\sin(Q/2)}
H_h(Q)\,dQ.
}
\tag{2}
\]

The integral and all of its time derivatives converge absolutely, locally uniformly on the physical strip. The relation \(\omega=iQ\) places the corresponding retarded frequency on \(\operatorname{Im}\omega=\sigma>0\). Thus the required response values avoid the real-frequency spectral cut.

Before eliminating contacts, the same formula reads

\[
D_h(z)=-\frac1{2\pi i}
\int_{\mathcal L_\sigma}
\frac{Q^2\cosh(Qz)}{\sin(Q/2)}g_h(Q^2)\,dQ.
\tag{3}
\]

Equation (2) is the preferred form because it is independent of the affine contact convention and its bounds follow from a positive measure. Neither formula is a new normalization or subtraction of the target current.

## One spectral atom fixes the sign and factor

First take \(d\mu=m\delta_{\nu_0}\), \(\nu_0>0\), and suppress the constant \(m\). For \(g(Q^2)=1/(\nu_0^2+Q^2)\), set

\[
f(Q)=\frac{Q^2\cosh(Qz)}
{\sin(Q/2)(\nu_0^2+Q^2)}.
\]

The function is odd in \(Q\). The two vertical integrals therefore obey

\[
\int_{\mathcal L_{-\sigma}}f(Q)\,dQ
=-\int_{\mathcal L_\sigma}f(Q)\,dQ,
\]

with both lines oriented upward. Horizontal sides of the connecting rectangle vanish as their imaginary parts tend to infinity, because \(|\operatorname{Im}z|<1/2\). The choice \(\sigma<2\pi\) leaves no nonzero thermal pole \(Q=2\pi k\) between the two lines. At \(Q=0\), the zero of \(Q^2\) removes the thermal pole for this massive atom.

The poles at \(Q=\pm i\nu_0\) have equal residues

\[
\operatorname{Res}_{Q=\pm i\nu_0}f
=\frac{\nu_0\cos(\nu_0z)}{2\sinh(\nu_0/2)}.
\]

The rectangle identity consequently gives half the sum of the two residues on the right-hand line:

\[
\frac1{2\pi i}\int_{\mathcal L_\sigma}f(Q)\,dQ
=\frac{\nu_0\cos(\nu_0z)}{2\sinh(\nu_0/2)}.
\tag{4}
\]

The minus sign in (3) yields exactly the second derivative of the two-sided spectral atom. If \(\nu_0=0\), the integrand becomes \(\cosh(Qz)/\sin(Q/2)\) and has residue two at zero. Its half-residue gives \(D=-1\), the continuous limit of (4) with the minus sign. A zero-frequency atom of the weighted measure is therefore retained correctly.

This proof is applied atom by atom below. It does not shift the full continuum response through its imaginary-axis cut without accounting for the discontinuity.

## Contact cancellation and absolute interchange

For an affine polynomial \(P(Q^2)=A+BQ^2\), the function

\[
\frac{Q^2\cosh(Qz)}{\sin(Q/2)}P(Q^2)
\]

is odd and holomorphic in the closed region between \(\mathcal L_{-\sigma}\) and \(\mathcal L_\sigma\), with a removable zero-frequency thermal pole. Its horizontal edges vanish. Equality of the two vertical integrals, combined with oddness, makes each integral zero. This holds for arbitrary finite, even parameter-dependent, contact coefficients.

Interpolation at \(s_1,s_2\) gives

\[
g_h(Q^2)=P_h(Q^2)+(Q^2-s_1)(Q^2-s_2)H_h(Q),
\tag{5}
\]

with \(P_h\) affine. Thus (2) and (3) agree. For one atom the same cancellation follows from

\[
\frac{(Q^2-s_1)(Q^2-s_2)}
{(\nu^2+Q^2)(\nu^2+s_1)(\nu^2+s_2)}
=\frac1{\nu^2+Q^2}
+\frac{Q^2-\nu^2-s_1-s_2}{(\nu^2+s_1)(\nu^2+s_2)}.
\tag{6}
\]

The second term is precisely an affine polynomial in \(Q^2\).

To justify integrating the atom identity against an unbounded spectral measure, choose any \(a>0\) and write

\[
d\kappa_h(\nu)=
\frac{d\mu_h(\nu)}
{(\nu^2+a)(\nu^2+s_1)(\nu^2+s_2)},
\qquad B_h=\kappa_h([0,\infty))=H_h(\sqrt a).
\tag{7}
\]

For \(Q=\sigma+it\), the denominator obeys

\[
|\nu^2+Q^2|\geq\sigma|Q|,
\qquad \nu\geq0.
\]

Indeed, minimizing over \(\nu^2\geq0\) gives \(|Q|^2\) when \(|t|\leq\sigma\), and \(2\sigma|t|\) otherwise; either quantity is at least \(\sigma|Q|\). It follows that

\[
\begin{aligned}
\left|\frac{\nu^2+a}{\nu^2+Q^2}\right|
&\leq1+\frac{a+|Q|^2}{\sigma|Q|}\\
&\leq1+\frac{|Q|}{\sigma}+\frac a{\sigma^2}.
\end{aligned}
\tag{8}
\]

Thus

\[
\boxed{|H_h(\sigma+it)|\leq
C_{\sigma,a}B_h(1+|t|).}
\tag{9}
\]

For a compact \(K\Subset S\), let \(b=\sup_K|\operatorname{Im}z|\), \(R=\sup_K|\operatorname{Re}z|\), and \(\delta=1/2-b>0\). The thermal factors satisfy

\[
\left|\frac{\cosh(Qz)}{\sin(Q/2)}\right|
\leq C_\sigma e^{\sigma R}e^{-\delta|t|}.
\tag{10}
\]

The polynomial factor outside \(H_h\) in (2) has degree six. Combining (8) and (10) bounds the absolute double integral over \(t\) and \(\kappa_h\) by a constant times

\[
B_h\int_{\mathbb R}(1+|t|)^7e^{-\delta|t|}\,dt<\infty.
\]

Fubini's theorem therefore applies to (6) and the atom calculation. It proves (2) for the full measure. The same argument with an extra \(|Q|^k\) proves the assertions about time derivatives.

## A finite-order transfer criterion

Fix a compact \(K\Subset S\) and \(\delta=1/2-\sup_K|\operatorname{Im}z|\). Suppose the exact positive window obeys

\[
B_h\leq C h^{-M},\qquad M\geq0.
\tag{11}
\]

Let \(0=\alpha_0<\alpha_1<\cdots<\alpha_J\leq p\) be a finite set of expansion exponents. Suppose coefficient functions \(H_j\) on \(\mathcal L_\sigma\) have polynomial bounds

\[
|H_j(\sigma+it)|\leq C_j(1+|t|)^{r_j}.
\tag{12}
\]

Define \(D_j\) by the same contour (2), with \(H_j\) in place of \(H_h\). No positivity is required for the coefficient functions. The contour defines holomorphic functions on \(S\).

Choose

\[
L(h)=A\log(1/h),\qquad A>\frac{M+p}{\delta}.
\tag{13}
\]

Assume that on this one logarithmic segment,

\[
H_h(\sigma+it)
=\sum_{j=0}^J h^{\alpha_j}H_j(\sigma+it)
+\mathcal R_h(t),
\qquad |t|\leq L(h),
\tag{14}
\]

and, for one fixed \(r\),

\[
\sup_{|t|\leq L(h)}
\frac{|\mathcal R_h(t)|}{(1+|t|)^r}=o(h^p).
\tag{15}
\]

Then

\[
\boxed{
D_h(z)=\sum_{j=0}^J h^{\alpha_j}D_j(z)+o_K(h^p).
}
\tag{16}
\]

The same conclusion holds after any fixed number of time derivatives.

To prove it, split the contour at \(|t|=L(h)\). On the finite segment, (15) and the integrability of \((1+|t|)^{6+r}e^{-\delta|t|}\) give \(o(h^p)\). There is no logarithmic loss from the length of this segment. For the exact tail, (9) gives

\[
\left\|D_{h,|t|>L(h)}\right\|_K
\leq C_K h^{-M}L(h)^7e^{-\delta L(h)}
=O\!\left(h^{A\delta-M}\log^7(1/h)\right)
=o(h^p).
\tag{17}
\]

Each coefficient tail is bounded by

\[
O\!\left(h^{\alpha_j+A\delta}
\log^{6+r_j}(1/h)\right)=o(h^p).
\]

Extra time derivatives increase only the logarithmic powers. The strict inequality in (13) absorbs them. A stronger window remainder \(O(h^{p+\eta}(1+|t|)^r)\), \(\eta>0\), gives that same power bound for the finite-segment integral. If a coefficient has positive vertical exponential type, its type must instead be subtracted from \(\delta\); polynomial growth avoids that additional restriction and gives the whole physical strip.

For one chosen derivative order \(k\), the weaker condition

\[
\int_{-L(h)}^{L(h)}(1+|t|)^{6+k}e^{-\delta|t|}
|\mathcal R_h(t)|\,dt=o(h^p)
\]

also suffices. Thus a suitable weighted integral estimate may replace the uniform bound (15).

For a theorem on every compact subset of \(S\), the hypothesis (14)–(15) must hold for every required fixed \(A\). A single prescribed logarithmic window only covers compact sets satisfying the corresponding margin in (13).

## Application and remaining dynamical input

For \(h=\lambda^{-1/2}\), identifying the known first string correction requires the case

\[
H_h=H_0+\frac{\zeta(3)}8h^3H_1+o(h^3)
\]

on the logarithmic complex-frequency window, together with the positive bound (11). If the three-frequency Euclidean data stay bounded, one may take \(M=0\). On a strip compact with margin \(\delta\), any \(A>3/\delta\) then suffices to transfer that coefficient to \(C_h''\). Integration recovers the corresponding statement for \(C_h\) once its integration constants are controlled.

The formal \(H_1\) can be reconstructed from the [exact first-order spectral variation](current-monodromy-variation.md). Its signed spectral density has an exponentially decaying ultraviolet tail, so the atom/Fubini proof applies to it using total variation. The estimate (9), with the absolute spectral measure, also supplies the polynomial coefficient bound (12). Its contour coefficient is therefore the same differentiated Fourier-integrated formal correction already computed in that note. The new hypothesis concerns the remainder of the exact theory on the complex-frequency segment, not a new approximation to the formal coefficient.

This segment has length \(O(\log\lambda)\), much smaller than the power-law scale at which the known inner derivative expansion fails. Thus identification of a finite-order physical-strip coefficient need not control the exact response at arbitrarily large real frequency. Nevertheless, validity at each fixed complex frequency does not by itself prove the uniform estimate on a segment growing with the coupling. Neither the corrected bulk equations nor the given physical-strip existence assumptions establish (14)–(15) for exact SYM.

Compared with the [real-spectral logarithmic criterion](logarithmic-frequency-transfer.md), (15) asks for an analytic-response remainder away from the spectral cut. It does not require small total variation of the real-frequency spectral difference. The exact positive window controls the rest of the contour. This is a more direct candidate input for a resolvent or Euclidean effective-action estimate.

All kernels in (2) lose absolute damping at the physical-strip boundary. The argument therefore supplies no bounce-neighborhood extension. It sharpens the missing finite-order interchange estimate while leaving the all-order continuation problem unchanged.

## Sign calibration

For one unit spectral atom at \(\nu_0=1.7\), with \(\sigma=1.1\), \(s_1=(2\pi)^2\), \(s_2=(4\pi)^2\), and \(z=0.2+0.1i\), direct 50-digit quadrature of (2) gives

\[
-0.85026168142133289953134340851716417
+0.050643784086237222153844459054228554\,i.
\]

It agrees with \(-\nu_0\cos(\nu_0z)/(2\sinh(\nu_0/2))\) to an absolute difference below \(1.4\times10^{-51}\). This targeted check fixes the orientation, factor of two, and sign; the atom proof and absolute interchange establish the formula.
