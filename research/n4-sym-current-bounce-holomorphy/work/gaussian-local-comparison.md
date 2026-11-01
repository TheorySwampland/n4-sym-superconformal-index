# A Gaussian comparison between integrated and local current norms

For a conserved generalized-free current whose thermal two-point function is a positive superposition of free relativistic mass shells, bounded zero-spatial-momentum data throughout the physical strip do bound the positive local KK norm. The proof includes the tensor structure, transverse momentum integral, and the spatial ball prescription in the question. Thus arbitrarily chosen positive KK weights are not a counterexample to this comparison in that class.

The conclusion is restricted. An interacting thermal current has additional momentum-dependent response functions; its vacuum Källén–Lehmann measure does not determine its thermal two-point function. No corresponding bound for the actual SYM current is proved here. A separate attempted counterexample using a shifted free scalar Noether current fails because its long-range static mode contributes to the spatial ball integral.

## Mass-superposition hypothesis

Set \(\beta=1\). All masses and distances below are in these thermal units, and absorb the chosen current normalization into a positive mass measure \(d\rho(m^2)\) on \([0,\infty)\). Assume that this measure is locally finite and polynomially bounded at infinity. Write \(\rho_0=\rho(\{0\})\).

The model class is specified by the separated Euclidean covariance

\[
G^E_{\mu\nu}(\tau,\mathbf x)
=\int_{[0,\infty)}d\rho(m^2)
\left(m^2\delta_{\mu\nu}-\partial_\mu\partial_\nu\right)
D_m(\tau,\mathbf x),
\tag{1}
\]

where

\[
D_m(\tau,\mathbf x)
=\sum_{n\in\mathbb Z}\int\frac{d^3k}{(2\pi)^3}
\frac{e^{i\omega_n\tau+i\mathbf k\cdot\mathbf x}}
{\omega_n^2+\mathbf k^2+m^2},
\qquad \omega_n=2\pi n.
\tag{2}
\]

For \(m>0\), this is the covariance of a free Proca field multiplied by \(m\); the \(m=0\) endpoint is a derivative of a massless scalar. Positive superposition gives a local Lorentz-covariant conserved generalized-free field in the vacuum, and its Gaussian KMS state gives (1). This is an assumption about the complete thermal covariance, stronger than positivity, current conservation, or the vacuum spectral representation alone.

Conservation holds away from coincidence. The explicitly transverse distribution \((\delta_{\mu\nu}\Delta-\partial_\mu\partial_\nu)D_m\) differs from the displayed integrand by a contact term. Neither a separated spatial KK norm nor the ball integral at \(0<\operatorname{Re}\tau<1\) sees that term. The argument does not use an unrenormalized coincident Euclidean Fourier integral.

## Integrated response and the massless endpoint

Let

\[
C(z)=\lim_{L\to\infty}
\int_{|\mathbf x|<L}d^3x\,
G^E_{11}(\tfrac12+iz,\mathbf x),
\qquad |\operatorname{Im}z|<\tfrac12.
\tag{3}
\]

For every \(m>0\), spatial exponential decay justifies taking the zero-momentum value, giving

\[
C_m(z)=\frac{m\cos(mz)}{2\sinh(m/2)}.
\tag{4}
\]

The endpoint \(m=0\) must be treated using (3), rather than the limit of (4). For radial \(D_0\), Gauss's theorem gives

\[
-\int_{|\mathbf x|<L}d^3x\,\partial_1^2D_0
=-\frac{4\pi}{3}L^2\partial_LD_0(\tau,L).
\tag{5}
\]

The scalar's zero Matsubara term is \(1/(4\pi L)\), while its remaining terms decay exponentially at large \(L\), locally uniformly for \(0<\operatorname{Re}\tau<1\). Equation (5) therefore tends to \(1/3\). The exact result is

\[
\boxed{
C(z)=\frac{\rho_0}{3}
+\int_{(0,\infty)}d\rho(m^2)
\frac{m\cos(mz)}{2\sinh(m/2)}.}
\tag{6}
\]

In particular, an atom at zero contributes \(1/3\) times its weight, although the massive weight in (4) tends to one as \(m\downarrow0\). The limits \(L\to\infty\) and \(m\downarrow0\) do not commute. This is an infrared boundary effect, not a contact ambiguity.

For completeness, the static contribution to the finite-ball integral at \(m>0\) is exactly

\[
1-\frac23(1+mL)e^{-mL}.
\tag{7}
\]

