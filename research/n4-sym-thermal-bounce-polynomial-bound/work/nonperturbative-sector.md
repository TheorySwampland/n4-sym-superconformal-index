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

## Next input

An actionable continuation would be a caloron measure with the correct thermal fermion boundary conditions and cubic-operator insertions, together with uniform control of its collective-coordinate integral after the prescribed continuation. A gauge-theory calculation performed only at weak 't Hooft coupling would still need a controlled continuation to $\lambda_N=\sqrt N$. On the string side, the corresponding missing object is a thermal D-instanton insertion in the resummed near-singularity response, not merely its protected low-energy coefficient.

No such control has been obtained in this exploration. The route therefore identifies a possible nonperturbative source of nonuniformity but currently supplies neither a mechanism proving enhancement nor a bound excluding it.
