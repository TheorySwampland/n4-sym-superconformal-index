# Thermal supermultiplet and Ward identity

This note isolates two exact pieces of structure for [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). The visible singlet components of each complete supermultiplet have one common half-turn phase, and the normalized observable can be written as a position-dependent-polarization correlator familiar from protected vacuum sectors. Neither fact makes the ordinary thermal state supersymmetric. Its graded KMS boundary term introduces additional supercurrent correlators, so no rank-uniform amplitude bound follows here.

The follow-up [packet-frame estimate](packet-frame.md) derives exact finite-packet reconstruction and a conditional physical-angular bound. The [supersymmetric spectral calculation](supersymmetric-spectral-pairing.md) tests, without closing, the current-inserted Ward hierarchy using paired transitions and an inverse charge.

## Graded KMS identity

First work in a regulated Hilbert-space setting where the following trace products exist. Let $Q$ be odd, let $A$ have fermion parity $p\in\{0,1\}$, and suppose

$$
[H,Q]=\omega Q,\qquad \rho=Z^{-1}e^{-\beta H}.
$$

Then $\rho Q=e^{-\beta\omega}Q\rho$, and ordinary trace cyclicity gives

$$
\langle A Q\rangle_\beta=e^{\beta\omega}\langle Q A\rangle_\beta.
$$

For the graded commutator $[Q,A\}=QA-(-1)^pAQ$, this proves

$$
\boxed{\langle[Q,A\}\rangle_\beta
=\left[1-(-1)^p e^{\beta\omega}\right]
\langle QA\rangle_\beta.}
$$

The nontrivial case is odd $A$. In the flat conserved-charge limit $\omega=0$, its coefficient is two, not zero. For even $A$, the variation and the charge-inserted expectation are odd and vanish by fermion parity; applying a single supercharge to the bosonic two-point function alone gives a trivial identity.

