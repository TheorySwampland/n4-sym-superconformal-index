# Failed admission of a diagonal-target cancellation

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. Status: **no estimate of the whole remaining physical trace was obtained**. The tested auxiliary cancellation is exact, but it does not constrain the physical value. The route is stopped rather than extended into another reformulation. This short record preserves the reason for that reassessment.

The entry, sixteenth coordination, and main report's completion requirement were read in full. The proper-trace theorem, standard pressure, and completed three-coset estimates are closed inputs. No proof of those inputs, parameter scan, or unchanged certificate was rerun. The Markdown style skill was applied.

## Required estimate

The actual target was
\[
R_N^{\rm rem}=I_N-S_N-\sum_H\mathfrak P_{H,N}^{(3)},
\]
with all other proper-fiber components retained. A strict upper rate below $P_0$, an evaluated leading cancellation at that scale, or a rigorous whole-index upper rate at most $P_0$ would have been useful. None is proved below.

The [complete proper-trace theorem](../work/coherent-bethe-complement.md) gives the holomorphic target function
\[
J_N(\boldsymbol\kappa)=\mathcal T_N(\boldsymbol\kappa),
\qquad I_N=J_N(\mathbf1).
\tag{1}
\]
It retains every original physical mode, the original $SU(N)$ prefactor, and the complete continued target fiber. The attempted mechanism was to evaluate its diagonal target specialization and use a nearby exact cancellation to bound the value at the physical target.

## Exact auxiliary zero

Use full multiplicative gauge representatives $w_1,\ldots,w_N$ and define, for an anchor $a$,
\[
S_a(\kappa;\mathbf w)
=\prod_{j\ne a}
\frac{\theta_p(w_j/(\kappa w_a))}{\theta_p(w_j/w_a)}.
\tag{2}
\]
The added common gauge phase integrates to one. Hence using full representatives does not change the fixed-anchor quotient integral or its original prefactor $c_N=\mathcal I_1^{N-1}/N!$.

Suppose $\kappa^N=1$ and $\kappa\ne1$. The meromorphic function
\[
F(t)=\prod_{j=1}^N
\frac{\theta_p(w_j/(\kappa t))}{\theta_p(w_j/t)}
\]
obeys $F(pt)=\kappa^{-N}F(t)=F(t)$. Thus $F(t)\,dt/t$ is a meromorphic differential on the gauge elliptic curve. At generic distinct $w_j$, its residues are one common nonzero factor times the terms in (2). The sum of all residues gives
\[
\boxed{\sum_{a=1}^N S_a(\kappa;\mathbf w)=0.}
\tag{3}
\]
The equality extends meromorphically through coincident representatives. In the complete physical integral, the original vector zeros cancel the apparent anchor denominators.

The source $\mathcal W_N$ is Weyl-symmetric. Averaging its fixed-anchor integral over all choices of anchor, with the same original measure, therefore proves
\[
\boxed{J_N(\kappa,\ldots,\kappa)=0
\qquad(\kappa^N=1,\ \kappa\ne1).}
\tag{4}
\]
This is a cancellation of the complete auxiliary trace. It is not an evaluation of the original physical target $\boldsymbol\kappa=\mathbf1$.

There is also a regular-orbit explanation. At these targets the omitted multiplier satisfies $A_N=\prod_{i<N}\kappa=\kappa^{-1}$, so every full row multiplier is equal. For an isolated Weyl-free orbit, the logarithmic Bethe matrix has zero row and column sums; its nonzero principal cofactors agree. All reference choices therefore have the same residue denominator, while their numerator factors sum to zero by (3). Such a complete regular orbit cancels by itself. This statement is restricted to regular isolated orbits. It does not separately assign zero to a singular or continuous packet, whose normal jets and complete trace limit must remain.

## Why the physical estimate does not follow

Define the universal Laurent polynomial
\[
C_N(\kappa)=\frac1N\sum_{j=0}^{N-1}\kappa^{-j}
=\frac{1-\kappa^{-N}}{N(1-\kappa^{-1})},
\qquad C_N(1)=1.
\tag{5}
\]
Its zeros are exactly the nonidentity $N$th roots of unity, all simple. Since the diagonal $J_N$ is holomorphic on $\mathbb C^*$, (4) implies a holomorphic quotient
\[
J_N(\kappa,\ldots,\kappa)=C_N(\kappa)H_N(\kappa).
\]
At the physical point,
\[
\boxed{H_N(1)=I_N.}
\tag{6}
\]
The exact zeros remove only the known factor (5). The required signed amplitude remains the value in (6). No bound for $H_N$ on a common contour, no uniform asymptotic for it, and no comparison of its standard and remaining components has been obtained. In particular, the auxiliary cancellation in (4) does not force the physical remainder to cancel the basic amplitude.

The proposed modular continuation was not pursued after the parent reported that another child had already tested the complete modular anomaly in this round. Its unit-nome affine source remains an unestimated complete current, so repeating that pivot would not meet the estimate requirement.

## Outcome

This attempted signed mechanism supplies no new upper or lower quadratic rate for $R_N^{\rm rem}$ or $I_N$. No auxiliary-target cancellation is counted as progress on the original four-charge entropy comparison. The standard and three-coset packets remain closed inputs, and every other proper component remains in the unknown remainder. Further work on this child route requires a specific new quantitative inequality for the physical quotient in (6), rather than an extension of the auxiliary zero identity.
