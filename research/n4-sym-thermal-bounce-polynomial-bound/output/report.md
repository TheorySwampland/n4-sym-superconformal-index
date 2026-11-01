# Initial exploration report

Research date: 2026-11-01 UTC. **The proposition is unresolved.** This exploration has neither proved a polynomial bound nor produced a counterexample in the specified SU(N) N=4 SYM sequence. The new mathematical implications and model constructions below have complete derivations in the linked notes and remain subject to separate review.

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

The most useful sufficient condition found is a smoothed version of the signed OPE bound. For a fixed integer $k\geq0$, define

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

## Next research step

The primary direction is to estimate cancellation-preserving thermal spectral data for this probe. A concrete target is either a fixed-order Riesz norm or the direct transport cost above. The first useful calculation would resolve a resonant stress/double-trace group at finite rank and control the product of its thermal coefficient size and dimension splitting, then show that the sum of such costs and the unpaired tail is polynomial. Controlling a single group or finitely many dimensions would only be an intermediate step.

The classical route remains viable if a resummed string response can be derived in the near-singularity scaling variables, with uniform momentum control and a remainder bound on the selected continuation. A physical-strip expansion alone cannot replace that remainder estimate. No such resummation is currently available in this work.

The fundamental unresolved quantity is therefore a rank-uniform bound on the exact thermal overlaps or on their continued sum. The initial exploration has made that missing estimate more specific and shown why several weaker substitutes fail. It has not determined the truth value of the proposition.
