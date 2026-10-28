# Seventh continuation

Date: 2026-10-28. **The universal entropy equality remains unresolved.** This batch evaluates the complete signed index on an explicit antipodal scalar arc and reduces a fixed interior test to a macroscopic Gaussian annulus outside three controlled phase regions. It also sharpens the geometric and flavor content of the retained cohomology. New derivations await independent review.

## Direct coefficient radius

A new coefficient upper bound may use any scalar radius \(r_N=e^{-\delta_N}\to1\). With fixed transverse radius \(t\), the exact Cauchy bound gives
\[
s_\pm(\alpha)\le P_\pm^{(\delta)}(t)
+(-\log t)(\alpha_2+\alpha_3+\alpha_4).
\]
The scalar cost \(\delta_N\alpha_1\) vanishes. Thus \(r_N=e^{-1/\log(N+e)}\) is a legal direct test, and a complete upper bound on one infinite rank subsequence could refute the prescribed liminf equality.

This does not identify the new torus pressure with the old one. The previous pressure-invariance theorem applies only to its narrower regulator regime. The [sharp allowances](../work/scalar-pressure-tolerance.md) remain sufficient tests: full signed pressure below \(0.027\) at \(t=1/4\), or below \(0.003056\) at \(t=2/9\), would give an interior counterexample. Neither full bound has been proved.

## Complete antipodal signed amplitude

The [antipodal theorem](../work/quarter-root-signed-amplitude.md) evaluates the full original index, including macroscopic and rare Gaussian fields. For fixed \(0<t\le1/4\), \(\delta_N\to0\), \(N\delta_N^2\to\infty\), and
\[
x=-e^{-\delta_N+i\eta},\qquad
|\eta|\le\frac9{1600}\delta_N,
\]
it gives, uniformly over every transverse phase and integer rank,
\[
\boxed{
D_N(x)I_N
=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}[1+o(1)].}
\]
Here \(f_m=x^m+(1-x^m)h_m\), \(G=\sum_m(1-x^m)h_m/m\), and \(D_N=\prod_{j=2}^N(1-x^j)\). The leading amplitude is bounded above and away from zero. The index is eventually nonzero throughout the arc, with uniform raw pressure zero.

The proof rebases the entire source to a positive measure at a negative scalar reference and controls every added mode and Gaussian tail. The slow choice \(\delta_N=1/\log(N+e)\) is admissible. The arc shrinks with rank, so this is not a full-circle pressure bound.

## Macroscopic row and phase exclusion

The [complete multirow estimate](../work/multirow-signed-pressure.md) now sums every symmetric degree and source order in the physical actual-\(p\) Macdonald trace. For any selected row family \(\ell(\lambda)\le L\le N\),
\[
\sum_\lambda|d_{N,\lambda}a_\lambda|
\le N!\mathfrak A_t^N e^{C_tL^2},
\qquad
C_t=2\sum_{\substack{m\ge1\\m\ {\rm odd}}}
\frac{3t^m+4t^{2m}+t^{3m}}{m(1-t^m)^3}.
\]
The scalar root denominators cancel before the source bound, and the fermionic contribution is retained. Taking \(L=N\) proves absolute convergence of the full finite-rank physical shape expansion. The full-row cap remains too large to decide the entropy test.

Since \(C_{1/4}<5\), every selected row range \(\ell\le N/14\) has full-phase pressure at most \(5/196\). On the same slow scalar torus, the complete original index on
\[
\mathcal U=\{|\arg u+\arg v|_{\mathbb T}\le1/25\}
\]
has pressure below \(12/625\). Let \(\mathcal A_N\) denote the antipodal arc above. The final exact retained current is
\[
\boxed{\mathbf1_{\mathcal U^c\cap\mathcal A_N^c}
\left(I_N-I_N^{\ell\le\lfloor N/14\rfloor}\right).}
\]
The discarded current has cap \(5/196\), with its overlap controlled by full index minus low rows on the same torus. No row restriction is imposed on a separate Gaussian-field sector.

At the fixed interior dressed charge
\[
\alpha_\star=(1,544/3375,544/3375,0),
\qquad S_\star=8\pi\sqrt2/75,
\]
the discarded coefficient rate lies below gravity by more than \(73/49000\). The full four-charge Gaussian transfer preserves a strict gap for \(\kappa\ge1024\). Thus the equality test is unchanged after retaining only the stated high-row phase complement. That complete signed complement remains unevaluated.

