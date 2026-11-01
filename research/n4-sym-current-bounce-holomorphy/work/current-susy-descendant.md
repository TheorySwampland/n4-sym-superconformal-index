# Current supersymmetry descendant

## Result

The specified R-current is a vector descendant of an explicit gauge-invariant fermionic operator of the form \(\operatorname{tr}\phi\psi\). A transverse spatial projection removes the derivative of the protected scalar bottom component from that descendant relation. Its positive equal-time fermion anticommutator nevertheless contains a scalar-amplitude singlet. Neither R-symmetry averaging nor removing the external static sector eliminates that positive contact norm.

The corresponding signed thermal Ward defect has stronger symmetry cancellation: its consistently regulated zeroth equal-time contact vanishes, and the momentum-even or explicitly spin-paired transverse channel is pure imaginary and odd in real time. The earlier claim of this time parity for each directed nonzero-momentum channel was too strong; the corrected statement appears below. The actual supercharge square remains \(2(H\pm P_3)\), so these cancellations do not remove the finite-momentum term or the unequal-time Ward defect. No continuum integrability or uniform magnitude bound follows from the contact and parity statements.

The construction uses the actual selected generator and the operator supersymmetry algebra. It does not assume that the thermal state preserves supersymmetry. The anticommutator below is a canonical regulated identity; its continuum composite-contact renormalization is not supplied by the protected multiplet alone.

## Choice of subalgebra

Choose the \(\mathcal N=1\) subalgebra associated with the fourth supersymmetry index. The generator

\[
T=\frac12\operatorname{diag}(1,-1,0,0)
\]

commutes with that subalgebra because its fourth weight vanishes. It acts as an ordinary \(SU(3)\) flavor generator on the three adjoint chiral multiplets,

\[
Z^i=\phi^{i4},\qquad
t=\operatorname{diag}(1/2,-1/2,0),
\qquad i=1,2,3.
\tag{1}
\]

The remaining \(\mathcal N=1\) gaugino is neutral under \(T\). Thus the flavor-current vector includes every charged scalar and fermion contribution to this particular \(SU(4)_R\) current; no charged gaugino term is missing.

Use canonical adjoint color components, with scalar kinetic term \(\sum_{a,i}|D_\mu Z_i^a|^2\) and the equal-time CAR

\[
\{\psi^a_{i\alpha}(t,\mathbf x),
\psi^{b\dagger}_{j\dot\beta}(t,\mathbf y)\}
=\delta^{ab}\delta_{ij}\delta_{\alpha\dot\beta}
\delta^3(\mathbf x-\mathbf y).
\tag{2}
\]

Define the moment map and its fermionic component by

\[
L^T=\sum_{a,i}t_iZ_i^{a\dagger}Z_i^a,
\qquad
\chi^T_\alpha=-i\sqrt2\sum_{a,i}
t_iZ_i^{a\dagger}\psi^a_{i\alpha}.
\tag{3}
\]

The color sums in (3) equal twice the corresponding fundamental color trace when \(\operatorname{tr}T^aT^b=\delta^{ab}/2\). This fixes the normalization rather than absorbing that factor into an unspecified trace.

The associated real linear superfield has expansion

\[
\mathscr L^T=L^T+i\theta\chi^T-i\bar\theta\bar\chi^T
-\theta\sigma^\mu\bar\theta J_\mu^T+\cdots,
\qquad D^2\mathscr L^T=\bar D^2\mathscr L^T=0.
\tag{4}
\]

