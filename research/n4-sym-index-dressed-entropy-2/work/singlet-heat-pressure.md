# A finite singlet target at the small dressed charge

Date: 2026-10-28. Eighth analytic batch. Status: explicit full-Gaussian charge-tail bound and finite singlet reduction, awaiting independent review. The retained singlet and heat pressures remain unevaluated. The entry, current report, seventh continuation, and common Gaussian/phase remainder were read. No numerical search or independent review was performed; one exact rational-arithmetic calculation checked the displayed constants.

## Result

Keep the original four-charge coefficient array at

\[
\alpha_\star=\left(1,\frac{544}{3375},\frac{544}{3375},0\right),
\qquad
S_\star=\frac{8\pi\sqrt2}{75},
\qquad n=N^2.
\tag{1}
\]

For \(j(a)=2(a_1+a_2+a_3)+3a_4\), define the square-root Gaussian norm by

\[
\|v\|_{N,\kappa}^2
=\sum_{a\in\mathbb Z^4}|v(a)|^2
\exp\left[-\frac{2\kappa}{n}|a-n\alpha_\star|_2^2\right].
\tag{2}
\]

The complete original tail above physical grade \(3n\) obeys

\[
\boxed{
\limsup_{N\to\infty}\frac1n
\log\|\mathbf1_{\{j>3n\}}c_N\|_{N,\kappa}
\le-\frac{15521771161}{61236000000}
<-\frac14,
\qquad \kappa\ge256.}
\tag{3}
\]

The finite-rank errors tend to zero uniformly over \(\kappa\ge256\). This is the ordinary logarithm of the omitted norm; its added-one pressure is zero. In particular, the earlier proposed error ceiling \(-1/5\) holds with room to spare.

Thus the original norm can be replaced, at every such fixed Gaussian strength and both all-rank pressure limits, by its finite original physical prefix \(j\le3n\). That prefix has an exact ordinary-Schur assembly with symmetric degree at most \(\lfloor3n/2\rfloor\). It can also be intersected, after the completed coefficient extraction, with the common Gaussian/phase remainder from [gaussian-phase-remainder.md](gaussian-phase-remainder.md), preserving that note's error gap below \(S_\star\).

These are quantitative reductions of the actual singlet target. They do not evaluate the retained norm or supply a new lower rate.

## Complete Haar cap on the slow torus

Use the same legal torus as the common remainder:

\[
\delta_N=\frac1{\log(N+e)},\quad r_N=e^{-\delta_N},
\quad |x|=r_N,\quad |u|=|v|=|p|=\frac14,
\quad q=xuv/p.
\tag{4}
\]

All four independent phases are unrestricted. Write

\[
f_m-1=(x^m-1)K_m,
\qquad
K_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\]

The quotient-domain inequality proved in [phase-cover.md](phase-cover.md), equations (5)–(10), applies with every \(m\) and \(s=4^{-m}\):

\[
[\operatorname{Re}(f_m-1)]_+
\le\Psi(4^{-m}),
\qquad
\Psi(s)=\frac{8s^2(1+s^2)}{(1-s^2)^2}.
\tag{5}
\]

Only this radius-independent elementary inequality is imported from the older benchmark cover. Its old benchmark, retained phase region, and pressure target are not used.

Separating the first mode only in the upper estimate gives

\[
\begin{aligned}
\sum_{m\ge1}\frac{\Psi(4^{-m})}{m}
&\le\frac{136}{225}
+\frac{8(1+1/256)}{(1-1/256)^2}
\sum_{m\ge2}\frac{16^{-m}}m\\
&\le\frac{136}{225}
+\frac{526336}{65025}\frac1{480}
=:C_0=\frac{606008}{975375}<\frac23.
\end{aligned}
\tag{6}
\]

No physical source mode has been removed.

For clarity, the finite-rank Haar smoothing also works on the slow radius (4). The exact Weyl estimate from [real-phase-exclusion.md](real-phase-exclusion.md), equation (11), is valid for any \(0<r<1\). With \(r=r_N\), \(D(1/4)=32/3\), and

