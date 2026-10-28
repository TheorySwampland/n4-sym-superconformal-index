# A completed field and occupation band for the unfiltered defect current

Date: 2026-10-28. Twelfth analytic batch. Status: complete macroscopic field and degree families are evaluated, followed by a complete non-clock contact family on a smaller physical phase neighborhood. One exact signed current remains. Its pressure is unknown. The full entry and eleventh continuation were reread. No numerical scan, unchanged-proof rerun, shared-report edit, or commit was performed.

The entire remaining quarter-root contact current can now be restricted simultaneously to

\[
\boxed{
\frac{N}{13}<|Z_1|<4N,\qquad
\frac{N^2}{4}<k\le128N^2.
}
\tag{1}
\]

Here \(Z_1\) is the original first Gaussian field and \(k\) is the exact first-mode Poisson insertion degree. Every other original Gaussian field, source mode, contact occupation, deformed bulk term, and crossing endpoint remains. The discarded error fits within the previous raw allowance \(12/625\).

The field and degree bounds are uniform over both complete quarter-root arcs and all transverse phases at \(t\le1/4\). The two restrictions are proved compatible inside the same current. They are not identified with the sharper native-slice first-field annulus, a periodic return order, or the all-mode insertion degree of the filter-completion route.

A separate complete non-clock contour expansion evaluates every contact occupation made only of strings of lengths two, three, and four. Its native raw cap is \(3/200\); a small fixed transverse phase neighborhood has cap \(4/243\). On that neighborhood the retained current can therefore be replaced by the complete singleton-containing current, including all its bulk and endpoint terms. Outside it, the all-transverse joint band is retained.

The companion proofs are [defect-first-field-band.md](defect-first-field-band.md), [completed-defect-occupation.md](completed-defect-occupation.md), and [nonclock-contact-current.md](nonclock-contact-current.md).

## Exact retained current

Use

\[
\delta_N=\frac1{\log(N+e)},\qquad
x=e^{-\delta_N+i(\sigma\pi/2+\eta)},\qquad
\sigma\in\{1,-1\},\qquad |\eta|\le\delta_N/4,
\]
\[
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p,
\qquad f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m.
\tag{2}
\]

Let

\[
\chi_{\rm ann}
=\mathbf1_{\{N/200<W_0<10N\}},
\qquad
W_0=\sum_m\sqrt{|h_m|/m}\,|Z_m|.
\tag{3}
\]

The previous current is

\[
\mathcal D_N^{(11)}[\chi]
=\mathcal D_N^{\rm new}
\left[\chi;1-e^{-64Y}\right],
\qquad Y=P_1P_{-1}.
\tag{4}
\]

The notation means insertion of the function of the **full original-particle alphabet** inside every assigned contact integral. It is not multiplication of an already integrated current.

The exact current \(\mathcal D_N^{\rm new}\) retains all old histories outside the evaluated near-quartet family, together with the complete replacement of one maximal-old-defect history by its five-wall hierarchy. Its normalization is the original

\[
\frac{(1-x)e^{-G}x^{-N(N-1)/2}}{N!},
\qquad G=\sum_m g_m/m.
\tag{5}
\]

For any original bounded radial mask \(\psi\), and any allowed analytic insertion \(F\), the completed identity is

\[
I_N[\psi;F]
=\mathcal Q_N[\psi;F]
+\mathcal U_N^\le[\psi;F]
+\mathcal D_N^{\rm new}[\psi;F].
\tag{6}
\]

The two complete evaluated sums \(\mathcal Q_N,\mathcal U_N^\le\) have raw cap \(4/243\) whenever the insertion has only \(e^{o(N^2)}\) growth on their actual contours. The previous source and incidence proofs remain inputs.

## The complete Poisson partition

Define the entire packet

\[
p_k(Y)=e^{-64Y}\frac{(64Y)^k}{k!}.
\tag{7}
\]

At every finite rank,

\[
1-e^{-64Y}=\sum_{k=1}^{\infty}p_k(Y).
\tag{8}
\]

The interchange of this whole sum with the actual contacts and original Gaussian integral is proved, rather than inferred from a formal expansion. On every assigned contour, the original particle heights lie in a fixed bounded logarithmic band. A common radial rescaling and the elementary two-slot decomposition give

\[
|Y|-\operatorname{Re}Y
\le2N^2\sinh^2(C\delta_N)
=O(\delta_N^2N^2),
\]

for a fixed \(C\). Consequently

