# Sixth-batch source record

Date: 2026-10-28. Completed inventory of the nine sixth-batch route packages. The unit [entry](../ENTRY.md) was reread in full. The [original problem](../input/81-n4-sym-index-dressed-entropy.md) and [input authority](../input/README.md) are unchanged. Earlier work is used through its recorded evidence status; old-unit and cache pins remain `fa83ee2114784bf15feb4deebdc192b9a7d71d37` and `3849a09b2b61bb6bf30c028093dedc8b27f6e213`.

This source integration performs no proof review, numerical rerun, main-report edit, or commit. The new analytic derivations await independent review. Only completed, saved outcomes are included in the result map.

## Actual cohomology remainder

[Macroscopic collision geometry](macroscopic-collision-geometry.md) constructs one actual subspace

\[
\mathcal J_N=K_{N,>\lfloor N/14\rfloor}
\cap\operatorname{im}[H^\bullet(F_N)\longrightarrow H_N],
\]

where \(H_N\) is the complete relative cohomology whose signed coefficients are the original \(c_N\), and \(F_N\) is the thickened block ideal with Levi color mass at most \(n/24\) and normal order \(R_N=\lfloor n/10\rfloor\), \(n=N^2\). An injection of the quotient into the sum of the two complementary spaces controls the overlap. This is an intersection of actual cohomology subspaces, not an assumed intersection of unrelated signed contour arrays.

At \(\alpha_*=(5,3,3,0)\), the exact bounds are:

| Discarded contribution | Local upper cap | Complete Gaussian upper cap |
| --- | --- | --- |
| Small-block common image, \(M_N=\lfloor N/14\rfloor\) | \(27319/4500<6.071\) | \(27319/4500+21/(121\kappa)<6.082\), \(\kappa\ge16\) |
| Thickened quotient, \(m_\lambda\le n/24\), \(R\le n/10\) | \(10851613/1800000<6.029\) | \(10851613/1800000+21/(121\kappa)<6.073\), \(\kappa\ge4\) |
| Complement of \(\mathcal J_N\) | \(<6.071\) | \(<6.082\), \(\kappa\ge16\) |

The evaluated improvement uses the global alphabet bound \(b(e^{-s})\le8/(9s^2)-e^{-3s}/3\) and retains exterior-generator contributions in the complete dimension bound. The inherited exact-complex, finite spectral restriction, and thickened quotient inputs are [signed-cohomology-complex.md](signed-cohomology-complex.md), [torsion-finite-stratum.md](torsion-finite-stratum.md), and [torsion-sector-bound.md](torsion-sector-bound.md). No quantum survival of individual classical classes is assumed. The fixed-window and whole-Gaussian errors preserve the original all-rank order and added-one convention.

