# Conserved current tensor projection at zero momentum

For an even-spin primary in the four-dimensional \(JJ\) thermal OPE, the zero-momentum spatial-current retarded coefficient is one third of the scalar harmonic transform of the Euclidean current trace. Equivalently, current conservation selects one linear combination of the two allowed conserved tensor structures:

\[
\boxed{
\mathfrak b_{\Delta,J}
=W_{\Delta,J}\,
\frac{(3\Delta+J-6)A_{\Delta,J}
+(\Delta+J)C_{\Delta,J}}
{3(\Delta-3)}.}
\tag{1}
\]

Here \(A,C\) include the thermal one-point amplitude and the standard \(2^{-J}\) STF-to-Gegenbauer normalization; \(W_{\Delta,J}\) is the scalar harmonic weight derived in [causal integration](causal-integration.md). If \(T_{\Delta,J}\) denotes the coefficient of \(\rho^{\Delta-6}U_J(\eta)\) in the Euclidean trace, the same result is \(\mathfrak b_{\Delta,J}=W_{\Delta,J}T_{\Delta,J}/3\). The normalization and derivation are specified below. The formula applies directly to ordinarily integrable nonresonant blocks and extends to other dimensions only after the complete distributional or logarithmic limit is taken.

This resolves the tensor projection needed for the previous sufficient criterion. Conservation introduces a bounded rational multiplier on the scalar harmonic coefficients in the unitary real spectrum. It does not automatically remove the high-spin exponential growth of \(W_{\Delta,J}\). The trace has the scalar harmonic expansion needed for thermal inversion, so a separate inversion of the two tensor coefficient functions is unnecessary if the trace obeys that contour argument's analyticity and growth hypotheses. The unknown quantities remain the exact finite-coupling trace coefficients and the bounds needed to sum their complete spectrum.

## Conformal OPE basis

Let \(x=(\tau,\mathbf x)\), \(q=x^2=\rho^2\), and \(z\) be a null polarization for a symmetric traceless primary \(\mathcal O_{\Delta,J}\):

\[
h=x\cdot z,\qquad z^2=0,\qquad
\alpha=\frac{\Delta-J-6}{2}.
\]

For even \(J\geq2\), use the parity-even exchange-symmetric leading OPE coefficient

\[
\begin{aligned}
\mathcal C_{\mu\nu}(x,z)
=q^\alpha\Big[
&a\,\delta_{\mu\nu}h^J
+b\,\frac{x_\mu x_\nu}{q}h^J\\
&+c\,(x_\mu z_\nu+x_\nu z_\mu)h^{J-1}
+d\,qz_\mu z_\nu h^{J-2}
\Big].
\end{aligned}
\tag{2}
\]

The coefficients \(a,b,c,d\) are defined in this basis and may include the chosen primary two-point normalization. They do not yet include its thermal one-point amplitude.

