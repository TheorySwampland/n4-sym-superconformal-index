# Joint scalar-phase and shape reduction

Date: 2026-10-28. Fourth analytic batch. Status: complete assembly of existing shape bounds with arbitrary scalar-phase cuts and the specified fifth-root box. The original entropy proposition remains unresolved. The full entry and current report were reread. No numerical scan, report edit, commit, delegation, or independent review was performed for this note.

## Result

At the benchmark \(\alpha_*=(5,3,3,0)\), the global shape restrictions

\[
D=|\lambda|>\frac{73}{100}N^2,
\qquad M_\lambda=\frac{D!}{\prod_i\lambda_i!}>e^{3N^2}
\tag{1}
\]

can be combined with removal of both complete scalar arcs

\[
A_0=\{\operatorname{dist}(\arg x,2\pi\mathbb Z)\le1/6\},
\qquad
A_\pi=\{\operatorname{dist}(\arg x,\pi+2\pi\mathbb Z)\le1/100\}.
\tag{2}
\]

The transverse and gauge integrals are complete on these arcs. The additional fifth-root-box restriction \(D>7N^2/5\) from [fifth-root-nonresonant.md](fifth-root-nonresonant.md) also survives in the same exact remainder, because that box is disjoint from (2) and has its own pointwise shape estimate.

The combined error has original local coefficient upper rate strictly below

\[
\frac{303}{50}=6.06
<S_*:=\frac{\pi\sqrt{15}}2.
\tag{3}
\]

Its complete four-charge Gaussian error has upper rate below \(1213/200=6.065<S_*\) for every fixed \(\kappa\ge16\). The original benchmark equality is therefore equivalent to the equality for the joint remainder defined below. The remaining signed integral has not been evaluated.

An optional stronger degree choice below replaces \(73n/100\) by \(31n/40\), keeping the same scalar arcs and fifth-root box. Its coefficient error is below \(6.073442\), and its Gaussian error is below \(6.074610\) for \(\kappa\ge32\), still strictly below gravity. The earlier choice retains the cleaner error ceiling (3).

This extension uses the shape heads' **entire weighted coefficient norms**, not merely their local coefficient bounds. It permits arbitrary cuts in the scalar phase. It does not permit arbitrary restrictions of the transverse phases or of the gauge cycle.

## Scalar-cut contraction

Put \(n=N^2\), \(\rho_N=e^{-1/n}\), and let an analytic four-variable function have the absolutely convergent weighted coefficient norm

\[
F(x,u,v,p)=\sum_{k,b,c,d}F(k,b,c,d)x^ku^bv^cp^d,
\]
\[
\|F\|_{\rho,t}
=\sum_{k,b,c,d}|F(k,b,c,d)|\rho^k t^{b+c+d}<\infty.
\tag{4}
\]

All sums may be taken over \(\mathbb Z\); no scalar support assumption is needed. The physical balance is always \(q=xuv/p\).

For fixed \(|x|=\rho\), first extract the complete transverse coefficient

\[
F_{b,c,d}(x)
=\frac1{(2\pi i)^3}
\int_{|u|=|v|=|p|=t}
F(x,u,v,p)u^{-b}v^{-c}p^{-d}
\frac{du}{u}\frac{dv}{v}\frac{dp}{p}.
\tag{5}
\]

This coefficient is independent of \(t\in(0,1)\), whenever the function is analytic on the intervening physical chamber. Changing all three radii together gives \(|q|=\rho t<1\) throughout the homotopy. For the shape heads below, (4) also justifies termwise extraction directly.

Let \(A_N\subset\mathbb T\) be any measurable scalar-phase set, possibly rank dependent. Define

\[
\mathcal Q_{A_N,a}[F]
=\frac{\rho^{-a_1}}{2\pi}
\int_{A_N}e^{-ia_1\theta}
F_{a_2,a_3,a_4}(\rho e^{i\theta})\,d\theta.
\tag{6}
\]

Absolute convergence in (4) gives the exact scalar Fourier convolution

\[
\mathcal Q_{A_N,a}[F]
=\rho^{-a_1}\sum_k F(k,a_2,a_3,a_4)\rho^k
\widehat{\mathbf1_{A_N}}(a_1-k),
\]

with the normalized Fourier convention and \(|\widehat{\mathbf1_{A_N}}(j)|\le1\). Hence

