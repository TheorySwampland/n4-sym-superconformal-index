# Controlled growth along the ordinary-degree marker

Date: 2026-10-28. Tenth analytic batch, after commit f1f8579. Status: unconditional growth bounds for the complete marked index and its rank-wall correction, a subgravity initial marker interval, and a sharper upper bound for the original endpoint residual. The signed continuation from that interval to the gravitational endpoint remains unresolved. The unit entry and ninth continuation were read. No numerical scan, new cutoff, independent review, shared-report edit, or commit was performed. One exact rational calculation checked the fixed constants below.

## Result

Put
\[
n=N^2,\qquad b=\frac{544}{3375},\qquad
\alpha_\star=(1,b,b,0),\qquad
H=2b=\frac{1088}{3375},\qquad
S_\star=\frac{8\pi\sqrt2}{75}.
\tag{1}
\]
For the original ordinary-degree marker, keep the SU factor unmarked:
\[
\mathcal I_N(z;X)
=E(X)\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{z^mf_m(X)}m
|\operatorname{Tr}U^m|^2\right]dU,
\qquad 0\le z\le1.
\tag{2}
\]
At \(z=1\), this is exactly the original index.

There is an explicit growth bound for this complete signed integral, including the finite-rank wall:
\[
\boxed{
\limsup_N\frac1n\log
\sup_{\text{physical phases}}|\mathcal I_N(z;X)|
\le C_t(z):=
\sum_{m\ge1}\frac{\bigl[(1+\Psi(t^m))z^m-1\bigr]_+}{m},
\quad
\Psi(s)=\frac{8s^2(1+s^2)}{(1-s^2)^2}.}
\tag{3}
\]
The finite-rank error is uniform for real \(z\in[0,1]\). The entire physical source remains in (2).

After original four-charge Gaussian localization, (3) controls the complete marked array and the marked rank-wall correction. It yields a subgravity interval for the same finite carrier:
\[
\boxed{
0\le z\le\frac{51}{80},\quad\kappa\ge4096
\quad\Longrightarrow\quad
\text{upper Gaussian rate}<S_\star-\frac{467}{122880}.}
\tag{4}
\]
The saved carrier error remains at most \(7/15\) throughout this real marker interval and beyond it, as proved below.

An independent endpoint application of the same full-mode bound, at the fixed transverse radius \(t=2/15\), improves the actual original norm ceiling to
\[
\boxed{
\limsup_N\frac1n\log(1+\|c_N\|_{\kappa,\alpha_\star})
\le U_\kappa^{\rm new}
<\frac{3314691}{4096000}<\frac{81}{100},
\qquad\kappa\ge4096.}
\tag{5}
\]
This improves the previous \(5/6\) ceiling but remains above \(S_\star\).

The smaller endpoint ceiling strengthens the evaluated cancellation of the complete maximal-degree packet and its lower-degree complement: the relative Gaussian error rate is below \(-7/100\). More generally, the same cancellation persists uniformly on the fixed real marker interval \(99/100\le z\le1\), with a rate gap greater than \(1/20\). This concerns the actual complete lower-degree sum, not a degreewise positive estimate.

The initial estimate (4) is not analytically transported to \(z=1\). The endpoint bound (5) is proved separately, and the remaining signed residual is still not evaluated at gravity.

## Full-source marker bound

Use one legal torus at a time:
\[
x=r_Ne^{i\theta_x},\qquad
r_N=e^{-\delta_N},\qquad
\delta_N=\frac1{\log(N+e)},\qquad
|u|=|v|=|p|=t\le\frac14,\qquad q=xuv/p.
\tag{6}
\]
Every phase is unrestricted. The original factorization is
\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\]
\[
E(X)=(1-x)\exp\left[-\sum_m\frac{g_m}{m}\right].
\tag{7}
\]

