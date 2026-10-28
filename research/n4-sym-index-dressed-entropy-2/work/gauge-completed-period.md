# Evaluated signed gauge neighborhood and four-charge period

Date: 2026-10-28. Tenth analytic batch. Status: a fixed analytic trace filter now has an evaluated **signed gauge amplitude**, an evaluated modulus for the same filter, and a complete original four-charge coefficient-window rate. The exact complementary gauge current remains unevaluated. No full-index lower bound, below-gravity upper bound, or counterexample is claimed. The new derivations await independent review.

The full unit entry and ninth continuation were reread. This branch combines the [same-filter modulus calculation](filtered-modulus-pressure.md), the [complete auxiliary linear-source debit](toeplitz-annulus-debit.md), and the [complex gauge-neighborhood amplitude](complex-gauge-neighborhood.md). The ninth global phase construction and bounded adjacent-charge filter are used without rerunning their unchanged proofs. No parameter scan, independent review, report edit, or commit was performed.

## Result

The old Bernstein filter cannot turn its proved debit into the desired bound. Its exact modulus pressure is raised by a penalty-free moment displacement, by more than 3,840 times that debit. This is a calculation of the **same** filtered modulus, not subtraction from the earlier total-variation witness.

A nonflat analytic Gaussian trace filter removes that ambiguity. Its full signed gauge integral has the explicit nonzero amplitude

\[
I_N^\Phi(X)=G_\Lambda(X)
\exp\{N^2\mathcal P_\Lambda(X)\}
\bigl[1+O(e^{-cN})\bigr],
\tag{1}
\]

uniformly on a holomorphic neighborhood of the entire fixed physical four-torus. Every source mode, the exact SU subtraction, and every auxiliary Gaussian region are included.

Its same-filter modulus pressure is explicit as well, with a strictly positive algebraic difference from \(\operatorname{Re}\mathcal P_\Lambda\). Retuning the four fugacity radii by \(O(\Lambda^{-1})\) then completes the original four-charge coefficient extraction. Two adjacent scalar charges again prevent conjugate cancellation through every integer rank.

The resulting signed filtered coefficient-window rate is strictly below the central-density action, with an evaluated first correction. For the required large filter strength it still lies above gravity. The original coefficient is the sum of this evaluated piece and its exact, uncontrolled complement.

## Why the previous same-filter debit does not close

Use the notation of [filtered-gauge-debit.md](filtered-gauge-debit.md): its finite-moment distance is \(D_K\), its Bernstein cutoff is \(q_c=1/4+d_0/2\), its degree is \(\lceil k_0N^2\rceil\), and \(q(D)=1/4+D/2\). The exact quadratic filter penalty is

\[
J(D)=
\begin{cases}
0,&D\le d_0,\\
\operatorname{KL}(q_c\Vert q(D)),&D>d_0.
\end{cases}
\tag{2}
\]

Here \(\operatorname{KL}(p\Vert q)=p\log(p/q)+(1-p)\log((1-p)/(1-q))\). The actual full phase-and-gauge modulus pressure of that filter is

\[
\boxed{
P_M^{\rm old}
=\max_{X\in\mathcal T_{R_M},\,\rho}
\{\mathcal E_X(\rho)-k_0J(D_K(\rho))\}.}
\tag{3}
\]

The helper proves the all-rank limit and retains the full leakage region. Let \(E_*\) be the central witness's real Haar/source energy, before its external Cauchy weight. An explicit positive density displacement gives

\[
P_M^{\rm old}>E_*+\frac{d_0}{4800(K+1)},
\qquad
d_M\le
\frac{d_0^2}{1\,152\,000V^2(K+1)^2}.
\tag{4}
\]

Under the already chosen margins, the first excess is more than \(3840d_M\). Thus the previous coefficient upper certificate itself obeys

\[
\boxed{
P_M^{\rm old}-d_M-\alpha\cdot\log R_M
>\mathfrak A_M+\frac{d_0}{5000(K+1)}.}
\tag{5}
\]