\[
\boxed{
\sum_{k=0}^{\infty}|p_k(Y)|
=e^{64(|Y|-\operatorname{Re}Y)}
\le e^{O(\delta_N^2N^2)}.
}
\tag{9}
\]

Every source and Gaussian mode has the existing fixed-rank integrable majorant on these contours. Equation (9) permits the **entire** degree sum, not only a finite truncation, before or after the completed contact identities. Canonical rank remains fixed before Gaussian averaging.

On the original unitary contour \(Y=|P_1|^2\in[0,N^2]\), the \(p_k\) are nonnegative and sum to one. The inserted degree is neutral in the original four fugacities. No new physical charge or source-degree cutoff is introduced.

Put

\[
L_N=\lfloor N^2/4\rfloor,\qquad
U_N=\lfloor128N^2\rfloor,
\qquad
F_N^{\rm mid}(Y)=\sum_{k=L_N+1}^{U_N}p_k(Y).
\tag{10}
\]

This is an entire finite packet. It lies between zero and one on the unitary contour and obeys the full variation bound (9) on every actual contact contour.

The companion evaluates both omitted degree families for every bounded original radial mask:

\[
\boxed{
\limsup_NN^{-2}\log
\left(1+\sup_X\left|
\mathcal D_N^{\rm new}
\left[\chi;\sum_{k=1}^{L_N}p_k\right]\right|\right)
\le\frac4{243},
}
\tag{11}
\]

\[
\boxed{
\limsup_NN^{-2}\log
\left(1+\sup_X\left|
\mathcal D_N^{\rm new}
\left[\chi;\sum_{k>U_N}p_k\right]\right|\right)
\le\frac4{243}.
}
\tag{12}
\]

For the low family, a completed Chernoff inequality with \(z=15/16\) bounds its unitary weight by
\(z^{-N^2/4}e^{-4Y}\).
The original full-source radial-mask estimate for \(e^{-4Y}\) has zero upper pressure on (2), because \(\operatorname{Re}x+|g_1|<4\) and every higher scalar-plus-source mode remains stable. Its low raw cap is

\[
\frac14\log(16/15)
<\frac{31}{1920}<\frac4{243}.
\tag{13}
\]

For the high family, the Poisson mean is at most \(64N^2\). Its uniform tail suppression dominates the complete original conditional gauge modulus with a strictly negative quadratic rate. Subtracting the two evaluated contact sums in (6) gives (12). Thus neither degree endpoint is an uncompleted formal tail.

Equations (8), (11), and (12) express (4) as its entire finite middle packet plus a controlled error.

## The complete first-field restriction

The first-field theorem applies directly to the original asymmetric fields, without a substituted Gaussian event. Exact angular integration gives

\[
I_0(2\sqrt{g_1}\,sT),\qquad
s=|Z_1|,\quad T=|P_1|.
\]

Writing \(a=\operatorname{Re}\sqrt{g_1}\ge0\),

\[
|I_0(2\sqrt{g_1}\,sT)|\le I_0(2asT),
\qquad a^2\le4.
\tag{14}
\]

Every other Gaussian radius is integrated completely. The retained higher gauge coefficients satisfy

\[
\max\{\operatorname{Re}x^m+|g_m|,0\}
\le1-\frac{1-r_N^m}{16},
\qquad m\ge2.
\tag{15}
\]

Their full product costs only \(e^{O(\delta_N^{-1}\log(1/\delta_N))}\).
The positive Haar completion of the first linear source gives
\(\exp[a^2s^2/(1-b)]\), with \(b=\max(\operatorname{Re}x,0)\le1/400\).
After the original factor \(e^{-s^2}\), the entire low-field range has

\[
\boxed{
\text{raw cap on }|Z_1|\le N/13
\ \le\frac{1201}{67431}<\frac{12}{625}.
}
\tag{16}
\]

For \(|Z_1|\ge4N\), use \(T\le N\), \(a\le2\), and the exact bound
\(\int_{4N}^{\infty}2s e^{-s^2+4Ns}\,ds\le2\).
This evaluates the whole exterior at zero added-one upper pressure in the original integral.

The proof uses only that the unitary gauge insertion lies between zero and one. It therefore applies to \(F_N^{\rm mid}\), not only to \(1-e^{-64Y}\). Its contact transfer uses (9). Accordingly, with \(\psi\) any bounded original radial mask,

\[
\begin{aligned}
\limsup_NN^{-2}\log\left(
1+\sup_X|\mathcal D_N^{\rm new}
[\psi\mathbf1_{\{|Z_1|\le N/13\}};F_N^{\rm mid}]|
\right)
&\le\frac{1201}{67431},\\
\limsup_NN^{-2}\log\left(
1+\sup_X|\mathcal D_N^{\rm new}
[\psi\mathbf1_{\{|Z_1|\ge4N\}};F_N^{\rm mid}]|
\right)
&\le\frac4{243}.
\end{aligned}
\tag{17}
\]

