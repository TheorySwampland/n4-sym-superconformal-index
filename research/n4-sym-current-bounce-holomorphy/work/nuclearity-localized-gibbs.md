# Nuclearity and a finite-energy local preparation

Ordinary energy nuclearity can control an actual localized Gibbs construction once one finite-energy split product vector is supplied. The construction uses the Hamiltonian obtained by restricting the physical energy quadratic form to a split-localized subspace. Its Gibbs states have finite physical energy, and its finite-energy spectral projections give explicit completely positive preparation channels.

This improves the conditional route in [interacting split preparation](interacting-split-preparation.md): for this constructed family, an entire energy-weighted split trace is replaced by ordinary nuclearity and the energy of one split vector. The resulting Gibbs state is not identified with the prescribed homogeneous thermal state. At interacting coupling, neither the required rank-uniform split-vector energy nor a thermal occupation-tail estimate has been established here.

## Nuclearity input and split subspace

Use the physical gauge-invariant net, its vacuum Hilbert space \(\mathcal H\), vacuum \(\Omega\), and positive Minkowski Hamiltonian \(H\). Fix a standard split inclusion

\[
M_a\subset F_W\subset M_b,\qquad0<a<b,
\]

with the standard split unitary and localization isometry

\[
Wxy'W^*=x\otimes y',\qquad
L\psi=W^*(\psi\otimes\Omega),
\quad x\in M_a,\quad y'\in M_b'.
\tag{1}
\]

Set

\[
P=LL^*,\qquad\eta=L\Omega.
\tag{2}
\]

Then \(P\mathcal H=\overline{M_a\eta}\), and for any \(\xi,\zeta\in P\mathcal H\),

