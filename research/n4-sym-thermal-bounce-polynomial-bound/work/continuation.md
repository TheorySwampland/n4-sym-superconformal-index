# Current research handoff

Owner explicitly ended the batch compute budget and requested a wrap, commit, push and goal pause on 2026-11-15. Twenty-eight natural batches are recorded; problem 117 remains unresolved. Resume only on Owner's instruction. Re-read [ENTRY.md](../ENTRY.md) in full, then this handoff and [the pause checkpoint](pause-checkpoint.md). Preserve the exact finite-rank sphere-to-flat prescription, unit-vacuum cubic probe and specified upper arc. No supersymmetric ensemble, zero-momentum replacement or pure-gravity limit is the target. Batch 27 was committed and pushed as `d796708`; this handoff records the subsequent work. Owner's four recent papers remain references only and were not broadly re-audited.

## Current advance

* **Positive core source now absolutely normalized:** [kk-central-core-trace-limit.md](kk-central-core-trace-limit.md) proves trace-norm convergence of the actual scaled positive inverse $A_\varepsilon^{-1}\to A_0^{-1}$, $\varepsilon=W^{-4/3}$, to the radial quartic oscillator. A common optical comparison $H_\varepsilon\geq-\partial_s^2-1/(4s^2)+cs^4$ gives a uniform $n^{4/3}$ eigenvalue lower bound and excludes spectral mass escaping to the far endpoint. [kk-positive-core-normalization.md](kk-positive-core-normalization.md) proves

    \[
    a(W,0)=\frac{\sqrt3}{\pi W}e^{\pi W/(2\sqrt2)}[1+O(W^{-1})],
    \qquad
    \frac{\pi W}{\sqrt3}e^{-\pi W/(2\sqrt2)}a(W,tW^{1/3})\to D(-t^2).
    \]

    The second limit is locally uniform for complex $t$, with fixed $t$ derivatives, and uses exactly the inherited determinant. No rate for trace-norm convergence or frequency derivative of that limit is claimed. The zero-momentum proof uses two actual endpoint Bessel Volterra maps and a fixed-interior Wronskian.

* **Actual wall limit and normalization correction proved:** [kk-negative-core-matching.md](kk-negative-core-matching.md) gives compact-real-$t$ oscillatory matching with $O_T(W^{-1/6})$ normalized error and the actual positive subtraction $m_+-c_{\rm UV}=O_T(W^{-2})$. [kk-actual-core-wall-limit.md](kk-actual-core-wall-limit.md) combines this with the exact quotient and positive normalization to prove

    \[
    \frac{\mathcal G_{\rm odd}(W,W^{1/3}t)}{W^2X}
    \longrightarrow-\frac{\pi^3}{8}\mathfrak R_0(e^{-i\pi/3}t).
    \]

    This is half the former conditional candidate, which is false as written for this projection. At $t=0$ the limit is $\pi^3/4$; the saved actual-equation diagnostic approaches it without subtracting large physical responses. The unchanged passive majorant now proves the weighted limit $\pi^3M_0/8$ and canonical spatial coefficient $(i\pi/16)\Omega^3XM_0$. Preserve the distinction between this exact wall projection and a lateral future-bounce sector; no median/Stokes interpretation or frequency-to-time transfer is inferred. The first-order moment $M_1$ is unchanged as a formal core quantity.

* **Actual first protected-order tail closed at the wall:** [kk-paired-horizon-born.md](kk-paired-horizon-born.md) gives the complete derivative as source-normalized self-bilinear Born integrals on the two inherited horizon contours, both avoiding the singular origin. It retains the varied horizon exponent, boundary flux and fixed-temperature conversion. [kk-outer-insertion-transfer.md](kk-outer-insertion-transfer.md) proves $W^{-4}(|\dot a_d/a_d|+|\dot b_d/b_d|)\leq C(1+\kappa^3)$. [kk-horizon-robin-variation.md](kk-horizon-robin-variation.md) proves $|\dot z_d|/W^4\leq C(1+\kappa^6)|z_d|$ in the same fixed-temperature convention. Their exact Möbius combination bounds the full actual first-order paired-response tail by

    \[
    \frac{|\dot{\mathcal G}_{\rm odd}|}{W^6|X|}
    \leq C(1+\kappa^8)e^{-c\min(\kappa^{3/2},\kappa W^{1/3})},
    \quad W\geq1,\quad\kappa\geq2.
    \]

    The compact inner variation, actual effective-order core matching and off-wall derivative passage remain open. No finite-correction origin condition has been introduced. These new derivations remain subject to separate review.

