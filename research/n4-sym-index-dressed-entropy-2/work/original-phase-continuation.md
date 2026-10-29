# Original amplitude across the complete stable phase boundary

Date: 2026-10-28. Thirteenth analytic batch, starting from `5ef911a`. Status: the complete unfiltered amplitude is evaluated on a neighborhood of the **entire closed stable set** of every fixed strict physical torus, including simultaneous nonreal critical modes. On the actual optimized small-target torus this gives a genuine unstable open phase collar, with an exact original-current and neutral-band interface. A separate explicit excess bound removes a whole larger weak-instability region with a subgravity coefficient error. The remaining strongly unstable phase current is retained. No slow-radius continuation, full-index equality, or counterexample is claimed; the new derivations await independent review.

The unit entry and twelfth continuation were reread in full. This note extends the completed auxiliary mechanism in [mixed-strength-cycle.md](mixed-strength-cycle.md) using the whole-cycle debit of [toeplitz-critical-debit.md](toeplitz-critical-debit.md). The simultaneous critical-mode argument is new; the central Toeplitz estimate and unchanged single-plane end accounting are inputs. The companion [same-torus-critical-patch.md](same-torus-critical-patch.md) supplies the exact optimized-torus current and explicit excess estimate. The Markdown style skill is applied. No parameter scan, independent review, report edit, or commit was performed.

## Complete stable-set theorem

Always impose \(q=xuv/p\), retain every mode, and put

