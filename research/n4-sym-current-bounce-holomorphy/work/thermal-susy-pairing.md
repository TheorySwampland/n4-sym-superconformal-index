# Thermal supersymmetry pairing and the current resolvent

## Result

Ordinary Gibbs pairing does not turn every supersymmetric current matrix element into an energy-difference factor. There is an exact thermal Ward identity with a connected error, however. First consider the auxiliary time-translation algebra

\[
q^2=0,\qquad \{q,q^\dagger\}=H,\qquad
\chi=[q,C],\qquad C=C^\dagger,
\qquad K=\{q^\dagger,\chi\},
\]

put \(W=[q,q^\dagger]\). Then

\[
\boxed{
\langle[K(t),K^\dagger]\rangle_\beta
=i\partial_t\langle\{\chi(t),\chi^\dagger\}\rangle_\beta
+2\langle W\{\chi(t),\chi^\dagger\}\rangle_\beta.}
\tag{1}
\]

Here \(\langle W\rangle_\beta=0\), so the last term is already connected. Its mean cancels under supermultiplet pairing; its correlation with the fermionic anticommutator need not cancel.

Keeping the spectral resolvent turns (1) into a contact-cancelled three-momentum identity. It leaves a fermionic resolvent and this connected Ward error, with the scalar-descendant term retained whenever required by the component projection. The identity is exact for a regulated Hamiltonian satisfying the displayed algebra and having a finite Gibbs trace. The actual transverse SYM spinor component has a supercharge square proportional to \(H\pm P_3\), so its momentum term must also be retained, as derived below. None of these identities yet bounds the remaining terms in the SYM plasma.

## Algebra and ordinary trace

All operator products below are first understood in a regulated system satisfying the stated conserved-supercharge algebra, with a finite trace and sufficient thermal moments. The state is \(\rho_\beta=e^{-\beta H}/Z\), without a fermion-parity insertion. These are flat-space Poincaré-supercharge identities, or identities for boundary conditions and a cutoff preserving that algebra. They are not asserted to hold unchanged at finite radius in the problem's canonical \(S^3_R\) prescription: conformal supercharges there can satisfy \([H,Q]=O(R^{-1})Q\). Applying the formulas to that prescription requires tracking the curvature and boundary terms through the flat limit.

Nilpotence implies

\[
\{q,\chi\}=0,\qquad
K-K^\dagger=[H,C],\qquad
[W,H]=0,\qquad W^2=H^2.
\tag{2}
\]

Because \(q\) commutes with \(\rho_\beta\), cyclicity gives

\[
\langle W\rangle_\beta
=\operatorname{Tr}\rho_\beta(qq^\dagger-q^\dagger q)=0.
\]

Expanding the two sides of (1), using \(q\chi=-\chi q\), \(q^\dagger\chi^\dagger=-\chi^\dagger q^\dagger\), and cyclicity proves it directly. No graded trace or supersymmetric thermal state is used.

There is also a useful local form of the error:

\[
\boxed{
\langle W\{\chi(t),\chi^\dagger\}\rangle_\beta
=\langle q^\dagger[\chi(t),K^\dagger]\rangle_\beta.}
\tag{3}
\]

For local fields, the commutator in (3) vanishes at spacelike separation: one operator is odd and the other even. Thus the Ward-error kernel has causal support, although its global-supercharge insertion still needs an interacting estimate. Equation (3) does not make its spectral measure positive.

## Non-Hermitian spectral pairing

Use the real-time Fourier convention \(\int dt\,e^{i\omega t}\). Define

\[
s_\chi(\omega)=\int dt\,e^{i\omega t}
\langle\{\chi(t),\chi^\dagger\}\rangle_\beta,
\qquad
w_\chi(\omega)=\int dt\,e^{i\omega t}
\langle W\{\chi(t),\chi^\dagger\}\rangle_\beta.
\]

The measure \(s_\chi\) is nonnegative on the full real axis, but need not be even. The measure \(w_\chi\) is signed. Equation (1) gives

\[
\rho_{KK^\dagger}(\omega)
=\omega s_\chi(\omega)+2w_\chi(\omega).
\tag{4}
\]

To state a real positive susceptibility without assuming that \(K\) is Hermitian, set

