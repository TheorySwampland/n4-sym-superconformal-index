# Local moment and thermodynamic limit

This note asks whether the [regulated midpoint theorem](regulated-midpoint.md) can be made uniform in spatial volume before removing the ultraviolet regulator. It obtains a volume-uniform quantum **second-moment** bound at fixed positive scalar mass, and higher-moment bounds in explicitly restricted comparison models. It does not obtain a sixth-moment bound for the general noncommuting gauge–Yukawa Hamiltonian. The vanishing curvature mass and the ultraviolet limit remain separate issues.

Two subsequent extensions are recorded separately. The [harmonic quantum estimate](harmonic-quantum-moment.md) allows arbitrary noncommuting bounded forces without path positivity. The [spatial reflection-positivity estimate](reflection-local-moment.md) also permits the quartic and compact gauge terms, conditional on a chessboard inequality for the same Gibbs state. Neither supplies the remaining SYM identifications or continuum limits.

## Quantum second moment from pressure

Let $\Lambda$ be a periodic finite lattice of $v$ sites, with a fixed ultraviolet regulator and bounded coordination number. Write

\[
H_\Lambda(u)=H_\Lambda(0)+u\sum_{x\in\Lambda}r_x^2,
\qquad u>0,
\qquad P_\Lambda(u)=v^{-1}\log Z_\Lambda(u).
\]

Here $r_x^2$ is the squared norm of the scalar coordinates at one site. Assume the stable compact-gauge Hamiltonian structure of the regulated theorem, with a fixed number of scalar and fermion species per color, local Yukawa bounds, and a gauge-invariant product trial state. Its lower comparison and trace estimates are extensive, so there are bounds

\[
p_N^-(u)\leq P_\Lambda(u)\leq p_N^+(u)
\tag{1}
\]

independent of $v$. At fixed $u$, lattice spacing, and $\beta$, both endpoints grow at most polynomially in $N$, allowing logarithmic factors. Explicitly, a product trial gives $p_N^-(u)=-\beta e_{{\rm tr},N}(u)$, while one may take

\[
p_N^+(u)=\beta b_N(u)+\log r_{F,N}^{\rm site}
-d_N\log[2\sinh(\beta\sqrt{u/2})]
+\frac{z_g}{2}\log Z_{SU(N)}(\beta\kappa_N),
\]

where $d_N$ is the number of scalar coordinates per site, $z_g$ bounds the number of incident gauge links, and $\kappa_N$ is the electric kinetic coefficient. The regulated theorem proves $\log Z_{SU(N)}(\beta\kappa_N)=O(N^2\log N)$ on the specified coupling trajectory at fixed lattice parameters. Fermion hopping and Yukawa bounds contribute to the per-site $b_N(u)$, not an exponential prefactor in volume.

The finite-volume pressure is convex in $u$, and Duhamel differentiation gives

\[
P_\Lambda'(u)
=-\frac\beta v\left\langle\sum_xr_x^2\right\rangle.
\]

The secant from $u/2$ to $u$ therefore yields

\[
\boxed{
\frac1v\left\langle\sum_xr_x^2\right\rangle
\leq\frac{2}{\beta u}
\left[p_N^+(u/2)-p_N^-(u)\right].}
\tag{2}
\]

For a translation-invariant Gibbs state this bounds each $\langle r_x^2\rangle$ uniformly in volume. Without that symmetry it is an averaged bound only. Gauss projection is compatible with the argument: the mass perturbation preserves the physical subspace, the unconstrained trace supplies the upper bound, and the physical trial state supplies the lower bound.

Thus the regulated fermionic problem does admit nontrivial local thermodynamic control. Equation (2) is not yet the sixth moment required by a cubic insertion.

## Why pressure does not give the sixth moment

A bounded energy density and translation invariance do not by themselves control higher local moments. A classical comparison distribution can put amplitude $\sqrt v$ at one uniformly selected site and zero at all others. It has $\mathbb E r_x^2=1$ but $\mathbb E r_x^6=v^2$, with extensive quadratic and finite-range gradient energy. This distribution is not claimed to be a Gibbs state of the Hamiltonian above; it isolates the missing nonconcentration information.

The direction of the relevant trace inequality also matters. For a regulated positive local observable $Q_x=r_x^2$, Golden–Thompson gives

\[
\frac{\operatorname{Tr}e^{-\beta H+sQ_x}}{Z}
\leq\langle e^{sQ_x}\rangle_\beta.
\tag{3}
\]

It is a lower, not an upper, bound on the exponential moment. A stable mass-source partition function therefore cannot simply be substituted for the local moment-generating function. Higher derivatives of a uniform mass source give spacetime-integrated Duhamel cumulants of $\sum_xQ_x$, not an immediate positive upper bound on $\langle r_x^6\rangle$.

