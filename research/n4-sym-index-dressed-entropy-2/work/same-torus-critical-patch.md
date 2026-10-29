# Same-torus phase deletion

Date: 2026-10-28. Thirteenth analytic batch, starting from `5ef911a`. Status: a complete, explicit phase region on the **same optimized physical torus** has an original coefficient cap \(5S_B/6\), with complete Gaussian error cap \(11S_B/12\) for \(\kappa\ge1\). The deleted region contains a nonempty open set of unstable phases. The exact remaining phase current is \(\Delta_B>S_B/2\), is also nonempty, and retains the actual finite neutral-insertion band. No radial bridge, source truncation, or filter identification is used. New derivations await independent review.

The unit entry and twelfth continuation were reread. This note uses the actual band and its already-completed low and high packets from [neutral-band-pressure.md](neutral-band-pressure.md). The Markdown style skill is applied. No parameter scan, independent review, report edit, or commit is used.

## Exact torus and phase function

Keep

\[
\alpha_B=(1,B,B,0),\qquad A_B=1+2B,
\qquad B\in\left\{\frac{1035}{21296},\frac{544}{3375}\right\},
\]
\[
S_{1035/21296}=\frac{\pi\sqrt{2115}}{968},\qquad
S_{544/3375}=\frac{8\pi\sqrt2}{75},\qquad
\delta_B=\frac{S_B}{3A_B},\quad r_B=e^{-\delta_B}.
\tag{1}
\]

The optimized four-variable radii are exactly

\[
R_B=(r_B,r_B,r_B,r_B^{3/2}).
\tag{2}
\]

For \(X=R_Be^{i\theta}\), impose \(q=xuv/p\) in every mode; in particular \(|q|=r_B^{3/2}\) and \(\theta_q=\theta_x+\theta_u+\theta_v-\theta_p\). Write