The quotient-domain inequality in [phase-cover.md](phase-cover.md), equations (5)–(10), gives
\[
\operatorname{Re}(f_m-1)\le\Psi(t^m).
\]
For the real ordinary-degree marker,
\[
\operatorname{Re}(z^mf_m-1)
=z^m\operatorname{Re}(f_m-1)-(1-z^m)
\le(1+\Psi(t^m))z^m-1.
\tag{8}
\]
This uses one actual physical phase configuration, with no independent modewise phase selection.

The finite-rank Weyl estimate can be smoothed by \(r_N\), even though the marked scalar reference is \(zx\). Indeed
\[
\operatorname{Re}(z^mx^m)\le r_N^m,
\qquad |z^mg_m|\le2D(t)t^m,
\qquad D(t)=\frac6{(1-t)^2}.
\]
Consequently
\[
\bigl[\operatorname{Re}(z^mf_m)-r_N^m\bigr]_+
\le
\bigl[\operatorname{Re}(z^mf_m-1)\bigr]_+
+\min\{1-r_N^m,2D(t)t^m\}.
\tag{9}
\]
With
\[
L_N=\left\lceil\frac{\log(1/\delta_N)}{|\log t|}\right\rceil,
\]
the complete smoothing error is bounded by
\[
\sum_{m\ge1}\frac{\min\{1-r_N^m,2D(t)t^m\}}m
\le\delta_NL_N+
\frac{2D(t)t\,\delta_N}{(L_N+1)(1-t)}
=o(1).
\tag{10}
\]
The remaining Weyl prefactor contributes at most \(\delta_Nn/2\), and the scalar diagonal normalization contributes \(N\log(1/(1-r_N))=o(n)\). The complete unmarked SU factor in (7) is uniformly bounded in modulus on (6). Thus
\[
\boxed{
|\mathcal I_N(z;X)|
\le\exp[n(C_t(z)+\eta_{N,t})],\qquad
\eta_{N,t}\longrightarrow0,}
\tag{11}
\]
uniformly in all physical phases and \(z\in[0,1]\).

The series defining \(C_t\) converges uniformly, since its terms are bounded by \(\Psi(t^m)/m\). It is increasing in \(z\), and
\[
C_t(z)=0
\quad\text{when}\quad
0\le z\le\frac1{1+\Psi(t)}.
\tag{12}
\]
A vanishing bracket in (3) means that its complete mode has nonpositive shifted real energy in this upper estimate. No mode is deleted from the signed integral.

## Marked stable gas and the complete wall correction

Define the stable marked product and its exact wall difference by
\[
\mathcal S(z;X)=
E(X)\prod_{m\ge1}(1-z^mf_m)^{-1},
\qquad
\mathcal T_N(z;X)=\mathcal S(z;X)-\mathcal I_N(z;X).
\tag{13}
\]
The degree homotopy from [finite-singlet-asymptotic.md](finite-singlet-asymptotic.md), equations (25)–(26), writes
\[
1-z^mf_m=(1-(zx)^m)(1-h_m^{(z)}),
\]
\[
h_m^{(z)}
=\frac{z^m(1-x^m)}{1-z^mx^m}h_m,\qquad
|h_m^{(z)}|\le|h_m|,
\qquad
\operatorname{Re}h_m^{(z)}<31/32.
\tag{14}
\]
The physical mode envelope \(|h_m|\le8t^m\) makes the remaining product uniformly summable. For example,
\[
\log\left|\prod_m(1-h_m^{(z)})^{-1}\right|
\le32\sum_m|h_m|\le\frac{256}{3}.
\]
Therefore, uniformly on (6) and \(0\le z\le1\),
\[
\boxed{
|\mathcal S(z;X)|
\le K_t\exp\left(\frac{\pi^2}{6\delta_N}\right)
=e^{o(n)}.}
\tag{15}
\]
Combining (11) and (15) gives the same \(C_t(z)\) raw upper cap for the complete wall correction \(\mathcal T_N\).

