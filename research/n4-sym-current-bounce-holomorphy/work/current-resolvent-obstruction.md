# Current resolvent and energy control

## Result

At a canonical cutoff, the physical-time sum rule bounds the nonstatic transverse finite difference by a bare energy-component expectation. The bound retains all interactions but diverges when the cutoff is removed. A supersymmetric massive oscillator sector explains why total-energy or virial control cannot simply repair it: the current's double commutator grows with the interaction-generated mass even when the vacuum energy cancels. Its exact susceptibility remains uniformly bounded because the spectral resolvent suppresses that mass.

The calculation therefore identifies a necessary feature of a successful interaction estimate: retain the resolvent during the estimate. It does not establish the required continuum bound for the full SYM plasma.

## Exact cutoff estimate

Use the unnormalized current \(J_1\), and let \(F_{n,\Lambda}(k)\) be its canonical current autocorrelation at a fixed volume and ultraviolet regulator, per unit volume. Define

\[
D_{k,\Lambda}
=\frac1V\left\langle
[J_1(-k),[H,J_1(k)]]
\right\rangle,
\qquad \omega_n=2\pi nT.
\]

The adjoint-paired spectral form, or its two Hermitian real components, gives for \(n\neq0\)

\[
0\leq F_{n,\Lambda}(k)
\leq\frac{D_{k,\Lambda}}{\omega_n^2}.
\tag{1}
\]

Any seagull contact used to define a background-source Hessian is kept separate from this canonical operator covariance. Define the transverse combination

\[
B_{n,\Lambda}^J(Q)
=F_{n,\Lambda}(0)-2F_{n,\Lambda}(Q)
+F_{n,\Lambda}(\sqrt2Q),
\qquad k_1=0.
\]

Dropping its negative term and using (1) proves

\[
B_{n,\Lambda}^J(Q)
\leq\frac{D_{0,\Lambda}+D_{\sqrt2Q,\Lambda}}{\omega_n^2}.
\tag{2}
\]

This upper inequality does not require finite-cutoff spatial rotation invariance. The nonnegative lower bound belongs to a regulator preserving the relevant spatial transfer representation, or to the continuum combination established in [transverse screening difference](transverse-screening-difference.md).

For the canonical transverse current algebra, when the two double commutators equal the same \(D_\Lambda\), the exact sum is

\[
\begin{aligned}
\mathcal B_{\mathrm{ns},\Lambda}^J(Q)
&:=T\sum_{n\neq0}B_{n,\Lambda}^J(Q)\\
&\leq 2TD_\Lambda
\sum_{n\neq0}\frac1{(2\pi nT)^2}
=\boxed{\frac{\beta D_\Lambda}{6}}.
\end{aligned}
\tag{3}
\]

Here \(\sum_{n\neq0}n^{-2}=\pi^2/3\). For a point-split conserved regulator current, use (2) with its actual \(D_k\), including all link and contact contributions; momentum independence must not be imposed on those corrections. Division by \(C_J\) converts (2)–(3) to the normalized current convention.

The [canonical current identity](current-fsum.md) expresses the formal transverse \(D_\Lambda\) in terms of gradient, scalar commutator, fermionic kinetic, and Yukawa energies. Its vacuum term grows as \(C_J\Lambda^4\), so (3) has scale \(\beta C_J\Lambda^4\), rather than the desired finite scale \(C_J(Q^3+T^3)\). The finite vacuum residual of the three-momentum first moment is retained in the transverse note; cancelling contact polynomials does not make that residual zero.

## Supersymmetric mass calibration

Consider two canonical oscillator coordinates with bosonic Hamiltonian

\[
H_B=\frac12(p_x^2+p_y^2+m^2x^2+m^2y^2),
\qquad A=mxy.
\]

Complete the model by supersymmetric fermions whose ground energy cancels the bosonic zero-point energy \(m\). The full ground energy is then zero, while the fermionic Hamiltonian commutes with \(A\). Canonical commutation gives

\[
[A,[H,A]]=m^2(x^2+y^2),
\qquad
D_A=\langle[A,[H,A]]\rangle_0=m.
\tag{4}
\]

Thus no inequality \(D_A\leq C\langle H\rangle+C_0\), with both constants independent of \(m\), holds even in this supersymmetric quadratic system.

The same model also shows the information lost by the moment bound. The operator \(A\) creates the state with one quantum in each oscillator, with

\[
\Delta E=2m,
\qquad |\langle1,1|A|0,0\rangle|^2=\frac14.
\]

Its exact zero-temperature susceptibility is therefore

\[
\boxed{\chi_A(i\omega)
=\frac{m}{4m^2+\omega^2}
\leq\frac1{4|\omega|},\qquad\omega\neq0.}
\tag{5}
\]

The bound follows from \(4m^2+\omega^2\geq4m|\omega|\), and is saturated at \(m=|\omega|/2\). By contrast, replacing the resolvent by \(\omega^{-2}\) gives \(\chi_A\leq m/\omega^2\), which loses uniformity. For a fixed nonzero frequency, the exact susceptibility decreases as \(1/(4m)\) when the mass becomes large.

## Scope in SYM

On a commuting Coulomb background, an off-diagonal fluctuation multiplet has mass \(m=g|v|\). Expanding the actual bosonic R-current contains a term proportional to \(m A_1Y\): it comes from the covariant derivative acting on a charged scalar expectation value. A physical transverse vector polarization and an orthogonal scalar supply the two massive coordinates in the quadratic model above, up to fixed charge and color factors. Their bosonic zero-point energy is cancelled by the fermions in the supersymmetric quadratic multiplet.

This is an obstruction to a state-independent bare-energy estimate along the flat directions. It is a quadratic Coulomb-sector calibration, not an exact finite-temperature calculation for the selected conformal-origin plasma, and not a counterexample to the desired bound on \(\mathcal B(Q)\). The current's exact resolvent can suppress heavy fluctuations, as (5) demonstrates. A full estimate must control that suppression in the interacting expectation instead of first replacing it by the bare first moment.

The separate mismatch between spatial-transfer positivity and the signed physical-frequency density, including an explicit free Landau-cut calculation, is documented in [transverse screening difference](transverse-screening-difference.md). Neither that sign issue nor the mass sensitivity in (4) is resolved by the exact cutoff estimate (3).
