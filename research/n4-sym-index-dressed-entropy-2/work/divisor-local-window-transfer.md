# Local transfer of the complete divisor channel

Date: 2026-10-28. Ninth analytic batch. Status: evaluated local quotient error and exact finite charge transport, awaiting independent review. The entry, the finite collision and normal-order constructions, and the eighth complete-divisor notes were read. No report edit, commit, numerical sweep, or additional delegation was used.

At the unresolved small-charge test, a new actual collision/normal ideal can replace the full cohomology with local error below \(5/12\). The same statement holds separately for each complete derived scalar-divisor channel and for the full four-charge Gaussian norm. Both multiplication kernel and cokernel remain in these channels. The positive-sector correction is controlled in the entire Gaussian tail, rather than discarded because its support misses a local window.

The two actual channels obey finite charge recurrences. A separately bounded terminal band then gives an exact equality, above a specified error threshold, between their combined absolute coefficient rate and the original index rate on a compact transverse charge segment. This is a local transfer in the other three charges, not an evaluation at the segment's upper endpoint. The signed index on the intervening segment remains unknown.

## Small-charge ideal

Put

\[
n=N^2,\qquad b=\frac{544}{3375},\qquad
\alpha_\star=(1,b,b,0),\qquad
S_\star=\frac{8\pi\sqrt2}{75}.
\tag{1}
\]

Let \(H_N\) be the full relative cohomology whose signed character is the original \(SU(N)\) index \(I_N\). Use the collision kernel and the complete normal-order ideal of [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md), now with

\[
M_N=\max\{1,\lfloor N/1024\rfloor\},\qquad
\mathcal P_N=\{\pi:\dim\mathfrak l_\pi\le n/1024\},\qquad
R_N=\lfloor n/1024\rfloor.
\tag{2}
\]

For all sufficiently large ranks the displayed partition family is nonempty. Define

\[
\mathcal F_N=C_N\cap\bigcap_{\pi\in\mathcal P_N}J_\pi^{R_N+1},
\qquad
\mathcal J_N^{\rm loc}
=K_{N,>M_N}\cap\operatorname{im}\bigl[H(\mathcal F_N)\longrightarrow H_N\bigr].
\tag{3}
\]

This is an actual graded cohomology ideal. The restriction and normal-quotient bounds apply to its actual common quotient, including the overlap. Write

\[
e_N=\operatorname{sch}(H_N/\mathcal J_N^{\rm loc}).
\]

The complete charge-tail bound is

\[
\begin{aligned}
\sum_a |e_N(a)|e^{-\beta j(a)}
\le 2^{N-1}\bigg[&
\exp\!\left(\frac{A(NM_N-1)}{\beta^2}\right)\\
&+\exp\!\left(n\left\{
\frac{A(\delta_N+z)}{\beta^2}
+\rho_N\log(1/z)\right\}\right)\bigg],
\end{aligned}
\tag{4}
\]

where \(A=8\zeta(3)/9<10/9\), \(\delta_N\le1/1024\), and \(\rho_N\le1/1024\). The same upper bound holds with the ordinary dimensions of the quotient on the left. Every derivative mode and every normal order permitted by (2) is included.

Take

\[
\beta=\frac1{10},\qquad z=\frac1{4096}.
\tag{5}
\]

Since \(\log4096<9\), the normal term dominates the displayed collision cap. At every point \(\alpha\) with \(j(\alpha)\le j(\alpha_\star)\), its local rate is at most

\[
\boxed{
C_{\rm loc}
=\frac{4463}{16875}+\frac{5000}{36864}+\frac9{1024}
=\frac{7065737}{17280000}<\frac5{12}.}
\tag{6}
\]

Here \(j(\alpha_\star)=8926/3375\). The exact gap to \(5/12\) is \(134263/17280000\). Small fixed windows add only \(O(\epsilon)\) to (6).

For a complete signed array \(h\), use the Gaussian norm

\[
\|h\|_{N,\kappa,\alpha}
=\left(\sum_{a\in\mathbb Z^4}|h(a)|^2
e^{-2\kappa|a-n\alpha|_2^2/n}\right)^{1/2}.
\tag{7}
\]

Completing the square in the full weighted tail (4) gives the cap

\[
C_{\rm loc}+\frac{21}{400\kappa}<\frac5{12},
\qquad \kappa\ge16.
\tag{8}
\]

