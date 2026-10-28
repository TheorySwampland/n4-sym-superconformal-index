# Signed entropy of the complete scalar-divisor channel

Date: 2026-10-28. Eighth analytic batch. Status: evaluated signed derived-divisor channels and a finite-rank coefficient-pressure constraint, awaiting independent review. The entry, current report, seventh parity/module notes, and eighth coordination checkpoint were read. No numerical study, report edit, commit, or quantum-survival assumption was used.

The scalar-divisor residuals can be regrouped into two complete derived channels, retaining both quotient and annihilator cohomology. Their assembly admits a quantitative bound: taking absolute values after the two completed coefficient arrays loses only a rank-independent factor. One channel alone has exactly the same quadratic global coefficient pressure as the actual retained character. Thus cancellation between these two completed arrays cannot create an exponential loss in that global weighted norm. This statement does not identify their local-window rates at an uncontrolled density.

Each physical-divisor channel also has an evaluated positive signed entropy. At every sufficiently large fixed point of the inherited unequal onset and its scalar-dressed plateau, both original local rates equal the prescribed entropy \(S_s\), even though every homology class of the channel is annihilated by its scalar divisor at first order. These are actual gauge-invariant, derivative-complete channels of the collision/normal cohomology. They are not arbitrary supported modules or unprojected local Euler factors.

The full-index region used for this evaluation is inherited. No new equality region, finite-benchmark rate, or counterexample is established. The individual saturated terms from the seventh batch are not separated from their torsion corrections.

## Actual residual and finite contraction

Let \(M_N=\mathcal J_N\) be the actual collision/normal ideal of the seventh batch, with the same fixed cutoffs

\[
M_{\rm coll}=\max\{1,\lfloor N/14\rfloor\},\qquad
\dim\mathfrak l_\pi\le N^2/24,\qquad
R_N=\lfloor N^2/10\rfloor.
\tag{1}
\]

It is a subspace of the complete classical relative cohomology \(H_N\), whose supercharacter is the specified \(SU(N)\) index. The original physical relation remains \(pq=x_1x_2x_3\). Write

\[
X=X_1,\qquad Y=X_2,\qquad Z=X_3,
\qquad
g=\operatorname{Tr}X^2,
\qquad E=\operatorname{Tr}(X^2Y).
\tag{2}
\]

As in the original scalar-divisor identity, the domain here is \(\mathcal J_N\) before the high-depth isotypic projection. Preservation of that projection or of the separate nilpotent-slice kernel by the new homotopy is not assumed. No intersection with those additional kernels is asserted for the derived channels.

The odd action from [collision-parity-module.md](collision-parity-module.md) is

\[
\delta\Psi_{12}=X,
\qquad\delta\Psi_{23}=-Z,
\qquad\delta F=2\Psi_{13},
\tag{3}
\]

with zero action on the other generating fields. It changes physical charge by \(-e_2\), preserves every derivative mode and color ideal, and supercommutes with \(Q\).

The new [spectral companion](scalar-divisor-spectral-bound.md) constructs the full odd homotopy

\[
\mathsf h\lambda(z)=Y(0)-Y(z),\qquad
\mathsf hX=\Psi_{12},\qquad
\mathsf hZ=-\Psi_{23},\qquad
\mathsf h\Psi_{13}=F,
\tag{4}
\]

with zero action on \(Y,\Psi_{12},\Psi_{23},F\). It obeys

\[
\mathsf h^2=0,
\qquad\{Q,\mathsf h\}=-\mathcal L_{Y(0)},
\qquad\{\delta,\mathsf h\}=\nu,
\qquad \nu=n_1+n_3.
\tag{5}
\]

The middle term is a gauge transformation and vanishes on the invariant complex. The positive-current term in (4) is essential for this identity; no derivative truncation is made.

In fine degree \((n_1,n_2,n_3;r,s)\), the original charges satisfy \(a_i=n_i+s\). Consequently

\[
\nu=a_1+a_3-2s\ge|a_1-a_3|.
\tag{6}
\]

Let \(M_N^+\) be the \(\nu>0\) part, and let

\[
\mathcal K_N=\ker(\delta:M_N^+\to M_N^+).
\tag{7}
\]

Equation (5) contracts the \(\delta\)-complex and gives an actual direct sum

\[
\boxed{
M_N^+\cong\mathcal K_N\oplus\mathsf h\mathcal K_N,
\qquad
\operatorname{sch}M_N^+=(1-x_2)\operatorname{sch}\mathcal K_N.}
\tag{8}
\]

