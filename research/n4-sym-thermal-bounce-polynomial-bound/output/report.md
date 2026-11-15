# Exploration report

Research date: 2026-11-15 UTC, including twenty-eight exploration batches. **Paused at Owner's explicit batch compute limit; the proposition is unresolved.** The [current handoff](../work/continuation.md) and [pause checkpoint](../work/pause-checkpoint.md) record the saved state and next concrete steps. Resume only on Owner's instruction. This exploration has neither proved a polynomial bound nor produced a counterexample in the specified SU(N) N=4 SYM sequence. The mathematical implications and model calculations below remain subject to separate review; incomplete transfers and provisional calculations are marked explicitly.

## Target and scope

The [entry](../ENTRY.md), [input authority statement](../input/README.md), and [complete problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md) were read. The target is

\[
|H_N^\gamma((-1+i)/2)|\leq Cc_N^p,
\qquad c_N=(N^2-1)/4,
\qquad\lambda_N=\sqrt N,
\]

eventually in integer rank, for some finite constants independent of rank. The operator is the vacuum-normalized Hermitian cubic half-BPS scalar. The ordinary thermal sphere-to-flat limit precedes continuation; the specified upper arc fixes the branch. No KMS replacement, spatial integration, stress-sector projection, or supersymmetric ensemble has been substituted for this observable.

Finite-rank continuation and the supplied Abel bound are adopted as baseline knowledge, in accordance with the problem's authority statement. Their full proofs were not independently audited. They establish finiteness at every rank but supply no rank-uniform growth estimate.

## Main advance

The sharpest endpoint-specific criterion found so far compares the selected branch with the regular point $-z_b=(1-i)/2$. The [monodromy note](../work/monodromy-bound.md) derives the exact dimension-ordered identity

\[
H_N^\gamma(z_b)-H_N(-z_b)
=\sum_{\delta>0}a_{\delta,N}z_b^\delta(1-e^{-i\pi\delta}),
\]

and, when the following weighted sum is finite,

\[
\boxed{|H_N^\gamma(z_b)|\leq8H_N(1/2)+\mathcal W_N,\qquad
\mathcal W_N=\sum_{\delta>0}|a_{\delta,N}|r_b^\delta
|1-e^{-i\pi\delta}|.}
\]

Polynomial bounds on the midpoint amplitude and $\mathcal W_N$ prove the proposition without an auxiliary-radius loss. This is not a KMS replacement: the sum retains the entire difference between the branches. The factor obeys $|1-e^{-i\pi\delta}|\leq\pi\operatorname{dist}(\delta,2\mathbb Z)$, so a near-even-integer block with width $O(c_N^{-1})$ and total variation $O(c_N)$ has bounded cost. Taking the even-integer planar dimensions before resolving the growing coefficients would incorrectly discard the resonant logarithm. Neither required full-sequence bound has been proved.

There is now an exact superconformal refinement. The [thermal Ward analysis](../work/thermal-superward.md) proves that every R-singlet, even-spin conformal component of a given exchanged supermultiplet has the same half-turn phase

\[
e^{-i\pi\delta}=e^{-i\pi(\Delta_{\mathcal M}-\ell_{\mathcal M})}.
\]

The proof uses the $SU(4)_R$ center and Lorentz-spin parity, rather than assigning vacuum superblock weights to a thermal state. A complete finite multiplet therefore contributes its full endpoint component sum multiplied by $1-e^{-i\pi\tau_{\mathcal M}}$, where $\tau_{\mathcal M}=\Delta_{\mathcal M}-\ell_{\mathcal M}$. Allowed exactly short and semishort multiplets have even protected twist and give zero branch difference. Long multiplets carry the unresolved contribution. This preserves additional cancellation within each multiplet, but does not justify an arbitrary regrouping of the infinite dimension-ordered sum or determine the thermal coefficients.

The [operator formulation](../work/monodromy-operator.md) tests whether positive vacuum data can supply this estimate. Distributing a fixed power of $R(D)=|1-e^{-i\pi D}|$ between thermal and vacuum norms gives exact filtered Cauchy–Schwarz bounds. An explicit normalizable coherent-state model nevertheless has $\mathcal W_c=O(c^{-1})$ while every fixed such positive-norm bound is exponential in $c$. The model is not a thermal CFT. It shows that small fixed-sector anomalous shifts and a positive vacuum squared-monodromy norm do not by themselves solve the mixed thermal estimate.

A complementary sufficient condition uses smoothed signed OPE cutoffs. For a fixed integer $k\geq0$, define

\[
\mathcal M_{k,N}(r_0)
=\sup_{L>0}\left|
\sum_{0<\delta\leq L}a_{\delta,N}r_0^\delta
\left(1-\frac\delta L\right)^k\right|.
\]

For $k=0$ the weight is one at the endpoint, giving the original sharp partial-sum norm. With $\epsilon=\log(r_0/r_b)>0$ and $\theta_b=3\pi/4$, repeated integration of the bounded dimension partial sum gives the exact estimate

\[
\boxed{
|H_N^\gamma(z_b)-1|
\leq\mathcal M_{k,N}(r_0)
\left(1+\frac{\theta_b^2}{\epsilon^2}\right)^{(k+1)/2}.}
\]

Hence a polynomial bound $\mathcal M_{k,N}(r_be^{1/N})=O(c_N^q)$, for **one fixed** $k$, proves the requested proposition with exponent $q+(k+1)/2$. The [Riesz note](../work/riesz-bound.md) gives the full proof using only the assumed real dimension-ordered convergence.

This formulation preserves cancellation that the sharp norm can lose. For weighted coefficients $b_d=\eta^{-1}$ and $b_{d+\eta}=-\eta^{-1}$, the sharp norm is $\eta^{-1}$, while the first smoothed norm is $1/(d+\eta)$. Their continued combination remains bounded as $\eta\to0$ and tends to a logarithmic term. The dimension-three classical resonance makes this a relevant mechanism to investigate, but the two-term model is not identified with exact SYM data.

A [transport formulation](../work/transport-bound.md) makes the missing cancellation estimate more concrete. Pair positive and negative weighted OPE mass at dimensions $x,y$, leaving a residual measure $\nu$. At finite cutoffs, the endpoint is bounded by

\[
\|\nu\|_{\rm TV}
+\int|e^{-wx}-e^{-wy}|\,d\pi(x,y),
\qquad w=\epsilon-i\theta_b.
\]

A rank-polynomial bound on this quantity along a cofinal sequence of complete cutoffs directly proves the target. The transport cost is bounded by $|w||x-y|e^{-\epsilon\min(x,y)}$, so large opposite coefficients can be harmless when their splittings are small. A related relative cost $|x-y|/\max(x,y)$ controls the first Riesz norm. Neither required transport estimate has been established for the actual theory.

## What the generic information cannot establish

An explicit [positive spectral construction](../work/spectral-obstruction.md) shows why several otherwise promising ingredients cannot close the problem by themselves. The elementary version is

\[
g_N(z)=z^{-6}+(1-z)^{-6}
+e^{-N^2/4}\left[e^{-N^2z}+e^{-N^2(1-z)}\right],
\qquad h_N=z^6g_N.
\]

It has a positive thermal spectral representation, KMS reflection, the normalized short-distance singularity, and an absolutely convergent OPE-like expansion for $|z|<1$. Its coefficients are positive above a dimension of order $N^2$, with the usual leading fixed-rank cumulative coefficient asymptotic. The perturbation and all its fixed-order derivatives are exponentially small on physical-strip compact subsets. Nevertheless,

\[
|h_N(z_b)|\geq\tfrac18e^{N^2/4}-O(1).
\]

The note also constructs a version with noninteger power towers and genuine monodromy, preserving all these properties. Its moving-radius sharp partial sums grow exponentially despite the polynomial onset of eventual positivity.

These functions are **not constructed as local four-dimensional CFT correlators**, do not realize the specified central charge or superconformal operator algebra, and are not counterexamples to problem 117. Their role is to delimit proof strategies: physical-strip accuracy to all algebraic orders, spectral positivity, a polynomial crossover dimension, and fixed-theory Tauberian asymptotics do not supply the required uniform estimate in this wider class. Additional theory-specific information must enter.

## Other route

| Route | Result obtained | Missing ingredient |
| --- | --- | --- |
| [Negative OPE mass](../work/negative-mass-bound.md) | Exact estimate $|H_N^\gamma(z_b)|\leq H_N(r_b)+2\sum_\delta(-a_{\delta,N})_+r_b^\delta$ when the negative mass is finite | Uniform bounds on both physical amplitude and negative mass; a cutoff alone does not control weight or multiplicity |
| [SYM structure](../work/sym-control.md) | Free-plasma benchmark $H^\gamma(z_b)=i\pi^6/[8\cosh^6(\pi/2)]$; every $SL(2,\mathbb Z)$ frame has $\lambda'\geq\sqrt N$; a probe-specific thermal norm estimate | Ordinary thermal overlaps are not protected or supplied by vacuum localization; spectral projection alone can still be too expensive |
| [Classical bounce and string scale](../work/bounce-scaling.md) | Corrected integer-dimension asymptotics have quartic bounce amplification; a controlled cutoff envelope gives $O(T_N^4)$ | A breakdown scale does not bound the continued tail or other sectors; fixed-momentum control does not suffice for the local correlator |
| [Nonperturbative sector](../work/nonperturbative-sector.md) | Known fixed-order protected instanton coefficient functions sum to $O(e^{-8\pi^2\sqrt N})$ | Their high-frequency thermal insertions and continued prefactors are uncontrolled |
| [Positive contour and modular estimate](../work/positive-contour.md) | The endpoint lies outside positive thermal Hölder interpolation; direct finite-regulator control needs an inverse-density moment | No polynomial continuum estimate for that moment or suitable restricted-state Rényi cost |

The projected norm route admits a useful conditional obstruction. If thermal components of arbitrarily high fixed multistress order grow as powers $c_N^n$ and have nonvanishing alignment with the probe's exact dimension eigenspaces, then the projected norm itself cannot have any polynomial upper bound. This follows by choosing one fixed $n$ above any proposed exponent before taking $N\to\infty$. The required exact spectral alignment has not been established here; degeneracy and mixing matter. This result concerns a sufficient norm bound, not the target amplitude.

The classical scale analysis suggests a possible string-curvature onset $\beta\omega_s\sim\lambda^{3/8}=N^{3/16}$ for a fixed-dimension wave. Promoting it to a genuinely controlled quartic cutoff would suggest $c_N^{3/8}$. This is a heuristic candidate under additional hypotheses, not an upper bound, and is not needed for the exact mathematical results above.

## Further dynamical evidence

The continuation of the exploration focused on actual low-dimensional mixing data, heavy-string exchange, and a worldsheet mode equation rather than further general finiteness arguments.

### Caloron contribution

The [physical caloron reduction](../work/caloron-insertion.md) keeps the thermal antiperiodic fermions. Their kinetic zero-mode count is $8N$, not sixteen protected supersymmetry modes. The leading scalar Gaussian numerator contains four Wick/profile terms with multiplicities $1,9,18,6$. The term with $r$ scalar contractions requires the quartic-action power $2N-3+r$; all four have canonical Yukawa order $g_{\rm YM}^{4N}$. The note retains subtraction of the thermal partition contribution and identifies candidate collective-coordinate contour crossings along the prescribed arc. These crossings can describe an ordinary Lorentzian cut and do not establish a new singularity or a failure of the finite-rank baseline.

The [ADHM-chain calculation](../work/caloron-lifting.md) obtains a nonzero mixed quartic proportional to $(\rho/\beta)^4\epsilon_{ABCD}B^{AB}B^{CD}$ on the sixteen small-instanton core coordinates. Its finite-chain algebra and per-cell limit are derived, and the quartic's fourth power has a nonzero top Grassmann coefficient. The [periodic action-transfer proof](../work/caloron-action-transfer.md) now identifies it with the classical thermal Harrington–Shepard scalar-exchange action at fixed size and temperature: local field convergence, uniform spatial action tails, and time-boundary control justify the per-cell limit. This does not estimate a quantum determinant.

The [higher-rank orientation calculation](../work/caloron-orientation.md) separates the symmetric embedding source from the antisymmetric core source exactly and computes its per-cell quartic coefficient. For $SU(3)$ its Grassmann integrals are explicit. A one-scalar-contraction cubic channel lies in the caloron commutant, so that propagator is exactly free; its remaining local BPST overlap is nonzero. The local approximation is not uniform at the target thermal separation, and the term with no scalar contraction must still be combined with it. The exact thermal profiles and highest-pole combination are supplied by the later calculations below. The full screened correlator and its growing-coupling remainder remain uncontrolled. Classical lifting alone does not provide a target-correlator bound.

The [spectator Gram calculation](../work/caloron-gram.md) fixes the rank-growing fermion and bosonic orientation Jacobian ratios to one. Combining the known scalar determinants with the exact spectator saturation gives the [one-loop size factor](../work/caloron-determinant.md)

\[
\frac{e^{4[B_a(x)-B_p(x)]}}{(1+2x^2)^4}
e^{-NF(x)},\qquad
F(x)=4x^2-2\log(1+2x^2),\qquad x=\pi\rho/\beta.
\]

Here $B_a,B_p$ are rank-independent determinant functions. The quadratic terms proportional to $N$ cancel; $F(x)>0$ for real $x>0$ and starts at $4x^4$, giving the formal real-size scale $N^{-1/4}$. The comparison is between indicated determinant and orientation factors, not a ratio to the vanishing vacuum instanton partition function. The core Jacobian and the inherited paired-cycle contribution are now computed below. The full screened correlator and higher-loop control at $\lambda_N=\sqrt N$ remain missing. A positive real-size rate does not bound its complex continuation.

The [actual contracted thermal channel](../work/caloron-contracted.md) now reduces the $SU(3)$ color tensor to explicit periodic HS scalar kernels. Its paired-divisor pole survives that channel and the free partition subtraction. The [profile calculation](../work/caloron-profile.md) also combines the leading static tails of the Wick/profile terms: they leave a nonzero infrared tail, so a bare one-loop moduli integral is not yet finite. Screening the identified static matching component gives a finite convolution whose value on $\gamma$ is explicit. This does not complete the finite-distance Wick sum or justify the full collective-coordinate contour.

The [complete highest-pole calculation](../work/caloron-wick-pole.md) resolves cancellation at the leading paired-axis divisor. With the [actual thermal scalar blocks](../work/caloron-axis.md), the term with no scalar contractions has a nonzero $\Pi^{-10}$ coefficient after all fermion coordinates are saturated. The other Wick terms have maximal orders eight, six, and four. They therefore cannot cancel this pole. The coefficient extends to every rank $N\geq3$ and is $O(N^{-2})$ after dividing by the common fixed-moduli Grassmann partition factor and fixing the probe's vacuum normalization. That conditional normalization is not the Gibbs normalization or the full instanton measure.

The rank extension uses the [exact spectator generator](../work/caloron-rank-moment.md). For $M=N-2$ and the quartic coefficient $a$, it gives $Z_M(a,0)=a^{2M}(2M+2)!/2$ and $\langle F^{AB}F^{CD}\rangle=-M\epsilon^{ABCD}/(12a)$. Every fixed-degree spectator insertion has only a polynomial rank cost on compact complex moduli sets away from $a=0$. The subsequent joint rank/pole grading upgrades this Laurent result to a nonzero integrated saddle on the inherited paired cycle.

There is now an exact amplification mechanism for two stated profile-denominator models. The [BPST-shaped integral](../work/caloron-contour.md) has inherited residue growth $N^{5/2}e^{Nh_*}$ with $\operatorname{Re}h_* =\log(1+\pi^4/16)$. The [periodic HS model](../work/caloron-hs-contour.md) determines the actual moving residue cycle and gives $N^{-3/2}e^{Nh_0}$ with

\[
\operatorname{Re}h_0=2+2\log\sinh(\pi/2)
=3.666947407326\ldots.
\]

Their principal endpoint integrals remain bounded; the inherited residues cause the growth. The periodic model's saddle dominance is established by local Taylor bounds and an interval-arithmetic certificate. These are results for the defined models, not for the full probe numerator or the prescribed coupling sequence. Restoring the classical instanton action gives $N[\operatorname{Re}h-8\pi^2/\lambda]$, which is suppressive at sufficiently weak fixed coupling. Extrapolating that weak-coupling expression to $\lambda_N=\sqrt N$ is unjustified.