It remains above the above-gravity central action. Shrinking the plateau at fixed \(K\) is insufficient even before considering the debit: unconstrained occupied moments above \(K\) give a strictly positive residual pressure excess. These conclusions concern the old comparison exactly as proved; its valid signed inequality is not withdrawn.

The same helper records a normalized Bernstein cutoff below its central value, which eliminates the plateau. The evaluated gauge construction below instead uses a full analytic moment penalty, so it also controls the high-moment freedom left by a fixed finite filter.

## Fixed analytic gauge filter

Fix a sufficiently large \(M\) from [the completed-period construction](completed-scalar-period.md), with target

\[
\alpha=(1,B,B,0),\qquad
B\in\{1035/21296,544/3375\}.
\tag{6}
\]

Its positive even density \(\rho_M\) has real moments

\[
z_1=\sqrt{w_M},\qquad
z_{kM}=\eta_M^k,\qquad
z_{kM\pm1}=\sqrt{w_M}\,\eta_M^k.
\tag{7}
\]

The scalar radius is \(e^{-1/(10M)}\). Choose a slightly larger decay radius

\[
\mathfrak q=e^{-1/(20M)},\qquad
a_m=\Lambda\mathfrak q^m,
\tag{8}
\]

and a sufficiently small fixed holomorphic external neighborhood whose physical radii are below \(\mathfrak q\). The filter strength \(\Lambda\) is sufficiently large but fixed before taking \(N\to\infty\).

Write \(p_m(U)=\operatorname{Tr}U^m\). The filter is

\[
\boxed{
\Phi_N(U)=\int_0^{2\pi}
\exp\left[-\sum_{m\ge1}\frac{a_m}{m}
(p_m-Nz_me^{im\psi})
(p_{-m}-Nz_me^{-im\psi})\right]
\frac{d\psi}{2\pi}.}
\tag{9}
\]

It is holomorphic on a fixed complex gauge annulus, invariant under common rotation, and satisfies \(0<\Phi_N\le1\) on the unitary cycle. Every mode in the analytic penalty is present. The filter depends on \(N,M,\Lambda\) and the fixed density, but not on the external fugacities.

Consequently

\[
I_N=I_N^\Phi+I_N^{\,1-\Phi},
\qquad
c_N(a)=c_N^\Phi(a)+c_N^{\,1-\Phi}(a)
\tag{10}
\]

are exact original-current and original-charge identities. The filter does not define a new full index or a positive subspace of states.

## Entire signed gauge amplitude

Set \(q=xuv/p\) in the original physical letter before every derivative. Define

\[
\boxed{
\mathcal P_\Lambda(X)
=\sum_{m\ge1}
\frac{a_mz_m^2(f_m(X)-1)}
{m(a_m+1-f_m(X))},}
\]
\[
\boxed{
G_\Lambda(X)=
\exp\left[-\sum_{m\ge1}\frac{f_m(X)}m\right]
\prod_{m\ge1}(1+a_m-f_m(X))^{-1}.}
\tag{11}
\]

Both expressions converge normally on the fixed holomorphic neighborhood. For large \(\Lambda\), all \(a_m-f_m\) have positive real part, and the prefactor is nonzero. The complete theorem (1) holds with precisely these functions.

The proof is a complete signed assembly, not a formal Gaussian-moment replacement. The common-rotation average in (9) turns the SU integral exactly into the normalized U-eigenvalue integral with the unaveraged centered filter. Fourier Gaussian integration of the negative double traces then permits an entire complex shift. Its candidate full-support gauge moments are

\[
d_m(X)=\frac{a_mz_m}{1+a_m-f_m(X)}.
\tag{12}
\]

They tend to \(z_m\) in an analytic norm. The associated real linear-source equilibrium density stays strictly positive.

In the central auxiliary region, the exact Borodin–Okounkov identity gives a uniform varying-symbol Toeplitz amplitude. The complete auxiliary complement is also controlled:

