# Inclusive excitation and the exterior flux map

A smooth interaction pulse gives a genuine positive inclusive probability for the quartic tidal model with free endpoint states. For its three planar transverse fields, the short-transit result is

\[
P_{\mathrm{inel}}=
\frac{19\pi^4}{18}J_w^2+o(J_w^2),
\qquad
|S_{00}|=1-\frac{19\pi^4}{36}J_w^2+o(J_w^2),
\tag{1}
\]

where \(J_w\asymp\nu/\lambda\) is the integrated pulse. A cutoff-independent probability remainder follows from the regulated unitary evolution. Smooth switching does not remove the leading enhancement in \(\sqrt\lambda\ll\nu\ll\lambda\).

There is nevertheless an exact obstruction to inferring a current spectral correction from this probability. In flux-normalized ingoing channel space, a forward unitary conversion changes the horizon amplitude by \(h\mapsto Uh\), so its inclusive flux \(h^\dagger h\) is unchanged. It can therefore produce positive oscillator inelasticity and massless-channel depletion while producing **no change at all** in the absorptive boundary response in a model with only forward conversion. The missing input is the full source, reflection, and transmission map, not merely a positive transition probability.

## Smooth auxiliary pulse

Use the oscillator normalization and normal ordering of the [finite-segment calculation](radial-string-transition.md). Introduce a nonnegative, nonzero, smooth function \(w(s)\) with compact support in a fixed exterior interval

\[
1<c_1<s<c_2,\qquad s=u/r_h.
\]

The interaction is