The [actual inserted-cycle calculation](../work/caloron-inserted-cycle.md) now goes beyond those denominator models. The separate fifth-order endpoint bounds identify a unique bidegree $(5,5)$. It produces a ninth-order center pole and eight normal derivatives of the size weight. The [restored measure and joint grading](../work/caloron-residue-weight.md) prove that the leading transverse residue has degree $N^6$, while every other Laurent or Wick term is at most $N^5$. The absolute measure has only $\Gamma(N-1/2)/\Gamma(N-1)\sim\sqrt N$, with all explicit coupling powers cancelled; its [core Gram factor](../work/caloron-core-gram.md) is also fixed. The radial Gaussian saddle contributes $N^{-3/2}$. Thus the actual charged one-caloron saddle has

\[
\mathscr V_{N,+-}^{\rm pair}(z_b)
=\mathcal A_*N^5e^{Nh_0-8\pi^2/g_{\rm YM}^2}
[1+O(N^{-1})],\qquad\mathcal A_*\ne0.
\]

The [determinant continuation](../work/caloron-determinant-continuation.md) proves that the remaining one-loop factor is holomorphic and nonzero throughout the inherited size deformation. Its exact one-dimensional integral gives a reproducible value at the saddle; numerical nonvanishing is not assumed. The [parity identity](../work/caloron-parity.md) makes the anti-caloron equal on the same continued branch, rather than its pointwise complex conjugate. Together with the two Hermitian charged orderings this supplies a factor four for this paired contribution at theta zero. It does not control other sectors.

The [infrared difference calculation](../work/caloron-infrared-difference.md) also resolves a normalization issue at this order. Both the linear and logarithmic large-center divergences are proportional to the same single-valued function $C(\tau)^2$, where $C(\tau)=1/[4\beta^2\sin^2(\pi\tau/\beta)]$. They cancel in the same-endpoint branch difference; equivalently, a weighted-reference subtraction gives a convergent fixed-size center integral. This does not determine the absolute screened correlator. A regular ADHM gauge and the determinant estimate $\Delta B(y)=y/2+O(y^2)$ make the zero-size residue endpoint bounded and integrable. The asymptotic applies to the entire inherited paired-cycle component. The resumed global theorem below now relates it to the complete specified Gaussian germ, retaining the necessary zero-size boundary correction. The coupling transfer remains missing. The displayed weak-coupling exponent changes sign only at $\lambda_*=21.5320\ldots$, outside parametrically weak coupling.

The determinant asymptotic $\Delta B(y)=\log y+\kappa_B+O(1/y)$ holds in closed slit-plane sectors. The common real-size multiplier is consequently comparable to $y^5/(1+y)^4$, and every fixed polynomial large-size envelope has an exponentially small tail under $e^{-N\mathfrak F(y)}$. The [size-integrability note](../work/caloron-size-integrability.md) supplies bounded-center small-size powers and a polynomial large-size envelope. The resumed [joint-corner estimate](../work/caloron-joint-corner.md) completes their missing overlap: the entire reference-subtracted center integral is bounded by $Cy^{-2}(1+|\log y|)$ at small $y$, uniformly in rank. Thus the full weighted-reference physical germ exists, and its physical comparison value is $O(\sqrt N)$ before restoring the fugacity. The [angular note](../work/caloron-angle-divisor.md) now classifies all four Wick channels using explicit off-axis ADHM rows: only the caloron divisors remain, and the subtracted center one-form is regular at zero and infinity.

The [global cycle theorem](../work/caloron-global-cycle.md) retains an additional zero-size boundary term $\mathcal B_N$ omitted from the earlier proposed identity. Higher-order poles and a moving radial endpoint produce this term even when the interior residue is integrable. Only four boundary jets survive in the actual insertion; they see $W_N(0)=1$ and $W_N'(0)=0$, giving $\mathcal B_N=O(\sqrt N)$. Consequently the full specified Gaussian germ obeys

\[
\mathcal F_N^\gamma(z_b)
=\mathcal F_N(-z_b)+\mathcal V_{N,+-}^{\rm pair,0}(z_b)+\mathcal B_N(z_b)
=\mathcal D_*N^5e^{Nh_0}[1+O(N^{-1})].
\]

This is a complete global asymptotic for the defined weighted-reference Gaussian coefficient, subject to separate review. Restoring the action multiplies it by $e^{-8\pi^2/g_{\rm YM}^2}$. It supplies neither the screened exact correlator nor a controlled expansion at $\lambda_N=\sqrt N$, so it does not decide problem 117.

The [strong-coupling D-instanton calculation](../work/caloron-strong-coupling.md) quantifies that limitation. The first corrected black-brane dilaton gives a suppressive real probe potential proportional to $N\lambda^{-5/2}(w+w^2/2+w^3/3)$. On fixed compact complex $w$-domains the displayed term is $O(N^{-1/4})$ along the chosen sequence. Its leading small-size coefficient is related to the thermal marginal one-point function; inserting the known weak free energy reproduces the weak $4N(\pi\rho T)^4$ term. This agreement does not protect the full fixed-size insertion or measure at all couplings. The omitted radial tail, string corrections, and thermal vertex remain necessary.

The [growing-domain estimate](../work/dinstanton-domain.md) distinguishes two scales at the same known order. The thermal exponent correction tends to zero for $|w|=o(N^{1/12})$, while the bare $e^{-8\pi^2\sqrt N}$ suppression survives uniformly for the larger domain $|w|=o(N^{1/4})$. Action competition first occurs at the string-curvature core. The note supplies an explicit remainder criterion for an exact all-angle lower bound on the action. A conditional finite-rank OPE argument also identifies the required dilaton charge of a normalized fixed-size instanton insertion; the vacuum fermion zero modes and the saturator's coupling dependence prevent assuming that charge from the protected marginal two-point function alone.

The [thermal saturation calculation](../work/thermal-instanton-saturation.md) now evaluates a specific protected eight-derivative supervertex on the ordinary Euclidean black brane, including its full radial integral. With the lattice-normalized Eisenstein series, its contribution is $\delta f_{[8]}=-15\sqrt\pi\sqrt N\,T^4\mathfrak E_{3/2}/1024$. The entire nonzero-charge sum along the requested sequence obeys

\[
\delta f_{[8]}^{\rm inst}
=-\frac{15\pi^{3/2}}{128}\sqrt N\,T^4e^{-8\pi^2\sqrt N}
\left[1+\frac3{64\pi^2\sqrt N}+O(N^{-1})\right].
\]

All fixed dilaton and theta derivatives retain polynomial prefactors times this suppression. Its normalized radial distribution is $12u^{11}du$ on $0\leq u\leq1$, so this strong-coupling thermal contribution has horizon-scale support rather than rank-growing localization near zero size. The vertex saturates the sixteen fermionic variables without dividing by an unsaturated vacuum partition function. This is one effective-action order, not the complete thermal free energy or the cubic correlator.

The [saturated Ward calculation](../work/saturated-instanton-ward.md) also fixes an ambiguity in the proposed coupling transfer. The reduced weak instanton measure retains $g^8$, while actual normalized saturators and separated marginal insertions have compensating, prescription-dependent contact terms. Rescaling a saturator cannot remove its normalized Ward response. The known protected coefficient has charge $-\tfrac12-S_0K_0(S_0)/K_1(S_0)$, strictly between $-S_0-\tfrac12$ and $-S_0$. The new thermal vertex realizes this same Bessel response at its stated order. A fixed-size all-coupling insertion and a uniform continued remainder remain unproved.

The subsequent [KK lift](../work/kk-scalar-lift.md) now fixes the actual dimension-three metric/five-form mode and its normalization on any five-dimensional Einstein factor, including the black brane. The Hessian metric term extends by Ricci covariance, so no extra Weyl-dependent linear mixing is needed at two derivatives. The standard IIB five-form is four times the LMRS reduced convention. The [eight-derivative Hessian](../work/kk-eight-derivative-hessian.md) retains the completion: its background first derivative in the five-form tensor vanishes, eliminating the second five-form jet, but its first jet is nonzero and contributes to the quadratic action.

The [complete principal vertex](../work/kk-principal-vertex.md) gives the actual on-shell four-external-derivative class

\[
\delta\mathcal K^{\rm prin}_{[8]}=-48\gamma w^2Q^2,
\qquad Q=\sum_{i=1}^3p_{\hat i}^2,
\qquad \gamma=\frac{\mathfrak E_{3/2}}{16(4\pi N)^{3/2}}.
\]

The angular coefficient before canonical normalization is $5760$, split into $3744$ from curvature and $2016$ from the five-form. Thus a metric-only calculation would miss a nonzero part. The [background kernel](../work/kk-scalar-background.md) separately supplies the full frequency/momentum metric-shift contribution and the fixed-temperature dilation term $15(\hat\omega\partial_{\hat\omega}+\hat p\cdot\partial_{\hat p}-2)\mathcal G_0$. The [complete lower kernel](../work/kk-lower-kernel.md) now supplies all four direct radial functions in a horizon-regular field convention, including the second curvature/volume jet and both nonlinear singlet field conversions. Its source-response formula retains the nonlinear leading solution, or equivalently the background shift, once rather than omitting or double-counting it.

The completed direct functions are

\[
\begin{aligned}
d_r&=-90w^2+336w^3,&d_t&=54w^2+192w^3,\\
d_x&=1014w^2-1600w^3,&d_0&=-4050w^2+3456w^3+\frac{135}{4}w^4.
\end{aligned}
\]

Their regular reduction cancels the temporal quartic structures and gives $d_r(1)=d_t(1)=246$. Together with the background, they specify a finite one-dimensional insertion integral for the full first-order momentum-space response, with its source normalization and fixed-temperature dilation. This closes the stated quadratic-vertex calculation at one effective-action order; it does not close the continued remainder.

The [radial normal form](../work/kk-radial-normal-form.md) then gives the actual correlated core perturbation. With $r=\omega^{-1/3}y$, $k=\kappa\omega^{1/3}$ and $\Gamma=\gamma\omega^4$,

\[
\xi=-\frac13(y^3+79\Gamma y^{-9}),\qquad
\frac{V}{\omega^2}=-\frac9{4y^6}-\frac{\kappa^2}{y^4}
+\Gamma\left(\frac{48\kappa^4}{y^{14}}+\frac{1747\kappa^2}{y^{16}}+\frac{54567}{4y^{18}}\right)
\]

at the displayed formal order. The direct radial couplings change the fixed-temperature optical primitive's leading coefficient from the background-only $55/3$ to $79/3$, while preserving the cancellation of horizon residues. The full perturbation is nonzero at $\kappa=0$. Its tree scale remains $\omega\sim\lambda^{3/8}$, or $N^{3/16}$ along the target sequence. These are outer matching formulas for $|\Gamma|/|y|^{12}\ll1$, not a controlled finite-$\Gamma$ equation at the singular endpoint.

Owner's four recent papers are retained as reference inputs without a broad re-audit. The [bounded continuation dictionary](../work/recent-continuation-reference.md) uses Jia–Rangamani's classical Stokes normalization: $q=y^2$ maps our equation to theirs, and the inherited contour fixes the label $j=0$, reproducing the saved $H_0^{(1)}+2H_0^{(2)}$ crossing at zero momentum. Grassi–Jia's reconstruction formula must also be continued through the target's integer $\nu=1$ resonance; the note retains its derivative and residue term. Neither reference supplies the finite-rank remainder.

Using that fixed ray convention, the [first-variation calculation](../work/kk-core-first-variation.md) evaluates the actual zero-momentum formal connection coefficient:

\[
\mathfrak R_0^{\rm tr}(\Gamma,0)
=-2+\frac{5905\pi^2}{3456}\Gamma+O_{\rm formal}(\Gamma^2).
\]

The Hankel contour moment is convergent with a fixed detour around the origin; analytic continuation combines the separately divergent radial pieces. An infinitesimal coordinate contribution cancels exactly, leaving the nonzero displayed coefficient. This is the derivative of the specified truncated ODE's canonical connection at zero coupling parameter. It neither selects an exact finite-$\Gamma$ interior completion nor fixes the sign of the full thermal amplitude.

The [projective reduction](../work/kk-core-projective-reduction.md) extends this to momentum-dependent response: the high-order pole insertion is equivalent, at first order, to constant-potential, momentum and auxiliary core-index derivatives of a regular canonical family. Its small-momentum coefficient is $F(\kappa)=5905\pi^2/3456+17.0626573690\,e^{-i\pi/3}\kappa^2+O(\kappa^4)$. The [complex-momentum estimate](../work/kk-core-momentum-bound.md) proves that $F$ is entire in $\kappa^2$ of order at most $3/4$. The [quartic-oscillator connection](../work/kk-core-decay-sector.md) also proves exponential decay, including the required analytic parameter derivatives, on closed subsectors of $-\pi/2<\arg\kappa<-\pi/6$. The positive real momentum ray instead has exponential classical growth.

Consequently the canonical moment

\[
M_1=\int_0^{e^{-i\pi/3}\infty}\kappa^2F(\kappa)\,d\kappa
\]

is absolutely convergent, ray independent in that sector, and real by the inherited reflection. Its nonvanishing and sign remain unproved. The [boundary resonance calculation](../work/kk-boundary-resonance.md) fixes the one-bounce retarded coefficient to $(i\pi^3/4)(\omega^2-k^2)\mathfrak R_0e^{i\omega t_b}$ for the stated vacuum normalization. The [local moment calculation](../work/kk-local-bounce-moment.md) therefore identifies the conditional first-order local term

\[
\beta^6\delta_\gamma G^\gamma(\beta z)
\sim-\frac{315\gamma M_1}{\pi^2(z-z_b)^8}.
\]

This coefficient requires uniform full-radial matching and Fourier control; it is not asserted as an unconditional pole of the full observable. The [exact momentum pole cone](../work/local-momentum-cycle.md) supplies a finite-pole-free coupled momentum/frequency cycle along the prescribed arc. The pole theorem alone does not bound the noncompact arcs; the fixed-frequency spatial step is supplied below. The target approach forces the frequency contour toward the reconstruction sector's boundary, so fixed closed-subsector estimates are insufficient: a uniform symbol remainder up to that boundary is explicitly required. The completed radial operator also gives an exact next overlap potential and a finite-contour error bound; a logarithmically growing core aperture is controlled, while the full high-momentum tail remains open.

The [fixed-frequency ultraviolet theorem](../work/kk-fixed-frequency-uv.md), with [explicit horizon Bessel matching](../work/exterior-bessel-matching.md), now removes the spatial arc at every frequency in a compact subset of the upper half-plane. It proves $\partial_\omega^5G_R^{(0)}=O(k^{-4})$ and $\partial_\omega^5G_R^{(1)}=O(k^{-6})$ uniformly for $-\pi/4\leq\arg k\leq0$; the arc errors are $O(K^{-1})$ and $O(K^{-3})$. The source coefficient is shown nonzero, and the horizon contribution is exponentially small after source normalization. These bounds close fixed-frequency spatial rotation, not the joint large-frequency core limit or the symbol estimate at the reconstruction wall.

The [large-index exterior construction](../work/exterior-large-order-matching.md) now controls the actual incoming source when $W=|\omega|\to\infty$ and $s=|k|/W\geq1$, including $s\to\infty$. After factoring its specified full phase and prefactor, its error is $O(W^{-1}+|k|^{-2/3})$, with frequency derivative estimates near the limiting coupled ray. The [local Airy theorem](../work/kk-compact-ratio-airy.md) separately controls a simple turning point uniformly on compact positive $s$ intervals. The [principal insertion](../work/kk-finite-ratio-insertion.md) gives explicit action derivatives whose $\Gamma=\gamma\omega^4$ normalization costs only a polynomial in $\kappa$. These are source, local-connection and principal-symbol results; an algebraically accurate full source does not determine an exponentially small selected bounce coefficient.

The [global classical action gap](../work/kk-canonical-action-gap.md) is explicit:

\[
\mathcal D(s)=2\ell\int_0^s\frac{t^{1/2}}{(1+t^2)^{1/4}}dt,
\qquad \ell=\frac{\sqrt\pi\Gamma(1/4)}{4\Gamma(3/4)},
\qquad \mathcal D(s)\geq\frac{4\ell}{3\,2^{1/4}}\min(s^{3/2},s).
\]

The inherited [paired action classes](../work/kk-paired-bounce-period.md) have gaps $\mathcal D$ and $i\mathcal D$, including the required horizon period. Both give uniform suppression through the endpoint frequency wall, with envelope $\exp[-c\min(|\kappa|^{3/2},|\kappa|W^{1/3})]$. Their compact difference cycle has unit modulus there. The [actual transport analysis](../work/kk-wall-stokes-transport.md) shows why the two geometric weights cannot simply be added: one triangular factor cancels from the published retarded column, and the continuation still requires the appropriate mutation and boundary normalization.

