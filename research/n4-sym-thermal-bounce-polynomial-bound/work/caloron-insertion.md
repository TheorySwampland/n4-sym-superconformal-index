# Thermal caloron insertion

## Result

For the ordinary antiperiodic thermal spin structure, a charge-one caloron has $2N$ adjoint Weyl kinetic zero modes per species, hence $8N$ for $\mathcal N=4$ SYM. The familiar sixteen symmetry-protected zero modes of the zero-temperature problem cannot be imported into this thermal calculation. Conversely, antiperiodicity does not eliminate the index zero modes.

There is no obstruction from Grassmann degree or $SU(4)_R$ flavor counting to the cubic pair in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). The reduction below gives its leading expression at fixed caloron moduli in terms of antiperiodic adjoint zero modes and the periodic covariant scalar Green function. It includes four scalar Wick-contraction terms; all four have the same canonical coupling order after zero-mode saturation. A calculation using only the classical scalar profiles would omit equally leading terms.

Subsequent calculations establish the [classical quartic lifting](caloron-lifting.md) and its [thermal action transfer](caloron-action-transfer.md), the [orientation block](caloron-orientation.md), and the [one-loop nonzero-mode determinant](caloron-determinant.md). The [fully contracted channel](caloron-contracted.md) now has actual periodic scalar kernels, and the [scalar-profile calculation](caloron-profile.md) combines the leading static tail of all four terms. The complete finite-distance Wick/profile sum is still unevaluated. These are fixed-rank semiclassical results, not an evaluated instanton correction or an estimate uniform along $\lambda_N=\sqrt N$. The collective-coordinate integral, consistent infrared resummation, and full prescribed continuation remain open.

## Kinetic zero mode and symmetry

