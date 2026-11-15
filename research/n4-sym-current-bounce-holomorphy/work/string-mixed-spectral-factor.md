# Mixed-spin spectral determinant

The canonical superghost determinant has a two-sided exponential valence bound for mixed NS/R punctures as well as for the all-NS sector. Periodic Ramond cusp modes require two corrections to the all-NS calculation: a digamma term in the finite-part spin heat trace, and a local trace defect in the Maass ladder. Both corrections can be evaluated explicitly. The scattering determinant is retained in the spectral trace and accounted for by the geometric trace identity; it is not discarded as a normalization constant.

This note concerns the canonical nonzero spectral factor specified in [the critical normalization comparison](string-critical-normalization.md). It does not remove the Ramond zero-mode determinant line, fix an external picture map, or identify the resulting canonical density with the complete nonlinear string vertex.

## Convention

Let \(X\) be a complete punctured hyperbolic surface in the fixed-length elementary region of [the spectral-factor note](string-spectral-factor.md). Write

\[
n=n_{\rm NS}+n_R,
\qquad V=\operatorname{Area}(X)=2\pi(n-2),
\tag{1}
\]

with even \(n_R\). In each cusp use the canonical coordinate \(q=e^{2\pi i z}\), \(z=x+iy\), \(x\sim x+1\), and truncate at \(y=Y\). The canonical renormalized trace is the constant term as \(Y\to\infty\). This fixes the cutoff scale; replacing it by an arbitrary moduli-dependent height is not allowed.

Use the Teo scalar-Laplacian scale

\[
\Delta_k=-4y^{2-2k}\partial_z(y^{2k}\partial_{\bar z}),
\qquad
A=D^-D^+=\mathscr D_{1/2}-\tfrac14,
\tag{2}
\]