\[
H_I(\tau)=-\kappa(u)w(u/r_h)Q(\tau),
\quad
Q=\frac1{6\pi}\int_0^{2\pi}d\sigma:
(\xi_i\xi_i)^2:,
\quad
\kappa=\frac{\alpha'^3E^2r_h^4}{L^2u^6}.
\tag{2}
\]

Outside the pulse the auxiliary oscillator Hamiltonian is free. The incoming and outgoing oscillator-vacuum projectors are consequently specified independently of a finite-time diagonalization convention. The compact switch is part of this auxiliary model; it is not inserted into the physical black brane by assumption.

Define

\[
I_w=\int ds\,s^{-6}w(s),\qquad
p(s)=\frac{s^{-6}w(s)}{I_w},\qquad
\widehat p(k)=\int ds\,p(s)e^{iks},
\]

\[
J_w=\int d\tau\,\kappa w
=\frac{\nu I_w}{\pi\lambda},
\qquad
\epsilon=\frac{r_h}{\alpha'E}
=\frac{\pi\sqrt\lambda}{\nu}.
\tag{3}
\]

Here \(\int p=1\). Fixed smooth radial switching becomes a short worldsheet pulse when \(\epsilon\ll1\).

## Exact inclusive coefficient

At one normal-ordered vertex, \(Q|0\rangle\) contains exactly four nonzero bosonic oscillators and obeys level matching. Thus the sum over these orthogonal final states can be obtained from a vacuum two-point function of \(Q\), without choosing one particular occupation pattern.

For \(d\) planar components, the free covariance is

\[
W(t,x)=\frac12\sum_{n\ge1}\frac1n
\left[e^{-in(t-x)}+e^{-in(t+x)}\right].
\]

Wick contraction gives

\[
\langle Q(t)Q(0)\rangle
=\frac{8d(d+2)}9
\frac1{2\pi}\int_0^{2\pi}dx\,W(t,x)^4.
\tag{4}
\]

The coefficient \(8d(d+2)\) counts contractions of the two normal-ordered \((\xi_i\xi_i)^2\) insertions. It reduces to \(4!=24\) for one component.

Spatial integration enforces equality of total left and right oscillator level. Let \(m\ge2\) denote that common level; the free energy gap is \(2m\). Expanding the two chiral logarithms gives

\[
\langle Q(t)Q(0)\rangle
=\sum_{m\ge2}\rho_m e^{-2imt},
\]

\[
\boxed{
\rho_m=\frac{4d(d+2)}3\,
\frac{2H_{m-1}^2-H_{m-1}^{(2)}}{m^2}\ge0.}
\tag{5}
\]

One way to derive (5) is to use the coefficients of
\(f(z)=-\log(1-z)\):

\[
[z^m]f=\frac1m,\quad
[z^m]f^2=\frac{2H_{m-1}}m,\quad
[z^m]f^3=\frac{3(H_{m-1}^2-H_{m-1}^{(2)})}m.
\]

The partitions of the four creators into left and right groups are \((1,3)\), \((2,2)\), and \((3,1)\). Their binomial coefficients in \(W^4\) give (5).

The total weight is finite. At equal times,

\[
W(0,x)=-\log\!\left(2|\sin(x/2)|\right).
\]

The elementary generating function

\[
\frac1{2\pi}\int_0^{2\pi}
\left(2|\sin(x/2)|\right)^t dx
=\frac{\Gamma(1+t)}{\Gamma(1+t/2)^2}
\]

has fourth derivative at zero equal to \(19\pi^4/240\). Hence

\[
\boxed{
C_d:=\|Q|0\rangle\|^2
=\sum_{m\ge2}\rho_m
=\frac{19\pi^4d(d+2)}{270},
\qquad C_3=\frac{19\pi^4}{18}.}
\tag{6}
\]

For a finite pulse the inclusive first-order transition vector has squared norm

\[
\boxed{
P_4^{(2)}
=J_w^2\sum_{m\ge2}\rho_m
\left|\widehat p(2m\epsilon)\right|^2.}
\tag{7}
\]

This formula is positive and includes every planar four-boson state, not just the previously displayed state with two left and two right quanta in one mode.

Because \(|\widehat p|\le1\), \(\sum\rho_m<\infty\), and \(\widehat p(0)=1\), dominated convergence yields

\[
P_4^{(2)}=C_dJ_w^2[1+o(1)]
\qquad (\epsilon\to0).
\tag{8}
\]

The tail \(\rho_m=O(\log^2m/m^2)\) gives the quantitative estimate

\[
0\le C_d-\frac{P_4^{(2)}}{J_w^2}
\le C_w\epsilon\log^2(1/\epsilon)
\tag{9}
\]

for sufficiently small \(\epsilon\), with a profile-dependent constant. To obtain it, split the sum at \(m\sim\epsilon^{-1}\) and use
\(1-|\widehat p(k)|^2\le C_w\min(k^2,1)\). Thus smoothing the pulse does not cancel its leading \(\nu^2/\lambda^2\) inclusive probability.

A literal instantaneous limit need not have finite mean oscillator energy, since \(\sum 2m\rho_m\) diverges. For every finite smooth pulse the mean energy is finite, while its leading short-transit behavior is

\[
\langle\Delta H_2\rangle^{(2)}
\sim\frac{16d(d+2)}9J_w^2\log^3(1/\epsilon).
\]

This still tends to zero for the power-law weak window \(\nu=\lambda^p\), \(1/2<p<1\). The probability statement uses the finite norm (6), not an energy-norm instantaneous limit.

## Unitarity and the probability remainder

Retain the mode and occupation regulators of the [previous derivation](radial-string-transition.md): mode cutoff \(N\), occupation cutoff \(M\ge8\), and a unitary finite-dimensional evolution \(U_{N,M}\). Write

\[
U_{N,M}|0\rangle=|0\rangle+v_1+R,
\qquad
v_1=i\int d\tau\,\kappa w Q_N(\tau)|0\rangle.
\]

Normal ordering implies \(v_1\perp|0\rangle\), and

\[
\|v_1\|^2=P_{4,N}^{(2)}\le C_dJ_w^2.
\]

Backward Duhamel expansion and the uniform two-insertion norm give

\[
\|R\|\le\frac D2J_w^2.
\tag{10}
\]

The same finite \(D\) works for all cutoffs. Explicitly, the logarithmic covariance has a uniform \(L^8\) bound \(C_8\le6+(8!)^{1/8}\); Wick expansion of four quartic vertices and Hölder's inequality give

\[
D=\frac{d^4\sqrt{15!!}}9C_8^4.
\]

This is deliberately loose. Two vertices create at most eight quanta, so the occupation cutoff does not enter their vacuum-vector norm.

The exact regulated inclusive probability is

\[
P_{\mathrm{inel},N,M}
=\|(1-P_0)U_{N,M}|0\rangle\|^2
=1-|S_{00,N,M}|^2.
\tag{11}
\]

Using (10) in this norm gives the cutoff-independent bound

\[
\boxed{
\left|P_{\mathrm{inel},N,M}-P_{4,N}^{(2)}\right|
\le D\sqrt{C_d}\,J_w^3+\frac{D^2}{4}J_w^4.}
\tag{12}
\]

This derives the probability error directly; it does not assume a convergent Dyson series. The Born coefficients have the continuum limit (7), while (12) remains uniform. As before, these facts do not prove a unique continuum propagator for the isolated negative quartic Hamiltonian. Equation (1) is the continuum Born coefficient with uniform regulated error, or the corresponding statement in any completed unitary model to which these estimates apply.

In the convention \(S=1+i\mathsf T\), unitarity also gives the optical relation

\[
2\operatorname{Im}\mathsf T_{00}
=\sum_f|\mathsf T_{f0}|^2.
\tag{13}
\]

At this order the real part of the second-order correction to \(S_{00}\) is \(-P_4^{(2)}/2\). Its phase is not fixed by this probability. The selected four-boson channel is unaffected by a fermion ground-multiplet spectator. The oscillator-counting argument in the previous note excludes cancellation of this first interaction-order coefficient by mixed GS/RR vertices; a full physical string calculation still includes the other bosonic terms and higher orders.

## Endpoint covariance and the role of switching

For a canonical unitary change of variables with endpoint actions \(W_{\mathrm{in}}\), \(W_{\mathrm{out}}\), transform

\[
S\mapsto W_{\mathrm{out}}SW_{\mathrm{in}}^\dagger,
\quad
\rho_{\mathrm{in}}\mapsto W_{\mathrm{in}}\rho_{\mathrm{in}}W_{\mathrm{in}}^\dagger,
\quad
P_{\mathrm{out}}\mapsto W_{\mathrm{out}}P_{\mathrm{out}}W_{\mathrm{out}}^\dagger.
\]

Then \(\operatorname{Tr}(P_{\mathrm{out}}S\rho_{\mathrm{in}}S^\dagger)\) is invariant. The pulse probability is therefore an endpoint-covariant scattering observable of the auxiliary model. A transformation that removes a bulk term but leaves the endpoint projectors untransformed changes the observable.

The smooth pulse gives free oscillator regions, but it has not been shown to arise from an on-shell IIB background. In particular, simply declaring

\[
ds^2=2du\,dV+dX^2+b(u)(X^2)^2du^2
\]

with compact positive \(b\) does not supply a physical completion. Its Ricci component is

\[
R_{uu}=-\tfrac12\Delta_X[b(X^2)^2]
=-2(d+2)bX^2<0,
\]

which the isolated metric cannot support with ordinary positive-null-energy matter in two-derivative IIB supergravity. In the constant-dilaton, five-form pp-wave class the field equation is explicitly \(\Delta H=-32|\varphi_4|^2\le0\); see [Maldacena–Maoz, equation (2.2)](https://arxiv.org/pdf/hep-th/0207284). The actual Fermi expansion contains other metric terms and fluxes. The auxiliary pulse is a well-defined regulated interaction model with specified endpoints, not a demonstrated asymptotically flat string background.

## Adiabatic projector and physical horizon

There is a precise difference between bare oscillator projectors and instantaneous dressed projectors. For

\[
H(\tau)=H_0-\kappa(\tau)Q,
\quad
\Delta_f=E_f-E_0>0,
\quad
q_f=\langle f|Q|0\rangle,
\]

the bare amplitude is

\[
A_{\mathrm{free}}=iq_f\int d\tau\,\kappa e^{i\Delta_f\tau}.
\]

If instantaneous perturbation theory is valid, the eigenstate attached to the vacuum begins as

\[
|0;\kappa\rangle=|0\rangle+
\kappa\sum_{f\ne0}\frac{q_f}{\Delta_f}|f\rangle+\cdots.
\]

Including both endpoint dressings gives

\[
\boxed{
A_{\mathrm{inst}}
=-\frac{q_f}{\Delta_f}\int d\tau\,
\dot\kappa\,e^{i\Delta_f\tau}.}
\tag{14}
\]

Integration by parts shows that the difference from \(A_{\mathrm{free}}\) is exactly the endpoint dressing. For a compact pulse, \(\kappa_{\mathrm{in}}=\kappa_{\mathrm{out}}=0\), so these are the same scattering amplitude. Smooth switching therefore cannot eliminate (8) by a mere change of endpoint variables.

The physical horizon is different. The thermal tidal coupling is nonzero at \(u=r_h\), and infall reaches the horizon in finite affine worldsheet time. No exterior free out region appears. In the narrower window

\[
\sqrt\lambda\ll\nu\ll\lambda^{3/4},
\]

instantaneous dressing is perturbatively small, but its size \(\kappa(r_h)/\Delta_f\) can exceed the accumulated bare impulse \(J\) by a factor of order \(\nu/(\sqrt\lambda\Delta_f)\). The two projector choices can therefore give different leading occupations. This is a distinction between measurements, not a failure of canonical invariance.

Near the AdS boundary, the current source is selected by its field falloff and representation. The thermal tidal term decays as \(u^{-6}\), but matching that source to an oscillator in-state still includes the pure AdS string basis and normalization. Near a regular horizon, every finite-mass channel has an ingoing branch with the same leading tortoise factor \(e^{-i\omega r_*}\). The ingoing condition selects propagation direction in all channels; it does not select either a bare or a dressed massless oscillator projector. Rapid passage through a fixed radial segment also does not justify adiabatic following of such a projector.

## Forward conversion is invisible to inclusive absorption

The physical distinction can be stated without choosing a projector. Let \(b\) be the boundary-source vector and let \(h=T b\) be its ingoing horizon amplitudes, normalized so that total horizon flux is

\[
\mathcal F_h=h^\dagger h=b^\dagger T^\dagger T b.
\tag{15}
\]

Suppose an internal interaction produces a unitary conversion \(U\) within this forward-propagating channel space, without changing source injection or producing reflected waves. Then

\[
T\mapsto UT,
\qquad
\boxed{(UT)^\dagger(UT)=T^\dagger T.}
\tag{16}
\]

Its inclusive horizon flux is exactly unchanged. Nevertheless the massless component can lose probability. For example,

\[
U=e^{-i\vartheta\sigma_x},\qquad h_{\mathrm{in}}=(1,0)^T
\]

gives excited-channel probability \(\sin^2\vartheta\), massless-channel survival \(\cos^2\vartheta\), and total horizon flux one. This is an explicit counterexample to inferring an absorptive current correction from positive local oscillator inelasticity alone. It is not a claim that the actual string correction vanishes: the premise restricts the interaction to forward unitary transport.

For a more general downstream absorption operator \(0\le M\le1\), the measured flux is instead \(h^\dagger U^\dagger M U h\). If the input is channel zero, \(M\) is diagonal, and \(U=e^{iJQ}\) to leading order, then

\[
\Delta\mathcal F
=J^2\sum_{f\ne0}(M_f-M_0)|Q_{f0}|^2+O(J^3).
\tag{17}
\]

Positive inelasticity thus does not even determine the sign of a flux change when channel-dependent reflection or transmission is present. Those weights are additional scattering data.

In the coupled holographic problem, let \(A\) map independent ingoing horizon coefficients to boundary sources, and let \(\Gamma_h\) be the horizon flux form. The absorptive response has the structure

\[
\rho=A^{-\dagger}\Gamma_h A^{-1},
\tag{18}
\]

up to the fixed convention for spectral normalization. This matrix-flux formulation is developed in [Kaminski et al., sections 2.2–2.5](https://arxiv.org/html/0911.3610#S2). The local oscillator evolution does not determine \(A\), including its reflected component, source normalization, and analytic continuation.

The constructive result is a positive, smooth-pulse, endpoint-covariant inclusive excitation probability with a controlled regulated expansion. The physical limitation is equally concrete: forward channel redistribution can be exactly invisible to inclusive horizon absorption. Establishing an R-current effect requires the source-to-horizon and reflection map, or a separately specified physical outgoing-channel measurement. No elastic current modulus loss, spectral correction, or common-neighborhood holomorphy verdict follows from the pulse probability alone.
