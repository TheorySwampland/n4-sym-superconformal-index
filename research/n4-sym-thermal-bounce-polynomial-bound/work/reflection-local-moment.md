# Local moment under spatial reflection positivity

This note proves a conditional volume-uniform local sixth-moment bound for the massive regulated gauge–Yukawa Hamiltonian. The additional hypothesis is a spatial chessboard inequality for the same Gibbs state whose moments are being bounded. Under that hypothesis, a matrix heat-kernel comparison controls noncommuting fermions and the positive scalar commutator quartic. The subsequent [canonical regulator construction](sym-reflection.md) realizes this hypothesis at fixed mass and cutoff; a regulator realizing the continuum and state limits of problem 117 has not been established.

The result strengthens the restricted comparison models in [local-moment-bound.md](local-moment-bound.md). It does not require the harmonic source-shift structure of [harmonic-quantum-moment.md](harmonic-quantum-moment.md).

## Hamiltonian hypothesis

Let $\Lambda$ be a finite reflection-compatible periodic lattice with $v$ sites. At each site let $q_x\in\mathbb R^{d_N}$ and $Q_x=|q_x|^2$, and put $Q=\sum_xQ_x$. Allow compact gauge coordinates $U\in G_N^{\ell_\Lambda}$ and a finite fermion space of dimension

\[
r_{F,N,\Lambda}\leq\rho_N^v,
\qquad \ell_\Lambda\leq\nu v.
\tag{1}
\]

On the unconstrained Hilbert space, suppose

\[
H_\Lambda=-\Delta_q+K_{g,\Lambda}+V_\Lambda(q,U),
\qquad
K_{g,\Lambda}=\kappa_N\sum_{e=1}^{\ell_\Lambda}(-\Delta_{G_N,e}),
\tag{2}
\]

where $V_\Lambda$ is a Hermitian matrix multiplication potential satisfying the pointwise matrix inequality

\[
V_\Lambda(q,U)\geq aQ-b_Nv,
\qquad a>0.
\tag{3}
\]

Take the usual smooth polynomial finite-regulator potentials, or potentials with the corresponding lower-semibounded quadratic-form and heat-kernel regularity.

The potential may include positive scalar covariant-gradient, magnetic, and commutator-quartic terms, noncommuting Yukawa matrices, and bounded fermion hopping. For example, a scalar mass $\mu^2Q$, a local Yukawa estimate $\|Y_x(q_x)\|\leq F_N|q_x|$, and a hopping bound $k_Nv$ give

\[
a=\frac{\mu^2}{2},
\qquad
b_N=\frac{g_N^2F_N^2}{2\mu^2}+k_N.
\tag{4}
\]

Assume a normalized trial state in the chosen Hilbert space has energy at most $e_Nv$. The Gibbs partition function in that space then satisfies

\[
Z_\Lambda(\beta)\geq e^{-\beta e_Nv}.
\tag{5}
\]

The chosen space can be the full Hilbert space or the Gauss-invariant subspace. In the second case, the trial state must be physical, and the gauge projection must commute with $H_\Lambda$ and $Q_x$.

## Spatial chessboard hypothesis

Assume that the chosen normalized Gibbs state obeys the single-site chessboard inequality

\[
\left\langle f(Q_x)\right\rangle_\beta
\leq
\left\langle\prod_{y\in\Lambda} f(Q_y)\right\rangle_\beta^{1/v}
\tag{6}
\]

for every bounded nonnegative function $f$. Reflections must carry $Q_x$ to $Q_{\theta x}$, so that the reflected copies in the dissemination are exactly the displayed functions.

