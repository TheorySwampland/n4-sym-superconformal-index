# Conditional pressure contraction and its ultraviolet limitation

The midpoint coarse-graining map obeys an exact noncommutative pressure contraction. Its proof uses relative-entropy data processing, not an operator Jensen inequality for the exponential. This gives a legitimate route from a global source pressure to the conditional pressure used in [unequal-gradient-moment.md](unequal-gradient-moment.md).

For the sharply timed marginal source, however, the proposed global upper bound has a positive ultraviolet-divergent curvature fixed by the actual protected SYM identity coefficient. Even compact spatial support and the isentropic energy subtraction do not remove that global obstruction. The conditional pressure can still be better behaved; a divergent upper bound does not establish its divergence.

## Exact contraction

At a faithful finite regulator, let $\mathsf R$ be the global thermal state and $\rho$ its restriction to the chosen local algebra. Use the midpoint map and its dual Petz map from [conditional-midpoint-response.md](conditional-midpoint-response.md):

\[
\mathcal E_B(V)=\rho^{-1/2}
\operatorname{Tr}_{B^c}(\mathsf R^{1/2}V\mathsf R^{1/2})\rho^{-1/2},
\]

\[
\mathcal R_B(\tau)=\mathsf R^{1/2}
[\rho^{-1/2}\tau\rho^{-1/2}\otimes1]\mathsf R^{1/2},
\qquad \mathcal R_B(\rho)=\mathsf R.
\tag{1}
\]

The same statements hold for a compatible finite-algebra inclusion with the tracial conditional expectation, so a physical gauge-theory tensor factorization is not required.

For any Hermitian source $V$, define

\[
\Psi_\rho(t;\mathcal E_BV)
=\log\operatorname{Tr}e^{\log\rho+t\mathcal E_BV},
\qquad
\Psi_{\mathsf R}(t;V)
=\log\operatorname{Tr}e^{\log\mathsf R+tV}.
\tag{2}
\]

Then

\[
\boxed{\Psi_\rho(t;\mathcal E_BV)\leq\Psi_{\mathsf R}(t;V),
\qquad t\in\mathbb R.}
\tag{3}
\]

The Gibbs variational principle proves this directly:

\[
\begin{aligned}
\Psi_\rho(t;\mathcal E_BV)
&=\sup_\tau\{t\operatorname{Tr}[\mathcal R_B(\tau)V]
-D(\tau\Vert\rho)\}\\
&\leq\sup_\tau\{t\operatorname{Tr}[\mathcal R_B(\tau)V]
-D(\mathcal R_B(\tau)\Vert\mathsf R)\}\\
&\leq\Psi_{\mathsf R}(t;V).
\end{aligned}
\tag{4}
\]

The first inequality is ordinary relative-entropy data processing for the CPTP map $\mathcal R_B$. No monotonicity of a Petz moment above order two is used. No claim that the scalar exponential is operator convex on the real line is needed.

State preservation implies $\operatorname{Tr}\rho\mathcal E_BV=\operatorname{Tr}\mathsf RV$. Thus (3) also holds after linear centering of both sources. In particular, it applies to the isentropic source $V_\perp^c$ whenever its regulated source pressure is defined.

## What the variational formula retains

Equation (4) also identifies what is lost in the global estimate. The conditional pressure optimizes only over recovered states and retains the extra nonnegative information cost

\[
D(\tau\Vert\rho)-D(\mathcal R_B(\tau)\Vert\mathsf R).
\tag{5}
\]

Discarding both restrictions can introduce a large source cost that the local pressure never sees. For example, an exactly factorized spectator and a centered source confined to it give $\mathcal E_B(V_{\rm spectator})=0$, although the global source pressure need not vanish. This is an algebraic cancellation statement, not a substitute thermal model for SYM.

For an interacting thermal state, obtaining a local upper bound requires either retaining this recovered-state variational restriction or proving a source-localization estimate before applying (3). The unrestricted global pressure is not automatically a local-volume quantity.

## Actual marginal ultraviolet curvature

For a compact real spatial profile $w$, let

\[
V(w)=\int d^3x\,w(x)M_s(0,x),\qquad
C_M=\frac{12c_N}{\pi^4}.
\tag{6}
\]

At a fixed finite sphere radius and rank, the centered global affine pressure has curvature

\[
\Psi_{\mathsf R}''(0;V(w)^c)
=\int_0^1du\,
\operatorname{Tr}\mathsf R^uV(w)^c\mathsf R^{1-u}V(w)^c
=\frac1\beta\int_0^\beta d\tau\,
\langle V(w;\tau)V(w;0)\rangle_{\beta,c}.
\tag{7}
\]