The stable product in (13) is defined first near \(z=0\), where its full cycle series converges absolutely. Equation (14) prevents a denominator zero on the complete torus during real continuation to \(z=1\), and supplies normal convergence in neighborhoods of this path. Each fixed original physical coefficient of the formal product is a polynomial in \(z\), since its ordinary degree is bounded by half its physical grade. Its Cauchy coefficient therefore agrees with that polynomial along the whole path by analytic continuation. This identifies (13) with the exact marked forbidden-Schur difference coefficientwise; no absolute Frobenius convergence at the endpoint is assumed.

The marked stable gas is generally not the factorized unmarked graviton product. Equation (15) is a raw torus estimate. Its coefficient and Gaussian rates need not be zero.

## Whole four-charge transfer

Let \(c_N(z;a)\) and \(t_N(z;a)\) be the original coefficient arrays of (2) and (13). Keep
\[
\|v_N(z)\|_{\kappa,\alpha_\star}^2
=\sum_{a\in\mathbb Z^4}|v_N(z;a)|^2
\exp\left[-\frac{2\kappa}{n}|a-n\alpha_\star|^2\right].
\tag{16}
\]
Write \(\beta=-\log t\) and
\(\lambda_N=(\delta_N,\beta,\beta,\beta)\).
The Cauchy estimate from (11) holds for every original charge:
\[
|c_N(z;a)|
\le\exp[n(C_t(z)+\eta_{N,t})+\lambda_N\cdot a].
\]
Completing the full four-dimensional square gives
\[
\boxed{
\limsup_N\frac1n\log(1+\|c_N(z)\|_{\kappa,\alpha_\star})
\le V_{t,\kappa}(z)
:=C_t(z)+H\beta+\frac{3\beta^2}{4\kappa}.}
\tag{17}
\]
The same cap holds for \(t_N(z)\). The finite-rank errors are uniform in \(z\in[0,1]\) and \(\kappa\ge4096\). This includes every charge tail; a physical-prefix projection may be applied afterward as a contraction.

For the marked stable array alone, the corresponding bound is
\[
H\log4+\frac{3\log^24}{4\kappa}
<\frac{91}{200}+\frac3{8192}<\frac7{15},
\qquad\kappa\ge4096,
\tag{18}
\]
using \(H<13/40\), \(\log4<7/5\), and \(\log^24<2\). No unmarked zero-coefficient-rate theorem is used in (18).

Now mark every ordinary degree in the existing finite carrier by \(z^D\), leaving its SU factor unmarked and all its diagram/cycle selections unchanged. Let \(F_N(z)\) denote that carrier before its overall minus sign. Then
\[
c_N(z)=e_N(z)-F_N(z).
\tag{19}
\]
The saved error cap extends uniformly along the real path:
\[
\boxed{
\limsup_N\frac1n\log(1+\|e_N(z)\|_{\kappa,\alpha_\star})
\le\frac7{15},\qquad 0\le z\le1,\quad\kappa\ge4096.}
\tag{20}
\]
Here is the full error accounting.

* The marked physical tail \(j>3n\) satisfies the previous negative Gaussian bound, because (11) is uniformly no larger than the unmarked full-phase cap used in [singlet-heat-pressure.md](singlet-heat-pressure.md).
* The marked stable gas is controlled by (18).
* In the small-dimension Schur estimate and both cycle-count estimates, each complete ordinary-degree contribution acquires a real factor \(0\le z^D\le1\). Their proved positive upper comparisons therefore remain valid uniformly, with the same \(7/15\) ceiling.

All these statements concern bounds already taken after exact singlet assembly. No trace over unprojected gauge representations is introduced. The exact same four-charge weight is used in (16)–(20). Consequently
\[
\limsup_N\frac1n\log(1+\|F_N(z)\|_{\kappa,\alpha_\star})
\le\max\{7/15,V_{t,\kappa}(z)\}.
\tag{21}
\]

## Evaluated initial marker interval

