# Yukawa force color bound

## Result

The local Yukawa force in a canonical regulator of \(\mathcal N=4\) SYM has an operator bound with the required planar color scaling. For one scalar direction, in explicitly stated canonical conventions,

\[
\boxed{\sum_a(\mathcal F_I^a)^2
\leq\frac{40}{3}\lambda(N^2-1)\,\mathbf1.}
\tag{1}
\]

This fixed-direction bound is sharp, including on a fermionic color-singlet subspace. It uses the finite adjoint fermion Fock representation and the actual Yukawa Clifford matrix; no positivity of a Euclidean Pfaffian is assumed.

The canonical spatial-lattice force carries an additional \(a^{-3/2}\), where \(a\) is the lattice spacing. Completing scalar squares with (1) controls the Yukawa term without a spurious \(N^4\) estimate. The resulting direct bounds still contain inverse powers of the curvature mass \(m_R=1/R\). Thus the remaining difficulty is infrared and connected thermal-fluctuation control, rather than the elementary color norm of this interaction.

## Canonical convention

Use

\[
\operatorname{tr}_{\mathrm{fund}}T^aT^b=\frac12\delta^{ab},
\qquad f^{acd}f^{bcd}=N\delta^{ab},
\qquad \lambda=g^2N,
\]

and sixteen real canonical Majorana variables per adjoint color at a regulator site,

\[
\{\theta_\alpha^a,\theta_\beta^b\}
=\delta^{ab}\delta_{\alpha\beta}.
\tag{2}
\]

The fermion kinetic term has normalization \(i\theta^TD_t\theta/2\). The six scalar Yukawa couplings inherited from ten-dimensional SYM use six of the real symmetric \(16\times16\) Clifford matrices \(\Gamma_I\). Write the algebraic force as

\[
\mathcal F_I^a=\frac{ig}{2}f^{abc}
\theta_\alpha^b(\Gamma_I)_{\alpha\beta}\theta_\beta^c.
\tag{3}
\]

