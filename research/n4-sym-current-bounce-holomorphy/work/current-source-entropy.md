# Entropy control of a connected current source

An entropy estimate can balance an \(O(N^2)\) thermal-to-vacuum relative entropy against the \(O(N^{-2})\) vacuum variance of a current commutator. The missing ingredient is a vacuum exponential-moment estimate on a source interval of order \(N^2\), rather than an order-one positive domination of the thermal state by the vacuum.

There is an exact simplification for the actual current: every cumulant of a commutator is an alternating sum of fully connected current correlators. No products of lower connected functions remain. This proves the required rank power at each fixed order. A separate continuum free-current calculation supplies the stronger exponential window at all orders. The interacting uniform factorial estimate, the local entropy bound, and a representation of the transported winding source remain additional inputs.

## Local source and notation

Let \(d=N^2-1\), and let \(A_N=j_1(f)\), \(B_N=j_1(g)\) be Hermitian smearings of the specified vacuum-normalized current, with fixed real \(f,g\in C_c^\infty\). Their supports lie in the causal development of one fixed spatial ball \(B\). Define

\[
X_N=-i[A_N,B_N],\qquad
Y_N=X_N-\omega_0(X_N)\mathbf1.
\tag{1}
\]

One can initially use the common local ultraviolet regulator. The entropy inequalities below require a self-adjoint realization of the source and uniform control as that regulator is removed. The free theorem supplies such a realization; it is not assumed automatically for every interacting composite.

Use \(G_n^c\) for truncated vacuum Wightman functions, defined by the ordinary set-partition expansion with the order of fields inside each block inherited from the original word. For the single self-adjoint variable \(X_N\), use its ordinary scalar cumulants \(\kappa_m(X_N)\).

## Exact connected-cumulant identity

For \(\varepsilon=(\varepsilon_1,\ldots,\varepsilon_m)\in\{0,1\}^m\), let \(W_\varepsilon\) be the ordered \(2m\)-current word obtained by taking pair \(A_NB_N\) when \(\varepsilon_i=0\) and \(B_NA_N\) when \(\varepsilon_i=1\). Then

\[
\boxed{
\kappa_m(X_N)
=(-i)^m\sum_{\varepsilon\in\{0,1\}^m}
(-1)^{|\varepsilon|}G_{2m}^c(W_\varepsilon).}
\tag{2}
\]

For \(m\geq2\), centering leaves the same expression for \(\kappa_m(Y_N)\).

To prove (2), expand a moment \(\omega_0(X_N^m)\) into current words and then into partitions of their \(2m\) positions. If a partition puts the two adjacent members of one commutator pair into different connected components, swapping that pair does not change the relative order within either component. The two terms therefore cancel. A surviving partition keeps every pair intact and is thus a partition of the \(m\) commutator blocks. On each component it gives precisely an alternating sum of one connected current function. The moment-cumulant inversion on those \(m\) blocks removes every partition except the fully connected one, proving (2).

At \(m=2\), this is the variance cancellation already used in [current winding average](current-winding-average.md). Equation (2) extends it to all orders without Gaussianity or thermal factorization. It applies to the interacting current whenever the smeared moments exist.

For normalized single traces, the standard vacuum genus expansion gives

\[
G^c_{2m}=O_m(N^{2-2m}),
\]

and hence

\[
\boxed{\kappa_m(Y_N)=O_m(d^{1-m})\qquad(m\geq2).}
\tag{3}
\]

The constants in (3) can depend on the order, the fixed coupling, and the smearings. The conclusion is not an exponential-moment bound: genus counting at every fixed order does not control the constants simultaneously in \(m\), nor fluctuations that are invisible to such fixed-order limits.

## Sufficient all-order bound

A useful quantitative target is

\[
\boxed{
|\kappa_m(Y_N)|
\leq m!\,V K^{m-2}d^{1-m},
\qquad m\geq2,}
\tag{4}
\]

with \(V,K\) independent of rank and regulator. They may depend on fixed finite coupling and the source. The alternating connected sum in (2), rather than an arbitrary thermal OPE coefficient list, is the exact current quantity to which this bound applies.

Equation (4) implies

\[
\boxed{
\log\omega_0(e^{sY_N})
\leq\frac{Vs^2}{d(1-K|s|/d)},
\qquad |s|<d/K.}
\tag{5}
\]

The exponential integrability need not be assumed independently. Apply moment-cumulant majorization to (4): the absolute values of the moments are bounded by the coefficients of the positive series

\[
\exp\left[\frac{Vd\,t^2}{1-Kt}\right].
\]

Its even part bounds the spectral moments of \(dY_N\). Monotone convergence of the nonnegative \(\cosh\) series proves a nonzero exponential-moment radius. Within that radius the cumulant series agrees with the logarithmic moment generating function, and summing (4) gives (5). If \(K=0\), the formulas have their continuous Gaussian-bound interpretation.

The relevant source is \(s=dt\), with fixed \(t\). At that scale (5) is a finite bound on the full source-deformed logarithm divided by \(d\). A fixed interval of \(s\), or the variance estimate alone, cannot balance an entropy of order \(d\).

## Entropy inequality and optimized bound

Let \(\rho_B\) and \(\sigma_B\) be the regulated thermal and vacuum restrictions to the ball algebra. The global pure vacuum is not a valid faithful comparison density matrix. For a local source (1), positivity of relative entropy with respect to

\[
\sigma_{B,s}
=\frac{e^{\log\sigma_B+sY_N}}
{\operatorname{Tr}e^{\log\sigma_B+sY_N}}
\]

gives the exact variational inequality

\[
s\,\rho_B(Y_N)
\leq S(\rho_B\Vert\sigma_B)
+\log\operatorname{Tr}e^{\log\sigma_B+sY_N}.
\]

