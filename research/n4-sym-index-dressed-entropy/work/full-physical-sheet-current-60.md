# Full physical sheet current

The exact finite-rank shift identity constrains the continuum sheet data through one common eigenvalue counting measure. Every translated cut of the full pair force carries a scaled copy of that same measure, multiplied by its prescribed divisor multiplicity. A contour correction consequently has one common current whose pullbacks determine all local residue labels. Independent integers attached to individual vector factors need not satisfy this condition.

The physical Cauchy transform of a fixed positive contour is unique. Its analytic continuation to another sheet can be useful auxiliary data, but it is not an independently selectable physical resolvent of the unchanged eigenvalues.

## Finite rank counting measure

Retain the complete balanced physical pair \(W\) and force \(K=z\partial_z\log W\) from the [difference spectral system](full-physical-difference-spectral-system-58.md). Write

\[
\mu_N=\frac1N\sum_{i=1}^N\delta_{z_i},\qquad
Q_N(z)=\prod_i(1-z/z_i),\qquad
B_N(z)=\prod_iW(z/z_i).
\]

The ordinary and full physical resolvents are

\[
\Omega_N(z)=\int\frac{z+w}{z-w}\,d\mu_N(w),\qquad
F_N(z)=\int K(z/w)\,d\mu_N(w).
\tag{1}
\]

They have no independent sheet labels at finite rank. In particular,