At \(t=2/9\), the same all-degree theorem also bounds the whole row range \(\ell\le N/40\) by pressure \(1/400\), below its conditional allowance.

The [radial addendum](../work/multirow-radial-comparison.md) shows why retaining slow damping in the same positive alphabet estimate does not close the remaining rows. That completed artificial comparison has lower pressure at least \(65/54\) at \(1/4\) and \(319/343\) at \(2/9\), even at the slow legal radius. The exact rank multipliers themselves have only logarithmic cost, but replacing them by one does not remove the source error. These are limitations of that positive comparison, with no physical signed-pressure lower bound.

## Nonzero central Gaussian amplitude

On the same slow torus, the [Gaussian boundary theorem](../work/gaussian-boundary-pressure.md) restricts the complete canonical source on its original Gaussian cycle to
\[
W_s=\sum_m(e^{sm}+1)\sqrt{|h_m|}|Z_m|
\le\frac{N}{64\log^2(N+e)},\qquad s=\tfrac12\log2.
\]
Uniformly over every physical phase at each fixed \(0<t\le1/4\), its actual signed amplitude is
\[
\boxed{
D_N(x)I_N^{\rm cen}
=e^{-G}\prod_{m\ge1}(1-h_m)^{-1}
+O(e^{-cN/\log(N+e)}).}
\]
The leading factor is uniformly bounded above and away from zero. The proof retains all modes and the SU factor, and extracts the fixed rank before Gaussian averaging. This central sector has zero quadratic pressure. The full index's complement can still dominate or cancel it.

## Complete macroscopic Gaussian annulus

A separate estimate uses the unweighted norm
\[
W_0=\sum_m\sqrt{|h_m|/m}\,|Z_m|,
\]
which is distinct from \(W_s\). The [complete annulus theorem](../work/gaussian-connected-resummation.md) proves, uniformly over all phases at \(t\le1/4\),
\[
\limsup_N N^{-2}\log\|I_N^{W_0\ge10N}\|_\infty
\le-\frac{15}{2},
\qquad
\limsup_N N^{-2}\log\|I_N^{W_0\le\epsilon N}\|_\infty
\le3\epsilon.
\]
Every mode and the original conditional signed gauge integral are included.

If \(P_N^{\rm ann,\epsilon}\) is the added-one pressure of the actual annulus \(\epsilon N<W_0<10N\), then
\[
|P_N-P_N^{\rm ann,\epsilon}|\le3\epsilon+o(1).
\]
It recovers both full-index pressure limits on the chosen torus after the rank limit and then \(\epsilon\downarrow0\). For the direct test at \(1/4\), choosing \(\epsilon=1/200\) places the inner error below \(0.027\); at \(2/9\), \(\epsilon=1/2000\) places it below \(0.003056\). A suitable signed bound for the retained annulus would suffice. None is supplied by the central-amplitude theorem.

The [exact phase-overlap theorem](../work/gaussian-phase-remainder.md) sharpens this target at \(t=1/4\), \(\epsilon=1/200\). Retain the annulus only outside
\[
\mathcal C_N=
\mathcal U\cup\{|\arg x|_{\mathbb T}\le1/200\}\cup\mathcal A_N.
\]
The error is the full index on \(\mathcal C_N\), plus the inner and outer Gaussian pieces on its complement. Its raw cap is \(12/625\).

At \(\alpha_\star=(1,544/3375,544/3375,0)\), this error lies below gravity by more than \(39/5000\). Its entire four-charge Gaussian gap is greater than \(621/320000\) for \(\kappa\ge256\). Both original local-rate equality tests are therefore equivalent to those for this one signed annulus outside the three phase regions.

The overlap is proved on a common torus, with the field event's phase dependence retained. This remainder has no Macdonald row cutoff. Its full signed value remains unknown at the remaining complex scalar phases.

On the antipodal arc, a separate [signed-tail consequence](../work/large-field-signed-trace.md) is stronger: the complete original complement of the weighted central field is \(O(e^{-cN/\log N})\). It follows by subtracting two complete amplitudes. It does not bound absolute Gaussian mass or an arbitrary smaller field subannulus.

