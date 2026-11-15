# Current research handoff

Owner resumed the goal on 2026-11-15. Twenty-five natural batches are recorded; problem 117 remains unresolved and the goal remains active. Re-read [ENTRY.md](../ENTRY.md) in full after an interruption. Preserve the finite-rank sphere-to-flat limit, unit-vacuum cubic probe and specified upper arc. The historical quota pause is not an instruction to pause this resumed goal. Batch 24 was committed and pushed as `69f0c43`; this handoff records its subsequent advances and one substantive correction.

## Current advance

* **Fixed-frequency spatial contour closed:** [kk-fixed-frequency-uv.md](kk-fixed-frequency-uv.md), with the horizon construction in [exterior-bessel-matching.md](exterior-bessel-matching.md), proves

    \[
    \partial_\omega^5G_R^{(0)}=-15\pi^2\omega/k^4+O(k^{-6}),\qquad
    \partial_\omega^5G_R^{(1)}=O(k^{-6})
    \]

    uniformly for $\omega$ in a compact subset of the upper half-plane and $-\pi/4\leq\arg k\leq0$. The spatial arc errors are $O(K^{-1})$ and $O(K^{-3})$. The incoming horizon source coefficient is explicitly nonzero and the normalized interior error is exponentially small. Combined with [local-momentum-cycle.md](local-momentum-cycle.md), this closes the noncompact spatial rotation at each fixed frequency. Undoing five derivatives changes only a contact polynomial, not the positive-time germ. Constants are not uniform in large $\omega$ or at its limiting wall; no joint core-to-local theorem is inferred.

* **Actual ultraviolet response and resonant correction:** [kk-ultraviolet-insertion.md](kk-ultraviolet-insertion.md) computes the leading first-order response at fixed temperature,

    \[
    \delta_\gamma G_E=\frac{3\pi^2}{2}\gamma r_0^4
    \frac{k^2-3\omega_E^2}{(k^2+\omega_E^2)^2}+\cdots,\qquad r_0=\pi/\beta.
    \]

    The fixed-horizon relative coefficient $75\gamma$ becomes $15\gamma$ after the temperature conversion. The next $r_0^8/p^6$ coefficient includes an explicit first blackening correction to the wavefunction, not just the direct insertion. [kk-resonant-ope-correction.md](kk-resonant-ope-correction.md) then gives

    \[
    H(z)\big|_{z^8\log z}
    =\pi^8\left[-\frac1{280}+\frac{23775}{308}\gamma\right]z^8\log z.
    \]

    Its contribution to the inherited half-turn branch difference is $i\pi^9[-1/4480+23775\gamma/4928]$. The classical coefficient reproduces the supplied baseline. This is one low-order coefficient at the displayed effective-action orders, not an exact finite-rank OPE sum or its tail bound. The executable record is [kk-ultraviolet-insertion.py](kk-ultraviolet-insertion.py).

* **Finite core moment with numerical evidence:** The exact projective reduction, entire momentum dependence and exponential decay in $-\pi/2<\arg\kappa<-\pi/6$ remain in [kk-core-projective-reduction.md](kk-core-projective-reduction.md), [kk-core-momentum-bound.md](kk-core-momentum-bound.md) and [kk-core-decay-sector.md](kk-core-decay-sector.md). The canonical moment $M_1=\int_0^{e^{-i\pi/3}\infty}\kappa^2F(\kappa)d\kappa$ is finite and real. [kk-moment-real-determinant.md](kk-moment-real-determinant.md) fixes its regular quartic-oscillator Wronskian representation, including the $e^{-i\pi\eta}$ index phase and unnormalized determinants. [kk-core-moment-diagnostic.md](kk-core-moment-diagnostic.md) records

    \[
    M_1\approx-4.7030094,\qquad M_0\approx0.1573411570608.
    \]

    The two finest $M_1$ results differ by about $6.2\times10^{-9}$; the $[10,12]$ tail interval is tiny. These are convergence diagnostics, not a validated total error or $[12,\infty)$ bound. Nonvanishing is still not proved. The conditional local coefficient remains $-315\gamma M_1/[\pi^2(z-z_b)^8]$ for $\beta^6G$, multiplied by $z^6$ for $H$. The uniform exterior error and the wall-frequency symbol requirements are stated in [kk-local-bounce-moment.md](kk-local-bounce-moment.md).

* **Paired conditional thermal response:** [conditional-midpoint-response.md](conditional-midpoint-response.md) derives the CP, unital midpoint coarse-graining map $\mathcal E_B$, dual to Petz recovery, and the positive local kernel

    \[
    \mathcal K_B(x,y)=\langle\mathcal E_B(M_x^c),\mathcal E_B(M_y^c)\rangle_{\rho,1/2}.
    \]

    If $\Xi_B=\int\sqrt{\mathcal K_B(x,x)}d^3x$ is finite, the uniform midpoint score obeys $I_\rho^{\rm mid}\leq\beta^2\Xi_B^2$ without spectator volume. The exact supremum denominator retains the full local modular weight; ordinary thermal clustering does not prove this condition. The thermal-side escort $\tau_q=(\rho^{1/2}\sigma^{-(q-1)/q}\rho^{1/2})^q/Z_q$ and its centered $q\to1$ gradient are explicit, with no necessary algebraic $1/(q-1)$ loss.

    More importantly, the common boundary functional $\mathfrak C_q=-i([\mathsf R,G_\rho]+[\mathsf S,G_\sigma])$ annihilates the local algebra and its commutant. All one-side local contacts therefore cancel exactly before estimating the pair. The finite-algebra formulation does not assume a physical gauge-theory tensor factorization. Equation (29) retains the conditional thermal source, the known vacuum tangent tested against its unequal-state gradient, and the signed cross-cut source together.

