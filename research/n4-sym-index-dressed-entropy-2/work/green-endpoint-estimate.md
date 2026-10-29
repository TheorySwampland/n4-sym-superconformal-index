# Quantitative test of the lower Green endpoint

Date: 2026-10-28. Sixteenth exploration, baseline \(\texttt{5427491}\). Status: **the named \(7/10\) bound is UNMET**. Three tests rule out the proposed uniform scalar-conditioning, spectral-removal, and heat-contraction gains. Each test uses the actual endpoint and gives a quantitative failure of that specific mechanism. None bounds the complete signed physical current. The inherited \(733/1000\) ceiling is unchanged, and the original entropy comparison remains unresolved. The tested extensions are stopped. New derivations await independent review.

The full [entry](../ENTRY.md), [sixteenth coordination](../tmp/sixteenth-coordination.md), and [report completion requirement](../output/report.md#completion-requirement) were read. The [actual Green reduction](neutral-gram-pressure.md), [complete scalar extraction](fourth-charge-extraction.md), and [scalar coefficient geometry](scalar-coefficient-geometry.md) are inputs. The three new derivations are [scalar conditioning](../tmp/green-conditioned-scalar-estimate.md), [true-Casimir spectrum](../tmp/green-signed-spectral-estimate.md), and [complete heat tail](../tmp/green-heat-bridge-estimate.md). The Markdown style skill remains applied. No numerical scan, unchanged-proof review, report edit, commit, or new delegation was performed in this integration.

## Actual target

Retain the full original physical coefficient
\[
F_{N,a}(U)=[X^a]e^{S_N(X,U)},\qquad
S_N=\sum_{m\ge1}\frac{f_m(X)}m(p_mp_{-m}-1),
\]
\[
f=1-\frac{(1-x)(1-u)(1-v)}
{(1-p)(1-xuv/p)}.
\tag{1}
\]
The original SU subtraction and all four independent charges are included before taking a norm. With the unchanged neutral parameters,
\[
Q_N=\sum_{m\ge1}\frac{a_m}{m}|p_m|^2,\qquad
a_m=\Lambda\mathfrak q^m,\qquad
K_N=\lfloor\kappa_B^\star N^2\rfloor,\qquad
L_N=\lceil\Theta N^2\rceil,
\]
\[
w_k(q)=e^{-q}q^k/k!,\qquad
\kappa_B^\star=\frac{3\Lambda S_B^3}{2560(1+2B)^2},
\]
the requested current is
\[
\boxed{
J_{N,K}(a)=\int_{SU(N)}w_{K_N}(Q_N)
\Gamma_N(Q_N,\mathscr C_N^\dagger F_{N,a})\,dU.}
\tag{2}
\]
Here \(\mathscr C_N=-\mathscr L_N\) is the positive Haar Casimir and its pseudoinverse annihilates constants. It acts on the entire diagonal class function, not on a difference of matrix-label Casimirs.

The named estimate was
\[
\boxed{
\limsup_N N^{-2}\log
\left(1+\|J_{N,K}\|_{\gamma,\alpha_\star}\right)
\le\frac7{10},\qquad
\alpha_\star=(1,544/3375,544/3375,0),\quad
\gamma\ge4096.}
\tag{3}
\]
The Gaussian norm is the complete original coefficient norm, including its full charge tail, at each fixed strength. All fixed parameters precede the rank limit.

The inherited exact transfer is
\[
b_N(a)=g_Nc_N(a)+J_{N,K}(a)-J_{N,L}(a),
\]
\[
e_N=
\frac{J_{N,K}-J_{N,L}+g_N(\ell_N+t_N)}{1-g_N}
-b_N^\Omega.
\tag{4}
\]
The whole upper endpoint, low/high neutral-degree corrections, patch subtraction, and previous torus overlaps retain their completed subgravity bounds. Thus (3), if proved, would improve the original ceiling. Those completed errors are not the obstacle here and are not re-estimated.

## Common exact interface

Define the complete infinite Poisson tail and its Haar mean by
\[
\Psi_N(U)=\sum_{k>K_N}w_k(Q_N(U)),\qquad
\bar\Psi_N=\int\Psi_N\,dU,\qquad
\psi_N=\Psi_N-\bar\Psi_N.
\tag{5}
\]
This is not the finite band: its entire upper-tail correction remains in (4). Since \(\Psi_N'(Q)=w_{K_N}(Q)\), Haar self-adjointness gives
\[
\boxed{J_{N,K}(a)=\int\psi_NF_{N,a}\,dU.}
\tag{6}
\]
The constant projection in the Green inverse is included. Globally \(|\psi_N|\le1\). The complete positive Schur estimate gives
\[
\bar\Psi_N\le
C_{\mathfrak q}\left(1+\frac1{2a_1}\right)^{-K_N-1},
\qquad
C_{\mathfrak q}=
\prod_{m\ge1}(1-\mathfrak q^{m-1}/2)^{-1}<\infty.
\tag{7}
\]
This exact interface only identifies the tests below; it is not counted as a signed estimate.

## Scalar-conditioning test

The complete scalar convolution remains
\[
J_{N,K}(A,\beta)=
\int_{U(N)}\psi_N(U)
\sum_{j=0}^{M+1}Q_{N;\beta,j}(U)
h_{A-j}[U\otimes U^{-1}]\,dU.
\tag{8}
\]
The entire polynomial \(Q_{N;\beta}\), its original scalar SU factor, every scalar layer, and all signs are retained.

Use the Poisson-kernel density with moments
\(\rho_m=3^{-m/2}\). Its scalar condensation threshold is
\(\mathcal A_c(\rho)=1/2\). Its actual all-rank quantile box \(\mathcal B_N\) has
\(|p_1|^2/N^2\to1/3\), uniformly. The fixed cutoff obeys
\(\kappa_B^\star/a_1<3/10240\), so the complete Poisson lower-tail bound and (7) imply
\[
\boxed{
\sup_{\mathcal B_N}|\psi_N-1|
\le2e^{-c_BN^2},\qquad
c_B=\frac{\kappa_B^\star}{8a_1}>0.}
\tag{9}
\]
For every charge in the original radius-\(1/1000\) target window and every layer in (8), the inherited support estimate gives
\[
(A-j)/N^2\in[51/100,1001/1000]
\]
eventually. The scalar geometry theorem therefore gives, uniformly over all those layers,
\[
N^{-2}\log\nu_{N,A-j}(\mathcal B_N)\longrightarrow0,
\qquad
d\nu_{N,A-j}
=\frac{h_{A-j}[U\otimes U^{-1}]}{p_N(A-j)}\,dU.
\]
Consequently
\[
\int_{\mathcal B_N}\psi_N\,d\nu_{N,A-j}
=\nu_{N,A-j}(\mathcal B_N)
\{1+O(e^{-c_BN^2})\}
\tag{10}
\]
has zero ordinary quadratic logarithmic rate. The same statement holds with \(|\psi_N|\).

Thus the actual adjoint Green weight has no extra quadratic localization cost on a single family surviving every scalar layer. This rules out the tested positive-conditioning gain. It does not estimate the signed \(Q_{N;\beta,j}\)-correlation in (8), which may cancel within the box and across its full complement.

## Spectral-removal test

For either inherited small target \(B\), take
\[
a_N=(N^2,\operatorname{round}(BN^2),
\operatorname{round}(BN^2),0),\qquad
D_N=N^2+2\operatorname{round}(BN^2).
\]
Write \(D_N-N(N-1)=q_N(N-1)+r_N\), with
\(0\le r_N<N-1\), and set
\[
\lambda_{N,i}=2(N-i)+q_N+\mathbf1_{\{i\le r_N\}}
\quad(i<N),\qquad \lambda_{N,N}=0.
\tag{11}
\]
This is an actual target-supported canonical diagonal label of size \(D_N\). The full-fold maximal-grade block identity makes its diagonal coefficient strictly positive. Its consecutive momenta have gap at least three, and its label Casimir satisfies \(c_{\lambda_N}/N^3\to2/3\).

At the fixed tilt \(t=1/10\), the exact Toeplitz minor for
\(|s_{\lambda_N}|^2dU\) obeys
\[
\int e^{t(p_1+p_{-1})}|s_{\lambda_N}|^2dU
=\det[I_{\ell_i-\ell_j}(2t)]
\ge(126/125)^N.
\]
Using \(\sigma_B=\sqrt{2\kappa_B^\star/a_1}<3/250\), this forces sufficient mass onto
\(\operatorname{Re}p_1/N\ge\sigma_B\), where the entire actual neutral band is eventually at least \(1/2\). Hence
\[
\boxed{
G_N^\chi(\lambda_N,\lambda_N)
\ge\frac14e^{-CN},\qquad
C=\frac15-\log(126/125),}
\tag{12}
\]
and that actual Gram diagonal has zero quadratic rate.

The label Casimir alone would not establish a statement about the group spectrum of a diagonal product. The child therefore retains the entire character expansion
\[
H_N=|s_{\lambda_N}|^2-1
=\sum_{\nu\ne0}m_{\nu,N}s_\nu,\qquad
0\le m_{\nu,N}\le\dim\nu.
\]
Set
\[
d_0=\kappa_B^\star\log(1+1/a_1)>0,\qquad
\mathcal L_N=\frac{d_0N^2}{4\log(N+1)}.
\]
Let \(H_N^{\rm low}\) contain every nontrivial **true group-Casimir** character with \(c_\nu\le\mathcal L_N\), and
\(H_N^{\rm high}=H_N-H_N^{\rm low}\). The exact identity
\[
J_{N,K}(s_\nu)=\int\Psi_Ns_\nu\,dU
\]
includes cancellation of the inverse Casimir by integration by parts. The evaluated Haar tail rate \(-d_0\), the bounds \(c_\nu\ge|\nu|\) and \(\dim\nu\le N^{|\nu|}\), and the complete partition count give
\[
|J_{N,K}(H_N^{\rm low})|
\le e^{-d_0N^2/2+o(N^2)}.
\]
Combining this with (12) and the complete upper neutral-tail bound proves
\[
\boxed{
\lim_NN^{-2}\log
|J_{N,K}(H_N^{\rm high})|=0.}
\tag{13}
\]

Thus the complete complementary true spectrum above the growing cutoff cannot be discarded merely from the rare neutral endpoint and Casimir inverse. This source-supported diagonal test is not the full physical \(F_{N,a_N}\). It does not control the signed coefficients multiplying this diagonal or all the other diagonal and off-diagonal components.

## Complete heat-tail test

For \(P_t=e^{-t\mathscr C_N}\), the complete time tail is exactly
\[
\boxed{
\mathcal J_{N,K}^{\ge t_*}[F]
:=\int_{t_*}^\infty\int
\Gamma_N(\Psi_N,P_tF)\,dU\,dt
=\int(P_{t_*}\Psi_N-\bar\Psi_N)F\,dU.}
\tag{14}
\]
Every later heat time and the constant subtraction are included. No single-time proxy is substituted for this tail.

At \(t_*=1/N\), the projected trace martingale for SU Brownian motion has
\[
\mathscr L_Nr_\phi=-(N-1/N)r_\phi,\qquad
\Gamma_N(r_\phi,r_\phi)\le1/N.
\]
Its exponential martingale estimate implies
\[
\Pr_{U_0}\{|p_1(U_{1/N})|/N<1/8\}
\le e^{-N^2/1536}
\quad\text{if }|p_1(U_0)|/N\ge1/2.
\]
The fixed Poisson cutoff and (7) then prove
\[
P_{1/N}\Psi_N-\bar\Psi_N
\ge1-Ce^{-dN^2}
\quad\text{on }\mathcal A_N=\{|p_1|/N\ge1/2\}.
\tag{15}
\]

This persistence also occurs within the actual finite gauge-degree budget. Normalize
\[
T_N=\frac{|p_1|^{2D_N}}{\int|p_1|^{2D_N}dU}.
\]
It is the balanced all-first-cycle three-scalar term before the full signed physical sum. A strictly positive density with moments
\(\rho_1=3/5,\rho_2=1/4\) and no higher moments has full Haar cost \(313/800\). Its quantile boxes prove
\[
\int_{\mathcal A_N^c}T_N\,dU
\le e^{-N^2(\delta_B+o(1))},\qquad
\delta_B=2(1+2B)\log(6/5)-313/800>0
\tag{16}
\]
at both small targets, through every sufficiently large rank. In particular the smaller target has
\(\delta_B>90567/11712800\).

Consequently the complete tail functional on the balanced finite-character space permitted by this gauge degree satisfies
\[
\boxed{
1-Ce^{-d'N^2}
\le\|\mathcal J_{N,K}^{\ge1/N}\|_{L^1\to\mathbb C}
\le1.}
\tag{17}
\]
The whole short-time interval contributes only exponentially little on this test. The unsuppressed part is precisely the retained complete tail. A source-independent heat contraction therefore gives no negative quadratic operator factor. The positive polynomial \(T_N\) is not substituted for the complete signed \(F_{N,a_N}\), so (17) does not lower-bound the actual current in (2).

## Outcome and stopping condition

The three new quantitative results have distinct scopes:

* Equation (10) rules out an additional localization debit from positive scalar conditioning and the actual adjoint Green weight alone, uniformly over every needed scalar layer in the stated original window.
* Equation (13) rules out uniformly deleting the complete growing true-Casimir complement using only endpoint rarity and the Green inverse, on an actual source-supported diagonal component.
* Equation (17) rules out a uniform quadratic gain from completing the ordinary heat tail, even within the physical target's balanced gauge-degree budget.

None is a signed upper estimate for (2). They neither prove nor disprove (3), and they give no new original lower rate. The physical source still requires cancellation between all its components before a norm is taken. Every scalar root, polynomial forcing term, physical mode, SU column, neutral tail, gauge complement, and phase overlap remains in the required observable.

The named \(7/10\) target is therefore **UNMET**. No improvement of \(733/1000\), counterexample to the dressed entropy, or proof of equality is claimed. The tested conditioning, spectral, and heat extensions are stopped. A later route needs a quantitatively justified estimate of the complete signed physical correlation; another form of (6), (8), or (14) alone is not a continuation criterion.

Artifact validation is limited to UTF-8, raw control bytes, paired TeX delimiters, Markdown list style, and local links. It is not an independent mathematical review.
