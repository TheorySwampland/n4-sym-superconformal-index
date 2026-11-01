# Thermal source bound

## Result

The scaling of the zero-source free energy and vacuum current normalization does not presently supply the uniform positive KK spectral bound in [thermal angular analyticity](thermal-angular.md). A specific proposed shortcut is obstructed by the exact SYM spectrum: the radius of a genuine homogeneous real chemical-potential ensemble shrinks to zero in the sphere-to-flat limit used by the question.

This obstruction concerns a source deformation, not the assumed canonical state at zero source. It neither invalidates that physical input nor refutes bounce-neighborhood holomorphy. A bound for localized thermal sources remains a possible route, with its necessary quantitative content stated below.

## Protected charged tower

Keep the problem's generator

\[
T=\frac12\operatorname{diag}(1,-1,0,0).
\]

The six real scalars transform in the antisymmetric representation of \(SU(4)_R\). A complex scalar \(Z=\phi^{13}\) therefore has charge

\[
q_Z=t_1+t_3=\frac12.
\]

For every \(N\geq2\), the operators

\[
\mathcal O_m=(\operatorname{Tr}Z^2)^m,
\qquad m=0,1,2,\ldots,
\tag{1}
\]

are nonzero half-BPS chiral-ring operators. Finite-\(N\) trace identities do not eliminate their powers: on a commuting configuration with eigenvalues \((z,-z,0,\ldots)\), \(\operatorname{Tr}Z^2=2z^2\). Different \(m\) have different charge and are independent. Their protected dimensions and charges are

\[
\Delta_m=2m,\qquad Q_m^T=m.
\tag{2}
\]

The state-operator map on \(S_R^3\) gives energies above the vacuum \(E_m-E_{\mathrm{vac}}=2m/R\), at every coupling. Introduce a physical chemical potential \(\mu\) through \(H-\mu Q^T\). Positivity of the ordinary Gibbs trace gives the exact lower bound

\[
Z_{N,R}(\beta,\mu)
\geq e^{-\beta E_{\mathrm{vac}}}
\sum_{m=0}^\infty
\exp\!\left[-\beta m\left(\frac2R-\mu\right)\right].
\tag{3}
\]

The series diverges for \(\mu\geq2/R\); the charge-conjugate tower gives divergence for \(\mu\leq-2/R\). At the endpoint there are infinitely many states with the same grand-canonical energy, and beyond it that energy is unbounded below.