At \(\kappa=16\), the remaining rational gap is \(77563/17280000\). Equations (6) and (8) concern the actual discarded quotient, not the signed entropy of the retained ideal.

## Actual derived channel

The full homotopy in [scalar-divisor-spectral-bound.md](scalar-divisor-spectral-bound.md) preserves (3), because it preserves every Levi restriction kernel and every off-block ideal power. Write

\[
\nu=n_1+n_3,\qquad
\mathcal K_N=\ker\bigl(\delta:(\mathcal J_N^{\rm loc})_{\nu>0}
\longrightarrow(\mathcal J_N^{\rm loc})_{\nu>0}\bigr).
\tag{9}
\]

The exact odd contraction gives

\[
(\mathcal J_N^{\rm loc})_{\nu>0}
\cong\mathcal K_N\oplus\mathsf h\mathcal K_N,
\qquad
F_N:={\rm sch}(\mathcal J_N^{\rm loc})_{\nu>0}
=(1-x_2){\rm sch}\mathcal K_N.
\tag{10}
\]

For \(g=\operatorname{Tr}X_1^2\) and \(E=\operatorname{Tr}(X_1^2X_2)\), retain the complete two-term Koszul quotients

\[
\mathbf D_w(\mathcal K_N)
=\bigl[\Pi\mathcal K_N\langle\mu_w\rangle
\xrightarrow{\ w\ }\mathcal K_N\bigr],
\qquad w=g,E.
\tag{11}
\]

Their homology consists of both \(\mathcal K_N/w\mathcal K_N\) and the shifted odd \(\operatorname{Ann}_{\mathcal K_N}(w)\). No saturation or injectivity assumption is made. Set

\[
A_N={\rm sch}\mathbf D_E(\mathcal K_N),\qquad
G_N={\rm sch}\mathbf D_g(\mathcal K_N).
\]

The exact completed identities are

\[
\boxed{
A_N=P_EF_N,\qquad G_N=P_gF_N,\qquad F_N=A_N-x_2G_N,}
\tag{12}
\]

where

\[
P_E=\frac{1-x_1^2x_2}{1-x_2},\qquad
P_g=\frac{1-x_1^2}{1-x_2}.
\tag{13}
\]

All series use the original positive physical completion. In particular, (12) retains the annihilator and scalar-torsion contributions that are lost by replacing (11) with its ordinary cokernel.

## Local and Gaussian transfer

Let

\[
\delta=\frac1{75},\qquad
\mathcal S=\{(1,t,b,0):\delta\le t\le b\}.
\tag{14}
\]

On this segment, \(j(\alpha)\le j(\alpha_\star)<8/3\) and \(\alpha_1-\alpha_3=1-b>4/5\). Compare the three actual characters with the full-index multipliers

\[
(F_N,A_N,G_N)
\quad\longleftrightarrow\quad
(I_N,P_EI_N,P_gI_N).
\tag{15}
\]

The quotient errors in this comparison are \(e_N,P_Ee_N,P_ge_N\), together with the positive-sector corrections. Multiplication by each factor in (13) has bounded coefficient norm at the physical radii \(e^{-\beta j}\), independently of rank. For example,

\[
\|P_E\|_\beta\le\frac{1+e^{-6\beta}}{1-e^{-2\beta}},\qquad
\|P_g\|_\beta\le\frac{1+e^{-4\beta}}{1-e^{-2\beta}}.
\tag{16}
\]

Thus (6) and (8) apply unchanged to the multiplied quotient errors.

Write \(J_N^0={\rm sch}(\mathcal J_N^{\rm loc})_{\nu=0}\). This array is supported on \(a_1=a_3\). The arrays \(P_EJ_N^0\) and \(P_gJ_N^0\) are supported on the two planes \(a_1-a_3\in\{0,2\}\). They vanish in all sufficiently small fixed windows about \(\mathcal S\), but their complete Gaussian tails also require a bound.

At physical radius \(e^{-j}\), the ordinary full-cochain estimate is \(\exp[A(n-1)]\). The vector defining \(j\), namely \((2,2,2,3)\), is orthogonal to the normal \((1,0,-1,0)\) of these planes. Completing the square subject to either plane therefore gives, uniformly on \(\mathcal S\), the Gaussian upper rate