Every defect occupation and contact endpoint is included in these estimates. This is a completed estimate for the whole current, rather than a separate estimate for each selected matching.

## One exact joint remainder

Define

\[
\boxed{
\mathcal D_N^{(12)}[\chi]
=\mathcal D_N^{\rm new}
\left[
\chi\mathbf1_{\{N/13<|Z_1|<4N\}};
F_N^{\rm mid}
\right].
}
\tag{18}
\]

First use the exact degree partition (8), then split the middle packet by the three disjoint first-field regions. Equations (11), (12), and (17) prove

\[
\boxed{
\mathcal D_N^{(11)}[\chi]
=\mathcal D_N^{(12)}[\chi]+\mathcal A_N[\chi],
\qquad
\limsup_NN^{-2}\log(1+\sup_X|\mathcal A_N[\chi]|)
\le\frac{1201}{67431}.
}
\tag{19}
\]

This order accounts for every overlap. The degree estimates retain arbitrary original radial masks, and the field estimates retain the entire middle-degree packet. There is no inference from two separately bounded signed sets to an unproved intersection.

All higher fields are unrestricted except for the original mask \(\chi\). The exact packet has \(O(N^2)\) insertion degrees, but it is not treated as \(O(N^2)\) unrelated pressure estimates: the endpoint packets were summed before their bounds, and the contact interchange includes the full infinite partition.

The old hard gauge-moment cutoff is not carried onto any contact contour. The center-invariant entire packet is the only new gauge insertion in (18).

## Original four-charge consequence

Set \(\chi=\chi_{\rm ann}\). On the two quarter-root arcs outside the saved controlled phase union, replace the current in [extensive-defect-pressure.md](extensive-defect-pressure.md) by (18). Outside those arcs, retain its original-unitary contribution unchanged.

The added error (19) is strictly below \(12/625\), so the full exact decomposition has

\[
\boxed{
I_N=\mathcal E_N^{(12)}+\mathcal R_N^{(12)},\qquad
\limsup_NN^{-2}\log(1+\|\mathcal E_N^{(12)}\|_\infty)
\le\frac{12}{625}.
}
\tag{20}
\]

At \(\alpha_\star=(1,544/3375,544/3375,0)\), its original local coefficient error remains below gravity by more than \(39/5000\). The complete four-charge Gaussian gap remains \(621/320000\) for localization strength \(\kappa\ge256\). This uses the same direct Cauchy bound and full-lattice square completion; all charge tails are retained.

Neither the scalar radius nor the order of canonical extraction is changed. In particular, the construction needs no equality between pressures at different regulators.

## Complete non-clock contact family

Set \(\varepsilon=1/200\) and use
\[
z_\tau(\theta)=\exp(i\theta+\tau\sin\theta),
\qquad0\le\tau\le\varepsilon.
\]

The non-clock companion proves the complete relative-chain identity on this graph. For \(\alpha=\arg x=\pi/2+\eta\), its length-\(L\) root domain is exactly

\[
A_L(\tau)=
\left\{\theta:
\tau[\sin\theta-\sin(\theta+j\alpha)]>j\delta_N
\quad(1\le j<L)\right\},
\qquad A_1=\mathbb R/(2\pi\mathbb Z).
\tag{21}
\]

There is no terminal first-return condition. Every internal-prefix boundary is the corresponding fused-string contact, with its determinant orientation and concatenated full source. At fixed original rank, the full expansion sums all ordered length lists with \(\sum_aL_a=N\), coefficient
\((-1)^{N-\ell}/\ell!\), and the original prefactor (5). The fourth-prefix inequality excludes every length \(L\ge5\). The companion records every terminal arc, birth corner, and relative-cycle endpoint prescription.

Write the exact resulting decomposition as

\[
I_N[\psi;F]
=\mathcal C_N^{\ge2}[\psi;F]
+\mathcal C_N^{(1)}[\psi;F].
\tag{22}
\]

The first current contains **every** pair/triple/quartet occupation with no singleton; the second contains every remaining occupation, including the deformed bulk and all its contact endpoints. This is a complete non-clock expansion of the original masked integral, not a termwise identification with the older radial hierarchy.