\[
f_m(X)=1-\frac{(1-x^m)(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{3}
\]

The uniform full-torus source bound is

\[
|f_m(X)|\le C_Be^{-m\delta_B},\qquad
C_B=\frac{10}{(1-e^{-3\delta_B/2})^2}.
\tag{4}
\]

Choose a fixed \(J_B\) with \(C_Be^{-m\delta_B}\le1/2\) for all \(m>J_B\). Define the continuous, rank-independent phase function

\[
\boxed{
\Delta_B(\theta)=\sum_{m\ge1}\frac{(\operatorname{Re}f_m(R_Be^{i\theta})-1)_+}{m}
=\sum_{m=1}^{J_B}\frac{(\operatorname{Re}f_m(R_Be^{i\theta})-1)_+}{m}.}
\tag{5}
\]

Only the **phase test** is finite; every mode remains in the original gauge integrand. The previous stable region is precisely \(\mathcal C_B=\{\Delta_B=0\}\).

## Whole-gauge bound with every degree retained

Let

\[
F_N(X,U)=\exp\left[\sum_{m\ge1}\frac{f_m(X)}m(p_mp_{-m}-1)\right].
\]

Let \(W_N(U)\) be either the unit multiplier or the actual remaining band multiplier

\[
W_N^{\mathcal B}(U)=e^{-Q_N(U)}
\sum_{K_N^\star<k\le\lceil\Theta N^2\rceil}\frac{Q_N(U)^k}{k!},
\]
\[
Q_N(U)=\sum_{m\ge1}\frac{\Lambda\mathfrak q^m}{m}|p_m(U)|^2,
\qquad
K_N^\star=\left\lfloor\frac{3\Lambda S_B^3}{2560A_B^2}N^2\right\rfloor.
\tag{6}
\]

Both are invariant under common gauge rotation and lie in \([0,1]\) on the unitary cycle. The source and the original SU subtraction are unchanged. There is a constant independent of phase and rank such that

\[
\boxed{
\left|\int_{SU(N)}F_N(X,U)W_N(U)\,dU\right|
\le C N^{2J_B}\exp[N^2\Delta_B(\theta)].}
\tag{7}
\]

To prove this complete estimate, put

\[
h_m=\min\{1,\max(\operatorname{Re}f_m,0)\},\qquad
e_m=(\operatorname{Re}f_m-1)_+.
\]

Then \(\operatorname{Re}f_m\le h_m+e_m\), \(|p_m|^2\le N^2\), and the full excess contributes at most \(N^2\Delta_B\). The SU singlet subtraction contributes a bounded factor by (4). Rotation invariance converts the remaining integral to normalized U Haar measure.

For \(N\ge2\), the exact finite-rank Schur bound gives

\[
\begin{aligned}
\int_{U(N)}\exp\left[\sum_m\frac{h_m}{m}|p_m|^2\right]dU
&\le e^{\sum_m h_m/m}
\prod_{m\ge1}\bigl(1-(1-N^{-2})h_m\bigr)^{-1}\\
&\le C N^{2J_B}.
\end{aligned}
\tag{8}
\]

The first line separates the \(N^{-2}\) fraction of the source and uses \(|p_m|^2\le N^2\). Each of the first \(J_B\) product factors is at most \(N^2\); the full tail is uniformly bounded because \(h_m\le1/2\) there and decays geometrically. Equations (7)–(8) apply to the entire gauge group and the entire finite band at once. In particular they include every phase where one or more \(\operatorname{Re}f_m=1\), and do not approximate the insertion band by an individual degree.

## Complete phase region below gravity

For any fixed \(d\ge0\), define the closed phase region \(\mathcal D_B(d)=\{\Delta_B\le d\}\). Its actual coefficient current is

\[
w_N^{\mathcal D(d)}(a)=
\frac{R_B^{-a}}{(2\pi)^4}\int_{\mathcal D_B(d)}
e^{-ia\cdot\theta}
\int_{SU(N)}F_N(R_Be^{i\theta},U)W_N(U)\,dU\,d^4\theta.
\tag{9}
\]

Every external phase boundary is retained in the closed piece. No external contour or gauge boundary is moved. For every original charge \(a\in\mathbb Z^4\),

\[
|w_N^{\mathcal D(d)}(a)|\le C N^{2J_B}R_B^{-a}e^{dN^2}.
\tag{10}
\]

Since \(-\alpha_B\cdot\log R_B=A_B\delta_B=S_B/3\), this gives the original local-window bound, with rank taken first,

\[
s_+(w^{\mathcal D(d)};\alpha_B)\le d+S_B/3.
\tag{11}
\]

Use the fixed explicit threshold

\[
\boxed{
\mathcal D_B=\{\Delta_B\le S_B/2\},\qquad
\mathcal V_B=\{\Delta_B>S_B/2\}.}
\tag{12}
\]

For both the full original index and the actual finite-band current, the **complete** contribution over \(\mathcal D_B\) obeys

\[
\boxed{s_+(w^{\mathcal D};\alpha_B)\le5S_B/6<S_B.}
\tag{13}
\]

The choice \(S_B/2\) in (12) is a retained ordinary source excess, not a change of physical charge or gravitational normalization.

## Entire four-charge Gaussian error

Bound (10) holds on the whole original lattice. Completing the square in all four charge coordinates therefore gives

\[
\limsup_{N\to\infty}\frac1{2N^2}
\log\sum_{a\in\mathbb Z^4}|w_N^{\mathcal D}(a)|^2
e^{-2\kappa|a-N^2\alpha_B|_2^2/N^2}
\le\frac{5S_B}{6}+\frac{|\log R_B|_2^2}{4\kappa}.
\tag{14}
\]

The discrete Gaussian and the factor in (10) contribute only subquadratic terms. Here

\[
|\log R_B|_2^2=\frac{21}{4}\delta_B^2,
\qquad
\frac{|\log R_B|_2^2}{4\kappa}
=\frac{7S_B^2}{48A_B^2\kappa}.
\tag{15}
\]

Both targets have \(S_B<1/2\) and \(A_B>1\). Hence
\(7S_B/(4A_B^2)<7/8<1\), so for every \(\kappa\ge1\),

\[
\boxed{
\text{complete Gaussian error rate of }w^{\mathcal D}
\le\frac{11S_B}{12}<S_B.}
\tag{16}
\]

The same estimate is valid with an added-one convention. No physical charge tail or negative charge direction has been dropped.

## Both deleted and retained unstable regions are nonempty

An explicit path on the same four-dimensional torus is

\[
x(t)=u(t)=v(t)=r_Be^{-i\pi t/2},\qquad
p(t)=r_B^{3/2}e^{i\pi t/4},\qquad
q(t)=r_B^{3/2}e^{-7i\pi t/4},\quad 0\le t\le1.
\tag{17}
\]

Physical balance \(pq=xuv\) holds at every parameter value. At \(t=0\), all fugacities are positive, every \(f_m\in(0,1)\), and \(\Delta_B=0\). At \(t=1\), the endpoint is exactly

\[
x=u=v=-ir_B,\qquad p=q=e^{i\pi/4}r_B^{3/2}.
\tag{18}
\]

It lies strictly in the retained set \(\mathcal V_B\), not merely somewhere in the old unstable region. To see this without a scan, for \(r=r_B\) let

\[
D(r)=1+r^3-\sqrt2\,r^{3/2}=|1-e^{i\pi/4}r^{3/2}|^2.
\]

The exact first-mode excess at (18) is

\[
\operatorname{Re}f_1-1
=\frac{(1-r)\left[\sqrt2\,r^{3/2}(r^2+4r+1)
-(1-r)^2(1+r)^3\right]}{D(r)^2}.
\tag{19}
\]

For both targets, \(A_B<4/3\), \(\delta_B<2/15\), and \(r_B>13/15>4/5\). These inequalities follow directly from (1): \(S_{1035/21296}<3/20\), while \(S_{544/3375}<1/2\) and its \(A_B>5/4\). The elementary bounds \(\pi<22/7\), \(\sqrt{2115}<46\), and \(\sqrt2<10/7\) suffice.

For \(r\ge4/5\), \(\sqrt2\,r^{3/2}>1\), \(D(r)\le1\), and the bracket in (19) is greater than

\[
\frac{121}{25}-\frac8{25}=\frac{113}{25}>4.
\]

Also \(1-r=\int_0^{\delta_B}e^{-s}ds\ge r\delta_B\). Therefore

\[
\boxed{
\Delta_B(\theta(1))\ge\operatorname{Re}f_1-1
>4(1-r_B)>\frac{52}{15}\delta_B
>\frac32A_B\delta_B=\frac{S_B}{2}.}
\tag{20}
\]

The continuous function \(t\mapsto\Delta_B(\theta(t))\) starts at zero and ends above \(S_B/2\). It consequently attains \(S_B/4\) at an intermediate point. A neighborhood of that point has \(0<\Delta_B<S_B/2\). Thus the newly deleted region contains a genuine open family of unstable phases; the retained set also contains an open neighborhood of (18). Both are actual balanced physical phase regions on (2).

## Exact remaining original current

Let \(b_N^{\mathcal D}(a)\) and \(b_N^{\mathcal V}(a)\) denote (9) with the **actual finite-band** multiplier (6), over the two sets in (12). The exact original decomposition is

\[
\boxed{
c_N(a)=b_N^{\mathcal V}(a)+b_N^{\mathcal D}(a)
+c_N^{L^\star}(a)+c_N^{\rm high}(a).}
\tag{21}
\]

The original low packet still has local cap \(S_B/2\), and the inherited full high tail has its chosen negative error exponent. Together with (13), their completed sum has local cap \(5S_B/6\). Thus

\[
\boxed{
\max\{s_\pm(c;\alpha_B),5S_B/6\}
=\max\{s_\pm(b^{\mathcal V};\alpha_B),5S_B/6\}.}
\tag{22}
\]

The low packet's same-torus pointwise bound has raw cap \(S_B/6\), so its full Gaussian estimate is smaller than (16). Choose the already-allowed fixed upper cutoff \(\Theta\) large enough for the complete high tail to lie below the same error cap. The entire error in (21) then satisfies (16) for \(\kappa\ge1\).

Explicitly, the retained signed current is the original Cauchy integral over \(\Delta_B>S_B/2\), with all physical modes, all four phases in that region, all gauge configurations, the original SU subtraction, and every degree \(K_N^\star<k\le\lceil\Theta N^2\rceil\) retained. Its signed rate remains unknown. Equation (22) transfers the gravity-equality test to that exact current; it does not evaluate it.

## Same-torus signed critical collar

The new [complete stable-boundary theorem](original-phase-continuation.md), equations (1)–(22), supplies a separate signed amplitude statement on the very same torus (2). Its applicability does not require solving for an isolated first-mode point. Throughout the strict physical chamber,

\[
1-f_m=\frac{(1-x^m)(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}\ne0.
\tag{23}
\]

Thus every critical mode \(\operatorname{Re}f_m=1\) is nonreal. The theorem completes simultaneous critical modes by fixed Gaussian rotations and a signed debit on the entire bounded critical-field region. Every other field, higher source mode, and original SU term is included in that result.

Choose a fixed \(M_B\) with \(|f_m|\le1/4\) for \(m>M_B\) on the torus, and put

\[
H_B(\theta)=\max_{1\le m\le M_B}\operatorname{Re}f_m(R_Be^{i\theta}).
\]

For some fixed \(0<\varepsilon_B\le S_B/4\), the entire closed collar

\[
\mathcal W_B=\{\theta:H_B(\theta)\le1+\varepsilon_B\}
\]

has the uniform complete original amplitude

\[
\boxed{
I_N(R_Be^{i\theta})=G_0(R_Be^{i\theta})
\{1+O(e^{-c_BN})\},\qquad
G_0=e^{-\sum_m f_m/m}\prod_m(1-f_m)^{-1}\ne0.}
\tag{24}
\]

The harmless upper choice \(\varepsilon_B\le S_B/4\) is made by shrinking the collar supplied by that theorem. It gives no numerical lower bound on its width.

The path (17) shows that this is a genuine unstable collar. Its first exit from the closed stable set \(\{H_B\le1\}\) lies strictly between the two endpoints. At this boundary all critical modes are nonreal by (23), and the open neighborhood underlying (24) contains nearby points with \(H_B>1\). Those points have open unstable neighborhoods inside \(\mathcal W_B\). No external radius has changed.

The original phase current over \(\mathcal W_B\) has local cap \(S_B/3\) and complete Gaussian cap at most \(5S_B/12\) for \(\kappa\ge1\). This follows directly from the uniform bounded amplitude (24), the Cauchy cost in (11), and (15).

The actual finite band is obtained using its exact full-gauge identity,

\[
\boxed{\mathcal B_N^\star=I_N-L_N^\star-H_N^{\rm high}.}
\tag{25}
\]

On the same complete torus, the low packet has raw cap \(S_B/6\), while the full high tail has the already chosen negative cap. Subtracting these actual packets from (24), before taking any modulus, gives local cap \(S_B/2\) and complete Gaussian cap at most \(7S_B/12\) for the band phase current over \(\mathcal W_B\). Formula (24) is not asserted to be the band's own asymptotic, and its auxiliary graph is not transported through the band multiplier.

Use the disjoint deleted union

\[
\mathcal D_B\sqcup(\mathcal W_B\setminus\mathcal D_B).
\]

The complementary original phase set is exactly

\[
\boxed{
\mathcal A_B=
\{\theta:\Delta_B(\theta)>S_B/2,\ H_B(\theta)>1+\varepsilon_B\}.}
\tag{26}
\]

The explicit endpoint (18) lies in \(\mathcal A_B\): its first-mode excess exceeds \(S_B/2\) by (20), while \(\varepsilon_B\le S_B/4\). Thus this final retained set is also nonempty. Applying (24)–(25) only to the second deleted piece preserves the local error cap \(5S_B/6\) and the complete Gaussian cap \(11S_B/12\) from (13)–(16). Equation (22) holds with the actual band current restricted to \(\mathcal A_B\) in place of \(b^{\mathcal V}\).

All identities use a single fixed original four-phase Cauchy torus. There is no radial transport or missing phase-edge current. The signed collar may overlap the explicit excess region completely; no additional reduction outside \(\mathcal D_B\) is claimed without a quantitative lower bound on \(\varepsilon_B\). Its separate result is the evaluated full original amplitude (24), including simultaneous critical modes. The signed rate on the exact remaining set (26) remains unresolved.
