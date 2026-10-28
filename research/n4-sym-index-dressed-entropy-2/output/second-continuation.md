# Second analytic continuation

Date: 2026-10-28. Status: **the universal dressed coefficient-window entropy equality remains unresolved**. This continuation confines the benchmark's proposed entropy to an explicit nonreal phase region and gives an actual charge-response contour bound on its complete signed coefficients. It also supplies exponentially accurate reductions and new statements about macroscopic cancellation. It does not improve the recorded complete benchmark upper bound or establish a new dressed equality region. The new derivations await independent review.

## Original coefficient result

At \(\alpha_*=(5,3,3,0)\), retain the fixed comparison

\[
S_* = \widehat s_{\mathrm{dress}}(\alpha_*)
=\pi\sqrt{15}/2=6.083668\ldots.
\]

The [global analytic phase cover](../work/phase-cover.md) gives an exact decomposition of the original coefficient integral whose surviving phase region is

\[
\boxed{\mathcal R=
\{\operatorname{dist}(\theta,\pi+2\pi\mathbb Z)>1/100,
\quad\mathcal E_1>3/2\},}
\]
\[
\mathcal E_1=
\operatorname{Re}\frac{(X-1)(2-U)(2-V)}
{(2-P)(2-XUV/P)},\qquad
(X,U,V,P)=(e^{i\theta},e^{ia},e^{ib},e^{ic}).
\]

This region automatically has \(\operatorname{dist}(\theta,2\pi\mathbb Z)>1/6\). The discarded original coefficient array has local upper rate at most

\[
E_*=
\max\{6\log2+3/2+T_0,\;6\log(5/2)+9/20\}<S_*,
\quad
T_0=68/225+2080/35721<3/8.
\]

The contour uses transverse radius \(2/5\) on the antipodal slab and \(1/2\) elsewhere. This is exact because the complete inner transverse coefficient is radius-independent at each fixed scalar point; no unaccounted sidewall is introduced. The global higher-mode bound proves that low first-mode energy cannot recover the proposed entropy through higher modes alone.

Thus both original benchmark rates equal \(S_*\) if and only if both local rates of the remaining signed array on \(\mathcal R\) do. The same decision equivalence holds on an open charge neighborhood. It does not assert preservation of an unknown rate below the error ceiling, and it does not prove that a surviving sector contributes without cancellation.

The supporting [inserted-head bound](../work/inserted-head.md) controls the fixed antipodal arc uniformly over all transverse phases, all regular-source heads, and every normalized adjoint insertion; its complete Gaussian contribution is below six for \(\kappa\ge16\). Two additional fixed-region reductions remain useful: [real phase boxes](../work/real-phase-exclusion.md) have rate at most \(6\log2+2209/10^6\), while a concrete [Schur phase tube](../work/biorthogonal-trace.md), with the entire scalar circle included, has rate at most \(6\log2+38025/200704\). Both are strictly below \(S_*\), with their own exact coefficient decompositions. The latter comes from a positive trace-class operator paired with a diagonal unitary, retaining the full source and rank projection.

The [charge-response contour](../work/contour-flow.md) supplies a further upper-bound functional for the complete original coefficients:

\[
s_+(\alpha)\le
\max\left\{0,\ \ell d(\alpha)+
\sup_{\theta,\rho}
\left[\mathcal E_t(\theta,\rho)
-\frac\eta2|\mathcal R_t(\theta,\rho)-\alpha_\perp|^2\right]\right\}.
\]

It comes from an actual deformation of the three transverse fugacity contours. The scalar poles and gauge cycle remain intact, and the loss measures the discrepancy from the extracted charges. The same note constructs a legal adaptive gauge contour through translated scalar contacts with subquadratic Jacobian cost; its contact-region pressure is still unbounded.

The [exact charge-residual witness](../work/charge-residual-witness.md) identifies a limitation at transverse radius \(t=1/2\). A positive degree-five Fourier density in the surviving phase region, mixed with the uniform density, has precisely the target response \((3,3,0)\) and energy greater than \(63/32\). The charge penalty therefore vanishes, its continuous radial evolution is stationary, and the upper functional exceeds \(S_*\) by more than \(109/5600\). Its complete gauge imaginary force remains nonzero. This is a lower bound on this upper estimator at one radius, not on the index; it does not exclude other radii or a combined gauge deformation.

## Exponentially accurate signed target

The [retained-tail theorem](../work/signed-remainder.md) turns the logarithmic mode restriction into a reduction with a proved signed error. Retain the entire scalar reference, regular modes below \(M_N\asymp\log N\), and the Taylor jet of the remaining source through \(K_N=\lceil cN^2/\log N\rceil\) insertions. For sufficiently large fixed \(c\), the omitted signed integral has any prescribed negative exponential rate in an original quadratic charge prefix and in the full four-charge Gaussian norm, uniformly on compact charge sets and \(\kappa\ge\kappa_0>0\).

