# Current research handoff

Owner resumed the goal on 2026-11-15 after the earlier quota pause. Twenty-four natural batches are recorded; problem 117 remains unresolved and the goal remains active. Re-read [ENTRY.md](../ENTRY.md) in full after an interruption. The finite-rank sphere-to-flat limit and specified upper arc remain fixed. The historical stop in [pause-checkpoint.md](pause-checkpoint.md) is not an instruction to pause the resumed goal.

## Current advance

* **Uniform vacuum score and its sphere limit:** [auxiliary-ads-uniform-score.md](auxiliary-ads-uniform-score.md) realizes the protected dimension-four module as an auxiliary canonical massless AdS scalar, using its exact Hilbert-space normalization and wedge Tomita data. It evaluates the projected local BKM form of the actual uniform marginal vacuum residual:

    \[
    I_B=\frac{4c_N}{15r}\int_0^rdu\,u^{-3}(r^2-u^2)^{5/2}[\Phi'(u)]^2
    \leq c_N\min\{30752\zeta(5)^2r^8/105,\;8\zeta(5)r^4\},
    \quad r=R/\beta.
    \]

    The two constants are the respective small- and large-ball asymptotic constants. [uniform-marginal-renyi-score.md](uniform-marginal-renyi-score.md) proves an $O(c_N)$ above-one tangent bound using imaginary modular flow. One explicit choice is $a=\min\{1/8,\pi^{-1}\arctan(1/(4r))\}$ and $q_0=(1-a)^{-1}$. [sphere-marginal-vacuum-limit.md](sphere-marginal-vacuum-limit.md) retains the exact cylinder profile and uniform source, proving $I_q(\delta_{\mathcal R}-\delta_\infty)=O(c_N(\beta/\mathcal R)^4)$ for all $1\leq q\leq q_0$ and all actual finite ball restrictions. The earlier representative's graph-domain failure remains valid but is no longer an obstruction to the projected local metric. None of these results treats full SYM as Gaussian or uses a gravitational entropy approximation. They close the specified protected vacuum residual, not a full thermal coupling derivative.

* **Momentum-dependent formal core response:** The complete probe kernel remains in [kk-lower-kernel.md](kk-lower-kernel.md) and its radial reduction in [kk-radial-normal-form.md](kk-radial-normal-form.md). Do not recompute those inputs. [kk-core-projective-reduction.md](kk-core-projective-reduction.md) reduces the actual high-pole perturbation to three regular connection-parameter derivatives and gives

    \[
    F(\kappa)=\left.\partial_\Gamma\mathfrak R_0^{\rm tr}\right|_0
    =\frac{5905\pi^2}{3456}+17.0626573690\,e^{-i\pi/3}\kappa^2+O(\kappa^4).
    \]

    Here $\Gamma=\gamma\Omega^4$ and $\Omega=\omega/r_0$, $r_0=\pi/\beta$. The auxiliary core index is distinct from the boundary index $\nu=1$. [kk-core-momentum-bound.md](kk-core-momentum-bound.md) proves entire dependence on $\kappa^2$ with order at most $3/4$. [kk-core-decay-sector.md](kk-core-decay-sector.md) proves decay of the canonical connection and its regular parameter derivatives on closed subsectors of $-\pi/2<\arg\kappa<-\pi/6$. Consequently $|F|\leq C(1+|\kappa|)^{12}e^{-c|\kappa|^{3/2}}$ there. The positive real ray grows instead; it is not a convergent moment prescription.

* **Local coefficient and endpoint transfer:** [kk-boundary-resonance.md](kk-boundary-resonance.md) fixes the unit-normalized retarded one-bounce prefactor to $(i\pi^3/4)(\omega^2-k^2)\mathfrak R_0e^{i\omega t_b}$. [kk-local-bounce-moment.md](kk-local-bounce-moment.md) gives the finite real moment

    \[
    M_1=\int_0^{e^{-i\pi/3}\infty}\kappa^2F(\kappa)d\kappa
    \]

    and the conditional first-order local coefficient $\beta^6\delta_\gamma G^\gamma\sim-315\gamma M_1/[\pi^2(z-z_b)^8]$. The sign and nonvanishing of $M_1$ are not proved. The inherited observable multiplies this by $z^6$, with $z_b^6=i/8$. [local-momentum-cycle.md](local-momentum-cycle.md) proves an exact exterior pole cone and a finite-pole-free coupled cycle along the prescribed arc; the first-order insertion has no new finite poles where the classical source coefficient is nonzero. The actual arc forces the frequency contour toward the reconstruction wall $\arg\omega=\pi/4$, so fixed-subsector error estimates do not suffice. Equation (18) of the local-moment note gives the needed wall-uniform derivative symbol condition. Equation (24) isolates the full weighted momentum error.

    The exact next finite-frequency core potential is also computed: with $\varepsilon=\Omega^{-4/3}$, $\mathcal Q=Q_0+\Gamma B+\varepsilon(C+\Gamma B_1)+\cdots$, where $C=q^3/2+\kappa^2q/4+5/4$ and $B_1=-327/(2q^3)-12\kappa^4/q^4-521\kappa^2/(2q^5)-5565/(16q^6)$. A finite-contour derivative error is bounded by $C|\varepsilon|R^2e^{CR^{3/2}}$. This controls a slowly growing logarithmic core aperture, not the full radial tail or its boundary data. Noncompact arcs, the $k/\omega=O(1)$ region, and all-order finite-$\Gamma$ dynamics remain open.

* **Full scalar four-point and field frame:** [full-nsns-four-point.md](full-nsns-four-point.md) and [full-quadratic-subtraction.md](full-quadratic-subtraction.md) complete the canonical $(B,D,R)$ interaction component

    \[
    D_4=\frac{k}{8}\begin{pmatrix}21&-\sqrt{231}&0\\-\sqrt{231}&11&0\\0&0&16\end{pmatrix},
    \quad k=f^2/16.
    \]

    Its bright expectation is $37k/16$. Both massive and background logarithms cancel at matrix level against the state and metric stubs. The source's single outer half is fixed in [ccy-modified-amplitude-normalization.md](ccy-modified-amplitude-normalization.md); its inconsistent isolated prose is recorded as an apparent typo, not an author correction. [nonlinear-puncture-counterterm.md](nonlinear-puncture-counterterm.md) excludes additional finite analytic cutoff-jet terms for these kernels. [bright-radial-frame.md](bright-radial-frame.md) computes normal-frame $-33k/256$ and scalar-similarity $-25k/14$ terms. [product-scalar-pullback.md](product-scalar-pullback.md) completes the TT-to-product-RNC singlet operator identity without an arbitrary mass shift. The [flux polar frame](flux-polar-frame.md) now fixes the previously missing on-shell sphere-momentum eigenframe: the actual IIB supercharge congruence has constant polar factor, so the extreme bright state is unchanged in the transported charge frame and the difference jet vanishes.

    The assembled $259567k/20736$ is still a radial-family accounting value, not a physical mass. What remains unverified is reconstruction of the full second-order BRST fluctuation, including the metric insertion's ghost/superconformal-descendant outputs and its compatible RR picture image, into the shifted scalar vertex of CCY equation (2.33). Projected physical coefficients alone do not prove that reconstruction. No spectrum value has been used to fill an entry.

Owner's four supplied papers remain references only, as recorded in [input/README.md](../input/README.md). Their relevant classical normalization and inherited $j=0$ crossing are in [recent-continuation-reference.md](recent-continuation-reference.md). Do not conduct a broad re-audit. All new derivations remain subject to separate review; no proof or counterexample to problem 117 is claimed.

## Next concrete task

For the actual probe, use the finite coefficient and the exact coupled cycle to tackle the full exterior transfer: a weighted momentum error for the complete first-order radial response and frequency derivatives uniform up to the reconstruction wall. The finite-contour bound already permits a slowly growing core window. Prove the remaining full tail instead of identifying it with the decaying core tail. Evaluating or proving nonvanishing of the signed moment is a separate possible calculation. Even a complete first-order local asymptotic would still require a controlled higher-order continued remainder to decide the finite-rank endpoint bound.

For interacting comparison, the protected uniform vacuum leg and its specified sphere limit are now closed at tangent order. Concentrate on the conditional thermal midpoint marginal insertion, the near-boundary paired connection, and their unequal thermal-vacuum escort norm. A positive coupling anchor and finite-displacement control remain necessary. Neither the auxiliary vacuum scalar nor its tangent Hessian determines those thermal data. The full cubic energy coefficient remains independent.

For the massive string route, do not repeat the full scalar four-point matrix, invariant gap, sphere polar jet, or coordinate pullback. The remaining concrete matching task is the second-order BRST/ghost/picture reconstruction in one compatible off-shell field convention. Keep the actual physical projections and frame subtotals distinct until that test is passed. Continue using factorized chiral matrices and do not fit a coefficient to $20/L^2$.

The previous free collar and Gaussian caloron results remain available but do not currently close either exact-theory gap. The original goal remains a rank-uniform bound on the exact thermal overlaps or their prescribed continued sum. Difficult unresolved estimates are not a request to pause or a claim of completion. Do not repeat unchanged checks without a concrete issue. Check the entire descendant tree before ending a batch.

The new exact projective reduction, overlap potential, string four-point, cutoff-jet, scalar pullback and flux-frame calculations have executable records. The vacuum score and sphere-limit proofs retain explicit normalization, real-space identification and quantitative bounds. All thirteen descendants were checked terminal; twelve completed and one stopped at a usage limit after saving its results. The new exact scripts completed successfully before that stop. The saved final frame proof and remaining BRST criterion were inspected on resume. Changed local links resolve, `git diff --check` passes, and no research process remains running by this team.