\[
K_R=\frac{K+K^\dagger}{2},\qquad
K_I=\frac{K-K^\dagger}{2i},\qquad
\mathfrak X_K(i\Omega)
=\chi_{K_R}(i\Omega)+\chi_{K_I}(i\Omega).
\]

Equivalently, \(\mathfrak X_K=(G_{KK^\dagger}+G_{K^\dagger K})/2\). For real \(\Omega=2\pi nT\neq0\), define the even and odd parts

\[
s_+(\omega)=\frac{s_\chi(\omega)+s_\chi(-\omega)}2,
\qquad
w_-(\omega)=\frac{w_\chi(\omega)-w_\chi(-\omega)}2.
\]

The paired bosonic commutator density is \(\omega s_+(\omega)+2w_-(\omega)\). Hence

\[
\mathfrak X_K(i\Omega)
=\int_0^\infty\frac{d\omega}{\pi}
\frac{\omega^2s_+(\omega)}{\omega^2+\Omega^2}
+\mathcal E_W(\Omega),
\qquad
\mathcal E_W(\Omega)
=2\int_0^\infty\frac{d\omega}{\pi}
\frac{\omega w_-(\omega)}{\omega^2+\Omega^2}.
\tag{5}
\]

Zero-frequency atoms are included with the usual half-line convention. In particular, the first term in (5) is nonnegative and at most

\[
A_\chi:=\langle\{\chi,\chi^\dagger\}\rangle_\beta.
\]

The elementary total-variation bound \(|W|=H\) gives

\[
\boxed{
|\mathcal E_W(\Omega)|
\leq\frac{\langle H\{\chi,\chi^\dagger\}\rangle_\beta}{|\Omega|}.}
\tag{6}
\]

To see the factors, the total variation of \(w_\chi\), with measure \(d\omega/(2\pi)\), is bounded by \(\langle H\{\chi,\chi^\dagger\}\rangle\). Taking the odd part cannot increase this norm, and \(2\omega/(\omega^2+\Omega^2)\leq1/|\Omega|\). This is an explicit bound, but can lose both color and volume scaling.

For the Hermitian component \(J=K_R\), equation (2) also gives an exact scalar subtraction:

\[
\boxed{
\chi_J(i\Omega)
=\mathfrak X_K(i\Omega)
-\frac14\left[D_C-\Omega^2\chi_C(i\Omega)\right],
\qquad
D_C=\langle[C,[H,C]]\rangle_\beta.}
\tag{7}
\]

The bracket is nonnegative: it is the susceptibility of \(i[H,C]\). It cannot be omitted from an equality for a generic one-supercharge Hermitian component.

## Contact-cancelled spatial difference

Introduce the positive fermionic spectral resolvent

\[
R_\chi(\Omega,k)
=\int_0^\infty\frac{d\omega}{\pi}
\frac{s_+(\omega,k)}{\omega^2+\Omega^2}.
\]

Using \(\omega^2/(\omega^2+\Omega^2)=1-\Omega^2/(\omega^2+\Omega^2)\) in (5) gives the exact regulated identity

\[
\boxed{
\mathfrak X_K(i\Omega,k)
=A_\chi(k)-\Omega^2R_\chi(\Omega,k)
+\mathcal E_W(\Omega,k).}
\tag{8}
\]

For a momentum mode, the displayed pairing means the operator and adjoint momentum mode, or equivalently its properly normalized real sine and cosine components. The same convention must be used in each term.

Let \(\Delta_Q f=f(0)-2f(Q)+f(\sqrt2Q)\), with all three momenta transverse to the current polarization. Whenever the equal-time anticommutator contact \(A_\chi(k)\) is affine in \(k^2\),

\[
\boxed{
\Delta_Q\mathfrak X_K(i\Omega)
=-\Omega^2\Delta_QR_\chi(\Omega)
+\Delta_Q\mathcal E_W(\Omega).}
\tag{9}
\]

For a local canonical predecessor of the form scalar times fermion, \(\chi\sim X\theta\), the equal-time CAR collapse its anticommutator to a local scalar-quadratic operator. Its momentum-paired expectation is independent of \(k\), so this contact cancels before its potentially divergent coefficient is estimated. A conserved point-split regulator must retain its actual contact expression; the cancellation cannot be imposed on additional regulator terms without checking them.