The [joint-support companion](collision-rank-stratification.md) identifies the scalar subring of \(H_N\) with centered multisymmetric polynomials and proves
\(K_{N,>M}=\Gamma_{\mathcal Z_{N,>M}}H_N\), where \(\mathcal Z_{N,>M}\) is the locus of a joint three-scalar point of multiplicity greater than \(M\). A deterministic \(N(N-1)+1\) direction cover retains all module thickness. The scheme-level invariant input is [Vaccarino, math/0602660v2](https://arxiv.org/abs/math/0602660v2) and [Procesi, 1501.05190v1](https://arxiv.org/html/1501.05190v1#S1.SS2); reducedness of the commuting scheme is not assumed. Support, codimension, and the subquadratic growth of the scalar base do not bound generator multiplicities or their Euler imbalance.

The [derived-critical companion](collision-dt-identification.md) identifies the zero-derivative complex with coherent functions on the derived critical quotient of \(\operatorname{Tr}X_1[X_2,X_3]\), and the full complex with its restricted double-jet/BV quotient including positive-mode ghosts. Its cited geometric frameworks are [Benini–Safronov–Schenkel, 2104.14886v3](https://arxiv.org/html/2104.14886v3#S4) and [Bozec–Calaque–Scherotzke, 2006.01069v3](https://arxiv.org/html/2006.01069v3#S5.SS3.SSS2). Fixed-grade tests distinguish this coherent character from a derivative-free truncation, ordinary vanishing-cycle cohomology, and cyclically framed DT characters. [Davison's critical-CoHA theory](https://arxiv.org/html/1311.7172v5#S3) is not imported as a character-preserving comparison. No macroscopic signed entropy is evaluated by these identifications.

## Complete flavor depth

[Signed character reduction](signed-character-lower.md) defines the effective determinant depth
\(d_{\rm fl}(\lambda,v)=\min(\lambda_3,\lambda_3+v)\). Its complete low-depth flavor projection obeys a finite coefficient-prefix inequality bounded by \(6(J+2)^3\) times the original facet-strip mass. The inherited input is [normalized-pieri.md at `fa83ee2`](../../n4-sym-index-dressed-entropy/work/normalized-pieri.md), with rate \(\Phi_K(\delta)=2\pi\sqrt{K\delta}+O_K(\delta\log(e/\delta))\), uniform in rank. No old operator or heap argument was rerun.

For a depth cutoff \(D_N=o(n)\), the complete projected array has zero local and full-Gaussian quadratic rate. A low-depth representation can contain weights in an interior charge window; this is not merely deletion of boundary coefficients. Exact flavor-equivariance also permits the actual subspace \(\mathcal J_N^{>D_N}=P_{>D_N}\mathcal J_N\). Its error is the sum of the full low-depth sector and a high-depth isotypic subspace of the already bounded quotient. For a sufficiently small fixed \(\delta>0\), taking \(D_N=\lfloor\delta n\rfloor\) adds macroscopic depth to the joint collision/normal conditions with the same caps \(<6.071\) locally and \(<6.082\) for \(\kappa\ge16\). No numerical value of this \(\delta\) is asserted.

The supporting [parity filtration](signed-parity-filter.md) retains the complete CE complex. Its selected pair-fermion Koszul homology has exterior count at most \(N-1\); the finite filtration recovers the original Euler coefficients and induces the same associated-graded restriction on the actual collision kernel. Opposite-parity class examples with identical macroscopic flavor labels are Cartan visible and do not establish parity mixing in the retained kernel. The [BMN derivative completion](signed-bmn-character.md) gives the exact recovery
\(m_N(\lambda,v)=\sum_{s=\max(0,-v)}^{\lambda_3}e_N^{s+v,s}(\lambda-(s,s,s))\).
Its \(d_{\rm fl}+1\) admissible derivative sectors must be completed at macroscopic depth. The fine-graded BMN retract is not a signed lower bound after the physical charge quotient. These companions use the stated derived matrix complex and classical CE input, and obtain no new macroscopic signed lower rate.

The parent note also obtains an actual local lower rate **inside the inherited ordinary-core region**. At a fixed equal-electric center \(\alpha_0=(a_0,a_0,a_0,0)\) with known entropy \(S_0\), its explicit fixed positive collision/normal fractions make the quotient dimension rate at most \(S_0/4\). The [inherited rectangular multiplicity theorem](flavor-asymptotic.md) then gives, for the corresponding supported subspace,
\(\max_{q=0,1}|m_{\mathcal J_N}((k_N+q)^3,0)|\ge(c_0/2)N^{-9}e^{(n-1)S_0}\) at every sufficiently large integer rank. After a compatible fixed high-depth projection, both local rates of that sector equal \(S_0\) at the same center. This imports the complete ordinary-core contour theorem at its recorded status; it does not transport the anchor, enlarge its density range, or establish a finite-benchmark lower bound. These center-dependent cutoff fractions are distinct from the displayed benchmark fractions.

## Stronger scalar regulator and wrapping head

[Complete wrapping pressure](giant-small-source-pressure.md), with [the transport estimate](wrapping-dual-source.md) and [the fixed-regulator diagnostic](wrapping-rank-bootstrap.md), proves that both complete signed all-phase pressure limits are unchanged under
\(e^{-\tau/n}\mapsto\rho_N=e^{-\tau_N/n}\), with \(\tau_N\to\infty\), \(\tau_N=o(N)\). The quantitative normalized-index error is
\(A_N(\tau_N-\tau)/(cN+\tau_N)+O_\tau(\log N/N)\), where \(c=\tfrac14\log(1/t)\). The original scalar Cauchy cost is still subquadratic. This uses the completed exterior scalar disk in [scalar-uniformity-cover.md](scalar-uniformity-cover.md), not pointwise phase invariance.

At \(\delta_N=\tau_N/n\), the entire wrapping-kernel variation is at most \(2e^{\pi^2/(3\delta_N)}\), the complete stable index is at most \(C_te^{\pi^2/(6\delta_N)}\), and stable wrapping corrections have bound \(C_te^{\pi^2/(2\delta_N)}\). All have subquadratic logarithmic cost. More strongly, with \(L_t=2\sqrt{G(t)+1}\) and \(K_N=\lceil L_tn/\sqrt{\tau_N}\rceil\), the entire full-source tail \(k\ge K_N\) has supremum norm at most \(e^{-2n+o(n)}\). At \(t\le1/4\), the concrete choice \(\tau_N=\sqrt N\), \(K_N=\lceil4N^{7/4}\rceil\) gives tail rate at most \(-8/3\). The completed finite head preserves both original pressure limits. Equality with the pressure of the complete sum of projected-sector supremum norms is proved only for the upper limit, not the lower limit.

The companion diagnostic uses an actual full-source ray at fixed \(\tau\): the full index has rate zero, while its raw stable defect and every wrapping cutoff \(o(n)\) can retain rate \(\pi^2/(6\tau)\); the complete wrapping total variation has rate \(\pi^2/(4\tau)\). These are cancellation costs of a representation, not signed-index deconfinement. They disappear at the stronger regulator. The remaining diagonal term \(Q_{0,0}\Delta_N=\Delta_N/(x;x)_\infty\) prevents a source-independent contraction argument; the full signed finite head is still unbounded by the result.

The exact projected/Hall–Littlewood expansion and rank convolution are inherited from the unit's [assembly](giant-graviton-assembly.md), [edge theorem](projected-wrapping-pressure.md), and [middle completion](middle-wrapping-assembly.md). No continued brane contour, raw stable-defect estimate, or cumulative-rank lower bound replaces the original observable.

## Constructive boundary identity

[Constructive scalar pressure](constructive-scalar-pressure.md), with [the connected-source calculation](connected-scalar-pressure.md) and [the fermion boundary determinant](fermion-cluster-pressure.md), gives two exact mechanisms and a narrowly stated summation obstruction.

The scalar Cauchy determinant admits a fixed-field boundary factor \(C=e^{-B}e^{-A}e^Be^A\), with \(C-1\) trace class and \(\det C=\exp(\sum_m a_mb_m/m)\). The physical source is recovered by coefficient extraction followed by the Gaussian contraction, with its full SU prefactor. At fixed rank the complete physical mode limit is controlled; no grand-rank/Gaussian exchange is asserted. The first-source Ward identity \((1-x^m)\langle P_mP_{-m}\rangle_0=\sum_{k=0}^{m-1}n_k\) removes the thermal denominator exactly. The retained resolvent is nonnormal, and the present field estimates do not control its full Gaussian average.

On the physical moving phase \(x_N=e^{-\tau/N^2+i\pi/N}\), the fixed-degree scalar and actual-\(p\) Macdonald occupations degenerate to connected series with a limiting first-mode singularity before marker one at the target radii. This excludes a rank-independent summable absolute connected majorant, including after the actual-nome change of reference. It neither locates finite-rank singularities nor interchanges an infinite common-marker series with rank. The complete original index on the same arc has zero quadratic upper pressure by the full source-arc theorem. Rank-dependent subquadratic norms and signed finite-rank resummation remain possible.

The free-fermion context is [Murthy, 2202.06897v2](https://arxiv.org/html/2202.06897v2); the exact commutator identity is compared with [Basor–Conrey, 2306.13635v3](https://arxiv.org/abs/2306.13635v3). The fixed-degree Macdonald specialization is the one stated by [Haglund–Haiman–Loehr](https://pmc.ncbi.nlm.nih.gov/articles/PMC549509/). These inputs do not supply the missing physical large-field bound or turn the interacting actual-\(p\) reference into a free one-particle determinant. No full pressure or counterexample is obtained.

## Sharp gravitational tolerance

[Scalar pressure tolerance](scalar-pressure-tolerance.md), supported by [the full-domain core reduction](scalar-pressure-global-core.md), evaluates the exact comparison

\[
\Delta(\beta)=\sup_{\alpha\in\mathscr D}
[\widehat s_{\rm dress}(\alpha)-\beta h(\alpha)],
\qquad h(\alpha)=\alpha_2+\alpha_3+\alpha_4.
\]

For \(0<\beta<\pi/2\),

\[
\Delta(\beta)=\frac\beta2(s_\beta-1)^2(s_\beta+1),
\qquad s_\beta=\frac{-1+\sqrt{4+3\pi^2/\beta^2}}3.
\]

For \(\beta\ge\pi/2\), the supremum is zero and is not attained in the interior. The reduction uses [positive maximizing cores and majorization](geometry-structure.md) and the pinned old [global scalar plateau](../../n4-sym-index-dressed-entropy/work/geometry.md). It controls the full prescribed domain, including unequal charges and spins, rather than assuming a symmetric maximizer.

The original Cauchy transfer makes \(\mathcal P^+(t)<\Delta(-\log t)\) a sufficient condition for an interior counterexample, where \(\mathcal P^+\) is the all-phase pressure of the completed signed index. No such index bound is supplied by the geometry. Two certified rational targets are:

| Radius | Interior charge | Certified gravitational gap over Cauchy cost |
| --- | --- | --- |
| \(1/4\) | \((1,544/3375,544/3375,0)\) | \(>27/1000\) |
| \(2/9\) | \((1,1035/21296,1035/21296,0)\) | \(>191/62500=0.003056\) |

At radius \(1/4\), the good-set completion would suffice with \(\limsup\epsilon_N\le1/1000\) and \(\limsup N\mu_N\le10^{-7}\). At \(2/9\), the corresponding sufficient values are \(1/2000\) and \(2\cdot10^{-9}\). These are allowances for missing actual signed good-set estimates, not assertions that such estimates hold.

The [exact arithmetic script](scalar_pressure_tolerance_certificate.py) and [saved certificate](scalar-pressure-tolerance-certificate.json) report PASS for six fixed rational targets and the good-set allowances. They use rational Machin/atanh bounds and integer square roots, with no parameter scan. The saved record was read; the script was not rerun in this synthesis.

The completed [angular-radius addendum](angular-radius-convexity.md) proves finite-rank multivariable log-convexity of the actual signed torus supremum and uses \(p\leftrightarrow q\) symmetry to show that \(|p|=\sqrt{|xuv|}\) minimizes it with the other radii fixed. At \(|u|=|v|=1/4\), the balanced and equal-\(t\) angular radii have the same lower and upper pressure, while the anisotropic choice \(|p|=4/5\), \(|q|=5r_N/64\) has no smaller supremum. Its residual activity nevertheless satisfies \(|H_m|\le(41/59)^m\). This is an operator-estimation benefit, not a pressure reduction. An actual anisotropic pressure below \(27/1000\) would still settle the same \(\alpha_4=0\) conditional test; no such estimate is supplied.

## Complete-index tube bound

The completed companion [Macdonald product resummation](macdonald-product-resummation.md) bounds an actual phase sector at \(t=2/9\): on \(|\arg u+\arg v|_{\mathbb T}\le1/50\), with the scalar phase and the other two phase coordinates unrestricted, the complete signed-index upper pressure is below \(21/10000\). The normalized phase volume is \(1/(50\pi)\). The all-mode Herglotz identity keeps the full physical balance and SU factor; no nonnormal operator norm is substituted for the trace. The estimate holds for \(\tau_N\ge\tau_0>0\), \(\tau_N=o(N)\), including the fixed original regulator.

At \(\alpha_\dagger=(1,1035/21296,1035/21296,0)\), whose fixed comparison is \(S_\dagger=\pi\sqrt{2115}/968\), the tube's original local coefficient cap is \((1035/10648)\log(9/2)+21/10000\). Its gap below gravity is greater than \(239/250000\). The complete Gaussian cap adds \(3\log^2(9/2)/(4\kappa)\), preserving a strict gap for \(\kappa\ge2048\). Removing this sector has the corresponding target-decision equivalence, without assuming a lower bound.

The final [Macdonald product parent](macdonald-product-pressure.md) incorporates this bound and the complete one-row estimate from [macdonald-product-operator.md](macdonald-product-operator.md). With \(t=2/9\), \(\rho=58/63\), and \(M_t=\prod_{j\ge1}(1+t^j)/(1-t^j)\), the fully summed one-row diagonal trace obeys
\[
\sum_{D\ge0}|d_{N,(D)}[P_{(D)}]T_HP_{(D)}|
\le1+NM_t^2\bigl((1-\rho)^{-2/(1-t)}-1\bigr).
\]
Restoring all physical scalar/reference/SU factors gives uniformly subquadratic pressure on the entire phase torus. This full one-row sector can therefore be removed without changing either added-one pressure limit. A monomial-activity specialization also controls its whole trace, but is not substituted for the physical source.

The operator note rules out a simultaneous positive normal metric on an actual quarter-root family with \(N\equiv2\pmod4\); that same family's completed index has zero upper pressure by the tube theorem. The diagnostic is not an exponential operator-norm obstruction or a deconfinement theorem. The multirow completed product remains unbounded. Covering every scalar phase on one transverse tube does not meet the full-transverse hypothesis of the scalar good-set theorem. No uniform pressure bound or interior counterexample is obtained.

## Rational-root completion and limit

[Rational phase pressure](rational-phase-pressure.md), with [rational-block control](rational-block-control.md), proves the complete normalized recurrence \(P_N(\zeta)=P_s(\zeta)\) for every primitive root of order \(d\), \(N=dL+s\), \(0\le s<d\). The endpoint conventions are essential: \(P_0=e^{-G_{\rm phys}}\), \(P_1=1\), where \(G_{\rm phys}=\sum_m(f_m-x^m)/m\) is the complete regular SU singlet. The full transverse source is summed using the completed-current Wiener bound. Thus \(\log(1+|P_N(\zeta)|)=O_t(d^2+d\log(d+1))\) uniformly over every transverse phase, giving subquadratic center values for \(d=o(N)\). These are analytic values of the scalar-normalized function at the root, not values of the original pole-bearing index on its physical regulated circle.

The exact jet-length relation is \(\ell\le s+dk\) at normal order \(k\). Degree-\(N^2\) rectangular rank multipliers realize only \(\exp[-\Theta((N/d)\log(N/d))]\) suppression, so fixed-degree limits and root eigenvalues do not bound the remaining completed source. The [quarter-root note](quarter-root-pressure.md) gives an actual physical degree-two failure of multiplying separate spectral bounds, persisting on the regulated \(N\equiv1\pmod4\) sequence. That phase lies in the stable tube above; its finite-degree amplification is not deconfinement. Root jet order also does not bound individual string endpoint mass: the all-singleton vacuum current has mass \(N^2\) and nonzero jet zero, while the complete scalar sum is one.

The background root factorization is [Descouens–Morita](https://arxiv.org/abs/math/0611522); no independent physical-block factorization is inferred from it. No full-transverse quarter-root arc cap or rational cover is established. A prospective complete all-phase cap on one infinite rank subsequence would suffice to refute the original liminf equality, but a divisibility-selected sequence still needs the entire scalar circle controlled at each rank.

## Original cyclic simple caps

[Cyclic original current](cyclic-original-current.md), with [cap conversion](../tmp/cyclic-cap-conversion.md), evaluates the actual moving-orbit one-denominator-deleted caps at \(N=3m\):
\(\operatorname{Res}_{\mathcal C}^{\rm ordered}\mathcal K_{N,j}=(-1)^{j-b}(\mathcal A_m/C_W)\nu_b\), \(b=1,2\).
The anchored Fourier cofactor and effective tangent conversion cancel their two \(1/m\) factors. The original SU Cartan and Weyl normalization is retained. All six puncture residues and two specified handle amplitudes are bounded by \(C|\mathcal A_m|m^Ke^{\beta m}=\exp[O(m\log m)]\), including the neck pair and doubled boundaries.

This closes those local conversion and basis-amplitude factors. It does not bound the coefficients of the original cap chains in that basis. Anchor-orbit deleted equations have rank \(N-3\), so their individual faces are excess currents outside the simple-cap theorem. The full cubical assignment, chain differences, anchor faces, and original winding norm remain unresolved. All formulas remain on \(p=q\); no original local-window or Gaussian entropy sector is removed.

The [chain helper](../tmp/cyclic-incidence-chain-limit.md) gives a proper degree-two finite-map example in which one primitive input torus needs a further regular seam or the other sheet. It is a counterexample to that proposed general transport shortcut, not to physical cubical cancellation. The primary semialgebraic results of Basu–Karisani and Basu–Percival cited there do not supply the required integer coefficient-height bound in homological degree growing with rank. No quantitative original-current incidence theorem is imported.

## Complete signed amplitude near the unit scalar point

[Small-source signed saddle](small-source-signed-saddle.md), supported by [the compact-complex canonical calculation](../tmp/small-source-complex-gww.md) and [the direct angular comparison](../tmp/small-source-scalar-amplitude.md), evaluates the original amplitude uniformly on every compact subset of \(\operatorname{Re}z>0\):
\[
D_N(e^{-z/n})I_N
=1+\frac zN\mathcal H(u,v,p)+O(N^{-2}),
\qquad \mathcal H=\sum_{m\ge1}h_m(1),
\]
\[
I_N(e^{-z/n},u,v,p)
=\frac{e^{z/4}}{N!}\left(\frac n z\right)^{N-1}
[1+O(N^{-1})].
\]
The bounds are uniform on compact transverse-radius intervals in \((0,1)\) and all three transverse phases. The exact finite-rank Gaussian–Cauchy identity and positive-real estimates are imported from [gaussian-fredholm.md at `fa83ee2`](../../n4-sym-index-dressed-entropy/work/gaussian-fredholm.md); the first correction agrees with the inherited scalar wall derivative. The new complex remainder uses an exact canonical contour, with rare Gaussian fields bounded after coefficient extraction by \(Ce^{-cN^2+C_KN}\). No grand-rank/Gaussian exchange or gauge-thimble incidence is assumed.

There is also convergence \(D_NI_N\to1\) for \(x_N=e^{-(\tau_N-i\sigma_N)/n}\) under the sufficient conditions
\[
\tau_N\to\infty,\quad \tau_N=o(N),\quad
|\sigma_N|\le\chi\tau_N\quad(0<\chi<1),\quad
\frac{\tau_N}{N}e^{\sigma_N^2/\tau_N}\to0.
\]
For \(|\sigma_N|\le C\sqrt{\tau_N}\), the error is \(O_{t,C}(\tau_N/N)\). The parent gives the full finite-rank bound before this specialization. Both results provide eventual nonvanishing and zero quadratic raw pressure on their stated shrinking domains. They control neither a fixed nonzero scalar phase nor the full phase supremum. The complex GWW literature cited in the note supplies no missing all-mode relative comparison; the retained scalar activities \(x^m\) cannot be discarded merely because the regular source is small.

## Completion record

All nine parent packages and their relevant saved companions are included. No publication dependency remains. Exact rational certificates, bounded symbolic checks, and inherited proofs are identified above and were not rerun by this synthesis. The local ordinary-core lower is a refinement inside an established equality region; the actual sector and shrinking-domain bounds do not evaluate the complementary full signed pressure. The recorded full benchmark cap remains below \(8.133312\), with target \(S_*=\pi\sqrt{15}/2\). No new benchmark lower rate, enlarged original-index equality region, or interior counterexample is established.