Golden–Thompson then yields

\[
\boxed{
s\,\rho_B(Y_N)
\leq S(\rho_B\Vert\sigma_B)
+\log\sigma_B(e^{sY_N}).}
\tag{6}
\]

This derivation keeps the noncommuting density matrices; it does not identify \(e^{\log\sigma+sY}\) with \(\sigma e^{sY}\). The relevant variational formulas are discussed in [Berta–Fawzi–Tomamichel](https://arxiv.org/abs/1512.02615). For continuum local algebras, the corresponding variational inequality must be used with the required domains or obtained through controlled limits of the regulated bound.

Suppose

\[
S(\rho_B\Vert\sigma_B)\leq Dd.
\tag{7}
\]

Using both signs of (6), and putting \(s=dt\), equations (5) and (7) imply

\[
|\rho_B(Y_N)|
\leq\inf_{0<t<1/K}
\left[\frac Dt+\frac{Vt}{1-Kt}\right].
\]

The optimizer is \(t_*=\sqrt D/(\sqrt V+K\sqrt D)\), giving

\[
\boxed{|\rho_B(Y_N)|\leq2\sqrt{VD}+KD.}
\tag{8}
\]

This is independent of rank. It is compatible with the lower bound of order \(N^2\) on positive thermal-to-vacuum domination in [current winding average](current-winding-average.md). Entropy control and a source exponential norm ask for a different, weaker comparison.

## What the ball energy does and does not supply

For a CFT ball of radius \(a\), the vacuum modular Hamiltonian gives

\[
\Delta\langle K_B\rangle
=\frac{8\pi^2}{15}\epsilon a^4,
\]

and

\[
S(\rho_B\Vert\sigma_B)
=\Delta\langle K_B\rangle-\Delta S_B.
\tag{9}
\]

The coefficient follows from the exact conformal-ball modular weight already recorded in [radial monodromy](radial-monodromy.md). Even if \(\epsilon=O(d)\), the energy term alone does not prove (7). One must also control the negative part of the entropy difference, for example \(-\Delta S_B\leq C_Bd\), with a continuum constant. Positivity of \(\Delta S_B\) has not been assumed.

At a fixed finite local cutoff, a bound on the vacuum reduced entropy can give such a rank scaling, but its ultraviolet divergence is not an acceptable continuum constant. Likewise, if an independent-color free realization is used, additivity gives a rank factor before restriction to the current algebra, but the one-color local relative entropy still needs its own finite continuum control. These qualifications keep the entropy estimate separate from the current cumulant estimate.

## Actual continuum free-current exponential window

[The free-current exponential theorem](free-current-exponential-norm.md) proves (5)-type control for the complete actual free \(\mathcal N=4\) current commutator with fixed smooth compact spacetime smearings. It is not merely fixed-order counting.

For one adjoint color, a scalar-current smearing has a bounded number-preserving one-particle kernel and a Hilbert–Schmidt pair kernel. The current's single derivative gives an order-zero factor at comparable high momenta; energy-sum decay from time smearing controls pair creation. The massless low-momentum region is integrable. The Weyl kernels satisfy the same or stronger estimates.

The centered commutator therefore remains a quadratic Fock operator \(y\) with

\[
\|y^k\Omega\|\leq(2C_y)^k k!,
\tag{10}
\]

where \(C_y\) is finite in the continuum and independent of color number. Since the free current is a sum of independent color bilinears,

\[
Y_N=d^{-1}\sum_{a=1}^d y_a,
\qquad
\omega_0(e^{sY_N})
=\left[\omega_{0,1}(e^{(s/d)y})\right]^d.
\tag{11}
\]

The centered moment series in (10) directly gives the slightly more general rational form

\[
\boxed{
\log\omega_0(e^{sY_N})
\leq\frac{4C_y^2s^2}{d(1-2C_y|s|/d)},
\qquad |s|<d/(2C_y).}
\tag{12}
\]

For a fixed fraction of that interval this is the quadratic bound stated in the companion theorem. If (7) is supplied, (12) gives the explicit free-source estimate

\[
\boxed{|\rho_B(Y_N)|\leq4C_y\sqrt D+2C_yD.}
\tag{13}
\]

This verifies the proposed balance at the required rank scale in the full continuum free-current algebra. It uses neither a thermal color-factorization assumption nor a positive density domination of the thermal state. The free point is outside the strong-tail quantifier; interacting colors and the covariant current do not retain the quadratic closure used to prove (10).

## Relation to the transported source

For an actual Hermitian local source, (8) provides a route from a vacuum connected-cumulant estimate to a thermal expectation bound. A complex source can be treated through its real and imaginary Hermitian parts, with the same rank and regulator requirements. Explicit protected contributions can be separated after bounding the full expectation; this does not require assuming that a subtracted spectral measure remains positive.

The winding-averaged source in [current winding average](current-winding-average.md) is presently defined by analytic continuation of a projected correlator. It has not been represented on the entire required domain by localized operators satisfying (4) with an integrable parameter-dependent bound. Real-spacetime smearing in (10) cannot silently be replaced by complex insertion points or by a wound radial state. The constants can grow or the exponential domain can fail under that transport.

A successful continuation proof along this route would establish three concrete inputs: the factorial-uniform connected-current bound (4) for the relevant finite-coupling source; the local entropy estimate (7); and a branch-preserving realization of the complete transported source with an integrable family of those constants. Fixed-order genus scaling proves only the rank powers in the first input. The exact free theorem shows that the needed source window is attainable for actual current operators, while leaving the interacting and transported problem unresolved.

The proposition remains undecided. The new cumulant identity, entropy estimate, and free exponential theorem have not received a separately commissioned independent review.
