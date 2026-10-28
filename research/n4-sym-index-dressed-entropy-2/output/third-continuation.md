# Third continuation

Date: 2026-10-28. Status: **the full benchmark upper and lower coefficient rates, and the universal dressed entropy equality, remain unresolved**. This batch excludes substantial complete shape classes and actual gauge sectors, obtains further signed contour estimates, and identifies several necessary cancellations. The new derivations await independent review.

## Original coefficient exclusion

Write \(n=N^2\), \(\alpha_*=(5,3,3,0)\), and

\[
S_* = \widehat s_{\mathrm{dress}}(\alpha_*)
=\frac{\pi\sqrt{15}}2=6.083668\ldots.
\]

The strongest new reduction keeps the complete physical source attached to each Hall–Littlewood shape. For a partition \(\lambda\), put

\[
D=|\lambda|,\qquad
M_\lambda=\frac{D!}{\prod_i\lambda_i!}.
\]

The [complete source theorem](../work/fifth-root-nonresonant.md), with its [global degree proof](../work/fifth-root-shape-bound.md) and [fixed-box proof](../work/fifth-root-resonant-completion.md), gives:

| Removed complete shape contribution | Benchmark coefficient upper rate |
| --- | --- |
| \(D\le73n/100\), on the full coefficient contour | \(<6.06\) |
| \(M_\lambda\le e^{3n}\), with the entire charge tail controlled | \(\le6\) |
| \(D\le7n/5\), inside a fixed four-phase box about the fifth-root pattern at transverse radius \(4/5\) | \(6.0450395545\ldots\) |

The estimates hold for arbitrary selected subfamilies, so their overlap is controlled. An explicit remaining array retains

\[
D>73n/100,\qquad M_\lambda>e^{3n}
\]

everywhere, and additionally \(D>7n/5\) inside that box. Its difference from the original coefficient array has upper rate below \(6.06\). The complete four-charge Gaussian error is below \(6.0787<S_*\) for every fixed \(\kappa\ge2\). Thus the original benchmark equality holds if and only if both local rates of this explicit remainder equal \(S_*\), without assuming a lower bound first.

These are macroscopic exclusions, including shapes with macroscopic length and repeated rows. They retain all source orders, scalar poles, and the full SU subtraction. The complementary signed trace is still unevaluated.

A separate [projected-wrapping edge theorem](../work/projected-wrapping-pressure.md) controls the entire band

\[
k\ge N\sqrt{2(d_1(\alpha)-\eta)},
\qquad d_1(\alpha)=\min\{\alpha_1,\alpha_1+\alpha_4\}>0.
\]

Its original local coefficient upper rate is \(O_\alpha(\sqrt\eta)\), and its complete Gaussian upper pressure is \(O_\alpha(\sqrt\eta+\kappa^{-1/3})\). Taking \(\eta\downarrow0\) after the prescribed rank and window limits recovers both original local rates from the complementary projected sum. The proof uses an exact scalar convolution into complete lower-rank physical indices and the pinned facet bound uniformly in rank. It does not estimate isolated brane terms or fifth-root principal parts.

Two further results restrict actual gauge configurations:

* Within the [earlier retained phase region](../work/phase-cover.md), the [matching estimate](../work/retained-phase-pressure.md) removes configurations for which scalar translation matches at least \(19N/20\) eigenangles within angular error \(1/1000\). Their coefficient rate is below six. A further sector deletion leaves \(\mathcal E_1|z_1|^2>3/2\), hence \(|z_1|^2>27/80\), together with matching defect greater than \(1/20\).
* On a separate fixed phase box about the balanced fifth-root center, the [first-trace estimate](../work/unstable-mode-trace.md) removes both gauge sectors outside
    \[
    \frac23<\frac{|\operatorname{Tr}U|}{N}<\frac{49}{50}.
    \]
    Their benchmark coefficient upper rate is \(6\pi/\sqrt{15}+12161/10000=6.0830344111\ldots<S_*\). The intermediate sector remains.