There is a similarly precise gap in a local virial argument. For kinetic energy $p^2$ and the symmetrized generator $A_F=(F\cdot p+p\cdot F)/2$, thermal stationarity gives

\[
\langle F\cdot\nabla V\rangle
=2\langle p\cdot(DF)_{\rm sym}p\rangle
-\frac12\langle\Delta\operatorname{div}F\rangle.
\tag{4}
\]

Taking $F_x=r_x^{2m}x_x$ produces weighted kinetic terms such as $r_x^{2m}p_x^2$. The pressure or energy-density estimate controls only the unweighted kinetic energy. Replacing the first term in (4) by the classical equipartition expression $(d_N+2m)\beta^{-1}\langle r_x^{2m}\rangle$ would be unjustified.

The commutator quartic does not close this gap through radial coercivity: it vanishes on simultaneous Cartan configurations. A bound on its thermal expectation is not a bound on all scalar radial moments.

## Static bosons with a fermion trace

A related comparison model does have a complete volume-uniform recurrence. It is useful because it separates fermion-space dimension from genuine bosonic quantum dynamics. Let the bosons be classical coordinates with positive configuration weight

\[
d\mu(q)\propto e^{-\beta V_B(q)}
\operatorname{Tr}_F e^{-\beta K_F(q)}\,dq,
\]

where

\[
V_B=u\sum_xr_x^2+g^2\sum_xV_{4,x}
+\frac12\sum_{\langle xy\rangle}\kappa_{xy}|q_x-U_{xy}q_y|^2,
\]

the $U_{xy}$ are orthogonal transports, each $V_{4,x}\geq0$ is homogeneous quartic, and $K_F(q)=K_0+g\sum_xY_x(q_x)$ has $\|Y_x(q_x)\|\leq F_Nr_x$. The fermion matrices need not commute at one fixed configuration.

Trace cyclicity gives the exact derivative

\[
\partial\log\operatorname{Tr}_F e^{-\beta K_F(q)}
=-\beta\langle\partial K_F(q)\rangle_{F,q}.
\]

Integrate by parts with $F_x(q_x)=r_x^{2m}q_x$ and sum over sites. The edge contribution is nonnegative because $q\mapsto |q|^{2m}q$ is monotone and commutes with orthogonal transport. The quartic contribution is $4r_x^{2m}V_{4,x}\geq0$. After the translation-invariant average and Young's inequality,

\[
S_{m+1}\leq
\left[\frac{d_N+2m}{\beta u}
+\frac{g^2F_N^2}{4u^2}\right]S_m,
\qquad S_m=\langle r_x^{2m}\rangle.
\]

In particular,

\[
\boxed{S_3\leq
\left[\frac{d_N+4}{\beta u}
+\frac{g^2F_N^2}{4u^2}\right]^3.}
\tag{5}
\]

This is uniform in volume and polynomial in rank under the local coefficient assumptions. It is a static-boson model, not the ordinary quantum SYM Gibbs state. The bosonic imaginary-time dynamics cannot be omitted on the strength of small $g_{\rm YM}^2$, since the 't Hooft coupling grows on the chosen sequence.

The positivity needed to transfer this proof to a bosonic path measure is not supplied merely by positivity of the full quantum Gibbs operator. For an explicit finite internal-space example, let $P_a,P_b,P_c$ project onto

\[
a=(1,0),\qquad b=(1,1)/\sqrt2,
\qquad c=(1,-2)/\sqrt5.
\]

Then $\operatorname{Tr}(P_aP_bP_c)=-1/10$. Every $A_j=\varepsilon I+P_j$ is positive definite, but

\[
\operatorname{Tr}(A_aA_bA_c)
=2\varepsilon^3+3\varepsilon^2+\frac45\varepsilon-\frac1{10}<0
\]

for sufficiently small positive $\varepsilon$. Each factor is $e^{-K_j}$ for a Hermitian $K_j$. Thus a time-ordered internal trace can have a negative weight even though every individual Euclidean factor is positive. This is a generic noncommuting-matrix obstruction to a positive path/DLR proof; it is not a claim that these matrices realize the detailed N=4 Yukawa algebra.

## A genuine quantum control case and its infrared limit

A coupled quantum lattice with commuting internal forces is exactly solvable. Let

\[
H=p^{\mathsf T}p+q^{\mathsf T}Aq
+g\sum_xq_x\sigma_x^z,
\qquad A=uI+\kappa L_{\rm graph},\qquad u>0.
\]

The spin variables can equivalently be conserved fermion occupations, $\sigma_x^z=2n_x-1$. At a fixed spin configuration $\sigma$, the bosonic thermal state is Gaussian with

\[
m_\sigma=-\frac g2A^{-1}\sigma,
\qquad C=\frac12A^{-1/2}\coth(\beta A^{1/2}).
\]

