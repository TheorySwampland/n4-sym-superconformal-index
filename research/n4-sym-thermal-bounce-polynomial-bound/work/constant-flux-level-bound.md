# A level-uniform bound for constant five-form mixing

The first-order constant Freund–Rubin five-form mixing has an exact operator norm at every massive flat type-IIB string level:

\[
\boxed{\left\|P_n\,\delta M^2[F_5]P_n\right\|
=2m_n|f|,
\qquad m_n^2=\frac{4n}{\alpha'},\quad n\geq1.}
\tag{1}
\]

Here $P_n$ projects onto the physical internal states at fixed flat string level and fixed massive rest momentum, and $F_5=f(e^{01234}+e^{56789})$ in conventional IIB Einstein normalization. The operator is the **first derivative at zero flux**, projected onto the degenerate flat mass shell. Equation (1) is independent of the number of states at that level. It does not bound the full finite-flux operator, its off-level matrix elements, or curvature corrections on the black brane.

The constant RR vertex is a product of spacetime supersymmetry currents. Its matrix on a fixed mass shell reduces to their zero modes, so the complete operator acts on the universal massive Clifford module and is the identity on its multiplicity space. This derives the absence of an independent shift or mixing of Clifford-vacuum representations at linear constant-flux order. A separate proof using two null fluxes gives the same upper bound from the exact plane-wave Green–Schwarz action. At $f=4/L$, the corresponding intrinsic first-order energy shift obeys

\[
|\delta E_n|\leq|f|,
\qquad |\delta\Delta_n|\leq4.
\tag{2}
\]

The dimension statement refers to the intrinsic mass correction in fixed-spin short-string/AdS matching. It is not a uniform estimate of all subleading terms for spins or levels that grow with coupling.

## Constant-vertex compression

[Polchinski, equation (2)](https://arxiv.org/html/hep-th/9510017v3) writes the RR vertex as a bilinear of the left and right weight-one spacetime-supersymmetry currents. At zero momentum its relevant part is

\[
V_F=t_F^{AB}j_{L,A}(z)j_{R,B}(\bar z),
\qquad j_A=e^{-\phi/2}S_A.
\tag{3a}
\]

Consider its on-shell three-point matrix element between physical states with the same massive momentum and flat string level. Expand $j_L(z)=\sum_r j_{L,r}z^{-r-1}$ and likewise on the right. GSO locality gives integer modes, and

\[
[L_0,j_{L,r}]=-rj_{L,r},\qquad
[\widetilde L_0,j_{R,s}]=-sj_{R,s}.
\]

Since the bra and ket have equal left and right weights separately, their matrix element of $j_{L,r}j_{R,s}$ vanishes unless $r=s=0$. Thus the physical projected cubic is precisely

\[
P_nV_FP_n=t_F^{AB}P_nQ_{L,A}Q_{R,B}P_n,
\tag{3b}
\]

with the appropriate physical normalization and picture identification. This is a statement about a three-point matrix element, not an assumption that an arbitrary finite RR background is an ordinary local worldsheet action deformation.

The picture qualification is important. A current in picture $-1/2$ sends an NS state in picture $-1$ to an RR state in picture $-3/2$; the string-field RR propagator operator supplies the subsequent picture conversion. [Berkovits–Zwiebach](https://arxiv.org/abs/hep-th/9711087) proves picture equivalence for nonzero-momentum physical BRST cohomology. It is applied here only to the massive external states, whose timelike momenta are nonzero. The zero-momentum background is held in its fixed $(-1/2,-1/2)$ class; its picture independence is neither needed nor asserted.

The first-order projected bracket in [Cho–Collier–Yin, equations (2.24)–(2.29)](https://arxiv.org/html/1811.00032v4#S2.SS3.SSS1) is exactly the object in (3b). There is no modulus integration in this cubic and no collision of two background insertions. Their NS–NS background starts at quadratic RR order. Thus neither an independent dilaton/contact term nor the metric backreaction adds a first-order operator to (3b) for this specified pure constant RR deformation.

## Clifford spectrum

At massive rest, choose Hermitian supercharges with

\[
\{Q_{L,a},Q_{L,b}\}=\{Q_{R,a},Q_{R,b}\}=2m_n\delta_{ab},
\qquad\{Q_{L,a},Q_{R,b}\}=0,
\quad a,b=1,\ldots,16.
\tag{3c}
\]

The first equality follows from the ten-dimensional super-Poincaré algebra. At nonzero mass this is the full Clifford algebra on thirty-two real generators. Hence the fixed-level Hilbert space decomposes as

\[
\mathcal H_n\simeq\mathcal F_{32}\otimes\mathcal M_n,
\qquad\dim\mathcal F_{32}=2^{16},
\tag{3d}
\]

where all supercharges act on $\mathcal F_{32}$ and as the identity on $\mathcal M_n$. This is the representation theorem for the full matrix Clifford algebra, not an assumption that the oscillator degeneracy can be neglected.

After using the rest-frame spinor metric, the Freund–Rubin bispinor is proportional to an orthogonal matrix $U$, represented by the four-direction product $\gamma^{1234}$ in the $SO(9)$ Clifford basis. Rotate the right charges by $U$ and define

\[
J_a=\frac{i}{m_n}Q_{L,a}(UQ_R)_a.
\tag{3e}
\]

Each $J_a$ is Hermitian, $J_a^2=1$, and $[J_a,J_b]=0$. Their joint eigenvalues independently take the values $\pm1$. The bilinear (3b) therefore has a completely specified form up to one universal normalization. That normalization cannot acquire a new level-dependent matrix: the only operators in (3b) are the charges themselves, and their normalization is fixed by (3c).

The exact [first-level calculation](konishi-flux-mixing.md) fixes the remaining coefficient. The BMP primary obeys sixteen annihilation conditions $Q_L-iUQ_R=0$, so it is an extremal eigenstate of $\sum_aJ_a$, with magnitude sixteen. This is their primary condition, rather than an inference from a known anomalous dimension. The independently normalized first-level mass shift has magnitude $2m_1|f|$. Consequently, up to the overall RR source phase already described in [the normalization note](konishi-flux-normalization.md),

\[
\boxed{
P_n\delta M^2[F_5]P_n
=\frac{m_nf}{8}\sum_{a=1}^{16}J_a\otimes\mathbf1_{\mathcal M_n}.
}
\tag{3f}
\]

Its unordered spectrum is

\[
\boxed{
\delta M^2_{n,k}=\frac{m_nf}{8}(16-2k),
\qquad k=0,\ldots,16.
}
\tag{3g}
\]

Within one complete Clifford module the multiplicities are $\binom{16}{k}$. The physical bosonic and fermionic subspaces retain the corresponding alternating parities. Equations (3e)–(3g) prove (1), including saturation, and show that no additional common primary shift or mixing between Clifford-vacuum representations occurs at this order. This conclusion concerns the complete physical level; restriction to a scalar or other smaller channel can reduce the norm.

## Null-flux projection

Write the maximally supersymmetric plane-wave metric as

\[
ds^2=-2dx^+dx^- -\mu^2x_Ix_I(dx^+)^2+dx_Idx_I.
\]

In the convention $R_{MN}=F_{MPQRS}F_N{}^{PQRS}/96$, its five-form is

\[
F_+=4\mu\,dx^+\wedge(e^{1234}+e^{5678}).
\tag{3}
\]

The literature uses several RR rescalings. [Metsaev–Tseytlin, equations (1.1)–(1.7)](https://arxiv.org/html/hep-th/0202109#S1) fixes the metric frequency and gives the exact quadratic light-cone Green–Schwarz action; their displayed five-form is rescaled relative to (3). In that action the fermion interaction linear in $\mu$ is the left/right mass bilinear. The bosonic metric interaction starts at $\mu^2$.

At zero flux, let $S_r^1,S_r^2$ be the left and right physical fermion modes, with $r\in\mathbb Z$. The spatial integral of the linear mass term has the mode structure

\[
\int d\sigma\,S^1\Pi S^2
=\sum_{r\in\mathbb Z}S_r^1\Pi S_r^2,
\qquad \Pi^2=1.
\tag{4}
\]

For $r>0$ the term annihilates one oscillator in each chiral sector and decreases each level by $r$; for $r<0$ it creates both and increases each level by $|r|$. Thus neither term survives projection onto a fixed level. Exactly,

\[
P_n\,\delta p^-_{\rm int}[F_+]\,P_n
=\mu P_n Q_0P_n,
\tag{5}
\]

where $Q_0$ is the fermion zero-mode bilinear. In a standard Clifford vacuum its eigenvalues are

\[
Q_0=N_L-N_R,
\qquad N_L,N_R\in\{0,1,2,3,4\}.
\tag{6}
\]

Consequently $\|Q_0\|=4$ and

\[
\left\|P_n\delta p^-_{\rm int}[F_+]P_n\right\|\leq4|\mu|.
\tag{7}
\]

The source formulas are [Metsaev–Tseytlin, equations (2.22), (2.33), and (2.63)–(2.72)](https://arxiv.org/html/hep-th/0202109#S2.SS4). Their nonzero-mode frequencies $\sqrt{r^2+(\alpha'p^+\mu)^2}$ provide a second description of the vanishing projected linear term. Equation (4) gives the direct projection argument, without assuming that the flux-dependent oscillator basis is unchanged.

The bosonic center-of-mass harmonic oscillator must be kept separate. Its spectrum contains a term linear in $|\mu|$ after solving the confining problem, but its operator starts with $\mu^2x^2$. That singular change from a free particle to a bound oscillator is not part of the first-order zero-momentum RR insertion. It is therefore absent from (5). Including arbitrary bosonic center-of-mass excitations would destroy the bounded zero-mode statement.

## Freund–Rubin decomposition

Choose one sphere tangent direction, labelled $9$, and set

\[
A=e^{1234},\qquad B=e^{5678}.
\]

The following identity holds as an identity of self-dual five-forms:

\[
\begin{aligned}
F_5&=F^{(+)}+F^{(-)},\\
F^{(+)}&=\frac f2(e^0+e^9)\wedge(A+B),\\
F^{(-)}&=\frac f2(e^0-e^9)\wedge(A-B).
\end{aligned}
\tag{8}
\]

Each summand is a null plane-wave flux. For $x^+=(x^0+x^9)/\sqrt2$, the coefficient of $dx^+\wedge(A+B)$ in the first summand is $f/\sqrt2$, so its metric frequency is

\[
|\mu|=\frac{|f|}{4\sqrt2}.
\tag{9}
\]

The second summand is the image of the first under the proper spatial rotation by $\pi$ in the $(8,9)$ plane. At massive rest this is an $SO(9)$ little-group rotation. It acts unitarily on the physical string level and commutes with $P_n$. The two projected mixing operators therefore have equal norms; no comparison between inequivalent Hilbert spaces or gauges is required.

At rest, $p^+=m_n/\sqrt2$. To first order, a shift of the light-cone dispersion gives

\[
\delta M^2=2p^+\delta p^-.
\tag{10}
\]

Holding $p^+$ rather than the spatial rest momentum changes the latter only by $O(f)$, and the corresponding unperturbed energy change is quadratic; hence (10) gives the same first-order rest-energy shift. Combining (7), (9), and (10) gives

\[
\left\|P_n\delta M^2[F^{(\pm)}]P_n\right\|
\leq m_n|f|.
\tag{11}
\]

The first-order background bracket is linear in its RR insertion, so (8), (11), and the triangle inequality independently prove the upper bound in (1). No assertion that the sum of the two complete plane-wave metrics is an AdS solution is involved: their metric corrections start at second order and are not used in this derivative.

## Primary interpretation

The plane-wave proof requires only linearity and a triangle inequality. The stronger Clifford argument also identifies the spectrum and multiplicity action. The fermionic creation operators which diagonalize (3f) need not coincide with one chosen light-cone oscillator basis; nonzero oscillators occur in the dynamical spacetime supercharges. Equation (3d) is the precise representation-independent statement.

For fixed spin and sphere quantum numbers, the usual short-string/AdS matching gives the minimally propagating conformal primary

\[
\Delta=m_nL+2+O((m_nL)^{-1}).
\]

The intrinsic shifts from (3g), at $f=4/L$, are $4-k/2$. The lowest and highest states therefore lie at constant terms $-2$ and $6$, separated by the eight units of a long $PSU(2,2|4)$ multiplet. Under this matching the superprimary has

\[
\boxed{\Delta_{\rm superprimary}=m_nL-2+O((m_nL)^{-1})}
\tag{12}
\]

at each fixed level and fixed set of charges. Multiplet matching and the organization of higher levels into a common long-multiplet factor times Clifford-vacuum representations are described in [Alday–Hansen–Silva, section 2, equations (5)–(8)](https://arxiv.org/html/2303.08834v2#S2). Equation (12) does not supply a level-uniform next correction when the vacuum representation, spin, or sphere charges grow.

## Radial-source consequence

For the radial variable $h=\Delta/4$, the leading intrinsic flux shift satisfies $|\delta h|\leq1$. In the [analytic-source kernel bound](radial-source-kernel.md), the exponential factor is

\[
\exp\left[2(h-1)\operatorname{arsinh}R^{-1/2}\right].
\]

A shift by at most one changes it by a factor at most $\exp[2\operatorname{arsinh}R^{-1/2}]$, independent of string level. At $R=\rho_0\Lambda^2$ this is at most $\exp[2/(\sqrt{\rho_0}\Lambda)]$. Away from the small-$h$ endpoint, the rational prefactor also changes by a bounded factor. Likewise a heavy envelope $e^{-\kappa\Delta}$ changes by at most $e^{4\kappa}$ from this leading splitting. Thus the constant five-form term itself introduces no new exponential cost in $n$ into that source criterion.

This concerns the normalized analytic-source functional. It does not bound ratios of separated thermal coefficients near their sine poles; the complete resonant packet is still required. Nor does it supply the full source's analytic norm. The first-order splitting and the thermal source are different data.

## Uniformity limit

The constant in (1) is uniform in the level, but the statement remains a first-order **projected** result. The nonzero-mode terms in (4) connect different levels, and their effects return at second and higher orders. Neither (1) nor the plane-wave solution controls their norm for the non-null combined background. The actual AdS and black-brane metric corrections also enter at that order.

Accordingly, (12) is not a level-uniform remainder theorem. Spin, sphere momentum, string size, and curvature matrix elements can grow with $n$; even an otherwise short string may have growing subleading coefficients. Establishing a uniform finite-flux remainder over a range $n=n(\lambda)$ requires a separate estimate. The result obtained here is that the **leading constant-flux splitting itself** has no exponential multiplicity enhancement and shifts dimensions by at most four, before those remainders are considered.

The [second-order plane-wave calculation](plane-wave-second-order.md) supplies a complete-level quadratic norm and remainder for each null background, retaining the cancellation between its reduced resolvent and NSNS backreaction. The [mixed-background calculation](cross-flux-backreaction.md) gives the nonzero cross curvature, collision logarithm, and a first-level bosonic Hamiltonian contact. These advance the quadratic problem without identifying the full non-null second-order operator with the sum of the two plane-wave answers.