For \(t=1/4\),
\[
1+\Psi(1/4)=\frac{361}{225}.
\]
When \(z\le2/3\), every \(m\ge2\) term in (3) vanishes: indeed \(\Psi(1/16)<1/16\), and
\[
z^m(1+\Psi(4^{-m}))
\le\frac49\frac{17}{16}=\frac{17}{36}<1.
\]
Thus, on this interval,
\[
C_{1/4}(z)=\left[\frac{361}{225}z-1\right]_+.
\]
In particular,
\[
\boxed{z\le51/80\quad\Longrightarrow\quad
C_{1/4}(z)\le\frac{137}{6000}.}
\tag{22}
\]

The saved gravitational allowance is
\[
S_\star-H\log4>\frac{27}{1000}.
\]
Using (17) and \(\log^24<2\), for \(\kappa\ge4096\) the complete marked array and wall correction satisfy
\[
S_\star-V_{1/4,\kappa}(z)
>\frac{27}{1000}-\frac{137}{6000}-\frac3{8192}
=\frac{467}{122880}>0,
\qquad 0\le z\le51/80.
\tag{23}
\]
The saved error itself has gap \(S_\star-7/15>1/150>467/122880\). Equation (21) therefore proves (4) for the full finite carrier as well. No additional degree, source, phase, or gauge restriction has been imposed.

This is a bound for the actual marked family on a fixed interval, not only a statement that its stable Gaussian product has no pole.

## Improved original endpoint bound

A different complete Cauchy torus, with \(t=2/15\), gives the endpoint improvement without a mode scan. The same complete tail estimate as in (3) gives
\[
\begin{aligned}
C_{2/15}(1)
&\le\Psi(2/15)+
\frac{4(2/15)^4(1+(2/15)^4)}
{(1-(2/15)^2)(1-(2/15)^4)^2}\\
&=:C_*=\frac{85656800608}{566040864701}
<\frac{19}{125}.
\end{aligned}
\tag{24}
\]
Every physical source mode is included in this rational upper estimate.

Put \(\beta_*=\log(15/2)\). A finite exponential certificate is
\[
e^{101/50}
>\left(\sum_{k=0}^{6}\frac{2^k}{k!}\right)\left(1+\frac1{50}\right)
=\frac{331}{45}\frac{51}{50}
=\frac{15}{2}+\frac1{375}.
\]
Hence \(\beta_*<101/50\) and \(\beta_*^2<41/10\). The actual complete endpoint norm has
\[
\boxed{
U_\kappa^{\rm new}
=C_*+H\log(15/2)
+\frac{3\log^2(15/2)}{4\kappa}.}
\tag{25}
\]
For every \(\kappa\ge4096\),
\[
\begin{aligned}
U_\kappa^{\rm new}
&<\frac{19}{125}+\frac{13}{40}\frac{101}{50}
+\frac{123}{163840}\\
&=\frac{3314691}{4096000}
=\frac{81}{100}-\frac{3069}{4096000}.
\end{aligned}
\tag{26}
\]
Equations (17), (24), and (26) prove (5). Since \(C_t(z)\le C_t(1)\), this same upper ceiling holds for the complete marked index throughout \(0\le z\le1\). Together with (20), it also bounds the marked finite carrier by \(81/100\).

The torus at \(2/15\) is used for the entire coefficient array. It is not a radius change of a restricted phase patch. The improved endpoint estimate is independent of the subgravity interval (23); no analytic continuation inequality carries (23) to the endpoint.

## Cancellation on a fixed interval near the endpoint

Use the already evaluated packet from [singlet-hard-wall.md](singlet-hard-wall.md):
\[
b_N=\lfloor bn\rfloor,\qquad
D_N=n+2b_N,\qquad
a_N=(n,b_N,b_N,0),\qquad c=1+2b<4/3.
\]
At physical grade \(j=2D_N\), write the complete marked carrier as
\[
\mathsf P_{j=2D_N}F_N(z)
=z^{D_N}P_N+Q_N(z).
\tag{27}
\]
Here \(P_N\) is the entire retained maximal-degree minimal-grade packet. The term \(Q_N(z)\) contains every retained lower ordinary degree, with its full physical source and nonvacuum SU shifts. No higher ordinary degree can enter this physical grade.