The inverse of the massive graph Laplacian has nonnegative entries and row sums $u^{-1}$. Hence

\[
|m_{\sigma,x}|\leq m_*:=\frac{|g|}{2u},
\qquad C_{xx}\leq v_*:=\frac1{2\sqrt u}\coth(\beta\sqrt u).
\]

The subsequent positive sum over spin sectors preserves

\[
\boxed{\langle q_x^6\rangle\leq
m_*^6+15m_*^4v_*+45m_*^2v_*^2+15v_*^3.}
\tag{6}
\]

This is a nontrivial finite-range quantum example with a volume-uniform local sixth moment for every fixed positive $u$.

The same estimate allows spin dynamics that do not commute with $\sigma^z$. Add a spin Hamiltonian $H_{\rm spin}$ whose off-diagonal matrix elements are real and nonpositive in the common $\sigma^z$ basis, such as $-\Gamma\sum_x\sigma_x^x$. A Trotter decomposition then gives a positive spin-path measure. Conditional on a path with $|\sigma_x(\tau)|\leq1$, the bosons remain Gaussian, now with time-dependent source and covariance

\[
\mathcal C=\left(-\tfrac12\partial_\tau^2+2A\right)^{-1}.
\]

Its kernel is nonnegative, its row-time integral is $1/(2u)$, and its equal-time diagonal is bounded by $v_*$. Therefore the conditional mean remains bounded by $m_*$, and positive averaging gives (6) without a high-temperature restriction. This proof uses the positive finite-volume Trotter weights; it does not infer path positivity solely from positivity of a Gibbs operator. A primary example of the corresponding spin-path construction, including a transverse term that does not commute with the coordinate force, is [Hirokawa, Hiroshima and Lőrinczi, arXiv:1209.5521v3, section 1.3](https://arxiv.org/html/1209.5521v3#S1.SS3). The finite-temperature lattice estimate above follows directly from the stated Gaussian conditioning, not from an asserted theorem about SYM.

The restriction remains substantial. All coordinate-coupling matrices must be diagonal in the same basis. Indeed, a matrix $K_0+\sum_Iq_IF_I$ can have nonpositive real off-diagonal entries in one fixed basis for every unrestricted $q_I\in\mathbb R$ only if every off-diagonal entry of every $F_I$ vanishes. Otherwise changing the sign and magnitude of one coordinate reverses that entry. The argument therefore does not cover general noncommuting Yukawa forces or the full fermionic dynamics of SYM.

It also supplies an exact warning against removing the mass by a generic argument. In the one-site case, the two spin sectors have equal weight, so $\langle q\rangle=0$, while

\[
\langle q^6\rangle\sim\frac{g^6}{64u^6}
=\frac{g^6}{64\mu^{12}},\qquad u=\mu^2\to0.
\]

Adding the scalar constant $g^2/(4u)$ makes the Hamiltonian nonnegative without changing this Gibbs state. Symmetry and nonnegativity alone therefore do not supply a mass-uniform bound for the larger Hamiltonian class.

This is not the sphere-to-flat limit of SYM. In particular, a free spatially constant scalar on $S^3_R$ has a physical-field quadratic cost proportional to $V/R^2\asymp R$, so its thermal variance scales as $R^{-1}$ rather than diverging. The actual interacting limit requires its correct volume normalization and the cancellations between transverse bosonic and fermionic energies. The simple harmonic lower comparison discards those cancellations.

## Scope of available local-moment theorems

[Kozitsky and Pasurek, math-ph/0609045v1](https://arxiv.org/html/math-ph/0609045v1#S2.SS1), Assumption A and Eq. (2.5), establish uniform exponential integrability for positive Euclidean oscillator measures under a superquadratic radial lower bound $V_x(q)\geq A|q|^{2r}+B$ with $r>1$. The SYM commutator potential does not satisfy that lower bound on Cartan directions, and the argument does not include a generic signed time-ordered internal trace.

[Tong, Kuwahara and Gong, arXiv:2411.10759v4](https://arxiv.org/abs/2411.10759v4) control local occupation moments for a high-temperature Bose–Hubbard class. No uniform identification of that class, its temperature window, and its constants with the regulated SYM sequence has been obtained here. Such a theorem is relevant as a method, not an available bound for this observable.

## Result

At fixed positive scalar mass and fixed ultraviolet cutoff, the quantum pressure argument removes volume from the local second-moment estimate. It does not yet remove volume from the required local sixth moment for the full gauge–Yukawa Hamiltonian. Exact comparison models show how that stronger estimate can work under additional structure and why mass uniformity is a separate demand. A controlled local quantum moment estimate, followed by the continuum composite and prescribed flat-limit control, remains necessary before this route can bound the SYM midpoint.