Both the collision kernel and the full normal-order ideal are preserved. The identity therefore concerns the actual retained cohomology, not a first page whose remaining differential has been omitted.

The \(\nu=0\) contribution is supported on \(a_1=a_3\). It is absent from every fixed intensive window with \(\alpha_1\ne\alpha_3\), for sufficiently large rank. Both the finite dressed benchmark and the current small-charge test have \(\alpha_1>\alpha_3\).

## Complete physical-divisor assembly

For \(w=g,E\), use the two-term Koszul complex on the actual space \(\mathcal K_N\):

\[
\mathbf D_w(\mathcal K_N)
=\bigl(\mathcal K_N\otimes\Lambda(\varepsilon_w),
\quad d(\varepsilon_w k)=wk\bigr),
\]
\[
\operatorname{wt}(\varepsilon_g)=x_1^2,
\qquad
\operatorname{wt}(\varepsilon_E)=x_1^2x_2.
\tag{9}
\]

Its homology is

\[
H_0=\mathcal K_N/w\mathcal K_N,
\qquad
H_1=\varepsilon_w\operatorname{Ann}_{\mathcal K_N}(w).
\tag{10}
\]

Each homology space is annihilated by \(w\) at first order. Its parity includes the odd Koszul generator. Both endpoints are retained; regularity of \(g\) or \(E\) on the unsaturated space is not assumed.

Put

\[
F_N=\operatorname{sch}M_N^+,
\qquad A_N=\operatorname{sch}\mathbf D_E(\mathcal K_N),
\qquad G_N=\operatorname{sch}\mathbf D_g(\mathcal K_N).
\]

Then

\[
\boxed{
A_N=\frac{1-x_1^2x_2}{1-x_2}F_N,
\qquad
G_N=\frac{1-x_1^2}{1-x_2}F_N,
\qquad F_N=A_N-x_2G_N.}
\tag{11}
\]

All quotients by \(1-x_2\) use the original positive grading. Every coefficient of every complex in (9) is finite. No localized Euler series is formed.

This is a regrouping of the seventh-batch residual, with its \(S\)-torsion restored. More explicitly, write

\[
S=g\left(P_4-P_2^2/N\right),\qquad
T_N=\operatorname{Tor}_S M_N,\qquad
\overline M_N=M_N/T_N,
\qquad \overline K_N=\ker\delta\text{ on }\overline M_N^+.
\tag{12}
\]

The homotopy \(\mathsf h\) preserves \(T_N\): differentiating an annihilating power of \(S\) requires only one additional power. Thus the projector \(\delta\mathsf h/\nu\) gives an exact kernel sequence

\[
0\longrightarrow\ker\delta|_{T_N^+}
\longrightarrow\mathcal K_N
\longrightarrow\overline K_N\longrightarrow0.
\tag{13}
\]

On the regular quotient, the prior residual \(C_N=\overline M_N/(\overline K_N\oplus O\overline K_N)\) identifies with
\(\Pi x_2(\overline K_N/g\overline K_N)\). Applying (9) to (13) therefore gives

\[
\begin{aligned}
A_N&=\operatorname{sch}(\overline K_N/E\overline K_N)
+\operatorname{sch}\mathbf D_E(\ker\delta|_{T_N^+}),\\
G_N&=-x_2^{-1}\operatorname{sch}C_N
+\operatorname{sch}\mathbf D_g(\ker\delta|_{T_N^+}).
\end{aligned}
\tag{14}
\]

The additional terms are actual derived quotients of the torsion contribution. They are not neglected errors. Combining (14) in the order (11) recovers the full original three-term residual on the positive sector.

## Finite-rank coefficient-pressure constraint

For legal physical radii, let \(\|H\|_\rho\) denote the complete four-charge coefficient \(\ell^1\) norm, after all Euler signs and gauge projection have been assembled. Put

\[
r=|x_1|<1,\qquad u=|x_2|<1.
\]

The [module companion](scalar-divisor-module-bound.md) proves the finite-rank inequalities

\[
\boxed{
\frac{1-u}{1+u}\|F_N\|_\rho
\le\|A_N\|_\rho
\le\frac{1+u}{1-u}\|F_N\|_\rho,}
\tag{15}
\]

\[
\boxed{
\|F_N\|_\rho
\le\|A_N\|_\rho+u\|G_N\|_\rho
\le\frac{1+3u}{1-u}\|F_N\|_\rho.}
\tag{16}
\]