The global shape remainder cannot automatically be intersected with the older phase-cover remainder: its coefficient bound does not bound that shape array on an arbitrary restricted phase region. The new combined shape/box theorem supplies overlap control for its own box only. The wrapping-edge subtraction likewise has no sharply phase-restricted estimate. The gauge-sector theorems retain their stated contours and radii. Fixed-error deletions give decision equivalence above their respective ceilings, not equality of every smaller unknown rate.

## Signed action and contact

The [stationary-gauge analysis](../work/stationary-gauge-moment.md) now supplies a deformation of the entire gauge cycle with a nonnegative action debit, complete scalar/Haar control, and subquadratic Jacobian cost. At a fixed positive separation from translated scalar contacts, stationarity forces energy below \(15/8\). The [physical-balance argument](../work/balanced-force-phase.md) is essential: it relates the complex source forces and the moments of one positive measure. A sufficiently energetic contact-free configuration therefore has a positive force debit.

The debit has not been shown large enough to reach the target pressure. Its cutoff also turns off near microscopic contacts. An extensive translation-matching defect does not remove this issue: a contact graph can remain connected while its limiting eigenvalue density is smooth and nonuniform.

The [complete contact-action theorem](../work/contact-action.md) makes that obstruction quantitative for the specified Laplacian repair. Exact determinant and cylinder-kernel identities control the scalar/Haar factor. Yet connected microscopic orbit configurations approximate the known zero-charge-response witness while forcing the repaired displacement to be \(O(N^{-3})\). Their volume cost is subquadratic, and the contour's total variation, after the benchmark Cauchy weight, remains above \(S_*\) along a specified rank subsequence. This excludes a uniform target-rate total-variation bound on that graph. It is not a lower bound on the signed period or an obstruction to every legal gauge deformation.

The [retained-tail theorem](../work/retained-insertion-pressure.md) specifies when a successful contour may absorb all high regular modes. If its logarithmic eigenvalue-radius diameter is \(a_N\), the transverse radius cap is \(T<1\), and \(M_N\asymp\log N\), the sufficient clearance is

\[
M_N(-\log T-a_N)\longrightarrow\infty.
\]

Then the completed tail adds only \(o(N^2)\) to an upper estimate on the absolute pullback of the signed head contour. A bound on the signed head value alone does not suffice. At clearance \(c/M_N\), an explicit phase inside the surviving benchmark region has positive quadratic **actual tail action**. A contour reaching that scale must retain this action or control its compensation; the unitary-cycle tail jet cannot simply be substituted pointwise there.

## Limit of an upper estimator

Several complete obstructions narrow the available methods without deciding the index:

* [Radius optimization](../work/radius-response.md) leaves the published **full-phase quadratic charge-response estimator** at least \(6.10327079>S_*\), for every radius and every permitted step. The old certified common-moment floor is imported; its nonzero response penalty is bounded directly. Exact-flow stationary witnesses are separately available at \(t=1/2\) and for \(9/11\le t<1\). This is not an all-radius obstruction to the exact path-integrated flow or to an estimate restricted to the previously retained phase region.
* The [Laplace theorem](../work/unstable-laplace.md) shows that arbitrary curved Laplace paths cannot improve the specified conditional-modulus envelope beyond its original real-moment functional. A trial value exceeds \(7/5>P_*\), where \(P_*=3\pi/(2\sqrt{15})\). The full root-center index has an improved upper pressure below \(7/4\), but that still exceeds \(P_*\). A separate [product-graph calculation](../work/unstable-mode-trace.md) shows that a surviving density initially increases its real action under every small nonconstant fixed finite-Fourier root-equivariant graph.
* The [diffuse-remainder theorem](../work/finite-density-anchor.md) places an actual diffuse total-variation contribution more than \(1/5\) above the formal action on an onset-family interval beginning at \(s=2\). The inherited high-density proof's absolute complementary-region estimate therefore cannot be extended unchanged to the benchmark. The signed diffuse contribution may still cancel.
* The [Macdonald reference theorem](../work/macdonald-coefficient-bound.md) proves that optimizing positive references after taking absolute occupation weights gives exactly the original gauge-modulus estimator. Its corner pressure floor remains positive. The [Koszul bound](../work/cohomological-corner-bound.md) likewise leaves an \(\epsilon\log(1/\epsilon)\) cost for every disjoint scalar-pair matching after radius optimization. Scalar-only positive models lose a vector cancellation that is exact in the signed index.