On transverse degree \(D=O(N^2)\), an alternative partition assembly is exact. It has \(\exp[O(N)]\) partitions, each with at most \(D/M_N\) high-mode insertions, and aggregate external source coefficient cost \(\exp[o(N^2)]\). Those normalized adjoint insertions remain inside the signed Haar integral. Their source factors can move charges by \(O(N^2)\), so neither their macroscopic charge transport nor cancellation between terms is discarded.

The inserted family also has a uniform scalar polynomial-degree bound,

\[
\deg_x D_N[u^bv^cp^d]\mathcal W_{N,M,\lambda}
\le N(b+c+d)+\min(b,c)+(N-1)|\lambda|.
\]

This gives exterior analytic continuation and uniform shrinking-arc estimates for all \(|\lambda|=O(N^2)\), complementing the fixed antipodal-arc bound above. [Degree proof](../work/inserted-degree.md).

The [singlet compression theorem](../work/singlet-compression.md) supplies a second controlled target. Gauge heat filtering at time \(TN\), with one sufficiently large fixed \(T\), makes the positive replica norm differ from the actual four-charge singlet norm by at most \(O(N^4)e^{-\eta N^2}\). The exact physical Casimir gap is \(N\). Thus the two norms have the same added-one entropy rate without a further heat-strength limit. A two-time inequality gives a direct singlet lower certificate if two completed heat norms can be bounded with a sufficient gap.

There is also an exact descending Casimir projector on every quadratic physical-charge prefix, with \(O(N^4)\) contractive steps. At any fixed positive heat strength, [the filtered representation analysis](../work/heat-singlet-asymptotic.md) reduces the non-singlet contribution, with arbitrary negative exponential error, to a rank-independent finite list of fixed Wilson-character insertions. Their leading heat penalties are \(e^{-TkN^2+O(N)}\). The remaining zero-slope branch is precisely the unevaluated singlet pressure; positivity of the filtered expression does not itself determine it.

## Macroscopic flavor result

The [flavor asymptotic](../work/flavor-asymptotic.md) gives an actual signed flavor-singlet lower bound at every sufficiently large equal-electric point in the inherited small-temperature ordinary-core region. For at least one of two adjacent determinant powers,

\[
|m_N((k_N+q,k_N+q,k_N+q),0)|
\ge c_\beta N^{-9}e^{(N^2-1)S_\beta},
\qquad q\in\{0,1\},
\]

through all sufficiently large integer gauge ranks. The new ingredient is the exact flavor Weyl projection and a nonzero degree-six Vandermonde Gaussian moment. The complete two-saddle estimate and complementary phase gap are imported from the old unit at `fa83ee2`; they are not re-established here. This gives a macroscopic character sector with the ordinary-core entropy, without enlarging the known index equality region.

More generally, [flavor-character.md](../work/flavor-character.md) shows that applying the flavor Weyl denominator after Gaussian localization changes the norm only by polynomial factors. The Gaussian/Weyl commutator remains explicit, so this is another equivalent localized target rather than an assumed sign rule. Actual cubic coefficients disprove finite-rank electric majorization and common-sign flavor multiplicities. Separately, the [positive-sector bound](../work/flavor-positive-sector.md) gives only \(\exp[O(N\log N)]\) states in the commuting scalar chiral ring through quadratic charge; that sector cannot carry the missing positive entropy.

## Exact finite assembly

The [rank-transport theorem](../work/rank-structure.md) proves exponential rank nonmonotonicity for actual coefficients at fixed interior intensive charges: a proportional smaller rank can have exponentially larger coefficients at the same physical charge, and no subquadratic charge displacement restores a subexponential comparison. The exact Newton transform consequently forces exponential cancellation between complete macroscopic layers in a specified scalar prefix. This deduction uses the pinned small-charge upper bound and ordinary-core lower bound; it is not a counterexample to the gravitational comparison, which has the same failure of rank monotonicity.

The [giant-graviton resummation](../work/giant-graviton-assembly.md) removes the identically zero Hall–Littlewood partition-length blocks before the wrapping expansion. The resulting exact four-charge expansion truncates at wrapping rank \(O(N)\) on a quadratic scalar prefix, independently of the transverse cutoff. Its full source and SU factor remain. The unprojected expansion can require wrapping rank \(O(N^2)\), and an explicit original two-scalar slice exhibits positive quadratic growth in such individual terms that cancels in the complete sum. The [finite Euler boundary identity](../work/giant-graviton-resummation-detail.md) records that cancellation at a chosen cutoff. Projected terms are not ordinary smaller-rank brane indices.

The [forbidden-Schur assembly](../work/character-singlet-lower.md) gives another finite singlet formulation. The rank-independent stable gas and all symmetric degrees \(d=o(N^2)\) can be removed with controlled original-window and full Gaussian error. The retained macroscopic forbidden partitions and cycle types form only \(\exp[O(N)]\) pairs on a quadratic physical prefix. Their gauge character-square weights are nonnegative, but the physical source products remain signed and the complete SU convolution stays inside extraction. No termwise lower bound follows.