\[
\begin{aligned}
A+j(\alpha)+\frac{21}{4\kappa}
-\frac\kappa2(\alpha_1-\alpha_3)^2
&<\frac{10}9+\frac83+\frac{21}{64}-\frac{128}{25}\\
&=-\frac{14603}{14400}<0,
\qquad\kappa\ge16.
\end{aligned}
\tag{17}
\]

The bounded charge-two displacement of the second plane changes this rate by \(o(1)\). The geometric denominator in (13) does not change either plane and has bounded weighted norm. Hence (17) includes the whole positive-sector correction.

Let \(s_-^H,s_+^H\) be the original lower and upper local-window rates of a completed signed array, with the added one and the rank limit taken first. Let \(g_-^H(\kappa,\alpha),g_+^H(\kappa,\alpha)\) be the corresponding lower and upper rates of \(n^{-1}\log(1+\|H\|_{N,\kappa,\alpha})\). For every corresponding pair \((H,\widehat H)\) in (15),

\[
\boxed{
\max\{5/12,s_\pm^H(\alpha)\}
=\max\{5/12,s_\pm^{\widehat H}(\alpha)\},
\qquad\alpha\in\mathcal S,}
\tag{18}
\]

and

\[
\boxed{
\max\{5/12,g_\pm^H(\kappa,\alpha)\}
=\max\{5/12,g_\pm^{\widehat H}(\kappa,\alpha)\},
\qquad\alpha\in\mathcal S,\quad\kappa\ge16.}
\tag{19}
\]

The proof is the two-sided triangle inequality with the strict error bounds above. It applies to both liminf and limsup. In particular, either full-index analytic multiplier in (15) has the requested rate at \(\alpha_\star\) if and only if its actual derived channel has that rate. Equations (18) and (19) do not equate either multiplier's rate with the unmultiplied index at that point.

## Finite charge transport

Put

\[
e=(0,1,0,0),\qquad d=(2,0,0,0),\qquad\mu=d+e.
\]

In addition to the last identity in (12), the complete channels satisfy

\[
\boxed{
(1-x_2)G_N=(1-x_1^2)F_N,\qquad
(1-x_2)A_N=(1-x_1^2x_2)F_N,\qquad
A_N-G_N=x_1^2F_N.}
\tag{20}
\]

For every integer \(J\ge0\) and every original charge \(a\), this gives the finite coefficient identities

\[
\begin{aligned}
G_N(a)&=G_N(a-Je)
+\sum_{j=0}^{J-1}\bigl(F_N(a-je)-F_N(a-d-je)\bigr),\\
A_N(a)&=A_N(a-Je)
+\sum_{j=0}^{J-1}\bigl(F_N(a-je)-F_N(a-\mu-je)\bigr).
\end{aligned}
\tag{21}
\]

These are identities of the actual completed signed arrays. The terms at \(a-Je\) are retained. No infinite inverse or unsigned estimate is needed to obtain (21).

Choose

\[
J_N=\left\lfloor\frac{499}{3375}n\right\rfloor,
\qquad
\beta_\star=(1,\delta,b,0).
\tag{22}
\]

Then \(\alpha_\star-J_Ne/n\to\beta_\star\), and every intermediate intensive charge lies within \(O(1/n)\) of \(\mathcal S\).

## Crossing the exceptional plane

The positive sector in (9) is the global fine-graded condition \(\nu>0\). It is not a restriction to the physical half-space \(a_1>a_3\). In every original charge, \(\nu\ge|a_1-a_3|\); therefore both open half-spaces are entirely in this sector. Multiplication by \(g\) or \(E\) increases \(\nu\) by two and preserves \(\ker\delta\). All complete-divisor identities remain valid on a charge path that crosses \(a_1=a_3\).

For example, the exact inverse-\(E\) telescope is

\[
(1-X^{L\mu})F_N
=(1-x_2)\sum_{j=0}^{L-1}X^{j\mu}A_N,
\qquad L\ge0.
\tag{22a}
\]

Its coefficient at \(a\) has only the endpoint remainder \(F_N(a-L\mu)\). If the omitted zero-sector character is denoted by \(J_N^0\), then

\[
(1-x_2)\sum_{j=0}^{L-1}X^{j\mu}P_EJ_N^0
=(1-X^{L\mu})J_N^0.
\tag{22b}
\]

