# Current research handoff

Owner resumed the goal on 2026-11-15. Twenty-six natural batches are recorded; problem 117 remains unresolved and the goal remains active. Re-read [ENTRY.md](../ENTRY.md) in full after an interruption. Preserve the exact finite-rank sphere-to-flat prescription, unit-vacuum cubic probe and specified upper arc. No supersymmetric ensemble, zero-momentum replacement or pure-gravity limit is the target. Batch 25 was committed and pushed as `9f78cd5`; this handoff records the subsequent work.

## Current advance

* **Global action gap with its exact limitation:** [kk-canonical-action-gap.md](kk-canonical-action-gap.md) derives

    \[
    \mathcal D(s)=2\ell\int_0^s\frac{t^{1/2}}{(1+t^2)^{1/4}}dt,
    \quad\ell=\frac{\sqrt\pi\Gamma(1/4)}{4\Gamma(3/4)},
    \quad\mathcal D(s)\geq\frac{4\ell}{3\,2^{1/4}}\min(s^{3/2},s).
    \]

    Its small-$s$ coefficient is $\sqrt2A$, with the previously fixed core action $A$, and its large-$s$ expansion is $2\ell s-\pi/2+\ell/(2s)+\cdots$. [kk-paired-bounce-period.md](kk-paired-bounce-period.md) fixes the inherited second action to $i\mathcal A_++\pi$, giving relative gaps $\mathcal D$ and $i\mathcal D$. Both suppress uniformly through the endpoint frequency wall, with envelope $e^{-c\min(|\kappa|^{3/2},|\kappa|W^{1/3})}$ for $W=|\omega|\geq1$. Bare phase derivatives obey the same type of estimate.

    Their compact difference cycle has action $(i-1)\mathcal D$ and unit modulus at the wall. Thus not every mutation variable is small. [kk-wall-stokes-transport.md](kk-wall-stokes-transport.md) also shows that the published retarded column cancels one triangular factor; blindly summing the two candidate weights is invalid. The full origin-loop identity is exact but does not determine the inherited open quarter-turn connection. These are precise transport limitations, not failures of the positive action gap.