* The full linear-source gauge integral on a bounded nonzero imaginary-field annulus has a positive signed quadratic debit relative to its evaluated real pressure. The proof in [toeplitz-annulus-debit.md](toeplitz-annulus-debit.md) covers every gauge configuration by one pole-free graph and the exact quadratic Haar-energy gap.
* The shifted Gaussian comparison costs only \(O(N^2/\Lambda)\). For large fixed \(\Lambda\), the annulus debit absorbs it.
* The analytic-norm exterior and the sector with small finite head but large tail have explicit exponentially small Gaussian probabilities. The head cutoff partitions an estimate and never truncates a physical source mode.

These regions exhaust the infinite Gaussian field. Its normalized complex central mass is one, and the resulting relative error is \(O(e^{-cN})\). The original scalar series stays in its strict physical chamber; the later linear Toeplitz contours have no scalar pair denominators. No original scalar pole or contact contribution is dropped.

## Evaluated modulus of the same filter

Let

\[
J_{N,\Lambda}^{\rm abs}(X)
=\int_{SU(N)}\Phi_N(U)|e^{S_N(X,U)}|\,dU,
\]

where \(S_N\) is the complete original source, with \(p_mp_{-m}-1\). The rotation average can again be integrated out exactly. For a trial gauge measure with moments \(s_m\), its real Haar/source/filter energy is

\[
\sum_{m\ge1}\frac{
(\operatorname{Re}f_m-1)|s_m|^2
-a_m|s_m-z_m|^2}{m}.
\tag{13}
\]

Completing every square gives the maximizing moments

\[
s_m^{\rm abs}=
\frac{a_mz_m}{a_m+1-\operatorname{Re}f_m}.
\tag{14}
\]

Their density stays positive for large \(\Lambda\), uniformly on the entire external torus. Thus the moment constraint is actually attained, and the same filter's full modulus pressure is exactly

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log J_{N,\Lambda}^{\rm abs}(X)
=\mathcal P_\Lambda^{\rm abs}(X)
=\sum_{m\ge1}
\frac{a_mz_m^2(\operatorname{Re}f_m-1)}
{m(a_m+1-\operatorname{Re}f_m)}.}
\tag{15}
\]

The limit is uniform in the external phases. The complete signed amplitude supplies the corresponding signed pressure \(\operatorname{Re}\mathcal P_\Lambda\).

For \(A_m=a_m+1-\operatorname{Re}f_m>0\), their difference is the explicit positive sum

\[
\boxed{
\mathcal P_\Lambda^{\rm abs}
-\operatorname{Re}\mathcal P_\Lambda
=\sum_{m\ge1}
\frac{a_m^2z_m^2(\operatorname{Im}f_m)^2}
{mA_m\{A_m^2+(\operatorname{Im}f_m)^2\}}.}
\tag{16}
\]

This is a cancellation rate for the actual signed gauge integral against its **same evaluated filtered modulus**. It is strictly positive at the witness. No unevaluated neighborhood maximum is substituted for either side.

## Complete original four-charge coefficient

The remaining external Cauchy integral must use \(\mathcal P_\Lambda\), not the unadjusted ninth-batch action. Write

\[
\mathcal P_\infty(X)=
\sum_{m\ge1}\frac{z_m^2(f_m(X)-1)}m.
\tag{17}
\]

For fixed \(M\), the functions \(\mathcal P_\Lambda\) converge to \(\mathcal P_\infty\) in every fixed analytic derivative norm. At the old conjugate maxima \(X_M^\pm\),

\[
D\mathcal P_\infty=\alpha,
\qquad \operatorname{Re}D^2\mathcal P_\infty>0.
\]

The complex Hessian is invertible. The holomorphic implicit-function theorem therefore supplies conjugate critical points

\[
X_{M,\Lambda}^\pm=X_M^\pm+O_M(\Lambda^{-1}),
\qquad D\mathcal P_\Lambda(X_{M,\Lambda}^\pm)=\alpha.
\tag{18}
\]