\[
M_N=\left\lceil\frac{\log(1/\delta_N)}{\log4}\right\rceil,
\]

its mode correction has the bound

\[
\begin{aligned}
\sum_{m\ge1}
\frac{\min\{1-r_N^m,(64/3)4^{-m}\}}m
&\le\delta_NM_N
+\frac{64\delta_N}{9(M_N+1)}.
\end{aligned}
\tag{7}
\]

Indeed, \(1-e^{-m\delta_N}\le m\delta_N\) below \(M_N\), while \(4^{-M_N}\le\delta_N\) controls the remaining geometric sum. Define

\[
\begin{aligned}
\eta_N={}&\delta_NM_N
+\frac{64\delta_N}{9(M_N+1)}+\frac{\delta_N}{2}\\
&+\frac{N+1}{n}\log\frac1{1-e^{-\delta_N}}
+\frac{64}{3n}\log\frac43.
\end{aligned}
\tag{8}
\]

Then \(\eta_N\to0\), and the complete original index satisfies

\[
\boxed{\sup_{\text{four phases}}|I_N|
\le\exp[n(C_0+\eta_N)].}
\tag{9}
\]

The term \(\delta_N/2\) bounds the smoothed Vandermonde prefactor; the last line of (8) retains its scalar normalization and the full SU singlet subtraction. The favorable Weyl term \(-\log N!\) was simply dropped. In particular, no estimate for the unintegrated gauge norm is asserted in (9).

## Exact Gaussian tilt of the physical-grade tail

Put

\[
w=(2,2,2,3),\qquad |w|^2=21,\qquad
\beta=\log4,\qquad
\lambda_N=(\delta_N,\beta,\beta,\beta),
\]
\[
H=\alpha_{\star,2}+\alpha_{\star,3}+\alpha_{\star,4}
=\frac{1088}{3375},
\qquad
\Delta=3-w\cdot\alpha_\star
=1-2H=\frac{1199}{3375}>0.
\tag{10}
\]

The exact Cauchy estimate from (9) holds for every \(a\in\mathbb Z^4\):

\[
|c_N(a)|\le
\exp[n(C_0+\eta_N)+\lambda_N\cdot a].
\tag{11}
\]

For \(s\ge0\), the indicator of \(w\cdot a>3n\) is at most \(e^{2s(w\cdot a-3n)}\). Insert this factor in the squared norm and complete the square over the whole lattice. The uniform one-dimensional Gaussian lattice estimate gives

\[
\begin{aligned}
\|\mathbf1_{\{j>3n\}}c_N\|_{N,\kappa}
\le{}&\left(1+\sqrt{\frac{\pi n}{2\kappa}}\right)^2\\
&\times\exp n\left[
C_0+\eta_N+\lambda_N\cdot\alpha_\star
+\frac{|\lambda_N|^2}{4\kappa}
-s\Delta+\frac{s\,w\cdot\lambda_N}{2\kappa}
+\frac{21s^2}{4\kappa}\right].
\end{aligned}
\tag{12}
\]

Its minimum over \(s\ge0\) occurs at

\[
s_N=\frac{2\kappa\Delta-w\cdot\lambda_N}{21}>0
\qquad(\kappa\ge256),
\]

and proves the finite-rank bound

\[
\begin{aligned}
\frac1n\log\|\mathbf1_{\{j>3n\}}c_N\|_{N,\kappa}
\le{}&C_0+\eta_N+\lambda_N\cdot\alpha_\star
+\frac{|\lambda_N|^2}{4\kappa}\\
&-\frac\kappa{21}
\left(\Delta-\frac{w\cdot\lambda_N}{2\kappa}\right)^2
+\frac2n\log\left(1+\sqrt{\frac{\pi n}{2\kappa}}\right).
\end{aligned}
\tag{13}
\]

This estimate includes all four charge tails. It has not replaced the exact constrained Gaussian decay by half of that decay.

After \(N\to\infty\), the right side of (13) is bounded above by

