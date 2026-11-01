# Nonperturbative sector

## Status

This route has not supplied a proof or counterexample for [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). It identifies the relevant exponential scale and separates actual SYM instantons from several nearby but different uses of the word “instanton.” Known protected low-energy coefficients remain exponentially suppressed along the chosen sequence. No uniform bound for their contribution to the specified thermal continuation follows.

The subsequent [thermal caloron insertion](caloron-insertion.md) gives the exact thermal kinetic zero-mode count and a fixed-modulus leading scalar-exchange integrand for this cubic probe, including all four equally leading Wick/profile terms and the partition-function subtraction. Its Grassmann overlap and collective-coordinate integral remain unevaluated; no vanishing selection rule or nonzero correction is claimed.

## Classical action

For an integer-charge Euclidean Yang–Mills instanton, the classical action is

\[
S_k=\frac{8\pi^2|k|}{g_{\mathrm{YM}}^2}
=8\pi^2|k|\sqrt N.
\]

The same exponent follows from the D(-1)-brane action $2\pi|k|/g_s$, using the dictionary supplied in the problem. Therefore the semiclassical weight is

\[
e^{-S_k}=e^{-8\pi^2|k|\sqrt N}.
\]

This is smaller than every inverse power of $N$. It is the action factor, not a proved estimate for the complete thermal $k$-sector. Fluctuation determinants, collective-coordinate integrals, operator insertions, normalization by the thermal partition function, and sums over sectors still have to be controlled. The real-field topological lower bound on the Euclidean gauge action does not bound an analytically continued operator insertion. Small $g_{\mathrm{YM}}^2$ also does not make a semiclassical expansion uniform in rank when $\lambda=g_{\mathrm{YM}}^2N=\sqrt N$ is large.

The coupling-dependent action factor itself is independent of the insertion time. Continuing $z$ does not simply change the sign of $S_k$. Any enhancement must come from the continued coefficient or from a nonuniform rearrangement of the full expansion.

## A controlled coefficient benchmark

Known protected type-IIB low-energy interactions provide an example in which all instanton charges can be bounded. Set

\[
y_N=\operatorname{Im}\tau_N=4\pi\sqrt N.
\]

For a fixed Eisenstein index $s>1$, its nonzero Fourier coefficient is proportional to

\[
\mathcal F_k(s,y)
\propto |k|^{s-1/2}\sigma_{1-2s}(|k|)
\sqrt y\,K_{s-1/2}(2\pi|k|y),
\qquad k\ne0.
\]