For the generic Hermitian component in (7), the complete difference is instead

\[
\Delta_Q\chi_J
=-\Omega^2\Delta_QR_\chi
+\Delta_Q\mathcal E_W
-\frac14\Delta_QD_C
+\frac{\Omega^2}{4}\Delta_Q\chi_C.
\tag{10}
\]

If \(D_C\) is also an affine contact, its term cancels. A transverse Lorentz-component Ward identity can remove a spatial derivative of \(C\); that component contraction must be checked explicitly before identifying its response with (9). The one-supercharge algebra \(\{q,q^\dagger\}=H\) by itself gives the time-descendant term (7), not its removal.

Although \(R_\chi\geq0\) as a physical-frequency spectral integral, its evaluation at a bosonic \(\Omega\) is not a physical fermionic Matsubara mode. No positive spatial KK measure, compact-frequency screening gap, or sign for \(\Delta_QR_\chi\) is inferred. Likewise \(\Delta_Q\mathcal E_W\) is signed. Equations (9)–(10) specify the remaining resolved connected input rather than providing it. Their continuum use requires existence and control of the displayed combinations, with the canonical contacts carried throughout.

## General conserved supercharge square

For the finite-momentum application, let \(q\) commute with the thermal Hamiltonian \(H\), but write

\[
h:=\{q,q^\dagger\}=aH+bP_3,
\qquad W=[q,q^\dagger],
\qquad \{q,\chi\}=0,
\qquad K=\{q^\dagger,\chi\}.
\]

The closed \(\chi\) need not be generated by the same spinor component \(q\). One still has \(W^2=h^2\) and \(\langle W\rangle_\beta=0\), since \(q\) commutes with the Gibbs weight. The exact Ward relation now reads

\[
\langle[K(t),K^\dagger]\rangle
=-\langle\{[h,\chi(t)],\chi^\dagger\}\rangle
+2\langle W\{\chi(t),\chi^\dagger\}\rangle.
\tag{10a}
\]

Define the transferred momentum on a matrix element \(\chi_{nm}\) by \(k=p_m-p_n\), and its positive-frequency variable by \(\omega=E_m-E_n\). This fixes all Fourier signs. Equation (10a) gives

\[
\boxed{
\rho_{KK^\dagger}(\omega,k)
=(a\omega+bk)s_\chi(\omega,k)+2w_\chi(\omega,k).}
\tag{10b}
\]

Besides \(s_+\), introduce \(s_-=[s_\chi(\omega,k)-s_\chi(-\omega,k)]/2\) and the signed resolvent

\[
P_\chi(\Omega,k)
=\int_0^\infty\frac{d\omega}{\pi}
\frac{\omega s_-(\omega,k)}{\omega^2+\Omega^2}.
\]

Hermitian-component pairing then gives

\[
\boxed{
\mathfrak X_K(i\Omega,k)
=a\bigl[A_\chi(k)-\Omega^2R_\chi(\Omega,k)\bigr]
+bkP_\chi(\Omega,k)+\mathcal E_W(\Omega,k).}
\tag{10c}
\]

When the CAR contact cancels, its three-momentum difference is

\[
\boxed{
\Delta_Q\mathfrak X_K
=-a\Omega^2\Delta_QR_\chi
+b\Delta_Q[kP_\chi]
+\Delta_Q\mathcal E_W.}
\tag{10d}
\]

The local form (3) of the error remains valid. The absolute bound (6) has \(H\) replaced by \(h\). Individual predecessor resolvents can still have ultraviolet contact divergences; it is the regulated combination in (10d), or its justified contact-free limit, that is relevant.

For the proposed \(\mathcal N=1\) flavor-linear-multiplet extraction inside \(\mathcal N=4\) SYM, take momentum along \(x_3\), a closed spinor component \(\chi_\alpha\), and the other spinor supercharge component \(q=Q^4_\beta\), \(\alpha\neq\beta\). Its anticommutator can select \(J_1\pm iJ_2\); the associated transverse scalar derivative vanishes at \(k_1=k_2=0\). But the supercharge algebra is \(h=2(H\pm P_3)\), with the fixed component normalizations retained. Thus its directed Ward multiplier is \(2(\omega\pm k_3)\), not \(\omega\).