Its limit at fixed \(L\) is \(1/3\). For \(n\neq0\), put \(\kappa_n=\sqrt{m^2+\omega_n^2}\). The finite-ball correction to the infinite-volume Matsubara coefficient is

\[
e^{i\omega_n\tau}
\left(\frac13-\frac{m^2}{\kappa_n^2}\right)
(1+\kappa_nL)e^{-\kappa_nL}.
\tag{8}
\]

Local finiteness of \(\rho\) controls the small-mass part of (7), and polynomial growth controls the exponentially damped large-mass part. Equation (8) is summably bounded for sufficiently large \(L\), uniformly on compact subsets of the physical strip. Dominated convergence, keeping the atom separate, therefore justifies (6) also for a continuous measure accumulating at zero.

At \(z=i(1/2-a)\), \(0<a\leq1/2\), every term in (6) is nonnegative. The massive weight is

\[
w_a(m)=\frac{m\left(e^{-am}+e^{-(1-a)m}\right)}
{2(1-e^{-m})}
\geq\frac14(1+m)e^{-am}.
\tag{9}
\]

Here \(1-e^{-m}\leq\min(m,1)\). The massless weight \(1/3\) also exceeds the right side of (9) at zero. Hence

\[
\boxed{
\int_{[0,\infty)}(1+m)e^{-am}\,d\rho(m^2)
\leq4C\big(i(\tfrac12-a)\big).}
\tag{10}
\]

Positive strip data thus control a Laplace mass moment at every sufficiently small positive damping parameter. Extra polynomial powers can be absorbed by using a strictly stronger damping parameter.

## Exact positive KK norm

Choose \(x_1=s>0\) as the transfer direction, with \(\tau=x_2=x_3=0\). The vector component normal to the reflection plane acquires a minus sign; the three tangential components retain a plus sign. The sum of their four reflected diagonal norms is

\[
\mathcal Q(s)=\int_{[0,\infty)}Q_m(s)\,d\rho(m^2).
\tag{11}
\]

With \(\mathbf k_\perp=(k_2,k_3)\) and \(E=\sqrt{m^2+\omega_n^2+|\mathbf k_\perp|^2}\), the positive mass-shell kernel is

\[
Q_m(s)=\sum_{n\in\mathbb Z}\int\frac{d^2k_\perp}{(2\pi)^2}
e^{-sE}\left(E+\frac{m^2}{2E}\right).
\tag{12}
\]

Indeed, the three tangential numerators sum to \(3m^2+\omega_n^2+|\mathbf k_\perp|^2\), and the reflected normal numerator is \(\omega_n^2+|\mathbf k_\perp|^2\). Dividing their sum by the scalar transfer factor \(2E\) gives (12). This retains all Matsubara sectors and transverse momenta.

The transverse integral is elementary:

\[
\boxed{
Q_m(s)=\frac1{2\pi}\sum_{n\in\mathbb Z}
e^{-s\kappa_n}
\left[
\frac{\kappa_n^2}{s}+\frac{2\kappa_n}{s^2}
+\frac2{s^3}+\frac{m^2}{2s}
\right].}
\tag{13}
\]

This expression is finite at \(m=0\) for each \(s>0\). It has no singular inverse power of \(m\).

Use \((m+|\omega_n|)/\sqrt2\leq\kappa_n\leq m+|\omega_n|\). One obtains

\[
Q_m(s)\leq K_s(1+m^2)e^{-b_sm},
\qquad b_s=\frac{s}{\sqrt2},
\tag{14}
\]

where the following finite choice suffices:

\[
K_s=\frac1{2\pi}\sum_{n\in\mathbb Z}e^{-s|\omega_n|/\sqrt2}
\left[
\frac{3}{2s}+\frac2{s^2}+\frac2{s^3}
+\frac{\omega_n^2}{s}+\frac{2|\omega_n|}{s^2}
\right].
\tag{15}
\]

Choose \(0<a<\min(b_s,1/2)\) and set \(\delta=b_s-a>0\). Since

\[
\frac{1+m^2}{1+m}e^{-\delta m}
\leq(1+m)e^{-\delta m}
\leq1+\frac1{e\delta},
\]

equations (10) and (14) prove

\[
\boxed{
\mathcal Q(s)
\leq4K_s\left(1+\frac1{e(b_s-a)}\right)
C\big(i(\tfrac12-a)\big).}
\tag{16}
\]