Take their common radii \(R_{M,\Lambda}=|X_{M,\Lambda}^+|\). They remain inside the fixed strict chamber for large \(\Lambda\). The global real-action gap and local Hessians are stable, so on this **whole** retuned four-torus the two points in (18) are exactly the conjugate global maxima. No external phase or additional scalar root is omitted.

The prefactor \(G_\Lambda\) in (11) is holomorphic and nonzero. Equation (1), uniform on the full complex neighborhood, can therefore be integrated by the complete four-dimensional saddle argument. Its relative \(e^{-cN}\) error remains negligible compared with the Gaussian saddle amplitude. Rounding the target charges moves the finite-rank saddles by \(O(N^{-2})\).

For \(a_N=(N^2,\operatorname{round}(BN^2),\operatorname{round}(BN^2),0)\), the two original filtered coefficients have the completed form

\[
c_N^\Phi(a_N)=2\operatorname{Re}\mathcal B_N
+O(N^{-2})|\mathcal B_N|,
\]
\[
c_N^\Phi(a_N+e_x)
=2\operatorname{Re}(\mathcal B_N/x_{+,N})
+O(N^{-2})|\mathcal B_N|.
\tag{19}
\]

Here \(\mathcal B_N\ne0\) includes the already integrated signed gauge amplitude, the original Cauchy weight, and the full four-phase Gaussian determinant. The scalar phase stays nonreal. The two-offset Gram inequality from [scalar-window-filter.md](scalar-window-filter.md) prevents cancellation in both neighboring coefficients simultaneously.

Define the filtered local rate with exactly the original window order and add-one convention, replacing \(c_N\) by the actual contribution \(c_N^\Phi\). Then its lower and upper rates agree through all integer ranks:

\[
\boxed{
s_-^\Phi(\alpha)=s_+^\Phi(\alpha)
=\mathfrak A_{M,\Lambda},
\qquad
\mathfrak A_{M,\Lambda}
=\operatorname{Re}\mathcal P_\Lambda(X_{M,\Lambda}^+)
-\alpha\cdot\log R_{M,\Lambda}.}
\tag{20}
\]

For the upper bound, the complete Cauchy torus gives the rate in (20) plus \(O_M(\epsilon)\) throughout an \(\epsilon\)-window. The two fixed offsets in (19) give the lower bound in every such window. Polynomially many lattice points and the bounded offsets do not change the rate. There is no gauge modulus in the left side of (20): the signed gauge integral has already been completed.

Choose \(M\) so that the ninth theorem gives \(\mathfrak A_M>S_B+B/20\). The actual stationary value in (20) converges to \(\mathfrak A_M\), so every sufficiently large fixed \(\Lambda\) also satisfies

\[
\boxed{s_-^\Phi(\alpha)=s_+^\Phi(\alpha)
=\mathfrak A_{M,\Lambda}>S_B+\frac B{40}.}
\tag{20a}
\]

This is an above-gravity rate of an actual **signed filtered contribution**, with both the gauge and four-fugacity integrations completed. It is not an above-gravity rate of the original index: the exact term \(c_N^{1-\Phi}\) in (10) remains.

## Evaluated strong-filter correction

Put \(F_m=f_m-1\). The exact identity

\[
\frac{a_mF_m}{a_m-F_m}
=F_m+\frac{F_m^2}{a_m}
+\frac{F_m^3}{a_m(a_m-F_m)}
\]

and \(\mathfrak q>r_\rho\) give

\[
\mathcal P_\Lambda
=\mathcal P_\infty
+\frac1\Lambda\mathcal Q+O_M(\Lambda^{-2}),
\qquad
\mathcal Q(X)=\sum_{m\ge1}
\frac{z_m^2(f_m(X)-1)^2}{m\mathfrak q^m}.
\tag{21}
\]