where \(A\) is one chirality of the spin Dirac square. The spin class function \(\varepsilon\) is \(-1\) on an NS primitive parabolic element and \(+1\) on an R primitive parabolic element. Its hyperbolic values have modulus one. Use the same primitive conjugacy-class convention as [Stan's spin trace formula](https://arxiv.org/html/2212.11793#S4), including the two orientations when they are distinct conjugacy classes.

The differential identity from the preceding note remains valid on the complete closed domains:

\[
K_{1/2}^\dagger K_{1/2}=A+1,
\qquad
K_{1/2}K_{1/2}^\dagger=U_{3/2}\Delta_{3/2}U_{3/2}^{-1}.
\tag{3}
\]

It is not sufficient to equate the two renormalized heat traces from their nonzero spectral equivalence. Their local cutoff traces differ at periodic cusps, as computed below.

## Periodic parabolic contribution

The local spin kernel and its orbital integral are available before the all-NS trace-class specialization. Use Stan's notation

\[
a(u)=\frac{\phi(u)}{\sqrt{u+4}},
\qquad
v(t)=2\cosh(t/2)\int_{\mathbb R}
a(x^2+4\sinh^2(t/2))\,dx,
\]

\[
v(t)=\frac1{2\pi}\int_{\mathbb R}h(r)e^{irt}\,dr.
\tag{4}
\]

The paired positive and negative parabolic powers have full orbital integral \(\varepsilon^m v(0)/m\); see [Stan, Lemma 21](https://arxiv.org/html/2212.11793#S4.SS3). To obtain the periodic case, retain the cusp cutoff rather than summing this divergent full integral.

Define \(b(x)=4a(x^2)\) for \(x\geq0\). Then \(\int_0^\infty b(x)dx=v(0)\), and truncation at \(y=Y\) gives for one periodic cusp

\[
P_Y(h)=\sum_{m\geq1}\frac1m
\int_{m/Y}^{\infty}b(x)\,dx
=\int_0^\infty b(x)H_{\lfloor Yx\rfloor}\,dx.
\tag{5}
\]

For a compactly supported radial kernel, unfolding the truncated fundamental domain has no other surviving cusp term. The additional excised horoballs in the parabolic cylinder have height \(O_X(Y^{-1})\), whereas a nonzero parabolic image in the kernel support requires \(y\) bounded below. Their contribution vanishes for sufficiently large \(Y\). The hyperbolic orbital integrals converge to their full values. Heat kernels follow by rapidly decaying approximation; the small-\(x\) logarithm in (6) below is integrable and the large-\(x\) spin heat kernel decays faster than every power.

Using \(H_{\lfloor Yx\rfloor}=\log Y+\log x+\gamma_E+o(1)\) gives

\[
P_Y(h)=v(0)\log Y+P_R(h)+o(1),
\qquad
P_R(h)=\gamma_Ev(0)+\int_0^\infty b(x)\log x\,dx.
\tag{6}
\]

This is a local finite-part calculation in the prescribed cusp coordinate. For an NS cusp the alternating partial harmonic sum tends to \(-\log2\), giving \(P_{\rm NS}(h)=-\log2\,v(0)\), as in the earlier theorem.

The periodic functional has an explicit Fourier multiplier. If \(h\) is even, Abel inversion of (4), followed by a beta integral, gives for \(v(t)=\cos(rt)\)

\[
\int_0^\infty b(x)x^s\,dx
=\frac{s\Gamma(s)}{\pi}
B\left(\frac{s+1}{2},\frac12\right)
\operatorname{Re}
\frac{\Gamma((1-s)/2+ir)}{\Gamma((1+s)/2+ir)}.
\tag{7}
\]

The displayed real-part formula is initially evaluated for real \(s\) in a common convergence interval. Its holomorphic continuation replaces the real part by half the sum of the displayed gamma ratio at \(r\) and at \(-r\); for real \(s\), these are conjugates. This continuation is regular near \(s=0\), where its value is one. Its derivative is

\[
-\gamma_E-\log2-\operatorname{Re}\psi(\tfrac12+ir).
\]

Linearity in the Fourier transform consequently yields

\[
\boxed{
P_R(h)=-\log2\,v(0)
-\frac1{2\pi}\int_{\mathbb R}h(r)
\operatorname{Re}\psi(\tfrac12+ir)\,dr.
}
\tag{8}
\]

The digamma argument \(1/2+ir\) is fixed by the spin kernel. It is not obtained by copying the scalar parabolic formula or by substituting half-integral weight into the integer determinant theorem.

## Geometric and spectral heat trace

For \(h_t(r)=e^{-tr^2}\), let

\[
\mathcal H_\varepsilon(t)=
\sum_{[\gamma]}\sum_{m\geq1}
\frac{\ell_\gamma\varepsilon(\gamma)^m
e^{-(m\ell_\gamma)^2/(4t)}}
{2\sinh(m\ell_\gamma/2)\sqrt{4\pi t}}.
\tag{9}
\]

The identity orbital term is unchanged. Equations (5)–(8) therefore give the canonical mixed-spin trace

\[
\boxed{
\begin{aligned}
{}^R\!\operatorname{Tr}e^{-tA}
={}&\frac{V}{4\pi}\int_{\mathbb R}
r\coth(\pi r)e^{-tr^2}\,dr+\mathcal H_\varepsilon(t)\\
&-\frac{n\log2}{\sqrt{4\pi t}}
-\frac{n_R}{2\pi}\int_{\mathbb R}
e^{-tr^2}\operatorname{Re}\psi(\tfrac12+ir)\,dr.
\end{aligned}}
\tag{10}
\]

The removed divergence is \(n_R\log Y/\sqrt{4\pi t}\). There is no divergence at the antiperiodic cusps.

For clarity, this canonical trace has not replaced the continuous spectrum by the discrete eigenvalues. Let \(\Phi(s)\) be the scattering matrix on the \(n_R\) periodic cusp channels, using constant terms \(y^sI+y^{1-s}\Phi(s)\), and put \(\varphi(s)=\det\Phi(s)\). The Maaß–Selberg relation gives the same trace in spectral form,

\[
\begin{aligned}
{}^R\!\operatorname{Tr}h(\sqrt A)
={}&\sum_jh(r_j)
-\frac1{4\pi}\int_{\mathbb R}
h(r)\frac{\varphi'}{\varphi}(\tfrac12+ir)\,dr\\
&+\frac14h(0)\operatorname{tr}\Phi(\tfrac12),
\end{aligned}
\tag{11}
\]

with discrete and residual eigenvalues included in the sum, and the usual limiting interpretation at threshold. The final term comes from integrating the oscillating cross terms of the two cusp powers before taking \(Y\to\infty\). Unitarity and the functional equation make \(\Phi(1/2)\) a Hermitian involution, so its trace has absolute value at most \(n_R\). No estimate of \(\varphi(s)\) away from the unitary axis is assumed. The moduli-dependent logarithmic derivative in (11) is retained in the equality (10), where it is combined with the discrete spectrum.

For the unit shift \(A+1\), the threshold term in (11) is a multiple of \(e^{-t}\). Its Mellin zeta function is constant in the zeta variable, so it contributes zero to the log determinant. It still contributes to \(\zeta(0)\) and must not be suppressed when changing operator scale.

## Digamma determinant factor

Set \(\Psi(r)=\operatorname{Re}\psi(1/2+ir)\), and use a positive mass \(a>0\) temporarily. The extra periodic-cusp zeta function is

\[
\zeta_{\psi}(s,a)
=-\frac1{2\pi}\int_{\mathbb R}
(r^2+a^2)^{-s}\Psi(r)\,dr.
\tag{12}
\]

The integral converges for \(\operatorname{Re}s>1/2\). Subtracting its large-\(|r|\) expansion provides the continuation through \(s=0\), where it is regular. Differentiating its log determinant with respect to \(a\) is absolutely convergent:

\[
\frac{d}{da}\bigl[-\zeta_\psi'(0,a)\bigr]
=-\frac a\pi\int_{\mathbb R}
\frac{\Psi(r)}{r^2+a^2}\,dr
=-\psi(a+\tfrac12).
\tag{13}
\]

The last equality is the Poisson formula for the real part of the analytic function \(\psi(1/2+z)\) in the right half-plane; its logarithmic growth is compatible with the integrable Poisson kernel.

The integration constant is fixed by the same zeta prescription. The difference \(\Psi(r)-\log|r|\) is integrable, has integral zero, and is \(O(r^{-2})\) at infinity. Its zero integral follows by integrating \(\psi\) to \(\log\Gamma\) on the vertical line and applying Stirling's formula. The log-kernel contribution has log determinant \(-a\log a+a\). Thus the difference tends to zero as \(a\to\infty\), and Stirling's formula fixes

\[
\boxed{
\exp[-\zeta_\psi'(0,a)]
=\frac{\sqrt{2\pi}}{\Gamma(a+1/2)}.
}
\tag{14}
\]

At the required unit shift this factor is \(2^{3/2}\). Let \(I\) denote the universal integral in [the all-NS calculation](string-spectral-factor.md#mellin-calculation-and-spectral-ratio),

\[
I=\int_{\mathbb R}[r\coth(\pi r)-|r|]\log(1+r^2)\,dr.
\]

The identity and hyperbolic Mellin calculations are unchanged. Combining them with (10) and (14) yields

\[
\boxed{
\det{}_R(A+1)
=\exp\left[\frac{V}{4\pi}(1+I)\right]
2^{-n_{\rm NS}+n_R/2}\,Z_\varepsilon(3/2).
}
\tag{15}
\]

An auxiliary 40-digit calculation checked the Poisson integral in (13) at \(a=0.7,1,2\), with errors below \(2\times10^{-40}\); the exact proof and normalization are (12)–(14).

## Local ladder defect

Write \(B=K_{1/2}\), \(H_0=B^\dagger B=A+1\), and \(H_1=BB^\dagger\), identified with \(\Delta_{3/2}\). Because \(H_0\geq1\), polar decomposition gives

\[
e^{-tH_1}-\Pi_{\ker H_1}
=B H_0^{-1}e^{-tH_0}B^\dagger.
\tag{16}
\]

For a cutoff \(\chi_S\) which is one below logarithmic cusp height \(s=S\), cyclicity at finite cutoff therefore gives

\[
\operatorname{Tr}\chi_S
\bigl(e^{-tH_1}-\Pi_{\ker H_1}-e^{-tH_0}\bigr)
=\operatorname{Tr}\bigl([\chi_S,B]
H_0^{-1}e^{-tH_0}B^\dagger\bigr).
\tag{17}
\]

In a periodic cusp, restrict to the zero angular mode and use \(s=\log y\). Conjugation from \(L^2(e^{-s}ds)\) to \(L^2(ds)\) gives

\[
B=\partial_s+1,
\qquad B^\dagger=-\partial_s+1,
\qquad H_0=-\partial_s^2+1.
\tag{18}
\]

Nonzero angular modes vanish in the boundary limit. The zero channel contributes

\[
-\int\chi_S'(s)ds\,
\frac1{2\pi}\int_{\mathbb R}
\frac{e^{-t(\xi^2+1)}(1-i\xi)}{\xi^2+1}\,d\xi
=\frac12\operatorname{erfc}\sqrt t.
\tag{19}
\]

The sign is positive because \(-\int\chi_S'=1\). The model-kernel limit is local: writing \(H_0^{-1}e^{-tH_0}=\int_t^\infty e^{-uH_0}du\), the mass gap controls the large-\(u\) tail, while propagation from the compact interior to height \(S\) disappears in the remaining bounded time range. This is the explicit periodic-channel version of the boundary trace-defect mechanism in [Albin–Rochon, equations (7.45)–(7.46)](https://arxiv.org/html/0801.2127#S7.SS3). NS cusps have no zero angular channel.

Consequently,

\[
\boxed{
{}^R\!\operatorname{Tr}'e^{-t\Delta_{3/2}}
-{}^R\!\operatorname{Tr}e^{-t(A+1)}
=\frac{n_R}{2}\operatorname{erfc}\sqrt t.
}
\tag{20}
\]

Its Mellin zeta function and derivative are

\[
\delta\zeta(s)
=\frac{n_R\Gamma(s+1/2)}{2\sqrt\pi\,\Gamma(s+1)},
\qquad \delta\zeta'(0)=-n_R\log2.
\tag{21}
\]

Thus the specified dual superghost determinant is

\[
\boxed{D_\gamma=\det{}_R'\Delta_{3/2}
=2^{n_R}\det{}_R(A+1).}
\tag{22}
\]

The zero projection in (16) is essential. Its dimension on the sphere is \(r_\beta=n_{\rm NS}+n_R/2-2\), and \(r_\beta+n_R/2=n-2\) agrees with the local index contribution. No Dirac zero eigenvalue is removed from \(A+1\).

## Mixed-spin bound

Combining (15) and (22) gives the precise result in the canonical cusp and scalar operator scale:

\[
\boxed{
D_\gamma(X,\varepsilon)
=\exp\left[\frac{V}{4\pi}(1+I)\right]
2^{-n_{\rm NS}+3n_R/2}\,Z_\varepsilon(3/2).
}
\tag{23}
\]

The geometric prefactor has logarithm \(O(n)\). The already proved uniform twisted-product bound applies at \(s=3/2\) for every permitted spin assignment. Hence

\[
\boxed{
e^{-C_Ln}\leq D_\gamma(X,\varepsilon)\leq e^{C_Ln},
\qquad
e^{-C_Ln}\leq D_\gamma/D_c\leq e^{C_Ln}.
}
\tag{24}
\]

The small-time constant also fixes the scale dependence:

\[
\zeta_\gamma(0)=-\frac{5V}{24\pi}+\frac{n_R}{2}.
\tag{25}
\]

The periodic digamma term itself has zero constant coefficient: \(\int_{\mathbb R}[\Psi(r)-\log|r|]dr=0\). A fixed rescaling of the Laplacian therefore still costs only \(e^{O(n)}\).

This completes the mixed NS/R nonzero spectral factor in the precise heat prescription. The canonical linear-density bound of the preceding note can consequently use the same spectral ratio for mixed punctures, while retaining its existing positive-input oscillator and restricted-zero-mode scope. The separate \(H^1(V)\) determinant line, external Ramond polarization, nonlinear odd slice, and sewing terms remain subject to their own estimates. No new conclusion about the exact finite-coupling current continuation is asserted.
