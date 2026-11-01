# Radial monodromy and the thermal norm

Local OPE monodromy does have a norm-one realization on the radial Hilbert space. Even the full-rotation operator can be central and commute with the canonical Gibbs Hamiltonian. This does not turn the continued thermal correlator into an ordinary Gibbs expectation with a bounded unitary inserted between the currents: the monodromy acts on the exchanged OPE state, while a Gibbs-trace insertion acts on thermal energy states.

The resulting bound still contains the norm of the thermal one-point functional on the radial Hilbert space. That norm is the thermal-exterior quantity already encountered in the finite-central-charge argument. A thermal Gram-matrix or suitable \(L^2\) domination estimate would control it; neither current protection nor ordinary relative entropy supplies such an estimate automatically.

## Canonical sphere and the central rotation

On the CFT cylinder \(\mathbb R\times S_R^3\), let \(D\) be the dimensionless radial Hamiltonian. Up to the Casimir constant, which cancels in the normalized density matrix,

\[
H_R=\frac DR,\qquad
\rho_{\beta,R}=
\frac{e^{-(\beta/R)D}}{Z_D(\beta/R)},
\qquad
Z_D(s)=\operatorname{Tr}e^{-sD}.
\tag{1}
\]

The full radial rotation

\[
U=e^{2\pi iD}
\tag{2}
\]

is unitary. Since descendants differ from a primary by integer dimensions, \(U\) is constant on each conformal multiplet and commutes with the conformal generators. It also commutes with (1).

There is a real qualification to the common shifted-center objection. In a fixed Euclidean radial inner product, \(P_\mu^\dagger=K_\mu\), so a Euclidean translation \(S_a=e^{a\cdot P}\) is not generally unitary. Formally

\[
D_a=S_aDS_a^{-1}=D-a\cdot P
\tag{3}
\]

is not self-adjoint in that same inner product. Nevertheless, on the appropriate common analytic-vector domain,

\[
e^{2\pi iD_a}
=S_aUS_a^{-1}=U.
\tag{4}
\]

The centrality of the full rotation removes the translation from this particular exponential. Therefore non-self-adjointness of (3), by itself, is not a valid argument against the full monodromy unitary.

## Protected current and central components

Decompose the physical cylinder Hilbert space into central-phase sectors,

\[
U=\sum_\alpha e^{2\pi i\theta_\alpha}P_\alpha.
\]

A finite-position current has components

\[
j_{\alpha\beta}=P_\alpha jP_\beta,
\qquad
Uj_{\alpha\beta}U^\dagger
=e^{2\pi i(\theta_\alpha-\theta_\beta)}
j_{\alpha\beta}.
\tag{5}
\]