Thus intermediate crossings of the exceptional plane cancel in the completed signed telescope. Only its two endpoints need to be separated from that plane. Replacing each summand by its absolute coefficient value before this cancellation would lose (22b).

This observation also permits the old benchmark kernel from [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md) to be used at \((5,3,3,0)\). Taking \(L/n\to29/12\) gives the endpoint

\[
\left(\frac16,\frac7{12},3,0\right),
\tag{22c}
\]

and both endpoints are off the exceptional plane. By flavor permutation of the signed tube (23), choose \(x_1\) as its small scalar and \(\eta=1/20\). Since \(\log R^{-1}<24+2\log20<30\), the full signed endpoint cost is strictly below

\[
\frac{30}{6}+\frac1{20}\left(\frac7{12}+3\right)
=\frac{1243}{240}.
\tag{22d}
\]

Its physical grade is \(15/2\), so the old kernel's discarded quotient has a still smaller endpoint cap. At the old physical radius \(\beta=2/11\), the multiplier in the right side of (22a) has coefficient norm at most

\[
\frac{1+e^{-2\beta}}{1-e^{-6\beta}},
\tag{22e}
\]

uniformly in \(L\). Consequently the previous benchmark quotient gap below \(6.071\) also survives the complete finite telescope. This establishes its module compatibility and controls its terminal remainder. It does not evaluate the signed sum over the intervening \(E\)-channel charges.

## Terminal signed bound

The companion [divisor-charge-transport.md](divisor-charge-transport.md) supplies a complete anisotropic signed coefficient-norm theorem. For \(0<\eta\le1\), its legal radii are

\[
|x_1|=|x_3|=e^{-\eta},\qquad |p|=\frac1{16},\qquad
|x_2|=R=\frac{\eta^2}{8192e^{14}},
\tag{23}
\]

with \(\sup_N\|I_N\|_\varrho<\infty\) and
\(\log R^{-1}<24+2\log(1/\eta)\). This is the full signed index theorem, obtained there from the pinned dual Pieri norm estimate. Multiplication by either factor in (13) has a bounded coefficient norm at these same strict radii.

Take \(\eta=\delta=1/75\). Then \(\log R^{-1}<33\), and \(1+b<6/5\). The full analytic channels at \(\beta_\star\) therefore have local rate strictly below

\[
\frac1{75}\frac65+\frac{33}{75}
=\boxed{\frac{57}{125}}.
\tag{24}
\]

The transfer (18) applies at this endpoint and has smaller error \(5/12\). Thus (24) is also a bound for both actual channels in (21), retaining their annihilator terms. It also controls any sufficiently small fixed terminal band, with an \(O(\epsilon)\) correction.

For completeness, the Cauchy-weight vector in (23) is
\((\eta,\log R^{-1},\eta,\log16)\), whose squared norm is less than \(1099\). The entire Gaussian terminal error consequently has cap

\[
B_\kappa:=\frac{57}{125}+\frac{1099}{4\kappa}<\frac7{15},
\qquad\kappa\ge32768.
\tag{25}
\]

At the displayed minimum \(\kappa\), the gap to \(7/15\) is \(112163/49152000\). The actual-quotient error in (19) is smaller. These bounds include all original charge tails.

Both terminal thresholds lie below the fixed gravitational target: \(57/125<7/15<S_\star\). The last strict inequality follows already from \(\pi>25/8\) and \(\sqrt2>7/5\).

A slightly longer transport interval gives a smaller error threshold. If instead \(\delta=\eta=1/128\), then \(R=2^{-27}e^{-14}\) and \(\log R^{-1}=14+27\log2<33\). The terminal full-channel local cap is then \(171/640\), and its complete Gaussian cap is

\[
\frac{171}{640}+\frac{1099}{4\kappa}<\frac5{12},
\qquad\kappa\ge2048.
\tag{25a}
\]

At \(\kappa=2048\), the exact gap is \(1883/122880\). The actual quotient remains bounded by (8), also below \(5/12\). Thus all subsequent local statements hold on the longer segment \(\mathcal S_{128}=\{(1,t,b,0):1/128\le t\le b\}\) with clipping threshold \(5/12\); the Gaussian endpoint statement holds with that same threshold for \(\kappa\ge2048\). Its finite transport length is \(L_N=\lfloor66257n/432000\rfloor\). This variant exchanges a slightly longer retained segment for a smaller terminal cap.

