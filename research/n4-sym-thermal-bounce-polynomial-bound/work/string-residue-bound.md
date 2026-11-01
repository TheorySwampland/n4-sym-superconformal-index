# String residue and thermal source bound

The tree-level Virasoro–Shapiro residue gives a genuine bound on a complete coupling-weighted string level, including its spin sum and degeneracy. It can therefore replace the separate Hagedorn counting assumption in the [earlier heavy-string estimate](heavy-string-ope.md). At quadratic order in curvature, the same residue data also controls an actual massive-scalar thermal source. The remaining obstacle can be stated more sharply: higher-curvature source coefficients contribute without a small-$\lambda^{-1}$ hierarchy at string mass, and their norm is not fixed by the four-massless-string amplitude.

All string statements here are planar/tree-level or explicitly restricted bulk-model statements. No estimate of complete exact finite-rank resonant packets has been established. In particular, this note does not resolve [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md).

The follow-up [first-massive calculation](first-massive-source.md) evaluates new five-point data and identifies a field-redefinition-invariant radial response. The [resonant-transfer theorem](resonant-transfer.md) separately controls complete Hermitian block propagation without inverse internal gaps once its physical coupling and source norms are known.

## Complete level weight

Use the reduced type-II amplitude and five-dimensional partial-wave normalization of [Alday–Hansen–Silva, arXiv:2303.08834v2, §3, equations (35)–(38)](https://arxiv.org/html/2303.08834v2#S3). At string mass level $n\geq1$,

\[
R_n(T)=\frac{(T+1)_{n-1}^2}{\Gamma(n+1)^2}
=\sum_{\substack{0\leq\ell\leq2n-2\\\ell\ {m even}}}
a_{n\ell}\frac{\ell+1}{2^\ell}
{}_2F_1\left(-\ell,\ell+2;\frac32;-\frac Tn\right).
\tag{1}
\]

The partial-wave coefficients are nonnegative. This is the physical residue positivity of the unitary tree amplitude; a direct treatment in spacetime dimension at most six is [Arkani-Hamed et al., arXiv:2201.11575](https://arxiv.org/abs/2201.11575). Define

\[
f_{n\ell}=n^2\frac{\ell+1}{2^\ell}a_{n\ell}\geq0.
\]

Setting $T=0$ in (1) proves the all-level identity

\[
\boxed{\sum_\ell f_{n\ell}=1.}
\tag{2}
\]

The sum over degenerate species has already been performed in each $a_{n\ell}$. Thus (2) is stronger for this purpose than a count of string states: exponentially many weakly coupled species do not introduce a separate Hagedorn factor into this weighted norm. It does not assert that the thermal overlaps themselves obey that norm.

Spin moments can also be controlled. Differentiating (1) at $T=0$, and using $R_n'(0)/R_n(0)=2H_{n-1}$, gives

\[
\sum_\ell f_{n\ell}\ell(\ell+2)=3nH_{n-1},
\tag{3}
\]

where $H_0=0$. More crudely, every fixed polynomial spin weight is bounded using $\ell\leq2n-2$ and (2). This controls finite-degree tensor or descendant factors. It does not justify an arbitrary analytic continuation in the angular scattering variable, or an uncontrolled exponential spin weight.

## Probe and two-graviton source

The leading flat-space vacuum coupling directions are particularly simple for the chosen probe. In the singlet channel, the formula in [Alday–Hansen–Silva, §4, equations (57)–(63)](https://arxiv.org/html/2303.08834v2#S4) implies, for every species index $I$ at a fixed massive level and spin,

\[
C_{33}^{I}=-\frac{\Delta^2}{8}C_{22}^{I}
\tag{4}
\]

at the order considered there. Both vectors are parallel to the same unit vector in the degenerate species space. Equation (4) follows from $S_{110}=S_{000}=\pi^3$, the external Gamma factors, and the sign change of the sine denominator under $p_1+p_2:4\mapsto6$. The common suppressed factor $c^{-1/2}$ cancels in this ratio. Corrections to the flat-space approximation can break this simple proportionality.

There is a concrete thermal use of the two-graviton coupling for scalar states. A parity-even scalar $\Phi_I$ has a unique conserved vacuum $\langle TT\mathcal O_I\rangle$ structure represented by a cubic vertex $\alpha_{1,I}\Phi_I W^2$. The relation, including the nontrivial Gamma normalization between a bulk coefficient and the boundary three-point function, is given in [Meltzer–Perlmutter, arXiv:1712.04861v2, §4.2, equations (4.14)–(4.17)](https://arxiv.org/html/1712.04861v2#S4.SS2).

In the model retaining that source and the quadratic scalar wave operator on the classical black brane,

\[
b_I^{(2)}=K_1(\Delta)\alpha_{1,I}.
\]

Hence a degenerate scalar level contributes

\[
\sum_I C_{33,I}b_I^{(2)}z_b^\Delta
=K_1(\Delta)z_b^\Delta\sum_I C_{33,I}\alpha_{1,I},
\]

\[
\left|\sum_I C_{33,I}b_I^{(2)}z_b^\Delta\right|
\leq |K_1(\Delta)z_b^\Delta|
\left(\sum_I|C_{33,I}|^2\right)^{1/2}
\left(\sum_I|\alpha_{1,I}|^2\right)^{1/2}.
\tag{5}
\]

The first norm is a vacuum OPE residue. The second is extracted from the scalar projection of the four-graviton residue after dividing out its fixed kinematic tensor and mass powers. This is a bound involving the actual quadratic-curvature thermal coupling, not an identification of a thermal one-point function with a vacuum OPE coefficient. The bulk-to-boundary Gamma conversion must be retained; dropping it would change the exponential estimate. Supersymmetry relates the stress-multiplet component vertices, but ordinary thermal expectation values are still not vacuum superblock weights.

For higher spin, analogous on-shell residue norms exist, and (2) controls their reduced weighted sum. Their tensor-valued black-brane response kernels have not been bounded here. Equation (5) is the scalar statement, not an all-spin thermal theorem.

## A concrete higher-curvature datum

Consider the restricted source family

\[
S\supset\sum_{p\geq1}\alpha_{p,I}\Phi_I(W^2)^p.
\]

Let $L$ be the AdS radius, $w=(z/z_0)^4$, and $h=\Delta/4$. On the planar AdS$_5$ black brane, $W^2=72L^{-4}w^2$. Solving the sourced scalar radial equation with a regular horizon gives the normalizable coefficient

\[
c_h^{(p)}=-K_p\frac{\Gamma(h)^2}{\Gamma(2h)}
\frac{\Gamma(2p-h)\Gamma(h+2p-1)}{\Gamma(2p)^2},
\qquad
K_p=\frac{\alpha_pL^2}{16}\left(\frac{72}{L^4}\right)^p.
\tag{6}
\]

This is the source-power solution described by [Berenstein–Mancilla, arXiv:2211.05144, equations (43)–(49)](https://arxiv.org/html/2211.05144#S3). Temperature and unit-operator normalization factors are common to the different $p$ at fixed $\Delta$ and cancel in their ratio. Gamma recurrence yields the exact meromorphic identity

\[
\frac{c_h^{(p)}}{c_h^{(1)}}
=\frac{\alpha_p}{\alpha_1}
\left(\frac{72}{L^4}\right)^{p-1}
\frac{(2-h)_{2p-2}(h+1)_{2p-2}}{[(2p-1)!]^2}.
\tag{7}
\]

In particular,

\[
\frac{c_h^{(2)}}{c_h^{(1)}}
=\frac{2\alpha_2}{\alpha_1L^4}
(2-h)(3-h)(h+1)(h+2).
\tag{8}
\]

If $\alpha_2/\alpha_1=a_{2,n}\alpha'^2$ and $\Delta_n\sim2\sqrt n\lambda^{1/4}$, then the leading ratio in (8) is $a_{2,n}n^2/8$. It is not suppressed by large $\lambda$. The five-point vertex $\Phi(W^2)^2$ starts with one massive field and four gravitons; it is absent from the four-massless-string residue that fixes $\Phi hh$. This identifies a missing tree-level thermal source datum, rather than a loop correction that could be discarded by $g_s\to0$.

This is not a claim that $\alpha_2$ is freely adjustable in complete type-IIB string theory. The complete theory fixes it, can relate it to other vertices, and may require additional tensor and derivative terms. The point is that the specified four-point residue alone does not determine the required thermal source sum.

## A uniform scalar-source envelope

There is a useful sufficient bound on this whole source family. Suppose at level $n$

\[
\frac{\alpha_p}{\alpha_1}=\alpha'^{2p-2}a_{p,n},
\qquad |a_{p,n}|\leq A_n B^{p-1}
\tag{9}
\]

with $B$ independent of $n$ and $\lambda$. For a degenerate collection, the same proof applies to the norm bound $\|\boldsymbol\alpha_p\|\leq A_n B^{p-1}\alpha'^{2p-2}\|\boldsymbol\alpha_1\|$; no alignment of the higher source vectors is required after Cauchy–Schwarz.

Set $\Lambda=\lambda^{1/4}$, $x=\sqrt{72B}/\Lambda^2$, and $m=2p-2$. For real $h>0$, the two Pochhammer factors in (7) have absolute product at most $(h+2)_m^2$. Replacing $(m+1)!$ by the smaller $m!$, summing also over odd $m$, and squaring the positive binomial series gives

\[
\sum_{p\geq1}\left|\frac{c_h^{(p)}}{c_h^{(1)}}\right|
\leq A_n\sum_{m\geq0}\left[\frac{(h+2)_m}{m!}\right]^2x^m
\leq A_n(1-\sqrt x)^{-2(h+2)},
\qquad x<1.
\tag{10}
\]

Write $b=(72B)^{1/4}$. For $\Lambda\geq2b$ and $h\simeq\Lambda\sqrt n/2$, (10) is bounded by $A_n\exp[C_B\sqrt n+C_B]$, with a constant independent of level and rank within this mass model. It does not cost $\exp[O(\Lambda\sqrt n)]$. Thus a geometric higher-source norm estimate of the form (9), with $A_n$ polynomial in $n$, would preserve the favorable $e^{-2\kappa\Lambda\sqrt n}$ envelope, $\kappa=\log(4/\pi)>0$.

Together with (2), a complete level contribution bounded by

\[
Cc_N^q(1+n)^s f_{n\ell}
e^{-(2\kappa\Lambda-C_B)\sqrt n}
\]

has a summable level and spin sum, of order $c_N^q e^{-2\kappa\Lambda+C_B}$ up to a rank-independent constant for sufficiently large $\Lambda$. One can group $m^2\leq n<(m+1)^2$ to bound the resulting polynomially weighted geometric series. No separate species count is used. This is a sharper conditional task than a per-state envelope multiplied by Hagedorn multiplicity.

The hypothesis (9) has not been established for string theory. The source family also omits generic derivative and higher-spin invariants. Its utility is to specify a quantitative dynamical input whose strength can be assessed: a bound on the level-space norms of higher-multiplicity source vertices, rather than a bound on the number of massive states.

## Resonant packet and exact remainder

Neither residue positivity nor (10) removes the resonance issue. In the scalar model the coefficient still contains the thermal factor $\csc(\pi\Delta/4)$. The vacuum factor $\csc[\pi(\Delta-6)/2]$ does cancel in magnitude against the half-turn multiplier $|e^{i\pi\Delta}-1|=2|\sin(\pi\Delta/2)|$ of the [monodromy bound](monodromy-bound.md). The remaining thermal pole requires multistress mixing. At a shared resonance, the unfiltered product has a double pole, so bounding one isolated coefficient there is not a complete-packet bound.

To turn the preceding scalar-source result into a contribution to problem 117, one still needs a decomposition into exact complete packets, a uniformly bounded continuation of their finite mixing problem, and a remainder estimate covering the omitted source structures, curvature corrections to propagation and geometry, and genus corrections. In particular, the desired estimate must be uniform in the level range actually summed; a fixed-level planar asymptotic is not that estimate. Four-point AdS dispersive sum rules constrain vacuum data at each retained curvature order and do not provide these thermal remainder terms.

There is a concrete way to begin determining the new source data. [Guillen–Johansson–Jusinskas–Schlotterer, arXiv:2104.03314v2](https://arxiv.org/abs/2104.03314v2) constructs type-II tree amplitudes with one first-massive-level state and arbitrarily many massless states. Extracting covariant contact terms after subtracting exchanges can constrain the first-level source coefficients beyond $p=1$. That construction does not cover all massive levels. Its cubic auxiliary twisted-string action must not be mistaken for a conventional type-II curved-background action in which the higher source coefficients vanish.

The resulting research target is now explicit: establish a level-uniform norm bound on the complete thermal source vertex and its resonant transfer, compatible with the known weighted residue norm. The complete four-massless-string amplitude already controls the multiplicity at quadratic curvature order; it does not yet control that transfer or the higher source norm. No finite-rank polynomial bound follows from the present calculation.
