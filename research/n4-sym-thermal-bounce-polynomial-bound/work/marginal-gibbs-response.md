# Marginal Gibbs response and common vacuum dressing

The exact transport formula in [marginal-renyi-transport.md](marginal-renyi-transport.md) treats the thermal restriction and vacuum restriction as a pair. This note identifies the physical marginal-operator data entering that formula. A common local unitary dressing cancels exactly, but diagonalizing the global Hamiltonian does not automatically provide such a local dressing. The remaining response already involves unprotected thermal three-point data in the actual CFT, before any large-rank estimate is attempted.

## Regulated Gibbs derivative

Fix a finite-volume, finite-cutoff realization and a differentiable family of self-adjoint Hamiltonians $H(g)$. Write

\[
\varrho_g=\frac{e^{-\beta H(g)}}{Z_g},
\qquad V_g=\partial_gH(g),
\qquad V_g^c=V_g-\operatorname{Tr}(\varrho_gV_g).
\]

For a faithful density matrix $\eta$, define the Kubo–Mori map and its inverse by

\[
\Omega_\eta(X)=\int_0^1\eta^tX\eta^{1-t}\,dt,
\qquad
\Omega_\eta^{-1}(Y)=D\log_\eta[Y]
=\int_0^\infty(\eta+s)^{-1}Y(\eta+s)^{-1}\,ds.
\tag{1}
\]

Duhamel differentiation, including differentiation of $Z_g$, gives the exact formula

\[
\boxed{\partial_g\varrho_g=-\beta\Omega_{\varrho_g}(V_g^c).}
\tag{2}
\]

The centered global logarithmic score is therefore $D\log_{\varrho_g}[\partial_g\varrho_g]=-\beta V_g^c$. The corresponding BKM Fisher information is

\[
\begin{aligned}
I_{\rm BKM}^{\rm glob}(g)
&=\operatorname{Tr}\bigl[(\partial_g\varrho_g)
\Omega_{\varrho_g}^{-1}(\partial_g\varrho_g)\bigr]\\
&=\beta^2\operatorname{Tr}\bigl[V_g^c\Omega_{\varrho_g}(V_g^c)\bigr]\\
&=\boxed{\beta\int_0^\beta
\langle V_g^c(\tau)V_g^c(0)\rangle_{\beta,g}\,d\tau.}
\end{aligned}
\tag{3}
\]

This is an ordinary thermal connected correlator, not a supersymmetric index or a protected sphere partition function. The formulas follow directly from (1)–(2), so no assumption of positivity of a Euclidean fermionic measure is used.

In an energy basis, with $p_n=e^{-\beta E_n}/Z$, the same expression is

\[
\boxed{
I_{\rm BKM}^{\rm glob}
=\beta\sum_{m\ne n}
\frac{p_m-p_n}{E_n-E_m}|V_{mn}|^2
+\beta^2\sum_n p_n|V_{nn}-\langle V\rangle_\beta|^2.
}
\tag{4}
\]

Degenerate off-diagonal blocks are interpreted by the continuous limit of the logarithmic mean. Every term is nonnegative. The formula includes all thermally occupied bra and ket states; knowing the vacuum column $V_{n0}$ does not determine it.

## The local score is a conditional response

For a regulated tensor factorization associated with a ball, set $\rho_g=\operatorname{Tr}_{B^c}\varrho_g$. The exact local logarithmic score is

\[
\boxed{
D\log_{\rho_g}[\partial_g\rho_g]
=-\beta\Omega_{\rho_g}^{-1}
\left[\operatorname{Tr}_{B^c}
\Omega_{\varrho_g}(V_g^c)\right].
}
\tag{5}
\]

Thus tracing out the complement does not replace $V_g$ by its integral over the ball. It produces a state-dependent modular response map. The expression is a linear conditional score; no claim that $\Omega_\eta$ or the whole displayed map is a positive quantum channel is needed.

For a fixed local observable $A$, equation (2) also gives

\[
\partial_g\langle A\rangle_{\beta,g}
=-\int_0^\beta\langle V_g^c(\tau)A\rangle_{\beta,g}\,d\tau
+\langle\partial_gA\rangle_{\beta,g}.
\tag{6}
\]

The last term records any chosen connection on renormalized observables. It cannot be discarded when the algebras at different couplings are identified through coupling-dependent field renormalization.

BKM Fisher information decreases under a partial trace. This only gives a bound by (3), which is extensive in spatial volume in a clustering thermal phase. The sphere-to-flat limit in problem 117 therefore requires a genuinely local response estimate, not merely a finite global susceptibility.

## Vacuum response and the data fixed by protection

Assume the regulated Hamiltonian has a unique vacuum and choose the phase convention $\langle0_g|\partial_g0_g\rangle=0$. With $Q_g=1-|0_g\rangle\langle0_g|$,

\[
|\partial_g0_g\rangle
=-Q_g(H_g-E_{0,g})^{-1}Q_gV_g|0_g\rangle.
\tag{7}
\]