## Segment rate and endpoint limit

For a compact set \(T\subset\mathbb R^4\), define \(\sigma_\pm^H(T)\) by the original added-one coefficient-window prescription with \(W_{N,\epsilon}(\alpha)\) replaced by the \(\epsilon\)-neighborhood of \(nT\). For the pair, absolute values are taken only after each derived channel is complete:

\[
\mathcal V_N(U)=\sum_{a\in U}\bigl(|A_N(a)|+|G_N(a)|\bigr).
\tag{26}
\]

The finite recurrences give the following two conclusions.

First, at the endpoint,

\[
\boxed{
\max\{57/125,s_\pm^{I}(\alpha_\star)\}
\le\max\{57/125,s_\pm^{\rm pair}(\alpha_\star)\}
\le\max\{57/125,\sigma_\pm^{I}(\mathcal S)\}.}
\tag{27}
\]

For the first inequality, use \(F_N=A_N-x_2G_N\), enlarge a local window by one lattice step, and use (18). For the second, apply (21) with (22) to every coefficient in the endpoint window. The resulting sums lie in an enlarged tube about \(\mathcal S\), and their multiplicity is polynomial in \(n\). The terminal band has rate strictly below \(57/125\) by (24). Finally replace \(F_N\) by \(I_N\) on that compact tube using the uniform quotient bound (6) and the absent exceptional planes.

Second, the complete segment has the exact clipped rate identity

\[
\boxed{
\max\{57/125,\sigma_\pm^{\rm pair}(\mathcal S)\}
=\max\{57/125,\sigma_\pm^{I}(\mathcal S)\}.}
\tag{28}
\]

To prove the upper inequality, use (21) coefficient by coefficient with \(J=a_2-\lfloor\delta n\rfloor\) when this is nonnegative. Every path stays in the same enlarged segment tube, while every starting value lies in the controlled terminal window. Coefficients with \(a_2<\lfloor\delta n\rfloor\) already lie in that terminal window. The path length and the number of repeated appearances of an input coefficient are polynomial in \(n\). The reverse inequality follows from the last identity in (12). This proves (28) with the rank limit taken before shrinking the tube, for all integer ranks and for both lower and upper rates.

For the upper rate only, compactness also gives

\[
\sigma_+^I(\mathcal S)=\sup_{\alpha\in\mathcal S}s_+^I(\alpha).
\tag{29}
\]

Indeed, any upper-rate bound in a sufficiently small window about each point has a finite subcover of the segment. No corresponding interchange of a supremum with a lower rank limit is assumed.

There is an entire-Gaussian version of the endpoint upper transfer. Define the segment norm by replacing \(|a-n\alpha|\) in (7) with \(\operatorname{dist}(a,n\mathcal S)\). Applying Minkowski to the finite identity (21) bounds each endpoint channel norm by its terminal norm plus \(O(n)\) times the segment norm of \(F_N\), with only the fixed lattice displacements \(d,\mu\). These displacements do not change the normalized added-one rate: the complete cochain exponential tail makes the far Gaussian tail arbitrarily small, while a bounded displacement changes the weight by a bounded factor on every fixed intensive compact set. Combining this with (19) and (25), for \(\kappa\ge32768\),

\[
\boxed{
\max\{7/15,g_\pm^I(\kappa,\alpha_\star)\}
\le\max\{7/15,g_\pm^{\rm pair}(\kappa,\alpha_\star)\}
\le\max\{7/15,\gamma_\pm^I(\kappa,\mathcal S)\},}
\tag{30}
\]

where \(\gamma_\pm\) denotes the two rates of the complete segment Gaussian norm. The uniform quotient estimate also applies to that norm, because the physical grade is maximized at \(\alpha_\star\) on the segment. Equation (30) is not an assertion that fixed-strength Gaussian rates equal local-window entropy.

The new evaluated result is the local and Gaussian transfer (18)–(19) for actual channels at an uncontrolled density, together with the explicit terminal gap and the finite segment identity (28). Neither (27) nor (28) determines the endpoint rate: transport can carry a signed contribution from earlier points of \(\mathcal S\). Controlling that remaining signed segment, or proving a local cancellation bound that removes it, is still necessary before identifying either channel's endpoint entropy or the original index entropy with \(S_\star\).