The four-structure parity-even basis and its reduction to two conserved structures are standard conformal three-point kinematics. The leading-OPE uplift is given in Costa–Penedones–Poland–Rychkov, [Spinning Conformal Correlators, section 4.2.4](https://arxiv.org/html/1107.3554#S4.SS2.SSS4); the identical-current count appears in [section 5.3, equations (5.25)–(5.28)](https://arxiv.org/html/1107.3554#S5.SS3). In that paper's coefficients, (2) corresponds to \(a=\gamma\), \(b=\alpha_{\mathrm{CPPR}}-2\gamma\), \(c=-\beta_{\mathrm{CPPR}}\), \(d=\eta_{\mathrm{CPPR}}\), with a common normalization absorbed. Odd-spin parity-even exchange is excluded by identical-current conservation. This note treats the parity-even diagonal-current channel relevant to the selected state.

Thermal translation invariance makes descendant one-point functions vanish. The thermal block is therefore the leading tensor (2) contracted with the primary one-point tensor. This statement does not assert convergence of the complete thermal OPE.

## Ward relation

Taking the divergence of (2), using \(z^2=0\), gives

\[
\partial_\mu\mathcal C_{\mu\nu}
=q^{\alpha-1}x_\nu h^J\,X
+q^\alpha z_\nu h^{J-1}\,Z,
\]

with

\[
\begin{aligned}
X&=(\Delta-J-6)(a+c)+(\Delta-3)b,\\
Z&=Ja+(\Delta-2)c+(\Delta-J-4)d.
\end{aligned}
\tag{3}
\]

Conservation away contact terms is \(X=Z=0\). Symmetry gives the corresponding condition on the other current index. At generic dimensions one may solve for

\[
b=-\frac{(\Delta-J-6)(a+c)}{\Delta-3},
\qquad
d=-\frac{Ja+(\Delta-2)c}{\Delta-J-4}.
\tag{4}
\]

At a zero of a denominator in (4), the unsolved equations (3), rather than this parameterization, define the admissible structures. In particular, a dimension or twist resonance must not be removed by dividing through its vanishing factor.

## Thermal harmonic projection

Let \(e=(1,\mathbf0)\), and define the thermal amplitude \(t_{\mathcal O}\) by

\[
\langle\mathcal O_{\mu_1\ldots\mu_J}\rangle_\beta
=t_{\mathcal O}\,\beta^{-\Delta}
\operatorname{STF}(e_{\mu_1}\cdots e_{\mu_J}).
\tag{5}
\]

Set \(\beta=1\). In four dimensions,

\[
H_J(x)
:=\operatorname{STF}(e^{\otimes J})\cdot x^{\otimes J}
=\frac{\rho^J}{2^J}U_J(\eta),
\qquad \eta=\frac{\tau}{\rho}.
\tag{6}
\]

The STF contraction of (2) is obtained by

\[
h^J\mapsto H_J,\qquad
z_\nu h^{J-1}\mapsto\frac{\partial_\nu H_J}{J},
\qquad
z_\mu z_\nu h^{J-2}
\mapsto\frac{\partial_\mu\partial_\nu H_J}{J(J-1)}.
\tag{7}
\]

Consequently,

\[
G_{\mu\nu}^{(\mathcal O)}(x)
=t_{\mathcal O}q^\alpha
\left[
a\delta_{\mu\nu}H_J
+b\frac{x_\mu x_\nu}{q}H_J
+\frac cJ(x_\mu\partial_\nu+x_\nu\partial_\mu)H_J
+\frac{dq}{J(J-1)}\partial_\mu\partial_\nu H_J
\right].
\tag{8}
\]

Rotational averaging gives \(\overline G_{11}=\frac13\sum_{i=1}^3G_{ii}\). Use harmonicity \(\Box H_J=0\), homogeneity, and

\[
\partial_\tau H_J=\frac{J+1}{2}H_{J-1},
\qquad
\tau H_J=H_{J+1}+\frac q4H_{J-1}.
\tag{9}
\]

The result contains exactly three scalar harmonics:

\[
\overline G_{11}^{(\mathcal O)}
=\frac{t_{\mathcal O}2^{-J}}3\,
\rho^{\Delta-6}
\bigl[E_-U_{J-2}(\eta)+E_0U_J(\eta)+E_+U_{J+2}(\eta)\bigr],
\tag{10}
\]

where

\[
\begin{aligned}
E_0&=3a+\frac b2+\frac{J-1}{J}c,\\
E_+&=-\frac b4,\\
E_-&=-\frac b4-\frac{J+1}{J}c-\frac{J+1}{J-1}d.
\end{aligned}
\tag{11}
\]

Thus the effective angular degree is generally \(J-2,J,J+2\), rather than the exchanged spin alone. This gives the explicit current tensor projection left unspecified in the earlier scalar-weight calculation.

## Integrated coefficient

Write

\[
W_{\Delta,\ell}
=2\sin\!\left[\pi\left(\frac\Delta2-3\right)\right]I_{\Delta,\ell},
\]

\[
I_{\Delta,\ell}
=\pi2^{\Delta-3}(\ell+1)
\frac{\Gamma((\Delta+\ell-2)/2)
\Gamma((\Delta-\ell-4)/2)}
{\Gamma(\Delta-2)}.
\tag{12}
\]

For a direct ordinary integration of every term in (10), take

\[
\Delta-J>6.
\tag{13}
\]

The stronger threshold compared with the scalar \(J\)-harmonic condition comes from the \(J+2\) term. In this range no lightcone endpoint distribution is needed. After the discontinuity and causal spatial integral,

\[
R_{11}^{(\mathcal O)}(t,k=0)
=t^{\Delta-3}\frac{t_{\mathcal O}2^{-J}}3
\left[E_-W_{\Delta,J-2}+E_0W_{\Delta,J}+E_+W_{\Delta,J+2}\right].
\tag{14}
\]

The neighboring weights satisfy

\[
\begin{aligned}
\frac{I_{\Delta,J+2}}{I_{\Delta,J}}
&=\frac{J+3}{J+1}
\frac{\Delta+J-2}{\Delta-J-6},\\
\frac{I_{\Delta,J-2}}{I_{\Delta,J}}
&=\frac{J-1}{J+1}
\frac{\Delta-J-4}{\Delta+J-4}.
\end{aligned}
\tag{15}
\]

Insert (4), (11), and (15). The shifted-weight denominators cancel, leaving

\[
\frac13
\left[
E_-\frac{I_{\Delta,J-2}}{I_{\Delta,J}}
+E_0
+E_+\frac{I_{\Delta,J+2}}{I_{\Delta,J}}
\right]
=\frac{(3\Delta+J-6)a+(\Delta+J)c}{3(\Delta-3)}.
\tag{16}
\]

Define the two thermal tensor coefficient functions in \(U_J\) normalization by

\[
A_{\Delta,J}=\frac{t_{\mathcal O}a}{2^J},
\qquad
C_{\Delta,J}=\frac{t_{\mathcal O}c}{2^J}.
\tag{17}
\]

Equations (14)–(17) prove (1). If multiple primaries have the same \((\Delta,J)\), their contributions may be grouped only after retaining their respective thermal products and tensor coefficients.

At zero momentum one conserved tensor combination is invisible:

\[
(3\Delta+J-6)A_{\Delta,J}
+(\Delta+J)C_{\Delta,J}=0.
\tag{18}
\]

Conservation itself does not impose (18). It is an additional relation on the OPE data if it happens to hold in a specific family.

## Trace reduction

The simplification has a direct invariant explanation. Trace (2) before thermal contraction:

\[
\delta^{\mu\nu}\mathcal C_{\mu\nu}
=q^\alpha h^J(4a+b+2c).
\]

The \(d\) term vanishes because \(z^2=0\), equivalently because \(\Box H_J=0\) after STF contraction. Hence

\[
g_{\mathrm{tr}}^E(\tau,r)
:=\delta^{\mu\nu}G_{\mu\nu}^E(\tau,\mathbf x)
=\sum_{\mathcal O}
T_{\Delta,J}\rho^{\Delta-6}U_J(\eta),
\qquad
T_{\Delta,J}=\frac{t_{\mathcal O}}{2^J}(4a+b+2c).
\]

The first Ward equation gives exactly

\[
\frac{T_{\Delta,J}}3
=\frac{(3\Delta+J-6)A_{\Delta,J}
+(\Delta+J)C_{\Delta,J}}{3(\Delta-3)}.
\]

Thus only the trace coefficient is required by the integrated spatial-current channel:

\[
\boxed{\mathfrak b_{\Delta,J}
=\frac13W_{\Delta,J}T_{\Delta,J}.}
\]

This relation also holds at the level of the complete positive-time causal distribution. The spatial integral of the same-generator charge-density commutator is zero:

\[
\int d^3x\,R_{00}(t,\mathbf x)
=-i\theta(t)\langle[Q^T,j_0^T(0)]\rangle=0,
\qquad t>0.
\]

One may establish this first in the regulated thermal state; local causality then makes the spatial support proper on compact positive-time intervals. Equal-time contact terms are outside this germ. The analytically continued Euclidean trace has the Minkowski time-component sign, but that density contribution vanishes at zero momentum. Spatial isotropy leaves precisely three equal spatial components. Therefore its retarded discontinuity is \(3R_{11}(t,k=0)\).

The trace itself is a scalar-valued thermal function with scaling exponent six, exchange/KMS symmetry, and the pure Gegenbauer expansion displayed above. It is not the two-point function of an independently specified scalar primary, and reflection positivity for a single scalar must not be assumed. However, Euclidean harmonic projection and the contour deformation in scalar thermal inversion are operations on such an expansion. The tensor calculation supplies that expansion directly. Application of the inversion formula requires angular analyticity, growth, and arc control. [The thermal-angular derivation](thermal-angular.md) now establishes suitable fixed-radius bounds at finite \(N\) using causal screening and positive component transfer measures; their planar uniformity remains a separate issue.

There is a separate order-of-limits condition: the problem assumes a planar limit of the spatially integrated physical-strip response, not a controlled local planar trace before integration. Trace inversion requires that local object with its angular bounds, or a finite-\(N\) inversion whose limit can be controlled. The [large-spin thermal analysis](large-spin-thermal.md) spells out this adaptation and its remaining hypotheses. The regulated charge Ward identity does not license an unproved interchange of these limits.

The trace reduction is a retarded statement and requires no finite density susceptibility. If the zero-momentum two-sided density response also exists, its conserved-charge contribution is time independent, so it changes the two-sided trace relation only by a constant. Such a constant is entire and does not affect the continuation question.

## Bounded tensor multiplier

For real unitary dimensions \(\Delta\geq J+2\) and even \(J\geq2\), define

\[
\mathcal E_{\Delta,J}
=\frac{(3\Delta+J-6)A_{\Delta,J}
+(\Delta+J)C_{\Delta,J}}{3(\Delta-3)}.
\]

Then

\[
|\mathcal E_{\Delta,J}|
\leq\frac83|A_{\Delta,J}|+2|C_{\Delta,J}|.
\tag{19}
\]

For example, the first multiplier is

\[
\frac{3\Delta+J-6}{3(\Delta-3)}
=1+\frac{J+3}{3(\Delta-3)}
\leq1+\frac{J+3}{3(J-1)}
\leq\frac83.
\]

The second is bounded in the same way. Thus the tensor projection adds no exponential spin cost relative to the scalar weight in the same \(U_J\) normalization.

Once termwise distributional integration has been justified on an initial positive-time interval, a sufficient bound for the integrated retarded OPE at \(r_0\) is

\[
\sum_{\mathcal O}
|W_{\Delta,J}\mathcal E_{\Delta,J}|\,r_0^\Delta<\infty.
\tag{20}
\]

This bound preserves cancellations within the conserved tensor coefficient before taking absolute values. A stronger convenient condition is obtained by replacing \(|\mathcal E|\) with the right-hand side of (19). These are coefficient conditions on the integrated series; by themselves they do not prove the initial local-OPE/discontinuity/integration interchange or justify discarding endpoint terms.

The factor \(2^{-J}\) in (17) is a basis normalization, not a physical large-spin suppression. The natural products \(t_{\mathcal O}a\) and \(t_{\mathcal O}c\) can compensate it. Bounds must be stated in one fixed normalization throughout; moving this factor between the coefficient and the harmonic cannot improve convergence.

## Explicit transverse structure

A useful conserved basis element is

\[
\mathcal C_{\mu\nu}^{P}
=(\delta_{\mu\nu}\Box-\partial_\mu\partial_\nu)
\left[q^{(\Delta-J-4)/2}h^J\right].
\tag{21}
\]

Its coefficients in (2) are

\[
\begin{aligned}
a&=(\Delta-J-4)(\Delta+J-3),\\
b&=-(\Delta-J-4)(\Delta-J-6),\\
c&=-J(\Delta-J-4),\\
d&=-J(J-1).
\end{aligned}
\tag{22}
\]

They satisfy both Ward equations identically. The coefficient in (16) becomes

\[
(\Delta-J-4)(\Delta+J-2).
\tag{23}
\]

For a nonresonant twist above six this is nonzero and only polynomial in spin and dimension. In the harmonic normalization of the seed, its integrated retarded response is therefore proportional to

\[
W_{\Delta,J}(\Delta-J-4)(\Delta+J-2).
\]

This is an allowed conserved tensor structure in the general \(JJ\mathcal O\) kinematics. It shows that the scalar weight's exponential growth is not universally canceled by the Ward identities. It does not assert that its coefficient is nonzero in any specified SYM family; that is dynamical information.

## Fixed twist resummation

At fixed twist \(\sigma=\Delta-J\), equation (1) involves

\[
\mathcal E_{J+\sigma,J}
=\frac43A_{J+\sigma,J}
+\frac23C_{J+\sigma,J}
+\frac{6-\sigma}{3(J+\sigma-3)}
\left(A_{J+\sigma,J}+C_{J+\sigma,J}\right).
\tag{24}
\]

For \(\sigma>3\),

\[
\frac1{J+\sigma-3}
=\int_0^1dy\,y^{J+\sigma-4}.
\tag{25}
\]

Accordingly, if the two **exact** harmonic coefficient functions \(A,C\) possess the Mellin representations and integrable bounds used in the [fixed-twist resummation](large-spin-thermal.md), the extra tensor multiplier is implemented by a finite linear combination and one additional beta-type integral. It introduces no new exponential type along a vertical complex-spin contour. In the fixed-twist integral construction it also preserves the imaginary-axis singular locus of the scalar rational kernel. [The complex-spin contour theorem](spin-resummation.md) gives a separate criterion for moving trajectories.

The trace reduction permits using one scalar harmonic coefficient \(T\) instead of separately inverting \(A,C\). Neither formulation establishes the trace's inversion hypotheses or a uniform estimate over all exchanged families. A twist that varies with spin requires its own treatment and is not covered by the fixed-\(\sigma\) step (25).

## Ward identity for the full causal distribution

There is also an exact zero-momentum identity that avoids an inverse spatial Laplacian. For translation-invariant current correlators away equal-time contact terms, conservation in both indices implies

\[
\partial_t^2R_{00}(t,\mathbf x)
=\partial_i\partial_jR_{ij}(t,\mathbf x),
\tag{26}
\]

where the time component is the physical Minkowski charge density. Multiply by \(|\mathbf x|^2\), integrate, and use spatial rotation symmetry:

\[
\boxed{
R_{11}(t,k=0)
=\frac16\partial_t^2
\int d^3x\,|\mathbf x|^2R_{00}(t,\mathbf x).}
\tag{27}
\]

The derivation is distributional. On any compact positive-time interval, microcausality supplies proper spatial support, so the spatial integration by parts is legitimate for the full retarded distribution, including its lightcone-supported pieces. Terms supported at \(t=0\) are excluded from the positive-time germ. The corresponding Euclidean formula has the same displayed form with \(\partial_\tau^2G_{00}^{E}\); Wick rotation must include the time-component current factor.

The moment in (27) is not the total charge correlator: its \(|\mathbf x|^2\) weight retains nontrivial response even when the spatial integral of the charge-density commutator vanishes. Thus (27) is compatible with the problem's deliberate use of the spatial current rather than the conserved total charge.

Equation (27) removes a boundary-term ambiguity for the complete causal kernel. It does not commute the planar limit with an OPE sum or establish off-strip holomorphy of the weighted density kernel. The same exact high-frequency or spin-summed control is still required.

## Resonance and status

The direct derivation used \(J\geq2\), generic dimensions, and \(\Delta-J>6\). At lower twists, use (2)–(3) and a consistent distributional extension of the complete tensor block. In particular:

* A vanishing sine in (12) can multiply a gamma pole and leave a finite contribution.
* A logarithmic block requires a dimension derivative of the complete coefficient, including its tensor ratios.
* At an exceptional value in (4), the original Ward equations retain the tensor freedom that a singular parameterization can hide.
* The spin-zero block is a separate one-structure problem; it should not be obtained by substituting \(J=0\) into formulas with \(J^{-1}\) or \((J-1)^{-1}\).

The Ward reduction and rational simplification were performed symbolically, with the transverse element (21) giving the independent differential derivation (23). These are kinematic results, subject to later independent review. No bound on the actual finite-coupling trace coefficient \(T\), no convergence of its full spin sum, and no decision of the research proposition is claimed.