\[
\boxed{
|\mathcal Q_{A_N,a}[F]|
\le\rho^{-a_1}t^{-(a_2+a_3+a_4)}
\|F\|_{\rho,t}.}
\tag{7}
\]

The bound is uniform over every scalar-phase cut. More generally, any measurable scalar multiplier of absolute value at most one obeys it.

The entire scalar Fourier sum is taken absolutely **before** restricting the phase. The output of (6) need not itself have a finite scalar weighted \(\ell^1\) norm: an arc indicator has an infinite Fourier tail. Equation (7), followed by the local-window or Gaussian estimate, avoids requiring such an output norm.

If \(t=e^{-\beta}\) is fixed and

\[
\limsup_N n^{-1}\log\|F_N\|_{\rho_N,t}\le A,
\]

then (7), the polynomial window cardinality, and the original order of limits imply

\[
\lim_{\epsilon\downarrow0}\limsup_N\frac1n
\log\left(1+\sum_{a\in W_{N,\epsilon}(\alpha)}
|\mathcal Q_{A_N,a}[F_N]|\right)
\le\max\{0,A+\beta H(\alpha)\},
\quad H(\alpha)=\alpha_2+\alpha_3+\alpha_4.
\tag{8}
\]

For the full Gaussian norm from [four-charge-localization.md](four-charge-localization.md), square completion over all \(\mathbb Z^4\) gives

\[
\limsup_N\frac1n\log
\|\mathcal Q_{A_N}[F_N]\|_{N,\kappa,\alpha}
\le A+\beta H(\alpha)+\frac{3\beta^2}{4\kappa}.
\tag{9}
\]

The scalar logarithmic radius is \(1/n\), so its linear and quadratic contributions vanish after division by \(n\). The lattice Gaussian prefactor is subexponential. These statements remain valid for varying \(\beta_N\to0\); then both transverse costs in (8)–(9) vanish, locally uniformly in \(\alpha\) and uniformly for \(\kappa\ge\kappa_0>0\).

## Global shape head

Use the exact complete shape summand

\[
\mathcal J_{N,\lambda}
=\frac{1-x}{(x;x)_{N-\ell(\lambda)}}e^{-G}a_\lambda
\]

from [fifth-root-nonresonant.md](fifth-root-nonresonant.md). It already includes the complete gauge singlet integration and the full SU subtraction. Define two disjoint removed classes

\[
\mathscr L_N=
\{\ell(\lambda)\le N:D\le73n/100\},
\]
\[
\mathscr P_N=
\{\ell(\lambda)\le N:D>73n/100,\ M_\lambda\le e^{3n}\},
\]
\[
F_N^{\mathrm{lo}}=\sum_{\lambda\in\mathscr L_N}\mathcal J_{N,\lambda},
\qquad
F_N^{\mathrm{perm}}=\sum_{\lambda\in\mathscr P_N}\mathcal J_{N,\lambda}.
\tag{10}
\]

The first sum is finite. The second may be infinite, but its entire weighted norm converges on every strict balanced torus by equation (8) of the cited note. Both are analytic there.

For \(\sigma=73/100\) and \(t=4/5\), the complete degree bound is

\[
\limsup_N\frac1n\log\|F_N^{\mathrm{lo}}\|_{\rho_N,4/5}
\le A_D:=\sigma\log128+(1+\sigma)\log(1+\sigma)-\sigma\log\sigma.
\tag{11}
\]

Thus, for every scalar cut \(A_N\), equation (8) gives the benchmark cap

\[
E_D:=6\log(5/4)+A_D<6.06.
\tag{12}
\]

The exact logarithmic certificate for (12) is in the cited shape proof. Its Gaussian cap adds \(3\log^2(5/4)/(4\kappa)\).

For the permutation head, choose the different legal radius

\[
t_N=e^{-n^{-1/4}}.
\]

The entire-charge bound is

\[
\|F_N^{\mathrm{perm}}\|_{\rho_N,t_N}
\le2e^{6n}(1-\rho_N)^{-N}
\exp\left(40\zeta(3)n^{1/2}+\frac{\pi^2}{3}n^{1/4}\right)
=e^{6n+o(n)}.
\tag{13}
\]

