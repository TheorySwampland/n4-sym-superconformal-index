# First interaction beyond the radial string limit

The flat radial Penrose limit does not eliminate the first nonlinear transverse tidal interaction. In genuine null Fermi coordinates around the classical radial null ray, the AdS5 black-brane metric has

\[
g_{uu}\big|_{V=0}
=\frac{2r_h^4}{3L^2u^6}(X^2)^2+O(X^6).
\tag{1}
\]

Here \(u=r\) on the reference geodesic and \(X\) is physical transverse displacement in the three boundary-space directions. The pure AdS contribution cancels exactly. This is a nonzero quartic bosonic worldsheet vertex, even though the quadratic radial tidal matrix vanishes. Its canonically normalized local strength at the classical current matching radius scales as \(\lambda^{-3/2}\nu^4\), agreeing with the previously identified loss of perturbative control.

This calculation does not determine a phase of the R-current correlator. It does not evaluate the full Green–Schwarz interaction or a physical massless-current matrix element, and does not supply string connection data through the core. In particular, a quartic local vertex is not a proof of an elastic frequency phase or an exact finite-coupling singularity.

## Gauge and convention

Use the classical string-frame geometry, with the constant frame conversion absorbed into the length parameters,

\[
ds^2=-F(r)dv^2+2\,dv\,dr+
\frac{r^2}{L^2}d\mathbf x_3^2+ds_{S^5}^2,
\qquad
F(r)=\frac{r^2}{L^2}-\frac{r_h^4}{L^2r^2}.
\tag{2}
\]