There is now an exact alternative to dividing by those intermediate compact-cycle factors. The [central-ray scalar problem](../work/kk-central-ray-source.md) is a positive Sturm operator with origin-regular boundary source

\[
a(W,K)\geq\frac{\sqrt\pi}{\Gamma(3/4)^2}>0.
\]

Its ratio to the zero-parameter source is a positive Fredholm determinant. An accretive complex pencil extends the zero-free bound to a neighborhood across the wall. In the central real basis, the [full incoming-column identity](../work/kk-central-ray-connection.md) is $B/A=b/a-\mathscr W(f_0,h)/(2aA)$, using only this source and the actual incoming-horizon source as denominators. Its reflection-odd part cancels the real central comparison exactly, with the resonant contact retained. The positive radial comparison is not a substitute thermal state or a finite-rank bound.

The [uniform source theorem](../work/kk-central-source-action-bound.md) now proves, for $L=1+\sqrt{W^2+K^2}$ and $\mathcal S=W\mathcal H(K/W)$,

\[
\frac{e^{-2}}{2\sqrt2}L^{-4}e^{\mathcal S}
\leq a(W,K)\leq e^{\pi/4}e^{\mathcal S}.
\]

It follows directly from an increasing coefficient in the exact positive first-order system, uniformly across the coalescing core and arbitrarily large momentum ratios. The normalized inverse source and all fixed parameter derivatives retain the gap $e^{-W\mathcal D(K/W)/\sqrt2}$ with polynomial loss. The [negative-pencil energy estimate](../work/kk-negative-central-response.md) controls the oscillatory source and response, while the [actual resonant boundary map](../work/kk-boundary-frobenius-bound.md) supplies a uniform coefficient extraction with its finite logarithmic normalization fixed.

The [open horizon quotient](../work/kk-open-horizon-quotient.md) then constructs the physical incoming column by an actual clockwise loop around one horizon. With $q=e^{-\pi\omega/2}$ and the continued negative-pencil solution $g$, $f_0-qg$ cancels the outgoing horizon component. This is not a square root of origin monodromy. The positive determinant controls its denominator and yields, at the canonical wall and for $W\geq1$,

\[
\left|m_{\rm in}-\frac ba\right|
\leq C L^6(1+\log L)
e^{-\pi W/\sqrt2-W\mathcal D(K/W)/\sqrt2}.
\]

All fixed parameter derivatives obey the same exponential with a conservative larger polynomial loss in a fixed Cartesian complex neighborhood. This bounds the actual full incoming remainder and hence its reflection-odd response. It does not by itself identify each monodromy iteration with a pure future-bounce exponential.

A separate [passive horizon current](../work/kk-horizon-passive-impedance.md) proves a positive real Robin impedance on the central ray by an exact complex-contour flux integral. The [current transfer formula](../work/kk-horizon-current-bound.md) bounds the reflected response without requiring an upper bound on that unknown impedance. The [outer action estimate](../work/kk-passive-tail-envelope.md) gives the stronger frequency-uniform normalized tail for $K=W^{1/3}t$, $W\geq1$, $t\geq2$:

\[
\frac{|\mathcal G_{\rm odd}|}{W^2e^{-\pi W/\sqrt2}}
\leq C(1+t^2)
e^{-c\min(t^{3/2},tW^{1/3})}.
\]

The same passive proof gives compact-core domination, so the exact normalized response has a frequency-independent integrable majorant over the entire momentum ray. The new [trace-norm core theorem](../work/kk-central-core-trace-limit.md) and [absolute source normalization](../work/kk-positive-core-normalization.md) prove $a(W,0)\sim\sqrt3e^{\pi W/(2\sqrt2)}/(\pi W)$ and the locally uniform normalized source limit $D(-t^2)$. [Actual oscillatory matching](../work/kk-negative-core-matching.md) then fixes the negative-pencil numerator with its boundary logarithm retained.

The resulting [exact wall limit](../work/kk-actual-core-wall-limit.md) is

\[
\frac{\mathcal G_{\rm odd}(W,W^{1/3}t)}{W^2X}
\longrightarrow-\frac{\pi^3}{8}\mathfrak R_0(e^{-i\pi/3}t).
\]

This is half the former conditional candidate for this projection. In particular the actual zero-momentum coefficient is $\pi^3/4$. The saved actual-equation diagnostic supports that correction; the proof uses the matched sources and exact quotient. The established domination now proves the weighted limit $\pi^3M_0/8$ and spatial coefficient $(i\pi/16)\Omega^3XM_0$. No median/lateral interpretation or selected frequency-to-time transfer is assumed. The [repetition analysis](../work/kk-reflection-odd-sector.md) still records why reflection alone does not select one bounce order.

The [paired Born formula](../work/kk-paired-horizon-born.md) supplies the full first protected-order derivative on the inherited horizon contours, without a singular-origin boundary prescription. The [outer transfer variation](../work/kk-outer-insertion-transfer.md) and [actual inner Robin variation](../work/kk-horizon-robin-variation.md) give, in the fixed-temperature convention,

\[
\frac{|\dot{\mathcal G}_{\rm odd}|}{W^6|X|}
\leq C(1+\kappa^8)e^{-c\min(\kappa^{3/2},\kappa W^{1/3})},
\qquad W\geq1,\quad\kappa\geq2.
\]

This closes the actual first-order tail at the exact wall. Compact inner control, effective-order core matching, off-wall derivatives and the all-order finite-rank remainder remain open. The formal first-order moment has not been identified by differentiating the classical wall theorem.


The [direct ultraviolet insertion](../work/kk-ultraviolet-insertion.md) fixes the leading correction at fixed temperature:

\[
\delta_\gamma G_E=\frac{3\pi^2}{2}\gamma r_0^4
\frac{k^2-3\omega_E^2}{(k^2+\omega_E^2)^2}
+\text{higher inverse-momentum terms},\qquad r_0=\pi/\beta.
\]

It also computes the next thermal power, retaining the first blackening correction to the wavefunction. The [resonant Fourier calculation](../work/kk-resonant-ope-correction.md) gives the displayed effective-order contribution

\[
H(z)\big|_{z^8\log z}
=\pi^8\left[-\frac1{280}+\frac{23775}{308}\gamma\right]z^8\log z.
\]

This recovers the classical resonance and supplies its first protected-interaction correction. It is a fixed low-order branch-sensitive coefficient, not control of the exact OPE tail or finite-rank sum.

The [regular-determinant numerical diagnostic](../work/kk-core-moment-diagnostic.md) now supports $M_1\approx-4.7030094$ and $M_0\approx0.1573411570608$. Increasing the radial accuracy, quadrature and momentum cutoff changes the two finest $M_1$ values by about $6.2\times10^{-9}$. The calculation retains the exact index phase and analytic contour Jacobian. It is not a nonvanishing proof: the total numerical error and infinite-tail constant have not been validated. The numerical sign does not replace either the exterior transfer or the all-order finite-rank remainder.




### Resonant block

The [resonant-block calculation](../work/resonant-block.md) imports explicit strong-coupling vacuum double-trace mixing matrices from the N=4 supergravity literature and identifies the conformal-primary descendants relevant to dimension eight. These data give splittings and off-diagonal matrix elements of order $N^{-2}$ in fixed finite sectors. They do not by themselves determine ordinary thermal one-point functions.

In the supplied classical scalar baseline, the spin-two and scalar dimension-eight thermal coefficients have residues $\pi^8/1120$ and $-\pi^8/1120$ at external dimension three. Including the temporal spin factors gives the nonzero normalized OPE term

\[
-\frac{\pi^8}{280}z^8\log z.
\]

The elementary rational residue calculation was performed symbolically from the supplied source formulas. To connect this logarithm to exact finite-rank spectral data requires an isolated complete block and controlled large-rank thermal overlaps; those hypotheses are stated in the note.

Under those hypotheses, a block of width $O(c_N^{-1})$, total variation $O(c_N)$, and bounded completed weight has an $O(1)$ pairing cost and continued contribution. If its first centered moment approaches the nonzero logarithmic coefficient, its sharp partial-sum norm is nevertheless $\Omega(c_N)$. This is a concrete conditional realization of the cancellation mechanism, tied to known N=4 vacuum data. It does not establish uniform control over a growing number of multistress sectors or the remaining exact OPE.

The [growing double-trace analysis](../work/growing-double-trace.md) goes beyond a fixed block on the vacuum side. The published all-twist supergravity matrices obey the exact retained-model norm

\[
\sup_{t\leq T,\,\ell}\|\Gamma^{(0)}_{t,\ell}\|
=\frac{(T-1)_4(T)_4}{180N^2}=O(T^8/N^2).
\]

The first known string correction has relative size $O(T^6/\lambda^{3/2})$, becoming competitive at $T\sim N^{1/8}$. The dimension shifts there remain only $O(N^{-1})$: string sensitivity precedes order-one gravitational spectral widths. Positivity of the negative anomalous-dimension matrix and known light-species averages also improve the $p=2\leftrightarrow3$ matrix and evolution estimate to $O(t^3/N^2)$, with a cutoff-independent $O(N^{-2})$ direct-sum bound when fixed radial damping is included.

These are uniform inequalities for the retained vacuum coefficients, not for their exact remainder. Growing double-trace twist also differs from growing stress number: positive-derivative quadratic operators have zero disconnected thermal expectation in a homogeneous state. Their connected coincidence coefficients require new control; fixed-order stress factorization does not supply it.

The [growing stress-number analysis](../work/multistress-number.md) identifies a separate limitation of known all-order resummations. Minimal-twist control excludes the scalar and spin-two terms that produce the first local logarithm. Moreover, allowed neutral quadratic probe–curvature interactions change the physical dimension-three coefficients while vanishing for the specially solvable negative external dimensions. Those special solutions therefore cannot determine the necessary matter-dependent resonant packet bound. This is an EFT scope statement; the example couplings have not been identified with exact values in the specified SYM theory.

The [metric-source calculation](../work/metric-cumulant.md) supplies an all-order connected criterion. A uniform zero-free complex source disk and a local bound $\log|Z[g+sf]/Z[g]|\leq Ac_N$ imply $|\kappa_k(f)|\leq Cc_Nk!K^k$ for all orders. Bell-polynomial counting then bounds normalized source moments by
$M^n\exp[O(n^2/c_N)/(1-Kn/(Mc_N))]$.
The relative enhancement is bounded through $n=O(\sqrt{c_N})$ and polynomial through $n=O(\sqrt{c_N\log c_N})$, at fixed source norm. This does not make the raw $M^n$ factor polynomial. A genuine point-source limit worsens the window, and metric contact terms differ from renormalized local multistress primaries. Zero-freeness, coincidence/mixing control, and the mixed probe couplings remain additional SYM inputs.

The [real-source theorem](../work/real-source-moment.md) removes complex zero-freeness from one possible moment route. If a positive observable has mean $\mu\geq mc_N$ and centered MGF bounded by $\exp(Ac_Nt^2)$ on a fixed real interval, then

\[
1\leq\frac{\langle X^n\rangle}{\mu^n}
\leq\exp\!\left(\frac{Ac_Nn^2}{\mu^2}\right),
\qquad n\leq t_0\mu.
\]

The square-root order window is sharp in scale. The Bessis–Moussa–Villani positive measure transfers the result to finite-regulator affine Gibbs source derivatives, which are Duhamel moments. A uniform real Kubo susceptibility bound suffices there; real polarization controls mixed derivatives with only a geometric extra cost. Golden–Thompson has the wrong direction to transfer a pressure upper bound to measurement moments. Moreover, nonlinear vacuum/source subtractions can destroy the BMV measure. A positivity-preserving continuum affine-source family and its real susceptibility bound remain missing, alongside the local operator and probe-coupling transfer.

The [protected stress-spectrum calculation](../work/static-stress-source.md) makes one limitation exact in the actual CFT. On $S_R^3$, with $\lambda_l=l(l+2)$ and orthonormal harmonic coefficients $f_{la}$, its connected vacuum energy-density correlator is

\[
\langle E_f(\tau)E_f(0)\rangle_{\rm vac,c}
=\frac{c_N}{6\pi^2R^2}
\sum_{l\geq2,a}\lambda_l(\lambda_l-3)|f_{la}|^2
\frac{e^{-(l+2)\tau/R}}{1-e^{-2\tau/R}}.
\]

Its positive static susceptibility grows logarithmically with the energy cutoff. Keeping only vacuum transitions gives a strictly positive logarithmic lower bound for the Gibbs susceptibility at every fixed sphere radius and rank. Thus a sharply timed compact affine energy source cannot realize the required cutoff-uniform real curvature bound. A filter with squared frequency multiplier $\beta\omega/[2\sinh(\beta\omega/2)]$ instead makes the zero-source Duhamel norm equal to the separated Euclidean midpoint correlator. It leaves the tilted source interval and localization unresolved.

The [scalar chessboard comparison](../work/chessboard-energy.md) does transfer a nonlinear factorized-bond source to homogeneous pressure, but its second source contact is essential and can make centered curvature negative. A [two-oscillator calculation](../work/local-energy-chessboard-obstruction.md) excludes the desired physical affine half-bond version. There is also a positive benchmark: a [free number-conserving heat-filtered energy source](../work/free-positive-energy-source.md) has an explicit curvature bound proportional to the chosen region's volume and the number of species, yielding the desired $e^{O(n^2/m)}$ relative moment window. It is spatially nonlocal and does not identify the interacting local stress source.

### Heavy-string exchange

The [heavy-string calculation](../work/heavy-string-ope.md) combines a planar fixed-charge vacuum structure constant with a sourced massive-scalar thermal model. Away from their resonance poles, the displayed exponential factors are

\[
C_{33K}\propto2^{-\Delta_K},\qquad
b_{\Delta_K}^{\rm model}\propto(\pi/\sqrt2)^{\Delta_K},
\qquad r_b^{\Delta_K}=2^{-\Delta_K/2}.
\]

Their product is $(\pi/4)^{\Delta_K}$, with $\Delta_K\sim2N^{1/8}$. Thus these known factors favor suppression, rather than growth, for an isolated nonresonant first massive-string exchange. A uniform version of this envelope would overcome a single-string Hagedorn density of order $\exp[O(\Delta/N^{1/8})]$; the note proves that conditional sum estimate.

Neither the massive-scalar thermal model nor the fixed-level vacuum formula is uniform over string level, spin, resonances, and rank. The thermal saddle itself enters a string-scale region. These qualifications prevent transferring the favorable exponent to the exact SYM coefficient or discarding the whole heavy spectrum. In particular, no lower bound on the real sine denominators follows just from $\Delta_K\sim2N^{1/8}$.

The [string-residue calculation](../work/string-residue-bound.md) gives a stronger all-level vacuum input. Positive partial waves of the tree-level Virasoro–Shapiro residue satisfy

\[
\sum_\ell f_{n\ell}=1,\qquad
\sum_\ell f_{n\ell}\ell(\ell+2)=3nH_{n-1}.
\]

Degenerate species are already summed in these coupling weights, so no additional Hagedorn count belongs in that weighted norm. At quadratic curvature order, the massive scalar thermal source is proportional to its two-graviton coupling; its aggregate contribution can consequently be bounded by vacuum residue norms.

The remaining source problem is concrete. A term $\alpha_2\Phi(W^2)^2$, invisible to the four-massless-string residue, changes the modeled one-point function by a leading ratio $a_{2,n}n^2/8$ if $\alpha_2/\alpha_1=a_{2,n}\alpha'^2$. It is not suppressed by large coupling at fixed string level. A proved sufficient bound on the full restricted source family is
$\|\boldsymbol\alpha_{p,n}\|\leq A_nB^{p-1}\alpha'^{2p-2}\|\boldsymbol\alpha_{1,n}\|$.
If $A_n$ is polynomial, the source sum costs only $\exp[O(\sqrt n)]$ and preserves the favorable $\exp[-2\log(4/\pi)\lambda^{1/4}\sqrt n]$ envelope. The actual higher source norm, spinning responses, resonant transfer, and finite-rank remainder are unproved. The monodromy factor cancels the vacuum sine pole, but the thermal multistress pole still requires complete packet mixing.