This is the relevant consequence of spatial reflection positivity across all required planes between sites. [Biskup, Chayes and Starr, *Quantum spin systems at finite temperature*, Theorem 2.4](https://web.ma.utexas.edu/mp_arc/c/05/05-314.pdf) give the quantum chessboard estimate in this form for bounded block observables; their Theorem 2.2 supplies a sufficient reflected-interaction decomposition. Their Remark 2.3 distinguishes between-site reflections from on-site reflections in quantum systems. Here (6) is an explicit hypothesis for the infinite-dimensional boson and possible constrained gauge state, rather than an automatic consequence of that finite-spin theorem.

Apply (6) to $f_M(Q_x)=\min\{e^{tQ_x},M\}$ and use monotone convergence. Since different $Q_x$ commute,

\[
\left\langle e^{tQ_x}\right\rangle_\beta
\leq
\left\langle e^{tQ}\right\rangle_\beta^{1/v}.
\tag{7}
\]

No replacement of an equal-time moment by a Duhamel source derivative is involved.

If the available chessboard construction uses disjoint blocks containing $b$ sites, one can instead disseminate $e^{t\sum_{x\in B}Q_x}$. Since $Q_x\leq\sum_{y\in B}Q_y$, the result below remains valid with $A_N(t)$ replaced by $bA_N(t)$. Thus a fixed block size does not restore a volume dependence.

## Weighted heat-kernel comparison

Let

\[
H_{\mathrm{osc}}=-\Delta_q+aQ,
\qquad w=\sqrt a,
\qquad t_*=w\tanh(\beta w).
\tag{8}
\]

For $0<t<t_*$, matrix heat-kernel domination implied by (3) yields

\[
\operatorname{Tr}\!\left(e^{-\beta H_\Lambda}e^{tQ}\right)
\leq
r_{F,N,\Lambda}e^{\beta b_Nv}
Z_{g,\Lambda}(\beta)
\operatorname{Tr}\!\left(e^{-\beta H_{\mathrm{osc}}}e^{tQ}\right).
\tag{9}
\]

Here the trace on the right is unconstrained and

\[
Z_{g,\Lambda}(\beta)
=Z_{G_N}(\beta\kappa_N)^{\ell_\Lambda}.
\]

For completeness, the matrix comparison does not follow from operator monotonicity of the exponential. Along each bosonic and compact-group Brownian bridge, a time-sliced internal propagator obeys

\[
\left\|\prod_j e^{-\epsilon V_\Lambda(q_j,U_j)}\right\|
\leq
\exp\!\left[-\epsilon\sum_j(aQ(q_j)-b_Nv)\right].
\tag{10}
\]

Integrating and taking the product limit bounds the norm of the matrix heat kernel by the scalar oscillator and gauge heat kernel with the displayed energy shift. A rigorous general comparison is [Güneysu, *On the Feynman–Kac formula for Schrödinger semigroups on vector bundles*, Theorem 8.8(b)](https://d-nb.info/1016118392/34); the required complete-manifold geometry holds for Euclidean coordinates times a finite product of compact groups.

One can avoid evaluating an almost-everywhere kernel bound on its diagonal. Put $W=e^{tQ}$ and $H_0=H_{\mathrm{osc}}+K_{g,\Lambda}$. The weighted Hilbert–Schmidt identity and the kernel comparison at time $\beta/2$ give

\[
\begin{aligned}
\operatorname{Tr}(We^{-\beta H_\Lambda})
&=\|W^{1/2}e^{-\beta H_\Lambda/2}\|_2^2\\
&=\int dz\,W(z)\int dz'\,
\|K_{H_\Lambda}(\beta/2;z,z')\|_{\mathrm{HS}}^2\\
&\leq r_{F,N,\Lambda}e^{\beta b_Nv}
\int dz\,W(z)\int dz'\,K_{H_0}(\beta/2;z,z')^2\\
&=r_{F,N,\Lambda}e^{\beta b_Nv}\operatorname{Tr}(We^{-\beta H_0}).
\end{aligned}
\]

The last equality is scalar semigroup composition. First truncate the positive weight $W$, then use monotone convergence. This proves (9). A signed time-ordered fermionic trace creates no obstacle to the norm estimate.

For a physical Gauss-projected numerator, write the weighted trace in its positive form

\[
\operatorname{Tr}_{\mathrm{phys}}
\left(e^{-\beta H_\Lambda/2}e^{tQ}e^{-\beta H_\Lambda/2}\right).
\]

It is no larger than the corresponding unconstrained positive trace. Thus (9) still supplies an upper bound, while the physical trial state supplies (5). This observation concerns the heat-kernel estimate only: the chessboard hypothesis must independently hold for the physical state if that is the state being estimated.

The one-coordinate weighted oscillator trace is explicit:

\[
\operatorname{Tr}\!\left(e^{-\beta(-\partial_q^2+aq^2)}e^{tq^2}\right)
=\frac{1}{2\sinh(\beta w)}
\left(1-\frac{t}{t_*}\right)^{-1/2}.
\tag{11}
\]

This follows from the thermal Gaussian variance $(2w)^{-1}\coth(\beta w)$. Taking $d_Nv$ independent coordinates in (11), and combining (1), (5), and (9), gives

\[
\log\left\langle e^{tQ}\right\rangle_\beta
\leq v A_N(t),
\tag{12}
\]

where one may take

\[
\begin{aligned}
A_N(t)=\max\Bigg\{0,\;&\beta(b_N+e_N)+\log\rho_N
+\nu\log Z_{G_N}(\beta\kappa_N)\\
&-d_N\log[2\sinh(\beta w)]
-\frac{d_N}{2}\log\left(1-\frac{t}{t_*}\right)\Bigg\}.
\end{aligned}
\tag{13}
\]

Absent a gauge factor, omit its logarithm. The compact-group estimate in [regulated-midpoint.md](regulated-midpoint.md) makes this term $O(N^2\log N)$ for the stated $SU(N)$ coupling trajectory at fixed lattice parameters.

## Local sixth-moment theorem

Combining (7) with (12) removes spatial volume:

\[
\boxed{\left\langle e^{tQ_x}\right\rangle_\beta\leq e^{A_N(t)}.}
\tag{14}
\]

Consequently,

\[
\Pr_\beta(Q_x>s)\leq\min\{1,e^{A_N(t)-ts}\}.
\]

Integrate $3s^2\Pr(Q_x>s)$, splitting at $s=A_N(t)/t$, to obtain

\[
\boxed{
\left\langle |q_x|^6\right\rangle_\beta
\leq\frac{A_N(t)^3+3A_N(t)^2+6A_N(t)+6}{t^3}.
}
\tag{15}
\]

Taking $t=t_*/2$ makes the last term in (13) equal to $(d_N/2)\log2$. At fixed positive mass, lattice spacing, and $\beta$, (15) is rank-polynomial, allowing logarithmic factors, whenever $b_N,e_N,d_N,\log\rho_N$ and the gauge heat-trace logarithm are. The exponentially large fermion space enters only through $\log\rho_N$, and the local sixth moment is uniform in spatial volume. The positive commutator quartic can have exactly flat Cartan directions: (3), rather than quartic radial coercivity, is the needed stability estimate.

## What remains unproved for SYM

Spatial reflection positivity is a substantive extra assumption. It does not follow from Hermiticity of the Hamiltonian, positivity of its Gibbs operator, time reflection positivity, or the lower bound (3). For fermionic systems, [Jaffe and Janssens, *Characterization of reflection positivity: Majoranas and spins*, Theorems 4.2 and 4.4](https://arxiv.org/html/1506.04197v2#S4.SS2) impose a positive-semidefinite matrix of couplings across the reflection plane, with a graded reflection product. Their converse concerns reflection positivity throughout a small inverse-temperature interval, not merely at one temperature. Their use of global gauge invariance refers to fermion parity, not to a local Gauss constraint.

The conditional theorem above does not itself supply a reflected-interaction decomposition. The subsequent [canonical Wilson–Majorana construction](sym-reflection.md), using the [fermion crossing calculation](majorana-reflection.md) and [half-link Gauss lemma](gauge-reflection.md), does provide one for a specific massive compact-gauge lattice candidate with antiperiodic spatial fermions. Thus the chessboard assumption can be realized for that physical Gibbs state. No tuned continuum trajectory with uniform stability constants, or identification of its spatial-torus limit with the prescribed sphere-to-flat state, has been proved. These remaining identifications prevent (15) from being asserted for the actual SYM Gibbs state.

There is a simple exact obstruction to deducing the radial chessboard inequality from stability and site-exchange symmetry alone. Take two oscillators, conserved occupations $n_i\in\{0,1\}$, $u,J>0$, and $g\neq0$:

\[
H=\sum_{i=1}^2\left[p_i^2+u\left(q_i+\frac{g n_i}{2u}\right)^2\right]
+J(2n_1-1)(2n_2-1).
\tag{16}
\]

This has a linear bosonic force and bounded internal terms, and satisfies a stable quadratic lower comparison. The oscillator partition function is independent of $n_i$. For $F_i=e^{tq_i^2}$ with a sufficiently small positive $t$, let $M_n$ be its Gaussian expectation in occupation sector $n$. Then $M_1>M_0$, while the antiferromagnetic occupation weights give

\[
\langle F_1F_2\rangle-\langle F_1\rangle^2
=-\frac14\tanh(\beta J)(M_1-M_0)^2<0.
\tag{17}
\]

Thus the two-site instance of (6) fails in this broader stable Hamiltonian class. This is not a SYM counterexample; it isolates the additional content of the spatial chessboard assumption.

Even if spatial reflection positivity were established, the bound is still at fixed ultraviolet cutoff and strictly positive mass. As $a\downarrow0$, $t_*\sim\beta a$, while $b_N$ from (4) also worsens. Uniform continuum composite normalization and the prescribed flat limit therefore remain separate requirements. The theorem supplies a concrete sufficient structural condition for the fixed-mass thermodynamic step, rather than a solution of problem 117.
