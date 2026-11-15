# Current research handoff

Owner resumed the goal on 2026-11-15 after the earlier quota pause. Twenty-three natural batches are now recorded; problem 117 remains unresolved and the goal remains active. Re-read [ENTRY.md](../ENTRY.md) in full after an interruption. The finite-rank sphere-to-flat limit and specified upper arc remain fixed. The historical stop in [pause-checkpoint.md](pause-checkpoint.md) is no longer an instruction to keep the resumed goal paused.

## Current advance

* **Complete first eight-derivative probe kernel:** [kk-lower-kernel.md](kk-lower-kernel.md) computes the four remaining direct functions, with $w=r^{-4}$:

    \[
    d_r=-90w^2+336w^3,\quad d_t=54w^2+192w^3,\quad
    d_x=1014w^2-1600w^3,\quad
    d_0=-4050w^2+3456w^3+135w^4/4.
    \]

    It includes the full linear metric/five-form Hessian, the second metric/volume jet $-14040w^4q^2$, and both compact-to-AF/Einstein singlet maps, whose net scalar shift is $-9w^4/4$. Weighted Bochner reduction must precede radial EOM elimination to keep the field change horizon regular. The temporal quartic terms cancel and $d_r(1)=d_t(1)=246$. Equations (21) and (23) give the complete first-order response insertion and temperature conversion. The convention and boundary terms travel with the four functions.

* **Actual probe core and inherited formal connection:** [kk-radial-normal-form.md](kk-radial-normal-form.md) derives the complete optical and Liouville equation. The fixed-temperature primitive has coefficient $79/3$, replacing the background-only $55/3$; all horizon residues still cancel. For $r=\omega^{-1/3}y$, $k=\kappa\omega^{1/3}$ and $\Gamma=\gamma\omega^4$,

    \[
    \xi=-\tfrac13(y^3+79\Gamma y^{-9}),\qquad
    \frac V{\omega^2}=-\frac9{4y^6}-\frac{\kappa^2}{y^4}
    +\Gamma\left(48\kappa^4y^{-14}+1747\kappa^2y^{-16}+\frac{54567}{4}y^{-18}\right).
    \]

    Thus the full correction survives at zero spatial momentum. In $q=y^2$, its canonical potential deformation is $-237/(2q^5)-12\kappa^4/q^6-2221\kappa^2/(4q^7)-144153/(16q^8)$. [kk-core-first-variation.md](kk-core-first-variation.md) evaluates the inherited formal coefficient

    \[
    \mathfrak R_0^{\rm tr}(\Gamma,0)=-2+\frac{5905\pi^2}{3456}\Gamma+O_{\rm formal}(\Gamma^2).
    \]

    The fixed-detour Hankel contour is finite; the coordinate contribution cancels exactly. These are first-order outer matching data where $|\Gamma|/|y|^{12}\ll1$, not a controlled inner solution at finite $\Gamma$. No damping or cutoff inference is made.

* **Vacuum modular tangent in interacting SYM:** [vacuum-marginal-modular-score.md](vacuum-marginal-modular-score.md) bounds the full local BKM metric for the compact-source residual and the spatially separated connection. [vacuum-renyi-tangent.md](vacuum-renyi-tangent.md) gives an $O(c_N)$ sandwiched Rényi Hessian bound uniformly on a fixed above-one order interval and every actual finite ball restriction, at every coupling. This is infinitesimal vacuum control, not a finite-state Rényi or unequal thermal-escort bound. [uniform-marginal-local-representative.md](uniform-marginal-local-representative.md) constructs the uniform bulk residual's local representative $r_{\rm loc}(m,k)=(E_m(k)/m)g_\beta(m)\widehat w(k)$ with $w=1$ on the ball. Its finite norm gives an ordinary $O(\sqrt{c_N})$ local response without spectator volume. The calculated special-conformal endpoint excludes the graph-domain estimate; the signed BKM form remains unevaluated.