The vacuum spinor spectral tensor already shows why the momentum term is essential. The corresponding diagonal predecessor density is proportional to \(\operatorname{sgn}(\omega)(\omega\mp k)\theta(\omega^2-k^2)\). Multiplication by \(\omega\pm k\) produces the transverse-current factor \(\operatorname{sgn}(\omega)(\omega^2-k^2)\theta(\omega^2-k^2)\). Both opposite spinor choices give the same \(-k^2\) contribution. Thus spatial reflection or summing those choices does not remove the \(bkP_\chi\) term in (10d).

## Conserved charge insertion

There is a further exact input for selected local operators in the Ward-error OPE. For any even operator \(B\) with the required trace-class products, ordinary cyclicity and \([\rho_\beta,q]=0\) imply

\[
\boxed{\langle WB\rangle_\beta
=\langle q^\dagger[B,q]\rangle_\beta.}
\tag{10e}
\]

Indeed, \(\operatorname{Tr}\rho qq^\dagger B=\operatorname{Tr}\rho q^\dagger Bq\); subtract the \(q^\dagger qB\) term. Let \(R\) be a conserved Hermitian bosonic R-charge, with \([R,q]=r q\) and \([\rho_\beta,R]=0\). Then the sign and normalization are

\[
\boxed{
\langle WR\rangle_\beta
=r\langle q^\dagger q\rangle_\beta
=\frac r2\langle h\rangle_\beta.}
\tag{10f}
\]

In contrast, \([H,q]=[P_i,q]=0\) gives

\[
\langle WH\rangle_\beta
=\langle WP_i\rangle_\beta=0.
\tag{10g}
\]

For the unnormalized Noether density \(R=\int_Vd^3x\,J^R_0(x)\), translation invariance and a justified spatial integral give

\[
\boxed{
\langle WJ^R_0(x)\rangle_\beta
=\frac r{2V}\langle h\rangle_\beta.}
\tag{10h}
\]

Thus in the rest state, with \(\epsilon=\langle H\rangle/V\), the actual square \(h=2(H\pm P_3)\) gives \(\langle WJ^R_0\rangle=r\epsilon\). Rescaling the charge so that \(h=H\pm P_3\) instead gives \(r\epsilon/2\). The selected generator \(T=\tfrac12\operatorname{diag}(1,-1,0,0)\) is neutral on \(q=Q^4_\beta\), so its \(r\) and this density insertion vanish. Other R-generators can charge that supercharge and have the nonzero value in (10h).

The stress-density insertion also follows locally: translation invariance and \(P_\mu=\int_VT_{0\mu}\) imply \(\langle WT_{0\mu}(x)\rangle=0\). Extending this to \(T_{ij}\) requires an additional tensor argument, not just (10g). A fixed Weyl-supercharge bilinear \(W\) transforms under spatial rotations as spin zero plus spin one. In an isotropic state its spin-one part cannot pair with the symmetric rank-two \(T_{ij}\), while its scalar part can only give \(A\delta_{ij}\). The flat-space traceless stress-tensor identity then gives \(3A=\langle WT_{00}\rangle=0\). Under these assumptions,

\[
\langle WT_{\mu\nu}(x)\rangle_\beta=0.
\tag{10i}
\]

These statements require the \(W\)-inserted local products and their thermodynamic limit to exist, or the equivalent conserved-charge Ward identities. Existence of the ordinary local Gibbs limit alone does not establish those global-charge insertions, and the finite-\(S^3_R\) qualification above still applies.

Equations (10h)–(10i) provide exact one-point inputs for an OPE of \(\{\chi(t,x),\chi^\dagger(0)\}\) inside the Ward error. An R-current exchange can therefore carry a known energy-density insertion even though the stress insertion vanishes. [The subsequent protected exchange calculation](current-protected-exchange.md) evaluates its actual Wilson coefficient, R-generator sum, transverse contraction and the essential spatial-pressure insertion. It finds a nonzero protected term, independently matched in [the spinor-stress calculation](spinor-current-stress.md). This additional component calculation, rather than the charge algebra alone, supplies that result. The full Ward-error remainder remains unbounded.

## Exact supermultiplet weight

For comparison, take a Hermitian odd supercharge \(Q\) with \(Q^2=H\), and an odd Hermitian \(\eta\). Put \(J_Q=\{Q,\eta\}\). At positive energies \(E<F\), choose paired bases with \(Q_E=\sqrt E\,\sigma_x\). Write