## Full nilpotent slice image

The [nilpotent restriction theorem](../work/nilpotent-collision-pressure.md) constructs actual maps from the original invariant cohomology to complete unprojected Slodowy-slice complexes. For Jordan type \(\lambda\),
\[
c_\lambda=\sum_j(\lambda'_j)^2-1
\]
is the traceless centralizer dimension. The maps preserve the original four integer charges through compensated inner gauge conjugation.

The complete common image for \(c_\lambda=o(N^2/\log N)\) has zero local and full Gaussian rate, including every scalar normal order. This includes principal nilpotent slices. Flavor-invariant saturation costs only a proved polynomial factor.

Separately, fibre evaluation at \(c_\lambda\le N^2/10\) has benchmark local cap below \(6.05\) and full Gaussian cap below \(6.073\) for \(\kappa\ge16\). Intersecting the two actual kernels with the sixth-batch collision/normal/high-depth subspace leaves the same discarded-error caps:
\[
\text{local}<6.071,\qquad
\text{complete Gaussian}<6.082\quad(\kappa\ge16).
\]
The quotient injection proves compatibility; the retained signed entropy is still unknown.

An explicit local Euler factor is obtained for each whole unprojected slice. It is not the signed character of the restriction image, nor an original-index orbit contribution. Global gauge descent has a varying stabilizer and an unresolved charge-completion issue. The new quotient has not been shown nonzero on the previously retained collision torsion.

## Same-charge parity overlap

The [collision-parity theorem](../work/collision-parity-pressure.md) proves that the actual sixth-batch collision/normal/high-depth remainder is not parity pure. At a sufficiently large inherited ordinary-core center, one identical rectangular flavor label and original four-charge value has
\[
b_N,f_N\ge cN^{-9}e^{(N^2-1)S_0}.
\]
Here \(b_N,f_N\) are its surviving even and odd dimensions. The amount canceled in the Euler difference is therefore at least \(2cN^{-9}e^{(N^2-1)S_0}\).

The proof combines finite opposite-sign offsets of the inherited full rectangular amplitude with new algebraic injectivity of both holomorphic translations. It aligns the classes at exactly the same charge and flavor label. This proves exponential absolute cancellation, with no proved gap between unsigned and signed entropy exponents.

The same populations survive intersection with the flavor-saturated complete nilpotent-slice kernel at centralizer dimension \(o(N^2/\log N)\): its quotient removes only \(\exp[o(N^2)]\) ordinary dimensions. This uses quotient comparison after charge alignment, without assuming translations preserve that kernel. The separate fixed-fraction fibre kernel is not included.

Macroscopic translations also produce explicit signed subspaces of rate \(S_0\) at angular-dressed densities. Their complements remain uncontrolled, so they give no full-index lower bound there.

A separate odd-module construction identifies an exactly canceling finite subquotient of the collision/normal space and expresses the remaining signed character through scalar-divisor subquotients. Their entropy is still unknown.

## Completed angular fibre obstruction

The [small-charge contour theorem](../work/small-charge-contour.md) evaluates the full signed angular \(p\)-period at explicit charge-matched gauge densities outside the removed flavor tube. Its unique nondegenerate saddle has a nonzero relative amplitude, with the complete physical source and SU normalization.

For every scalar approach \(r_N\to1\), taking gauge total variation after this angular integral has lower rates
\[
E_{2/9}=\frac{805}{17424},
\qquad
E_{1/4}=\frac{5539985177}{39682890675}.
\]
After the electric Cauchy weight, both estimators exceed the actual gravitational values at the two small-charge targets. Arbitrary homologous \(p\)-only contour changes cannot remove this obstruction if gauge modulus is taken afterward.

The same configurations are strict local minima in all three transverse radial directions. Their exact charge-response flow is stationary. These are limitations of specified estimates, not lower bounds on the index or its coefficients.

A finite common-radius move to \(3/4\) takes each fixed witness below gravity. Coupled gauge/electric cancellation and a finite radial construction remain possible; the full complementary domain and transition regions remain uncontrolled.

## Full-circle source cover and canonical gap

The [rational-cycle theorem](../work/rational-jet-pressure.md) now controls its complete intermediate source expression on the entire scalar circle. The natural \(1/d\) root of its relative Hardy-boundary determinant is
\[
\mathcal C_d
=\exp\left[\sum_m
\left(1-\frac1d\sum_{j=0}^{d-1}x^{-jm}\right)h_m|\xi_m|^2\right].
\]
Its complete Gaussian value is an explicit convergent product. Physical accretivity gives a uniform \(L^p\) margin for \(d(\delta+|\eta|)\) small.

Choosing \(Q=\lceil\delta^{-1/3}\rceil\), Dirichlet approximation supplies every scalar phase with a root denominator \(d\le Q\) and displacement \(|\eta|\le2\pi/(dQ)\). The complete orbital field \(Y_d\) has variance scale \(B_d^2=O_t(\delta^{1/3})\). Consequently, for each fixed \(c\),
\[
\sup_{\text{all phases}}
\mathbb E[|\mathcal C_d|e^{cNY_d}]
\le K_t e^{K_{t,c}N^2\delta^{1/3}}.
\]
This has zero quadratic upper pressure at \(\delta_N=1/\log N\). The arithmetic cover and full-source integrability are complete for this expression.

The same source theorem also permits the larger positive envelopes obtained by replacing each quadratic coefficient \(a_m\) by \([\operatorname{Re}a_m]_+\), or by \((|a_m|+\operatorname{Re}a_m)/2\). Their Gaussian precision remains uniformly positive. Thus the comparison need not demand the negative quadratic decay of \(|\mathcal C_d|\).

No comparison with the original canonical coefficient is proved uniformly over that full circle. The cycle identity controls a product of rotated grand determinants, while the needed single coefficient retains a resolvent-weighted boundary. Thus this full-circle source cover is not a full-index phase cover.

The [canonical vacuum identity](../work/quarter-root-signed-amplitude.md) independently gives polynomial extraction cost on the entire scalar circle: \(O(N^{1/4})\) at \(\delta_N=N^{-1/2}\), or \(O(\sqrt{\log N})\) at the slow radius. This removes a vacuum cost but does not control the field-dependent factor. The former radius does not satisfy the stronger antipodal-amplitude hypothesis \(N\delta_N^2\to\infty\).

An unrooted boundary substitute fails at a physical quarter-root point: \(4\operatorname{Re}h_1=88/85>1\), so its absolute Gaussian integral diverges. The original finite-rank canonical integral remains convergent. This is a limitation of the majorant, not a signed pressure lower bound.

## Signed unequal-flavor amplitude

The [unequal-flavor theorem](../work/unequal-flavor-signed-asymptotic.md) evaluates a macroscopic nonrectangular family in the inherited high-density ordinary-onset and scalar-dressed region. For sufficiently large fixed \(s\), put
\[
B=(s^3-s)/2,\quad a_0=s^3/2,\quad
S_0=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)}.
\]
At onset, one of two neighboring first-row lengths has actual signed multiplicity of size
\[
N^{-5}e^{(N^2-1)S_0}
\]
up to positive constants. Beyond onset, a complete scalar-root filter gives a window witness of size
\[
c_{s,d}N^{-4}e^{((N-d)^2-1)S_0}.
\]
Both local multiplicity rates equal \(S_0\) at \((a_0+a,B,B,0)\), \(a>0\). The new Weyl Gaussian moment is nonzero; the filter retains the full signed polynomial part and all other roots.