* **Finite coupled string source resolved:** [rr-enlarged-flux.md](rr-enlarged-flux.md) computes the complete fifteen-dimensional invariant flux spectrum $\zeta_B\{+8,-8,+4^{[3]},-4^{[3]},0^{[7]}\}$. The new packet closes as $V_0W=4\zeta_BC$, $V_0C=4\zeta_BW$. The bright eigenvalues are simple, with gap $mf$ in mass-squared units. [rr-coupled-resolvent.md](rr-coupled-resolvent.md) and [product-scalar-metric.md](product-scalar-metric.md) give the complete raw metric source and its explicit $O(f/m)$ state response; the leakage need not cancel at quadratic eigenvalue order. The [full off-diagonal RR four-point kernel](rr-offdiagonal-four-point.md) vanishes. The [full diagonal component](rr-full-diagonal-four-point.md) instead has round finite part $-16\pi m^2$, massive-channel log residues $128m^2$ and background-collision residue $32m^2$. Keep its local-coordinate/background subtraction dictionary. No physical mass is claimed.

* **Owner's reference update:** All four supplied papers are recorded in [input/README.md](../input/README.md), expressly as references rather than solutions. [recent-continuation-reference.md](recent-continuation-reference.md) uses the classical Stokes normalization and integer-resonance reconstruction where needed. The inherited upper-arc scalar contour fixes $j=0$, reproducing $H_0^{(1)}+2H_0^{(2)}$ at zero momentum. The $\nu=1$ reconstruction residue is retained. No broad independent re-audit is needed.

The earlier massless free collar theorem and widening convergence remain in [massless-cube-convergence.md](massless-cube-convergence.md), with additive species cost. Further free extensions are not the priority. The Gaussian caloron theorem remains in [caloron-global-cycle.md](caloron-global-cycle.md); its screened strong-coupling transfer is still absent. All new derivations remain subject to separate review. No proof or counterexample to the original proposition is claimed.

## Next concrete task

For the actual probe, the fixed-order quadratic vertex is now closed. Do not recompute its lift or principal coefficient. Use the supplied canonical core deformation and fixed ray to obtain the nonzero-spatial-momentum connection response and exterior matching. The zero-momentum derivative is only one slice of the local correlator, which integrates spatial momentum. A controlled completion and continued remainder at $\Gamma=O(1)$ remain the real dynamical target; treating the truncated singular equation as exact does not supply them. Higher effective interactions can compete at $\omega\sim\lambda^{3/8}$.

For interacting local comparison, the concrete vacuum target is the signed form $\langle r_{\rm loc},K_B/(1-e^{-K_B})r_{\rm loc}\rangle$, or the projected real-space variational norm. The failed absolute-generator estimate does not prove divergence. The protected module is known explicitly, but a speculative auxiliary-bulk interpretation has not been assumed. Independently, bound the conditional thermal midpoint marginal and near-boundary paired source in the unequal thermal-vacuum escort norm, through the continuum and prescribed flat limit. The compact-source vacuum Hessian cannot be substituted for this missing relative-state comparison. The full cubic energy coefficient remains an independent requirement.

For the massive string route, the first-level invariant flux gap and off-diagonal state response are now computed. The next bounded task is the full NSNS diagonal modified four-point matrix and a common massless-background/local-action subtraction, including the nonzero collision residue of the full Freund–Rubin source. Continue using factorized $160\times160$ chiral contractions, not dense $25600\times25600$ matrices. Canonical and equation frames have different raw metric subtotals and must carry their pairing and cubic maps. Do not fit a coefficient to $20/L^2$.

The original goal remains a rank-uniform estimate on the exact thermal overlaps or their selected continued sum. These unresolved mathematical steps are not a request to pause or a claim of completion. Do not repeat unchanged checks without a concrete issue. Before ending each batch, inspect the entire descendant tree rather than inferring its state from parent completion.

At the twenty-third batch boundary, the new exact supercurvature, nonlinear field-conversion, radial normal-form, invariant-flux and metric-response calculations completed successfully. The contour variation includes an exact coordinate-cancellation check. All twelve descendants were checked terminal. The 529 changed-document local links resolve and `git diff --check` passes. No research process is left running by this team.
