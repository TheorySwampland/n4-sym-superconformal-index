# Split energy tail and thermal collar comparison

An exact nontrivial split vector cannot have any positive exponential moment of either the physical Hamiltonian or the compact conformal Hamiltonian. This holds for the actual \(\mathcal N=4\) observable net at every finite \(N\geq2\) and coupling: protected current correlations certify that its split product state is nontrivial. Consequently physical or conformal heat damping cannot directly construct the finite-energy seed needed in [the nuclearity preparation construction](nuclearity-localized-gibbs.md).

This obstruction concerns exponential tails, not the first energy moment. A seed with energy \(O(N^2-1)\) remains possible. A separate bounded-perturbation argument below gives a sufficient route to the actual thermal occupation of the compressed Hamiltonian, without identifying the unperturbed thermal marginal with its Gibbs state. The required continuum collar perturbation has not been constructed.

## Exact exterior localization excludes an analytic energy vector

Let \(H=P^0\geq0\) and \(P^1\) be the physical energy and one spatial momentum in the vacuum representation. The relativistic spectrum condition gives \(|P^1|\leq H\). Suppose a normalized vector \(\xi\) agrees with vacuum on the causal exterior of a bounded double cone \(O_b\):

\[
\langle\xi,B'\xi\rangle=\omega_0(B'),
\qquad B'\in\mathfrak A(O_b').
\tag{1}
\]

Assume, for contradiction, that \(\xi\in\operatorname{Dom}e^{sH}\) for some \(s>0\). For every bounded compactly localized observable \(B\),

\[
F_B(z)=
\left\langle e^{-i\bar zP^1}\xi,
B e^{-izP^1}\xi\right\rangle
\tag{2}
\]

is holomorphic on \(|\operatorname{Im}z|<s\). The spectral bound on \(P^1\) controls both vector factors; no complex translation of the bounded operator itself is assumed. For real \(x\), (2) is the expectation of the spatially translated observable.

