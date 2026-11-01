# Fermion current energy obstruction

## Result

Canonical fermion anticommutation relations, color gauge invariance, R-symmetry averaging, and an \(O(N^2)\) energy expectation do not imply an \(O(N^2)\) upper bound on a collective fermionic current covariance. Explicit color-singlet Fock states have covariances of order \((N^2-1)^2\), including at two distinct sites after symmetry averaging. Centered scalar Gaussians give these states energy of order \(N^2-1\) at a fixed canonical cutoff.

This rules out a state-independent linear-energy or elementary Casimir estimate for the relevant current bilinears. It does not establish large fluctuations in the selected Gibbs plasma, and it is not a counterexample to thermal reflection positivity or to the proposed continuation. No family satisfying the question's stipulated locally uniform integrated-strip limit is constructed. Controlling the Gibbs weights remains essential.

## Canonical setting

Write \(d_A=N^2-1\). At a regulator site, use eight complex fermion modes per adjoint color,

\[
\{c_{a\alpha A},c^\dagger_{b\beta B}\}
=\delta_{ab}\delta_{\alpha\beta}\delta_{AB},
\qquad
a=1,\ldots,d_A,\quad \alpha=1,2,\quad A=1,\ldots,4.
\tag{1}
\]

These are the four Weyl flavors and their two spin components. The chosen R-generator is \(T=\operatorname{diag}(1,-1,0,0)/2\). Define the canonical spatial bilinear

\[
\mathcal J_i^T=\sum_a c_a^\dagger(\sigma_i\otimes T)c_a.
\tag{2}
\]

An overall Weyl-current sign does not affect the statements below. The physical current density has the usual additional cutoff normalization; all color comparisons use the same normalization. Equation (2) is the local canonical fermion bilinear. A point-split exactly conserved lattice current may contain links and neighboring fields; its detailed regulator identity must not be silently replaced by (2).

The color action on a filled adjoint wedge is trivial: \(\det\operatorname{Ad}g=1\) for \(g\in SU(N)\). Filling one chosen spin/flavor mode for every adjoint color therefore produces a local color singlet. Products of such fully filled modes remain singlets, and R or spin rotations commute with color.

## Collective R-Casimir

For comparison, the local fermion R-charge is

\[
\mathcal Q^T=\frac12\sum_{a,\alpha}
(n_{a\alpha1}-n_{a\alpha2}).
\]

There are \(r=2d_A\) copies of the R-symmetry fundamental. Filling flavors 1 and 2 in every copy gives a highest-weight vector of the \(SU(4)\) representation with Dynkin labels \([0,r,0]\). It is a color singlet. The full R-multiplet remains a color singlet because the two group actions commute.

With \(\operatorname{tr}_{\mathbf4}T^aT^b=\delta^{ab}/2\), its Casimir is

\[
C_2([0,r,0])=\frac{r^2}{2}+2r
=2d_A^2+4d_A.
\tag{3}
\]

Indeed, its highest weight is \(r\omega_2\), with \(\omega_2^2=1\), \((\omega_2,\rho)=2\), and \(C_2(\Lambda)=(\Lambda,\Lambda+2\rho)/2\). The invariant density matrix on this multiplet has zero R-charge mean and

\[
\left\langle(\mathcal Q^T)^2\right\rangle
=\frac{2d_A^2+4d_A}{15}.
\tag{4}
\]

Thus neither Gauss projection nor averaging over the exact R-symmetry reduces the possible charge covariance to order \(d_A\). This differs from the Yukawa force in [yukawa-force-bound.md](yukawa-force-bound.md): that color-generator square is multiplied by \(g^2=\lambda/N\). The flavor-current Casimir has no corresponding factor that removes its quadratic color growth.

## Spatial current construction

Choose \(i=3\) temporarily and diagonalize \(\sigma_3\). The positive eigenmodes of \(\sigma_3\otimes T\) are \((\uparrow,1)\) and \((\downarrow,2)\), each of eigenvalue \(1/2\). Fill both for every color:

\[
|\Omega\rangle
=\prod_{a=1}^{d_A}
c^\dagger_{a\uparrow1}c^\dagger_{a\downarrow2}|0\rangle.
\tag{5}
\]

This color singlet satisfies \(\langle\mathcal J_3^T\rangle=d_A\). Its one-particle projector is

\[
P_+=\frac12(P_1+P_2)\otimes\mathbf1_2
+T\otimes\sigma_3,
\tag{6}
\]

where \(P_A\) projects onto R-flavor \(A\). Average the density matrix of (5) over \(SU(4)_R\) and the spin \(SU(2)\). The mean current vanishes. Under these rotations the current expectation in an individual rotated state is

\[
d_A\,D^{(15)}_{TT}(U_R)\,D^{(3)}_{33}(U_s),
\]

because \(\operatorname{tr}(T^2)=1/2\) and \(\operatorname{tr}(\sigma_3^2)=2\). Haar orthogonality gives mean squares \(1/15\) and \(1/3\), respectively. Since the variance in each constituent state is nonnegative,

\[
\boxed{\left\langle(\mathcal J_i^T)^2\right\rangle
\geq\frac{d_A^2}{45}.}
\tag{7}
\]

The spin average is a well-defined Fock-space operation even when a spatial lattice preserves only a discrete rotation group. It should not be interpreted as an additional exact symmetry of a particular lattice Hamiltonian. The energy estimates below remain valid throughout that average.

Now put the same rotated state at two distinct sites \(x,y\), taking a product conditioned on \((U_R,U_s)\), and perform one common group average. Each site still has zero mean after averaging, but conditional factorization gives the exact separated covariance

\[
\boxed{\langle\mathcal J_i^T(x)\mathcal J_i^T(y)\rangle
=\frac{d_A^2}{45},\qquad x\neq y.}
\tag{8}
\]