The signed full-contour input and its charge region are inherited. This is a new representation asymptotic, with no enlargement of the established original-index equality region. The finite benchmark \(s=2\), \(B=3\), is not covered.

The [long-row theorem](../work/long-row-character-asymptotic.md) also gives an exact diagnostic: the eventual quasipolynomial for \(m_N((k+L,k,k),v)\) begins at
\[
L=N(2k+v)-\frac{N(N+1)}2+2.
\]
This is cubic at macroscopic \(k,v\). It excludes an exact early-stabilization shortcut, while leaving approximate quadratic-scale entropy behavior open. The [finite winding representation](../work/unequal-flavor-determinant.md) retains a signed packet whose length can still be order \(N^2\). Its fixed-jet failure at one central gauge point is not a gauge-integrated entropy bound.

## Modular cycle and completed contact

The [modular theorem](../work/modular-signed-pressure.md) keeps the exact SU anomaly and the complete transformed residual. On a physical positive-scalar-root slice, integer electric lift changes preserve every fugacity and dual nome but change the residual's ordinary logarithmic rate to
\[
(16\ell^2-1)C(\beta),\qquad
C(\beta)=\frac{\pi^4}{4\beta(\beta^2+\pi^2)}>1.
\]
The anomaly cancels this rate in the full index. Small transformed nomes alone therefore do not justify discarding the residual.