\[
\begin{aligned}
F_\kappa
&=\frac23+H\beta+\frac{3\beta^2}{4\kappa}
-\frac\kappa{21}\left(\Delta-\frac{7\beta}{2\kappa}\right)^2\\
&=\frac23+\frac{1+H}{3}\beta
-\frac{\kappa\Delta^2}{21}+\frac{\beta^2}{6\kappa}.
\end{aligned}
\tag{14}
\]

The equality uses \(\Delta=1-2H\). This expression decreases with \(\kappa\). The elementary inequality \(\beta<7/5\) also gives \(\beta^2<2\). Therefore, uniformly for \(\kappa\ge256\),

\[
\begin{aligned}
F_\kappa
&<\frac23+\frac{31241}{50625}
-\frac{256}{21}\left(\frac{1199}{3375}\right)^2
+\frac1{768}\\
&=-\frac{15521771161}{61236000000}
=-\frac14-\frac{212771161}{61236000000}.
\end{aligned}
\tag{15}
\]

For example, \(\log2<7/10\) follows from the first four nonconstant terms of the exponential series at \(7/10\); no transcendental numerical approximation is needed here. The \(\delta_N\)-dependent difference between (13) and (14), apart from \(\eta_N\) and the lattice factor, is

\[
\delta_N\left(1+\frac{2\Delta}{21}\right)
+\frac{17\delta_N^2}{84\kappa}
-\frac{\delta_N\beta}{3\kappa},
\]

which tends to zero uniformly for \(\kappa\ge256\). This proves (3).

## Finite original singlet assembly

The original expansion is supported in the semigroup

\[
\Sigma=\mathbb N e_1+\mathbb N e_2+\mathbb N e_3
+\mathbb N e_4+\mathbb N(e_1+e_2+e_3-e_4).
\tag{16}
\]

Its generators are the monomials \(x,u,v,p,q\), of physical grades \(2,2,2,3,3\). Hence

\[
\mathcal A_N=\{a\in\Sigma:j(a)\le3n\}
\]

is finite. Let \(P_N\) be the coefficient projection onto this set and put \(c_N^{\rm fin}=P_Nc_N\). Equation (3) shows that

\[
\frac1{2n}\log\bigl(1+\|c_N\|_{N,\kappa}^2\bigr)
-\frac1{2n}\log\bigl(1+\|c_N^{\rm fin}\|_{N,\kappa}^2\bigr)
\longrightarrow0
\tag{17}
\]

for every fixed \(\kappa\ge256\), and in fact uniformly over this strength range. Both the upper and lower all-rank pressure limits agree. Every sufficiently small local charge window about (1) likewise lies below grade \(3n\), so the two local coefficient rates agree directly.

The exact character formula of [character-singlet-lower.md](character-singlet-lower.md) now gives a concrete finite expression. Write

\[
E(X)=\exp\left[-\sum_{m\ge1}\frac{f_m}{m}\right],
\quad f_\nu=\prod_m f_m^{\nu_m},
\quad z_\nu=\prod_m m^{\nu_m}\nu_m!,
\quad D_N=\left\lfloor\frac{3n}{2}\right\rfloor.
\]

Then

\[
\boxed{
\sum_{a\in\mathcal A_N}c_N(a)X^a
=P_N\left[
E(X)\sum_{d=0}^{D_N}\sum_{\nu\vdash d}
\frac1{z_\nu}
\sum_{\substack{\lambda\vdash d\\\ell(\lambda)\le N}}
\chi^\lambda(\nu)^2 f_\nu(X)
\right].}
\tag{18}
\]

Here \(P_N\) acts on the complete physical series, including \(E\). Every monomial of \(f_m\) has physical grade at least \(2m\), so symmetric degrees above \(D_N\) cannot enter this prefix. There are at most

\[
\sum_{d\le D_N}p(d)^2
\le(D_N+1)\exp\left[2\pi\sqrt{2D_N/3}\right]
\le(D_N+1)e^{2\pi N}
\tag{19}
\]

diagram/cycle pairs. Their signed physical coefficient convolutions are retained in (18).