The string tension is \(T_s=(2\pi\alpha')^{-1}\), and \(\sigma\) has period \(2\pi\). The canonical bosonic constraints are

\[
\mathcal C_1=P_M Z'^M=0,
\qquad
\mathcal C_0=G^{MN}P_MP_N+
T_s^2G_{MN}Z'^MZ'^N=0.
\tag{3}
\]

It is legitimate locally to impose the phase-space gauge \(r=\tau_r\), \(P_v=q\), with \(q\) uniform in \(\sigma\). This uses the \(v\) isometry and solves the worldsheet metric constraints; it does not also impose conformal gauge. Choose the reference-ray orientation so that the perturbative branch has \(q>0\). For the future-directed ingoing ray, signed momenta reverse accordingly. The physical boundary-energy magnitude of the reference ray is \(E=2\pi|q|\), since \(\partial_v=\partial_t\).

The distinction between phase-space lightcone gauge and simultaneous conformal gauge in a curved background is essential. The phase-space method is described in [Metsaev–Thorn–Tseytlin, section 2](https://arxiv.org/html/hep-th/0009171#S2). The relation between string fluctuation and Penrose expansions requires care with the gauge, as explained in [Blau–Weiss](https://arxiv.org/abs/0710.3480).

## Constrained radial Hamiltonian

First use the exact adapted coordinates

\[
X=\frac rL x,
\qquad
v=V+\frac{X^2}{2r}.
\]

They give

\[
ds_5^2=2\,dr\,dV+dX^2
-F(r)\left[dV+\frac Xr\cdot dX
-\frac{X^2}{2r^2}dr\right]^2.
\tag{4}
\]

Let \(P\) be conjugate to \(X\), and \(\pi_a\) conjugate to physical sphere normal coordinates \(y^a\). The time-dependent canonical transformation is

\[
P=\frac LrP_x+\frac{qX}{r},
\qquad
P_r^{\mathrm{new}}=P_r^{\mathrm{old}}
-\frac{X\cdot P}{r}+\frac{qX^2}{2r^2}.
\tag{5}
\]

Define

\[
\begin{aligned}
W&=P-\frac{qX}{r},\\
C&=W\cdot X'+\pi_a y'^a,\\
K&=W^2+g_S^{ab}\pi_a\pi_b
+T_s^2\left(X'^2+g^S_{ab}y'^ay'^b\right),\\
B&=\frac{X\cdot P}{r}-\frac{qX^2}{2r^2}.
\end{aligned}
\tag{6}
\]

In the original coordinates, the spatial constraint gives

\[
v'=-\frac{P_x\cdot x'+\pi_a y'^a}{q}
=-\frac Cq.
\]

The remaining constraint is the quadratic equation

\[
F(P_r^{\mathrm{old}})^2+2qP_r^{\mathrm{old}}
+K-\frac{T_s^2F}{q^2}C^2=0.
\]

Taking the branch continuous from the reference ray gives the exact classical bosonic radial Hamiltonian density

\[
\boxed{
\mathcal H_r=B+\frac qF
\left[1-\sqrt{1-\frac{FK}{q^2}
+\frac{F^2T_s^2C^2}{q^4}}\right].}
\tag{7}
\]

Its apparent \(F=0\) singularity is removable on this branch. Closed-string periodicity also requires the residual level-matching condition \(\int C\,d\sigma=0\).

In a transverse-amplitude expansion, let \(K_2\) and \(C_2\) use the flat tangent-space sphere metric. Then

\[
\mathcal H_2=
\frac{P^2+\pi^2+T_s^2(X'^2+y'^2)}{2q},
\tag{8}
\]

\[
\boxed{
\mathcal H_4=\frac{F}{8q^3}
\left(K_2^2-4T_s^2C_2^2\right)
+\mathcal H_{4,S^5}.}
\tag{9}
\]

For sphere radius \(L\), the last term in sphere normal coordinates is

\[
\mathcal H_{4,S^5}=
\frac{y^2\pi^2-(y\cdot\pi)^2
-T_s^2\left[y^2y'^2-(y\cdot y')^2\right]}{6qL^2}.
\tag{10}
\]

The expression in parentheses in (9) is

\[
\bigl(|Q|^2+T_s^2|Z'|^2\bigr)^2
-4T_s^2(Q\cdot Z')^2
=|Q+T_sZ'|^2|Q-T_sZ'|^2,
\]

where \(Q=(W,\pi)\), \(Z'=(X',y')\). Thus the putative \(qF X^4/(8r^4)\) term belongs to a constrained expression containing momentum and derivative terms. It cannot be interpreted in isolation.

For the pointlike massless mode with zero boundary momentum and zero sphere momentum, \(W=\pi=X'=y'=0\), and the interaction in (7) vanishes exactly. This observation concerns a classical point-particle configuration, not the quantum string vacuum or the R-current polarization.

There is a further coordinate issue. Although (4) is Brinkmann at leading Penrose order, it is not the full null Fermi metric. At the central ray, \(g_{VV}=-F\), while the parallel null companion to \(e_+=\partial_r\) is

\[
e_-=\partial_v+\frac F2\partial_r,
\qquad e_i=\frac Lr\partial_{x_i}.
\tag{11}
\]

The pure AdS term in (9) is therefore not a calibrated nonlinear null tidal potential. The next calculation fixes this issue directly.

## Proper transverse exponential map

In static coordinates, write the reference null geodesic as

\[
r=u,\qquad t=t_0(u),\qquad
t_0'(u)=-\frac1{F(u)}.
\]

At null Fermi \(V=0\), define a point by the spacelike exponential from the reference ray with initial tangent \(X^ie_i\). Let \(\rho=|X|\), \(n=X/\rho\), and write the resulting coordinates as

\[
r=R(u,\rho),\quad t=t_0(u),\quad
x^i=n^i\chi(u,\rho).
\]

The transverse geodesic stays at constant static time. Its unit spacelike norm and conserved boundary momentum give

\[
\chi_\rho=\frac{Lu}{R^2},
\qquad
R_\rho^2=F(R)\left(1-\frac{u^2}{R^2}\right).
\tag{12}
\]

The local power-series solution, continued analytically across a horizon when needed, is

\[
\begin{aligned}
R&=u+\frac{F\rho^2}{2u}
+\left(\frac{FF'}{12u^2}-\frac{F^2}{8u^3}\right)\rho^4
+O(\rho^6),\\
\chi&=\frac{L\rho}{u}-\frac{LF\rho^3}{3u^3}
+O(\rho^5).
\end{aligned}
\tag{13}
\]

All unlabelled \(F\) and its derivatives are evaluated at \(u\). The metric coefficient along the Fermi time is

\[
g_{uu}=-\frac{F(R)}{F(u)^2}
+\frac{R_u^2}{F(R)}
+\frac{R^2}{L^2}\chi_u^2.
\tag{14}
\]

The constant and \(\rho^2\) coefficients cancel. The quartic coefficient is the simple general identity

\[
\boxed{
g_{uu}\big|_{V=0}
=\frac{F'(u)-uF''(u)}{12u^3}\rho^4
+O(\rho^6).}
\tag{15}
\]

Substitution of (2) gives (1). This derivation uses the actual transverse exponential map, not a selection of one term in the adapted metric. It is consistent with the covariant null Fermi expansion in [Blau–Frank–Weiss, appendix A](https://arxiv.org/html/hep-th/0603109#A1).

The pure AdS calibration is stronger than a perturbative cancellation. When \(r_h=0\), (12) has the exact solution

\[
R=u\cosh(\rho/L),\qquad
\chi=\frac{L^2}{u}\tanh(\rho/L).
\tag{16}
\]

Inserting (16) into (14) gives \(g_{uu}=0\) identically. Pure AdS still has sigma-model curvature interactions; it has no counterpart of the particular nonlinear radial tidal potential (1).

The Gauss lemma and rotational symmetry give \(g_{ui}=0\) exactly on \(V=0\). The transverse metric begins as

\[
g_{ij}=\delta_{ij}
+\frac{F(u)}{3u^2}\left(X^2\delta_{ij}-X_iX_j\right)
+O(X^4).
\tag{17}
\]

The sphere block has its usual opposite-sign constant-curvature normal-coordinate correction, and there is no planar–sphere mixing in this transverse exponential. The lowest longitudinal corrections include

\[
g_{uV}=1+\frac{F'(u)}{3u}X^2+\cdots,
\qquad
g_{uu}=-\frac{F''(u)}2V^2+O(VX^2)+g_{uu}|_{V=0}.
\tag{18}
\]

These terms matter in a complete quartic action. Formula (1) singles out its highest-lightcone-energy bosonic term, not its entire supersymmetric completion.

## Canonical normalization and frequency scale

At leading order set \(u=a\tau\), with \(|a|=\alpha'E\), and choose the reference longitudinal zero mode to vanish. The free constraints read

\[
\dot V=-\frac{\dot Z^2+Z'^2}{2a},
\qquad
V'=-\frac{\dot Z\cdot Z'}a,
\qquad Z=(X,y).
\tag{19}
\]

These equations specify the leading solution only. Beyond leading order, the worldsheet metric and gauge conditions must be corrected; simultaneous exact conformal and lightcone gauge is not assumed. At first order in the metric perturbation, corrections to auxiliary worldsheet variables multiply the leading constraints. Consequently evaluating the metric perturbation on the leading constrained solution identifies its leading high-energy vertex.

For fixed oscillator mode numbers and a fixed regular \(u\)-interval at large \(|a|\), \(\dot Z\) and \(Z'\) remain of fixed oscillator order. The nonzero Fourier components of \(V\) are \(O(a^{-1})\), and \(V\) changes by \(O(a^{-2})\) over that interval. The longitudinal and transverse derivative terms then do not produce another term of order \(a^2X^4\). The surviving leading bosonic contribution is

\[
S_{4,\mathrm{tidal}}
=\frac1{4\pi\alpha'}\int d\tau\,d\sigma\,
\frac{2a^2r_h^4}{3L^2u^6}(X^2)^2.
\tag{20}
\]

Equivalently the corresponding leading radial Hamiltonian density in this Fermi slicing is

\[
\mathcal H_{r,\mathrm{tidal}}
=-\frac{q r_h^4}{3L^2u^6}(X^2)^2.
\tag{21}
\]

The relation between the full Fermi-gauge momentum and conserved boundary energy has further field-dependent corrections. Equation (20) uses the reference-ray normalization; it does not identify Fermi \(V\)-translation with an exact isometry of the complete metric.

Put \(X=\sqrt{\alpha'}\,\xi\). The free kinetic action has coefficient \(1/(4\pi)\), and (20) becomes

\[
S_{4,\mathrm{tidal}}
=\frac1{4\pi}\int d\tau\,d\sigma\,
\frac23\,\kappa_4(u)(\xi^2)^2,
\qquad
\boxed{\kappa_4(u)=
\frac{\alpha'^3E^2r_h^4}{L^2u^6}.}
\tag{22}
\]

For the real classical metric its sign is a defocusing quartic potential in the truncated bosonic Hamiltonian. This does not justify extrapolating that truncated potential to arbitrarily large transverse displacement.

Using \(\nu=\beta E\), \(\beta=\pi L^2/r_h\), and \(\alpha'/L^2=\lambda^{-1/2}\),

\[
\kappa_4(u)=\frac{\nu^2}{\pi^2\lambda^{3/2}}
\left(\frac{r_h}{u}\right)^6.
\tag{23}
\]

For oscillator amplitudes of order the string length, the transverse metric expansion also requires

\[
\epsilon_{\mathrm{geom}}(u)
\asymp\lambda^{-1/2}
\left[1+\left(\frac{r_h}{u}\right)^4\right]\ll1.
\tag{24}
\]

The [current wave calculation](current-string-scale.md) has classical matching radius \(u=r_\nu\asymp r_h|\nu|^{-1/3}\). Therefore

\[
\kappa_4(r_\nu)\asymp\lambda^{-3/2}|\nu|^4,
\qquad
\epsilon_{\mathrm{geom}}(r_\nu)
\asymp\lambda^{-1/2}|\nu|^{4/3}.
\tag{25}
\]

Both cease to be small at \(|\nu|\asymp\lambda^{3/8}\). This independently identifies a specific beyond-Penrose worldsheet interaction at the same scale as the previously known current-core obstruction. It is not a second prediction of a smoothing width. The fixed-\(u\) energy hierarchy used to isolate (20) need not be uniform when \(u=r_\nu\) shrinks with frequency; other quartic vertices can be comparable there. A comparison of a local vertex with oscillator spacing is also not an integrated transition probability; the interaction duration and the state must be included in any such calculation.

## Current-channel gap

The following distinctions prevent converting this vertex into an exact spectral claim.

* The bosonic quartic operator has nontrivial oscillator matrix elements. A normal-ordered \(X^4\) can have zero vacuum diagonal expectation while retaining vacuum-to-four-oscillator matrix elements. Thus the existence of the vertex does not by itself give a first-order elastic vacuum phase. The physical R-current state also has a definite supergravity polarization and sphere quantum numbers; it is not specified by a scalar bosonic vacuum prescription.
* The vanishing five-form in the strict Penrose limit does not remove five-form effects from the interacting Green–Schwarz action. Spin connection, RR-dependent fermion couplings, their exchanges, and normal-ordering contributions must be combined at the order relevant to the massless state. The general type-II action through fourth order in fermions is available in [Wulff](https://arxiv.org/abs/1304.6422), but has not been reduced or evaluated in this radial current problem here. This note establishes the first nonzero **bosonic** interaction, not the absence of lower-degree mixed fermionic vertices.
* A local Fermi-frame interaction or finite-segment excitation amplitude still needs endpoint transformations and exterior thermal matching before it becomes a phase of the boundary response. A field-dependent change of slicing can redistribute a local interaction between bulk and endpoint terms; the pure AdS check fixes a major ambiguity but is not the whole matching calculation.
* At fixed finite \(\lambda\), the frequency limit required by the continuation problem eventually leaves (24)–(25). The classical geometry then omits unsuppressed higher \(\alpha'\) corrections, while repeated worldsheet interactions need resummation. A finite-order vertex does not supply a uniform remainder or the exact connection operator.

The result closes the specific gap left by the flat quadratic radial Penrose limit: there is a calculable nonlinear black-brane tidal coupling that survives a proper pure AdS calibration. The uncomputed object is its complete physical-current transition and matching operator, including all string corrections in the fixed-coupling high-frequency regime. No common-neighborhood holomorphy verdict follows from the present local calculation.

[The subsequent finite-segment calculation](radial-string-transition.md) evaluates a nonzero level-matched four-boson matrix element and a uniform regulated Born estimate for this tidal term. Its fixed-endpoint rapid regime differs from the shrinking current-matching regime. It does not identify the resulting endpoint Fock transition with an elastic boundary-current phase or establish an unregulated quartic propagator.