For every fixed \(\kappa\ge4096\), the saved packet theorem gives
\[
\frac1n\log\|P_N\|_{\kappa,\alpha_\star}\longrightarrow\Psi_\kappa,
\qquad
\Psi_\kappa\ge S_{\rm id}>\frac{22}{25},
\]
\[
\frac1n\log P_N(a_N)\longrightarrow S_{\rm id},
\qquad
S_{\rm id}=c\log c-2b\log b.
\tag{28}
\]
The degree marker multiplies this complete packet exactly by \(z^{D_N}\).

The grade projection in (27) is contractive. Equations (19), (20), and (26) therefore give the uniform residual bound
\[
\limsup_N\sup_{0\le z\le1}
\frac1n\log(1+\|z^{D_N}P_N+Q_N(z)\|_{\kappa,\alpha_\star})
<\frac{81}{100}.
\tag{29}
\]
For \(99/100\le z\le1\),
\[
\Psi_\kappa+c\log z
>\frac{22}{25}-\frac4{297},
\]
because \(\log(99/100)>-1/99\). Subtracting the ceiling in (29) gives
\[
\boxed{
\Gamma:=\frac{22}{25}-\frac4{297}-\frac{81}{100}
=\frac{1679}{29700}>\frac1{20}.}
\tag{30}
\]
Consequently, uniformly on this fixed real marker interval,
\[
\boxed{
\limsup_N\sup_{99/100\le z\le1}
\frac1n\log
\frac{\|z^{D_N}P_N+Q_N(z)\|_{\kappa,\alpha_\star}}
{\|z^{D_N}P_N\|_{\kappa,\alpha_\star}}
\le-\Gamma<-\frac1{20}.}
\tag{31}
\]
The two norm triangle inequalities also give the evaluated complement rate
\[
\frac1n\log\|Q_N(z)\|_{\kappa,\alpha_\star}
=\Psi_\kappa+c\log z+o(1)
\tag{32}
\]
uniformly for \(99/100\le z\le1\), at each fixed \(\kappa\).

At the target charge sequence,
\[
\boxed{
\frac{Q_N(z;a_N)}{z^{D_N}P_N(a_N)}
=-1+O\!\left(e^{-(\Gamma-o(1))n}\right),}
\tag{33}
\]
again uniformly on the interval. In particular, the complete lower-degree coefficient is eventually negative there. The error in (33) follows from the same coefficient or fixed-strength Gaussian bound; the lattice rounding has only subquadratic cost.

At \(z=1\), the factor \(c\log z\) vanishes. The stronger endpoint gap is
\[
\boxed{
\limsup_N\frac1n\log
\frac{\|P_N+Q_N(1)\|_{\kappa,\alpha_\star}}
{\|P_N\|_{\kappa,\alpha_\star}}
<-\frac7{100},}
\tag{34}
\]
with the corresponding coefficient-ratio error
\(-1+O(e^{-(7/100-o(1))n})\).

Thus the cancellation is not confined to one isolated marker value. It persists throughout a fixed interval of the actual degree homotopy. Its residual still has only the upper ceiling (25), which is above \(S_\star\).

## Remaining continuation

The complete marked growth function (3), the marked stable estimate (15), and the original four-charge transfer provide unconditional control of the full finite-rank family. They give a subgravity initial segment and a stronger original endpoint bound. They do not give a signed analytic continuation carrying the smaller initial bound across the remaining marker interval.

The stable Gaussian margin alone still does not estimate the rank-wall correction at gravity. The order-\(N+1\) zero of that correction at the marker origin is not used to conceal an uncontrolled quadratic growth factor. Conversely, the evaluated packet cancellation (31) shows that a positive estimate in ordinary degree remains too large even on a whole interval near the required endpoint.

No original entropy equality, new-density lower bound, or counterexample is obtained. The new control is the explicit complete growth envelope, its uniform marked-error transfer, the improved original ceiling below \(81/100\), and the stronger robust cancellation of the actual cross-degree residual.
