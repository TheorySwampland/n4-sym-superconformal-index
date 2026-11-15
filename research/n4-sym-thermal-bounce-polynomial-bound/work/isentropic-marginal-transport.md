# Isentropic removal of the conserved thermal response

The uniform marginal midpoint source has an exactly computable component along the conserved Hamiltonian. A canonical isentropic coupling path removes that component before applying the unknown local conditional and escort estimates. At every point on this path the state remains the ordinary canonical Gibbs state; entropy fixes its temperature as the coupling changes.

For a flat conformal plasma, the compensation is determined by the ordinary pressure:

\[
\alpha_E=-\frac{a_N'(s)}{3a_N(s)},\qquad
\beta(s)=\beta(s_0)\left[\frac{a_N(s)}{a_N(s_0)}\right]^{1/3},
\qquad p_N=T^4a_N(s),\quad s=\log\lambda.
\]

This is a theory-specific removal of a conserved response, not a bound on an arbitrary new covariance. It also identifies a limit: the remaining source still has genuine diagonal matrix elements in the actual SYM spectrum, so it cannot generally be converted into an exponentially localized commutator filter. The conditional heat embedding and unequal-state estimates remain necessary for that remainder.

## Exact finite-regulator decomposition

Let $H(s)$ be a finite-volume regulated Hamiltonian, independent of the inverse temperature $\beta$, and write

\[
\mathsf R=Z^{-1}e^{-\beta H},\qquad V=\partial_sH,
\qquad H^c=H-\langle H\rangle,\qquad V^c=V-\langle V\rangle.
\tag{1}
\]

All expectation values in this section use $\mathsf R$. Assume $\operatorname{Var}(H)>0$ and define

\[
\boxed{
\alpha_E=\frac{\operatorname{Cov}(V,H)}{\operatorname{Var}(H)},
\qquad V_\perp^c=V^c-\alpha_E H^c.
}
\tag{2}
\]

Because $H$ commutes with $\mathsf R$, its ordinary, midpoint, and BKM pairings with $V$ coincide. Hence

\[
\langle V_\perp^c,H^c\rangle_{\mathsf R,1/2}=0,
\qquad
\langle V_\perp^c,H^c\rangle_{\mathsf R,\mathrm{BKM}}=0.
\tag{3}
\]

The coefficient (2) is unaffected by a scalar shift of $H$, or by a change $V\mapsto V+i[K,H]$ of the coupling connection. Indeed, the trace of $i[K,H]$ against $\mathsf RH^c$ vanishes. Thus this component is not a convention-dependent off-diagonal vacuum dressing.

For the thermal-scale common connection $\mathcal A_\beta$ constructed in [thermal-scale-marginal-dressing.md](thermal-scale-marginal-dressing.md), the exact midpoint tangent is

\[
\partial_s\mathsf R+i[\mathcal A_\beta,\mathsf R]
=-\beta\mathsf R^{1/2}V^c\mathsf R^{1/2}.
\tag{4}
\]

Since $\partial_\beta\mathsf R=-\mathsf RH^c$, (2) gives the exact splitting

\[
\boxed{
\partial_s\mathsf R+i[\mathcal A_\beta,\mathsf R]
=\alpha_E\beta\partial_\beta\mathsf R
-\beta\mathsf R^{1/2}V_\perp^c\mathsf R^{1/2}.
}
\tag{5}
\]

This identity survives restriction to any fixed local algebra. In the midpoint coarse-graining notation of [conditional-midpoint-response.md](conditional-midpoint-response.md), the remaining local source is exactly $\mathcal E_B(V_\perp^c)$.

There is a genuine global positive reduction at the regulator level:

\[
\|V_\perp^c\|_{\mathsf R,1/2}^2
=\|V^c\|_{\mathsf R,1/2}^2
-\frac{\operatorname{Cov}(V,H)^2}{\operatorname{Var}(H)}.
\tag{6}
\]

The same subtraction holds for the residual BKM tangent norm, because its filter $m_\beta(\operatorname{ad}_H)$ is the identity on $H^c$. This does not prove that the local conditional norm decreases: coarse graining need not preserve the orthogonality in (3). The compensated local source is a different, specified remaining quantity, not an assumed smaller one.

## Entropy fixes the compensation exactly

Let $S_{\rm can}=\beta\langle H\rangle+\log Z$ be the canonical entropy. Direct Duhamel differentiation gives

\[
\partial_sS_{\rm can}=-\beta^2\operatorname{Cov}(V,H),
\qquad
\partial_\beta S_{\rm can}=-\beta\operatorname{Var}(H).
\tag{7}
\]

Consequently the ordinary differential equation

\[
\boxed{\frac{d\log\beta}{ds}=-\alpha_E}
\tag{8}
\]

keeps $S_{\rm can}$ constant, exactly at the finite regulator. Along this path,

\[
\boxed{
\frac{d\mathsf R}{ds}+i[\mathcal A_{\beta(s)},\mathsf R]
=-\beta(s)\mathsf R^{1/2}V_\perp^c\mathsf R^{1/2}.
}
\tag{9}
\]

Only first coupling derivatives are used. The contact term $\langle\partial_s^2H\rangle$ that obstructs replacing a positive marginal susceptibility by a pressure Hessian is absent from (2), (7), and (9).

The vacuum is independent of $\beta$. Moreover $QH\Omega=0$ after vacuum-energy subtraction, so removing $\alpha_EH$ changes neither the off-diagonal thermal-scale connection nor the damped vacuum residual. Their kernels are simply evaluated at the current $\beta(s)$. The common boundary connection remains present for both states and must still be treated as the signed paired functional.

## Conformal plasma coefficient

In a homogeneous flat conformal thermal phase, let the differentiable pressure be

\[
p_N(s,T)=T^4a_N(s),\qquad
\varepsilon_N=3T^4a_N(s),\qquad
\langle M_s\rangle_\beta=-T^4a_N'(s).
\tag{10}
\]

Here the last identity uses the same renormalized primary/source convention as the prior marginal notes. It can equivalently be replaced by the actual marginal one-point function in the formulas below.

The leading extensive thermodynamic quantities are

\[
\operatorname{Var}(H)=12a_N\,\mathcal V_3\beta^{-5},
\qquad
\operatorname{Cov}(V,H)=-4a_N'\,\mathcal V_3\beta^{-5}.
\tag{11}
\]

The volume cancels in their ratio:

\[
\boxed{
\alpha_E=-\frac{a_N'}{3a_N}
=\frac{\langle M_s\rangle_\beta}{\varepsilon_N}.
}
\tag{12}
\]

Integrating (8) gives

\[
\boxed{\beta(s)=\beta(s_0)
\left[\frac{a_N(s)}{a_N(s_0)}\right]^{1/3}.}
\tag{13}
\]

The ordinary entropy density $4a_NT^3$ is constant on this path. Equation (13) requires the indicated differentiable thermodynamic limit; the exact finite-regulator identity is (8). No uniform interchange of the complete coupling derivative with the prescribed sphere-to-flat limit is inferred from the pressure formula alone.

The endpoint temperature can be fixed to the one in the problem by selecting the anchor temperature using (13). The local algebra may remain the same fixed ball throughout. Its radius-to-temperature ratio changes explicitly, so the available above-one order interval must be chosen uniformly over the resulting geometric range. This does not alter the original probe, thermal prescription, or continuation path; it changes only an auxiliary route for proving the local comparison.

## Actual SYM size and a sign test

At the retained planar strong-coupling order,

\[
a_N(s)=\frac{\pi^2N^2}{8}
\left[1+\frac{15}{8}\zeta(3)\lambda^{-3/2}+\cdots\right].
\]

The normalization and primary source are recorded in [small-ball-marginal-response.md](small-ball-marginal-response.md). Equation (12) gives

\[
\boxed{\alpha_E=
\frac{15}{16}\zeta(3)\lambda^{-3/2}+\cdots.}
\tag{14}
\]

Along $\lambda_N=\sqrt N$, the displayed coefficient is $O(N^{-3/4})$. At weak coupling the free pressure is $a_{\rm free}=\pi^2(N^2-1)/6$, from the eight bosonic and eight fermionic adjoint degrees of freedom. The leading planar free-to-infinite-coupling entropy path therefore changes $\beta$ by the finite factor $(3/4)^{1/3}$. Neither this endpoint ratio nor (14) is a uniform finite-rank theorem for the entire coupling path.

There is also a useful one-sided statement when the full local divergence is finite. Conformal scaling and data processing under nested balls imply that

\[
\widetilde D_q(\omega_\beta|_{B_R}\Vert\omega_0|_{B_R})
=F_{q,N,s}(R/\beta),\qquad F_{q,N,s}\ \text{is nondecreasing},
\tag{15}
\]

for every order in the data-processing range. Therefore the conserved part of (5) contributes

\[
\boxed{\alpha_E\beta\partial_\beta\widetilde D_q\leq0
\quad\text{if}\quad\alpha_E\geq0.}
\tag{16}
\]

A one-sided derivative can be used when an ordinary derivative does not exist. This uses the full continuum ball comparison, not an arbitrary finite subalgebra whose temperature response need not have the same sign. It does not prove that the divergence is finite in the first place. The sign $\alpha_E\geq0$ is equivalent to a nonpositive pressure coupling derivative, known at the displayed strong-coupling order but not proved here for the exact sequence.

## Complete paired formula on the isentropic path

Retain the centered gradients $P_q,Q_q$ and the joint boundary functional $\mathfrak C_q$ of [conditional-midpoint-response.md](conditional-midpoint-response.md). The paired derivative along (8) is exactly

\[
\boxed{
\frac d{ds}\widetilde D_q
=-\beta\langle\mathcal E_B(V_\perp^c),P_q\rangle_{\rho,1/2}
+\delta_{\sigma,\beta}^{\rm vac}(Q_q)
+\operatorname{Tr}(\mathcal A_{\beta,\partial}\mathfrak C_q).
}
\tag{17}
\]

The known vacuum bound applies at the current $R/\beta(s)$. The common source still annihilates the local algebra and its commutant before estimating its cross-cut part. The remaining conditional thermal source has the actual energy-density combination

\[
M_s-\alpha_E T_{00}
\tag{18}
\]

in the homogeneous flat limit. Its spatial integral, not each local point, is orthogonal to the conserved energy under the global thermal covariance.

In standard linear hydrodynamic projection, (12) is precisely the coefficient of the energy-density fluctuation in the marginal density: $\partial\langle M_s\rangle/\partial\varepsilon=\langle M_s\rangle/\varepsilon=\alpha_E$ at fixed coupling. R symmetry, spatial parity, and zero chemical potentials eliminate linear overlap of the scalar singlet with R-charge and momentum densities. Thus (18) removes its linear energy hydrodynamic component. This interpretation does not imply a gap for every remaining mode, nor cancellation of a finite spatial screening pole.

## Nontrivial selected response remains

Removing the conserved component does not set the coupling response to zero. For the selected small-ball stress/marginal terms, let

\[
A_T=\frac{256}{105C_T},\qquad A_M=\frac{64}{315C_M},
\qquad D_{q,[T,M]}^{(2)}=F_4(q)r^8[A_Ta_N^2+A_M(a_N')^2].
\]

Since $r'/r=\alpha_E$ on (13), their compensated derivative is

\[
\boxed{
\frac d{ds}D_{q,[T,M]}^{(2)}
=F_4(q)r^8\left[
-\frac23A_Ta_Na_N'
+A_M\left(2a_N'a_N''-\frac83\frac{(a_N')^3}{a_N}\right)
\right].
}
\tag{19}
\]

For the actual escort relative-entropy coefficient, replace $F_4(q)$ by $E_4(q)$ from [small-ball-renyi-response.md](small-ball-renyi-response.md). At the leading strong-coupling stress order,

\[
\boxed{
\frac d{ds}D_{q,[T]}^{(2)}\big|_{\rm isentropic}
=F_4(q)\frac{\pi^8\zeta(3)}{140}
N^2r^8\lambda^{-3/2}+\cdots.
}
\tag{20}
\]

The displayed sign is positive, in contrast with the negative fixed-temperature coefficient. The removed temperature component is $-\pi^8\zeta(3)N^2r^8\lambda^{-3/2}/35$, so adding it back reproduces the earlier fixed-temperature value. This checks the exact compensation and shows that a favorable conserved contribution must not be counted twice. These remain selected state-OPE coefficients with the prior remainder limitations.

## Why the remainder is not another local commutator

For nonzero energy transfer, the residual thermal sandwich can be written spectrally using

\[
(\delta\mathsf R_\perp)_{mn}
=\frac{\beta}{2\sinh[\beta(E_m-E_n)/2]}
[\mathsf R,V_\perp]_{mn},\qquad E_m\ne E_n.
\tag{21}
\]

The multiplier has an inverse-frequency pole. Its real-time kernel has a nondecaying hyperbolic-tangent part, unlike the exponentially decaying common connection kernel. At exactly zero energy transfer the commutator vanishes while the residual diagonal tangent need not vanish. Orthogonality to $H$ in (3) removes one thermal covariance component, not every diagonal matrix element.

There is an actual SYM check. On the sphere, a protected nonvacuum primary state has coupling-independent energy $E_A=\Delta_A/\mathcal R$, so $V_{AA}-V_{00}=0$ in the corresponding conformal spectral connection. Nevertheless

\[
(V_\perp)_{AA}-(V_\perp)_{00}=-\alpha_E E_A
\tag{22}
\]

whenever $\alpha_E\ne0$. A commutator with $H$ has zero diagonal difference in every energy eigenbasis. Hence the compensated source cannot generally be represented solely as such a commutator, already in protected states of the actual theory. Unprotected states add the independent diagonal data $\partial_s\Delta_A$ and their mixing. No exponentially localized real-time commutator formula for the entire remaining thermal source follows from the known dressing.

## Scope

The conserved-energy component and its canonical temperature compensation are now explicit, connection independent, and determined by actual thermal one-point data. The isentropic path gives a non-tautological way to remove that component while keeping every state canonical and preserving the target endpoint. The remaining conditional estimate can be directed at the specified source (18), with its conserved scalar overlap removed.

A local midpoint heat embedding or another weighted conditional bound for this source is still unproved. The unequal-state gradient norms, signed cross-cut shells, positive-coupling anchor, and nonlinear transport remainder also remain open. Equation (22) explains why the remaining source cannot be eliminated by repeating the unitary-filter construction. No proof or counterexample to the polynomial bounce proposition is claimed.