The vacuum fidelity tangent consequently samples only

\[
\|\partial_g0_g\|^2
=\sum_{n>0}\frac{|V_{n0}|^2}{(E_n-E_0)^2}.
\tag{8}
\]

For an exactly marginal deformation, $V_g$ is the spatial integral of the dimension-four marginal density, modulo the convention for the coupling coordinate and operator counterterms. The Zamolodchikov metric fixes its separated vacuum two-point coefficient. It therefore constrains a vacuum-created state and the spectral data in (8), after the appropriate spacetime smearing and subtractions. It does not supply the all-state entries in (4), the local conditional map in (5), or the relative modular fluctuations entering the escort bound.

This distinction has a direct CFT meaning. On the cylinder, $V_{AB}$ is an integrated three-point matrix element of the marginal operator with states corresponding to operators $A$ and $B$. For nondegenerate eigenstates, Hellmann–Feynman gives

\[
V_{AA}=\partial_gE_A,
\qquad
R V_{AA}=\partial_g\Delta_A
\tag{9}
\]

when the sphere radius is $R$. The marginal three-point data determine the coupling derivative and mixing of anomalous dimensions. [Costa, Monteiro, Santos and Zoakos, arXiv:1008.1070, sections 2–3](https://arxiv.org/abs/1008.1070) derives this relation through conformal perturbation theory and explicitly computes nontrivial Lagrangian couplings to unprotected operators in N=4 SYM. Its examples exhibit actual unprotected matrix elements in the same theory; no finite-Hilbert-space substitute is needed to locate the missing input.

Protected marginal two-point normalization is compatible with nontrivial variation of all these unprotected entries. A bound on their thermally weighted sum, rather than just their existence or selected perturbative values, is the additional information required by (3)–(6).

## Which common dressing cancels

The paired relative-entropy derivative is invariant under a simultaneous unitary change of both local density matrices. If $K_B(g)$ is any local Hermitian connection, replacing ordinary derivatives by

\[
\nabla_g\rho=\partial_g\rho+i[K_B,\rho],
\qquad
\nabla_g\sigma=\partial_g\sigma+i[K_B,\sigma]
\tag{10}
\]

leaves the derivative of every sandwiched Rényi divergence unchanged. This is the exact cancellation used in [marginal-renyi-transport.md](marginal-renyi-transport.md); it is stronger than separately bounding the two vacuum-dressing terms and hoping that their ultraviolet divergences cancel afterward.

A global spectral dressing is not automatically of this form. Locally in a nondegenerate finite-cutoff spectrum, write $H_g=U_gE_gU_g^*$ and choose $\partial_gU_g=-i\mathcal A_gU_g$. Its off-diagonal adiabatic gauge potential is

\[
(\mathcal A_g)_{mn}
=\frac{i(V_g)_{mn}}{E_n-E_m},\qquad m\ne n.
\tag{11}
\]

The global thermal and vacuum tangents share the common commutator with $\mathcal A_g$; thermal eigenvalue derivatives provide an additional diagonal contribution. But after restriction,

\[
\operatorname{Tr}_{B^c}[\mathcal A_g,\varrho_g]
\]

need not equal $[K_B,\rho_g]$ for any local $K_B$ that also works for the vacuum. It does so for a factorized generator $\mathcal A_g=K_B\otimes1+1\otimes K_{B^c}$, but a general interacting adiabatic dressing has cross-boundary terms. Equivalently, using $U_g$ to fix the vacuum also transports the local algebra to $U_g^*\mathcal A(B)U_g$, which need not be the original ball algebra.

The ordinary conformal spectrum on a sphere provides a finite-size gap, but the physical gap is of order $R^{-1}$ and closes in the required sphere-to-flat limit. A locality estimate for an adiabatic connection with constants inverse in that gap cannot simply be carried through this limit. A conformal interface would have to establish the relevant local algebra transport or a controlled residual term; its vacuum overlap alone does not do so.

## Consequence for coupling transport

The escort identity removes an artificial singular factor $1/(q-1)$ from the transport problem. Equations (2)–(11) identify what is left: a local paired response built from thermal marginal insertions, vacuum marginal insertions, and relative modular weights. Protection controls a normalization of the vacuum insertion, while the required response depends on unprotected matrix elements and on the locality of the coupling connection.

A sufficient estimate would bound that paired response uniformly for $1\leq u\leq q_N$ by a polynomial rank factor times the Zamolodchikov speed, with a regulator-independent limit. The conditional integration statement is given in the companion transport note. The protected Janus overlap and the exact N=4 conformal-manifold length in [janus-coupling-transport.md](janus-coupling-transport.md) make the cost of such an estimate explicit, but do not establish it.

No controlled interacting extension of the free local Rényi upper bound is proved by this calculation. Its substantive result is the exact same-theory response formula and the location of the missing local, thermally weighted marginal estimate. The equations are established at the stated finite regulator; exchanging their derivatives with the continuum and flat limits is part of the required new estimate, not an assumption made here.