The [first-massive five-point calculation](../work/first-massive-source.md) determines new amplitude data beyond that four-point residue. On a symmetric complex on-shell slice, both eigenvalues of the complete sphere kernel have exact Gamma-function expressions, with
$\det G_5=(t^8/25)\gamma(t)^5/\gamma(5t)$,
where $\gamma(x)=\Gamma(x)/\Gamma(1-x)$. The calculation includes nonzero polarized amplitudes with four external gravitons and a first-massive state, including its normalized $44\otimes44$ scalar projection. Reproducible symbolic scripts check the source algebra and sixteen Ward replacements. The chosen slice contains a hard invariant even as $t\to0$; its Taylor coefficients cannot be identified directly with a low-curvature thermal coefficient.

An attempted [all-multiplicity extension](../work/string-multiplicity-kernel.md) gives a closed Selberg product and a uniform bound in the formal symmetric ordering channel. Its momentum Gram matrix, however, has rank $n+2$ for $n$ integrated punctures. Ten-dimensional momenta realize this positive slice only for $n\leq8$. The formal large-$n$ bound therefore does not establish the required physical source estimate; the five-point calculation remains within its valid kinematic range.

The same note determines the field-redefinition-invariant radial datum. For $w=(z/z_0)^4$, $h=\Delta/4$, and $H=h(h-1)$, the normalizable response to $J=j_2w^2+j_3w^3+j_4w^4$, relative to the $w^2$ response, is

\[
\mathscr I_h[J]
=j_2+\frac{2-H}{4}j_3+
\frac{(2-H)(6-H)}{36}j_4.
\]

It annihilates shifts by the massive radial equation of motion away from resonance. Consequently the matching target is this complete source response, including derivative terms, rather than one basis-dependent coefficient $\alpha_2$.

The subsequent [Konishi component calculation](../work/konishi-graviton-source.md) supplies the complete flat NS–NS primary combination. Both $44\otimes44$ and $84\otimes84$ components are included, with the AdS/S$^5$ right-moving reflection and their relative normalization fixed by the worldsheet cubic amplitude. Four graviton momenta and polarizations now fit in the AdS$_5$ tangent space. The exact five-point answer is a rational combination of the two Gamma kernels; its independent cubic anchor is $g_c^3/16$, and a second-massive-level pole has a nonzero explicitly determined residue. Four Ward checks passed. A flat amplitude with one massive RR state and only NS–NS external states vanishes, but a five-form background insertion removes that parity obstruction.

The [constant-five-form calculation](../work/konishi-flux-mixing.md) now evaluates such a contribution. Exact forward and reverse Clifford projections establish an invariant block $8\zeta\sigma_x\oplus0$, including the absence of leakage into other first-level polarization states. A separate [normalization calculation](../work/konishi-flux-normalization.md) gives the unordered mass-squared shifts $0,\pm2m|f|$; the analytic-to-Lorentzian source phase is kept explicit. The resulting massive-exchange contraction in the Konishi/five-form/two-graviton channel is nonzero. It is a reducible mixing contribution, not an isolated contact vertex.

The [all-level extension](../work/constant-flux-level-bound.md) uses the zero-momentum RR vertex as a bilinear of spacetime supercharge currents. On a fixed massive level, only their zero modes contribute. The resulting Clifford operator obeys

\[
\|P_n\delta M^2[F_5]P_n\|=2m_n|f|,
\qquad |\delta\Delta_n|\leq4\quad(f=4/L),
\]

independently of oscillator multiplicity. The second estimate concerns intrinsic first-order mass splitting in the short-string matching. This is the projected derivative at zero flux; it does not control higher curvature, finite-flux, off-level, or loop terms. Order-one dimension shifts explain why a small relative mass-squared correction need not give a small relative thermal response, especially near resonance. Away from resonance, fixed dimension shifts leave the favorable heavy exponential envelope intact. The complete background source, irreducible contact, and continued remainder remain undetermined.

At second order, the [exact null-flux calculation](../work/plane-wave-second-order.md) gives the complete oscillator norm $4n^2\mu^2$ at flat rest momentum and remainder at most $2\alpha'n^3\mu^4$. Relative control is uniform for $n\ll\sqrt\lambda$. The corresponding dimension correction can nevertheless grow as $n^{3/2}/\lambda^{1/4}$. Fermionic virtual-state and bosonic background vacuum terms cancel mode by mode; the absolute reduced-resolvent estimate diverges. A [mixed-flux calculation](../work/cross-flux-backreaction.md) separately identifies the cross curvature and computes its first-level bosonic Hamiltonian contact, with norm $f^2/2$. Summing two plane-wave answers omits this cross term. Its fermionic completion and finite RR contact remain necessary for the complete second-order Freund–Rubin operator, let alone a thermal endpoint bound.

