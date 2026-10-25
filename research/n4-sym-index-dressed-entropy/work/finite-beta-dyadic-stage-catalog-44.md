# Dyadic stage choice and the remaining cell catalog

Date: 2026-10-25. The exact-array and local-period constructions only require an unbounded sequence of admissible coarse stages. Choosing dyadic stages removes every nontrivial common divisor from the primitive midpoint cell counts and reduces each implemented cell to exactly two repetitions of one primitive cell. This is a useful restriction of the spectral problem, not a proof of its remaining full-frequency hypothesis.

A fixed finite list of certified color proportions cannot be substituted into the existing exact coarse construction without an additional acoustic correction. Fast mixtures are a possible different construction, but their positive-contour filling conditions must be solved separately.

## An admissible reduced catalog

The [bulk placement](finite-beta-coarse-cell-bulk-matching-35.md) uses
\[
x_p=\frac{2p+1}{2M},\qquad
(n_p,k_p)=\bigl(2(2M-2p-1),\,2(2p+1)\bigr),
\qquad 0\le p<M.
\tag{1}
\]
Its implemented period is \(4M\). Choose
\[
M=2^j,\qquad j\ge3.
\tag{2}
\]
Then
\[
\gcd(2M-2p-1,2p+1)
=\gcd(2M,2p+1)=1.
\]
Thus the primitive counts are exactly
\[
\boxed{
(n,k)=(2M-2p-1,\,2p+1),\qquad
n+k=2M,\qquad n,k\text{ odd and coprime}.
}
\tag{3}
\]
Every implemented cell in (1) is precisely two repetitions of its primitive cell. Color interchange reduces the needed representatives to \(k\le M\).

This choice is fully compatible with the [conditional all-rank theorem](finite-beta-conditional-all-rank-critical-array-42.md) and the [local period](finite-beta-local-morse-period-43.md). Their diagonal argument permits any unbounded sequence of admissible stages; it does not require every integer \(M\). At each fixed dyadic stage the particle construction still applies to every sufficiently large integer \(N\), with its existing finite phase and remainder catalog. The choice (2) does not impose a particle-rank divisibility restriction.

Repeating a primitive cell twice does not remove any spectral frequency. Its period-doubled symbol is unitarily equivalent to the two primitive Bloch blocks at
\[
\theta/2,\qquad (\theta+1)/2,
\tag{4}
\]
with the usual fixed normalization convention. In particular, the period-doubled optical block already contains the primitive half-frequency block. Full primitive-frequency control remains the appropriate hypothesis.

## One common physical path

The exact physical coupling path is independent of the stage index \(p\), by the \(M\)-fold symmetry in [cell continuation](finite-beta-varying-coupling-cell-continuation-35.md), equation (17). The formula in [the complete coarse-path calculation](finite-beta-outer-color-coarse-path-clearance-39.md), equations (7)–(10), applies to every fraction:
\[
\lambda_M(t)=
\left[
\Sigma(y_M(t))-\frac{i}{\pi M}\log(2\sin\pi y_M(t))
\right]^{-1},
\qquad
\Sigma=\frac{1+b}{\mathfrak a}.
\tag{5}
\]
Only that note's spectral avoidance comparison is specific to the outer one-minority fractions.

At its real crossing near \(t=1/6\),
\[
\lambda_M(t_M)=1+\frac{C_*}{M^2}
+O(M^{-3}+K_M),\qquad
C_*=-\frac{\sqrt3}{\pi}
\int_0^{1/6}\log(2\sin\pi x)\,dx>\frac1{12}.
\tag{6}
\]
For the primitive degree \(l=2M\) in (3),
\[
\boxed{l^2[\lambda_M(t_M)-1]=4C_*+o(1)>\frac13+o(1).}
\tag{7}
\]
Thus a spectral mechanism expressed uniformly in the natural scale \(l^2(\lambda-1)\) would apply to the whole dyadic catalog along one common path. Equation (7) itself proves no zero avoidance. A uniform continuation and all-frequency statement for the chosen branches is still required.

## Why a finite proportion list does not replace this catalog directly

Let \(Q\subset[0,1]\) be a fixed finite set of certified color proportions. Its quantization error is strictly positive:
\[
\boxed{
c_Q:=\int_0^1\operatorname{dist}(x,Q)^2\,dx>0.
}
\tag{8}
\]
Indeed a nonempty interval between consecutive elements of \(Q\cup\{0,1\}\) has positive length, and the squared distance is positive on its interior. Midpoint quadrature gives
\[
\liminf_{M\to\infty}
\frac1M\sum_{p=0}^{M-1}|x_p-q_p|^2\ge c_Q
\qquad(q_p\in Q).
\tag{9}
\]
Neither common repetition nor color interchange changes this fact. A uniformly bounded minority population likewise gives no dense set of proportions in a fixed interior subinterval: denominators for such interior proportions are bounded, leaving only finitely many possibilities there.

The force consequence is concrete. Keep the exact coarse field for proportion \(x_p\), but place a frozen cell of actual proportion \(q\) and solve its own internal cell equation at the physical coupling. Its internal pair forces sum to zero. The complete external color coefficient is \(2\pi i\mathfrak a(t)(x_p-e_s)\), whereas the internally canceled color vector is \(q-e_s\). The remaining cell-average force is therefore
\[
\boxed{\overline f_{\rm cell}
=2\pi i\mathfrak a(t)(x_p-q)+o_N(1).}
\tag{10}
\]
A bounded common translation cannot remove a varying cell-average mismatch. On a fixed compact part of the physical path the local spacing and \(\mathfrak a\) are bounded away from zero, so the weighted square-sum norm of (10) is of order
\[
\sqrt{N}\left(\frac1M\sum_p|x_p-q_p|^2\right)^{1/2}.
\tag{11}
\]
Thus the small-residual theorem from batch 42 cannot be invoked by merely replacing each midpoint proportion with a nearby entry of \(Q\).

Fast mean-matched mixtures can make their *average* proportion converge to \(x\), while retaining order-one cellwise mismatch in (10). Their acoustic field must then be recomputed. The [complete fast-mixture equation](finite-beta-fast-mixture-coarse-equation-44.md) performs that complex-density solve, with contraction constant below \(0.014\), and proves an \(O(h\log(e/h))\) cumulative discrepancy despite an order-one density correction. It also gives an explicit mean-matched pattern whose first band has nonreal cumulative mass, so an admissible positive contour does not follow from that solve. This does not exclude a different fast-mixture construction or its vanishing action error. It identifies the extra work: an exact positive-mass contour with compatible interface filling periods and an inverse for that new geometry.

The dyadic choice (2) is consequently an immediate admissible reduction. Replacing its unbounded primitive catalog by a finite list remains a genuinely different continuum and interface problem, rather than a consequence of repetition or weak averaging alone.