* **Conditional pressure comparison and an actual obstruction:** [conditional-pressure-contraction.md](conditional-pressure-contraction.md) proves the exact pressure contraction by Petz data processing and the Gibbs variational principle. [affine-source-pressure.md](affine-source-pressure.md) shows why its unrestricted global upper route fails: the protected marginal identity coefficient gives positive global affine-pressure curvature $3c_N\|w\|_2^2\delta^{-4}/(4\pi^2\beta)$ under the displayed Euclidean cutoff. Energy compensation does not remove these off-diagonal transitions. This does not prove conditional local pressure divergence. A filtered BKM pairing bound avoids replacing the actual damped tangent by the unfiltered source; its higher local Petz factor still needs control. The canonical nonlinear fermionic completion and Coulomb diagnosis retain regulator, source-representative and finite-sphere qualifications; no finite-sphere runaway or universal tilted-state nonexistence is asserted.

* **Actual string source coefficient and section dependence:** [rr-cubic-preimage-source.md](rr-cubic-preimage-source.md) computes all five actual CCY cubic $bc$ blocks: both mixed translation blocks are nonzero, both ground blocks vanish, and the indicated nonprimary test is $5/8$. [flux-threeform-picture.md](flux-threeform-picture.md) includes the nonzero $\eta e^{\phi/2}S/4$ term, explicit gauge conversion and off-shell correction. [rr-phi-ghost-four-point.md](rr-phi-ghost-four-point.md) gives the actual ordered four-R ghost kernel, whose raw round finite value is $64\pi/\sqrt2$ in its unphysical-test normalization. [rr-superghost-descendant-bra.md](rr-superghost-descendant-bra.md) and [rr-ghost-section-dependence.md](rr-ghost-section-dependence.md) show explicitly that an interior local-coordinate-section change modifies that finite ghost coefficient while leaving the old physical kernels and collision data unchanged. It is a source/field-redefinition effect, not a physical mass ambiguity. Complete the lower cubic picture image and choose or transport a complete compatible four-point section before the shifted-field solve.

## Batch 27 context

These previously completed results remain available; the new positive-source limit and wall coefficient above supersede their then-open normalization target.

* **Exact classical open connection now controlled:** [kk-open-horizon-quotient.md](kk-open-horizon-quotient.md) identifies an actual clockwise loop around the single physical horizon. At the wall, let $(a,b)$ be the positive central regular coefficients, $(a_-,b_-)$ their negative-pencil counterparts, $q_h=e^{-\pi\Omega/2}$, $Q^2=W^2+K^2$, and $m_+=b/a$. Then

    \[
    m_{\rm in}=\frac{b-q_hb_g}{a-iq_ha_-},
    \qquad b_g=-ib_--\frac{\pi Q^2}{4}a_-.
    \]

    The actual vector $f_+-q_hg$ cancels the outgoing horizon component. This is not a root of origin monodromy. The determinant identity gives $|a_-|\leq a$ and $|a-iq_ha_-|\geq a(1-|q_h|)$. [kk-negative-central-response.md](kk-negative-central-response.md) proves $|a_-|\leq e^{\pi/(4\sqrt2Q)}$ and polynomial $b_-,m_+$, including $K=0$. Hence for $W\geq1$, all $K\geq0$,

    \[
    |m_{\rm in}-m_+|\leq CL^6(1+\log L)
    e^{-\pi W/\sqrt2-W\mathcal D(K/W)/\sqrt2},
    \qquad L=1+Q.
    \]

    Fixed frequency/momentum derivatives retain that exponential with conservative $L^{10}(1+\log L)$ loss on fixed Cartesian complex neighborhoods for $W\geq W_0$. This is not a fixed angular wedge at unbounded frequency. The reflection-odd response is bounded because $m_+$ is real. Its leading oscillatory content is not yet identified with the pure future-bounce coefficient.