They follow directly by applying
\((1-|m|)\|H\|_\rho\le\|(1-m)H\|_\rho\le(1+|m|)\|H\|_\rho\)
to the three exact factors in (8) and (11). The inverse geometric series are legitimate in the same positive completion. Convergence follows from the complete cochain ordinary-dimension bound at each strict radius.

At the transverse radius \(u=1/4\), the two constants in (15) are \(3/5\) and \(5/3\), while the total-variation loss in (16) is at most \(7/3\). These are independent of rank and of the scalar radius. Thus the completed two-channel triangle estimate is sharp at quadratic global coefficient-pressure scale; cancellation between these two arrays cannot lower that pressure by order \(N^2\).

For the second channel alone,

\[
\frac{1-r^2}{1+u}\|F_N\|_\rho
\le\|G_N\|_\rho
\le\frac{1+r^2}{1-u}\|F_N\|_\rho.
\tag{17}
\]

Consequently \(G_N\) has the same quadratic pressure whenever
\(-\log(1-r_N^2)=o(N^2)\). This includes the current slow radius
\(r_N=e^{-1/\log(N+e)}\). The pressure equality for \(A_N\) and the total variation (16) needs no such additional scalar-rate condition, provided \(u\) stays bounded away from one.

These are global coefficient-norm statements. No local-window or fixed-strength Gaussian equality is inferred from multiplying by a finite difference. Such an inference could fail on a plateau.

There is a direct full-index version. One may replace \(M_N^+\) by the actual physical half-space
\(\bigoplus_{a_1>a_3}(H_N)_a\). The operators \(\delta,\mathsf h\) preserve it, \(g,E\) increase \(a_1-a_3\), and (6) makes the contraction valid. Then \(\|F_N\|_\rho\) is exactly
\(\sum_{a_1>a_3}|c_N(a)|\rho^a\). The same derived \(E\)-channel therefore has precisely the global pressure of this original asymmetric coefficient array, without a selected-saddle or unsigned replacement.

## Evaluated signed entropy

For sufficiently large fixed real \(s>1\), define

\[
B_s=\frac{s^3-s}{2},\qquad a_s=\frac{s^3}{2},\qquad
S_s=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)},
\]
\[
\alpha_{s,a}=(a_s+a,B_s,B_s,0),\qquad a\ge0.
\tag{18}
\]

The complete onset and scalar-dressed contour/filter estimates for this family are inherited from the input-pinned old unit, as recorded in [unequal-flavor-signed-asymptotic.md](unequal-flavor-signed-asymptotic.md). They are used at their recorded evidence status; their unchanged contour proofs were not rerun.

The [spectral companion](scalar-divisor-spectral-bound.md) inserts the three explicit analytic factors

\[
\frac1{1-x_2},\qquad
\frac{1-x_1^2}{1-x_2},\qquad
\frac{1-x_1^2x_2}{1-x_2}
\tag{19}
\]

into that complete signed argument. Their denominators stay away from zero on the strict transverse torus. At the selected scalar phase

\[
\zeta=\exp\!\left(\frac{2\pi i(s-1)}{3s-1}\right),
\]

all three factors are nonzero: \(\zeta^2\ne1\), and
\(|\zeta^2x_{2,*}|<1\). The scalar modulus tending to one does not replace this nonreal phase by one.

At onset, the full two-chart Gaussian formula gives a lower bound
\(c_sN^{-3}e^{(N^2-1)S_s}\) for one of two adjacent first electric charges, separately for each channel. On the strictly dressed side, the complete scalar-root filter gives a lower bound
\(c_{s,d}N^{-2}e^{((N-d)^2-1)S_s}\) in every fixed scalar window, for a selected fixed root order \(d\). Every other root and the scalar polynomial contribution remain in the controlled error. The proof differentiates only the explicit multipliers (19), never the uncontrolled derivative of a source-amplitude error.

Transfer from the full index to the actual \(M_N\) requires a separate quotient estimate. The new [scalar-uniform quotient bound](scalar-divisor-quotient-pressure.md) separates the undifferentiated scalar by Kostant's harmonic multiplicity theorem. The remaining one-color alphabet is

\[
\frac{8t}{(1-t)^2}.
\]

It retains all harmonic scalar degrees and every zero-transverse off-block scalar in the normal quotient. At the fixed cutoffs (1), transverse test radius \(t=e^{-1/s}\), and a legal scalar radius tending to one, it gives