## Nonreal scalar extension

The [auxiliary Macdonald assembly](../work/cohomological-assembly.md) strengthens the real antipodal result to eventual nonvanishing. At \(x_N=-e^{-\tau/N^2}\), the complete normalized index tends uniformly to \(\exp[-2\sum_{m\text{ odd}}h_m^*/m]\) along even ranks and to one along odd ranks, on compact subsets of the transverse domain \(\operatorname{Re}K_m^*>0\) for every mode. This includes independent complex neighborhoods of every strict real transverse point and gives raw pressure zero through all integer ranks. The enlarged domain uses cancellations between original source orders; it does not automatically control their separately retained extensive tail or a scalar phase arc.

The [antipodal analytic continuation](../work/nonreal-trace.md) controls the complete trace on shrinking nonreal arcs, including arbitrary selections of Newton-rank layers and extensive source order. It also rules out simultaneous normality of the nonreal Hall–Littlewood rank and substitution operators in one positive metric already in degree two. The inserted degree theorem extends the shrinking-arc control to the normalized insertion family.

At cubic scalar roots, [cubic-trace.md](../work/cubic-trace.md) proves zero added-one pressure on independent complex neighborhoods of Schur centers and a fixed-arc upper cost proportional to its width. On an explicit strict activity domain, the complete extensive-source tail is suppressed on a fixed arc chosen after the source fraction. Every source mode and arbitrary complete Newton-rank selections remain. The separate [cubic Hall–Littlewood analysis](../work/cubic-hl.md) explains the limits of using only fixed root jets.

At the fifth root, the [mixed scalar/flavor filtration](../work/fifth-root-trace.md) excludes complete macroscopic shape families from the formal-center principal part: repeated groups of five equal parts force zeros requiring both relative flavor directions to remove. Its [resonant-source estimate](../work/fifth-root-operator.md) proves bounded action for the full source in modes divisible by five on an \(N^{-2}\) scalar tube. A retained insertion jet gives any desired negative signed error rate, including arbitrary complete Newton-rank selections. The complementary source and retained convolution remain unevaluated.

The [positive Fock covariance construction](../work/biorthogonal-projection.md) gives a bounded complex operator for a finite set of scalar modes, with comparison cost at most \(2^M\), while keeping the complete physical tail. It produces further positive-measure scalar phase domains with subquadratic upper pressure and suppresses extensive source order on a strict transverse neighborhood. These pointwise or sector estimates require their stated charge-weight transfer before being interpreted as a coefficient exclusion.

## Cancellation requirement

The [analytic noncancellation theorem](../work/noncancellation.md) states a usable sufficient condition for a *complete* saddle representation: distinct physical multiplier vectors and independent analytic amplitude germs allow a fixed finite collection of neighboring charges to recover the amplitude norm at only polynomial cost, provided the complete remainder is smaller. Gauge-center-related pieces add with their exact orbit multiplicity. No missing finite-density saddle expansion is supplied by this criterion.

The same note proves that both original local rates are upper semicontinuous. Consequently a continuous target lower bound established on a dense set of fixed interior charge centers extends to interior interfaces without a uniform rank threshold near the interface. Upper bounds still require separate interface control.

Two exact obstructions prevent weaker positivity arguments. [Seven original coefficients](../work/noncancellation-anchor.md) exclude any global fugacity-phase twist that makes the complete array nonnegative. The [charge-conjugation refinement](../work/physical-cohomology-obstruction.md) has protected sectors with coefficients \(-1\) and \(+1\) that cancel at the same original charge for every \(N\ge3\). These fixed-charge examples constrain methods; they are not entropy counterexamples.

## Remaining question and source status

The strongest numerical complete benchmark upper bound remains the inherited \(8.133312\), and no matching benchmark lower bound is established. The inherited modulus-estimator obstruction also remains intact. The new fixed phase exclusions reduce the original coefficient problem to smaller complementary phase integrals; the signed-tail, singlet, and representation reductions provide concrete completed objects to study there.

A decisive next result must estimate the full localized singlet norm or a complete signed coefficient assembly on that complementary region, with all competing contributions and macroscopic charge shifts retained. A contour approach must address the surviving zero-charge-response witness, for example through gauge-force information or another radius. The retained insertion family, filtered singlet norm, and finite projected character or wrapping assemblies give alternative lower-bound targets; none currently supplies noncancellation at the dressed benchmark.

This report integrates the linked derivations without an independent review or a rerun of their checks. The authoritative problem remains [the unchanged input](../input/81-n4-sym-index-dressed-entropy.md). Imported old-unit and cache results retain the evidence status recorded at `fa83ee2` and `3849a09`; in particular, the ordinary-core contour theorem is an explicit dependency of the flavor lower bound and rank-cancellation result. The [continuation source record](../work/continuation-source.md) maps the batch's dependencies and evidence boundaries. The goal remains active because neither the universal equality nor a controlled failure at one fixed interior point has been proved.