These obstructions concern upper estimators or specified contour classes. None is an original-index entropy counterexample.

## Lower bound and necessary cancellation

There is an actual positive lower bound for the complete benchmark-centered Gaussian norm at sufficiently **weak** localization. The [singlet-pressure note](../work/singlet-pressure.md) imports the established high-density scalar-dressed region and obtains

\[
g^-_\kappa(\alpha_*)
\ge\max\{0,S(\gamma)-\kappa|\gamma-\alpha_*|^2\}
\]

from its fixed remote charge centers \(\gamma\). The displayed anchor family has an explicit threshold beyond which this bound becomes zero. It supplies no new benchmark window lower rate in the required \(\kappa\to\infty\) limit. The [two-time heat certificate](../work/heat-pressure-certificate.md) cancels the adjoint exactly and sharpens higher-representation leakage, but the positive completed singlet amplitude is still missing.

The [forbidden-tail calculation](../work/forbidden-tail-pressure.md) proves why a large character block is insufficient. On an actual two-scalar facet, a complete SU-restored macroscopic identity-cycle term has rate at least \(A\log3\), while the assembled tail is subquadratic. The remaining terms cancel it to exponential relative precision. This facet lies outside the claimed interior.

The [flavor transport calculation](../work/flavor-dressed-transport.md) evaluates the entire Pieri sum, including its cancellations. Its shifted inserted label carries the undressed anchor entropy, strictly below the dressed comparison there. The external character supplies the charge displacement; it does not establish physical dressing of the original coefficients. Rectangular flavor multiplicities themselves have both signs at full exponential size. The [classical scalar-module construction](../work/flavor-scalar-module.md) does give surviving determinant towers, but their constructed multiplicity has zero quadratic entropy. Its classical source assumptions do not imply quantum survival or a negligible signed quotient.

The [projected-wrapping transform](../work/projected-wrapping-transform.md) preserves complete signed rank information with subquadratic norm cost and gives a valid original-norm upper estimate. Its inverse allows smaller ranks and cumulative scalar charge, so it needs concentration before it can become a local lower-bound transfer.

Finally, [source-amplitude continuation](../work/finite-density-amplitude.md) cannot rely on unrestricted zero-free analyticity. The complete marked source has zeros approaching a real-strength transition. At sufficiently high-density scalar onsets, the inherited amplitude theorem and root descent also force genuine zeros of the meromorphically continued full index within \(O(N^{-2})\) in specified rank classes. Those zeros may lie outside the convergence chamber. The finite-density endpoint \(s=2\) still lacks the amplitude input needed for that implication.

## Remaining target

The batch has reduced explicit parts of the original coefficient problem, but has not evaluated a complete benchmark remainder from above or below at \(S_*\). The remaining work must keep the signed high-degree source assembly, its actual phase and gauge constraints, and contact contributions together. An alternative lower route must estimate the completed localized singlet norm at arbitrarily strong fixed localization; neither remote positive mass nor an isolated large block suffices.

The [source map](../work/third-source.md) records every dependency, evidence boundary, and arithmetic artifact. Small certified constant enclosures and symbolic checks support the stated bounds; no independent proof review is claimed. The original universal proposition remains open in this research unit.