* **Positive central source and exact full-column identity:** At $\omega=e^{i\pi/4}W$, $k=e^{-i\pi/4}K$, rotating $r=e^{-i\pi/4}x$ turns the actual classical scalar into

    \[
    -[x(1+x^4)\psi']'
    +[K^2x+W^2x^5/(1+x^4)-3x^3]\psi=0.
    \]

    [kk-central-ray-source.md](kk-central-ray-source.md) proves positivity by the ground transform $\chi=(1+x^4)^{-1/4}$. The log-free origin solution has boundary source $a(W,K)\geq a_0=\sqrt\pi/\Gamma(3/4)^2$. Its ratio to $a_0$ is a positive Fredholm determinant of a trace-class pencil. Along the nearby coupled contour, the pencil becomes accretive and remains zero-free across the wall, with $|a_\delta|\geq a(W\sqrt{\cos2\delta},K\sqrt{\cos(2\delta/3)})\geq a_0$ for $|\delta|<\pi/4$.

    [kk-central-ray-connection.md](kk-central-ray-connection.md) gives the actual full incoming-column identity

    \[
    m_c=\frac BA=\frac ba-\frac{\mathscr W(f_0,h)}{2aA}.
    \]

    The denominators are the central regular source and physical incoming-horizon source, not intermediate unit-modulus mutation factors. It fixes the adjacent-horizon reflection and the resonant contact $m_r=-im_c-\pi(W^2+K^2)/8$. The exact reflection-odd response cancels the real central comparison and equals $i\pi^2\mathscr W(h,h^\sharp)/(8|A|^2)$. It retains all contributions to that horizon-pair difference; it is not automatically the pure one-bounce term. The positive radial comparison is not a substitute physical thermal state.

* **Actual joint source and local turning estimates:** [exterior-large-order-matching.md](exterior-large-order-matching.md) replaces fixed-frequency horizon-index constants by an actual uniform incoming-source formula for $W\to\infty$, $s=|k|/W\geq1$, including arbitrarily large $s$. After its specified full phase and prefactor are removed, $E=O(W^{-1}+|k|^{-2/3})$; fixed frequency derivatives have the corresponding symbol bound near the limiting coupled ray, with the derivative statement stated for $s\geq2$. [kk-compact-ratio-airy.md](kk-compact-ratio-airy.md) proves an exact finite-anchor Airy connection $C=C_{\rm Ai}+O(W^{-1})$ on compact positive $s$ intervals, with the actual scalar and auxiliary insertion derivatives. Neither is an estimate of the selected exponentially small global numerator.

    [kk-finite-ratio-insertion.md](kk-finite-ratio-insertion.md) gives the two principal-action variations $\gamma\Omega A_2(s)+\gamma\Omega^3A_4(s)$ and proves the $\Gamma=\gamma\Omega^4$ normalized bound $|\Omega^{-3}A_2|+|\Omega^{-1}A_4|\leq C(\kappa+\kappa^3)$ for $\kappa\geq1$. $A_2$ is only the direct two-derivative-symbol term: quartic/subprincipal combinations can also contribute at order $\gamma\Omega$. Do not call it the complete phase coefficient or a Stokes weight.

* **Conditional thermal transfer theorem and an actual obstruction:** [spatial-transfer-midpoint-bound.md](spatial-transfer-midpoint-bound.md) combines a marginal-channel spatial gap with a positive channel-specific heat embedding into the local midpoint norm, obtaining an explicit finite all-space bound on $\Xi_B$. Its embedding constant is a generalized Gram-matrix norm and is still unproved for SYM; screening alone does not supply it. The half-period-twisted spatial reflection has negative norm on nonzero odd Matsubara marginal states, so it cannot identify the needed positive midpoint form. The actual classical massless-dilaton equation gives $\kappa_n^2\geq4n^2+48/5$ and static upper bound $12$, explicitly only a classical benchmark.

* **Above-one coefficients of the selected thermal pair:** [small-ball-renyi-response.md](small-ball-renyi-response.md) and its script evaluate the dimension-four quadratic multiplier

    \[
    F_4(q)=\frac{q(q+1)(3q^6+43q^4+337q^2+2497)}{5760}
    \]

    and the actual refined escort multiplier $E_4(q)=q^3(q^6+10q^4+49q^2+180)/240\leq20$ on $1\leq q\leq2$. They multiply the previously computed stress/marginal pressure-response coefficients. The general scalar tangent has $k_\Delta(2)=1$. This is a state-OPE coefficient calculation, stronger than merely the problem's two-point OPE input. It does not sum the full state expansion, bound its nonlinear remainder or establish an unequal-state continuum escort norm.

* **NS ghost Ward tests closed; RR lift made explicit:** [ns-brst-ghost-seed.md](ns-brst-ghost-seed.md) and [ns-typeii-brst-seed.md](ns-typeii-brst-seed.md) give full off-shell seeds, including the necessary $-c_1\beta_{-1/2}^2\gamma_{-1/2}$ type-II term. [ns-mixed-ward-contact.md](ns-mixed-ward-contact.md) proves that their actual metric ghost contacts cancel the matter residues in all twenty mixed channels and the relative-trace channel. The background BRST source is retained and its tested matrix element vanishes by an explicit ghost/matter selection rule. This closes those twenty-one cubic Ward tests, not every second-order field component.

    [rr-picture-relocation.md](rr-picture-relocation.md) gives $X_0(c_0b)=c_0u/2+\chi_B/4$ and $\partial_\ell(Q_Bu)|_0=c_0u+\chi_B/2$, with $\chi_B=c_1\gamma_0B$. Leading TT relocation itself vanishes by ghost selection; the off-shell/Jordan ghost term does not. [rr-preimage-gauge-lift.md](rr-preimage-gauge-lift.md) constructs a restricted admissible $Q_B$-exact preimage change with zero full picture image. Its complete metric pairing must vanish in the specified slice; the isolated connection projection does not pass that test by itself. Computing the full RR cancellation and reconstructing the CCY shifted field remain open.

The batch-25 omitted same-chirality current mode remains an essential correction; the displayed $277999k/20736$ subtotal is bookkeeping, not a physical mass. The old complete-image claims are superseded as recorded in [same-chirality-connection.md](same-chirality-connection.md). The independent full four-point, first-order flux and polar results are unchanged. No value has been fitted to $20/L^2$.

The earlier exact uniform-source vacuum tangent bound and its specified finite-sphere limit remain in the three linked vacuum-score notes. The actual first-order probe kernel, fixed-frequency spatial contour theorem, dimension-eight logarithmic correction and stable but uncertified $M_1\approx-4.7030094$ diagnostic remain valid within their stated scopes. Owner's four recent papers are references only, not solutions, and need no broad re-audit. All new derivations remain subject to separate review. The original finite-rank proposition is not proved or refuted.

## Next concrete task

The sharp classical/global target is now the genuine open-connection numerator in the central Wronskian formulation, with its separation from the real comparison and its high-frequency derivatives. The physical and central denominators, local Airy maps and suppressive action scale are available. Do not infer an exponentially small bounce estimate from an algebraic relative error of the whole incoming source. A proof must preserve cancellation of the unit-modulus compact-cycle factors or work directly with the exact Wronskians. Then establish the weighted momentum transfer through $k/\omega=O(1)$ and the reconstruction wall. Even completing this first-order problem leaves the exact all-order finite-rank remainder open.

For interacting comparison, the spatial-transfer theorem isolates the precise positive marginal-channel heat embedding and source/gap estimates needed for the conditional midpoint term. The full paired derivative remains equation (29) of [conditional-midpoint-response.md](conditional-midpoint-response.md). Its unequal-state gradient factors and signed cross-cut shells still need control. Use the selected above-one coefficients as data, not a uniform remainder theorem. The positive-coupling anchor and full cubic energy coefficient remain independent.

For the string route, use the derived NS ghost seeds and actual Ward cancellations instead of repeating the matter-null check. The next concrete test is the complete RR metric/preimage Ward amplitude with the allowed gauge lift and Jordan ghost image retained, followed by the quadratic RR source and shifted-state reconstruction in the same CCY field/PCO convention. Do not promote a matter subtotal to a physical mass.

Do not repeat unchanged checks or replace the target with a toy model or a single Fourier mode. Preserve failed routes and genuine scope restrictions. Before ending a batch, inspect the entire descendant tree. All nineteen descendants were checked terminal. New exact scripts passed, all 614 changed-document local links resolve and `git diff --check` passes. No research process remains running by this team.