Translating any fixed compact support far enough along \(x^1\) puts it wholly in \(O_b'\). Equation (1) therefore makes \(F_B(x)=\omega_0(B)\) on a real interval. The one-variable identity theorem yields

\[
\langle\xi,B\xi\rangle=\omega_0(B)
\]

for every bounded local \(B\). In the irreducible physical vacuum sector this identifies \(\xi\) with the vacuum up to phase. Thus

\[
\boxed{
\xi\text{ exactly vacuum-localized and nonvacuum}
\quad\Longrightarrow\quad
\xi\notin\operatorname{Dom}e^{sH}
\quad\text{for every }s>0.}
\tag{3}
\]

The proof uses one spatial translation and bounded observables. It requires neither a mass gap nor perturbation theory.

## Protected current data makes the obstruction nontrivial in \(\mathcal N=4\)

For the current fixed in the problem, the protected vacuum two-point normalization is

\[
C_J=\frac{3(N^2-1)}{8\pi^4}>0.
\]

At equal time and separation along \(x^1\), the transverse component obeys

\[
\langle J_2(x)J_2(0)\rangle_0
=\frac{C_J}{|x|^6}.
\tag{4}
\]

Choose real narrow current smearings, one inside \(O_a\) and the other in \(O_b'\), with spacelike separated supports and nonzero covariance inherited from (4). Their bounded local functional calculi also contain observables with nonzero connected vacuum correlation. For example, the mixed derivative at the origin of the expectation of the two current unitaries is the negative of that covariance, so their vacuum characteristic function cannot factor for all sufficiently small parameters.

The vacuum is therefore not a product on \(M_a\vee M_b'\). In a standard split construction

\[
Wxy'W^*=x\otimes y',\qquad
L\psi=W^*(\psi\otimes\Omega),\qquad
P=LL^*,
\tag{5}
\]

every unit vector in \(P\mathcal H\) is exactly vacuum-localized outside \(O_b\). Moreover \(\Omega\notin P\mathcal H\): otherwise the exterior scalar-action relation on this subspace, together with its invariance under \(M_a\), would force the vacuum to factor on \(M_a\vee M_b'\), contradicting (4). Combining this fact with (3) proves

\[
\boxed{
P\mathcal H\cap\operatorname{Dom}e^{sH}=\{0\},
\qquad s>0.}
\tag{6}
\]

In particular, every exact split seed \(\eta=L\Omega\) satisfies

\[
\int_0^\infty e^{2sE}\,d\mu_\eta(E)=\infty
\qquad(s>0),
\tag{7}
\]

where \(\mu_\eta\) is its physical-energy spectral measure. If \(T_\eta(E)=\mu_\eta((E,\infty))\), then for every \(c>0\),

\[
\sup_{E\geq0}e^{cE}T_\eta(E)=\infty.
\tag{8}
\]

Indeed, an exponential tail bound would make a smaller positive exponential moment finite. Equation (8) is not a pointwise power-law lower bound. Finite mean energy, or even finiteness of all polynomial moments, is consistent with it.

## Conformal heat is also excluded

The compact conformal Hamiltonian is

\[
D_R=\tfrac12(RH+R^{-1}K^0),\qquad R>0,
\tag{9}
\]

where \(K^0\geq0\) is the inversion-conjugate time-translation generator. Restrict the positive-energy conformal representation to the time-axis Möbius subgroup. [Buchholz–D'Antoni–Longo, Theorem 3.3](https://arxiv.org/html/math-ph/0603083) gives the exact semigroup identity

\[
\begin{aligned}
e^{-2sD_R}
&=e^{-a_sRH}
e^{-b_sR^{-1}K^0}
e^{-a_sRH}\\
&\leq e^{-2a_sRH},
\qquad a_s=\tanh(s/2),\quad b_s=\sinh s.
\end{aligned}
\tag{10}
\]

Operator-range factorization of (10) supplies a contraction \(C_s\) with

\[
e^{-sD_R}=e^{-a_sRH}C_s.
\]

Since the range of \(e^{-sD_R}\) is \(\operatorname{Dom}e^{sD_R}\),

\[
\boxed{
\operatorname{Dom}e^{sD_R}
\subset\operatorname{Dom}e^{R\tanh(s/2)H},
\qquad
\|e^{R\tanh(s/2)H}\psi\|
\leq\|e^{sD_R}\psi\|.}
\tag{11}
\]

This step uses the exact semigroup identity, not an inference from \(D_R\geq RH/2\) through the exponential function. Combining (6) and (11) gives

\[
\boxed{
P\mathcal H\cap\operatorname{Dom}e^{sD_R}=\{0\},
\qquad s,R>0.}
\tag{12}
\]

Thus neither a normalized \(e^{-tH}\psi\) nor a normalized \(e^{-sD_R}\psi\), with a Hilbert-space input vector, is an exact nontrivial split seed. A correction restoring exact splitting must leave those analytic energy ranges. The conclusion does not require, and does not imply, that the correcting operator itself is unbounded.

The same statement holds for every normal density matrix \(\tau\) supported in \(P\mathcal H\):

\[
\operatorname{Tr}(\tau e^{sH})
=\operatorname{Tr}(\tau e^{sD_R})=\infty,
\qquad s>0.
\tag{13}
\]

To see this, decompose \(\tau\) spectrally. Finiteness of either positive trace would put every positive-weight eigenvector in the corresponding exponential domain, contradicting (6) or (12).

This distinguishes two energy variables in the previous construction. The compressed Gibbs state \(e^{-\beta h_P}/Z_P(\beta)\) has finite exponential moments of \(h_P\) below \(\beta\), but (13) forbids positive exponential moments of the physical \(H\). Equality of their first energy quadratic forms does not imply equality of their exponentials. Likewise, a finite \(h_P\) cutoff is not a physical-Hamiltonian spectral cutoff.

## Physical KMS does not preserve a bounded-ball split factor

The type-I factor \(M_a\subset F_W\subset M_b\) cannot be invariant under physical time translations for all times. If \(\alpha_t(F_W)=F_W\), then

\[
\bigvee_{t\in\mathbb R}\alpha_t(M_a)\subset F_W.
\]

The Minkowski timelike-tube theorem identifies the left side with the global algebra in the irreducible vacuum sector; see [Strohmaier–Witten, The Timelike Tube Theorem in Curved Spacetime](https://arxiv.org/html/2303.16380) for its formulation and original Minkowski hypotheses. This would make \(F_W=B(\mathcal H)\), contradicting \(F_W\subset M_b\) with nontrivial exterior algebra.

Consequently the usual KMS restriction theorem for an invariant type-I factor cannot identify the actual thermal marginal with the Gibbs state of \(h_P\). Equality of commutators on a smaller inner algebra is not the required invariance for all real times and the KMS strip. This argument excludes that identification method; it does not prove that the two states could never coincide for another reason.

## A bounded collar perturbation controls the actual thermal occupation

There is a quantitative way to compare the actual thermal marginal with the constructed Gibbs state without equating them. It requires an additional, concrete interaction input.

Identify the left split Hilbert space with \(P\mathcal H\) through \(L\), so that \(q=L^*h_PL\) is the preparation Hamiltonian on the left factor. Let \(r_\beta\) be the actual thermal density on that factor. Assume a bounded self-adjoint gauge-invariant collar perturbation \(V\) has a well-defined Araki perturbation of the physical KMS state, and that its perturbed restriction to \(F_W\) is

\[
\gamma_\beta=\frac{e^{-\beta q}}{Z_P(\beta)}.
\tag{14}
\]

One way to establish (14) would be to prove that the perturbed dynamics preserves \(F_W\) and restricts there to the inner dynamics generated by \(q\). Neither assertion follows from physical KMS alone.

Use the physical sign convention in which \(V\) changes the Hamiltonian to \(H+V\); the normalized Araki perturbation is written \([\omega_\beta^{\,-\beta V}]\). The bounded-perturbation entropy identity and normalization estimate imply

\[
S\big(\omega_\beta\Vert[\omega_\beta^{\,-\beta V}]\big)
\leq\beta\operatorname{osc}(V),
\quad
\operatorname{osc}(V)=\sup\operatorname{spec}V-\inf\operatorname{spec}V.
\tag{15}
\]

For a finite Gibbs density this is immediate from
\(S(\rho\Vert\rho_V)=\beta\rho(V)+\log(Z_V/Z)\). The general bounded Araki perturbation formula is stated in [Araki–Moriya, equations (7.8)–(7.10)](https://arxiv.org/html/math-ph/0211016); their entropy arguments are in the opposite order to the convention here. Shifting \(V\) by the midpoint of its spectrum converts the usual \(2\beta\|V\|\) estimate to (15).

Restriction and (14) then give

\[
S(r_\beta\Vert\gamma_\beta)
\leq\beta\operatorname{osc}(V).
\tag{16}
\]

Apply the classical entropy variational inequality after restriction to the spectral algebra of \(q\). For \(0<s<\beta\),

\[
s\,r_\beta(q)
\leq\beta\operatorname{osc}(V)
+\log Z_P(\beta-s)-\log Z_P(\beta).
\tag{17}
\]

Bounded spectral truncations and monotone convergence justify (17) and prove integrability of \(q\) under the actual thermal marginal. The previous trace and seed estimates,

\[
Z_P(t)\leq\nu_b(t/2)^2,
\qquad Z_P(\beta)\geq e^{-\beta e_\eta},
\]

with \(s=\beta/2\), yield

\[
\boxed{
r_\beta(q)
\leq2e_\eta
+\frac4\beta\log\nu_b(\beta/4)
+2\operatorname{osc}(V).}
\tag{18}
\]

Unlike the Gibbs-state estimate alone, (18) controls the actual reduced thermal preparation energy. The localized preparation theorem then implies

\[
S_{M_a}(\omega_\beta\Vert\omega_0)
\leq2\pi b\left[
2e_\eta+\frac4\beta\log\nu_b(\beta/4)
+2\operatorname{osc}(V)\right].
\tag{19}
\]

For example, if the rank-uniform continuum estimates are

\[
e_\eta\leq\kappa_\lambda d_A/b,
\quad\log\nu_b(t)\leq c_\lambda d_A(b/t)^3,
\quad\operatorname{osc}(V)\leq v_\lambda d_A/b,
\]

then

\[
\boxed{
S_{M_a}(\omega_\beta\Vert\omega_0)
\leq d_A\left[
4\pi(\kappa_\lambda+v_\lambda)
+512\pi c_\lambda(b/\beta)^4\right].}
\tag{20}
\]

All constants may depend on fixed finite coupling and the fixed collar geometry. Any regulator construction must control the perturbation's oscillation as the regulator is removed. An expectation-value estimate for a collar energy is insufficient for (15): it does not bound operator oscillation. In particular, the literal collar Hamiltonian built from noncompact adjoint scalar fields is an unbounded operator, so it is not already the bounded perturbation required here. A finite lattice with bosonic local Hilbert spaces does not automatically remove that distinction.

## Result and remaining construction

Equations (6) and (12) are exact obstructions to analytically damped split-seed constructions in the interacting theory. The protected current normalization is the theory-specific input that prevents the split subspace from containing vacuum. They leave open the needed first-moment seed estimate.

Equations (18)–(20) supply a sufficient bounded-interaction route to actual thermal occupation. For \(\mathcal N=4\), no continuum collar perturbation satisfying (14) and the stated rank-uniform oscillation bound has been constructed here. Ordinary nuclearity and a conformal partition bound do not by themselves identify that perturbation or the energy tail of a polar-corrected split vector.

The next useful construction would therefore control a nonanalytic split vector in a first-energy form norm, or supply the actual collar comparison (14) with a finite perturbation bound. The present note proves neither existence. The continuation proposition remains undecided, and no statement about the prescribed transported branch follows from these bounds alone. The new result has not received a separately commissioned independent review.