For any compact interval \(s\in[s_0,s_1]\subset(0,\infty)\), one fixed \(a<\min(s_0/\sqrt2,1/2)\) makes the constant in (16) uniform. Consequently a family of such normalized covariances with locally uniformly convergent integrated responses on the physical strip has

\[
\sup_N\mathcal Q_N(s)<\infty
\quad\text{locally uniformly for }s>0.
\tag{17}
\]

This proves the local normal-family bound sought in [thermal angular analyticity](thermal-angular.md) for the stated model class. It does not by itself give a uniform \(s^{-6}\) bound as \(s\downarrow0\): the point used in (16) then approaches the edge of the physical strip, where the assumed convergence supplies no uniform control.

## Failed shifted-scalar counterexample

Consider two canonically normalized free massless real scalars \(X,Y\) and their genuine \(U(1)\) Noether current

\[
J_\mu=q(X\partial_\mu Y-Y\partial_\mu X).
\]

A constant shift \(X\mapsto X+v\) is an automorphism commuting with massless time evolution. Applying it to a thermal KMS state therefore gives another KMS state. Averaging its orientation in the \((X,Y)\) plane restores \(U(1)\) invariance. The existence of condensate KMS phases for free charged scalars at the mass/chemical-potential threshold is also discussed in [Brunetti–Fredenhagen–Pinamonti, Section 3.1](https://link.springer.com/article/10.1007/s00023-020-00984-4); the calculation here only uses the elementary massless constant-shift construction.

The added separated current covariance is exactly

\[
\Delta\langle J_\mu(x)J_\nu(0)\rangle
=-q^2v^2\partial_\mu\partial_\nu D_0(x).
\tag{18}
\]

It is a positive massless contribution of the type already treated above. Its local reflected norm grows as \(q^2v^2\), without changing the leading vacuum current coefficient. A tempting argument sets the spatial derivative factor \(k_1^2\) to zero at \(\mathbf k=0\) and declares this contribution absent from the integrated response. That argument is wrong for the ball prescription.

Restoring \(\beta\), the scalar covariance has tail \(D_0(\tau,r)=1/(4\pi\beta r)+O(e^{-2\pi r/\beta}/r)\). Equation (5) gives

\[
\Delta C(z)=\frac{q^2\beta^2v^2}{3C_J},
\tag{19}
\]

independent of \(z\) on the physical strip. Therefore taking \(v^2/C_J\to\infty\) makes the integrated strip response diverge as well. The attempted family is not a counterexample to the desired implication. It also selects a condensate sector rather than the canonical conformal-origin state prescribed in the SYM question.

Time differentiation removes (19), so bounds only on \(C''\), without control of the original integration constants, would miss this mode. The derivative reformulation in [nonstatic current projection](nonstatic-current-projection.md) retains those constants and is not contradicted by this example.

## Scope of the comparison

The proof works because one positive invariant-mass measure determines both the zero-momentum spectral weight and every local transfer weight. Ward conservation controls the tensor polynomial, while positivity permits comparison of the two integrals over that same measure. Neither property alone supplies that common representation in an interacting thermal state.

Even for a scalar, the general thermal representation contains spatially dependent damping factors rather than a single vacuum mass measure. This distinction is explicit in [Bros–Buchholz, equations (7)–(8)](https://arxiv.org/html/hep-th/9511022). A thermal vector has additional tensor response functions. Extending (16) to SYM therefore requires control of the momentum dependence of those functions, not just the causal support inequality \(E\geq|\omega_n|\).

Arbitrary mass measures also need not preserve an exact dimension-three conformal vacuum two-point function. In this convention \(d\rho(m^2)=c\,d(m^2)\) gives \(G^{\mathrm{vac}}_{\mu\nu}=12c\,I_{\mu\nu}(x)/(\pi^2|x|^6)\); fixing that covariance exactly fixes the measure. The freedom considered above is useful for testing what positivity and relativistic mass-shell structure imply, not for generating a new family of thermal SYM correlators.

The result narrows the remaining task: a genuine failure of integrated-to-local control must exploit interacting thermal momentum dependence or another structure absent from this common positive mass representation. The present work supplies neither such a counterexample nor a proof that the interacting SYM response satisfies the comparison.

[The spatial screening decomposition](spatial-screening-tensor.md) makes that distinction explicit. Spatial rotations give separate positive spin-one and scalar measures at each Matsubara frequency; the scalar sector is absent from the canonical zero-momentum spatial-current spectral part but contributes to the local norm. Physical-time positivity and four-dimensional contact locality constrain these measures across frequencies, so freely assigning them does not construct a thermal counterexample.