The component convention in (4), including the phase in (3), is that of [Meade–Seiberg–Shih, General Gauge Mediation, equations (2.3) and (A.2)](https://arxiv.org/pdf/0801.3278). Their real-linear current construction is independent of whether the state breaks supersymmetry. Here it is specialized to adjoint chirals and the flavor charges (1).

This is a nonanomalous flavor current. The cubic \(\mathcal N=4\) superpotential is invariant because \(t_1+t_2+t_3=0\); the gauge-anomaly contribution to the linear constraint is also proportional to that vanishing trace. The moment map is a dimension-two component of the protected stress-tensor multiplet, and \(\chi\) has protected dimension \(5/2\).

## Descendant identity

Fix \([P_\mu,\mathcal O]=-i\partial_\mu\mathcal O\) and \(\{Q_\alpha^4,\bar Q_{\dot\beta}^4\}=2\sigma^\mu_{\alpha\dot\beta}P_\mu\). In the component convention (4), \([Q_\alpha^4,L^T]=\chi_\alpha^T\), and

\[
\boxed{
\{\bar Q_{\dot\beta}^4,\chi_\alpha^T\}
=\sigma^\mu_{\alpha\dot\beta}
\left(J_\mu^T-i\partial_\mu L^T\right).}
\tag{5}
\]

The vector extraction can equivalently be specified without component phase choices by

\[
\sigma^\mu_{\alpha\dot\beta}J_\mu^T
=-\frac12[D_\alpha,\bar D_{\dot\beta}]
\mathscr L^T\big|_{\theta=\bar\theta=0},
\tag{6}
\]

where the bracket is the ordinary difference of the two odd derivatives. To derive (5), let \(A=\{\bar Q,[Q,L]\}\) and \(B=\{Q,[\bar Q,L]\}\). The superfield's mixed component gives \(B-A=-2\sigma^\mu J_\mu\), while the graded Jacobi identity gives \(A+B=-2i\sigma^\mu\partial_\mu L\). Solving yields (5).

Contracting with the corresponding \(\bar\sigma_i\) extracts \(J_i-i\partial_iL\). For a Fourier mode with \(k_i=0\), or a spatial smearing independent of \(x_i\) with boundary terms controlled, the scalar derivative vanishes. The transverse current is therefore a fixed spinor projection of the supervariation of \(\chi\).

This is a flat-space operator identity. On a finite sphere, the corresponding conformal Killing-spinor transformations have curvature terms and time dependence; those must be included before applying a finite-volume supercharge inequality. No thermal Ward identity has been invoked in (5).

### Off-diagonal transverse component

For momentum along \(x_3\), choose \(\alpha=1\), \(\dot\beta=2\). With the standard Pauli matrices, (5) gives

\[
K_-:=\{\bar Q^4_{\dot2},\chi^T_1\}
=J_1^T-iJ_2^T
\qquad(k_1=k_2=0).
\tag{6a}
\]

The opposite choice gives \(K_+=J_1^T+iJ_2^T\). For \(q=Q^4_2\), the linear-multiplet constraint implies \(\{q,\chi_1^T\}=0\), while \(K_-=\{q^\dagger,\chi_1^T\}\). Thus the nilpotent-supercharge construction applies to the actual transverse current, rather than to a component with scalar-derivative contamination.

The anticommutator of a single spin component is a lightcone translation, \(\{q,q^\dagger\}=2(H\pm P_3)\), with the two signs paired by the opposite spin choice. A frequency-space Ward identity therefore carries \(2(\omega\pm k_3)\), not merely \(2\omega\) at nonzero momentum. Reflection or isotropy may combine the two channels, but that averaging must be performed explicitly.

## Vacuum normalization

At zero coupling, the canonical scalar propagator is \(D(x)=1/(4\pi^2x^2)\). Since \(\sum_i t_i^2=1/2\),

\[
\langle L^T(x)L^T(0)\rangle_{\rm vac}
=\frac{C_L}{(x^2)^2},\qquad
C_L=\frac{d_A}{32\pi^4}.
\]

The protected current multiplet gives the same normalization at finite coupling. In Euclidean signature,

\[
(\delta_{\mu\nu}\partial^2-\partial_\mu\partial_\nu)
\frac{C_L}{(x^2)^2}
=12C_L\frac{\delta_{\mu\nu}-2x_\mu x_\nu/x^2}{(x^2)^3}.
\]

Thus

\[
\boxed{C_J=12C_L=\frac{3d_A}{8\pi^4}.}
\tag{7}
\]

The free-field fermionic two-point coefficient is correspondingly \(4C_L\), with the usual spinor derivative convention. These are vacuum multiplet normalizations, not equalities between finite-temperature scalar, fermion, and current correlators.

## Canonical equal-time anticommutator

The scalar coordinates commute with each other and with the fermions at equal time. Applying (2) to (3) cancels the quartic terms between the two orderings and gives

\[
\boxed{
\{\chi^T_\alpha(t,\mathbf x),
\chi^{T\dagger}_{\dot\beta}(t,\mathbf y)\}
=2\delta_{\alpha\dot\beta}\delta^3(\mathbf x-\mathbf y)
\sum_{a,i}t_i^2Z_i^{a\dagger}Z_i^a.}
\tag{8}
\]

For the selected generator the scalar coefficient is

\[
2\sum_{a,i}t_i^2Z_i^{a\dagger}Z_i^a
=\frac12\sum_a\left(|Z_1^a|^2+|Z_2^a|^2\right).
\tag{9}
\]

With \(Z_i=(X_{2i-1}+iX_{2i})/\sqrt2\), let \(S_6=\sum_{I,a}(X_I^a)^2\). In an \(SO(6)_R\)-invariant state, (9) has expectation \(\langle S_6\rangle/6\). Thus

\[
\left\langle\{\chi_\alpha^T(\mathbf x),
\chi^{T\dagger}_{\dot\beta}(\mathbf y)\}\right\rangle
=\frac{\delta_{\alpha\dot\beta}}6
\delta^3(\mathbf x-\mathbf y)\langle S_6\rangle.
\tag{10}
\]

R symmetry sets \(\langle L^T\rangle=0\), but does not set (10) to zero: the anticommutator contains \(t^2\), which has a positive singlet component. Both \(L\) and \(\chi\) are gauge invariant, so the calculation does not use colored coordinate operators that fail to preserve the Gauss constraint.

For a spatial test function \(f\), positivity gives the exact regulated norm

\[
\{\chi_\alpha^T(f),\chi_\alpha^T(f)^\dagger\}
=2\int d^3x\,|f(\mathbf x)|^2
\sum_{a,i}t_i^2Z_i^{a\dagger}Z_i^a.
\tag{11}
\]

Normalizing \(\chi\) by \(\sqrt{C_J}\) divides the right side by \(C_J\); it does not otherwise alter its scalar-amplitude content.

## Projection limitation

A transverse plane wave has \(k_i=0\) but \(|f|^2=1\). It removes \(\partial_iL\) from (5), while leaving (11) unchanged. The fermionic \(\chi\) already has antiperiodic thermal boundary conditions, so absence of a fermionic zero Matsubara mode does not remove static scalar constituents: a constant \(Z\) multiplying a nonstatic \(\psi\) still contributes to \(\chi\) and to its positive norm.

This norm can overestimate the transverse descendant. For example, in a commuting constant-scalar background, the corresponding derivative current contribution is longitudinal and can vanish at transverse momentum even while the \(Z\psi\) norm is nonzero. Hence a bound through (11) may demand more scalar control than the transverse current actually needs. An improved estimate would have to retain this cancellation in the supercharge action; it is not furnished by the anticommutator alone.

A signed screening difference with position weight \(w_Q(0)=0\) cancels the entire right side of (8). It thereby removes the positive equal-time norm estimate, rather than leaving a nonzero positive remainder that bounds the current correlator. Separated fermionic anticommutators vanish at equal time; their vanishing is not a bound on the separate Wightman orderings or on unequal-time descendants.

There is also a general positivity obstruction to canceling the singlet by a linear flavor projection. For a nonzero operator \(\chi_K\sim X^I K_{IA}\psi^A\), its CAR coefficient contains the positive matrix \(KK^\dagger\). R-symmetry averaging retains a singlet proportional to \(\operatorname{tr}KK^\dagger>0\). Including conjugate fermions adds another nonnegative matrix. Thus a positive norm of a nontrivial such descendant cannot eliminate the scalar singlet by linear flavor or spin projection alone.

## Thermal and continuum scope

The operator supersymmetry algebra survives in the underlying theory; the ordinary thermal Gibbs trace is not a supersymmetric vacuum expectation. In flat space \([H,Q]=0\) does not imply \(\langle\{Q,F\}\rangle_\beta=0\) for odd \(F\): ordinary trace cyclicity gives \(\langle\{Q,F\}\rangle_\beta=2\langle QF\rangle_\beta\), whenever the traces exist. The graded cancellation would belong to a supertrace, not the thermal state in the question. Therefore the vacuum equality of current-multiplet two-point functions cannot be used at finite temperature.

Equations (8)–(11) are exact at a canonical regulator with the displayed composite representatives. The bare positive \(S_6\) contains ultraviolet-divergent scalar fluctuations. It is not automatically the renormalized Konishi one-point function: composite renormalization can mix contact operators and the identity, and the singlet's interacting dimension is not its bare engineering dimension. Normal ordering or vacuum subtraction can remove a divergence but does not preserve the positive operator inequality without further work.

## Zeroth contact moment of the Ward defect

There is a useful cancellation for the ordinary-trace Ward defect, even though its unequal-time function need not vanish. Let \(q\) be one conserved flat-space supercharge component, put

\[
W=qq^\dagger-q^\dagger q,
\qquad
\Phi=\sum_{a,i}t_i^2Z_i^{a\dagger}Z_i^a,
\]

and assume a canonical regulator preserving the relevant supersymmetry, CPT, and the symmetries of the state. Since the thermal density matrix commutes with \(q\), ordinary trace cyclicity gives

\[
\langle W\rangle_\beta=0,
\qquad
\langle W\Phi\rangle_\beta
=\frac12\left\langle
\{q^\dagger,[\Phi,q]\}\right\rangle_\beta.
\tag{12}
\]

The second identity is obtained by expanding the four terms and moving \(q\) or \(q^\dagger\) around the trace; it does not assume a supersymmetric thermal state.

To evaluate its right side, use the real superfield with bottom \(\Phi=Z^\dagger t^2Z\). This superfield need not be linear. Its mixed chiral–antichiral variation still has the form (5), with a Hermitian vector component \(J^{(t^2)}_\mu\) and the derivative of \(\Phi\). Consequently, for the selected spin component,

\[
\langle W\Phi\rangle_\beta
=-\frac12\sigma^\mu_{\beta\dot\beta}
\left\langle J^{(t^2)}_\mu-i\partial_\mu\Phi\right\rangle_\beta
=0.
\tag{13}
\]

Stationarity and homogeneity kill the derivative; isotropy kills spatial vector one-points; CPT kills the remaining Hermitian vector density at zero chemical potential. Conservation of \(J^{(t^2)}\) is unnecessary. The chiral Konishi anomaly concerns other superfield components and does not permit a nonzero CPT-odd vector one-point here.

Equivalently, CPT exchanges a supercharge with its adjoint of the same component label in a standard spin basis and sends \(W\) to its negative. The scalar \(\Phi\) is CPT even. The expectation \(\langle W\Phi\rangle\) is real because \([\rho_\beta,W]=0\), giving the same cancellation as (13).

Combining (8) and (13), the regulated equal-time contact in

\[
F_W(t,\mathbf x)
=\left\langle W
\{\chi^T_\alpha(t,\mathbf x),
\chi^{T\dagger}_\alpha(0,\mathbf0)\}
\right\rangle_\beta
\]

vanishes at \(t=0\). Since \(\langle W\rangle=0\), this is also the connected contact statement. A static scalar singlet in the positive CAR norm does not therefore force a nonzero zeroth Ward-defect contact moment.

The ordering qualification is essential. Unlike \(t\), \(t^2\) has nonzero trace. A bare fermion density in \(J^{(t^2)}_0\) can carry an identity contact, and bosonic momentum ordering supplies related terms. They must be retained in the supersymmetric CPT-preserving definition; dropping one term can manufacture a spurious vector one-point. The cancellation does not identify the bare scalar contact with a finite renormalized Konishi expectation.

Nor does it prove an unregulated spectral sum rule. The ordinary integral of the signed Ward-defect density may fail to exist, and unequal-time contact distributions can require subtractions. Equation (13) fixes the consistently regulated equal-time moment; passing that moment through ultraviolet removal needs an additional convergence statement. In particular, it neither sets \(F_W(t)\) to zero for \(t\neq0\) nor restores the vacuum supersymmetric two-point identities in the thermal state.

### Full-time CPT parity

The same symmetries constrain the unequal-time defect. Retain its spin labels and Fourier transform only the spatial separation:

\[
F_{\beta;\alpha}(t,\mathbf k)
=\int d^3x\,e^{-i\mathbf k\cdot\mathbf x}
\left\langle W_\beta
\{\chi^T_\alpha(t,\mathbf x),\chi^{T\dagger}_\alpha(0)\}
\right\rangle_\beta.
\tag{14}
\]

Hermiticity, \([\rho_\beta,W_\beta]=0\), and translation invariance give

\[
F_{\beta;\alpha}(t,\mathbf k)^*
=F_{\beta;\alpha}(-t,\mathbf k).
\tag{15}
\]

CPT exchanges a left-handed spin component with its adjoint with the same component label in a standard spin basis. The adjoint already has the opposite angular-momentum weight; inserting an additional spin-label exchange would count that reversal twice. Its phase cancels between \(\chi\) and \(\chi^\dagger\), while \(W_\beta\mapsto-W_\beta\). Antiunitarity, followed by reordering the anticommutator and translating both insertions, yields

\[
F_{\beta;\alpha}(t,\mathbf k)^*
=-F_{\beta;\alpha}(t,-\mathbf k).
\tag{16}
\]

The momentum-even average \(F_{\mathrm{even}}(t,k_3)=[F(t,k_3)+F(t,-k_3)]/2\) is therefore pure imaginary and, by (15), odd in time. For the transverse choices \((\beta,\alpha)=(2,1)\) and \((1,2)\), a rotation by \(\pi\) about a transverse axis flips \(k_3\) and exchanges both spin components. Isotropy makes the opposite-spin average at fixed \(k_3\) equal to this momentum-even average. The precise consequence is

\[
\boxed{F_{\mathrm{even}}(t,k_3)^*=-F_{\mathrm{even}}(t,k_3),\qquad
F_{\mathrm{even}}(-t,k_3)=-F_{\mathrm{even}}(t,k_3).}
\tag{17}
\]

Equivalently, this average has a real spectral transform odd in \(\omega\). The individual directed channel instead obeys \(F(-t,k_3)=-F(t,-k_3)\), or \(w(\omega,k_3)=-w(-\omega,-k_3)\). Its even-time, odd-momentum part need not vanish. At \(k_3=0\), (17) applies to either channel. These are symmetry statements about a signed defect; they supply no positivity or magnitude estimate.

Odd imaginary contact distributions such as \(i\delta'(t)\) and higher odd derivatives are compatible with (17). Hence a symmetric frequency-cutoff zeroth moment vanishes for that averaged channel, but absolute convergence of that moment and higher-moment sum rules still require ultraviolet information. The parity result does not eliminate the unequal-time Ward defect.

The [thermal pairing calculation](thermal-susy-pairing.md), equations (10e)–(10h), supplies a compatible nonzero insertion for a conserved Hermitian charge \(R\): if \([R,q]=rq\) and \(h=\{q,q^\dagger\}\), then \(\langle WR\rangle=r\langle h\rangle/2\). The selected flavor generator \(T\) is neutral on \(Q^4\), whereas other R-generators contribute. The subsequent [protected-exchange calculation](current-protected-exchange.md) evaluates their actual OPE projection, including the spatial pressure insertion. For \((\beta,\alpha)=(2,1)\), it gives the nonlocal protected resolvent coefficient \(\epsilon(3k^2-\Omega^2-4i\Omega k)/[18(\Omega^2+k^2)^2]\), and in particular \(-\epsilon/(18\Omega^2)\) at \(k=0\). This is a protected Wilson coefficient, not the complete finite-frequency Ward defect. It also supplies the explicit directed-channel correction to the earlier parity claim.

The established gain is an explicit superdescendant for the actual selected current, a precise diagnosis of its positive contact norm, and the regulated contact and full-time parity cancellations above. A useful continuation estimate still needs controlled renormalized unequal-time supercharge identities, a bound retaining the transverse cancellation, or independent scalar/contact control. None is obtained by assuming thermal supersymmetry or by dropping the singlet in (10).