The infinite BPS degeneracy at critical R-charge chemical potential is explained through the superconformal algebra in the introduction and Section 4.1 of [Hollowood–Kumar–Naqvi–Wild, arXiv:0803.2822](https://arxiv.org/html/0803.2822). Their conventional scalar charge is one; the factor two in (3) follows from the generator fixed here. The charge assignment and explicit tower calculation above specialize that mechanism to this problem, without using the paper's weak-coupling effective potential.

Consequently a holomorphic source neighborhood arising from the genuine Gibbs trace cannot have a radius in \(\mu\) uniform in \(R\): its radius is at most \(2/R\). The prescribed thermodynamic limit takes \(R\to\infty\) at each fixed finite \(N\), so dividing the current by \(\sqrt{C_J}\) cannot repair the collapse. A source \(sQ^T/\sqrt{C_J}\) has critical magnitude \(2\sqrt{C_J}/R\), which still vanishes in that order of limits.

This does not prove that the zero-source susceptibility diverges. A limit of derivatives at zero can exist even when no common analytic neighborhood survives. It also does not exclude an analytically continued or metastable source-dependent plasma branch; such a branch would need a different justification from positivity of the full Gibbs trace. The distinction between a runaway grand-canonical ensemble and a long-lived plasma near the conformal origin is explicit in [Yamada–Yaffe, arXiv:hep-th/0602074v3](https://arxiv.org/html/hep-th/0602074), particularly Sections 1 and 4.3. Its perturbative metastability analysis is not an exact replacement for the canonical prescription.

## Source-functional criterion

For comparison, the source bound that would help is stronger than a statement about \(F[0]\). Let \(f_\mu,g_\mu\) be smooth test sources with disjoint compact supports, and use the unnormalized physical current \(J_\mu^T\). Define the connected source functional

\[
W_N(s,t)=\log Z_N[sf+tg]-\log Z_N[0].
\]

Disjoint supports remove local contact and background-gauge-field seagull terms from the mixed derivative. If a common bidisk \(|s|<r_f\), \(|t|<r_g\) is zero-free and holomorphic, and

\[
\sup_N\sup_{|s|<r_f,\,|t|<r_g}
\frac{|W_N(s,t)|}{C_J(N,\lambda)}\leq K_{f,g,\lambda},
\tag{4}
\]

then Cauchy's estimate gives

\[
\left|
\int d^4x\,d^4y\,
f_\mu(x)g_\nu(y)
\langle j_\mu(x)j_\nu(y)\rangle_c
\right|
\leq\frac{K_{f,g,\lambda}}{r_f r_g}.
\tag{5}
\]

This is a direct complex-analysis consequence, not an established bound for the thermal SYM functional. To deduce a pointwise or cumulative KK estimate, (4) must hold for an appropriate family of increasingly localized sources with controlled scale dependence. For a dimension-three current the desired scaling is of order the inverse sixth power of separation. A bound only for one fixed smearing does not establish that spectral estimate.

The familiar \(O(N^2)\) free-energy scaling and \(C_J\propto N^2-1\) provide the expected color counting. They do not provide the bidisk, its zero-free property, or the bound on \(W_N\) away from the origin. Perturbative and supergravity free-energy calculations likewise do not establish (4) at exact finite coupling. For instance, [Gubser–Klebanov–Tseytlin, arXiv:hep-th/9805156](https://arxiv.org/abs/hep-th/9805156) compute the leading strong-coupling correction to the zero-source thermal free energy; that observable is not a local current-source Hessian.

## Relative entropy and susceptibility

Relative entropy does not automatically turn the zero-source free energy into an upper bound on current fluctuations. Whenever the deformed trace exists, put

\[
\psi(h)=\log\operatorname{Tr}e^{-\beta H+hA},
\qquad
\rho_h=e^{-\beta H+hA-\psi(h)}.
\]

Differentiating the exponential gives the Kubo–Mori covariance

\[
\psi''(0)=\int_0^1d\alpha\,
\operatorname{Tr}\!\left(
\rho_0^{1-\alpha}\delta A\rho_0^\alpha\delta A
\right)\geq0,
\]

while direct substitution into the definition of relative entropy gives

\[
D(\rho_h\Vert\rho_0)
=h\psi'(h)-\psi(h)+\psi(0)
=\frac{h^2}{2}\psi''(0)+O(h^3).
\tag{6}
\]

Positivity supplies a lower bound on this covariance, not an upper bound. An upper bound on the relative entropy under a controlled source deformation would be additional information. For \(A=Q^T\), the covariance reduces to the charge variance, but the genuine homogeneous source neighborhood is precisely the one obstructed by (3).

A finite susceptibility would still control only the static, zero-spatial-momentum density response. The positive KK measure needed for angular bounds sums all compact frequencies and transverse momenta. The target's \(j_1\) response is also at zero spatial momentum, so its assumed strip convergence does not by itself control those additional modes.

A constant spatial background R-connection on flat \(\mathbb R^3\) is pure gauge, since there is no spatial holonomy. Its equilibrium source curvature therefore cannot serve as an upper bound on arbitrary separated current-component norms. In a gauge-covariant generating functional, local seagull terms participate in the Ward cancellation. This differs from the finite-frequency current response under study.

## Energy-density diagnostic

There is a concrete reason to be cautious about bounding the positive component norm by thermodynamic energy alone. In the commuting Cartan scalar sector, take two real scalar components of a charged complex scalar and a fixed Cartan color matrix \(H_c\). A configuration

\[
\phi_1=vH_c,\qquad \phi_2=\chi(\mathbf x)H_c,
\qquad \pi_1=\pi_2=0
\]

has vanishing commutator potential. Its spatial R-current contains \(v\,\partial_i\chi\), while its flat-space gradient energy contains \((\nabla\chi)^2\) and is independent of the constant \(v\). The precise common normalization does not affect this contrast. A constant scalar value in infinite volume belongs to a Coulomb-branch sector and is not a state in the selected conformal-origin plasma. Thus this is not a counterexample to the question.

The same diagnostic can be implemented with coherent configurations on a finite sphere, where all field amplitudes are legitimate finite-volume variables. Curvature gives an energy density proportional to \(v^2/R^2\). Choosing \(v\propto R\) keeps that density bounded while a fixed local gradient fluctuation makes the local current amplitude grow with \(R\). Such configurations are not the Gibbs state. They show that an energy-density bound alone does not uniformly bound the stronger positive current-component norm over allowed SYM configurations. Establishing their suppression in the selected Gibbs state requires information about fluctuations and source dependence.

Moreover, for a compactly supported flat-space \(\chi\), the displayed current is longitudinal and \(\int d^3x\,\partial_i\chi=0\). It is invisible to the zero-momentum spatial integral, illustrating concretely why a stronger positive local norm can require information absent from that integral. Trace or Ward cancellations may also reduce its contribution.

This argument does not exclude localized energy inequalities in the conformal-origin sector. Gradient energy and Sobolev bounds can constrain fields that decay at infinity. Such estimates generally control a current quadratic moment by higher energy moments, however, and do not by themselves establish the required connected \(O(N^2)\) scaling before division by \(C_J\).

## Localized bosonic stability

A localized source has a positive feature absent from the homogeneous chemical potential. Consider a charged adjoint scalar with R-charge \(q\), and a real compactly supported \(\mu(\mathbf x)\). Completing the scalar momentum square in \(H-\int\mu J_0\) leaves a negative term \(-q^2\mu^2|Z|^2\). In three spatial dimensions, Hölder and Sobolev inequalities give

\[
\int d^3x\,\mu^2|Z|^2
\leq\|\mu\|_{L^3}^2\,\|Z\|_{L^6}^2
\leq C_S\|\mu\|_{L^3}^2
\int d^3x\,|D_iZ|^2.
\tag{7}
\]

For the adjoint Frobenius norm, the covariant version follows from

\[
|\partial_i|Z||\leq|D_iZ|,
\]

because the gauge-connection term drops out of the real derivative of \(\operatorname{tr}Z^\dagger Z\). This estimate has no color-dimension factor. The scalar gradient part after completion is therefore bounded below by

\[
\left(1-q^2C_S\|\mu\|_{L^3}^2\right)
\int d^3x\,|D_iZ|^2.
\tag{8}
\]

The remaining classical commutator potential is nonnegative. Thus \(q^2C_S\|\mu\|_{L^3}^2<1\) prevents this bosonic runaway. On \(S_R^3\), the conformal Sobolev inequality includes a term proportional to \(R^{-2}\|Z\|_2^2\), controlled by the scalar's curvature mass, with an \(R\)-independent constant. The same reasoning can therefore be made uniform in the sphere radius. A homogeneous \(\mu\) has \(\|\mu\|_{L^3}\propto|\mu|R\), consistently recovering a shrinking homogeneous-source regime.

Equations (7)–(8) are a classical bosonic stability estimate, not a proof about the full quantum SYM source functional. Fermion and Yukawa contributions, renormalized local current insertions, complex-source analyticity, and a zero-free domain still need control. In particular, a global relative-energy bound would not suffice to bound a localized source's free-energy difference: replacing \(H\) by \((1-\eta)H\) in a trace changes the temperature of the entire system and produces an \(O(N^2\operatorname{Vol})\) cost. That diverges in the flat thermodynamic limit even when the source has compact support. A genuinely local estimate is needed for (4).

## Remaining route

The exact BPS tower rules out the homogeneous chemical-potential analyticity shortcut in the prescribed thermodynamic order. It does not rule out (4) for localized sources. The bosonic estimate above gives a nonzero classical stability threshold; its extension to the full quantum source functional, ultraviolet scale dependence, and uniform connected color counting remain to be controlled.

No exact finite-coupling SYM result inspected here supplies that localized functional estimate. A useful next calculation would therefore target a uniformly bounded mixed source derivative at separated supports, or directly the cumulative reflected KK spectral measure, rather than infer either from zero-source pressure or susceptibility.