\[
\langle\xi,y'\zeta\rangle
=\omega_0(y')\langle\xi,\zeta\rangle,
\qquad y'\in M_b'.
\tag{3}
\]

Every unit vector in this entire linear subspace agrees with vacuum on the outer commutant. Therefore every density matrix supported there has a decomposition into individually localized pure vectors.

The ordinary energy-nuclearity map is

\[
\Theta_{t,b}:M_b\longrightarrow\mathcal H,
\qquad A\longmapsto e^{-tH}A\Omega,
\qquad \nu_b(t)=\|\Theta_{t,b}\|_1.
\tag{4}
\]

The norm in (4) is the Banach-space nuclear norm. Its rank and coupling dependence is left explicit. A quantitative hypothesis useful below is

\[
\log\nu_{b,N,\lambda}(t)
\leq c_\lambda d_A(b/t)^3,
\qquad d_A=N^2-1,
\tag{5}
\]

at the time scales used, with continuum constants. Equation (5) is an interacting input, not a consequence asserted from the exact central charge or planar spectral data.

There is an exact conversion from (4) to a heat trace on the localized subspace. Choose an orthonormal basis \(\xi_i\) of \(P\mathcal H\). The commutant localization criterion supplies isometries \(v_i\in M_b\) with \(v_i\Omega=\xi_i\). Equation (3), first on vectors \(y'\Omega\) and then by density, gives

\[
v_i^*v_j=\delta_{ij}\mathbf1.
\]

Consequently \(V:\ell^2\to M_b\), \(V(c)=\sum_i c_iv_i\), is an isometry in operator norm. Composing it with \(\Theta_{t,b}\) gives a nuclear map between Hilbert spaces, hence a trace-class operator with trace norm at most \(\nu_b(t)\). Its columns are \(e^{-tH}\xi_i\). Thus

\[
\boxed{
M_P(s):=\operatorname{Tr}(Pe^{-sH}P)
=\|e^{-sH/2}P\|_2^2
\leq\nu_b(s/2)^2.}
\tag{6}
\]

The square and the half-time argument in (6) are retained. A bound by \(\nu_b(s)\) does not follow from this argument. All isometries are in the physical observable algebra; no color or spatial Hilbert-space factorization is used.

## One finite-energy split vector gives a dense form domain

Assume in addition

\[
e_\eta:=\|H^{1/2}\eta\|^2<\infty.
\tag{7}
\]

This one-vector assumption supplies energy regularity that (6) alone does not contain. Assume the usual inner continuity of the net, so smaller double-cone algebras generate \(M_a\).

For \(A\in M_c\), \(c<a\), choose \(f\in C_c^\infty(\mathbb R)\) with time support small enough that every time translate of \(O_c\) used lies in \(O_a\), and set

\[
A_f=\int f(t)\,\alpha_t(A)\,dt\in M_a.
\]

This bounded operator is norm differentiable under time translation, with

\[
\|\delta A_f\|\leq\|A\|\,\|f'\|_1.
\]

For the positive energy form \(q_H\), the spectral theorem gives

\[
q_H[\psi]
=\frac1\pi\int_0^\infty
\frac{\|(e^{itH}-1)\psi\|^2}{t^2}\,dt.
\]

Using \(e^{itH}A_f\eta=\alpha_t(A_f)e^{itH}\eta\) and
\(\|\alpha_t(A_f)-A_f\|\leq\min(2\|A_f\|,t\|\delta A_f\|)\), Minkowski's inequality gives the explicit estimate

\[
\boxed{
\sqrt{q_H[A_f\eta]}
\leq\|A_f\|\sqrt{e_\eta}
+\frac2{\sqrt\pi}
\sqrt{\|A_f\|\,\|\delta A_f\|}.}
\tag{8}
\]

Inner continuity, bounded strong approximation, and time-smearing approximate identities show that such \(A_f\eta\) span a Hilbert-dense subset of \(P\mathcal H\). Therefore

\[
\operatorname{Dom}H^{1/2}\cap P\mathcal H
\]

is dense in \(P\mathcal H\). The restriction of the closed positive form of \(H\) to this closed subspace is closed. Let \(h_P\) be its associated positive self-adjoint operator. By definition,

\[
\|h_P^{1/2}\psi\|^2
=\|H^{1/2}\psi\|^2,
\qquad \psi\in\operatorname{Dom}H^{1/2}\cap P\mathcal H.
\tag{9}
\]

It is important to use this form Hamiltonian, rather than assuming that the formal operator \(PHP\) has a sufficient operator domain. Matrix elements of the form are directly specified by

\[
\mathfrak h_P[A_f\eta,B_g\eta]
=\langle H^{1/2}A_f\eta,H^{1/2}B_g\eta\rangle.
\tag{10}
\]

No assertion that the displayed dense set is already a form core is needed; \(h_P\) is defined by the full closed restriction.

## Trace and physical-energy bound

The trace compression inequality yields

\[
\boxed{
Z_P(s):=\operatorname{Tr}_{P\mathcal H}e^{-sh_P}
\leq M_P(s)\leq\nu_b(s/2)^2.}
\tag{11}
\]

A direct justification also handles the spectral domain issue. For any orthonormal family in the spectral subspace \(h_P\leq E\), scalar Jensen's inequality gives

\[
\langle\psi,e^{-sH}\psi\rangle
\geq e^{-s\langle\psi,H\psi\rangle}
\geq e^{-sE}.
\]

Summing and using (6) proves

\[
\operatorname{rank}\mathbf1_{[0,E]}(h_P)
\leq e^{sE}\nu_b(s/2)^2.
\tag{12}
\]

Thus \(h_P\) has finite-dimensional bounded-energy subspaces. Apply Jensen to its eigenbasis and sum to obtain (11).

Define the normalized localized Gibbs density, embedded in the physical Hilbert space, by

\[
\tau_{\beta,P}=\frac{e^{-\beta h_P}}{Z_P(\beta)}.
\tag{13}
\]

All its pure eigenvector components satisfy (3), and (9) identifies its actual Minkowski energy with \(-\partial_\beta\log Z_P\). The split subspace need not contain \(\Omega\), so \(Z_P(\beta)\geq1\) would be unjustified. Instead the seed gives

\[
Z_P(\beta)\geq\langle\eta,e^{-\beta h_P}\eta\rangle
\geq e^{-\beta e_\eta}.
\]

Convexity of \(\log Z_P\) and (11) therefore imply

\[
\boxed{
\operatorname{Tr}(H\tau_{\beta,P})
=\operatorname{Tr}(h_P\tau_{\beta,P})
\leq2e_\eta+\frac4\beta\log\nu_b(\beta/4).}
\tag{14}
\]

Suppose the seed and nuclearity obey, at fixed positive collar,

\[
e_{\eta,N,\lambda}
\leq\frac{\kappa_\lambda(a/b)}b\,d_A
\quad\text{and}\quad (5).
\tag{15}
\]

Then (14) becomes the explicit bound

\[
\operatorname{Tr}(H\tau_{\beta,P})
\leq d_A\left[
\frac{2\kappa_\lambda(a/b)}b
+256c_\lambda\frac{b^3}{\beta^4}\right].
\tag{16}
\]

Applying the localized-vector entropy bound of [Longo, Theorem 3.2](https://arxiv.org/html/2409.14408) to its pure components and using convexity gives

\[
\boxed{
S_{M_a}(\tau_{\beta,P}\Vert\omega_0)
\leq d_A\left[
4\pi\kappa_\lambda(a/b)
+512\pi c_\lambda(b/\beta)^4\right].}
\tag{17}
\]

This is an actual sufficient quantitative construction for the stated Gibbs family. Its physical energy and entropy bounds do not assume an energy-weighted split trace for that family.

## Constructive finite-energy preparation channel

The spectral projections of \(h_P\) give a regularized preparation for any normal reduced state, not only (13). Start with the exterior-discarding reset from the companion note:

\[
\rho_{\mathrm L}=\operatorname{Tr}_2(W\rho W^*),
\qquad \tau=L\rho_{\mathrm L}L^*.
\]

Its inner restriction equals that of \(\rho\). The same definition uses a locally normal state's density on the type-I split factor when no global density exists. Set

\[
Q_E=\mathbf1_{[0,E]}(h_P),\qquad
\varepsilon_E(\tau)=\operatorname{Tr}((P-Q_E)\tau),
\]

and define

\[
\boxed{
\mathcal C_E(\tau)
=Q_E\tau Q_E
+\varepsilon_E(\tau)|\eta\rangle\langle\eta|.}
\tag{18}
\]

This is completely positive and trace preserving on states supported in \(P\mathcal H\). In an eigenbasis \(\phi_j\) of \(h_P\), its Kraus operators are \(Q_E\) and \(|\eta\rangle\langle\phi_j|\) for eigenvalues above \(E\). They give explicit matrix elements, preserve exact vacuum exterior localization, and obey

\[
\operatorname{Tr}(H\mathcal C_E(\tau))
\leq E+\varepsilon_E(\tau)e_\eta,
\tag{19}
\]

\[
\|\mathcal C_E(\tau)-\tau\|_1
\leq2\sqrt{\varepsilon_E(\tau)}+\varepsilon_E(\tau),
\tag{20}
\]

\[
\operatorname{rank}\mathcal C_E(\tau)
\leq e^{sE}\nu_b(s/2)^2+1.
\tag{21}
\]

The same error bound holds after restriction to the target inner algebra. For every fixed normal reduced state, \(\varepsilon_E\to0\) as \(E\to\infty\). Thus (18), composed with the proper reduced reset, is a constructive finite-energy approximation to an arbitrary local preparation.

For the constructed Gibbs state there is an explicit tail estimate:

\[
\boxed{
\varepsilon_E(\tau_{\beta,P})
\leq\exp\left[-\frac\beta2 E
+\beta e_\eta+2\log\nu_b(\beta/4)\right].}
\tag{22}
\]

It follows by inserting \(e^{-\beta h_P/2}\leq e^{-\beta E/2}\) on the high-energy subspace and using (11) and the seed lower bound on \(Z_P(\beta)\). Under (15), an energy cutoff of order \(d_A\) above the displayed threshold makes (22) exponentially small in \(d_A\). No analogous occupation-tail estimate is inferred for the prescribed homogeneous thermal restriction.

## Why a projected heat trace is not already this construction

The usual projected density \(Pe^{-\beta H}P/\operatorname{Tr}(Pe^{-\beta H}P)\) also has exact exterior localization, but its physical energy differs from the logarithmic derivative of its heat trace. In a finite spectral regularization, write \(M_P(\beta)=\operatorname{Tr}(Pe^{-\beta H}P)\). Then

\[
\operatorname{Tr}(HPe^{-\beta H}P)
=-M_P'(\beta)+\mathcal D_\beta(P),
\tag{23}
\]

where

\[
\mathcal D_\beta(P)
=\frac12\operatorname{Tr}
\big(e^{-\beta H}[P,[H,P]]\big)\geq0.
\tag{24}
\]

In an energy eigenbasis, its positive expression is

\[
\mathcal D_\beta(P)
=\frac12\sum_{i,j}
(E_i-E_j)(e^{-\beta E_j}-e^{-\beta E_i})|P_{ij}|^2.
\tag{25}
\]

The corresponding spectral integral defines the possible infinite value in the continuum. Thus an ordinary heat-trace bound does not justify discarding this collar commutator. The form Hamiltonian in (9) avoids that step by defining the Gibbs weight from the actual compressed energy itself.

Nor does a finite heat trace automatically provide the form domain. As an operator-domain diagnostic, take \(He_n=ne_n\) and let \(P\) project onto a normalized vector with coefficients proportional to \(1/n\). Then \(\|e^{-tH}P\|_1\leq1\) for every \(t>0\), but \(P\mathcal H\cap\operatorname{Dom}H^{1/2}=\{0\}\). This is not a counterexample quantum field theory; it identifies the extra inference that a nuclearity argument must justify. Assumption (7) and the explicit estimate (8) supply that justification here.

## Remaining interacting identification

The construction has two inputs beyond structural locality: the ordinary quantitative nuclearity estimate and one finite-energy split product vector with controlled rank scaling. The latter is a condition on a single vacuum preparation, rather than on every thermally weighted matrix element. It is still additional interacting information. The fixed collar may enter its constant strongly; no zero-collar limit is taken.

The resulting \(\tau_{\beta,P}\) is the Gibbs state of the physical-energy form with a localization constraint. At a fixed collar it need not equal the flat homogeneous KMS restriction. The existing local-Gibbs construction in [Jäkel, The Relation Between KMS-states for Different Temperatures](https://arxiv.org/abs/hep-th/9803245) takes an expanding-region limit and uses a generalized cluster condition to control its local KMS argument. That condition concerns finite sums on a joined algebra, beyond ordinary two-point decay. Its estimates do not establish the seed's \(H^{1/2}\)-norm or the Hamiltonian commutator in (24). The protected conformal dimension gap in \(\mathcal N=4\) does not by itself supply those upgrades.

For the actual thermal restriction, (18) isolates a concrete remaining question: does its reduced split density have a sufficiently controlled occupation tail in the explicit Hamiltonian \(h_P\)? Qualitative normality only gives convergence of that tail at each fixed rank, with no rate. Equality with (13), a suitable comparison to it, or another uniform tail estimate would be needed before using (17) for the prescribed state. Allowing the localization radius to grow while keeping only (16) does not give a fixed-ball entropy constant.

No such interacting \(\mathcal N=4\) seed, quantitative nuclearity bound, and thermal comparison have all been verified here. The new result is the constructive Gibbs family and cutoff channel under stated ordinary phase-space and one-vector assumptions, with explicit energy, entropy, rank, and error bounds. The continuation proposition remains undecided, and no transported winding estimate is inferred. The new construction has not received a separately commissioned independent review.
