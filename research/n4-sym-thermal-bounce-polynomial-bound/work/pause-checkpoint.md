# Pause checkpoint

Owner instructed Lacia to continue until weekly quota was about 1%, finish the current natural batch, pause the goal, and check every subagent. The official active-account read showed 7% remaining at 2026-11-02 00:18:26 UTC and 0% at 00:26:26 UTC; no intermediate 1% reading was observed. The threshold was therefore treated as crossed, all branches were told to finish and save, and no new research direction was started. Nineteen natural batches are now recorded. The original proposition remains unresolved.

The eighteenth batch is commit `b09e97e`, already synchronized to `origin/main`. The final nineteenth-batch commit contains this checkpoint, the current handoff, and the completed/partial results below. No proof or actual SYM counterexample is claimed. New derivations remain subject to separate review.

## Saved result

* **Caloron:** the actual complete leading Gaussian insertion has a nonzero entire inherited paired-cycle contribution $\mathcal A_*N^5e^{Nh_0-8\pi^2/g^2}$, with $\operatorname{Re}h_0=3.666947407326\ldots$. The absolute measure, rank/pole grading, determinant continuation, regular-gauge endpoint integrability and parity multiplicities are explicit. Both large-center infrared counterterms cancel in the fixed-size branch difference. See [caloron-inserted-cycle.md](caloron-inserted-cycle.md).
* **Global caloron passage:** [caloron-size-integrability.md](caloron-size-integrability.md) supplies bounded-center small-size powers and a polynomial large-size envelope. The determinant has the proved asymptotic $\Delta B(y)=\log y+\kappa_B+O(1/y)$. [caloron-global-difference.md](caloron-global-difference.md) preserves the physical comparison polygon and attained angular classification. The final [angle-divisor note](caloron-angle-divisor.md) completes the contracted channel and marks the other three profile channels unfinished. The simultaneous small-size/far-center bound and global contour-limit passage also remain incomplete. The exact growing-coupling remainder is a separate, larger gap.
* **String:** [konishi-covariant-background.md](konishi-covariant-background.md) retains the raw center-of-mass/spin operator, canonical RR scalar-Gram conjugation, and explicit NSNS momentum-frame jets. The mixed local terms vanish in the specified rest frame; each self-null RR Gram term is $-8\mu^2$. RR directional polarization and normal/tangential matching remain. The previous $f^2/16$ intrinsic subtotal is not a covariant mass; no term was fitted to $20/L^2$.
* **Local thermal comparison:** [local-purity-boundary-range.md](local-purity-boundary-range.md) proves that actual boundary profiles lie outside the square-root range of the full local thermal purity gap, including thermal mixing. Smaller positive fractional ranges remain open. [fractional-gap-trace-transfer.md](fractional-gap-trace-transfer.md) retains the nonlinear positive remainder in the powered comparison. The high-precision fractional-profile data are diagnostic only.
* **Full cubic map:** the earlier [supercharge homotopy](supercharge-homotopy.md) leaves the unknown long-primary OPE seed intact even with a positive gap. It is not a full energy bound.

## Resume

Resume only on Owner's instruction. Re-read [ENTRY.md](../ENTRY.md) in full, then [continuation.md](continuation.md) and the relevant completed derivation. Preserve the finite-rank flat-limit order and the specified upper continuation arc. Do not rerun completed symbolic/numerical checks or launch independent baseline review without a concrete new issue.

The most direct semiclassical next step is the remaining global contour/convergence passage for the infrared-subtracted Gaussian germ. Even completing it would not justify substituting $\lambda_N=\sqrt N$ into the weak-coupling result. On the positive-bound side, the useful target is a small fractional local-purity range estimate with a trace remainder, not the excluded half-power bound.

## Earlier interruption

Owner's earlier quota-zero pause was completed in commit `f366543` after fourteen batches, with no running subagent. Owner subsequently resumed that goal. The current pause supersedes that earlier pending-direction list; its substantive results remain in their original notes and in the report.
