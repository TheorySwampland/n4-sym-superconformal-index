# A dressed anchor and the localization cost

Date: 2026-10-28. Third analytic batch. The entry and current report were reread in full. Status: an actual positive lower bound for the complete singlet Gaussian norm at sufficiently weak localization, using the inherited high-density dressed theorem; no new local entropy lower bound at the finite benchmark. The attempted propagation to strong localization fails at an explicit threshold. No numerical calculation or independent review was performed.

## Lower bound obtained

Write \(n=N^2\), retain the exact signed SU(\(N\)) coefficients, and use

\[
Z_{N,\kappa}(\alpha)
=\sum_a|c_N(a)|^2e^{-2\kappa|a-n\alpha|^2/n},
\qquad
g^-_\kappa(\alpha)
=\liminf_N\frac1{2n}\log(1+Z_{N,\kappa}(\alpha)).
\tag{1}
\]

The pinned old unit proves the original coefficient-window equality on a high-density scalar-dressed open region. On its symmetric family, put

\[
a_0(s)=\frac{s^3}{2},\qquad
B(s)=\frac{s^3-s}{2},\qquad
S(s)=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)}.
\tag{2}
\]

For every sufficiently large fixed \(s\) and every fixed \(a>0\), the actual point

\[
\gamma_{s,a}=(a_0(s)+a,B(s),B(s),0)
\tag{3}
\]

lies in that scalar-dressed region and has \(s_-(\gamma_{s,a})=S(s)>0\), through all integer ranks. The source is [scalar-dressed-region.md](../../n4-sym-index-dressed-entropy/work/scalar-dressed-region.md), read at the input-pinned commit `fa83ee2`. Its full signed-contour estimate is imported with its recorded evidence status, rather than re-established here.

For any center \(\alpha\), this yields the actual singlet-norm bound

\[
\boxed{
g^-_\kappa(\alpha)
\ge\max\{0,S(s)-\kappa|\gamma_{s,a}-\alpha|^2\}.}
\tag{4}
\]

In particular, at the unresolved finite benchmark \(\alpha_*=(5,3,3,0)\), choose any fixed \(s_0\ge3\) beyond the sufficiently-large threshold of the imported theorem. Then

\[
\boxed{
g^-_\kappa(\alpha_*)
\ge\max\left\{0,
\sup_{s\ge s_0}[S(s)-\kappa D_0(s)]\right\},}
\tag{5}
\]

where

\[
D_0(s)=\left(\frac{s^3}{2}-5\right)^2
+2\left(\frac{s^3-s}{2}-3\right)^2.
\tag{6}
\]

The right side is strictly positive whenever

\[
0<\kappa<\kappa_*(s_0):=\frac{S(s_0)}{D_0(s_0)}.
\tag{7}
\]

This is a lower bound for the complete original singlet norm centered at the benchmark. It is not a lower bound from an isolated character block, a diagonal gauge replica, or an unsigned cohomology sector. Its positive contribution comes from already controlled remote dressed charges. It supplies no new benchmark window entropy, because the required strong-localization limit lies outside (7).

## Rank and window order

Here is the direct justification of (4). Fix a small window about \(\gamma=\gamma_{s,a}\), before taking rank to infinity. Inside it,

\[
|a/n-\alpha|_2\le|\gamma-\alpha|_2+2\epsilon.
\]

The window contains only polynomially many lattice points. Therefore its \(\ell^1\) and \(\ell^2\) coefficient norms have the same \(n\)-scale rate, while its Gaussian penalty is at most \(\kappa(|\gamma-\alpha|+2\epsilon)^2\). Taking the all-rank lower limit and then shrinking \(\epsilon\) proves (4). The added one supplies the zero in the maximum.

For each fixed \(s\), the entropy in (2) does not depend on the strictly positive dressing \(a\). Since \(a_0(s)>5\) when \(s\ge3\), the distance from (3) to the benchmark increases with \(a\). Taking the supremum over the already proved bounds for fixed \(a>0\), and then letting \(a\downarrow0\), gives (5). This does not interchange a moving charge center with the rank limit.

The existence of a sufficiently large \(s_0\) is inherited. No numerical value of the old theorem's temperature threshold is asserted, and the formula at \(s=2\), which would give the benchmark onset, is not imported into its unproved range.

## Exact threshold of this anchor family

The ratio \(S(s)/D_0(s)\) is strictly decreasing for \(s\ge3\). Thus \(\kappa_*(s_0)\) in (7) is the exact threshold beyond which every displayed symmetric high-density anchor gives only the zero lower bound in (5).

To prove this, write

\[
u(s)=s^3/2-5,\qquad
v(s)=(s^3-s)/2-3,
\qquad D_0=u^2+2v^2.
\]

Both \(u,v\) are positive for \(s\ge3\), and