Equations (7)–(9) prove, for every scalar cut, both local coefficient and complete Gaussian upper rates at most six. No charge or scalar Fourier tail is omitted.

The radii in (11) and (13) need not agree with the radii used to estimate the full index on the scalar arcs. Equation (5) is radius independent separately for each function and each fixed \(x\). This is the precise overlap control that permits those bounds to be combined.

Let \(\mathscr H_N\) be the shape set (1), with \(\ell(\lambda)\le N\), and define its analytic remainder by

\[
F_{N,\mathscr H}=I_N-F_N^{\mathrm{lo}}-F_N^{\mathrm{perm}}.
\tag{14}
\]

No convergence of an unrestricted infinite sum over \(\mathscr H_N\) at large physical activities is assumed. Formula (14) is its analytic definition.

## Complete scalar arc

Write \(S=A_0\cup A_\pi\). The arcs in (2) are disjoint. The [phase-cover estimate](phase-cover.md) controls the complete unit arc at transverse radius \(1/2\), with all gauge and transverse phases retained:

\[
E_{\mathrm{unit}}
=6\log2+\frac32+T_0,
\qquad
T_0=\frac{68}{225}+\frac{2080}{35721}<\frac38.
\tag{15}
\]

The [complete antipodal-arc estimate](inserted-head.md) uses radius \(2/5\) and gives

\[
E_{\mathrm{anti}}
:=6\log(5/2)+\frac9{20}<\frac{119}{20}=5.95.
\tag{16}
\]

For a convenient rational bound on (15), the positive \(\operatorname{arctanh}\) series gives

\[
\log2
=2\sum_{j\ge0}\frac1{(2j+1)3^{2j+1}}
<\frac{56}{81}+\frac1{540}
=\frac{1123}{1620}<\frac{25}{36}.
\]

Consequently

\[
E_{\mathrm{unit}}<\frac{145}{24}<\frac{303}{50}.
\tag{17}
\]

Equations (15)–(16) bound the actual full-index array \(\mathcal Q_S[I_N]\). Applying (7) to the heads controls their overlap with \(S\), or with its complement, at their separate radii. No transverse phase restriction has been inserted in this step.

## Fifth-root box

Let \(\mathcal B_N\) be the fixed four-phase box of equations (16)–(18) in [fifth-root-nonresonant.md](fifth-root-nonresonant.md), now with the common scalar radius \(\rho_N=e^{-1/n}\). Its scalar center is \(-2\pi/5\), its scalar half-width is \(10^{-4}\), and its transverse radius is \(4/5\). It is disjoint from \(S\times\mathbb T^3\).

Define the finite selected shape class

\[
L_N^5=
\sum_{\substack{\lambda\in\mathscr H_N\\D\le7n/5}}
\mathcal J_{N,\lambda}.
\tag{18}
\]

The pointwise full-source box theorem applies to this exact subfamily and gives

\[
E_5=6\log(5/4)+\frac75\log9
+\frac{12}{5}\log\frac{12}{5}
-\frac75\log\frac75
<6.0532<6.06.
\tag{19}
\]

Its Gaussian correction is \(3\log^2(5/4)/(4\kappa)\). This box estimate is used directly; it is not inferred from the scalar-cut lemma, since the box restricts transverse phases as well.

## Exact joint remainder

Let \(\mathcal C_{\mathcal B_N,a}\) denote the original four-dimensional Cauchy integral restricted to the specified fifth-root box at transverse radius \(4/5\). Define

\[
\boxed{
\mathfrak r_N^{\mathrm{joint}}(a)
=\mathcal Q_{S^c,a}[F_{N,\mathscr H}]
-\mathcal C_{\mathcal B_N,a}[L_N^5].}
\tag{20}
\]

The first term can be evaluated at transverse radius \(4/5\), giving the equivalent piecewise expression

\[
\mathfrak r_N^{\mathrm{joint}}(a)
=\mathcal C_{(S^c\times\mathbb T^3)\setminus\mathcal B_N,a}
   [F_{N,\mathscr H}]
+\mathcal C_{\mathcal B_N,a}[F_{N,\mathscr H}-L_N^5].
\tag{21}
\]

Thus the remainder keeps only shapes in \(\mathscr H_N\), removes the two complete scalar arcs, and requires \(D>7n/5\) inside the fifth-root box. The definition retains the complete source, every surviving transverse coefficient, and all SU factors.