An overall reversal of the Yukawa convention reverses \(\mathcal F\), leaving its square unchanged. The underlying Hamiltonian term and real symmetric Clifford structure appear, for example, in [Smilga, arXiv:0812.4753, equation (1.4)](https://arxiv.org/html/0812.4753#S1). Only that local algebraic structure is used here, not the thermodynamics of the dimensionally reduced matrix model. Equation (2), rather than an unnormalized complex-fermion shorthand, fixes all factors in the calculation below.

For fixed \(I\), \(\Gamma_I^2=1\). Anticommutation with another Clifford matrix pairs its positive and negative eigenspaces, so each has real dimension eight. An orthogonal change of fermion flavor basis diagonalizes it while preserving (2) and commuting with color transformations.

## Color generator decomposition

Define \((T_{\mathrm{adj}}^a)_{bc}=-if^{abc}\). Within each Clifford eigenspace, pair Majoranas as

\[
c_r^a=\frac{\theta_{2r-1}^a+i\theta_{2r}^a}{\sqrt2},
\qquad r=1,\ldots,4.
\]

The two commuting color generators are

\[
G_\pm^a
=\frac12\sum_{\alpha\in\pm}
\theta_\alpha^b(T_{\mathrm{adj}}^a)_{bc}\theta_\alpha^c
=\sum_{r=1}^4c_r^\dagger T_{\mathrm{adj}}^a c_r.
\tag{4}
\]

The trace of every adjoint generator vanishes, so there is no normal-ordering constant. Equation (3) becomes exactly

\[
\mathcal F_I^a=-g(G_+^a-G_-^a).
\tag{5}
\]

Each eigenspace therefore carries

\[
\mathcal H_\pm=\Lambda^{\bullet}
(\mathfrak{su}(N)_{\mathbb C}\otimes\mathbb C^4).
\]

The choice of complex fermions depends on the scalar direction \(I\). A simultaneous diagonalization for all \(I\) is not asserted or needed for the separate bounds.

## Maximal Casimir

Let \(\rho\) be the Weyl vector and normalize long roots to squared length two. For \(m\) complex adjoint species, the maximal highest weight in the Fock space is \(2m\rho\).

An elementary weight proof suffices. Occupy every positive-root mode in each of the \(m\) species and leave every negative-root mode empty. The resulting weight is \(m\sum_{\alpha>0}\alpha=2m\rho\), and the wedge state is killed by all raising operators. Every other occupation pattern subtracts a nonnegative sum of positive roots from this weight. Hence every highest weight \(\Lambda\) in the Fock space satisfies \(\Lambda\preceq2m\rho\).

With

\[
C_2(\Lambda)=\frac12(\Lambda,\Lambda+2\rho),
\]

dominance implies \(C_2(\Lambda)\leq C_2(2m\rho)\): the difference is the inner product of \(2m\rho-\Lambda\), a positive-root sum, with the strictly dominant weight \(2m\rho+\Lambda+2\rho\), divided by two. Thus

\[
C_{\max}(m)=2m(m+1)\rho^2.
\]

For \(SU(N)\), \(\rho^2=N(N^2-1)/12\). At \(m=4\),

\[
C_\pm:=\sum_a(G_\pm^a)^2
\leq C_{\max}(4)\mathbf1,
\qquad
C_{\max}(4)=\frac{10}{3}N(N^2-1).
\tag{6}
\]

This normalization agrees, at \(m=1\), with the maximal exterior-adjoint Casimir result discussed in [Han, arXiv:1103.3545](https://arxiv.org/abs/1103.3545), after accounting for its Casimir normalization. The argument above establishes the four-species value directly.

Let \(G^a=G_+^a+G_-^a\) be the total fermionic color generator. Since the two sectors commute,

\[
\sum_a(G_+^a-G_-^a)^2
=2C_++2C_- -\sum_a(G^a)^2
\leq4C_{\max}(4)\mathbf1.
\tag{7}
\]

Multiplication by \(g^2=\lambda/N\) proves (1).

The bound is sharp. Both \(\mathcal H_+\) and \(\mathcal H_-\) contain the representation of highest weight \(8\rho\). That representation is self-dual, since \(-w_0\rho=\rho\). Couple these two maximal representations to their color singlet. On that subspace, \(C_+=C_-=C_{\max}(4)\) and \(G^a=0\), so (7) equals \(4C_{\max}(4)\). Thus imposing a color-singlet constraint does not improve this fixed-direction force-square norm.

## Regulator scaling

For spatial lattice spacing \(a\), canonically rescale the continuum fields as

\[
X_{I,x}=a^{3/2}\phi_I(x),\qquad
\theta_x=a^{3/2}\psi(x).
\]

The local Hamiltonian term is

\[
H_Y=\sum_{x,I,a}X_{I,x}^aF_{I,x}^a,
\qquad F_{I,x}^a=a^{-3/2}\mathcal F_{I,x}^a.
\]

Consequently

\[
\sum_a(F_{I,x}^a)^2
\leq\frac{40}{3}\lambda a^{-3}d_A,
\qquad
\sum_{I=1}^6\sum_a(F_{I,x}^a)^2
\leq80\lambda a^{-3}d_A,
\quad d_A=N^2-1.
\tag{8}
\]

The six-direction bound need not be sharp. A force density, as opposed to the force conjugate to \(X\), has an extra \(a^{-3/2}\) and hence an \(a^{-6}\) square bound.

For \(n_s\) sites, put

\[
S=\sum_{x,I,a}(X_{I,x}^a)^2,
\qquad B=80\lambda a^{-3}d_A n_s.
\]

The operator inequality \(\sum F^2\leq B\mathbf1\) is independent of the thermal state, bosonic configurations, and coupling-dependent spectral approximations. Extra regulator fermion multiplicities would change its numerical coefficient and must be counted explicitly.

## Full Hamiltonian completion

Scalar coordinates commute with the fermionic force. For every \(\eta>0\), completing a sum of operator squares yields the quadratic-form bound

\[
\boxed{\pm H_Y\leq\frac\eta2 S+\frac{B}{2\eta}.}
\tag{9}
\]

This controls the interaction with \(O(d_A)\), rather than \(O(d_A^2)\), additive cost. On the sphere, the scalar quadratic potential includes \(m_R^2S/2\), \(m_R=1/R\). Taking \(\eta=m_R^2/2\) leaves \(m_R^2S/4\) and incurs the lower-bound cost \(B/m_R^2\). That cost grows as \(R^2\), so the inequality is not uniform in the prescribed thermodynamic limit.

There is an exact nonlocal version. For a positive scalar spatial kinetic matrix \(K_A\), whose gauge-coordinate entries commute with the scalar coordinates and fermions,

\[
\frac12X^TK_AX+X^TF
=\frac12(X+K_A^{-1}F)^TK_A(X+K_A^{-1}F)
-\frac12F^TK_A^{-1}F.
\tag{10}
\]

The shifted coordinates need not commute with each other; the displayed positive quadratic form remains a sum of adjoint squares. Equation (10) is only a rewriting of the potential and does not claim a unitary shift of all kinetic terms. Estimating its last term by \(\|K_A^{-1}\|\sum F^2\) recovers the same curvature-mass loss. An improvement needs spatially local or thermal control of the force correlations against this inverse operator.

At a fixed canonical cutoff, write

\[
H=T_X+H_g+V_2+V_4+H_{F,\mathrm{kin}}+H_Y,
\]

with nonnegative gauge Hamiltonian, \(V_2\geq m_R^2S/2\), and nonnegative scalar commutator potential \(V_4\). If the bounded fermion hopping term obeys \(H_{F,\mathrm{kin}}\geq-B_{\mathrm{kin}}\), (9) gives

\[
H\geq T_X+\frac{m_R^2}{4}S
-\frac{B}{m_R^2}-B_{\mathrm{kin}}.
\tag{11}
\]

For compact gauge links, a finite-degree hopping regulator has \(B_{\mathrm{kin}}=O(d_A n_s/a)\), with its regulator-dependent coefficient. Vacuum-energy subtractions or counterterms must be carried consistently when using (11).

## Gauss-safe thermal identity

The scalar dilation generator

\[
\mathcal D_X=\frac12\sum_{x,I,a}(X_{I,x}^aP_{I,x}^a+P_{I,x}^aX_{I,x}^a)
\]

commutes with the Gauss constraint. At a regulated finite-volume Gibbs state with the required moments, stationarity of its expectation gives the exact virial relation

\[
2\langle T_X\rangle
=2\langle V_2\rangle+4\langle V_4\rangle+\langle H_Y\rangle.
\tag{12}
\]

The coefficients follow from the scalar homogeneities: two for the quadratic gradient and curvature terms, four for the commutator potential, and one for the Yukawa term. Using \(V_4\geq0\), \(2V_2\geq m_R^2S\), and

\[
|\langle H_Y\rangle|\leq\sqrt{B\langle S\rangle}
\]

gives

\[
\langle S\rangle
\leq\frac{4\langle T_X\rangle}{m_R^2}
+\frac{B}{m_R^4}.
\tag{13}
\]

Equation (11) alternatively gives

\[
\langle S\rangle
\leq\frac4{m_R^2}
\left(\langle H\rangle+\frac{B}{m_R^2}+B_{\mathrm{kin}}\right).
\tag{14}
\]

If a regulated thermal energy bound \(\langle H\rangle=O(d_A)\) at fixed volume and cutoff is available, these inequalities preserve that color scaling. Such an energy bound is not derived here from the target's physical-strip assumptions. Even with it, (13)–(14) deteriorate as \(R^2\) and \(R^4\), and they concern a scalar quadratic moment rather than the connected current Hessian.

A tempting shortcut would instead apply a coordinate Kubo–Mori identity to individual \(X_i,P_j\) and discard a nonlinear potential-force term as positive. That is not justified here. Colored coordinates do not preserve the Gauss-projected physical Hilbert space, so the usual cyclic KMS step needs additional care. Moreover, pointwise positivity of \(X\cdot\partial_XV_4\) does not by itself establish positivity of the corresponding unequal-time Duhamel pairing. The gauge-invariant identity (12) avoids both unsupported steps.

## Remaining task

The Yukawa force itself does not require a loss of two powers of \(N\). Its sharp local operator bound is established independently of the thermal state and removes one obstruction identified in [the regulated quantum source analysis](quantum-source-bound.md).

To obtain the desired local current bound, one still needs to control the inverse-gradient or screening scale in (10) uniformly in the thermodynamic limit, retain connected fluctuation estimates when passing from scalar moments to current products, and remove ultraviolet contact terms. Supersymmetric cancellation along flat directions is a reason not to replace that analysis by purely bosonic confinement. The bounds above do not assert a thermal mass or a uniform planar current correlator, and they do not decide the bounce proposition.

[Nonstatic current projection](nonstatic-current-projection.md) narrows this infrared task: a time derivative removes the external static sector, and the integrated bosonic spatial-current vertex annihilates covariantly constant scalar modes. The nonstatic free-current calculation is uniformly infrared finite as the scalar regulator mass vanishes. Static constituents still influence the interacting nonstatic residues, so these cancellations must be retained in a full current estimate rather than replaced by the blanket bound on \(S\).