* **Uniform source action and exact resonant coefficient extraction:** [kk-central-source-action-bound.md](kk-central-source-action-bound.md) proves

    \[
    \frac{e^{-2}}{2\sqrt2}L^{-4}e^{\mathcal S}
    \leq a(W,K)\leq e^{\pi/4}e^{\mathcal S},
    \quad \mathcal S=\frac{W[\pi/2+\mathcal D(K/W)]}{\sqrt2}.
    \]

    The positive first-order system uses increasing $Z^2=x^4/(1+x^4)+K^2x^2+W^2x^6/(1+x^4)$; no uniform WKB assumption is needed. The normalized inverse source $a(W,0)/a(W,K)$ and every fixed derivative have the gap $e^{-W\mathcal D/\sqrt2}$ with polynomial loss. A fixed-polydisc determinant proof retains small negative real squared parameters by the $H_0$ gap. [kk-boundary-frobenius-bound.md](kk-boundary-frobenius-bound.md) constructs the actual resonant boundary pair by a contracting Volterra operator, fixes the zero finite source coefficient, and proves a uniform connection determinant. These are actual source/response bounds, not merely identities of actions.

* **Independent frequency-uniform classical momentum tail:** [kk-horizon-passive-impedance.md](kk-horizon-passive-impedance.md) proves $\operatorname{Re}z_d>0$ for the actual incoming column on the central ray, with $d\geq r_t=(K^2/Q^2)^{1/4}$. The proof is an exact dissipative contour identity. [kk-horizon-current-bound.md](kk-horizon-current-bound.md) gives $|\mathcal G_{\rm odd}|\leq\pi^2/(8a_db_d)$ for the positive outer transfer. [kk-passive-tail-envelope.md](kk-passive-tail-envelope.md) then gives, for $K=W^{1/3}t$, $W\geq1$, $t\geq2$,

    \[
    \frac{|\mathcal G_{\rm odd}|}{W^2e^{-\pi W/\sqrt2}}
    \leq C(1+t^2)e^{-c\min(t^{3/2},tW^{1/3})}.
    \]

    This has no extra positive frequency power and is an actual whole-response tail estimate. Choosing $d=2W^{-1/3}$ also gives compact-$t$ domination for $W\geq8$, hence an integrable majorant on the entire momentum ray. The identification of its weighted limit with the known core moment still requires the exponentially normalized actual fixed-core comparison in equation (30) of the passive-tail note. An algebraic whole-solution error is insufficient. If that comparison holds, the canonical spatial integral has coefficient $(i\pi/8)\omega^3XM_0$ with the stated phases. [kk-reflection-odd-sector.md](kk-reflection-odd-sector.md) shows that all repeated bounce powers survive reflection; within the known rational core channel their momentum-integrated repetition error has an additional $e^{-\pi W/\sqrt2}$, including the formal first-order insertion. No full-radial effective-order transfer follows from that algebra.

* **Conserved thermal response removed by a canonical path:** [isentropic-marginal-transport.md](isentropic-marginal-transport.md) proves at a finite canonical regulator

    \[
    \alpha_E=\frac{\operatorname{Cov}(V,H)}{\operatorname{Var}(H)},
    \quad V_\perp^c=V^c-\alpha_EH^c,
    \quad \frac{d\log\beta}{ds}=-\alpha_E,
    \quad \frac{dR}{ds}+i[\mathcal A_\beta,R]
    =-\beta R^{1/2}V_\perp^cR^{1/2}.
    \]

    This path keeps canonical entropy fixed and preserves the known vacuum residual. In a differentiable flat conformal plasma, $\alpha_E=-a_N'/(3a_N)=\langle M\rangle/\varepsilon$ and $\beta\propto a_N^{1/3}$. The retained strong-coupling value is $15\zeta(3)\lambda^{-3/2}/16$. No local norm decrease or exact pressure monotonicity is inferred. The remaining source is $M-\alpha_ET_{00}$; actual protected sphere states show that it still has diagonal matrix elements and cannot be removed by a commutator filter. Its conditional embedding, unequal-state gradients and cross-cut bounds remain open.

