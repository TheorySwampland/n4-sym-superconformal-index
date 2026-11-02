# Current research handoff

The goal is active and problem 117 remains unresolved after eighteen natural batches. Re-read [ENTRY.md](../ENTRY.md) in full after an interruption. Preserve the finite-rank sphere-to-flat limit and the specified upper arc.

## Pending quota instruction

Owner instructed on 2026-11-02 UTC: continue until weekly quota is about 1%, then finish the current natural batch, pause the goal, and check every subagent. This is a conditional future pause. The latest active-account `account/rateLimits/read` observation was **7% remaining** in its 10080-minute window. Read it periodically with `uv run /tmp/n4-weekly-quota.py`; the helper prints only rate-window data and terminates its temporary app-server. Do not infer quota from token counts or time. At the threshold, let agents save and finish, commit the natural batch, check the entire descendant tree, then call the goal pause tool and report its returned status. An immediate pause has not been requested.

## Current advance

* **Actual caloron cycle:** [caloron-inserted-cycle.md](caloron-inserted-cycle.md) proves a nonzero entire paired-cycle contribution $\mathcal A_*N^5e^{Nh_0-8\pi^2/g^2}$, with $\operatorname{Re}h_0=3.666947407326\ldots$. The absolute measure and joint rank/pole grading exclude lower-Wick cancellation. The regular ADHM patch and $\Delta B(y)=y/2+O(y^2)$ control the zero-size endpoint. [caloron-determinant-continuation.md](caloron-determinant-continuation.md) proves nonvanishing on the whole deformation. [caloron-parity.md](caloron-parity.md) shows same-branch parity partners add, giving factor four with Hermitian orderings at theta zero.
* **Caloron infrared difference:** [caloron-infrared-difference.md](caloron-infrared-difference.md) computes both linear and logarithmic center tails. Both multiply the same meromorphic $C(\tau)^2$ and cancel in the fixed-size branch difference. A weighted-reference subtraction defines a convergent fixed-size germ. A global identity for its complete size integral, other relative cycles, and its strong-coupling remainder are not proved. The displayed one-loop exponent is suppressive at parametrically weak coupling; its formal sign threshold is $\lambda_*=21.5320\ldots$.
* **String:** [konishi-quadratic-combination.md](konishi-quadratic-combination.md) now has an explicit transverse background, intrinsic scalar compression, canonical RR rest-energy Gram/state correction, and exact massive-stub cancellation. The mixed intrinsic subtotal is $5k-4k+0=k$, $k=f^2/16$. It is not the covariant mass. Center-of-mass and momentum-polarization derivatives and the self-null dictionary remain; do not fit $20/L^2$.
* **Local thermal comparison:** [continuum-region-collar.md](continuum-region-collar.md) controls the whole massive one-dimensional inner region's relative covariance, normalization, and separate commuting field/momentum Rényi comparisons. The full quantum comparison needs a signed boundary perturbation estimate in the local modular purity metric. Ordinary singular-value tails and a positive relative covariance bound do not supply it. The 65-mode high-precision calculation is evidence, not a continuum proof; the massless three-dimensional and SYM transfers remain open.
* **Full field map:** [supercharge-homotopy.md](supercharge-homotopy.md) gives the exact long-primary Ward loop. A positive supercharge gap still leaves the unknown long-primary OPE seed in the homotopy; the strict-planar Konishi/cubic double trace realizes a nonzero equal-supercharge-energy channel. Protected chiral-ring data alone do not bound the full field.

## Next concrete task

Complete the global contour identity for the size-integrated weighted-reference caloron germ, including a uniform polynomial bound for its remaining physical reference component. This is now more direct than another local-pole computation. Keep the all-coupling transfer separate: the known strong-coupling disk potential has a different rank scale.

For the string calculation, retain the complete differential background operator and momentum-dependent physical polarization bundle in the canonical RR frame before extracting a mass. The fixed-frame subtotal is not an eigenvalue.

For the collar, prove a fractional local-purity-gap range estimate for the actual boundary resolvent profiles. A global Dirichlet heat-range domination is already excluded. No unchanged baseline or completed numerical calculation should be repeated without a concrete new issue.

All eighteenth-batch research branches and their descendants completed before its commit. No goal pause has yet occurred. The report and result map distinguish completed derivations, illustrative numerical evidence and missing physical transfers; none is a proof or SYM counterexample for the original proposition.
