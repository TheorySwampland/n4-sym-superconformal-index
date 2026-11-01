# Bounce scaling

This route studies what a controlled resolution of the classical bounce would imply for problem #117. It does not establish that the exact SU(N) thermal correlator has such a resolution. The useful conclusion is a conditional quartic growth law, together with a candidate string scale appropriate to a fixed-dimension wave rather than a heavy geodesic.

## Classical input

The arbitrary-mass result in [2603.15598v3](../input/arxiv-2603.15598v3/source/draft.tex), Section 2 and Section 3, supplies the existence and location of the classical retarded bounce. It does not by itself determine its precise pole order. The boundary-limit discussion in Section 3.2 explicitly distinguishes the location of a singularity from the power after holographic renormalization.

For the pole order, the corrected integer-dimension analysis in [2510.20894v2, Section 2.3](../input/arxiv-2510.20894v2/source/sections/blackbranev2.tex) is the relevant additional input. The source's `eq:asymptoticformula` gives

\[
a_{4n}(\Delta)=\frac{\pi}{20}(-4)^n n^{2\Delta-3}
\frac{4^{2\Delta}\Delta^2(\Delta-1)}{\Gamma(2\Delta+3/2)}
\csc(\pi\Delta).
\]

At integer external dimension, pole cancellation between degenerate sectors leaves logarithmic terms. At \(\Delta=3\), the coefficient of the logarithmic OPE term is

\[
-2\operatorname{Res}_{\Delta=3}a_{4n}
=B(-4)^n n^3,
\qquad
B=\frac{4^6\,18}{10\Gamma(15/2)}>0.
\]

This is the residue of the stated large-order approximation, not an exact formula for finite-rank OPE data. Omitting finitely many low orders changes no leading bounce singularity. With

\[
x=-4z^4,
\qquad
\sum_{n\geq1}n^3x^n=\frac{x(1+4x+x^2)}{(1-x)^4},
\]

the normalized logarithmic contribution has the form

\[
H_{\log}(z)\sim B\log z\sum_n n^3x^n.
\]