The protected identity Wilson coefficient gives the short-distance term

\[
\langle V(w;\tau)V(w;0)\rangle_{\beta,c}
\sim\frac{\pi^2C_M}{8\tau^5}\|w\|_2^2,
\tag{8}
\]

with the same singularity at the other KMS endpoint. Curvature and nonidentity thermal terms are lower order in the local ultraviolet expansion. Cutting the two Euclidean endpoints at distance $\delta$ yields

\[
\boxed{
\Psi_{\mathsf R,\delta}''(0;V(w)^c)
\sim\frac{\pi^2C_M}{16\beta}\|w\|_2^2\delta^{-4}
=\frac{3c_N}{4\pi^2\beta}\|w\|_2^2\delta^{-4}.
}
\tag{9}
\]

The displayed coefficient uses the stated Euclidean endpoint cutoff; a different ultraviolet regulator can change that numerical coefficient while retaining the positive divergence. The source convention and the positive spectral interpretation are detailed in [affine-source-pressure.md](affine-source-pressure.md). The coefficient is vacuum-protected; the full thermal correlator is not. Linear centering does not change the curvature. Subtracting a multiple of the total Hamiltonian does not cancel its high-energy off-diagonal marginal transitions; at a fixed finite sphere the energy variance and the marginal-energy covariance are finite after the stated thermodynamic renormalization.

Thus a uniform bound $\Psi_{\mathsf R}(\pm t;V^c)\leq A c_Nt^2$ on a fixed interval cannot be obtained by removing the cutoff in this affine source family. Applying (3) after replacing its right side by a renormalized physical coupling pressure would change the source being bounded.

## Physical coupling pressure is a different function

For a differentiable Hamiltonian family, the physical pressure curvature contains the source contact

\[
\frac{d^2}{ds^2}\log\operatorname{Tr}e^{-\beta H(s)}
=\beta^2\langle V^c,V^c\rangle_{\mathsf R,\mathrm{BKM}}
-\beta\langle\partial_s^2H\rangle.
\tag{10}
\]

The affine pressure in (2) has only the first term, with the appropriate change of source parameter. A finite ordinary coupling derivative of the renormalized pressure therefore does not bound the positive curvature in (7).

There is a particularly explicit canonical SYM illustration. In unrescaled gauge-invariant bosonic variables and canonical fermions, write

\[
H(s)=K_g+U_g+H_F,
\qquad V_s=K_g-U_g,
\qquad K_g\propto g_{\rm YM}^2,\quad U_g\propto g_{\rm YM}^{-2}.
\tag{11}
\]

For $|\eta|<1$, the nonlinear family

\[
\boxed{
H_{\rm comp}(\eta)
=H-\eta V_s-[1-\sqrt{1-\eta^2}]H_F
=\sqrt{1-\eta^2}\,H(s-\operatorname{artanh}\eta)
}
\tag{12}
\]

has the same first source derivative as the affine family $H-\eta V_s$ but a nonzero second contact. Its positivity follows from that of the actual Hamiltonian. Omitting the fermionic completion changes the Coulomb multiplet cancellation at order $\eta^2$; the physical root-pair calculation and its regulator qualification are recorded in the companion affine-source note.

Equation (12) is a canonical-variable illustration, not an identification of every unrenormalized canonical density with the conformal marginal primary in (6). Derivative/equation-of-motion connection terms and nonlinear source counterterms must remain specified. At finite sphere radius the positive conformal scalar mass can stabilize a negative large-background linear contribution. No finite-sphere runaway or universal continuum tilted-state nonexistence follows solely from the flat root-pair coefficient.

## Result and remaining local estimate

The pressure contraction (3) is valid and preserves the noncommutative source ordering. The actual SYM curvature (9) shows that its most direct global affine upper bound is not cutoff uniform, even for compact spatial support. The known ordinary equation of state and the isentropic compensation do not remove the missing nonlinear source contact.

This is not a divergence theorem for $\Psi_\rho(t;\mathcal E_BV)$. The conditional map contains midpoint damping and local inverse-state factors, and its pressure must be estimated as that particular local quantity. A valid alternative may use a localized or filtered source with a controlled pressure, but its relation to the exact escort pairing must be retained. The companion note gives one filtered quadratic estimate; it does not claim a new pressure interval or a polynomial-rank bound from it.

The centered local Petz cumulant, the actual conditional source pressure or filtered replacement, and the signed cross-cut contribution remain open. The current result closes the mathematical data-processing step and isolates the actual ultraviolet/contact obstruction to using ordinary physical-coupling free energy as its missing input.