Alternatively, the same note's stable-gas subtraction replaces (18), at every positive pressure threshold, by the finite forbidden-diagram sum \(N<d\le D_N\), \(\ell(\lambda)>N\), with the full SU factor still inside \(P_N\). The stable-gas norm has zero added-one pressure. Neither the small number of character blocks nor their nonnegative gauge weights makes their physical signed assembly positive.

The exact descending Casimir projection from [singlet-compression.md](singlet-compression.md) is another representation of this same finite prefix: its fundamental-antifundamental tensor degree is at most \(D_N\), and its possible Casimirs lie below \(D_N(D_N+N-1)\). No new heat or Casimir identity is needed for this consequence.

## Intersection after completed charge extraction

Use the exact coefficient decomposition from [gaussian-phase-remainder.md](gaussian-phase-remainder.md),

\[
c_N=e_N+r_N^{\rm rem},
\tag{20}
\]

where \(r_N^{\rm rem}\) is the completed signed Gaussian annulus \(N/200<W_0<10N\), outside the flavor tube, unit-root arc, and shrinking antipodal arc on (4). The symbols \(r_N^{\rm rem}\) and \(r_N=e^{-\delta_N}\) are unrelated. Define the finite retained array and its exact error by

\[
\boxed{
d_N=P_Nr_N^{\rm rem},
\qquad
\widetilde e_N=P_Ne_N+(1-P_N)c_N,
\qquad
c_N=d_N+\widetilde e_N.}
\tag{21}
\]

The prefix projection is contractive in (2). Moreover, its two error terms have disjoint charge support. The saved complete error estimate and (3) therefore give

\[
\limsup_N\frac1n\log\|\widetilde e_N\|_{N,\kappa}
\le E_{\star,\kappa}
:=\frac{1088}{3375}\log4+\frac{12}{625}
+\frac{3\log^2 4}{4\kappa},
\tag{22}
\]
\[
S_\star-E_{\star,\kappa}
>\frac{621}{320000},\qquad\kappa\ge256.
\tag{23}
\]

Thus this finite retained coefficient array has the same threshold identities as the common remainder, for both fixed-strength Gaussian pressures. If \(G_\pm(v;\kappa)\) denotes the respective rank limits of \((2n)^{-1}\log(1+\|v_N\|_{N,\kappa}^2)\), then

\[
\max\{E_{\star,\kappa},G_\pm(c;\kappa)\}
=\max\{E_{\star,\kappa},G_\pm(d;\kappa)\}.
\tag{24}
\]

For the original local-window rates, the error cap is

\[
E_\star=\frac{1088}{3375}\log4+\frac{12}{625},
\qquad S_\star-E_\star>\frac{39}{5000},
\]

and the corresponding two threshold identities hold as well. Hence the equality test at (1) is unchanged by (21). Rank limits precede \(\kappa\to\infty\) or window shrinking. No finite-strength Gaussian pressure is identified with \(S_\star\) itself.

The order in (21) is essential: first complete the original phase and Gaussian integrals, then apply the physical coefficient projection. A sharp phase indicator can mix arbitrarily distant source grades. Consequently (18)'s Schur-degree cutoff cannot be inserted inside the masked annulus merely because its final coefficient index has \(j\le3n\). The finite original assembly (18) and the projected annulus (21) are related by the controlled coefficient error; an unproved termwise identification is not used.

## Scope of the heat target

The tail bound (3) uses a completed Haar integral. It is not a tail estimate for the unprojected gauge-diagonal replica norm or for its finite-time heat filtering. Such a claim would require their own complete-source bounds. The exact heat compression and leakage results in [singlet-compression.md](singlet-compression.md) remain available with their stated hypotheses, but the surviving heat pressure still contains the unknown singlet amplitude.

The new quantitative gain is the fixed, small physical cutoff \(j\le3N^2\), with an explicitly negative complete Gaussian error, together with its exact compatibility with the existing phase/Gaussian remainder after charge extraction. The remaining norm in either representation is not evaluated here, and the universal entropy equality remains unresolved.