All states used in this construction are color singlets. Correlating the orientation is necessary; independent group averages at the two sites would erase the covariance.

## Contact removal

For \(J_M(x)=c_x^\dagger M c_x\), the equal-time CAR identity is

\[
J_M(x)J_M(y)
=\delta_{xy}\,c_x^\dagger M^2c_x
-\sum_{a,b,c,d}M_{ab}M_{cd}
c^\dagger_{x,a}c^\dagger_{y,c}c_{x,b}c_{y,d}.
\tag{9}
\]

The screening finite-difference weight is

\[
w_Q(s)=1-2\cos(Qs)+\cos(\sqrt2Qs),
\qquad w_Q(0)=0.
\tag{10}
\]

It removes the one-body contact term in (9). The remaining separated four-fermion covariance is not constrained to order \(d_A\) by CAR; equation (8) is an explicit demonstration. Choosing a small nonzero separation with \(w_Q(s)>0\), the two-site contribution to the algebraically corresponding weighted quadratic form is \(2w_Q(s)d_A^2/45\). Translating and averaging the pair on a finite periodic lattice preserves this color scaling and makes that quadratic form translation invariant.

This statement concerns the equal-time weighted form only. These trial states have not been shown to be stationary Gibbs states, and no spatial screening representation or positivity theorem for them is assumed. In the actual thermal problem, positivity of \(\mathcal B(Q)\) comes from the transfer spectral measure, not from CAR or the sign-changing position weight. The calculation explains why removing the ultraviolet contact term does not retain an elementary CAR upper bound on the surviving thermal four-point expectation.

## Regulated energy

The current covariance can coexist with an energy expectation of order \(d_A\) in the actual canonical interaction algebra. Tensor the fermion state with a centered, gauge-invariant scalar Gaussian

\[
\Psi_m(X)\propto\exp\left[-\frac m2
\sum_{I=1}^{6}\sum_a(X_I^a)^2\right],
\qquad m>0.
\]

Then \(\langle(X_I^a)^2\rangle=1/(2m)\) and \(\langle(P_I^a)^2\rangle=m/2\). In the local canonical matrix Hamiltonian with curvature mass \(m_R=1/R\),

\[
\begin{aligned}
\langle T_X+V_{\mathrm{mass}}\rangle
&=\frac32d_A\left(m+\frac{m_R^2}{m}\right),\\
\langle V_4\rangle
&=\frac{15\lambda}{8m^2}d_A,\\
\langle H_Y\rangle&=0.
\end{aligned}
\tag{11}
\]

The quartic formula uses \(V_4=g^2\sum_{I<J}\|[X_I,X_J]\|^2/2\) and \(f^{abc}f^{abc}=Nd_A\). The Yukawa mean vanishes because the Gaussian is centered and the trial density matrix factors between scalar coordinates and fermions. Its operator norm need not be small. Averaging the fermion state does not change these conclusions.

For a canonical spatial lattice of spacing \(a\), use \(X=a^{3/2}\phi\). Independent centered Gaussians at every site give

\[
\begin{aligned}
\langle T_X+V_{\mathrm{mass}}\rangle
&=\frac32d_A n_s\left(m+\frac{m_R^2}{m}\right),\\
\langle V_{\mathrm{grad}}\rangle
&=\frac{3d_A n_\ell}{ma^2},\\
\langle V_4\rangle
&=\frac{15\lambda d_A n_s}{8m^2a^3},
\qquad \langle H_Y\rangle=0.
\end{aligned}
\tag{12}
\]

Here \(n_s\) is the number of sites and \(n_\ell\) counts undirected nearest-neighbor links in the gradient convention \(\sum_{\langle xy\rangle,I}\|X_x-\operatorname{Ad}U_{xy}X_y\|^2/(2a^2)\). Adjoint transport preserves the norm, so (12) is independent of the link values.

Constant normalized wavefunctions of compact links have zero electric energy and are gauge invariant. A standard Wilson magnetic term satisfies

\[
0\leq H_{\mathrm{mag}}\leq\frac{2N^2}{\lambda a}n_p,
\]

where \(n_p\) is the number of plaquettes and the magnetic convention is \(\sum_p(N-\operatorname{Re}\operatorname{tr}U_p)/(g^2a)\). Its contribution is therefore also \(O(d_A)\) at fixed cutoff and lattice size. Local color-singlet fermion states have zero intersite one-body hopping expectation; a finite-degree hopping or on-site regulator term is in any case bounded by \(C_{\mathrm{kin}}d_A n_s/a\), with the regulator multiplicity included in \(C_{\mathrm{kin}}\).

Thus these Gauss-invariant trial density matrices have energy \(O(d_A)\), while (7)–(8) remain \(O(d_A^2)\). This is a regulated canonical calculation, not a claim that a particular lattice action already reproduces the renormalized continuum current at finite \(a\). Counterterms, extra regulator species and a point-split current must be counted in any proposed continuum comparison.

## Consequence for the thermal estimate

Because \(C_J\propto d_A\), the possible covariances above remain of order \(d_A\) after vacuum-current normalization. An upper bound linear in a generic \(O(d_A)\) total-energy expectation therefore cannot be the missing estimate. Quantum Fisher information or uncertainty inequalities do not remove the need for a state-dependent covariance bound; the positive double-commutator estimates in [current-fsum.md](current-fsum.md) additionally face the ultraviolet issue already recorded there.

The selected Gibbs state can suppress the trial configurations through their energy and entropy weights. Nothing here determines those weights or their connected correlations. A useful proof for \(\mathcal B(Q)\) must exploit that thermal structure, exact current conservation with its regulator terms, or another dynamical estimate. Neither the sharp Yukawa force color bound nor CAR contact cancellation alone provides it.