\[
f_m(X)=1-
\frac{(1-x^m)(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},\qquad X=(x,u,v,p).
\]
\[
I_N(X)=\int_{SU(N)}
\exp\left[\sum_{m\ge1}\frac{f_m(X)}m
\{p_m(U)p_{-m}(U)-1\}\right]dU,
\]
\[
G_0(X)=e^{-\sum_{m\ge1}f_m(X)/m}
\prod_{m\ge1}(1-f_m(X))^{-1}.
\tag{1}
\]

Let \(K\) be any compact subset of the strict physical chamber, so every modulus \(|x|,|u|,|v|,|p|,|q|\) is strictly below one on a neighborhood of \(K\). Define

\[
K_{\mathrm{st}}=
\{X\in K:\operatorname{Re}f_m(X)\le1
\text{ for every }m\ge1\}.
\tag{2}
\]

There is a complex open neighborhood \(\mathcal O\) of \(K_{\mathrm{st}}\), within the strict chamber, such that on a neighborhood of this compact set

\[
\boxed{
I_N(X)=G_0(X)\{1+O(e^{-cN})\},
\qquad I_N(X)-G_0(X)=O(e^{-cN}).
}
\tag{3}
\]

The constants can be chosen uniformly after shrinking that neighborhood once. The limits run through every integer rank. In particular, every point of the closed stable set has a nonzero zero-pressure original amplitude, and the theorem extends across every one of its physical phase boundaries.

The physical product gives an essential nonvanishing fact:

\[
\boxed{1-f_m(X)\ne0}
\quad\text{throughout the strict physical chamber.}
\tag{4}
\]

Consequently every critical mode \(\operatorname{Re}f_m=1\) is nonreal. On any compact physical set its distance from \(1\) is bounded below for each fixed mode. For fixed radii one explicit lower bound is

\[
|1-f_m|\ge
\frac{(1-R_x^m)(1-R_u^m)(1-R_v^m)}
{(1+R_p^m)(1+R_q^m)}>0.
\tag{5}
\]

This is why simultaneous critical modes do not create a missing real critical field in (3). The claim is specific to the strict physical source; an arbitrary double-trace model can have \(f_m=1\), where this argument fails.

## Rotation of every potentially critical mode

Fix \(X_0\in K_{\mathrm{st}}\). On an initial compact complex neighborhood choose \(C_f<\infty\), \(R_f<1\), and a finite \(M\) such that

\[
|f_m(X)|\le C_fR_f^m,\qquad
|f_m(X)|\le\frac14\quad(m>M).
\tag{6}
\]

For \(m\le M\), use the fixed reference rotation

\[
g_m=
\frac{\overline{2-f_m(X_0)}}{|2-f_m(X_0)|},
\qquad
\lambda_m(X)=\sqrt{\frac{g_mf_m(X)}m}.
\tag{7}
\]

For \(m>M\), put \(g_m=1\) and \(\lambda_m=\sqrt{f_m/m}\). The signs of the square roots do not affect the Gaussian integrals. A zero source coefficient is a collapsing plane with the matching endpoint already proved in the mixed-cycle construction; no inverse of \(f_m\) is used.

Write \(f_m(X_0)=a_m+ib_m\) in the next identities only. At the reference,

\[
\operatorname{Re}g_m=\frac{2-a_m}{|2-f_m(X_0)|}>0,
\]
\[
Q_m(X_0):=\operatorname{Re}g_m
-m(\operatorname{Re}\lambda_m(X_0))^2
=\frac{|2-f_m(X_0)|-|f_m(X_0)|}{2}\ge0,
\tag{8}
\]
\[
\operatorname{Re}\{g_m(1-f_m(X_0))\}
=\frac{(2-a_m)(1-a_m)+b_m^2}
{|2-f_m(X_0)|}>0.
\tag{9}
\]

Equation (9) is strictly positive also at \(a_m=1\), by (4). The set

\[
\mathcal C=\{m\le M:\operatorname{Re}f_m(X_0)=1\}
\tag{10}
\]

is exactly the set where \(Q_m(X_0)=0\). For each \(m\in\mathcal C\),

\[
m(\operatorname{Im}\lambda_m(X_0))^2
=\frac{b_m^2}{\sqrt{1+b_m^2}}>0.
\tag{11}
\]

All remaining head modes have a strict positive quadratic margin. If \(\mathcal C\) is empty, the completed stable comparison already proves (3) locally.

Rotate both real coordinates of each of the finitely many head Gaussian planes by the chosen square root of \(g_m\). Every rotation path has strictly positive real Gaussian precision. At fixed rank, the entire Toeplitz source grows at most exponentially in the radial coordinate, so its quadratic Gaussian decay kills every connecting end cap. No pole is crossed. The infinite tail remains on its original planes and passes to the limit by the existing fixed-rank uniform-integrability argument.

Thus, with

\[
T_N(t^+,t^-)=\int_{U(N)}
\exp\left[\sum_{m\ge1}
(t_m^+p_m+t_m^-p_{-m})\right]dU,
\]

the full original index is exactly

\[
I_N=e^{-\Gamma}
\int T_N(\lambda_mZ_m,\lambda_m\overline Z_m)
\prod_{m\ge1}\frac{g_m}{\pi}
e^{-g_m|Z_m|^2}d^2Z_m,
\qquad
\Gamma=\sum_{m\ge1}\frac{f_m}{m}.
\tag{12}
\]

Only finitely many \(g_m\) differ from one. Infinite products of measures in this note mean the limit of complete finite-section Gaussian integrals. Common-gauge invariance makes the original SU integral equal to the normalized U integral here, while the exact SU subtraction remains in \(e^{-\Gamma}\).

## Central mass and complete field exhaustion

Choose a common analytic strip and a summable positive envelope \(r_m\), \(m>M\), so that

\[
\mathcal B(Z)^2=\sum_{m>M}r_m|Z_m|^2
\tag{13}
\]

bounds the squared analytic norm of the complete tail source. Put \(R(Z)^2=\sum_{m\le M}|Z_m|^2\). For fixed \(K_h,\rho>0\), with \(\rho\) small enough, the complete central region is

\[
K_hR(Z)^2+\mathcal B(Z)^2\le\rho^2N^2.
\tag{14}
\]

The existing central Toeplitz theorem, using the exact Hankel-tail identity on nested circles, gives

\[
T_N=
\exp\left[\sum_{m\ge1}g_mf_m|Z_m|^2\right]
\{1+O(e^{-c_0N})\}
\tag{15}
\]

uniformly on (14). All Fourier modes occur in its analytic norm. The completed Gaussian precisions are \(g_m(1-f_m)\). Equations (6) and (9), after a preliminary neighborhood shrinking, give positive real parts uniformly in every mode. Its full mass is exactly \(\prod_m(1-f_m)^{-1}\), its absolute mass is uniformly finite, and its complement of (14) is \(O(e^{-c_1N^2})\). Consequently the entire central contribution equals \(G_0+O(e^{-c_2N})\).

The actual complement of (14), rather than only this completed Gaussian, is exhausted as follows. All constants in this argument are fixed on the preliminary neighborhood before its final shrinking.

* Choose \(L\) large. Bounding the whole head real potential pointwise and applying the complete real-source Schur bound to the tail gives
    \[
    |T_N|\le
    \exp\left[
    2NC_hR(Z)+\sum_{m>M}\kappa(f_m)|Z_m|^2
    \right],
    \qquad \kappa(f)=\frac{|f|+\operatorname{Re}f}{2}.
    \]
    Since \(\min_{m\le M}\operatorname{Re}g_m>0\) and \(\kappa(f_m)\le1/4\) in the tail, \(R>LN\) has a complete \(O(e^{-c_3N^2})\) bound. The entire higher bath is integrated in this estimate.
* On \(R\le LN\), the full quadratic Schur comparison has exponent
    \[
    -\sum_{m\le M}Q_m(X)|Z_m|^2
    -\sum_{m>M}(1-\kappa(f_m))|Z_m|^2.
    \]
    Define
    \[
    \epsilon(X)=
    \max_{m\in\mathcal C}[-Q_m(X)]_+,
    \qquad \epsilon(X_0)=0.
    \tag{16}
    \]
    The stable head margins remain positive. For any fixed small \(\eta>0\), the entire event \(\mathcal B>\eta N\) has bound
    \[
    C\exp[N^2\{\epsilon(X)L^2-\tau\eta^2\}]
    \tag{17}
    \]
    for a fixed \(\tau>0\), by the complete convergent Gaussian Chernoff product.
* On the remaining noncentral region, \(R\le LN\), \(\mathcal B\le\eta N\), and (14) fails. Choose \(\eta<\rho/2\). Then \(R\ge r_0N\) for a fixed \(r_0>0\). Split only this estimate according to whether the stable or critical head has squared norm at least \(r_0^2N^2/2\). The first case loses at least \(q_0r_0^2N^2/2\), where \(q_0>0\) is a uniform stable-head quadratic margin. If there are no stable head modes, this case is absent.

In the last critical-head case, the full Toeplitz potential is

\[
N(V+iW)(\theta)=
\sum_{m\ge1}\lambda_m
(Z_me^{im\theta}+\overline Z_me^{-im\theta}).
\tag{18}
\]

Its imaginary potential has, at every \(m\in\mathcal C\), Fourier coefficient
\((\operatorname{Im}\lambda_m)Z_m/N\). These are distinct Fourier modes, so they cannot cancel one another or be cancelled by the tail. Equation (11) and the critical-head norm lower bound imply a fixed positive lower bound for the \(L^2\) norm of \(W'\).

The bounded head and bounded analytic tail form a compact family on a slightly weaker common strip. The complete Toeplitz debit therefore gives

\[
|T_N|\le
\exp[N^2\{P_{\rm quad}(V)-d\}
+C N\log(N+1)]
\tag{19}
\]

with \(d>0\) uniform on this **entire** critical-head region. This does not assume that the real formal equilibrium density is positive. Its proof includes the infeasible and gapped-density cases through the exact real-energy deficit.

Combining (19) with the Gaussian leaves exponent at most
\(N^2\{\epsilon(X)L^2-d\}+O(N\log N)\). A sufficient final local condition is

\[
\boxed{
\epsilon(X)L^2<
\frac14\min\{\tau\eta^2,d,q_0r_0^2\}.
}
\tag{20}
\]

Omit the last entry if the stable head is empty. The constants are fixed positive quantities obtained before this final shrinking, and \(\epsilon(X_0)=0\), so (20) holds on a genuine complex neighborhood of \(X_0\). All three complete complementary fields then have exponentially small quadratic bounds. With the evaluated central contribution this proves (3) locally.

This is a complete-cycle argument. The head split partitions the estimate of the already completed auxiliary integral; it does not deform a boundary of an original gauge mask or discard any auxiliary angular sector. The finite collection of local neighborhoods covering \(K_{\rm st}\) gives the uniform compact-set statement.

## An actual unstable collar on the same physical torus

Fix any strict physical torus \(X=Re^{i\theta}\). Choose \(M\) as in (6) uniformly on it and define the finite continuous function

\[
H_R(\theta)=\max_{1\le m\le M}
\operatorname{Re}f_m(Re^{i\theta}).
\tag{21}
\]

The stable set is exactly \(\{H_R\le1\}\). Compactness and (3) give a fixed \(\varepsilon_R>0\) such that

\[
\boxed{
I_N(Re^{i\theta})=
G_0(Re^{i\theta})\{1+O(e^{-c_RN})\},
\qquad H_R(\theta)\le1+\varepsilon_R.
}
\tag{22}
\]

Indeed, the compact sets \(\{H_R\le1+\varepsilon\}\) decrease to the stable set. If no positive \(\varepsilon_R\) were contained in the established open neighborhood, a sequence outside it would converge to a stable point, a contradiction. This specifies a complete phase collar, not a collection of presumed isolated first-mode crossings. Its amplitude is evaluated with every original gauge configuration included.

The theorem proves a fixed positive collar but does not give a numerical lower bound for \(\varepsilon_R\). Condition (20) records its local quantitative mechanism. In particular, (22) alone is not asserted to reach the older supporting rational phase, a native quarter-root phase, or any prescribed finite distance into instability.

For the original small targets, put

\[
\alpha_B=(1,B,B,0),\quad A_B=1+2B,\quad
B\in\{1035/21296,544/3375\},
\]
\[
S_{1035/21296}=\frac{\pi\sqrt{2115}}{968},
\qquad S_{544/3375}=\frac{8\pi\sqrt2}{75},
\]
\[
\ell_B=\frac{S_B}{3A_B},\qquad
r_B=e^{-\ell_B},\qquad
R_B=(r_B,r_B,r_B,r_B^{3/2}).
\tag{23}
\]

This is exactly the optimized torus of [neutral-band-pressure.md](neutral-band-pressure.md), not the near-unit torus of the twelfth critical construction. The positive phase is strictly stable. The same torus has the explicitly unstable phase

\[
x=u=v=-ir_B,\qquad
p=q=e^{i\pi/4}r_B^{3/2}.
\tag{24}
\]

The companion gives the exact sign certificate for \(\operatorname{Re}f_1>1\), and an explicitly balanced phase path from the positive point to (24). Therefore the collar in (22) contains a nonempty open set of previously unstable phases on this very torus.

Shrink the permitted collar once so that \(0<\varepsilon_{R_B}\le S_B/4\), and let \(\mathcal C_B=\{\theta:H_{R_B}(\theta)\le1+\varepsilon_{R_B}\}\). The actual original phase contribution is

\[
c_N^{\mathcal C_B}(a)=
R_B^{-a}\int_{\mathcal C_B}
e^{-ia\cdot\theta}I_N(R_Be^{i\theta})
\frac{d^4\theta}{(2\pi)^4}.
\tag{25}
\]

Equation (22) gives

\[
\boxed{s_+(c^{\mathcal C_B};\alpha_B)\le S_B/3.}
\tag{26}
\]

The actual neutral band \(\mathcal B_N^\star\) is a different gauge multiplier. Its exact full-gauge identity is

\[
\mathcal B_N^\star=I_N-L_N^\star-H_N^{\rm high}.
\tag{27}
\]

On the complete torus (23), the existing low packet has raw upper cap \(S_B/6\), while the entire high tail is already controlled below that cap. Subtracting them from (22), before taking any modulus, gives the complete collar band contribution rate at most \(S_B/2\). No assertion transports the auxiliary graph through that band multiplier directly.

## Explicit weak-instability deletion and exact remaining phase current

The companion proves the independent finite-mode excess bound

\[
\Delta_B(\theta)=
\sum_{m\ge1}
\frac{[\operatorname{Re}f_m(R_Be^{i\theta})-1]_+}{m},
\tag{28}
\]
\[
|I_N(R_Be^{i\theta})|+
|\mathcal B_N^\star(R_Be^{i\theta})|
\le C N^{C_0}\exp[N^2\Delta_B(\theta)].
\tag{29}
\]

Only finitely many terms of (28) can be nonzero, uniformly on this torus. The complete geometric source tail is still present in (29). For the band, the proof uses its nonnegative multiplier bounded by one on the original unitary cycle. It does not infer a signed subset bound from (22).

Consequently the entire phase set

\[
\mathcal D_B=\{\theta:\Delta_B(\theta)\le S_B/2\}
\tag{30}
\]

has original and actual-band local coefficient cap \(5S_B/6\). The complete ordinary four-charge Gaussian cap is at most \(11S_B/12\) for localization strength \(\kappa\ge1\). The full lattice tail is retained: the extra square-completion cost is

\[
\frac{|\log R_B|_2^2}{4\kappa}
=\frac{21\ell_B^2}{16\kappa}
<\frac{S_B}{12}
\qquad(\kappa\ge1)
\tag{31}
\]

at both targets, as certified in the companion.

Use the disjoint union
\(\mathcal D_B\sqcup(\mathcal C_B\setminus\mathcal D_B)\).
For the original index, (22) bounds its second part by (26); for the band, (27) gives cap \(S_B/2\). Thus both entire deleted currents preserve the caps just stated. The exact remaining phase set is

\[
\boxed{
\mathcal A_B=
\{\theta:\Delta_B(\theta)>S_B/2,\ H_{R_B}(\theta)>1+\varepsilon_{R_B}\}.
}
\tag{32}
\]

This remaining set is nonempty: the companion proves that the first-mode excess at (24) itself is greater than \(S_B/2\), so that point lies strictly outside both deleted pieces.

For example, the original coefficient identity is

\[
\boxed{
c_N(a)=
R_B^{-a}\int_{\mathcal A_B}
e^{-ia\cdot\theta}I_N(R_Be^{i\theta})
\frac{d^4\theta}{(2\pi)^4}
+e_N(a),
}
\tag{33}
\]

where the complete error array has local cap \(5S_B/6\) and complete Gaussian cap at most \(11S_B/12\) for \(\kappa\ge1\). The same exact partition applies to the actual neutral band, with its already-completed low and high packet errors retained when comparing to the original array. In particular, a gravity equality at either original target transfers to the retained current above the displayed error ceiling.

No radial bridge or external phase-edge term is omitted: (25), (27), and (33) all use the same fixed torus and an exact measurable partition of its original four-phase Cauchy integral. The gauge/auxiliary cycle is completed at each fixed external phase before the bound is taken. No external phase boundary is deformed.

The existence proof for \(\varepsilon_{R_B}\) does not establish that the signed collar extends outside \(\mathcal D_B\). Accordingly, no additional reduction beyond the explicit excess set is claimed from that possible overlap. The signed content of (22) is its complete nonzero original amplitude, while (29)–(33) provide the explicit subgravity phase deletion.

## Complete complex-background interface

A separate coordinated result evaluates the whole stable higher bath in the independent complex first-source neighborhood needed by the actual neutral-prefix route. The companion [complex-background-amplitude.md](complex-background-amplitude.md) proves

\[
\int_{U(N)}
e^{N(z_+p_1+z_-p_{-1})
+\sum_{m\ge2}\beta_m p_mp_{-m}/m}\,dU
=e^{N^2z_+z_-}\prod_{m\ge2}(1-\beta_m)^{-1}
\{1+O(e^{-cN})\}.
\tag{34}
\]

The bath hypothesis is \(\operatorname{Re}\beta_m<1\), with a compact geometric source bound, rather than \(\kappa(\beta_m)<1\). The real first background has a fixed full-support margin. Its independent imaginary normal cost is
\(\left|(z_+-\overline{z_-})/(2i)\right|^2\).

For the actual circle
\(\beta_m=f_m-\Lambda\mathfrak q^m(1-\zeta)\),
\(|\zeta|=1-c/(\Lambda\mathfrak q)\),
the complete Gaussian noncentral loss is at least a fixed positive multiple of \(1/(1+\Lambda)\). The circular identity
\(|1-\zeta|^2\le2\operatorname{Re}(1-\zeta)\)
keeps the Gaussian spectral ratios of order \(\Lambda\), rather than the rough order \(\Lambda^2\). Consequently a complex normal cost of order \(\Lambda^{-2}\) fits the full theorem for sufficiently large fixed \(\Lambda\).

The companion includes every higher field, both sides of the Gaussian cycle, its end terms, and the full noncentral error. This supplies a complete amplitude input for the neutral-prefix extraction. That route still owns the macroscopic Cauchy extraction and its exact identification with the original band; neither is inferred by differentiating the error in (34) through arbitrary order \(N^2\).

## Remaining continuation

The former stable phase boundary, including every simultaneous critical mode, is now completely evaluated at every fixed strict torus. The original coefficient problem on the optimized torus is confined to the exact strongly unstable set (32), with a strict full-lattice error gap below gravity.

The native families \(x=\pm i e^{-1/\log(N+e)}\) remain outside the uniform scope proved here. Their scalar source loses a fixed analytic strip, and their resonant modes lose a fixed bath margin. None of the constants in (6), (14), or (20) has been shown uniform in that limit. A complete slow-radius theorem could be transferred to the existing original-gauge or contact carrier through its exact completed subtraction identity, but a fixed-radius amplitude patch alone does not supply that theorem.

The [quantitative native comparison](quantitative-original-amplitude.md) identifies a fixed loss that such a continuation must overcome. At the smaller native value \(t=2/9\), every straight first-Gaussian plane, even when compared with the exact real GWW pressure, retains a positive intermediate-field action greater than \(1/416\). Its complete resonant fourth-field Gaussian tail has only an \(O(\delta)\) suppression rate. A Hölder separation of the full bath forces its conjugate exponent above \(1/(4\delta)\), which removes the proposed fixed GWW gain. These are completed bounds on the proposed comparisons; the original native signed amplitude remains unestimated.

The signed rate of (32), and the original universal entropy proposition, remain unresolved.