* **Actual marginal boundary data:** [paired-boundary-ope.md](paired-boundary-ope.md) gives the exact stress Wilson coefficient $-4/(5\pi^2)$ and the vanishing homogeneous noncontact spatial integral of its ordinary thermal contribution. The conformal marginal's separated Born Konishi coefficient vanishes, although the interacting channel is allowed. The signed boundary test is time odd, so future and past add against the odd thermal-scale connection. Cross-cut clusters cannot use a one-side OPE localization uniformly. A signed dyadic shell bound, equation (23), identifies the remaining boundary estimate; no positive bound is claimed from ordinary thermal-minus-vacuum subtraction.

* **Correction to the former complete metric projection:** [same-chirality-connection.md](same-chirality-connection.md) identifies an omitted level-preserving allocation $\alpha_1J_{-1}-\alpha_{-1}J_1$. Its [RR contribution](rr-connection-mode.md) is $k[(16/9)R+(\sqrt{70}/45)W]$ in the stated inverse-picture section. The updated displayed equation-frame image is

    \[
    k\left[\frac{1496}{567}R+\frac{2951\sqrt{70}}{2835}W\right],
    \]

    and the canonical RR diagonal is $3602k/567$. The earlier complete-image claims and old radial subtotal $259567k/20736$ are superseded; the revised displayed subtotal is $277999k/20736$, still not a physical mass. Forward correction notices identify the affected historical records and scripts. The independently computed current-zero-mode, frame-only, tidal, four-point, first-order flux and polar contributions retain their stated meanings.

    The [NS descendant calculation](ns-connection-descendant.md) has zero physical transverse projection but a rank-21 auxiliary source. [ns-connection-null-completion.md](ns-connection-null-completion.md) fixes explicit longitudinal/trace companions completing these components to zero-norm matter descendants, with exact positive-supercurrent checks. It has not been shown that the actual full interaction source supplies those companions. The isolated RR source has a nonzero $G_0$ defect and a qualified matter-preimage dependence; its displayed number is not yet a cohomology-invariant mass correction. Full $Q_B$ and compatible picture reconstruction remain necessary.

The previous uniform-source vacuum result remains complete at tangent order: [auxiliary-ads-uniform-score.md](auxiliary-ads-uniform-score.md), [uniform-marginal-renyi-score.md](uniform-marginal-renyi-score.md) and [sphere-marginal-vacuum-limit.md](sphere-marginal-vacuum-limit.md) give its BKM integral, above-one interval and specified sphere-residual convergence. They do not determine the unequal thermal pair. The full first-order probe kernel and formal core data are unchanged by the massive-string metric correction. Owner's four papers remain reference inputs only; no broad re-audit is needed. All new derivations remain subject to separate review.

## Next concrete task

For the actual probe, extend the now-proved fixed-frequency spatial rotation to a joint large-frequency weighted response estimate. Keep the $k/\omega=O(1)$ region and the frequency derivatives uniform up to the reconstruction wall approached by the prescribed arc. The slowly growing logarithmic core aperture is already controlled locally; its full exterior tail is not. A polynomial bound on the entire frequency response does not automatically control the exponentially small extracted bounce sector. Certifying the numerical moment is optional further progress, not a replacement for that transfer. Even a complete first-order local asymptotic leaves the all-order continued remainder open.

For interacting comparison, use the exact three-term paired derivative in equation (29) of the conditional note. Prove weighted conditional clustering for its midpoint kernel and estimate the unequal-state gradient factors and signed cross-cut shells. Do not replace their modular denominators by ordinary two-point functions or separate the common source before exploiting its annihilation of both one-side algebras. The positive-coupling anchor, finite-displacement transport and full cubic energy coefficient remain independent.

For the massive-string route, retain the newly identified current modes and the full auxiliary outputs. The fixed NS companions and explicit RR $G_0$ defect specify a concrete second-order BRST source problem: show how the metric, quadratic RR, ghost and superconformal-descendant terms combine in the same CCY picture/propagator convention and reconstruct the shifted scalar vertex. Do not treat the revised displayed subtotal as a physical mass or choose a contact to fit $20/L^2$.

The original goal remains a rank-uniform estimate on the exact thermal overlaps or their prescribed continued sum. No proof or SYM counterexample is claimed. The earlier free collar and Gaussian caloron results remain available but do not close the current exact-theory gaps. Do not repeat unchanged checks. Inspect the full descendant tree before ending a batch.

New exact Bessel, ultraviolet, connection-mode and null-completion calculations have executable records. The moment calculation retains its settings, refinement data and uncertified error limits. All sixteen descendants were checked terminal. The new exact scripts passed; the numerical runs completed with their convergence evidence and limitations recorded. All 622 changed-document local links resolve and `git diff --check` passes. No research process remains running by this team.