The error is summable even though \(a_m\to0\) at high mode. Its bound uses \(\sum z_m^2/(m\mathfrak q^{2m})<\infty\), rather than an invalid uniform geometric expansion in \((f_m-1)/a_m\).

The old charge equation makes the first variation of the coefficient action under the radius retuning vanish. Thus

\[
\boxed{
\mathfrak A_{M,\Lambda}
=\mathfrak A_M
+\frac{\operatorname{Re}\mathcal Q(X_M^+)}\Lambda
+O_M(\Lambda^{-2}).}
\tag{22}
\]

At the rational base,

\[
f_1-1=\frac{128-240i}{169},\qquad
\operatorname{Re}(f_1-1)^2=-\frac{41216}{28561},
\qquad w_0=B\frac{2197}{2040}.
\]

The other occupied modes start at \(M-1\) and contribute \(O(M^{-1})\) to \(\mathcal Q\). Consequently

\[
\boxed{
\mathfrak A_{M,\Lambda}
=\mathfrak A_M
-\frac1\Lambda\left\{\frac{5152}{3315}B+O(M^{-1})\right\}
+O_M(\Lambda^{-2}).}
\tag{23}
\]

For sufficiently large fixed \(M\) and then sufficiently large fixed \(\Lambda\), the signed filtered coefficient rate is strictly below the central-density action.

The same filter's **full four-phase Cauchy modulus**, on the same retuned radii, has rate

\[
\mathfrak B_{M,\Lambda}
=\max_{\theta\in\mathbb T^4}
\mathcal P_\Lambda^{\rm abs}(R_{M,\Lambda}e^{i\theta})
-\alpha\cdot\log R_{M,\Lambda}.
\]

The same global-pair stability and stationary-value expansion give

\[
\mathfrak B_{M,\Lambda}
=\mathfrak A_M
+\frac1\Lambda\left\{\frac{2048}{3315}B+O(M^{-1})\right\}
+O_M(\Lambda^{-2}),
\]
\[
\boxed{
\mathfrak B_{M,\Lambda}-\mathfrak A_{M,\Lambda}
=\frac1\Lambda\left\{\frac{480}{221}B+O(M^{-1})\right\}
+O_M(\Lambda^{-2})>0.}
\tag{24}
\]

Equations (16) and (24) are evaluated same-filter comparisons, respectively before and after the complete external phase integration. They do not subtract the ninth debit from an unrelated total-variation lower bound.

## Original complement and remaining current

The order of choices is fixed: first choose a sufficiently large \(M\), then a sufficiently large \(\Lambda\), and only then take all integer ranks and shrink the original charge window. The proof does not provide an effective small enough admissible \(\Lambda\) for the decrease in (23) to cross the gravitational margin. Indeed, in the proved large-strength regime the evaluated rate approaches the known above-gravity \(\mathfrak A_M\).

The full original coefficients remain the signed sum (10). The analytic filter complement has not been bounded or shown negligible; it can cancel the evaluated filtered coefficients. The arbitrary filter insertion cannot turn their rate into an original index lower bound.

No original scalar contour crossed a pole in this construction. The strict physical source first enters an exact Gaussian identity; every later auxiliary gauge graph is a complete linear-source Toeplitz cycle. The original complementary gauge current is retained on its original cycle, including all scalar interactions. If it is subsequently deformed, its pole/contact terms must still be completed.

The independent [quarter-contact assembly](complete-quarter-contact.md) controls a specified part of a different exact decomposition. Its retained contact complement has not been identified with \(I_N^{1-\Phi}\), so neither complement is silently discarded or intersected here. The supporting Bethe current likewise does not yet provide the required incidence or cancellation for this analytic neighborhood.

The tenth result is therefore an evaluated signed gauge contribution and an evaluated same-filter cancellation rate, with the full original coefficient extraction completed. The remaining task is the complementary original gauge current and its coherent combination with (20), not another fugacity saddle or an unevaluated Gaussian annulus.