\[
\eta_{EF}=\begin{pmatrix}0&A\\B&0\end{pmatrix},
\qquad U=\frac{A+B}{\sqrt2},\quad V=\frac{A-B}{\sqrt2}.
\]

The exact squared matrix-element sums are

\[
\begin{aligned}
S_\eta&=\|U\|_{\rm HS}^2+\|V\|_{\rm HS}^2,\\
S_J&=(\sqrt E+\sqrt F)^2\|U\|_{\rm HS}^2
+(\sqrt F-\sqrt E)^2\|V\|_{\rm HS}^2.
\end{aligned}
\tag{11}
\]

With \(p_E=e^{-\beta E}/Z\) per state and \(\Delta=F-E\), the nonzero bosonic susceptibility is

\[
\chi_{J_Q}(i\Omega)
=2\sum_{E<F}
\frac{\Delta\tanh(\beta\Delta/2)}{\Delta^2+\Omega^2}
(p_E+p_F)S_J.
\tag{12}
\]

Thus KMS supplies the displayed hyperbolic tangent but leaves both branches of (11). The exact vacuum-plus-error decomposition is

\[
S_J=\Delta S_\eta+\mathcal R_{EF},
\quad
\mathcal R_{EF}=2ES_\eta+4\sqrt{EF}\,\operatorname{ReTr}(A^\dagger B),
\quad
|\mathcal R_{EF}|\leq2(E+\sqrt{EF})S_\eta.
\tag{13}
\]

The error vanishes for transitions from a zero-energy vacuum; it need not vanish between thermally occupied states.

For complex nilpotent \(q\), the sometimes useful \((E+F)\|\chi_{EF}\|^2\) formula is not universal. In bases adapted to \(\operatorname{ran}q\oplus\operatorname{ran}q^\dagger\), a general closed block has the form

\[
\chi_{EF}=\begin{pmatrix}\sqrt E\,V&B\\0&-\sqrt F\,V\end{pmatrix},
\quad
K_{EF}=\begin{pmatrix}\sqrt F\,B&0\\(E-F)V&\sqrt E\,B\end{pmatrix}.
\]

Consequently

\[
\|\chi_{EF}\|^2=\|B\|^2+(E+F)\|V\|^2,
\qquad
\|K_{EF}\|^2=(E+F)\|B\|^2+(E-F)^2\|V\|^2.
\tag{14}
\]

The second channel can cancel a common energy. In a many-body system the orientation of a nilpotent-charge doublet need not coincide globally with physical fermion parity. Excluding that channel would incorrectly exclude spectator cancellation.

## Shortened finite-dimensional calibration

An exact same-orientation example shows that closure and a Hermitian bottom component still permit the energy-sum branch. Let

\[
E=M>0,\quad F=M+\Delta,\quad \Delta>0,
\quad R=\operatorname{diag}(\sqrt E,\sqrt F),
\quad a=\sqrt E+\sqrt F.
\]

On two supersymmetric doublets, use the energy-label Pauli matrix \(\tau_x\), parity basis \((b,f)\), \(\sigma_z=\operatorname{diag}(1,-1)\), and \(\sigma_-=|f\rangle\langle b|\). Set

\[
H=R^2\otimes1,
\qquad q=R\otimes\sigma_-,
\qquad C=\frac c a\tau_x\otimes\sigma_z.
\]

Then all the following identities hold exactly:

\[
\chi=[q,C]=c\tau_x\otimes\sigma_-,
\qquad \{q,\chi\}=0,
\qquad \{\chi,\chi^\dagger\}=c^2\mathbf1,
\]

\[
K-K^\dagger=[H,C],
\qquad J=\frac{K+K^\dagger}{2}
=\frac{ca}{2}\tau_x\otimes1.
\tag{15}
\]

The ordinary Gibbs anticommutator spectrum is independent of \(M\) and \(\beta\):

\[
\langle\{\chi(t),\chi^\dagger\}\rangle_\beta
=c^2\cos(\Delta t).
\]

Nevertheless

\[
\boxed{
\chi_J(i\Omega)
=\frac{c^2a^2}{2}
\frac{\Delta\tanh(\beta\Delta/2)}{\Delta^2+\Omega^2}.}
\tag{16}
\]