Since the box is disjoint from the scalar arcs, the exact error has the simple decomposition

\[
\boxed{
c_N(a)-\mathfrak r_N^{\mathrm{joint}}(a)
=\mathcal Q_{S,a}[I_N]
+\mathcal Q_{S^c,a}[F_N^{\mathrm{lo}}]
+\mathcal Q_{S^c,a}[F_N^{\mathrm{perm}}]
+\mathcal C_{\mathcal B_N,a}[L_N^5].}
\tag{22}
\]

Every term on the right has its own complete bound. In particular, no unbounded overlap array is inferred to be small merely because two separate global remainders were known.

At \(\alpha_*\), the local coefficient error rate is at most

\[
E_{\mathrm{joint}}
=\max\{E_D,6,E_{\mathrm{unit}},E_{\mathrm{anti}},E_5\}
<\frac{303}{50}<S_*.
\tag{23}
\]

The finite sum in (22) changes neither this exponential maximum nor the prescribed all-integer-rank limit. Let \(s_\pm^{\mathrm{joint}}\) be the original added-one local rates applied to (20). The two triangle inequalities give

\[
\boxed{
\max\{E_{\mathrm{joint}},s_\pm(\alpha_*)\}
=\max\{E_{\mathrm{joint}},s_\pm^{\mathrm{joint}}(\alpha_*)\}.}
\tag{24}
\]

Therefore both original rates equal \(S_*\) if and only if both joint-remainder rates do. No lower bound or absence of cancellations is assumed.

## Complete Gaussian transfer

The coefficientwise bound (7) controls the entire output of every scalar cut, including its infinite scalar Fourier tail. Combining (9), the two complete arc bounds, and the box estimate gives the Gaussian error ceiling

\[
\begin{aligned}
E_{\mathrm{joint},\kappa}
=\max\biggl\{&
E_D+\frac{3\log^2(5/4)}{4\kappa},\ 6,\\
&E_{\mathrm{unit}}+\frac{3\log^2 2}{4\kappa},\\
&E_{\mathrm{anti}}+\frac{3\log^2(5/2)}{4\kappa},\\
&E_5+\frac{3\log^2(5/4)}{4\kappa}
\biggr\}.
\end{aligned}
\tag{25}
\]

For \(\kappa\ge16\), use \(\log(5/4)<1/4\), \(\log2<25/36\), and \(\log(5/2)<11/12\). The degree-head ceiling is below \(303/50+3/1024<1213/200\), the antipodal ceiling is below six, and the box ceiling remains below \(303/50\). The unit-arc ceiling obeys

\[
E_{\mathrm{unit}}+\frac{3\log^2 2}{4\kappa}
<\frac{145}{24}+\frac{1875}{82944}
<\frac{1213}{200}=6.065<S_*.
\tag{26}
\]

Hence \(E_{\mathrm{joint},\kappa}<6.065\) uniformly for \(\kappa\ge16\). Minkowski's inequality gives the corresponding clipped equality of Gaussian pressures. Sending \(\kappa\to\infty\) therefore preserves the original fully localized target. This does not equate a finite-strength Gaussian pressure with the unsmoothed entropy.

The earlier shape-only statement at \(\kappa\ge2\) is not automatically inherited after adding the unit scalar arc; the stronger lower bound \(\kappa\ge16\) here explicitly accounts for its different Cauchy radius.

## Stronger degree alternative

The completed extension in [common-degree-sector.md](common-degree-sector.md), equations (24)–(34), gives a stronger complete degree head on the transverse radius \(4/5\). Put

\[
\sigma_+=\frac{31}{40},\qquad
F_N^{\mathrm{lo},+}
=\sum_{\substack{\ell(\lambda)\le N\\D\le\sigma_+n}}
\mathcal J_{N,\lambda}.
\tag{27}
\]

The marker estimate bounds this complete degree projection before any phase or gauge cut. Therefore it controls \(\mathcal Q_{A_N}[F_N^{\mathrm{lo},+}]\) for every scalar set directly, on the same transverse radius \(4/5\), with benchmark coefficient ceiling

\[
\boxed{
E_D^+
=6\log\frac54+\frac{31}{40}\log160
+\frac45+\frac7{10746}
<\frac{3036721}{500000}=6.073442<S_*.}
\tag{28}
\]