The protected value \(\Delta_j=3\) fixes the phase of the current state created from the vacuum. It does not fix every energy-sector transition of the current operator. In particular, it does not imply \(UjU^\dagger=j\) as an operator identity. The central decomposition and this distinction between a local field and its projected components are described in Schroer, [Anomalous Scale Dimensions from Timelike Braiding, equations (10)–(13)](https://arxiv.org/html/hep-th/0005134#S2). Only that representation-theoretic distinction is used here, not the paper's proposed higher-dimensional braiding construction.

There is a direct test in the current OPE. For an exchanged primary \(\mathcal O\) with nonzero \(\langle\mathcal O|j(x)j(0)|0\rangle\),

\[
\begin{aligned}
\langle\mathcal O|Uj(x)j(0)|0\rangle
&=e^{2\pi i\Delta_{\mathcal O}}
\langle\mathcal O|j(x)j(0)|0\rangle,\\
\langle\mathcal O|j(x)Uj(0)|0\rangle
&=e^{2\pi i\Delta_j}
\langle\mathcal O|j(x)j(0)|0\rangle\\
&=\langle\mathcal O|j(x)j(0)|0\rangle.
\end{aligned}
\tag{6}
\]

Here \(j(0)|0\rangle\) denotes the radial state-operator limit. Putting \(U\) on the fused state is therefore different from placing it between the two protected currents. The formal relation at the radial origin must not be integrated into a finite-cylinder-time operator identity while discarding the continued sheet.

## Fusion functional versus Gibbs insertion

Cut the Euclidean path integral on a sphere enclosing the current pair. Schematically,

\[
|\psi(x)\rangle
=\sum_a c_a(x)|a\rangle,
\qquad
B_{\beta,R}(|a\rangle)=b_a,
\qquad
G_{\beta,R}(x)=B_{\beta,R}(|\psi(x)\rangle).
\tag{7}
\]

The coefficients \(b_a\) include the thermal one-point amplitude and the sewing-radius factors in the chosen normalized radial basis. Identity and tensor factors can be retained explicitly; they do not change the channel distinction.

A full local radial winding gives

\[
G_{\beta,R}^{\mathrm{wind}}(x)
=B_{\beta,R}\!\left(U|\psi(x)\rangle\right)
=\sum_a e^{2\pi i\Delta_a}b_ac_a(x),
\tag{8}
\]

because the integer external current dimension contributes no extra full-rotation phase.

By contrast, conjugation by the same global \(U\) in the Gibbs trace gives

\[
\operatorname{Tr}\!\left(\rho_{\beta,R}U\mathcal OU^\dagger\right)
=\operatorname{Tr}(\rho_{\beta,R}\mathcal O).
\tag{9}
\]

A single insertion gives instead

\[
\operatorname{Tr}(\rho_{\beta,R}U\mathcal O)
=\frac1{Z_D(\beta/R)}
\sum_n e^{-(\beta/R)\Delta_n}
e^{2\pi i\Delta_n}
\langle n|\mathcal O|n\rangle.
\tag{10}
\]

Equation (10) weights thermal-state dimensions \(\Delta_n\), not the exchanged dimension \(\Delta_{\mathcal O}\). An insertion between the currents likewise weights the intermediate state in the thermal energy channel. Equations (9)–(10) do not reproduce (8).

The failure is visible already in the current's identity OPE term. Local winding leaves that coefficient unchanged, whereas a single Gibbs insertion multiplies it by

\[
\operatorname{Tr}(\rho_{\beta,R}U)
=\frac{Z_D(\beta/R-2\pi i)}{Z_D(\beta/R)}.
\tag{11}
\]

Normalizing by (11) would restore the identity coefficient but replace every thermal one-point function by a twisted-ensemble one-point function. That is still not multiplication by \(e^{2\pi i\Delta_{\mathcal O}}\). Moreover, such a normalization would require a lower bound on the twisted partition function, which unitarity of \(U\) does not provide.

## The actual null-coordinate winding

The complete-inversion route uses a winding of \(\bar z\) with \(z\) held fixed, rather than a full common radial rotation. Put \(\rho^2=z\bar z\), \(\zeta=z/\rho\). Under a \(2\pi\) winding of \(\bar z\),

\[
\rho\longmapsto e^{i\pi}\rho,
\qquad
\zeta\longmapsto e^{-i\pi}\zeta.
\]

The current trace harmonic therefore acquires

\[
\rho^{\Delta-6}
U_J\!\left(\frac{\zeta+\zeta^{-1}}2\right)
\longmapsto
e^{i\pi(\Delta-J-6)}
\rho^{\Delta-6}
U_J\!\left(\frac{\zeta+\zeta^{-1}}2\right).
\tag{12}
\]

For the even-spin bosonic channel this is \(e^{i\pi\Delta}\). Locally it is a half radial rotation combined with an angular rotation. Both rotations are unitary on the radial Hilbert space where the insertion state exists. The simplest full-rotation centrality argument is therefore not the literal operator for this path, and even granting the favorable full-rotation case does not remove the channel mismatch in (8)–(10).

The sequential cut continuation also includes the first thermal-image discontinuity. A local monodromy operator only treats the portion of the path inside its radial construction; it does not automatically transport the state through the return path described in [continued cut geometry](continued-cut-geometry.md).

## Exact thermal seam in local radial coordinates

The canonical sphere regulator makes the mismatch geometric. The Euclidean cylinder is conformal to punctured flat space under

\[
X=R e^{\tau_E/R}n,\qquad n\in S^3,
\]

\[
dX^2=e^{2\tau_E/R}
\left(d\tau_E^2+R^2d\Omega_3^2\right).
\tag{13}
\]

The thermal identification \(\tau_E\sim\tau_E+\beta\) becomes

\[
X\sim qX,\qquad q=e^{\beta/R}.
\tag{14}
\]

Choose a local OPE center \(X_c\), and write \(Y=X-X_c\). The same thermal seam is

\[
\boxed{Y\sim qY+(q-1)X_c.}
\tag{15}
\]

In local polar variables \(Y=\ell e^s n\), (15) changes both \(s\) and \(n\). It is not evolution by a constant interval of the local radial Hamiltonian. The exceptional center \(X_c=0\), where it would be a pure radial shift, is the removed radial endpoint rather than a finite thermal-cylinder insertion point.

In the flat thermodynamic limit, \(|X_c|\sim R\) and

\[
q=1+\frac\beta R+O(R^{-2}),
\qquad
(q-1)X_c\longrightarrow\beta e_0,
\]

so (15) becomes

\[
Y\sim Y+\beta e_0.
\tag{16}
\]

Thus the thermal exterior of a local OPE sphere is not a normalized Gibbs density for the local radial generator. Weyl factors and the Casimir normalization do not change this seam. Identifying global cylinder energy with \(D/R\) is correct, but does not make the locally cut thermal path integral stationary in local radial time.

## Norm that a thermal bound would require

If the functional in (7) is bounded in the radial norm, Riesz representation gives

\[
B_{\beta,R}(\psi)=\langle\Psi_{\beta,R}|\psi\rangle,
\qquad
\|B_{\beta,R}\|^2=\|\Psi_{\beta,R}\|^2=F_{\beta,R}.
\]

Unitarity then yields the exact bound

\[
|B_{\beta,R}(U\psi)|
\leq\sqrt{F_{\beta,R}}\,\|\psi\|_{\mathrm{rad}}.
\tag{17}
\]

This is the thermal-exterior bound in the supplied [finite-central-charge analysis](../input/arxiv-2609.31309v1/source/main.tex), equations labelled \(eq:intro\text{-}bound\) and \(eq:intro\text{-}F\). Its exterior norm is a glued-manifold partition-function ratio. It is not \(\operatorname{Tr}\rho_{\beta,R}=1\).

An operator comparison makes the additional requirement explicit. At finite cutoff, with the local insertions suitably separated or smeared, let \(\Lambda\) map a radial state to its physical operator representative and set

\[
\mathsf G_{ab}
=\operatorname{Tr}\!\left(
\rho_{\beta,R}\Lambda(a)^\dagger\Lambda(b)
\right).
\tag{18}
\]

Thermal Cauchy–Schwarz gives

\[
|B_{\beta,R}(\psi)|^2\leq\psi^\dagger\mathsf G\psi.
\]

A bound

\[
\mathsf G\leq K\,\mathbf1_{\mathrm{rad}}
\tag{19}
\]

would supply a sufficient thermal-to-radial norm comparison. Alternatively, comparison with the original thermal quadratic form requires

\[
U^\dagger\mathsf G U\leq C\,\mathsf G.
\tag{20}
\]

Neither follows from \(U^\dagger U=1\) in the radial metric. The operator map does not intertwine local fusion phases with global conjugation, so \([\rho_{\beta,R},U]=0\) does not prove (20).

For the continuum and planar limit, (18)–(20) would require control as the insertion regulator and spectral cutoff are removed and \(N\) grows. A bound on the full Gram matrix is stronger than a bound on the particular one-point functional, but it is a concrete sufficient target.

## Modular comparison

There is a related \(L^2\) condition in a regulated local algebra. Let \(\rho_B\) be the thermal reduced density matrix and \(\sigma_B\) a faithful vacuum reduced density matrix on a ball. Hilbert–Schmidt Cauchy–Schwarz gives

\[
|\operatorname{Tr}(\rho_B\mathcal O)|^2
\leq
\operatorname{Tr}(\rho_B\sigma_B^{-1}\rho_B)\,
\operatorname{Tr}(\sigma_B\mathcal O^\dagger\mathcal O).
\tag{21}
\]

The first factor is an order-two relative-density norm. Ordinary relative entropy does not supply an upper bound on this factor. A useful estimate would need this stronger moment, its continuum limit, and a comparison of the vacuum operator norm in (21) with the radial insertion norm. Equation (21) is not an identification of this factor with \(F_{\beta,R}\).

The global vacuum is pure, so its density matrix cannot simply be used as the invertible \(\sigma_B\) in (21). Restriction and regulation are essential.

For context, the vacuum modular Hamiltonian of a ball of radius \(a\) in a CFT is

\[
K_B=2\pi\int_{|\mathbf x|<a}d^3x\,
\frac{a^2-|\mathbf x|^2}{2a}\,T_{00}(\mathbf x)
+\text{constant}.
\tag{22}
\]

This is the local conformal-ball result of Casini–Huerta–Myers, [equation (22)](https://arxiv.org/html/1102.0440#S2.SS1). For homogeneous excess energy density \(\varepsilon\), direct integration gives

\[
\Delta\langle K_B\rangle=\frac{8\pi^2}{15}\varepsilon a^4.
\tag{23}
\]

The identity \(S(\rho_B\|\sigma_B)=\Delta\langle K_B\rangle-\Delta S_B\) concerns ordinary relative entropy, not the order-two factor in (21). In a plasma whose energy density scales as \(N^2\), the energy term at fixed \(a/\beta\) also scales as \(N^2\). Current two-point normalization does not remove that thermal-state scale. No uniform radial norm follows from this modular formula.

## Near-degenerate large \(N\) block

Small monodromy phases can survive after pairing with the thermal functional. At fixed finite coupling, consider a finite multiplet-mixing block with a common leading integer dimension \(d_0\); the thermal scaling below is taken after the prescribed thermodynamic limit:

\[
D_N=d_0\mathbf1+\frac{\Gamma}{N^2}+O(N^{-4}),
\]

\[
B_N=N^2b_{-2}+b_0+O(N^{-2}),
\qquad
\psi_N=\psi_0+O(N^{-2}).
\tag{24}
\]

Suppose the leading physical contribution is finite, so \(b_{-2}\psi_0=0\). Then

\[
\begin{aligned}
B_N\left(e^{i\theta D_N}
-e^{i\theta d_0}\mathbf1\right)\psi_N
&\longrightarrow
i\theta e^{i\theta d_0}
b_{-2}\Gamma\psi_0.
\end{aligned}
\tag{25}
\]

On this fixed block the unitary differs from its leading phase by \(O(N^{-2})\) in operator norm, but the thermal functional can compensate that suppression. A norm-one bound on the unitary therefore does not force the effect to vanish.

There is an actual current-sector setting for these scalings. The protected dimensions \(\Delta_j=3\) and \(\Delta_T=4\) allow a scalar derivative double trace built from two currents and a scalar double trace built from two stress tensors to share planar dimension eight and singlet quantum numbers. With vacuum-normalized stress tensor, its thermal one-point function is of order \(N\), so the factorized stress-tensor double trace can have an order-\(N^2\) one-point function. The current-pair OPE has an order-one double-current component. An order-\(N^{-2}\) anomalous-dimension mixing matrix can therefore act in a block of the form (24).

This identifies an allowed resonant mechanism, not a calculation of its nonzero matrix element in the exact selected correlator. Degenerate perturbation theory and the relevant thermal products must be computed together before assigning the contribution.

The same block explains how a finite logarithm can remain in the planar OPE:

\[
r^{D_N-6}
=r^{d_0-6}\left[
\mathbf1+\frac{\log r}{N^2}\Gamma+O(N^{-4})
\right].
\]

Pairing with \(B_N\) can leave \(r^{d_0-6}\log r\,b_{-2}\Gamma\psi_0\). Its winding produces (25). A finite-dimensional calculation of this type still does not bound the sum over arbitrarily high dimensions; the anomalous-dimension matrix and thermal weights can grow with the cutoff.

## Remaining operator estimate

The radial unitary is a valid part of the continuation construction. What is missing is a uniform estimate on the thermal functional or on its action after the relevant channel monodromy, together with transport to the continued-cut domain. The canonical sphere regulator, protected current dimension, and central full rotation do not remove those requirements.

A successful operator route would therefore establish a bound of the type (17), (19), or an appropriately restricted version of (20), with the regulator and planar limits under control. A thermal relative-density estimate such as (21) is one possible sufficient mechanism, but no such bound has been proved here. The current proposition remains undecided.