The formula and its relation to $R^4$ and $D^4R^4$ coefficients are given in [Chester et al., 1912.13365v2, Appendix A, equations (A.7)–(A.9)](https://arxiv.org/html/1912.13365v2#A1). Overall conventions for the Eisenstein series are immaterial here.

For fixed $s$, the standard Bessel estimate gives $K_{s-1/2}(x)\leq C_s x^{-1/2}e^{-x}$ for $x$ above any fixed positive lower cutoff. Also

\[
\sigma_{1-2s}(k)\leq\sum_{d=1}^k1=k
\]

for $s>1$; this elementary bound suffices without optimizing the divisor sum. Consequently, for all $N\geq3$,

\[
|\mathcal F_k(s,y_N)|
\leq C_s'|k|^s e^{-8\pi^2|k|\sqrt N},
\]

and

\[
\sum_{k\ne0}|\mathcal F_k(s,y_N)|
=O_s(e^{-8\pi^2\sqrt N}).
\]

The last step follows by factoring out the $|k|=1$ exponential and bounding the remaining polynomially weighted geometric series uniformly for $N\geq3$. Multiplying by any fixed power of $N$ or $\lambda_N$ preserves suppression beyond every inverse power of $N$.

This is a complete elementary estimate for these modular coefficient functions. It is **not** an estimate for the ordinary thermal scalar correlator. Their low-energy derivative expansion need not be uniform at the bounce, and a finite number of protected couplings does not control the entire string response. The source's integrated vacuum correlator also differs from the thermal observable and its rank/coupling limit.

## What a sector bound would require

Suppose a justified, convergent decomposition of the nonperturbative endpoint contribution were available in the form

\[
\Delta H_N^\gamma(z_b)
=\sum_{k\geq1}e^{-A k\sqrt N}F_{k,N}^\gamma(z_b),
\qquad A=8\pi^2.
\]

If constants $C,p,m$ and $b<A$, independent of $N$ and $k$, obeyed

\[
|F_{k,N}^\gamma(z_b)|
\leq Cc_N^p(1+k)^m e^{b k\sqrt N},
\]

then an absolute sum would give

\[
|\Delta H_N^\gamma(z_b)|
=O\!\left(c_N^p e^{-(A-b)\sqrt N}\right).
\]

Thus exponentially small instanton factors would be harmless if one could prove that their continued prefactors grow more slowly than the action suppression. The displayed decomposition and prefactor estimate are additional hypotheses, not known properties of the target correlator.

Conversely, a potential enhancement in a formal sector does not prove a negative answer. One would need an exact contribution large enough to survive the other sectors, with a quantitative remainder or lower bound for the full correlator. The [positive spectral construction](spectral-obstruction.md) demonstrates why physical-strip suppression alone cannot supply either requirement; it does not identify those model terms with instantons in SYM.

## Literature scope

| Primary source | Actual object | Relevance to the target |
| --- | --- | --- |
| [Dodelson et al., *A thermal product formula*, 2304.12339v2, final discussion](https://arxiv.org/html/2304.12339v2#S12) | Thermal product representation and classical holographic examples | The final discussion explicitly proposes computing the first weak-coupling N=4 thermal two-point instanton correction as future work. This is evidence about that source's scope, not a comprehensive current no-result theorem. |
| [Dodelson et al., *Holographic thermal correlators from supersymmetric instantons*, 2206.07720](https://arxiv.org/html/2206.07720) | An auxiliary N=2 SU(2), four-flavor Nekrasov–Shatashvili partition function solves the classical AdS-Schwarzschild Heun connection problem | The auxiliary instantons do not supply physical finite-rank N=4 instanton corrections. Exactness refers to the classical wave-equation connection problem. |
| [Li and Lin, *D-instantons in real time dynamics*, 1711.06365v2, sections 2–3](https://arxiv.org/html/1711.06365v2#S2) | Metric, dilaton, and axion fluctuations in a smeared D3–D(-1) background with prescribed density and condensate | The state, operators, and spatially homogeneous fluctuation sector differ from the zero-source local cubic-scalar correlator. It is not a scope-matching bound. |
| [Rey and Hikida, hep-th/0507082v2](https://arxiv.org/html/hep-th/0507082v2) | An information metric on caloron moduli space, extracted using nonlocal observables at weak 't Hooft coupling | A black-hole-like moduli-space metric does not determine the thermal correlator in problem 117. |

The targeted search located no formula for the physical one-instanton contribution to this particular $O_N$ two-point function in the specified ordinary Gibbs state. This is a limited search result. It should not be strengthened into an assertion that no such calculation exists anywhere.

## Concrete thermal calculation

The subsequent [caloron calculation](caloron-insertion.md) constructs the correct antiperiodic kinetic-mode saturation prescription and all four leading Wick/profile terms. The classical core quartic, its periodic action transfer, spectator quartic, and spectator Gram factors are now explicit. Combining the one-loop determinant with spectator saturation gives the [real-size rate](caloron-determinant.md)

\[
W_N(y)=(1+2y)^{2N}e^{-4Ny},\qquad
y=(\pi\rho/\beta)^2,
\]

up to the displayed rank-independent factors. It decreases on real $y\geq0$, but this fact alone controls no continued moduli contour.

Two [exact contour models](caloron-contour.md), including an [HS-periodic denominator model](caloron-hs-contour.md), now exhibit the missing mechanism explicitly. Their inherited monodromy contains a residue cycle on which $W_N$ grows exponentially. The rates at the selected endpoint are

\[
\kappa_{\rm BPST}=\log(1+\pi^4/16),
\qquad
\kappa_{\rm HS}=2+2\log\sinh(\pi/2)>0.
\]

Both model principal endpoint values stay bounded; the prescribed continuation supplies the extra contribution. These calculations retain genuine instanton-profile denominators and the computed rank weight, but do not supply the complete SYM numerator, screening, measure, or coupling remainder.

Even within this model, restoring the classical action gives an exponent $N[\kappa-8\pi^2/\lambda]$. It is negative at sufficiently weak fixed 't Hooft coupling. Substituting $\lambda_N=\sqrt N$ into the weak-coupling weight would formally reverse that comparison, but the weak-coupling approximation is then uncontrolled. This substitution is not a counterexample.

There is a concrete strong-coupling check against that extrapolation. The [leading corrected D-instanton probe potential](caloron-strong-coupling.md) is

\[
\Delta S_{D(-1)}
=\frac{45\pi^2\zeta(3)}8 N\lambda^{-5/2}
\left(w+\frac{w^2}{2}+\frac{w^3}{3}\right)
\]

at the displayed string-correction order. It is $O(N^{-1/4})$ along the specified sequence on every fixed compact complex $w$-domain. Its leading small-size coefficient follows from the thermal marginal one-point function and reproduces the weak $4N(\pi\rho T)^4$ coefficient when the known weak free energy is inserted. This matching is not an all-coupling protection theorem for the fixed-size instanton measure. The corrected probe potential, the one-loop caloron weight, and the full thermal insertion remain distinct objects.

## Next input

The actionable continuation is to complete the actual thermal cubic numerator and its required infrared resummation, then determine the inherited collective-coordinate cycle and possible cancellation of its residues. The [contracted scalar channel](caloron-contracted.md) supplies one explicit thermal numerator, but not the complete sum. A gauge-theory calculation performed only at weak 't Hooft coupling still needs a controlled continuation to $\lambda_N=\sqrt N$. On the string side, the corresponding missing object is a thermal D-instanton insertion in the resummed near-singularity response, including its measure and vertex rather than only the leading probe potential.

No such full control has been obtained. The route now has explicit classical lifting, a one-loop rank rate, actual insertion components, and a proved amplification mechanism in the stated contour models. It still supplies neither enhancement nor an upper bound for the complete observable in the prescribed SYM sequence.