Every actual source particle stays in
\(e^{-\varepsilon}\le|z_j|\le e^\varepsilon\).
For nonsingleton roots the scalar kernel has pointwise radial-angular clearance at least \(\delta_N/100\), so its complete scalar variation is subquadratic. The entire Poisson partition obeys

\[
\sum_k|p_k(Y)|
\le\exp[128N^2\sinh^2\varepsilon].
\tag{23}
\]

This cost is included in the proved contact rate.

The first-field estimate is termwise on the **actual restricted graph arcs**, after balancing the original radial representation on the original unitary cycle and removing the first-field angle by a common gauge rotation. At the native physical phase

\[
u=v=it,\qquad p=te^{-i\pi/4},\qquad
t\in\{1/4,2/9\},
\]

write \(\sqrt{g_1}=a+ib\), with \(a,b>0\). The pair slot on \(A_2\) and the triple slot on \(A_3\) have nonpositive real linear action. The quartet slot is \(O(\delta_N)\). Their complete first Gaussian average costs only \(e^{o(N^2)}\).

This is not a Gaussian-stability assertion for a pair or triple on a full center circle: those formal references can have first activity with real part above one. The mechanism is the prefix-domain restriction on the non-clock contour. Every higher original radial mask is retained using the directional quantity \(\kappa(g_mP_mP_{-m})\), rather than an invalid replacement by \(\operatorname{Re}g_m\).

The resulting native estimate, through all integer ranks, is

\[
\boxed{
\limsup_NN^{-2}\log\left(
1+\sum_{k\ge0}
|\mathcal C_N^{\ge2}[\psi;p_k]|
\right)\le\frac3{200}.
}
\tag{24}
\]

It holds for every bounded original radial mask, including the joint field restriction in (18). Thus it covers the entire inherited middle packet.

There is a small fixed transverse phase box \(\mathcal V_t\) around the native point on which the same estimate has cap \(4/243\), uniformly for \(|\eta|\le\delta_N/4\). Its existence follows from the strict first-field sign conditions, normal convergence of the complete bath, and the strict numerical margin in (24). No explicit box radius or full-transverse-torus extension is claimed. The all-transverse statements (11)–(19) have the larger scope; the contact statement (24) and its box extension do not replace that distinction.

## Exact phase-box replacement

Let \(\mathcal P_N\) be the part of the positive quarter-root arc with transverse phases in one fixed box \(\mathcal V_{1/4}\) from the preceding theorem. Retain all previous controlled phase cuts before using this additional patch. Put

\[
\psi_N=\chi_{\rm ann}
\mathbf1_{\{N/13<|Z_1|<4N\}},
\qquad F=F_N^{\rm mid}.
\]

Combining (6) and (22) gives, on \(\mathcal P_N\),

\[
\boxed{
\mathcal D_N^{\rm new}[\psi_N;F]
=\mathcal C_N^{(1)}[\psi_N;F]
+\mathcal C_N^{\ge2}[\psi_N;F]
-\mathcal Q_N[\psi_N;F]
-\mathcal U_N^\le[\psi_N;F].
}
\tag{25}
\]

The last three terms together have cap \(4/243\). All masks and the complete degree packet remain inside the integrals. No independently unproved intersection of a signed mask and a contact family is used.

The final arc carrier is consequently the disjoint current

\[
\boxed{
\mathbf1_{\mathcal P_N}\,
\mathcal C_N^{(1)}[\psi_N;F_N^{\rm mid}]
+\mathbf1_{\mathcal P_N^c}\,
\mathcal D_N^{\rm new}[\psi_N;F_N^{\rm mid}],
}
\tag{26}
\]

restricted, as before, to the quarter-root portion outside the previously controlled phase union. Outside the quarter-root arcs, the saved original-unitary current is unchanged.

Thus (20) remains valid with (26) as its final quarter-root carrier and the same common error \(12/625\). Its original local and complete Gaussian coefficient gaps remain those stated after (20). The singleton-containing contribution and the complete outside-box contribution are both retained. No estimate for their signed rate is asserted.

## Remaining amplitude

The macroscopic packet asymptotic suggested by a stable first-mode pole is also unproved. At degree \(k=\nu N^2\), finite-rank wall errors and the nearly critical resonant bath must be controlled before a Gaussian moment or pole coefficient can replace the completed gauge integral. No positive-pressure packet is promoted from that formal calculation.

The twelfth result evaluates the entire low and high field families, the entire low and high occupation families, and a complete non-clock contact family on its proved phase neighborhood. It leaves the explicit singleton-containing and outside-box currents in (26), with quantitative original coefficient errors. Their signed rates, and therefore the original entropy proposition, remain unresolved.