\[
\frac{u'}u>\frac3s,
\qquad
\frac{v'}v>\frac3s.
\]

For the second inequality, cross multiplication leaves \(2s+18>0\); the first is immediate. Consequently \(D_0'/D_0>6/s\). Meanwhile

\[
\frac{S'}S
=\frac1{s-1}+\frac1{2(s+1)}+\frac3{2(3s-1)}
\le\frac3s
\qquad(s\ge3).
\]

Hence \((\log(S/D_0))'<0\). It follows that

\[
\kappa\ge\kappa_*(s_0)
\quad\Longrightarrow\quad
S(s)-\kappa D_0(s)\le0\quad\text{for every }s\ge s_0.
\tag{8}
\]

The scale of the threshold is explicit:

\[
\kappa_*(s_0)
=\frac{2\pi}{\sqrt3}s_0^{-4}
\bigl(1+O(s_0^{-1})\bigr),
\qquad
\kappa_*(s_0)\le\frac{9\pi}{2s_0^4}.
\tag{9}
\]

For the elementary upper bound, \(v(s)\ge s^3/3\) on \(s\ge3\), so \(D_0\ge2s^6/9\), while \(S(s)\le\pi s^2\). The asymptotic follows directly from (2) and (6). Thus increasing the density of a remote anchor makes the available localization strength smaller, rather than bringing it closer to the limit needed for a benchmark coefficient window.

Equation (8) concerns this explicitly controlled anchor family. It does not exclude a different analytic lower-bound mechanism or establish an upper bound on the actual benchmark norm.

The weak-localization signal is quantitatively large. Put

\[
s_\kappa=\left(\frac{2\pi}{3\sqrt3\,\kappa}\right)^{1/4}.
\]

This lies in the inherited range for all sufficiently small \(\kappa>0\). Substitution in (5), using \(S(s)=(\pi\sqrt3/2)s^2+O(s)\) and \(D_0(s)=3s^6/4+O(s^4)\), proves

\[
\boxed{
\liminf_{\kappa\downarrow0}\sqrt\kappa\,
g^-_\kappa(\alpha_*)
\ge\frac{\sqrt2\,\pi^{3/2}}{3^{5/4}}.}
\tag{9a}
\]

Thus the complete benchmark-centered Gaussian norm has an actual positive, indeed diverging, lower pressure as the localization is weakened. This limit is the opposite of the \(\kappa\to\infty\) limit defining the local entropy; it quantifies how remote dressed charges can dominate a positive norm without providing the missing benchmark coefficients.

## Why positive heat propagation cannot remove this cost

The charge Gaussian has a sharp pointwise comparison. For \(0<\kappa<\kappa'\), every coefficient array satisfies

\[
\boxed{
Z_{N,\kappa}(\alpha)
\ge
\exp\left[-2n\frac{\kappa\kappa'}{\kappa'-\kappa}
|\alpha-\gamma|^2\right]
Z_{N,\kappa'}(\gamma).}
\tag{10}
\]

Indeed,

\[
\kappa|u-\alpha|^2
\le\kappa'|u-\gamma|^2
+\frac{\kappa\kappa'}{\kappa'-\kappa}|\alpha-\gamma|^2
\]

for every real \(u\), by completing the square. Multiplication by each nonnegative \(|c_N(a)|^2\), followed by summation, proves (10). This transfers a more sharply localized norm to a broader one. Sending the anchor strength \(\kappa'\to\infty\) gives exactly the cost \(\kappa|\alpha-\gamma|^2\) in (4), rather than eliminating it.

That cost cannot be improved using only positivity and the rate of one anchor. As an auxiliary all-rank integer array, put a coefficient \(\lfloor e^{nS}\rfloor\) at the nearest lattice point to \(n\gamma\), add vacuum one, and set the other coefficients to zero. If \(\gamma\) lies in the physical support cone, the array has the same cone support and has local lower rate \(S\) at that anchor. Its Gaussian added-one rate at \(\alpha\) is exactly

\[
\max\{0,S-\kappa|\gamma-\alpha|^2\}.
\tag{11}
\]

This array is not the SU(\(N\)) index. It proves sharpness of the attempted positive-kernel inference. Improving (4) for the physical index needs information about actual coefficient mass near the new center, or an additional signed analytic structure, rather than another heat comparison.

Gauge heat filtering does not change this conclusion. It commutes with physical charge weighting and leaves the singlet coefficient unchanged. Its proved exponentially small non-singlet leakage can certify a lower value once that value is obtained for the completed filtered norm, but it cannot move remote charge mass into the shrinking original window without the Gaussian cost above.

## Direct assembly attempt and missing estimate

The specialist route [forbidden-tail-pressure.md](forbidden-tail-pressure.md) tests a macroscopic first-mode term inside the exact forbidden-Schur-tail representation. On an actual two-scalar specialization, that term has a positive quadratic coefficient rate while the completed physical tail is subquadratic. The remaining cycle/source terms cancel it to exponential relative precision. This is a failure of a concrete termwise lower mechanism; the specialization is a support facet and does not refute an interior entropy statement.

The independent [heat certificate analysis](heat-pressure-certificate.md) instead keeps the completed positive heat norms. It identifies the positive amplitude that is still required after non-singlet leakage has been reduced. Its spectral estimates cannot manufacture that amplitude from an unfiltered trace or from the vacuum alone.

To get a positive local benchmark lower rate by the two-time route, one needs completed heat-norm bounds, at arbitrarily large fixed \(\kappa\), of the form

\[
\liminf_N\frac1{2n}\log Z^{\mathrm{heat}}_{N,\kappa,T+\sigma}(\alpha_*)
\ge S_\kappa>0,
\]
\[
\limsup_N\frac1{2n}\log(1+Z^{\mathrm{heat}}_{N,\kappa,T}(\alpha_*))
\le U_\kappa,
\qquad S_\kappa>U_\kappa-\sigma/2,
\qquad \liminf_{\kappa\to\infty}S_\kappa>0.
\tag{12}
\]

The exact certificate would then transfer the lower rate to the actual singlet. Establishing the gravitational lower bound requires the last lower limit to reach \(\pi\sqrt{15}/2\), followed by the separate matching upper bound. The remote-anchor estimate (5) fails the last condition by (8). No completed physical estimate satisfying (12) has been proved in this batch.

The inherited dressed theorem remains valid on its original open region. The new conclusion here is the explicit positive finite-strength benchmark norm bound and the exact limitation of transporting that evidence by charge-heat positivity. No new dressed equality region, finite-benchmark lower window rate, or counterexample is claimed.