The [weighted null-flux analysis](../work/weighted-flux-response.md) removes a level cutoff for real-parameter bounds on this completed benchmark. With $u=\sqrt{\alpha'}\mu$ and weight $e^{-s\sqrt n}$ on both sides, the operator norm is $O_s(u^2)$ and every finite Taylor remainder is uniform in level. An optimal truncation has upper scale $|u|^{-1/2}e^{-\sqrt2s/|u|}$. Nevertheless, the genuine mode-one branch points $u=\pm i/\sqrt{2n}$ accumulate at zero, excluding any common holomorphic disk. This concerns the flux parameter, not the boundary time, and does not identify the actual thermal source vector with the chosen mass weight.

A [mixed RR four-point component](../work/mixed-rr-four-point.md) supplies additional direct data: the reflected $44\otimes44$ scalar gives a worldsheet kernel $4m^2/|z|^2$, with two massive-channel logarithms and no RR-collision logarithm in that component. The [completed leading Konishi calculation](../work/mixed-nsns-scalar-block.md) now includes the three-form, interference, and external-RR components. Its combined reduced kernel is a positive Gram form, with angular average

\[
\overline{\mathcal K_K}(r)
=m^2\left[\frac{953}{144}(r^{-4}+1)+32r^{-2}\right].
\]

The round-subtracted finite part is zero and its local-scale dependence is explicit. The [quadratic combination](../work/konishi-quadratic-combination.md) adds the [explicit background insertion](../work/konishi-background-insertion.md) and [canonical projected-state shift](../work/projected-state-shift.md). Extending the raw operator beyond rest exposes an omitted RR boost-current contraction. The [intrinsic correction](../work/rr-intrinsic-boost.md) adds $154k/81$, changing the RR entry to $-170k/81$ while preserving the two NSNS entries $-4k$. Thus the bright intrinsic mixed subtotal is $5k-247k/81+0=158k/81$, superseding the earlier value $k$, with $k=f^2/16$. The massive-channel subtraction-scale cancellation remains unchanged. These are raw-operator subtotals; the covariant Konishi mass still requires the common field and action dictionary. The [fermionic curvature calculation](../work/fermionic-curvature-contact.md) separately derives an ordered superparticle contact and positive radial resolvent whose ordering cannot be imported unchanged into the massive string. No coefficient was fitted to the known mass expansion.

The [covariant-background continuation](../work/konishi-covariant-background.md) retains the complete raw center-of-mass and spin differential operator. The canonical RR scalar-Gram conversion vanishes for the mixed background at rest but contributes $-8\mu^2$ for each self-null background. An explicit rotationless-boost section makes the mixed local spatial-frame terms vanish on the $44$ and $84$ scalar states. The resumed [RR directional calculation](../work/rr-directional-frame.md) gives an anisotropic canonical boost Hessian: $20/81$ in the four AdS spatial directions and $97/81$ in the five sphere directions. Its local mixed directional correction is $-44k/135$, with $k=f^2/16$. The Clifford computation is reproducible in [rr-boost-jet.py](../work/rr-boost-jet.py). A corrected intermediate NSNS ket-sign convention leaves its earlier zero unchanged.

The [normal-extension lemma](../work/mixed-shell-normal.md) also proves that every smooth polarization extension agreeing on the massive shell gives the same mixed local rest image. Thus normal extension is no longer a gap for this specific coefficient. Away from rest the raw operator does not descend to the flat mass shell. Its global identification with the covariant scalar kinetic operator, including self-null pieces, is still required. These frame corrections do not determine a physical mass.

The [self-null RR calculation](../work/rr-self-null-frame.md) now supplies the canonical contribution $62\mu^2/9$ in each null background, including the fixed-energy normal Hessian and scalar Gram term. The [equation-frame reduction](../work/rr-equation-frame.md) gives the all-momentum scalar derivative operator $A\partial^2-2(Ap)\partial/q+Z$, with $q=-p^2$. The explicit similarity $F=mq^{-1/2}\varphi$ matches its two derivative orders to the minimal scalar TT operator and shifts the self-null multiplication term by $-4\mu^2$. Its transformed action pairing is $m^2/q$, and its off-shell cubic dictionary changes consistently. The multiplication function and off-packet image must still be identified with a local covariant scalar action; this derivative match does not turn a frame subtotal into a physical mass.

The [non-rest AdS slice](../work/rr-ads-momentum-slice.md) now gives the exact scalar multiplication of the recorded raw RR metric operator when sphere momentum vanishes. Mixed and self-null velocity terms cancel in the full intrinsic part, leaving $-170k/81$. In the equation frame the full raw background nevertheless has

\[
\frac{Z}{k}=\frac{1316-1705u-350u^2}{2835},
\qquad u=\frac{|\mathbf p_A|^2}{-p^2}.
\]

This momentum dependence belongs to the split-coordinate representative. The subsequent [product-invariant TT gauge](../work/rr-product-gauge.md) constructs an explicit harmonic, divergence-free cubic diffeomorphism of the same curvature. It removes the preferred sphere direction and makes the raw scalar compression constant on $p_S=0$. The [finite RR kernel](../work/rr-frame-kernel.md) retains the general-momentum pairing and projection; no compensating contact has been presumed to restore the earlier intrinsic number.

The original [off-packet calculation](../work/rr-offpacket.md) retained the zero-current-mode, frame and tidal terms. A subsequently identified same-chirality oscillator/current term corrects its completeness claim. Including that term, the displayed equation-frame RR image in the chosen inverse-picture representative is now:

\[
Y_{\rm displayed}=k\left[\frac{1496}{567}|R\rangle+
\frac{2951\sqrt{70}}{2835}|W\rangle\right],
\qquad \langle R,W\rangle=0,\quad\|W\|=1.
\]

The frame and intrinsic off-packet terms reinforce with ratio $11/350$. The [enlarged flux calculation](../work/rr-enlarged-flux.md) now evaluates the complete fifteen-dimensional invariant scalar block. Its spectrum is $\zeta_B\{+8,-8,+4^{[3]},-4^{[3]},0^{[7]}\}$, and $W$ closes with a normalized NSNS state $C$ through $V_0W=4\zeta_BC$, $V_0C=4\zeta_BW$. The original bright eigenvalues are simple. Their first-order gap is $mf$ in mass-squared units, so the [reduced resolvent](../work/rr-coupled-resolvent.md) absorbs the metric leakage into an explicit $O(f/m)$ state correction. This leakage alone affects an eigenvalue only at the next, cubic flux order; cancellation is not required at quadratic order.

The [product-gauge metric calculation](../work/product-scalar-metric.md) also supplies all nine NSNS source multipliers, including $\langle C|U_h|B\rangle=2599k/(36\sqrt{70})$, and the fifteen-dimensional response to that retained source; the additional connection-mode source below must now be included. The [full off-diagonal RR kernel](../work/rr-offdiagonal-four-point.md) is identically zero, as is the corresponding normal cubic-derivative entry. In contrast, the new [full-flux diagonal RR component](../work/rr-full-diagonal-four-point.md) has round finite part $-16\pi m^2$ and a background-collision logarithmic residue $32m^2$ in its specified reduced convention. The mixed-only zero cannot replace this result. The [full NSNS matrix](../work/full-nsns-four-point.md) and [common quadratic subtraction](../work/full-quadratic-subtraction.md) now complete the four-point component in the canonical $(B,D,R)$ packet:

\[
D_4=\frac{k}{8}\begin{pmatrix}21&-\sqrt{231}&0\\-\sqrt{231}&11&0\\0&0&16\end{pmatrix}.
\]

Its bright expectation is $37k/16$. The massive-channel and background-collision logarithms cancel exactly against the state and metric stub terms as a matrix. The [normalization note](../work/ccy-modified-amplitude-normalization.md) fixes the single outer factor one half from the source's displayed equations, and [nonlinear puncture jets](../work/nonlinear-puncture-counterterm.md) add no finite term for these kernels. The [radial eigenframe](../work/bright-radial-frame.md) contributes the separately calculated $-33k/256$ normal term and $-25k/14$ scalar similarity. The [TT-to-product pullback](../work/product-scalar-pullback.md) closes the sphere-singlet coordinate transfer without an arbitrary mass constant. The [physical supercharge congruence](../work/flux-polar-frame.md) now closes the on-shell sphere eigenframe: its polar factor is constant, so the extreme internal state has no additional sphere-boost rotation. The radial-family subtotal is still not a physical mass. The remaining test is full second-order BRST reconstruction, including the ghost and superconformal-descendant metric outputs and the compatible RR picture image, into the shifted scalar vertex in the same off-shell convention.

The [new connection-mode calculation](../work/same-chirality-connection.md) identifies the omitted level-preserving operator $\alpha_1J_{-1}-\alpha_{-1}J_1$ on one chirality. Its [Ramond image](../work/rr-connection-mode.md) adds $k[(16/9)R+(\sqrt{70}/45)W]$ to the stated matter projection, changing the canonical RR diagonal to $3602k/567$. The old full-image and scalar-subtotal claims are therefore superseded, not merely awaiting a reinterpretation. The revised displayed radial-family number is $277999k/20736$, still not a physical mass. The isolated Ramond source has a nonzero $G_0$ defect, so its coefficient is not yet shown independent of the full picture representative.

The [NS connection source](../work/ns-connection-descendant.md) has zero physical transverse projection but a rank-21 descendant image. Its [explicit matter-null completion](../work/ns-connection-null-completion.md) fixes the needed longitudinal and trace companions and passes the positive-supercurrent and zero-norm tests. The full inhomogeneous SFT equation has not yet been shown to supply those companions with the required coefficients. This gives a concrete next BRST reconstruction target while preserving the independently computed first-order flux, four-point, polar-frame and coordinate contributions.

The [full NS ghost seeds](../work/ns-brst-ghost-seed.md) and [corrected type-II seed](../work/ns-typeii-brst-seed.md) now retain the required $-c_1\beta_{-1/2}^2\gamma_{-1/2}$ term and their off-shell remainders. The [actual metric Ward tests](../work/ns-mixed-ward-contact.md) cancel all twenty mixed matter residues and the relative-trace residue against definite ghost contacts. This closes those twenty-one cubic constraint tests, not every second-order field equation. In RR, [picture relocation](../work/rr-picture-relocation.md) gives the fixed Jordan component $\partial_\ell(Q_Bu)|_0=c_0u+\tfrac12c_1\gamma_0B$, while the leading TT relocation matrix element vanishes by ghost selection. The [restricted preimage lift](../work/rr-preimage-gauge-lift.md) specifies the admissible gauge change.

The [analytic RR Ward calculation](../work/rr-analytic-preimage-ward.md) now closes this restricted test before the metric momentum derivatives act. The full off-shell image is $Q_B(2\beta_0b_\chi)=\delta b+2\ell c_0\beta_0b_\chi$. Its picture components $X_0\delta b=\ell a_\chi/2$ and $X_0(c_0\beta_0b_\chi)=-a_\chi/4$ cancel identically. The latter coefficient is computed from both actual PCO ghost terms. Thus a zero on-shell matter shift cannot justify dropping its off-shell contact. The [intrinsic matter diagnostic](../work/rr-intrinsic-preimage-defect.md) remains nonzero, $k[-2228R/567+5\sqrt{70}W/567]$, precisely as a partial allocation rather than a completed Ward amplitude.

The [closed Jordan image](../work/rr-closed-jordan-image.md) retains both chiral $\gamma_0$ companions and their polarization derivatives. The [source reconstruction criterion](../work/rr-preimage-source-block.md) identifies the remaining second-order equation for the actual shifted field; source closure alone does not determine its mass coefficient. In the actual NS three-form flux residue, a [nonzero $\partial\phi$ companion](../work/flux-threeform-ghost.md) cancels the matter $L_1$ defect and survives the reflected scalar contraction. Neither the restricted RR Ward cancellation nor that NS residue completes the quadratic background source or fixes a physical mass.

The new [actual cubic source](../work/rr-cubic-preimage-source.md) fixes all five $bc$ blocks in the CCY section: its mixed translation blocks are nonzero and both ground-level blocks vanish. Its nonprimary ghost test is $5/8$. The [complete picture conversion](../work/flux-threeform-picture.md) retains $+\eta e^{\phi/2}S/4$ and the off-shell correction to its explicit gauge transformation. A new [ordered four-R ghost kernel](../work/rr-phi-ghost-four-point.md) has raw round finite part $64\pi/\sqrt2$ in its specified unphysical-test normalization. The [descendant bra](../work/rr-superghost-descendant-bra.md) and [section-dependence calculation](../work/rr-ghost-section-dependence.md) prove that an interior coordinate-section deformation changes this finite ghost coefficient while preserving the old physical kernels and collision data. The corresponding field redefinition must accompany the source. The lower cubic picture blocks, compatible modified quadratic source and shifted-field solve remain unfinished; the raw finite part is not a mass.



The [complete radial-source kernel](../work/radial-source-kernel.md) now sums the invariant response exactly:

\[
\mathscr I_h\!\left[\frac{w^2}{1-xw}\right]
=\frac{1-P_{h-1}(1-2x)}{h(h-1)x}.
\]

For $J=w^2j(w)$ analytic on $|w|\leq R>2$, with $A_R=\sup_{|w|=R}|j(w)|$, a Cauchy contour and the Legendre integral give

\[
|\mathscr I_h[J]|
\leq\frac{A_RR}{h(h-1)}
\left[1+e^{2(h-1)\operatorname{arsinh}R^{-1/2}}\right].
\]

At $R\asymp\lambda^{1/2}$ and retained mass $h\asymp\lambda^{1/4}\sqrt n$, this costs $A_Rn^{-1}e^{O(\sqrt n)}$. It controls an entire source, includes a constant Hermitian mass-mixing block without inverse gaps, and has a stronger bounded-kernel version for a source represented by a finite measure on positive real $x<1/2$. Neither representation has been established for the actual string source.

A [Borel source example](../work/borel-radial-source.md) demonstrates why real exterior bounds are insufficient for that step. The positive source $j_\Lambda(w)=\int_0^\infty e^{-t}(1+tw/\Lambda^2)^{-1}dt$ stays below one for real $w\geq0$ and has a Borel-summable curvature expansion. Yet at fixed string level followed by large level, its normalized response grows as $16e^{n/4}/n^2$. Its joint saddle can overwhelm the retained heavy-string suppression only at $n\asymp\Lambda^2$, beyond the spin-uniform short-string regime. An explicit subcritical-window bound preserves suppression for $n=o(\Lambda^2)$. This is a fixed-background source example, not a string or SYM counterexample; it isolates the analytic information required for a uniform source estimate.

The [resonant-transfer theorem](../work/resonant-transfer.md) separately removes inverse internal gaps from a complete mixing estimate. If a finite Hermitian block has sectors $P,M,T$, spectral floor $D\geq d_*$, and no direct $P$–$T$ coupling, then

\[
\boxed{
\|Pe^{sD}T\|
\leq\frac{|s|^2}{2}e^{(\operatorname{Re}s)d_*}
\|PDM\|\,\|MDT\|,
\qquad\operatorname{Re}s\leq0.
}
\]

The exact Duhamel proof retains full propagation between the two couplings, including repeated mixing, and has no dimension-counting factor. Its branch-difference version applies to $s_b$ and $s_b-i\pi$. A double perturbative pole recombines into a second divided difference, tending to $z^d(\log z)^2/2$ at a triple collision. Direct couplings and a longer block chain have explicit extensions. Thus complete-block coupling norms and a spectral floor can replace a bound on distances to resonances; identifying and bounding those exact SYM data remains necessary.

### String reflection

The [string-reflection calculation](../work/string-reflection.md) finds that the exactly radial null Penrose limit of the classical black brane is flat. The nonradial tidal profile is instead

\[
A=\frac{P^2}{r^6}\operatorname{diag}(4,-2,-2),
\]

so taking zero momentum before approaching the singularity loses a singular effect. Retaining the transition region gives a concrete transverse oscillator equation

\[
\frac{d^2X_n^a}{ds^2}
+\left[\frac{n^2}{\eta^2}-\frac{a_a}{y(s)^6}\right]X_n^a=0,
\qquad y_s^2=1+y^{-4},
\qquad (a_1,a_2,a_3)=(4,-2,-2).
\]

For the correlated local-wave momentum $k=\kappa\omega^{1/3}$, $\eta=\kappa^{-1/2}\lambda^{-1/2}\omega^{4/3}$. This reproduces the candidate $\lambda^{3/8}$ onset from a mode equation. Its inner solutions have Bessel indices $5/6,1/6,1/6$.

The [contour calculation](../work/bounce-contour.md) now follows the specified boundary arc into the classical radial problem. It selects passage below the physical horizon and a continuously tracked scalar argument rotating by $3\pi/2$, reproducing the classical reflection coefficient $R=-2$. Continuing a nonzero-radius detour from zero momentum gives a candidate outer affine lift, outside the emerging fourth-quadrant turning point.

On that outer lift, the quadratic oscillator has a different connection. Its two asymptotic ends belong to the same decaying sector of $e^{-ihy}$. A Volterra estimate proves that the normalized decaying Jost state has connection coefficients $A(h)=1$, $B(h)=0$ for every fixed $h>0$. Thus this candidate nonzero-mode oscillator mechanism supplies no damping; a numerical connection calculation on the same contour is unnecessary.

The actual Hartle-Hawking string state and dimension-three vertex have not been identified with that Jost problem, and zero modes, additional saddles, and a full determinant remain outside the calculation. Moreover, ambient curvature is already string-scale at onset, so no uniform error estimate justifies the quadratic Penrose truncation. The result rules out an inference of damping from this particular connection, not the polynomial proposition.

The [full core scaling](../work/string-scale-core.md) keeps the transverse geometry in string units. With $\epsilon=\alpha'/L^2=N^{-1/4}$ and

\[
r=\epsilon^{1/4}y,\quad t=\epsilon^{3/4}T,\quad
\mathbf x=\epsilon^{1/4}\mathbf X,
\]

the classical local limit is

\[
d\hat s^2=-y^2dy^2+y^{-2}dT^2+y^2d\mathbf X^2+d\mathbf Y^2.
\]

It is a curved Kasner geometry, with $\hat R_{abcd}\hat R^{abcd}=72/y^8$. The known type-II $R^4$ term survives the scaling and produces the asymptotic dilaton tail $\varphi=-15\zeta(3)y^{-12}/64+\cdots$. Thus the uncorrected constant-dilaton geometry is not a justified full string background at $y=O(1)$.

A formal toroidal T/S-duality chain and eleven-dimensional lift maps the classical exponents to locally flat Milne space. It does not solve the core: the required circles are not global circles of the actual geometry, auxiliary radii fix the quotient parameter, corrected duality maps are missing, and even the probe's momentum maps to KK-monopole charge rather than a free graviton. The nonzero IIB correction cannot be discarded by appealing to a flat covering metric.

If a correctly matched reflected response had a uniformly integrable full-core limit, the local frequency/momentum rescaling would give the candidate prefactor $\epsilon^{-3}=N^{3/4}\asymp c_N^{3/8}$. Uniform integrability, outer matching, and the complementary remainder are still unproved.

The [two-scale smoothing example](../work/two-scale-smoothing.md) identifies a further joint-limit issue. The entire family

\[
I_g(w)=\int_0^\infty E^3e^{-gE^2/2-iwE}\,dE
\]

has center value $2/g^2$ and width $\sqrt g$, yet for $\delta\gg\sqrt g$,

\[
I_g(i\delta)\sim\sqrt{2\pi}\,\delta^3g^{-7/2}
e^{\delta^2/(2g)}.
\]

Thus $g=N^{-2}$ and a displacement $\delta=N^{-\alpha}$, $0<\alpha<1$, give superpolynomial growth in this direction, while the opposite direction is bounded by $6/\delta^4$. This is not an SYM construction or a determination of its displacement. It proves that polynomial widths and a polynomial center amplitude do not suffice at the original fixed point. An actual sector, shift, and remainder estimate must accompany them. Recent self-force work for real bulk-cone rays does not fill this gap; its stated controlled analysis excludes the high-curvature higher-dimensional bounce.

### Thermal fluctuation

The [thermal-fluctuation analysis](../work/thermal-fluctuation.md) tests an independent smoothing mechanism. Under ordinary extensive plasma thermodynamics, a global microcanonical-temperature fluctuation in the canonical ensemble has fractional width $C_V^{-1/2}\sim[c_N(R/\beta)^3]^{-1/2}$. It disappears in the prescribed sphere-to-flat limit at each fixed rank. Even a prescribed Gaussian finite-part average of a quartic pole scales as $C_V^2$, leaving a coefficient that diverges as $(R/\beta)^6$. Global canonical averaging therefore cannot provide a standalone volume-uniform regulator in this formulation.

Local fluctuations survive the flat limit, but their continued influence functional contains a bilinear noise contraction $J\mathcal N J$, not the positive form $J^*\mathcal N J$. Its real part has no fixed sign. In the simple temperature-rescaling model the bounce shift produces a pure phase, rather than Gaussian damping, for real frequency. This does not exclude a controlled oscillatory estimate. It identifies the missing response kernel, continuation prescription, and all-cumulant remainder that would be needed to obtain one.

The [localized backreaction study](../work/local-backreaction.md) checks the more recent self-force mechanism directly. Its flat approximation has vanishing parallel-null self-contraction. Classical fixed-sphere-profile and ten-dimensional local-loop power counts become strong after the candidate string scale; neither supplies an earlier controlled regulator. Recent real bulk-cone self-force formulas explicitly exclude the high-curvature higher-dimensional bounce, while two-dimensional canonical formulas require their own rotated frequency cycle. No actual complex AdS$_5$ response kernel or damping sign has been obtained.

### D3 configuration

The [D3 analysis](../work/d3-escape.md) tests a possible nonperturbative enhancement mechanism. The leading neutral probe potential rises from the horizon to an escape density $\pi^2NT^4/4$. Homogeneous escape therefore costs an action of order $NV_3T^3$; replacing it by a bare $e^{-aN}$ factor would omit the volume suppression relevant to the required flat limit.

For a source-free real radial graph localized in the three boundary directions, the same DBI-plus-Wess–Zumino action has a strictly positive spatial-dilation derivative whenever that variation is admissible at the horizon cap. Thus this restricted ansatz has no nontrivial localized finite-action stationary bubble. It does not exclude complex embeddings with insertions, internal motion, flux, topology change, or backreaction. Charge selection and the sub-string size of a charge-three giant further limit a direct macroscopic-brane interpretation of the probe. No actual superpolynomial brane contribution has been identified.

### Full phase space

The [phase-space analysis](../work/phase-space-bound.md) tests the stronger inputs of locality and conformal covariance. An exact family of local four-dimensional free CFTs has a full radial partition function exponential in central charge while a normalized dimension-three probe in one factor remains unchanged. This shows that an unrestricted trace or nuclearity estimate can remain much too costly even in genuine local CFTs. Conditional conformal energy bounds fix an energy exponent but leave its rank-dependent constant unspecified, and polynomial energy damping cannot control inverse Euclidean evolution.

Vacuum dispersion bounds may reduce the vacuum norm to low-dimensional vacuum data. They still leave the thermal functional unbounded. This route therefore sharpens the distinction between a manageable vacuum factor and the missing cancellation-sensitive thermal estimate; it supplies no target bound.

### Protected conformal family

The [protected-family calculation](../work/protected-sector-energy.md) supplies a new exact interacting estimate. Let $\Lambda_N$ project onto all ordinary conformal descendants of all half-BPS scalar primaries, including arbitrary charge, multitraces, and R polarization. Their Gram matrices and matrix elements of $O_N$ are determined by protected two- and three-point functions and conformal differentiation. This entire compressed operator is therefore isometric to its free-theory counterpart. On the unit cylinder, with $Q=1+H$,

\[
\boxed{
\|\Lambda_NP(E)O_NP(E)\Lambda_N\|
\leq\frac8{\sqrt6}E^3,\qquad
\|Q^{-4}\Lambda_NO_N\Lambda_NQ^{-4}\|
\leq\frac{552}{35\sqrt6}.
}
\]

The constants are independent of finite rank and coupling, so they apply along the selected sequence. The one-polarization primary chiral ring has the sharper two-sided bound $1/(2\sqrt2)$ with damping $Q^{-1}$. This is not merely a vacuum estimate or a fixed-charge asymptotic. It still controls a compression: the blocks connecting $\Lambda_N$ to its complement and the block within the complement remain unknown. A compressed upper bound cannot upper-bound the full ordinary thermal norm.

The [form-factor route](../work/form-factor-energy-bound.md) specifies one possible estimate for those missing blocks: a sum of energy-weighted crossed-kernel norms over all particle multiplicities. It reproduces the free cubic constant. Bare perturbative kernels fail the criterion already for one soft gluon, with the squared coefficient growing as $g_{\rm YM}^2/\varepsilon$ at an infrared cutoff $\varepsilon$. This is not a divergence theorem for the exact gauge-invariant operator; it requires a cancellation-preserving, dressed construction. [Energy-detector positivity](../work/detector-energy-bound.md) gives a genuine all-state bound for smeared energy flow, but the cubic's R transformation prevents a nonzero linear transform of it from being positive. Neither shortcut supplies the missing interacting blocks.

Two direct supersymmetric comparison attempts now have explicit cutoff costs. The [vacuum-dressing calculation](../work/vacuum-energy-dressing.md) finds a positive Yukawa contribution of order $g_{\rm YM}^2N(N^2-1)V\Lambda^4$ to the interacting vacuum's expectation of the undressed positive free Hamiltonian at second order. Supersymmetry cancels the total vacuum energy through other terms; it does not cancel this separate positive coefficient. This obstructs a termwise perturbative coercivity transfer, with no claim of a nonperturbative lower bound after removing the cutoff.

The [supercharge-contact identity](../work/supercharge-contact.md) expresses a regulated gauge-invariant fermionic descendant's anticommutator as $\{\Xi_\Lambda,\Xi_\Lambda^\dagger\}=\delta_\Lambda\mathcal R_{4,\Lambda}$ with $\mathcal R_{4,\Lambda}\geq0$. Its normalized free expectation is $\Lambda^7/18$. A special-supercharge Ward identity can reduce the cubic norm to the energy-compressed descendant norm, but dropping the intermediate energy projections reintroduces this contact. A renormalized subtraction cannot preserve the same positive inequality. The direct interacting bound therefore still needs control that retains energy damping.

The [supercharge homotopy](../work/supercharge-homotopy.md) tests a direct extension from protected states. Even granting a positive supercharge gap and complete knowledge of its cohomological compression, the exact identity $T-\Pi T\Pi=\{q,hT+\Pi Th\}$ retains the unknown field in its primitive. Between long superconformal primaries, the normalized descendant matrix element is $\sqrt{h_B/h_A}\langle B|T|A\rangle$, so the attempted recursion returns the same three-point seed. The strict-planar SYM channel $K\to[K\mathcal C_3]$ realizes a nonzero equal-supercharge-energy block. This is an actual algebraic nonclosure, with its finite-rank and coupling limitations stated; an independent bound on long-primary coefficients is still needed.

### Thermal inversion

The [thermal-inversion analysis](../work/thermal-inversion.md) simplifies the four-dimensional kernel and checks whether spacetime locality provides the missing bound. Its angular continuation keeps $z\bar z=r^2$ real, while the requested local path has $z=\bar z=\gamma(s)$ and ends at $z\bar z=-i/2$. The compactified-theory positive-energy tube used for inversion also excludes that endpoint. An explicit free local correlator illustrates why removing the spatial regulator after complex continuation cannot preserve the raw positive-norm interpretation.

Low-spin arcs and the inverse-Mellin continuation carry further uncontrolled costs. Even finitely many affected spins encode infinitely many dimensions. The formula therefore does not presently turn the selected endpoint into a uniformly bounded functional of ordinary Gibbs spectral data. Its useful byproduct is the direct monodromy criterion above, which retains the missing radial branch difference explicitly.

The [spatial-detour calculation](../work/locality-detour.md) follows locality beyond that first tube. An explicit spacelike path reaches the regular opposite-ordering branch and obeys the midpoint bound $8H_N(1/2)$. Its squared-separation variable $q=\tau^2+\mathbf x^2$ differs by one winding from the prescribed path. Exchanged anomalous dimensions retain this distinction despite external dimension three. A weak-coupling Konishi calculation exhibits a nonzero half-turn jump in actual SYM, so locality and the integer external dimension do not kinematically identify the two branches. No claim of a maximal several-variable envelope is made.

### Commutator and midpoint

The [commutator analysis](../work/commutator-bound.md) derives the exact regulated inequality

\[
|\operatorname{Tr}\rho C(t)|^2
\leq\operatorname{Tr}\rho^{1-s}C(t)^\dagger\rho^sC(t),
\qquad C(t)=[O(t),O],\quad0\leq s\leq1.
\]

Its expansion at the selected complex time retains negative internal Euclidean intervals for every density split. Standard MSS contours control a different function on a smaller strip; asymmetric boundary contours do not identify it with this positive norm. A bounded two-level example saturates the exponential cost, so no spectrum-independent operator inequality closes the problem.

An actual free local cubic benchmark also exposes a regulator issue. Removing a spatial momentum cutoff first inside the physical strip gives a meromorphic continuum correlator whose continued commutator vanishes. Continuing the cutoff correlator first gives a term proportional to $\Lambda^3e^{3(b-ia)\Lambda}$ at $t=a+ib$, $b>0$. Thus an exponentially large regulated norm is not evidence for an exponentially large correctly continued target, and a uniform-continuation argument is necessary before importing regulated positivity bounds.

The [midpoint analysis](../work/midpoint-bound.md) isolates the other term in the criterion. Its positive thermal norm is straightforward at a regulator, but a direct real source for the cubic bottom component is unstable: along commuting scalar configurations the curvature energy is quadratic, the commutator quartic vanishes, and either sign of a nonzero source permits an unbounded negative cubic direction. A source-free-energy convexity argument therefore has no stable real neighborhood to use. A cubic supersymmetric superpotential is a different deformation.

There is a restricted polynomial result. In a positive bosonic regulator, conditioning on the gauge field and the other five scalars makes one real scalar exactly Gaussian with covariance bounded by its quadratic kinetic covariance. A fixed smeared cubic consequently has a coarse $O(N^3)$ moment bound under a uniform smeared-covariance assumption. The full fermionic weight destroys that conditional Gaussian structure, and the point-field covariance diverges in the ultraviolet. No estimate for the local renormalized SYM midpoint follows without controlling both transfers.

A different [regulated Hamiltonian argument](../work/regulated-midpoint.md) now includes fermions. For the specified finite-mode class with positive scalar confinement, nonnegative commutator quartic, and scalar-linear Yukawa interaction, a lower oscillator comparison and logarithmic partition estimates control fixed energy moments polynomially in rank. Weighted eigenfunction identities then control the cubic insertion. Compact gauge links and Gauss projection can be included under the stated assumptions, without Pfaffian positivity.

This is a genuine regulated extension, but not a continuum bound. Its constants depend on confinement, mode count, and point evaluation. An exact free-cubic calculation shows why subtracting the coincident norm does not repair it: full vacuum Wick-ordering leaves a value $27$ times smaller than the actual separated midpoint correlator, so using that finite part as the positive upper bound would be false. The next estimate must retain noncoincident kernels and control renormalization and the flat limit together.

The [separated-kernel analysis](../work/separated-midpoint.md) supplies such a noncoincident formulation, though not yet its interacting bound. With $O_f=\int f_\beta(t)O(t)\,dt$ and

\[
\widehat f_\beta(\omega)=\cosh(\beta\omega/2)^{-1/2},
\]

the exact KMS spectral identity is $G_\beta(\beta/2)=\langle O_f^2\rangle_\beta$. The real-time kernel is positive, normalized, and exponentially decaying. Separately, a two-sided field energy bound gives

\[
G_\beta(\beta/2)\leq
\|(1+H)^{-s}O(1+H)^{-s}\|^2
\langle(1+H)^{4s}\rangle_\beta,
\]

by Schatten Hölder, without a coincident subtraction or a partition-function ratio. For the normalized free cubic, an explicit proof gives $\|P(E)OP(E)\|\leq8E^3/\sqrt6$, independently of rank and an elementary ultraviolet cutoff. The interacting all-state constant and a local, rather than extensive, energy estimate are still missing.

The thermodynamic step has also advanced. The [local-pressure argument](../work/local-moment-bound.md) proves a quantum second-moment bound uniform in volume at fixed positive mass. A [harmonic quantum theorem](../work/harmonic-quantum-moment.md) obtains uniform sixth moments even with arbitrary bounded noncommuting internal forces, using Gaussian source shifting and full-trace Schatten Hölder. It does not handle the commutator quartic or dynamical gauge transport.

An alternative [spatial reflection-positivity theorem](../work/reflection-local-moment.md) does permit those terms. Assuming a chessboard inequality for the same full or physical Gibbs state, matrix heat-kernel domination bounds a global quadratic exponential moment by $e^{vA_N}$, with $A_N$ polynomial in rank. Chessboard dissemination removes the spatial volume $v$ from the local exponential moment. Integrating its tail gives

\[
\langle|q_x|^6\rangle_\beta
\leq t^{-3}(A_N^3+3A_N^2+6A_N+6),
\]

uniformly in volume at fixed mass and cutoff. An exact stable two-site example shows that spatial chessboard positivity cannot be inferred from Hamiltonian positivity and site symmetry alone.

The latest [canonical regulator construction](../work/sym-reflection.md) supplies that additional property for a concrete massive gauge–Yukawa model with the classical SYM field content. Six adjoint scalars and sixteen real adjoint fermions are coupled to compact links, with a continuous-time Wilson term and antiperiodic fermions in each spatial direction. Its crossing fermion matrices are positive semidefinite, the onsite Yukawa terms are reflection invariant, and an exact half-link extension expresses the midpoint Gauss projector as an integral of reflected squares. The physical Gibbs trace consequently obeys the scalar chessboard inequality. Thus the local sixth-moment theorem now applies to this explicit candidate, including its quartic, noncommuting fermions, gauge kinetics, and Gauss projection.

This is not yet a theorem for the specified continuum SYM state. The Wilson term breaks internal symmetry and supersymmetry; a tuned continuum trajectory preserving the required stability and crossing properties has not been constructed. Neither the mass removal nor the identification of spatial-torus local limits with the prescribed sphere limit has been established. The [infrared source calculation](../work/infrared-source.md) explains why ordinary scalar Gaussian domination does not immediately remove the mass dependence: a spatially constant adjoint source is not covariantly constant for fluctuating gauge links, and a bare colored linear field is not an operator on the physical Hilbert space. A linear Duhamel bound, even if obtained, would not directly supply a sixth moment.

The [counterterm analysis](../work/sym-counterterm.md) now makes the tuning problem finite and explicit. For generic $N\geq4$, this candidate permits eighteen onsite coefficients: two scalar masses, one triplet cubic, twelve quartics, one fermion mass, and two Yukawas. All preserve the onsite reflection argument; the crossing kinetic condition is $v\geq|r|$. Stability remains separate. A formal one-loop Cartan calculation at Wilson parameter $r=1$ finds unequal positive scalar mass corrections, requiring negative critical bare masses, together with a matching bare quartic positive on every nonzero commuting direction. At fixed rank and sufficiently weak coupling, this permits a stable quartic potential compatible with the reflection cone. It is not a nonperturbative tuning trajectory, a determination of the quantum phase, or an estimate valid at $\lambda_N=\sqrt N$.

The [projected descendant calculation](../work/projected-descendant.md) preserves the energy cutoffs in the supersymmetric operator route. A compact frequency filter makes its anticommutator a positive spectral matrix with bounded intermediate energies. An explicit free-field OPE gives the normalized Konishi coefficient $2/\sqrt{3(N^2-1)}$, so that matrix does not close on protected current data. A separate [CAR projection theorem](../work/projected-car.md) proves

\[
\|P_E\psi(0)P_F\|
\leq\sqrt{\frac{Z_\psi}{6\pi^2}}\,(E+F)^{3/2}
\]

for a fermion with finite c-number sharp-time CAR on the same positive-energy translation Hilbert space. A cylinder counterpart follows from angular-momentum transfer. Those hypotheses do not hold for the composite descendant; elementary adjoint fields instead leave the physical gauge-invariant Hilbert space. The [actual descendant Dirac equation](../work/descendant-dirac.md) has the exact trace cancellation $\operatorname{tr}([Z_1,\bar\lambda]Z_1^2)=0$. Its remaining superpotential source is a variation of $\operatorname{tr}Z_1^2[\bar Z_2,\bar Z_3]$, whose leading planar anomalous dimension is $\lambda/(2\pi^2)$. The full protected derivative cancels long components between its terms, while separate triangle estimates discard that cancellation. No all-state cubic bound follows from these reductions yet.

Keeping the [whole composite in light-front supersymmetry](../work/composite-zero-transfer.md) does not replace momentum transfer by positive total momentum. In actual finite-rank SYM, protected three-point data give a normalized holomorphic-cubic matrix element $\sqrt{3/(N^2-1)}\,\Omega_\mu$ between two cylinder states of equal energy three and R charges differing by three. The Hermitian probe has the additional factor $1/\sqrt2$. The corresponding Wightman convolution has a nonzero hard zero-$k^+$ channel. These examples exclude a charge- or cylinder-gap bound on the inverse transfer. The Ward numerator cancels at zero transfer, but its finite quotient still contains the unknown operator matrix element.

### Entropy and screening

The [entropy calculation](../work/entropy-midpoint-obstruction.md) uses neutral, gauge-invariant states of the free cubic theory to show that bounded second energy moments and arbitrarily small ordinary relative entropy do not control the exact filtered cubic norm. On the unit sphere, a radial state of occupation $K$ has energy $2K$ and a filtered squared norm bounded below by a positive constant times $K^3$. Mixing it into the free Gibbs state with weight $K^{-2}$ keeps the second energy moment bounded and sends relative entropy to zero, while the filtered norm diverges. These states are not the prescribed canonical sequence. The example identifies the stronger tail information that a state-comparison argument needs.

A [near-one Rényi criterion](../work/entropy-to-moment.md) supplies one precise alternative. For a faithful reference state $\sigma$, $A=O_f^\dagger O_f$, and $p=q/(q-1)$, Schatten Hölder and Araki–Lieb–Thirring give

\[
\operatorname{Tr}\rho A
\leq e^{\widetilde D_q(\rho\Vert\sigma)/p}
\left[\operatorname{Tr}\sigma A^p\right]^{1/p}.
\]

If $q_N=1+c_N^{-\kappa}$, the Rényi divergence is $O(c_N^\kappa)$, and the reference moment is $O(c_N^a p_N^b)$, this proves a midpoint bound $O(c_N^{a+\kappa b})$. Both hypotheses must hold uniformly through the required limits. They are not consequences of ordinary entropy or protected two-point normalization. An exact confining anharmonic oscillator has finite ordinary entropy but infinite Rényi divergence of every order greater than one against a harmonic Gibbs reference. A free reference therefore requires a separate dynamical comparison.

The [energy-to-moment theorem](../work/conformal-moment-localization.md) now reduces the reference-moment and infinite-time-support tasks to explicit local hypotheses. If the full Minkowski energy compression obeys $\|P(E)O_NP(E)\|\leq K_NE^3$, the exact analytic filter satisfies
$\langle|O_f|^{2p}\rangle_{\rm vac}^{1/p}\leq CK_N^2p^6$.
For compact Gevrey pieces of order $s>1$, the power is $p^{6s}$. An exponentially summable partition of the exact filter into time translates of one fixed compact interval then gives

\[
K_N=O(c_N^a),\quad
\widetilde D_{1+c_N^{-\kappa}}(\rho_{N,B}\Vert\omega_{N,B})
=O(c_N^\kappa)
\quad\Longrightarrow\quad
G_N(\beta/2)=O(c_N^{2a+6s\kappa})
\]

at fixed $\beta$, under the stated field-domain and local-state hypotheses. The proof uses thermal GNS norm summation and introduces no separate unknown thermal tail or total-volume factor. The two displayed SYM estimates remain unproved. A [free quantum benchmark](../work/free-filter-moment.md) also shows why commuting Gaussian hypercontractivity cannot simply be imported: for one real four-dimensional Wick cubic with this filter, the same moment grows at least as a constant times $p^4$, rather than obeying the commuting cubic's $p^3$ envelope.

The [twisted-polarization calculation](../work/twisted-positive-moment.md) tests a protection-based replacement for the reference moments. R invariance does give an exact positive thermal two-point embedding containing the desired filtered cubic as one component. However, the actual physical adjoint leaves the common-supercharge family. The physical reflection-positive kernel is $[(1+st)/(s+t)]^6$, while the protected twisted kernel is constant. Explicit two- and four-point Gram tests give zero twisted norm with strictly positive physical norm, excluding their proposed uniform upper comparison. Origin–infinity chiral-ring norms remain valid, and an infinite positive frame reconstructs the two-point kernel; neither supplies the physical high-moment estimate needed here.

The [ball modular calculation](../work/local-modular-renyi.md) adds an exact conformal estimate,

\[
\|\Delta_B^{-a}e^{-bH}\|\leq1,\qquad
b\geq R\tan(\pi a),\qquad0<a<\frac12.
\]

It follows from a positive-energy $SL(2,\mathbb R)$ semigroup factorization, with an exact conformal-character formula for its Schatten norms. It does not upper-bound the needed sandwiched Rényi divergence: that quantity contains a supremum over relative modular operators, and the controlled vacuum modular norm is only one term below that supremum. An actual free four-dimensional thermal state has infinite local divergence above a ball-size-dependent order despite finite modular energy. This does not rule out the required near-one interval at fixed $R/\beta$, but specifies an additional domain condition that a SYM proof must establish.

There is now an actual continuum upper bound for the same free four-dimensional pair, rather than only an obstruction. The [free local Rényi theorem](../work/free-local-renyi-upper.md) and its [Gaussian continuum proof](../work/quasifree-renyi-continuum.md) give, for $m$ independent real conformal scalars,

\[
\widetilde D_q^{B_R}(\omega_\beta^{\otimes m}\Vert\omega_0^{\otimes m})
\leq mK(z),\qquad
z=\frac{\beta}{2R},\quad
a=\frac{\arctan z}{2\pi},\quad
K(z)=8(1+a^{-1})\frac{\sqrt{1+z^2}}{z^3},
\]

whenever $1<q\leq[1-\min\{a,(2K(z))^{-1}\}]^{-1}$. The interval is independent of the number of species, and $K=O((R/\beta)^4)$. The proof controls the full sandwiched norm using a Gaussian displacement mixture, a one-particle modular heat-product trace, operator-concave covariance compression, and increasing-algebra convergence. It proves the desired $O(c)$ budget for this genuine continuum CFT family. Interacting SYM requires replacements for the positive Gaussian displacement representation and the quadratic coherent-state norm identity; the full conformal character alone supplies neither.

The [paired coupling-transport formula](../work/marginal-renyi-transport.md) gives a possible interacting extension without an artificial near-one loss. With the sandwiched escort state $\eta_{u,g}$,

\[
\widetilde D_q(\rho_g\Vert\sigma_g)
=\frac q{q-1}\int_1^q D(\eta_{u,g}\Vert\sigma_g)\frac{du}{u^2}.
\]

The measure has mass one. A uniform bound on the paired escort derivative therefore transfers with no $1/(q-1)$ penalty. Common local unitary dressing cancels exactly. The [Gibbs-response calculation](../work/marginal-gibbs-response.md) identifies the remaining thermal marginal-operator matrix elements and local modular scores, which are not fixed by vacuum two-point normalization. The [protected Janus calculation](../work/janus-coupling-transport.md) gives

\[
-\log\mathfrak F_J
=2c_N\log\cosh\!\left(\frac12\log\frac{\lambda_+}{\lambda_-}\right).
\]

This is $O(c_N\log N)$ from a fixed positive coupling to $\sqrt N$, but it supplies neither a common local channel nor the required ordinary thermal transport norm. The free cusp is at infinite conformal-manifold distance. The sharp vacuum coupling-change susceptibility also has a protected $c_N V_3/\epsilon^3$ divergence; canceling its state-independent part leaves unprotected thermal data. A regulator-uniform paired response estimate and a controlled positive-coupling anchor remain missing.

The [shrinking-ball theorem](../work/shrinking-ball-midpoint.md) gives a different quantitative option. For $R\leq\beta$, the exact filter partition obeys

\[
\beta^6G_N(\beta/2)
\leq C_sK_N^2(\beta/R)^6p^{6s}
\exp\!\left[\widetilde D_{p/(p-1)}(B_R)/p\right].
\]

The number of time intervals cancels their smaller filter mass, so there is no further covering factor. A polynomially small radius could absorb a suitably proved radius-dependent exponential comparison. The [split-collar analysis](../work/split-collar-renyi.md), however, proves that a normal state agreeing exactly with vacuum outside a bounded region and possessing any positive exponential energy moment must be vacuum. Strictly localized thermal preparations therefore cannot feed the proposed global heat-moment estimate. Reversing the heat factors restores that moment while changing the prepared local state. A [two-sided local heat-map inequality](../work/heat-map-renyi.md) precisely formulates a sufficient replacement and is equivalent to local Rényi control for energy-damped vectors. Standard nuclearity controls different maps, and a global conformal Gibbs character ratio still diverges in the prescribed flat limit. A local collar comparison must be established before taking such a trace.

A [full compact-conformal heat-map theorem](../work/compact-conformal-heat-map.md) proves that stronger range estimate for $m$ free four-dimensional scalar species, for every global vector rather than only one modular norm. The constant is bounded by $\chi_m(s)\exp[\gamma mK_s]$, with $K_s\sim80e^{-s/2}$. Taking $s=2\log(m+1)+s_c$ keeps it bounded uniformly in $m$ at a fixed admissible Rényi order. The proof also controls arbitrary compact-energy families and the approach to the vacuum projector. The compact generator differs from the physical translation generator, so this estimate alone does not establish the Minkowski map.

The [full free-scalar Minkowski theorem](../work/bosonic-ou-transfer.md) now supplies a separate proof for the physical translation generator. At each fixed $b/R>0$, a nonzero order interval independent of the number of scalar species obeys

\[
\|e^{-bH}Ae^{-bH}\|_\infty
\leq\|A\|_{q/(q-1),\omega}^{\rm obs},
\qquad A\in\mathcal A(B_R)_+.
\]

The constant is one, and the dual formulation covers every global input vector on the full noncommutative ball algebra. In particular, $b\geq R$ permits $1<q\leq8/7$. The proof combines the [sharp finite-mode curve](../work/qubit-boson-sharp-curve.md), including mixed frequencies and entangled inputs, with a [weighted-norm continuum passage](../work/continuum-bosonic-curve.md) and an explicit conformal one-particle factorization. The modular correction converting the symmetric norm to the required one-sided vector norm is retained. This new derivation relies in part on recent preprints and remains subject to independent mathematical review. It closes the free-field map problem, not its interacting SYM counterpart or the required local thermal preparation.

The preparation step now has a [fixed-collar interpolation theorem](../work/collar-gibbs-comparison.md), which transfers a heat-outside weighted bound to the localized Gibbs state at a reduced Rényi order. It retains the local partition and trace-norm cost, so it does not yet bound an expanding-region thermal limit. A stronger [exact-extension obstruction](../work/analytic-thermal-extension.md) shows that, under the stated vacuum clustering assumptions, no global normal state with a positive exponential-energy moment can agree exactly with a nonvacuum homogeneous thermal state on a nonempty ball.

For the free scalar, [analytic Gaussian preparations](../work/analytic-thermal-preparation.md) avoid exact matching: they converge in finite-order local Rényi divergence and have a finite global exponential-energy cost without a spectator-volume factor. At small cutoff parameter $\epsilon$, its logarithmic cost scales as $\Theta(m\epsilon^{-3/2})$. The [reference-transfer inequality](../work/thermal-reference-transfer.md), with $a=(t-1)/t$ and $d=(s-1)/s$, gives

\[
\widetilde D_{1/(1-ad)}(\rho\Vert\omega)
\leq\widetilde D_t(\tau\Vert\omega)
+a^{-1}\widetilde D_s(\rho\Vert\tau).
\]

It completes this finite-order preparation/comparison mechanism in the free theory and states the required interacting budget precisely. The weighted local comparison and heat-map constants for the actual interacting SYM pair are still unproved.

The [boundary Gibbs theorem](../work/boundary-gibbs-comparison.md) makes the exterior cancellation concrete in bounded finite-range interacting spin systems. Cutting the boundary interaction $V_\partial$ gives an operator-order comparison with budget

\[
\mathcal B_\beta
=\beta\|V_\partial\|
+2\int_0^{\beta/2}\|e^{sH_0}V_\partial e^{-sH_0}\|\,ds.
\]

The spectator partition function cancels before taking the thermal limit. High-temperature estimates and a one-dimensional all-temperature extension bound this budget under explicit regulator hypotheses; neither is ultraviolet-uniform for SYM. The [relative-partition formulation](../work/relative-partition-collar.md) and [weighted-response criterion](../work/weighted-collar-response.md) isolate the additional local estimate. A noncommuting three-spin example has trace distance and ordinary relative entropy tending to zero, and partition ratio tending to one, while every fixed above-one Rényi comparison diverges. Thus ordinary clustering cannot replace the weighted estimate. A [harmonic-chain benchmark](../work/harmonic-collar-comparison.md) does give cutoff-uniform control for one central oscillator at fixed physical collar width, but not for all modes in a fixed continuum region.

The [charged screening calculation](../work/charged-screening.md) gives a useful classical benchmark for localization: the scalar radial equation for the dimension-three $[0,3,0]$ KK probe obeys

\[
\frac92\leq\left(\frac{m_{\rm scr}}{\pi T}\right)^2\leq6.
\]

This follows from a positive comparison function and a constant variational trial function. It concerns the charged probe, rather than the often-tabulated singlet screening channels. A classical screening gap supplies neither a uniform finite-rank residue bound nor control of all Matsubara modes at a local midpoint. A thermal self-energy also cannot be substituted for a globally coercive microscopic scalar mass: even the controlled weak-coupling Coulomb-branch thermal potential saturates at large scalar separation. Screening supports a thermal localization scale but does not yet supply the needed localization estimate.

The [full-region harmonic collar calculation](../work/continuum-region-collar.md) advances beyond a single oscillator. At fixed positive mass and collar width, it proves cutoff-uniform relative covariance trace bounds, exponential singular-value tails, and a uniform positive lower bound. These establish continuum Rényi comparison on each complete commuting field or momentum algebra and remove the mode-count cost from the normalized quantum Gaussian determinant. They are the covariance inputs to the full quantum theorem below, which controls the signed perturbation against nearly pure local modular modes. The earlier 65-mode calculation is diagnostic; neither a common pure covariance nor compressed global Dirichlet heat supplies the proof.

The [local purity-range obstruction](../work/local-purity-boundary-range.md) excludes the square-root range for the actual nonzero hyperbolic boundary profiles, including thermal mixing. The resumed [fractional-range theorem](../work/fractional-purity-range.md) proves a smaller positive range analytically. For the massive one-dimensional geometry $(-R,R)\Subset(-L,L)$, put

\[
\theta_*=
\frac{\log\csc(\pi R/(2L))}
{\log\csc(\pi R/(2L))+\beta\pi/(4L)}>0.
\]

Every $0<\theta<\theta_*$ gives the exact signed relative-covariance factorization $\mathcal R=G^{\theta/2}S_\theta G^{\theta/2}$ with $S_\theta$ trace class. Finite Dirichlet-mode approximants have exponentially small local error and an explicitly controlled thermofield source cost; interpolation retains the entire Matsubara sum. The factorization transfers contractively to every actual finite CCR restriction and supplies a uniform spectral margin at a sufficiently small fixed Rényi order, independent of species number.

The [fractional-power trace theorem](../work/fractional-power-trace.md) closes the remaining nonlinear term. Integrating the compared-state resolvent first converts it to a weighted Hilbert–Schmidt fractional-power difference. The Aleksandrov–Peller Schatten quasicommutator estimate on dyadic reference-gap shells bounds the entire positive trace when $0<q-1<\theta/(2-\theta)$. Together with the Gaussian normalization and spectral margin, the finite-restriction Petz determinant bound gives a finite-order sandwiched Rényi bound on the full massive one-dimensional local quantum algebra. The order interval is independent of species number and the divergence budget is additive across independent species. The earlier [numerical profile diagnostic](../work/local-purity-profile.md) is no longer the evidence for this theorem.

The [massless three-dimensional extension](../work/massless-cube-purity.md) now proves the corresponding full quantum comparison between the infinite-space thermal state and a finite Dirichlet-cube Gibbs reference, restricted to a fixed inner cube with positive collar. The [successive-wall resolvent](../work/massless-cube-resolvent.md) retains mixed continuous/discrete transverse modes. Its only gapless zero-Matsubara corner has measure $d^2k/|k|$, which is integrable. Frequency-adapted tensor Dirichlet approximants give a positive fractional local-purity range even for thin collars. This completes the free scalar collar estimate in the spatial dimension of the target, without taking an invalid massless limit of the one-dimensional constants. Its order is species independent and its budget additive.

The [Gaussian continuity theorem](../work/gaussian-collar-continuity.md) further retains the exact first-order cancellation between the purity normalization and powered determinant. For $R=G^{\theta/2}S G^{\theta/2}$ with sufficiently small $\|S\|$, it gives $\widetilde D_q\leq C_{q,\theta}\|S\|_q^q$ at fixed $q-1<\theta/(2-\theta)$. This requires only Schatten-$q$ control, with local normality retained as a separate hypothesis in the continuum statement. It gives a quantitative convergence criterion when a common fractional correction vanishes as a collar widens. These Gaussian results remain subject to separate review and do not supply the interacting SYM state comparison or full cubic energy coefficient.

The [widening-cube theorem](../work/massless-cube-convergence.md) now supplies that common fractional estimate: at fixed inner cube and temperature, $\|S_{\theta,L}\|_1=O(L^{-1+\theta})$ for a fixed sufficiently small $\theta>0$. Consequently one fixed $q>1$ gives $\widetilde D_q(\rho_I\Vert\sigma_{I,L})=O(L^{-q(1-\theta)})$. The closing global Dirichlet gap is retained in the source estimate, rather than assumed harmless. The [zero-frequency asymptotic](../work/massless-cube-asymptotic.md) identifies the positive leading covariance term $A|1\rangle\langle1|/(\beta L)$, with $A\simeq0.0695333859$, and a positive $L^{-3}$ linear-profile term; the momentum correction is exponentially small. These are unweighted covariance asymptotics and do not assert a sharp Rényi rate.

The interacting route now has an explicit [thermal-scale marginal connection](../work/thermal-scale-marginal-dressing.md), with kernel $k_\beta(t)=-\operatorname{sgn}(t)/(e^{2\pi|t|/\beta}+1)$. At a common regulator it turns the global Gibbs tangent into exactly $-\beta\varrho^{1/2}V^c\varrho^{1/2}$, without an inverse spectral-gap bound. The vacuum residual is exponentially energy damped. For the actual protected logarithmic-coupling primary, its all-coupling norm satisfies

\[
\|r_\beta(w)\|^2\leq\frac{\pi^2c_N}{60\beta^3}\|w\|_2^2.
\]

Causal decomposition removes the common interior commutator and the commuting exterior part, leaving a conditional thermal midpoint insertion and a causal boundary source. The connection itself has a divergent vacuum norm, so a continuum unitary equivalence is not inferred. The [separated-source estimate](../work/separated-marginal-connection.md) uses microcausality to remove its short-time jump at positive spatial distance, proving an ordinary vacuum response bound of order $\sqrt{c_N}$ with exponential distance decay and no spectator-volume factor. It does not control the near-boundary or inverse-modular weighted term.

The [vacuum modular-score theorem](../work/vacuum-marginal-modular-score.md) upgrades the compact-source residual to the full local BKM tangent norm and the separated exterior response to an exponentially decaying BKM estimate. The [above-one tangent theorem](../work/vacuum-renyi-tangent.md) further proves, uniformly on every finite-dimensional ball restriction and the continuum variational tangent form,

\[
\sup_{1\leq q\leq q_0} I_q(\sigma;\delta_{r_\beta(w)})
\leq\frac{6C_{a,q_0}S_5}{\pi^2}\frac{c_N}{\beta^3}\|w\|_2^2,
\qquad S_5=15\zeta(4)+\frac{31}{2}\zeta(5).
\]

Here $a=\min\{1/4,\pi^{-1}\arctan[\beta/(4R)]\}$ and $1<q_0<(1-2a)^{-1}$. The exact sandwiched Hessian kernel and its dual operator-concavity control the actual finite restrictions. This is an all-coupling infinitesimal vacuum estimate, not a finite-displacement or unequal thermal-escort bound.

For the uniform bulk source, the [mass-resolved local representative](../work/uniform-marginal-local-representative.md) first supplied a finite ordinary local functional, while its particular graph-domain estimate failed. The [auxiliary AdS module calculation](../work/auxiliary-ads-uniform-score.md) now closes the projected local BKM form. It realizes only the protected dimension-four module as a canonical massless scalar on fixed AdS, identifies the local real space through wedge Tomita data, and evaluates its coherent tangent energy. It assumes neither a Gaussian full SYM theory nor a semiclassical gravitational entropy formula. With $r=R/\beta$,

\[
I_B=\frac{4c_N}{15r}\int_0^rdu\,u^{-3}(r^2-u^2)^{5/2}[\Phi'(u)]^2,
\qquad
\Phi(u)=-\frac32u^4\sum_{n\geq0}[(n+1/2)^2+u^2]^{-5/2},
\]

\[
I_B\leq c_N\min\left\{\frac{30752}{105}\zeta(5)^2r^8,\;8\zeta(5)r^4\right\}.
\]

Both constants are the corresponding small- and large-$r$ asymptotic constants. The [uniform above-one theorem](../work/uniform-marginal-renyi-score.md) uses an imaginary modular-flow strip to extend this to an $O(c_N)$ sandwiched tangent bound on a fixed interval above one, uniformly on actual finite ball restrictions. The [finite-sphere calculation](../work/sphere-marginal-vacuum-limit.md) further proves, for the specified protected damped residual on a sphere of radius $\mathcal R$,

\[
\sup_{1\leq q\leq q_0}I_q(\delta_{\mathcal R}-\delta_\infty)
\leq Cc_N(\beta/\mathcal R)^4.
\]

It retains the exact cylinder source normalization, the entire source-time sum and its first curvature correction. This closes that vacuum residual's local flat limit, not a derivative of the complete canonical thermal state. The conditional thermal midpoint, near-boundary pairing, unequal-state escort and finite coupling displacement remain uncontrolled.

The [conditional midpoint reduction](../work/conditional-midpoint-response.md) now supplies a completely positive, unital local source map $\mathcal E_B$, dual to Petz recovery, and a positive kernel $\mathcal K_B(x,y)=\langle\mathcal E_B(M_x^c),\mathcal E_B(M_y^c)\rangle_{\rho,1/2}$. Its exact variational denominator retains the full local midpoint modular norm. If $\Xi_B=\int\sqrt{\mathcal K_B(x,x)}d^3x$ is finite, the uniform residual satisfies $I_\rho^{\rm mid}\leq\beta^2\Xi_B^2$ without spectator volume. No SYM bound on $\Xi_B$ is assumed. The thermal-side escort and its centered $q\to1$ limit are explicit; there is no unavoidable algebraic $1/(q-1)$ loss, but the unequal-state variance remains to be bounded.

The same derivation keeps the common boundary source as a signed functional $\mathfrak C_q$ annihilating both the local algebra and its commutant. Thus every one-side local counterterm cancels before a norm estimate, including at a regulated gauge-invariant algebra without a Hilbert-space factorization assumption. The [actual marginal OPE analysis](../work/paired-boundary-ope.md) fixes its stress Wilson coefficient to $-4/(5\pi^2)$, finds zero homogeneous noncontact spatial integral of that ordinary stress term, and shows that the conformal marginal's Born Konishi coefficient vanishes. None controls a cluster straddling the cut. The signed boundary functional is time odd, so its future and past contributions add against the odd connection kernel. A weighted conditional-clustering estimate and a cross-cut modular bound remain the concrete thermal tasks; ordinary two-point subtraction proves neither.

The [spatial-transfer theorem](../work/spatial-transfer-midpoint-bound.md) now turns a marginal-channel screening gap into an explicit all-space bound on $\Xi_B$, provided a positive heat-embedding inequality compares the channel's transfer vector to the local midpoint norm. The latter is an explicit generalized Gram-matrix condition and remains unproved in SYM. A proposed shortcut fails in the actual marginal channel: composing spatial reflection with a half-period thermal translation gives negative norm on odd Matsubara modes. The classical massless-dilaton benchmark has $\kappa_n^2\geq4n^2+48/5$ and static upper bound $12$, but it is not an exact thermal-theory gap theorem.

The [small-ball Rényi calculation](../work/small-ball-renyi-response.md) also supplies actual selected above-one stress/marginal coefficients. Relative to their order-one quadratic coefficient, the sandwiched multiplier is

\[
F_4(q)=\frac{q(q+1)(3q^6+43q^4+337q^2+2497)}{5760},
\]

and the refined escort multiplier is $E_4(q)=q^3(q^6+10q^4+49q^2+180)/240\leq20$ on $1\leq q\leq2$. The general scalar tangent obeys $k_\Delta(2)=1$. These are coefficients of the state-OPE tangent, a stronger input than the problem's two-point OPE; they do not control its full nonlinear or rank-uniform remainder. The exact thermal embedding, unequal-state weights and signed cross-cut shells are still needed.



The [small-ball response](../work/small-ball-marginal-response.md) also computes the selected stress/marginal quadratic contributions at escort order one in terms of the thermal pressure and its logarithmic-coupling derivatives. Their displayed leading strong-coupling responses scale as $N^{5/4}(R/\beta)^8$ and $N^{1/2}(R/\beta)^8$ on the target sequence. The selected above-one multiplier is now known as stated above; other singlet sectors, the uniform state-OPE remainder and the full unequal-state escort remain uncontrolled. The selected coefficients are not a Rényi upper bound.

The [isentropic transport identity](../work/isentropic-marginal-transport.md) removes one exact interacting obstruction before a local norm estimate. At a finite canonical regulator, set $\alpha_E=\operatorname{Cov}(V,H)/\operatorname{Var}(H)$ and $V_\perp^c=V^c-\alpha_EH^c$. Choosing $d\log\beta/ds=-\alpha_E$ keeps canonical entropy constant and leaves the complete dressed thermal tangent $-\beta R^{1/2}V_\perp^cR^{1/2}$. The vacuum residual and signed common boundary construction remain available at the current temperature. In a differentiable flat conformal plasma, $\alpha_E=-a_N'/(3a_N)=\langle M\rangle/\varepsilon$ and $\beta(s)\propto a_N(s)^{1/3}$. The retained strong-coupling coefficient is $15\zeta(3)\lambda^{-3/2}/16$.

This compensation removes the linear conserved-energy overlap, with no claim that local coarse graining preserves its global orthogonality or decreases its local norm. The remaining source is specifically $M-\alpha_ET_{00}$. Actual protected sphere states have nonzero diagonal differences for this compensated source when $\alpha_E\ne0$, so it cannot be removed by another commutator filter. The positive conditional embedding, unequal-state gradient and cross-cut estimates remain open. Temperature variation is only an auxiliary comparison path; the target endpoint and ordinary canonical prescription are unchanged.

The [unequal-gradient theorem](../work/unequal-gradient-moment.md) also gives dimension-independent finite-regulator bounds for both centered gradients in terms of original-state Petz moments $M_{2q-1}$ and $M_{2q}$, with the actual reference modular filter retained. A logarithmic entropy-pressure version avoids the exponential central-charge cost of a direct quadratic estimate: if the centered local Petz cumulant obeys $\psi_P(2\epsilon)\leq b c_N\epsilon^2$ and the local conditional-source pressure obeys $\Psi_\rho(\pm t;W)\leq a c_Nt^2/2$ up to $t=\epsilon\sqrt{2b/a}$, then $|\mathcal J_q^{\rm mid}|\leq\beta q c_N\sqrt{2ab}$. It applies to the compensated source above. These scalar hypotheses are not proved for SYM; global extensive pressure cannot replace the local conditional pressure. The reference-state and cross-cut terms remain additional.

There is now an [exact conditional pressure contraction](../work/conditional-pressure-contraction.md), proved by the Gibbs variational principle and Petz data processing. Its unrestricted global upper route has an [actual marginal ultraviolet obstruction](../work/affine-source-pressure.md): under the stated Euclidean endpoint cutoff, the affine pressure curvature diverges as $3c_N\|w\|_2^2\delta^{-4}/(4\pi^2\beta)$, already for compact spatial smearing at fixed sphere radius. Energy compensation does not remove the responsible off-diagonal transitions. This excludes a cutoff-uniform global quadratic pressure strip, but does not prove divergence of the conditional local pressure. The same note gives an exact pairing bound using the filtered BKM tangent and a higher Petz ratio. Nonlinear physical coupling pressure includes source contacts and cannot replace the affine pressure while preserving that inequality.

### Classical midpoint kernel

The [geometric midpoint calculation](../work/geometric-midpoint.md) goes beyond the screening pole within the classical scalar problem. For horizon radius one, $\beta=\pi$, and $f(z)=1-z^4$, substituting $\phi=z^3\psi$ lifts the boundary correlator to the Green function of $-\Delta+9z^2$ on $\mathbb R^3\times M$, where

\[
ds_M^2=\frac{dz^2}{1-z^4}+(1-z^4)d\tau^2+z^2d\Omega_3^2.
\]

The auxiliary $M$ is a smooth compact five-manifold with nonnegative sectional curvature. The AdS boundary becomes its regular collapsed-sphere circle. Vacuum normalization fixes
$G_{\rm cl}(\tau,\mathbf x)=2\pi^4\mathscr G((\mathbf x,y_\tau),(\mathbf0,y_0))$.
A positive heat-kernel representation includes all Matsubara modes and spatial momenta. Since $d_M(y_\tau,y_0)\geq|\sin\tau|$, it gives

\[
0<G_{\rm cl}(\tau,\mathbf0)\leq C_{\rm cl}'(1+\sin^{-6}\tau),
\qquad
\beta^6G_{\rm cl}(\beta/2,\mathbf0)\leq C_{\rm cl}.
\]

The constants are finite and independent of rank within this normalized classical model. The same dimension lift works at fixed integer external dimension. No controlled error transfers this full classical kernel estimate to exact finite-rank SYM; complex continuation also removes the real-distance and heat-kernel positivity hypotheses. It closes a classical all-mode estimate, not either remaining exact-theory step.

### Thermal Ward identity

The exact supermultiplet phase organization above survives ordinary thermal supersymmetry breaking. The [Ward note](../work/thermal-superward.md) also shows why it does not imply thermal nonrenormalization. The ordinary trace gives an anticommutator defect for an odd insertion, and the local Ward identity contains an integrated supercurrent insertion at the thermal seam. These are additional correlators, rather than the homogeneous vacuum relations that fix ordinary superblocks.

R symmetry permits a useful exact reformulation: with a position-dependent null polarization satisfying $Y(z)\cdot Y(0)=z^2$, the twisted cubic two-point function equals $H_N(z)$. In the vacuum this is a protected constant. In the ordinary thermal state, no nonzero conformal Killing spinor of the vacuum twisted construction satisfies the antiperiodic temporal boundary condition without an R-symmetry holonomy. Already the free thermal value $(\pi z/\sin\pi z)^6$ is nonconstant. The twist therefore organizes the target but does not protect it; the surviving supercurrent boundary defect needs a new estimate.

The [spectral-pairing calculation](../work/supersymmetric-spectral-pairing.md) tests whether positive supercharge anticommutators close that defect. In an allowed paired channel, a chiral block $A_{mn}$ and its descendant $\chi=[Q^\dagger,A]$ obey
$\|\chi_{mn}\|_{\rm HS}^2=(E_m-E_n)^2\|A_{mn}\|_{\rm HS}^2/(E_m+E_n)$.
The statistical KMS factor does not remove the dependence on both energies. A bounded inverse supercharge also leaves a nonzero ordinary-trace Ward insertion. An explicit supersymmetric finite-Hilbert family has a fixed gap, bounded energy and every fixed descendant norm, yet exponential continued growth. It is not a CFT counterexample; it shows that these additional algebraic controls alone do not close the hierarchy.

### Angular packet estimate

The [packet-frame calculation](../work/packet-frame.md) makes the remaining cancellation problem more precise. Each complete multiplet has exactly the same modulus at $z_b$ and the physical comparison point $-z_b$. Its degree-at-most-four component polynomial can also be reconstructed from five physical angular points with a coefficient norm equal to one. Neither statement bounds the individual packets by the completed thermal correlator.

There is a proved sufficient Fourier condition: if exact grouped exponents have at most one frequency $\delta_n=2n+\eta_n$ per even level, with $|\eta_n|\leq\eta<2\log2/\pi$, their physical angular $L^2$ norm controls the coefficient $\ell^2$ norm with lower constant $2-e^{\pi\eta/2}$. At radius $r_0>r_b$, this bounds the monodromy mass with cost proportional to $(1-(r_b/r_0)^4)^{-1/2}$. This improves the continuation problem under explicit spectral and angular-norm hypotheses. They are not known for SYM: distinct nearby multiplets can form confluent clusters, whose continuation cost can grow exponentially in cluster multiplicity. The note tracks the competing radial damping rather than assuming every growing cluster defeats it.

### Lanczos continuation

The [thermal Lanczos analysis](../work/thermal-lanczos.md) treats the complete nested-commutator chain. For the actual protected cubic, the midpoint scalar Taylor radius is exactly $\beta/2$, fixed by the normalized ultraviolet singularities. The associated positive thermal Hilbert-space vector has an exponential-evolution radius $\beta/4$. The selected endpoint is outside both domains. The microscopic cubic degree also does not close a finite operator chain: a quintic scalar word already enters the second time derivative, with an isolated planar norm cost of order $g_{\rm YM}^2N=\sqrt N$. This does not negate the protection of the full renormalized descendant.

The nonclosure extends to every order at fixed rank: an invariant homogeneous SU(3) classical configuration has nonzero terms $ux^2y^{2k}$ in every even derivative of the cubic. Their strictly growing canonical polynomial weights exclude a finite linear system of polynomial operators with numerical coefficients. This principal-symbol argument does not exclude nonlinear or nonpolynomial identities; it closes only the proposed finite-rank trace-algebra shortcut.

There is a stronger obstruction to approximate reconstruction. Starting from the free cubic spectral measure, a relative perturbation $e^{-aN^2}$ supported in a unit frequency window near $N^2$, with $0<a<1/2$, changes every even moment and every Lanczos coefficient by at most an exponentially small relative amount, uniformly over the entire chain. Yet its normalized continued endpoint grows at least as a constant times $N^{10}e^{(1/2-a)N^2}$. This positive KMS model is not a local SYM realization. It proves that even uniform control of the whole Lanczos chain at that accuracy does not provide a stable off-strip bound. A successful reconstruction needs a stronger, branch-sensitive remainder estimate.

### Heavy-state comparison

The [heavy-state calculation](../work/heavy-state-bound.md) gives a valid positive HHLL comparison along the selected branch, but with a severe cost. In the sphere-to-flat limit it multiplies a physical Euclidean value by approximately

\[
(4+2\sqrt2)^{\Delta_H},\qquad
\Delta_H\asymp c_N(R/\beta)^4.
\]

This is a limitation of that comparison, not a lower bound or an optimality theorem. Summing it thermally would also replace $\beta$ by $\beta-R\log(4+2\sqrt2)$ in an upper estimate, which fails in the high-temperature sphere regime.

An exact free-adjoint example shows why symmetry and energy density do not suffice to choose a thermal representative: normalized, homogeneous, gauge-invariant and R-singlet heavy primaries can have a cubic two-point function diverging in the same fixed-density flat limit where the canonical free correlator stays finite. The example is not the interacting sequence and does not disprove ETH there. A useful ETH input must control typical-state errors, unbounded local insertions, and the chosen continuation uniformly, rather than only normalize an arbitrary heavy primary.

## Next research step

The primary direction is to estimate the anomalous-dimension-weighted thermal mass $\mathcal W_N$, or a more cancellation-preserving bound on the same branch difference. The new supermultiplet identity isolates long-multiplet twist phases and permits complete finite multiplets to be kept together. It still requires a justified full spectral organization and control of the joint thermal products. The Riesz and transport criteria remain useful when cancellation is not centered at an even dimension. The dimension-eight analysis supplies a conditional low-sector mechanism, and the all-twist calculation supplies a uniform retained vacuum ingredient. The unresolved dynamical gap is control of connected thermal coincidence data and of complete matter-dependent sectors with growing stress number, including their exact remainders. Positive filtered norms, vacuum superblocks, and homogeneous supersymmetric Ward identities cannot substitute for those products in the ordinary thermal state.

The midpoint leg now has an exact filtered-field representation, a coupling-independent energy bound on the complete protected conformal-family block, and a volume-uniform moment theorem for an explicit massive reflection-positive regulator. The direct operator route must control the remaining blocks involving unprotected families while retaining energy projections; the exact descendant spectral matrix and Dirac equation identify those data more narrowly. Undressed free-energy coercivity and positive canonical contact estimates do not perform that transfer. The local moment theorem reduces the task to a polynomial full energy coefficient and a quantitative local Rényi interval, with the time tail handled by Gevrey partition. A complete heat-map and approximate-preparation mechanism now supplies this kind of local comparison in a free four-dimensional family. The interacting task is to bound its heat-map constant and finite-order local reference comparison, or the paired marginal response, without introducing an extensive global trace. Neither the protected metric nor the Janus partition function supplies those estimates. The regulator route still needs continuum and mass-limit control. The classical Euclidean kernel estimate likewise has no uniform finite-rank remainder.

The first massive-string dimensions already occur at $N^{1/8}$, before the candidate wave-curvature scale $N^{3/16}$. The tree residue controls coupling-weighted multiplicity, and the complete flat NS–NS Konishi amplitude and invariant radial source provide concrete matching data. Constant-flux splitting is now controlled at every level to first order, and the exact null background supplies a second-order window. The next missing terms are the complete mixed quadratic operator and irreducible thermal source, followed by a uniform corrected radial response and finite-rank remainder. The exact transfer theorem removes inverse-gap costs once complete-block couplings, source vectors, and a spectral floor are controlled. On the stress side, the sharply timed local affine source has a proved ultraviolet obstruction. A useful replacement must preserve positivity through smoothing and renormalization, then transfer its moments to complete local probe-dependent packets and their tail.

The caloron route now has the full global asymptotic of its specified Gaussian weighted-reference coefficient, including the complete measure, the nonzero determinant, the integrated paired saddle, and the polynomial zero-size boundary correction. Its remaining task is the screened exact insertion, coupling-dependent continuation, and exact remainder. The strong-coupling probe potential changes the rank scaling substantially; the marginal-one-point matching requires the specified saturated-insertion Ward identity before becoming an all-coupling theorem. The weak Gaussian exponential cannot be extrapolated unchanged to the prescribed sequence.

The free collar route has a full massless three-dimensional fixed-order quantum Rényi theorem and quantitative widening convergence. The interacting transfer now has a gap-independent common connection and complete uniform-source vacuum tangent bounds, including an above-one interval and the specified finite-sphere residual limit. The next targets are the conditional thermal midpoint and near-boundary paired source at the unequal thermal-vacuum escort. The protected vacuum module does not determine these thermal data or a finite coupling displacement. The full cubic energy coefficient remains independent.

For the actual dimension-three probe, the corrected exact classical wall limit and its weighted momentum transfer are now proved within that projection. The next classical step is its relation to the specified lateral frequency-to-time continuation. For the first protected correction, use the new actual contour formula and tail bound to establish compact inner control and the exponentially normalized core comparison. No finite-correction origin condition is available. The known first-order moment still has only a stable negative numerical diagnostic for its sign; certified nonvanishing and its actual weighted transfer remain separate. Even completing those steps leaves the all-order continued finite-rank remainder open.

The massive string route retains the full scalar four-point matrix, common subtraction, on-shell flux polar frame, corrected current mode and completed Ward tests. The actual cubic blocks and a nontrivial quadratic ghost test are now known. Finish the lower cubic picture image, fix or transport a complete compatible four-point section, and assemble the modified source before the shifted-field solve. Both RR Jordan companions and the actual NS84 ghost source remain essential. No matter subtotal or unphysical-test finite part is a physical mass, and no known mass has been used as a fit.

The string route now has a full Kasner core asymptotic and its first surviving correction, but still needs an actual corrected response with the thermal external state, vertex, and complex cycle. The formal Milne relation does not bypass those tasks. The two-scale example also requires tracking the displaced center and Stokes sector at the original point; a polynomial width alone is insufficient. The simplest real D3 bubble ansatz supplies no alternative saddle. An arbitrarily chosen inner contour or an unquantified physical-strip expansion would not fill these gaps.

The fundamental unresolved quantity is therefore a rank-uniform bound on the exact thermal overlaps or on their continued sum. The exploration has isolated the branch-sensitive coefficient norm, connected cancellation estimates to actual vacuum data, and derived both the candidate oscillator connection and the corrected core asymptotic. It has not determined the truth value of the proposition.