\[
E_{\rm coll}<\frac{12}{7}s^2-1,
\qquad
E_{\rm norm}<\frac{173}{120}s^2-1+\frac1{399}+\frac35.
\tag{20}
\]

These caps are independent of every fixed scalar displacement \(a\). Since
\(S_s/s^2\to\pi\sqrt3/2>5/2\), the actual quotient error has a strict gap below the amplitude for every sufficiently large fixed \(s\), along the whole inherited plateau. Multiplying the error by any factor in (19) has only a rank-independent norm cost.

The exceptional \(\nu=0\) contribution in (8) and its shifted copies occupy only \(a_1-a_3\in\{0,2\}\), whereas
\(\alpha_{s,a,1}-\alpha_{s,a,3}=s/2+a>0\). Hence no exceptional term enters the target windows. The completed amplitude and quotient estimates prove

\[
\boxed{
s_-^{\mathcal K}(\alpha_{s,a})=s_+^{\mathcal K}(\alpha_{s,a})
=s_-^{\mathbf D_g}(\alpha_{s,a})=s_+^{\mathbf D_g}(\alpha_{s,a})
=s_-^{\mathbf D_E}(\alpha_{s,a})=s_+^{\mathbf D_E}(\alpha_{s,a})
=S_s,
\quad a\ge0\text{ fixed before }N\to\infty.}
\tag{21}
\]

Both divisorial channels in (21) are annihilated by their respective physical scalar at first order, with all their higher Koszul homology retained. Thus a fixed-degree, first-order scalar annihilator does not imply subquadratic signed entropy for these actual residual assemblies.

This is a computation of a complete signed contribution at macroscopic charge, not merely an existence or dimension theorem for some classes. It still lies in the inherited full-index control region. In particular it does not license \(s=2\), the finite benchmark \((5,3,3,0)\), or the small-charge counterexample test.

## Special-fibre and higher-homology constraint

The contraction also has a finite homogenized form. Adjoin an even parameter \(t_{\rm R}\) of physical weight \(x_2\) and use
\(D_{\rm R}=Q+t_{\rm R}\delta\). Every original charge piece remains finite. Equation (5) gives

\[
\{D_{\rm R},\mathsf h\}=t_{\rm R}\nu,
\qquad
t_{\rm R}H(D_{\rm R})_{\nu>0}=0.
\tag{22}
\]

Reduction at \(t_{\rm R}=0\) identifies this cohomology with the actual \(\mathcal K_N\), naturally through the color kernel/image diagram defining \(M_N\). Thus the first equality in (21) also evaluates an actual first-order Rees-torsion module whose generic fibre is completely contracted. The special fibre cannot be discarded on that ground.

There is a uniform thickness bound for the higher endpoint of the physical \(E\)-channel. Put \(W=P_4-P_2^2/N\). The global locally nilpotent derivation \(\nabla\) from the parity-module note commutes with \(\delta\), obeys \([\nabla,m_E]=m_W\), and lowers fine \(n_2\) by one. For \(k\in\operatorname{Ann}_E\mathcal K_N\),

\[
E^r\nabla^rk=(-1)^rr!W^rk.
\tag{23}
\]

Since \(\nabla^{n_2+1}k=0\), the higher homology at original charge \(a\) in (10) is killed by

\[
\boxed{W^{a_2}H_1\bigl(\mathbf D_E(\mathcal K_N)\bigr)_a=0,}
\tag{24}
\]

and that endpoint vanishes when \(a_2=0\). This bounds an actual kernel correction uniformly at fixed charge. Its exponent is still of order \(N^2\) at the target scale, and it gives no bound on the number or signs of its generators. No entropy upper bound is inferred from (24) alone.

## Remaining pressure problem

The new results evaluate the completed scalar-divisor assembly in two ways: the finite-rank norm bounds (15)–(17) show exactly what pressure it retains, and (21) evaluates its signed entropy on the inherited dressed family. The derived formulation includes the original \(S\)-torsion corrections, rather than replacing a quotient by an unprojected local Euler series.

At previously uncontrolled densities, the signed pressure of even one of these complete channels remains unknown. Equations (15)–(16) show that bounding the complete \(E\)-channel would suffice for the corresponding asymmetric coefficient pressure; they do not supply that bound. The saturated pieces in (14) can still cancel against their torsion corrections and have not been individually evaluated. No new full-index equality region or counterexample follows from this batch.