\[
\frac{\Omega_N(z)+1}{2z}=\frac{Q_N'(z)}{NQ_N(z)},
\qquad
\frac{F_N(z)}z=\frac{B_N'(z)}{NB_N(z)}.
\tag{2}
\]

Let \(\mathsf P_a\) denote pushforward of a measure under \(w\mapsto aw\). If

\[
\operatorname{div}W=\sum_\zeta m_\zeta[\zeta],
\]

the normalized divisor of the probe product is exactly

\[
\boxed{\quad
\nu_N:=\frac1N\operatorname{div}B_N
=\sum_\zeta m_\zeta\,\mathsf P_\zeta\mu_N.
\quad}
\tag{3}
\]

The sum is locally finite in \(\mathbb C^*\), after combining coincident divisor points. Thus the physical copies of a cut do not have separately adjustable filling densities.

For completeness, set \(x_S=\prod_{j\in S}x_j\), \(x_\varnothing=1\), and \(\epsilon_S=(-1)^{|S|}\). The complete signed divisor is

\[
\operatorname{div}W
=\sum_{S\subset\{1,2,3\}}\epsilon_S\sum_{r,s\ge0}
\left([x_Sp^rq^s]+[x_S^{-1}p^{-r}q^{-s}]\right).
\tag{4}
\]

All balancing cancellations in (4) remain part of the signed sum. These integer multiplicities are the only prescribed weights in (3); the underlying measure remains the same \(\mu_N\).

## Exact current compatibility

The meromorphic identity

\[
B_N(z)B_N(pqz)=B_N(pz)B_N(qz)
\]

implies the divisor-current equation

\[
\boxed{\quad
(I-\mathsf P_{1/p})(I-\mathsf P_{1/q})\nu_N=0.
\quad}
\tag{5}
\]

The one-sided product \(\Psi_N\) has the related inhomogeneous identity. Its normalized divisor

\[
\nu_N^+
=\sum_S\epsilon_S\sum_{r,s\ge0}
\mathsf P_{x_S^{-1}p^{-r}q^{-s}}\mu_N
\]

satisfies

\[
\boxed{\quad
(I-\mathsf P_{1/p})(I-\mathsf P_{1/q})\nu_N^+
=\sum_S\epsilon_S\mathsf P_{x_S^{-1}}\mu_N.
\quad}
\tag{6}
\]

This is the current form of the eight-characteristic-polynomial relation. The eight currents on its right are again translates of one counting measure. Equations (5) and (6) follow either by taking divisors or by telescoping the two nome indices in (4); they do not rely on an equilibrium ansatz.

There is also a direct positivity constraint. With the convention
\(\partial_{\bar z}(z-w)^{-1}=\pi\delta_w\), (2) gives

\[
\partial_{\bar z}\!\left(\frac{\Omega_N+1}{2z}\right)
=\pi\mu_N,\qquad
\partial_{\bar z}\!\left(\frac{F_N}{z}\right)=\pi\nu_N.
\tag{7}
\]

The first current is positive and has total mass one. The second is its prescribed signed divisor convolution. A proposed sheet correction that does not admit this common-measure representation is not the physical resolvent of that finite-rank configuration.

## Positive contour limit

Suppose the eigenvalues lie on contours \(C_N\) in a fixed compact subset of \(\mathbb C^*\), the contours tend to \(C\) in Hausdorff distance, and \(\mu_N\) converges weakly to a positive probability measure \(\mu\) supported on \(C\). Then

\[
\Omega_N\longrightarrow
\Omega_\mu(z)=\int_C\frac{z+w}{z-w}\,d\mu(w)
\]

locally uniformly off \(C\). This follows from uniform continuity and boundedness of the Cauchy kernel on compact sets eventually separated from every \(C_N\), using a finite parameter net for local uniformity. Weak convergence alone would not give this local uniformity in the presence of isolated outlier poles.

The same argument applies to the complete meromorphic \(K\) on compact sets separated from its translated divisor network:

\[
F_N\longrightarrow F_\mu(z)=\int_CK(z/w)\,d\mu(w),
\qquad
\Sigma_\mu=\bigcup_{\zeta:m_\zeta\ne0}\zeta C.
\tag{8}
\]

Only finitely many translates in (8) meet any fixed compact subset of \(\mathbb C^*\). Consequently all shifted evaluations in a common analytic domain converge to evaluations of the same \(\Omega_\mu\), and

\[
(1-T_p)(1-T_q)F_\mu=0,\qquad
\nu_\mu=\sum_\zeta m_\zeta\mathsf P_\zeta\mu
\]

retain (5) and (7). This passage is independent of whether the contour solves the force equation.

Conversely, a positive mass parametrization of a compact contour admits empirical approximations by mass quantiles. Inverse-paired quantiles preserve the special-unitary constraint for an inversion-symmetric filling. Arbitrarily small generic changes of finitely many positions can avoid accidental pair-divisor coincidences without changing the limiting measure. The exact finite-rank identities then hold for those configurations. This constructs the common counting-measure limit; it does not construct finite-rank critical points or establish cycle incidence.

An auxiliary continued value such as
\(\Omega_\mu(\zeta)-4\pi i\,\zeta\chi(\zeta)\), with nonzero analytically continued density \(\chi\), differs on an open set from the physical Cauchy transform above. It cannot be obtained merely by selecting a different sheet of the same rational \(\Omega_N\) at the same final point. A change of actual contour/current, or a different limiting density, must account for that difference.

## One common contour correction

Compare two oriented contours with the same endpoints, using the same analytically continued density form \(d\mu(w)=\chi(w)\,dw\), and let

\[
J=C_{\rm inh}-C_{\rm ref}
\]

be their inherited signed chain. The fundamental correction is

\[
\Delta F(z)=\int_JK(z/w)\chi(w)\,dw.
\tag{9}
\]

It obeys \((1-T_p)(1-T_q)\Delta F=0\) directly from the complete pair-force identity, whenever the four evaluations are interpreted using this same chain. This statement does not require replacing the chain by local winding numbers.

For an explicit residue formula, suppose the relevant part of \(J\) bounds regions in a common analytic density chart, with no density branch endpoint or other unrecorded singularity inside. Let \(n_J(w)\) be its integer winding number. A pole \(K(u)\sim m_\zeta\zeta/(u-\zeta)\) gives

\[
\operatorname*{Res}_{w=z/\zeta}
K(z/w)\chi(w)\,dw
=-m_\zeta(z/\zeta)\chi(z/\zeta).
\]

Thus

\[
\boxed{\quad
\Delta F(z)
=-2\pi i\sum_\zeta m_\zeta\,
(z/\zeta)\chi(z/\zeta)n_J(z/\zeta).
\quad}
\tag{10}
\]

If several density charts or sheets are required, the same chain formula (9) is used, with residues summed over the inherited lifted poles. No single-valued planar density is assumed across a branch endpoint.

In a common chart, put \(j(w)=w\chi(w)n_J(w)\). The full correction is the prescribed divisor convolution

\[
\Delta F(z)=-2\pi i\sum_S\epsilon_S\sum_{r,s\ge0}
\left[
j\!\left(\frac{z}{x_Sp^rq^s}\right)
+j(zx_Sp^rq^s)
\right].
\tag{11}
\]

For a compact chain chart away from zero, the local sums in (11) are finite. The exact shift cancellation is transparent. Applying \((1-T_p)(1-T_q)\) to the first bracketed family leaves
\(\sum_S\epsilon_Sj(pqz/x_S)\); applying it to the second leaves
\(\sum_S\epsilon_Sj(x_Sz)\). They cancel because
\(pq/x_S=x_{S^c}\) and \(\epsilon_{S^c}=-\epsilon_S\).

This is the compatibility mechanism missing from arbitrary independent residue integers: every term uses the same \(j\), and every multiplicity is fixed by the full balanced divisor. A local formula involving only crossed \(p\)-factors can be valid in one protected chart, but its continuation to the nome-shifted charts must be completed by (9)–(11). Testing the four-shift identity outside a Fourier annulus requires the complete meromorphic kernel.

## Constraint on the folded sheet labels

In the folded notation of the [positive-filling and crossing formula](full-physical-one-cut-positive-filling-59.md), let

\[
G(z)=\int_C\frac{w(y)}{z-y}\,dy.
\]

On a common analytic density chart,

\[
G_{\rm inh}(z)-G_{\rm ref}(z)
=-2\pi i\,n_J(z)w(z).
\]

Consequently the labels in the shifted-pole contribution must have the form

\[
\boxed{\quad
\kappa_{n,+}(x)=n_J(y_{n,+}(x)),\qquad
\kappa_{n,-}(x)=n_J(y_{n,-}(x)).
\quad}
\tag{12}
\]

They are pullbacks of one geometric integer function. Two labels reaching the same point on the same density sheet must agree. In particular the common-sheet coalescence at the folded midpoint enforces the matching used in the confluent formula. A mismatch describes additional pinch or sheet data, not a free sign choice.

Across an arc of the common chain, \(n_J\) changes by its oriented multiplicity. Hence every translated-cut label changes at the corresponding pullback of that same arc. On a common chart, define translation increments

\[
c_a(z)=n_J(az)-n_J(z).
\]

They satisfy the exact compatibility equations

\[
c_{ab}(z)=c_a(bz)+c_b(z),\qquad
c_p(qz)+c_q(z)=c_q(pz)+c_p(z).
\tag{13}
\]

These are integer cocycle constraints for the chosen common chart. A loop involving density endpoint monodromy must instead retain its lifted chain data in (9); it cannot be declared trivial by (13).

Equations (5), (10), and (12) are necessary common-current constraints. They are not by themselves sufficient for positive filling: the final density form must also be positive along one actual mass-parametrized contour, and its ordinary Cauchy transform must have the positive current in (7).

## Meaning at a physical self contact

The residue terms can express an inherited common contour relative to a different reference contour. They cannot be used as independent corrections that keep an unchanged smooth positive contour while removing its actual ordinary-force jump.

In particular, under regular continuum-force convergence away from an isolated contact, the physical values on both adjacent pieces are those of the unique \(\Omega_\mu\) in (8). If that actual contour has the isolated transverse vector contact and nonzero analytic density covered by the local jump lemma, its ordinary-force jump remains nonzero. Relabelling one shifted auxiliary resolvent does not change the underlying positive counting measure or remove this obstruction.

A continued solution must therefore alter the actual contour/current, resolve a nonanalytic or vanishing contact density, or supply another contact structure in the physical force problem. The full-source current identity constrains any such resolution, but it neither selects the resolution nor establishes the original-cycle incidence or signed index rate.