There is also an evaluated complete deformation. At \(x_N=e^{-\kappa/N^2}\), moving \(k\) gauge circles to radius \(\sqrt t\) gives
\[
\frac{I_N^{(k,\sqrt t)}}{I_N^{\rm sc}}
=e^{\kappa k(N-k)/(2N^2)}+O(N^{-1}),
\]
uniformly in \(k\) and every transverse phase. The inward signed contact sum is exactly the difference from the original cycle, with leading relative coefficient \(1-e^{\kappa\lambda(1-\lambda)/2}\) when \(k/N\to\lambda\in(0,1)\). This evaluates the completed signed contact sum; it does not bound the total variation of all separately expanded higher contacts.

These results remain near the positive scalar root. The transformed paths are correlated original-cycle images, with transition factors. No independent dual-torus replacement, complete nontrivial-phase estimate, or new coefficient rate is proved.

## Physical canonical comparison

The [canonical-cycle theorem](../work/canonical-cycle-comparison.md) tests the missing transfer directly. Both the raw rooted-boundary modulus and its clipped positive-real quadratic version fail as pointwise upper factors for the actual canonical coefficient, even after a fixed linear orbital-bulk cost and a subquadratic prefactor.

The witnesses are legal physical antipodal families with fields inside \(\epsilon N<W_0<10N\). Their separation is quadratic in rank. The proof uses exact characteristic or moment transforms and Poisson inequalities, with all physical modes and SU factors retained.

These fieldwise failures do not lower-bound the Gaussian-averaged index: no quadratic-scale lower probability of the witness neighborhoods is claimed. They also leave the larger half-variance envelope open.

At the antipodal scalar itself, that larger budget does give the actual all-field inequality
\[
|F_N(-r;\xi)|
\le(1+r)\exp\left[
\sum_m\frac{|h_m|+\operatorname{Re}h_m}{2}|\xi_m|^2
\right].
\]
The complete Gaussian average is uniformly bounded in all transverse phases. A further exact estimate matches the phase-cover object itself:
\[
|F_N(-r;\xi)|\le(1+r)\mathcal M_2(-r;\xi)e^{NY_2}.
\]
It retains every resonant mode. This closes the specified two-cycle comparison at the negative real center, including the macroscopic field region. The general complex-scalar comparison remains unproved.

## Large-field contraction limit

The [fermion auxiliary](../work/large-field-fermion-bound.md) proves that the full boundary commutator is a positive contraction whenever every active \(h_m\le0\) is real, at arbitrary field size. The actual canonical kernel still contains a triangular factor. An exact one-mode coefficient grows with the field despite the contraction, so a field-independent transfer to the full kernel fails.

This preserves a useful source-sign structure but gives no bound for the macroscopic physical Gaussian annulus. It also does not establish positive index pressure.

The [occupation-current auxiliary](../work/large-field-signed-trace.md) also obtains rank-independent commutator and energy bounds at arbitrary field size, with the favorable half-variance in the Hermitian current. The remaining step is its transfer through the ordered complex thermal trace. A positive energy completion loses the necessary Gaussian margin.

## Remaining target

All nine original packages, the added canonical-cycle package, both auxiliaries, and the saved compatibility addenda are included. The strongest remaining small-charge target is the actual signed macroscopic annulus outside the three controlled phase regions. Its Gaussian budget is available; the general complex-scalar canonical or integrated estimate is missing.

The complete benchmark upper cap remains below \(8.133312\), with required value \(S_*=\pi\sqrt{15}/2\). No new benchmark lower rate, enlarged original-index equality region, or interior counterexample is established. The [source record](../work/seventh-source.md) records exact dependencies and error constants. No proof review, numerical rerun, main-report edit, or commit was performed by this synthesis.