* **Unequal-gradient scalar criterion:** [unequal-gradient-moment.md](unequal-gradient-moment.md) bounds both centered gradients by actual local Petz moments $M_{2q-1},M_{2q}$ and retains the exact reference modular filter for $1<q\leq2$. Its entropy-pressure corollary is more useful for rank growth: a centered local Petz cumulant $\psi_P(2\epsilon)\leq b c_N\epsilon^2$ and conditional source pressure $\Psi_\rho(\pm t;W)\leq a c_Nt^2/2$ at $t=\epsilon\sqrt{2b/a}$ imply $|\mathcal J_q^{\rm mid}|\leq\beta q c_N\sqrt{2ab}$. This applies to $\mathcal E_B(V_\perp^c)$ on the isentropic path. The required local scalar estimates are unproved; an extensive global pressure cannot replace the conditional pressure. The higher reference Petz moment does not have a general restriction monotonicity at its order.

* **Restricted off-shell RR Ward test closed:** [rr-analytic-preimage-ward.md](rr-analytic-preimage-ward.md) retains

    \[
    Q\Lambda=\delta b+2\ell c_0\beta_0b,\qquad
    X_0\delta b=\frac\ell2a_\chi,\qquad
    X_0(c_0\beta_0b)=-\frac14a_\chi.
    \]

    The last coefficient is the sum of the actual $-1/2$ and $+1/4$ PCO ghost allocations. The full picture image cancels before shell restriction and quadratic-metric momentum differentiation, closing the allowed positive-mode-constrained preimage family against the leading physical ket. [rr-intrinsic-preimage-defect.md](rr-intrinsic-preimage-defect.md) keeps the nonzero partial matter image $k[-2228R/567+5\sqrt{70}W/567]$ as a diagnostic, not a Ward violation or mass. [rr-closed-jordan-image.md](rr-closed-jordan-image.md) and [rr-preimage-source-block.md](rr-preimage-source-block.md) specify both chiral ghost companions and the unresolved full quadratic reconstruction $S_{R,2}=-\ell_2J_0-\ell_1(D_aJ_0+J_1)-Q\rho_2$. [flux-threeform-ghost.md](flux-threeform-ghost.md) finds an actual nonzero $-\partial\phi/2$ companion canceling an NS84 $L_1$ defect; it survives the reflected scalar contraction. The full source and physical mass remain uncomputed.

## Previous batch context

The following batch-26 record is retained for the ingredients used above. Its then-open classical numerator and restricted RR Ward test are advanced by the current results; the wider effective-order and finite-rank gaps remain.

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

On a later authorized resume, the most concrete classical task is to relate the now-proved exact wall projection and its corrected coefficient to the selected lateral frequency-to-time continuation. Do not identify it with the full future-bounce sector by name alone. For the first effective correction, the exact contour insertion and actual tail bound are now available: prove compact inner control and match the actual exponentially normalized insertion to its finite-detour core variation, with the corrected observable convention. This is the remaining step toward an $M_1$ weighted limit. Off-wall derivative control and all-order finite-rank remainder remain separate. Do not repeat the completed positive determinant or zeroth-order compact matching calculations.

For interacting comparison, retain the actual recovered-state restriction in the conditional pressure or use the filtered BKM pairing with a controlled local Petz ratio. The unrestricted affine global pressure route has the newly proved ultraviolet obstruction even for compact spatial smearing; it cannot be replaced by a renormalized nonlinear coupling pressure. Apply the remaining estimates to $M-\alpha_ET_{00}$ on the isentropic canonical path. The local centered Petz cumulant, conditional pressure, reference escort and signed cross-cut shells still need actual SYM estimates. Thermodynamic differentiation and the local sphere-to-flat derivative remain separate limits; the positive-coupling anchor and full cubic energy coefficient remain independent.

For the string route, finish the full picture image of the actual lower cubic $bc$ blocks, specify a complete compatible four-point local-coordinate section or carry its explicit field redefinition, and assemble the modified quadratic source before solving the shifted-field equation. Both Jordan companions and the actual NS84 ghost source remain essential. The raw ghost round finite part and old matter subtotal are not physical masses. No further mass fitting, unchanged Ward check or broad source audit is needed.

Owner requested this pause because the batch compute budget was exhausted. No new subagent or research step was started after that request; running agents saved their current step and stopped. The entire descendant tree was inspected: all twenty-two descendants are terminal and all known research processes have completed. The final document and commit checks are recorded in the pause checkpoint. Resume only on Owner's instruction; the research proposition remains unresolved.