[García Pérez–González-Arroyo–Sastre, 0905.0645](https://arxiv.org/pdf/0905.0645), equation (6.46), constructs $N$ quaternionic antiperiodic solutions, equivalently $2N$ complex Weyl solutions, for a charge-one $SU(N)$ caloron. Section 7.3.2 also obtains the count by replication: the doubled circle has $4N$ modes, split into $2N$ periodic and $2N$ antiperiodic modes on the original circle. Their earlier [0807.2285](https://arxiv.org/pdf/0807.2285), section 3.4, includes the trivial-holonomy Harrington–Shepard case. The boundary condition changes mode profiles and constituent localization; it does not remove these modes.

For a fixed bosonic caloron $A_m$, choose a normalized antiperiodic Weyl basis $\psi_i$, $i=1,\ldots,2N$, and write

\[
\lambda^A_\alpha(u)=\sum_{i=1}^{2N}\xi_i^A\psi_{i\alpha}(u;m),
\qquad A=1,2,3,4,
\qquad \psi_i(u^0+\beta)=-\psi_i(u^0).
\tag{1}
\]

All $8N$ Grassmann coordinates occur in the collective-coordinate integral. This is a statement about the quadratic Dirac operator, not about which directions survive the interactions as exact moduli.

At zero temperature the sixteen supersymmetric and superconformal directions drop out of the four-fermion action; see [Dorey et al., hep-th/9901128](https://arxiv.org/pdf/hep-th/9901128), equation (3.2) and its following discussion. A flat-space conformal Killing spinor $\epsilon+x\cdot\sigma\bar\eta$ cannot satisfy the antiperiodic thermal identification unless both parameters vanish. Thus that symmetry argument does not establish sixteen unlifted directions here. Its failure alone also does not establish that the thermal quartic form has a nonzero top Grassmann coefficient.

## Scalar-exchange reduction

Use canonically normalized fields and write $g=g_{\rm YM}$. At fixed $m$, let

\[
K_m=-D_{A_m}^2,\qquad \Delta_m=K_m^{-1}
\tag{2}
\]

on adjoint scalars with periodic thermal boundary conditions and the appropriate decay prescription in space. The six scalar components have the same quadratic operator because the caloron background has vanishing scalars. Any finite-volume or infrared regulator must be retained consistently in this definition and in the measure.

Define $J_m^I(\xi;u)$ by restricting the canonical Yukawa term to the fermion modes (1):

\[
S_Y[\varphi,\lambda_0]=g\sum_{I=1}^{6}\int d^4u\,
\varphi^{I a}(u)J_m^{I a}(\xi;u).
\tag{3}
\]

This definition includes the Euclidean phases, the $SU(4)$ Clebsch matrices, and color normalization, so no sign convention for a schematic Yukawa vertex is needed. Each $J^I$ is quadratic in $\xi$. Products of two antiperiodic zero modes are periodic, as required for the scalar source.

Completing the scalar Gaussian gives

\[
\Phi_m^I=-g\Delta_mJ_m^I,
\qquad
S_{4,m}=g^2Q_m,
\qquad
Q_m=-\frac12\sum_I\langle J_m^I,\Delta_mJ_m^I\rangle.
\tag{4}
\]

The sign in (4) follows from (3); it does not assert positivity of this nilpotent polynomial. Scalar exchange is the origin of the usual instanton four-fermion action, but its thermal overlap must be recomputed with (1)–(2), rather than obtained by inserting thermal parameters into the $\mathbb R^4$ ADHM formula.

In antisymmetric $SU(4)$ scalar notation, choose $Z=\varphi^{12}$ and $Z^\dagger=\varphi^{34}$, with normalization absorbed into the sources. Write

\[
\Phi_+(x)=gq_+(x),\qquad \Phi_-(y)=gq_-(y).
\]

The bilinears $q_+$ use flavors $1,2$, while $q_-$ use flavors $3,4$. They are two components of the same complexified instanton solution; $q_-$ is not to be replaced by complex conjugation after continuation of $x^0$.

The quartic polynomial $Q_m$ is an $SU(4)_R$ singlet. Its flavor tensor is proportional to $\epsilon_{ABCD}$, so every monomial contains one coordinate from each of the four flavors. Its mode-index overlap requires a dynamical calculation beyond this counting; for the aligned Harrington–Shepard caloron, that calculation is supplied by the subsequent lifting and orientation notes.

## Complete minimal Yukawa term

Take $\operatorname{tr}(T^aT^b)=\delta^{ab}/2$ and define $\kappa_N$ so that the charged parts of the vacuum-normalized probe are

\[
O_+=\kappa_Nd^{abc}Z^aZ^bZ^c,
\qquad
O_-=\kappa_Nd^{abc}(Z^\dagger)^a(Z^\dagger)^b(Z^\dagger)^c.
\tag{5}
\]

There are no holomorphic self-contractions: the Gaussian covariances are $\langle ZZ\rangle=\langle Z^\dagger Z^\dagger\rangle=0$ and $\langle Z^a(x)(Z^\dagger)^b(y)\rangle=\Delta_m^{ab}(x,y)$. Hence the scalar Gaussian expectation at fixed $m,\xi$ is exactly

\[
\langle O_+(x)O_-(y)\rangle_{\varphi\mid m,\xi}
=\sum_{r=0}^{3}g^{6-2r}\mathcal T_r(m;x,y;\xi),
\tag{6}
\]

where

\[
\begin{aligned}
\mathcal T_r={}&\kappa_N^2\binom3r^2r!\,
d^{a_1a_2a_3}d^{b_1b_2b_3}
\prod_{j=1}^{r}\Delta_m^{a_jb_j}(x,y)\\
&\times\prod_{j=r+1}^{3}q_+^{a_j}(x)
\prod_{j=r+1}^{3}q_-^{b_j}(y).
\end{aligned}
\tag{7}
\]

The multiplicities are $1,9,18,6$ for $r=0,1,2,3$. The first term uses only the classical scalar profiles; the last uses only three scalar propagators. Individual color contractions or Grassmann coefficients may vanish and have not been assumed nonzero.

For the term with $r$ propagators, the external profiles contribute $3-r$ coordinates of each flavor. Saturation therefore selects a unique power

\[
m_r=2N-3+r
\tag{8}
\]

of $Q_m$. The complete minimal-Yukawa numerator at fixed bosonic moduli is

\[
\boxed{
\mathscr I_m(x,y)=g^{4N}
\sum_{r=0}^{3}\frac{(-1)^{m_r}}{m_r!}
\int d^{8N}\xi\,\mathcal T_r(m;x,y;\xi)Q_m(\xi)^{m_r}.
}
\tag{9}
\]

Indeed,

\[
(6-2r)+2m_r=4N
\]

for every $r$. This equality is why adding scalar Wick contractions does not make these terms higher order after all zero modes are saturated. Equivalently, $8N$ fermion zero modes require at least $4N$ Yukawa vertices; pairing their scalar legs, either internally or with the six external scalar legs, generates precisely (9). Extra interaction vertices are beyond this fixed-modulus minimal-Yukawa calculation. The displayed $g^{4N}$ is not the complete coupling power of an instanton contribution: collective-coordinate Jacobians and normalization still multiply it.

For comparison, the corresponding fixed-modulus vacuum factor is

\[
\mathscr Z_m=\frac{g^{4N}}{(2N)!}
\int d^{8N}\xi\,Q_m(\xi)^{2N}.
\tag{10}
\]

Equations (9)–(10) neither assert $\mathscr Z_m\ne0$ nor require it in order to define the numerator. A residual null direction of $Q_m$ can invalidate full vacuum saturation while being absorbed by external profiles. Same-charge $O_+O_+$ and $O_-O_-$ terms vanish by $R$ symmetry, consistent with their unequal flavor counts.

## Thermal normalization

Let $d\widehat\mu_B(m)$ include the bosonic measure, all nonzero-mode determinant ratios, collective-coordinate Jacobians, and normalization relative to the zero-instanton partition function, but exclude $e^{-8\pi^2/g^2}$ and the integrations in (9)–(10). The formal leading charge-one correction to the charged correlator has the form

\[
\delta G_{+-,1}(x,y)=e^{-8\pi^2/g^2}
\int d\widehat\mu_B(m)\,
\bigl[\mathscr I_m(x,y)-G_{+-,0}(x,y)\mathscr Z_m\bigr].
\tag{11}
\]

Here $G_{+-,0}$ must be used to the same perturbative accuracy as the other ingredients. The subtraction follows by expanding the normalized thermal ratio. In particular, the $r=3$ term cannot simply be discarded: its caloron scalar propagator differs from the zero-sector propagator, so it does not equal $G_{+-,0}\mathscr Z_m$ pointwise in moduli. The Hermitian correlator requires the charge-conjugate insertion and the anti-caloron contribution as well.

The ordinary thermal determinant does not enjoy the periodic-spin-structure cancellation. Its subsequently computed rank-dependent factor is recorded in the determinant note. Equation (11) remains an integrand prescription rather than a completed finite-temperature semiclassical coefficient: the full insertion and consistently screened moduli integral are not yet evaluated.

## Continued profile divisor

A useful diagnostic is available without pretending that (11) has been integrated. In the trivial-holonomy Harrington–Shepard background, the prepotential is

\[
\Pi=1+
\frac{\pi\rho^2}{\beta r}
\frac{\sinh(2\pi r/\beta)}
{\cosh(2\pi r/\beta)-\cos(2\pi(\tau-a_0)/\beta)}.
\tag{12}
\]

This is [Rey–Hikida, hep-th/0507082v2, equation (2.6)](https://arxiv.org/pdf/hep-th/0507082), expressed with thermal period $\beta$; their temperature variable uses a different $2\pi$ convention. For real spatial distance $r$ and size $\rho>0$, zeros of the numerator of $\Pi$ occur at

\[
\tau-a_0=n\beta\pm ib(r,\rho),
\quad
b=\frac{\beta}{2\pi}\operatorname{arcosh}
\left[
\cosh\frac{2\pi r}{\beta}
+\frac{\pi\rho^2}{\beta r}\sinh\frac{2\pi r}{\beta}
\right].
\tag{13}
\]

These are genuine divisors of the complexified background ingredients, as can also be seen from derivatives of $\log\Pi$ in the action density. Whether a particular divisor survives the complete scalar overlap, Grassmann saturation, Wick sum, and normalization subtraction in (11) is a separate calculation.

For a product containing surviving factors at insertions $\tau$ and $0$, the center-coordinate poles include $a_0=\tau-ib$ and $a_0=+ib$. They approach the center contour from opposite sides and meet when

\[
\tau=n\beta+2ib.
\tag{14}
\]

The prescribed arc crosses the imaginary axis at $\tau=i\beta/\sqrt2$, so this candidate collision occurs at $b=\beta/(2\sqrt2)$. Real moduli satisfying it exist: for any $0\leq r<b$,

\[
\rho^2=\frac{\beta r}{\pi}
\frac{\cosh(2\pi b/\beta)-\cosh(2\pi r/\beta)}
{\sinh(2\pi r/\beta)},
\tag{15}
\]

with the regular limit $\rho=(\beta/\pi)\sinh(\pi b/\beta)$ at $r=0$.

At the endpoint $\tau_b=\beta(-1+i)/2$, the two-pole collision condition (14) is not met. Nevertheless single moving poles intersect the original real center contour: take $a_0=\beta/2$ modulo $\beta$ and $b=\beta/2$ in (13). The inherited contour therefore cannot generally be recovered by substituting the endpoint into an undeformed real-moduli integral.

This diagnostic does not establish a singularity of the full correlator at the imaginary-axis crossing, or at $\tau_b$. A continuum of such profile collisions can produce the ordinary Lorentzian cut with its branch point at $\tau=0$; the full collective-coordinate contour can deform, and the complete numerator can cancel candidate poles. It does explain why periodicity of each fixed-modulus scalar profile is insufficient to replace the selected continuation by a KMS-equivalent point. One must first define the integrated physical germ and continue its complete contour prescription along $\gamma$.

## Remaining calculation

The remaining finite-distance calculation is the sum of the profile terms with zero, one, and two scalar contractions, combined with the explicit fully contracted term and thermal partition subtraction. A paired caloron divisor survives the fully contracted channel, but its survival in the complete sum and its integration cycle are unresolved. The nonzero static tail identified in the profile note requires thermal matching before that whole integral is finite. Even a completed result at fixed rank and weak 't Hooft coupling would require a separate argument before use along $\lambda_N=\sqrt N$.