At fixed \(\Delta,\beta,\Omega\), this grows linearly with \(M\), although \(\|\chi\|=|c|\) and \(\|C\|=|c|/a\) remain bounded. The removed derivative has norm \(|c|(\sqrt F-\sqrt E)/2\); its relative size tends to zero. A central equal-time anticommutator alone does not remove the Ward error: the anticommutator as an operator at unequal times is not central.

This four-state model has no zero-energy supersymmetric vacuum. If one wants such a vacuum while testing the algebraic claim, add one zero-energy singlet and \(g(M)=\lceil e^{\beta_0M}\rceil\) identical copies of the doublet pair, with the displayed operators zero on the singlet. At the fixed temperature \(\beta_0^{-1}\), the excited-sector Gibbs weight tends to a nonzero constant, \(\{\chi,\chi^\dagger\}\leq c^2\mathbf1\), and (16) still grows as \(M\). This extension uses growing degeneracy and a global operator. Neither version is a local SYM model or a counterexample to the specified plasma.

## Solvable oscillator control

There is also a calibration where the retained resolvent controls a nonzero thermal error. Let

\[
H=m(a^\dagger a+f^\dagger f),\qquad
q=\sqrt m\,a^\dagger f.
\]

For \(C=-(a+a^\dagger)/\sqrt m\), one has \(\chi=f\), \(K=\sqrt m\,a\), and the anticommutator at unequal times is a multiple of the identity. The Ward error in (1) therefore vanishes at every temperature.

For \(C=-(a^2+a^{\dagger2})/(2\sqrt m)\), instead

\[
\chi=af,\qquad K=\sqrt m\,a^2,
\qquad J=\frac{\sqrt m}{2}(a^2+a^{\dagger2}).
\]

Writing \(n_B=(e^{\beta m}-1)^{-1}\), \(n_F=(e^{\beta m}+1)^{-1}\), the anticommutator and Ward-error spectral measures are

\[
s_\chi(\omega)=2\pi(n_B+1-n_F)\delta(\omega-2m),
\qquad
2w_\chi(\omega)=4\pi m(n_B+n_F)\delta(\omega-2m).
\]

The error is nonzero, but the exact susceptibility obeys

\[
\boxed{
\chi_J(i\Omega_n)
=\frac{2m^2\coth(\beta m/2)}{4m^2+\Omega_n^2}
\leq\frac12,\qquad n\neq0.}
\tag{17}
\]

For the bound, put \(y=\beta m\) and use \(2y^2/(e^y-1)\leq4<\pi^2n^2\); the first inequality follows from \(e^y-1\geq y^2/2\). This is uniform in \(m\) and \(T\). It demonstrates a possible mechanism, not a bound for an arbitrary interacting multiplet.

## Locality and scaling

For independent graded subsystems,

\[
q=q_A\otimes1+P_A\otimes q_B,
\qquad C=C_A\otimes1,
\qquad H=H_A\otimes1+1\otimes H_B,
\]

where \(P_A\) is subsystem fermion parity. Since \(C_A\) is even and \(\chi_A=[q_A,C_A]\) odd,

\[
\chi=\chi_A\otimes1,
\qquad K=K_A\otimes1,
\qquad J=J_A\otimes1.
\]

Spectator energy cancels exactly. This cancellation is retained in (1), (8), and (14), and is lost when the error is replaced by the absolute-energy bound (6).

For example, if a regulated extensive predecessor has \(\langle\{\chi,\chi^\dagger\}\rangle=O(d_AV)\) and total thermal energy \(O(d_AV)\), the right side of (6) can be only \(O(d_A^2V^2)\). Dividing an integrated current covariance by \(C_JV=O(d_AV)\) does not repair that estimate. A local connected Ward-error bound could avoid this loss, but it is an additional interaction statement; \(\langle W\rangle=0\) alone does not imply it.

The algebraic counterexample (16), the controlled oscillator (17), and exact spectator cancellation delimit what pairing supplies. For the transverse SYM application, the next specific input is control of the contact-cancelled fermionic/scalar resolvent and the connected causal kernel (3), with the actual Lorentz and R-symmetry component contraction retained. No uniform-in-\(N\) estimate of that input is established here.