On the conformal cylinder the standard $Q$ and $S$ modes have $\omega=\pm(2R)^{-1}$, before any supersymmetric chemical-potential modification. Their odd-$A$ coefficients tend to two in the prescribed flat limit. This finite-regulator trace calculation must not be read as asserting that a global supercharge is a finite-norm operator in an infinite homogeneous thermal representation. The local current Ward identity is the appropriate flat-space statement. The latter domain issue is discussed in [Buchholz and Ojima, hep-th/9701005v3](https://arxiv.org/abs/hep-th/9701005v3).

The boundary term is visible directly in the time-ordered charge correlator. For odd $A$, define $F_A(\tau)=\langle T_\tau Q(\tau)A(0)\rangle_\beta$ without an additional conventional minus sign. On $0<\tau<\beta$,

$$
F_A(\tau)=e^{\omega\tau}\langle QA\rangle_\beta,
\qquad F_A(\tau+\beta)=-F_A(\tau).
$$

Its jump at the thermal cut is $\langle\{Q,A\}\rangle_\beta$. With $\omega_n=(2n+1)\pi/\beta$ and Fourier convention $e^{i\omega_n\tau}$,

$$
F_A(i\omega_n)
=-\frac{\langle\{Q,A\}\rangle_\beta}{i\omega_n+\omega}.
$$

There is no fermionic zero Matsubara mode whose integral would enforce a vanishing supersymmetry variation. For a conserved flat-space charge and $A=Q^\dagger$, the supersymmetry algebra relates the numerator to thermal energy. This special choice diagnoses breaking; it does not turn the numerator for a general odd composite into an energy-density observable.

## Local thermal Ward term

For operator insertions away from a thermal cut, the local supercurrent identity gives a boundary integral instead of the vacuum relation $\langle\delta_Q A\rangle=0$. In a convention where $\delta_Q$ denotes the graded charge action, a conserved Poincaré supercharge obeys

$$
\left\langle\delta_Q\bigl(O_1\cdots O_n\bigr)\right\rangle_\beta
=2\int_{\mathbb R^3}d^3y\,
\left\langle S_Q^0(\beta,\mathbf y)\,O_1\cdots O_n\right\rangle_\beta.
$$

Graded Leibniz signs are included in $\delta_Q$ of the ordered product. [Marchetto, Miscioscia and Pomoni, arXiv:2306.12417v2, §4.1, Eq. (116) in the HTML](https://arxiv.org/html/2306.12417v2#S4.SS1) derive this term and its superconformal counterpart. A conformal Killing spinor is affine in position; its boundary contribution contains the sum of its values at the two sides of the cut, because the supercurrent is antiperiodic. The spatial boundary is treated with the source's clustering assumptions.

Thus a nontrivial Ward relation involving the bosonic probe requires an odd insertion, for example a fermionic descendant multiplied by the other probe. Its right side is then an integrated supercurrent–descendant–probe correlator. It is not a known two-point function or a fixed multiple of the energy density. Iterating supersymmetry relates a hierarchy of component and current-inserted correlators; no uniform estimate on that hierarchy is supplied by the algebra.

Ordinary translation descendants have zero one-point functions in the homogeneous flat state. Supersymmetry descendants that are themselves conformal primaries need not. A simple example is the stress multiplet: its dimension-two $20'$ bottom has zero expectation by R symmetry, while its singlet stress tensor has nonzero energy and pressure. Weighting an entire vacuum superblock by the bottom's thermal one-point coefficient would incorrectly remove that stress contribution. The marginal Lagrangian component is another allowed thermal singlet, related to a coupling derivative of the free energy; whether it couples to a particular bottom-component OPE is a separate vacuum selection rule.

## Exact common phase within a multiplet

There is nevertheless a useful exact simplification of the branch difference. The long-superprimary families allowed in the identical charge-three half-BPS OPE are

| Family | $SU(4)_R$ representation | Superprimary spin $\ell$ | Possible offsets $k=\delta-\Delta_{\mathcal M}$ of visible singlet conformal primaries |
| --- | --- | --- | --- |
| $\mathcal A_{00}$ | $[0,0,0]$ | even | $0,2,4,6,8$ |
| $\mathcal A_{10}$ | $[1,0,1]$ | odd | $1,3,5,7$ |
| $\mathcal A_{11}$ | $[0,2,0]$ | even | $2,4,6$ |

The family and spin restrictions are given in [Dolan and Osborn, hep-th/0412335v4, Eqs. (2.8)–(2.9)](https://arxiv.org/pdf/hep-th/0412335v4). The conformal-primary decomposition and its low-spin folding prescription are in [Nirschl and Osborn, hep-th/0407060v2, Eqs. (5.21)–(5.25)](https://arxiv.org/pdf/hep-th/0407060v2). Some entries can be absent or combine at low spin; the offset parity is unchanged.

The parity also follows directly from the representation algebra. Superprimary representations in this OPE have the form $[a,2b,a]$, on which the $SU(4)$ center $iI$ acts trivially. A singlet component obtained with $n_Q$ left supercharges, $n_{\bar Q}$ right supercharges, and $n_P$ translations must therefore satisfy

$$
n_Q-n_{\bar Q}\equiv0\pmod4.
$$

The two Lorentz $SU(2)$ centers, together with the even symmetric-traceless spin $J$ selected by two identical scalars, imply

$$
n_Q+n_P\equiv n_{\bar Q}+n_P\equiv\ell_{\mathcal M}\pmod2.
$$

Its dimension offset is $k=(n_Q+n_{\bar Q})/2+n_P$, and hence

$$
k\equiv\ell_{\mathcal M}\pmod2,
\qquad
\boxed{e^{-i\pi\delta}
=e^{-i\pi(\Delta_{\mathcal M}-\ell_{\mathcal M})}.}
$$

Translation descendants are included in this parity argument but drop out of the homogeneous one-point function. Define the exact superprimary twist $\tau_{\mathcal M}=\Delta_{\mathcal M}-\ell_{\mathcal M}$. After summing equal-dimension visible components within one complete finite multiplet,

$$
H_{\mathcal M}(z)
=z^{\Delta_{\mathcal M}+k_0}P_{\mathcal M}(z^2),
\qquad k_0=0,1,2
$$

for the three long families. The polynomial has at most five, four, or three coefficient combinations respectively. These coefficients include vacuum component OPE coefficients, thermal one-point functions, and temporal tensor contractions. They are not prescribed vacuum superblock weights.

The physical lower branch at $-z_b$ differs in argument by $-\pi$ from the selected upper branch. The exact finite-multiplet identity is therefore

$$
\boxed{
H_{\mathcal M}^\gamma(z_b)-H_{\mathcal M}(-z_b)
=\left(1-e^{-i\pi\tau_{\mathcal M}}\right)
H_{\mathcal M}^\gamma(z_b).
}
$$

The short and exactly semishort contributions visible in this identical half-BPS OPE have even protected twist. Their visible singlet components consequently have even dimensions and no half-turn difference, irrespective of their thermal coefficients. An exact long multiplet near a shortening threshold must remain in the long sector until its actual shortening and recombination are accounted for. An accidentally even twist also makes its phase trivial.

This gives genuine superconformal organization: the branch-sensitive part comes from long-supermultiplet twist phases. It does not prove that their thermal amplitudes are small. In particular, R symmetry does not remove the $\mathcal A_{10}$ or $\mathcal A_{11}$ families merely because their superprimaries are nonsinglets; their singlet conformal-primary descendants can contribute.

## Grouping boundary

The preceding statements hold for a complete finite multiplet or finite collection of multiplets. Degenerate copies of the same superconformal representation should be collected into one isotypic block before assigning basis-dependent component coefficients. The sum of their vacuum/thermal contractions is invariant under rotations among those copies.

At the level of the full exact OPE, the problem still requires grouping all equal dimensions and taking a dimension cutoff. Moving to a cutoff on superprimary dimension is a different regrouping: multiplet components span a finite range above their primary, and infinitely many such ranges can overlap. Dimension-ordered convergence alone does not justify exchanging these sums. An absolutely convergent component expansion, or a separate boundary-tail estimate, would justify the reorganization. Under such justification one may use

$$
\sum_{\mathcal M\ {\rm long}}
|1-e^{-i\pi\tau_{\mathcal M}}|\,
|H_{\mathcal M}^\gamma(z_b)|
$$

as a sufficient norm for the branch difference. It retains cancellations inside $P_{\mathcal M}$ but can lose cancellations between different multiplets, so it need not improve every other bound. No polynomial estimate for this full sum has been established.

## Twisted polarization reconstructs the target

The protected-sector idea can be made exact kinematically. Let $\mathcal O_N(Y,x)$ be the normalized cubic half-BPS operator with complex null polarization $Y\in\mathbb C^6$, chosen so that

$$
\langle\mathcal O_N(Y_1,x)\mathcal O_N(Y_2,0)\rangle_{\rm vac}
=\frac{(Y_1\cdot Y_2)^3}{|x|^6}.
$$

With $e=(1,i,0,0,0,0)/\sqrt2$, take $O_N=[\mathcal O_N(e)+\mathcal O_N(e^*)]/\sqrt2$. This matches the vacuum-normalized Hermitian probe in the problem. Since $[0,3,0]$ is irreducible and the state is R invariant, its invariant two-point tensor is unique:

$$
\langle\mathcal O_N(Y_1,x)\mathcal O_N(Y_2,0)\rangle_\beta
=(Y_1\cdot Y_2)^3G_N(x).
$$

For the dimensionless time-line coordinate $s$, choose

$$
Y(s)=\frac1{\sqrt2}
\bigl(2is,0,0,0,i(1-s^2),1+s^2\bigr).
$$

Direct contraction gives $Y(s)^2=0$ and $Y(s)\cdot Y(t)=(s-t)^2$. Hence

$$
\boxed{
\beta^6\left\langle
\mathcal O_N(Y(z),\beta z)\mathcal O_N(Y(0),0)
\right\rangle_\beta=H_N(z).
}
$$

This is an exact reconstruction from R symmetry, not a replacement of the operator by a differently normalized thermal probe. The polarization is the time-line restriction of the vacuum construction in [Drukker and Plefka, arXiv:0901.3653v2, §§2.1–2.2](https://arxiv.org/html/0901.3653v2#S2.SS2). There, twisted translations are supersymmetry-exact and vacuum Ward identities make the correlator position independent.

The thermal spin structure prevents that last step. Without an R-symmetry holonomy, a parameter preserving periodic bosons and antiperiodic fermions must itself be antiperiodic. A flat conformal Killing spinor has

$$
\varepsilon(x)=\varepsilon_0+x^\mu\gamma_\mu\varepsilon_1.
$$

Requiring $\varepsilon(\tau+\beta,\mathbf x)=-\varepsilon(\tau,\mathbf x)$ for all $\tau,\mathbf x$ first sets $\varepsilon_1=0$ and then $\varepsilon_0=0$. The vacuum $Q+S$ generator used in the twist is therefore not a global symmetry of this thermal path integral. The polarization itself also is not periodic in $s$.

This is directly visible in the Gaussian plasma benchmark already calculated in [sym-control.md](sym-control.md):

$$
H_N^{\rm free}(z)=\left(\frac{\pi z}{\sin\pi z}\right)^6,
$$

which is not constant. The same twisted-polarization identity holds there. Thus even before interactions, R reconstruction does not make the ordinary thermal twisted correlator topological.

More quantitatively, let $\mathcal Q$ be a vacuum twisting charge and choose an odd descendant $\mathcal V(z)$ so that the local algebra gives $\partial_z\mathcal O_N(Y(z),\beta z)=\delta_{\mathcal Q}\mathcal V(z)$, with constants absorbed in $\mathcal V$. The other twisted insertion is $\mathcal Q$ closed. Then the physical-germ derivative of $H_N$ is the broken Ward term for the odd product $\mathcal V(z)\mathcal O_N(Y(0),0)$. It is an integrated supercurrent three-point function with the appropriate $Q+S$ boundary kernel, rather than zero. Continuing that entire defect function along the chosen path would reconstruct the corresponding change of $H_N$; interchanging its spatial integral with continuation needs its own convergence estimate. No bound on this defect has been obtained here.

Protected twisted multipoint correlators likewise do not automatically give the positive moments needed for a hypercontractive estimate. Such norms involve adjoints and alternating polarizations. They are not the same common-$\mathcal Q$-closed configuration used in the vacuum twist, and no required thermal Rényi or hypercontractive constant follows from the protected two-point normalization.

## Finite-temperature non-renormalization scope

There is a genuine inheritance result for planar adjoint gauge theories in the low-temperature phase on compact space: [Brigante, Festuccia and Liu, hep-th/0509117v2](https://arxiv.org/abs/hep-th/0509117v2) relate thermal single-trace correlators there to vacuum correlators by image sums. Its hypotheses do not describe the sphere-to-flat plasma limit at each finite rank, followed by $\lambda_N=\sqrt N$. A bonus-symmetry or inheritance statement in that regime cannot supply the missing estimate here.

## Outcome

Superconformal representation theory removes the visible protected multiplets from the branch difference and replaces each complete long multiplet's component phases by one exact twist phase. The thermal coefficients inside that multiplet remain independent state data subject to broken, current-inserted Ward identities. The twisted-sector construction reconstructs $H_N$ exactly but makes its failure of thermal protection a supercurrent boundary defect, not a calculable constant. These are additional structural constraints; none supplies the required uniform long-multiplet sum or a bound on the defect after continuation.