This step does not assert an entire weighted coefficient \(\ell^1\) bound for the improved degree head. It uses the marker theorem's direct pointwise and scalar-total-variation estimate. The complete degree projection agrees with (27) after the full gauge integral, which is retained in \(\mathcal Q_{A_N}\).

Remove the small-permutation-dimension class only above this new cutoff:

\[
F_N^{\mathrm{perm},+}
=\sum_{\substack{\ell(\lambda)\le N\\D>\sigma_+n\\M_\lambda\le e^{3n}}}
\mathcal J_{N,\lambda},
\qquad
F_{N,\mathscr H^+}
=I_N-F_N^{\mathrm{lo},+}-F_N^{\mathrm{perm},+}.
\tag{29}
\]

The small-permutation head is still covered by the entire norm (13), because that bound holds for every selected shape subfamily. Its arbitrary scalar restriction therefore has coefficient and Gaussian upper rates at most six by the contraction (7). The two heads in (29) are disjoint, and their complement is

\[
\mathscr H_N^+
=\{\lambda:\ell(\lambda)\le N,
\ D>31n/40,\ M_\lambda>e^{3n}\}.
\]

As before, the unbounded shape remainder is defined analytically by the difference in (29). Define the finite box class

\[
L_N^{5,+}
=\sum_{\substack{\lambda\in\mathscr H_N^+\\D\le7n/5}}
\mathcal J_{N,\lambda}.
\]

The fifth-root theorem controls this exact selected subfamily by the same \(E_5\). The stronger joint remainder is

\[
\boxed{
\mathfrak r_N^{\mathrm{joint},+}(a)
=\mathcal Q_{S^c,a}[F_{N,\mathscr H^+}]
-\mathcal C_{\mathcal B_N,a}[L_N^{5,+}].}
\tag{30}
\]

It removes the full scalar arcs, retains \(D>31n/40\) and \(M_\lambda>e^{3n}\) everywhere else, and further retains only \(D>7n/5\) inside the same disjoint fifth-root box. Its exact error is

\[
c_N(a)-\mathfrak r_N^{\mathrm{joint},+}(a)
=\mathcal Q_{S,a}[I_N]
+\mathcal Q_{S^c,a}[F_N^{\mathrm{lo},+}]
+\mathcal Q_{S^c,a}[F_N^{\mathrm{perm},+}]
+\mathcal C_{\mathcal B_N,a}[L_N^{5,+}].
\tag{31}
\]

Thus its local coefficient error has upper rate

\[
E_{\mathrm{joint}}^+
=\max\{E_D^+,6,E_{\mathrm{unit}},E_{\mathrm{anti}},E_5\}
<6.073442<S_*.
\tag{32}
\]

The new degree head's whole Gaussian bound adds \(3\log^2(5/4)/(4\kappa)\); the finite rational certificate in the marker note gives a total below \(6.074610\) for \(\kappa\ge32\). Every other error term in (31) was already below \(6.065\) for \(\kappa\ge16\). Consequently

\[
\boxed{E_{\mathrm{joint},\kappa}^+<6.074610<S_*
\qquad(\kappa\ge32).}
\tag{33}
\]

The same clipped local-rate identity and Gaussian transfer as in (24)–(26) apply to (30), with these new ceilings. This is an alternative stronger degree restriction, rather than a replacement of the earlier, smaller-error remainder.

## Scope

The extension applies to arbitrary measurable scalar-phase cuts because the complete inner three-variable coefficient is unchanged by moving its common radius. The source norms in (11) and (13) control all scalar coefficients before that cut. A local coefficient-window estimate alone would not provide this fact: restricting a scalar phase can mix coefficients from arbitrarily distant scalar charges.

The proof does not authorize restricting the shape heads to the full four-phase condition \(\mathcal E_1>3/2\), to an arbitrary transverse phase patch, or to a gauge-moment sector. Such restrictions remove the complete inner coefficient integral or the complete singlet integration used by the shape identity. The fifth-root box is included only because its separate pointwise estimate controls exactly the selected shape family on that box.

The resulting joint remainder is concrete and analytic through (14), (18), and (20). Its pressure, and any further merger with the remaining four-phase or gauge-sector reductions, remain open.