Since \(x(z_b)=1\) and \(x'(z_b)\ne0\), this gives a fourth-order pole. The logarithm has a nonzero jump under the half-turn that compares the selected branch with the regular branch at \(-z_b\); its jump is \(i\pi\). Thus the vanishing of the generic noninteger prefactor \(e^{-2\pi i\Delta}-1\) at \(\Delta=3\) does not eliminate the resonant contribution. The source independently states a leading order \(2\Delta-2\) pole and exhibits it for \(\Delta=3\), following `eq:ExpansionGFFDelta3ffcorr`.

The regularized sector is not the exact observable. Its singularities cancel against the arc contribution on the physical branch. The preceding calculation fixes the classical scaling that a prospective finite-rank resolution must address; it does not control that resolution.

## Conditional estimate

Here is a sufficient criterion with an explicit tail requirement. Suppose, for the exact selected endpoint and all sufficiently large \(N\), one can prove a representation

\[
H_N^\gamma(z_b)
=R_N+B_N\log_\gamma z_b
\sum_{n\geq1}n^3F_N(n/T_N),
\]

where constants independent of \(N\) obey

\[
|R_N|\leq B_0c_N^u,
\qquad |B_N|\leq A c_N^q,
\qquad 1\leq T_N\leq D c_N^s,
\qquad |F_N(y)|\leq e^{-\eta y},\quad\eta>0.
\]

Then the proposition in #117 holds with

\[
p=\max\{u,q+4s\}.
\]

Indeed, writing \(v=e^{-\eta/T_N}\),

\[
\sum_{n\geq1}n^3e^{-\eta n/T_N}
=\frac{v(1+4v+v^2)}{(1-v)^4}
\leq6\left(1+\frac{T_N}{\eta}\right)^4
\leq6(1+\eta^{-1})^4T_N^4.
\]

The selected logarithm is the fixed number
\(\log_\gamma z_b=-\tfrac12\log2+\tfrac{3\pi i}{4}\), so its modulus changes only the constant. A compactly supported cutoff or another envelope with a uniformly bounded discrete fourth moment gives the same conclusion.

The estimate is a rigorous implication of the displayed hypotheses. None of the representation, envelope, or remainder bounds is currently proved for the exact SYM sequence. In particular, a scale at which gravity perturbation theory ceases to apply supplies none of these bounds. The exact spectrum has anomalous dimensions, sector mixing, and potentially additional saddles. Those effects have to enter the controlled sum or the bounded remainder.

The same issue can be expressed in a frequency representation: if the continued local bounce contribution is an integral with a classical \(\omega^3\) weight, a bound on its rescaled absolute fourth moment suffices. A calculation at fixed spatial momentum does not supply this local representation until the momentum integral is controlled.

## Fixed-dimension string scale

Set the AdS radius and horizon radius to one temporarily. For the planar black-brane metric, write its blackening factor as \(f(r)=r^2-r^{-2}\). A minimally coupled scalar, after \(\phi=r^{-3/2}\psi\), satisfies

\[
-\partial_{r_*}^2\psi+V(r)\psi=\omega^2\psi,
\qquad \frac{dr_*}{dr}=f^{-1},
\]

\[
V=f\left[m^2+\frac{k^2}{r^2}+\frac{3f'}{2r}
+\frac{3f}{4r^2}\right].
\]

Near the singularity,

\[
r_*-r_{*,0}\sim-\frac{r^3}{3},
\qquad
V\sim-\frac9{4r^6}
=-\frac1{4(r_*-r_{*,0})^2}.
\]

Balancing this potential with \(\omega^2\) gives the wave reflection region
\(r\sim\omega^{-1/3}\). The mass term is subleading, including at \(m^2=-3\).

This scaling is also derived directly in [Afkhami-Jeddi, Caron-Huot, Chakravarty and Maloney, 2510.21673v3, Section IV.1, Eq. (15)](https://arxiv.org/html/2510.21673v3#S4.SS1): their variable is \(x=r^3\omega/3\), with fixed-momentum and fixed-mass corrections of orders \(k^2\omega^{-2/3}\) and \(m^2\omega^{-4/3}\). This external source is supplementary evidence for the classical wave scaling, not a finite-coupling bound.

Restore \(\rho=r/r_h\) and dimensionless frequency \(\beta\omega\). Curvature components scale near the singularity as

\[
L^2|\mathrm{Riemann}|\asymp\rho^{-4}.
\]

Using \(\alpha'/L^2=\lambda^{-1/2}\), the dimensional string-curvature criterion gives

\[
\alpha'|\mathrm{Riemann}|\asymp
\lambda^{-1/2}\rho^{-4}\sim1,
\qquad \rho_s\sim\lambda^{-1/8}.
\]

Matching the classical wave reflection region to this radius suggests

\[
\boxed{\beta\omega_s\sim\lambda^{3/8}=N^{3/16}.}
\]

This is an estimate of where the two-derivative approximation loses parametric control. It does not establish the behavior of the full string response. If this scale could be promoted to the cutoff \(T_N\) of the preceding conditional estimate, with \(q=0\) and an adequately bounded remainder, it would suggest

\[
T_N^4\sim N^{3/4}\asymp c_N^{3/8}.
\]

The exponent \(3/8\) is therefore a candidate under additional hypotheses, not a proven exponent or an optimal-exponent prediction. For a local correlator, the wave equation also points to the scaled momentum \(k/\omega^{1/3}\). Uniform control of this variable and of its large-momentum tail is an extra requirement; the fixed-momentum calculation alone does not justify the spatial integral.

## Comparison of scale

The large-mass spacelike geodesic has a turning point \(\rho_t\sim E^{-1}\). Combining it with the same string-curvature radius would instead give

\[
\beta E_s\sim\lambda^{1/8}=N^{1/16}.
\]

Substituting this directly into a fixed-\(\Delta=3\) amplitude estimate mixes two different limits. It is not a competing derivation of the fixed-dimension wave cutoff. Likewise, the source's geodesic pole \((z-z_b)^{-2\Delta}\) belongs to its heavy-probe approximation; the resonant local wave result here has order four.

For dimensional comparison only, \(\ell_{p,5}/L\asymp N^{-2/3}\) and \(\ell_{p,10}/L\asymp N^{-1/4}\). Applying the wave/curvature matching to these lengths gives candidate frequencies of orders \(N\) and \(N^{3/8}\), respectively. Both lie above the string-curvature onset \(N^{3/16}\). This hierarchy is another reason that a five-dimensional pure-gravity cutoff is not automatically the relevant first correction along the specified joint sequence.

## Remaining gap

* The corrected classical input supports quartic, rather than sixth-power, cutoff amplification for the chosen fixed-dimension probe.
* A string-scale matching supplies a plausible power-law onset. It does not prove suppression beyond that onset, bound the sum of all string and loop corrections, or control the selected branch.
* The needed remainder estimate is an estimate after the prescribed continuation, or in a complex sector sufficient to perform that continuation with quantified error. An asymptotic expansion valid only in the physical strip leaves exponentially small terms there uncontrolled at \(z_b\).
* A resummed profile may have Stokes multipliers, displaced singularities, and other saddles. To prove #117 one must bound their contribution at the selected point. A smoothing width alone is insufficient.

The published finite-coupling scenario in [Dodelson, Iossa and Karlsson, 2511.09616](https://arxiv.org/abs/2511.09616) is useful motivation: it exhibits shifted singularities in an SYK example and explicitly lacks a direct worldsheet calculation near the AdS black-hole singularity. It provides no scope-matching bound for the present SYM scalar.

The most concrete continuation of this route is to derive a string reflection problem in the scaling variables \(\omega/\lambda^{3/8}\) and \(k/\omega^{1/3}\), then seek a uniform moment estimate together with a bound on the other sectors. Current evidence does not provide that problem's solution.
