# Equal-angular global Cardy asymptotic

Date: 2026-10-17. This note combines the inserted clipped-core estimate, the actual completion-boundary estimates, and the exact mean-conditioned cover. It proves an equal-angular full-index asymptotic at sufficiently small fixed temperature, with the large-rank limit taken afterwards. The proof retains every original integration region and all center copies. It does not prove the four-charge coefficient-window proposition. The new result and its component derivations have not undergone a separate independent review.

## Statement

Use the equal-phase specialization and branch convention of [cardy-lower.md](cardy-lower.md), with

\[
\tau=\frac{\beta}{2\pi}\left(-\frac1{\sqrt3}+i\right),
\qquad p=q=e^{2\pi i\tau},
\qquad x_1=x_2=x_3=e^{2\pi i(1+2\tau)/3}.
\tag{1}
\]

Let \(I_{N,\mathrm{an}}^{(1)}\) denote the analytic central sector with its exact original-index scalar normalization, for one center-related chart. There is a \(\beta_0>0\) such that, for each fixed \(0<\beta<\beta_0\),

\[
\boxed{
I_{SU(N)}=N I_{N,\mathrm{an}}^{(1)}
\left[1+O_\beta(e^{-c_\beta N})\right].
}
\tag{2}
\]

In particular the full index is nonzero for all sufficiently large \(N\), and

\[
\boxed{
\log|I_{SU(N)}|
=(N^2-1)\left[
\frac{\pi^3}{6\sqrt3\beta^2}
-\frac{\pi^2}{3\beta}+\frac{4\beta}{27}
\right]+\log N+O_\beta(1).
}
\tag{3}
\]

The equality in (2) is an asymptotic for the complete signed integral. The factor \(N\) counts the exact center copies. The order of quantifiers is fixed small \(\beta\), followed by all sufficiently large integer ranks; no limit taking \(\beta\) to zero with \(N\) is used.

## Fixed chart and analytic margin

Fix a sufficiently small geometric width \(D>0\). The exact cover in [clump-decomposition.md](clump-decomposition.md) splits the original contour into a diffuse region and a finite signed collection of majority-arc terms. A sparse term with \(h\ge1\) external coordinates has \(n=N-h\) remaining coordinates. Once the external coordinates and SU trace branch are fixed, their mean \(c\) and exact common interval \(J-c\) satisfy

\[
[-D/2,D/2]\subset J-c\subset[-2D,2D],
\qquad
D/2\le d_e:=|t_e-c|\le5/9.
\tag{4}
\]

Every occupancy and mean predicate depends only on those fixed external parameters. Thus the conditional core is a complete cube section, rather than an unspecified subset of one. The exact coarea and Weyl conversion is the one in clump-decomposition.md and [far-wall-compact.md](far-wall-compact.md).

Classify the original external coordinates once by

\[
r_e=d_e-1/3,
\qquad W=\{e:|r_e|\le4D\},\qquad w=|W|,
\qquad F=\{e:r_e>4D\},\qquad v=|F|.
\tag{5}
\]

The light flavor count is \(f=3w\). All remaining factors are heavy on the enlarged physical bracket strip of width \(3D\). For \(D\le1/96\), their branch margins are at least a positive constant times \(D\); the exact heavy remainder therefore has weighted norm

\[
\epsilon_{\beta,D}\le C\beta^{-P}e^{-cD/\beta}.
\tag{6}
\]

The geometric ratios are fixed as \(D\) decreases. After rescaling, the spare analytic widths are bounded below by an absolute constant for sufficiently small \(\beta/D\). Consequently the constants below are uniform over sufficiently small \(D\); any polynomial temperature loss is included in \(\epsilon_{\rm eff}\) of the same form as (6).

Put

\[
M=N-3v,\qquad K=M-f/2,\qquad H_0=M-n=h-3v.
\tag{7}
\]

The sign of \(H_0\) is unrestricted. The physical masses are

\[
\mu_e=-a_e+i(2/3+a_e/\sqrt3),\qquad
|a_e|\le a_*:=\frac{3\pi(4D)}{2\beta}.
\tag{8}
\]

Use auxiliary clips with physical halfwidth in \([D/8,D/4]\). Their real endpoints obey

\[
A\in[A_0,2A_0],\qquad A_0=\frac{3\pi D}{16\beta},
\qquad a_*\le32A_0.
\tag{9}
\]

The actual compact segment remains the asymmetric interval in (4). Its smaller real endpoint is at least \(4A_0\), and its larger endpoint is at most \(16A_0\). The light masses need not lie inside an auxiliary clip.

## Completed sparse term

Keep the same trace-equivalent untraced density throughout, and impose the trace by the outer FI integral \(L=e^{i\pi/6}\ell\). After releasing \(j\) core coordinates, the remaining rank and complementary rank are

\[
m=n-j,\qquad H=M-m=H_0+j.
\tag{10}
\]

The original \(M,K\), physical light flavors, and center remain fixed. Released coordinates create neither a new light flavor nor a second scalar extraction. If the remaining rank exceeds the selected Bethe-root count, the full inserted completion vanishes by [wall-chamber.md](wall-chamber.md), including its operator-translation extension. This includes every case \(H<0\).

For all other sparse terms choose a source-count parameter \(s\asymp h+j+1\) large enough that \(s\ge1+f+H\). Stop the recursion before \(j\) exceeds a sufficiently small fraction \(\kappa_1N\). Taking \(h\le\kappa_0N\), with \(\kappa_0,\kappa_1\) sufficiently small, ensures every completed minor is in the range of the theorem in wall-chamber.md.

That theorem gives a pointwise FI bound for the full periodic and semilinear source. Its quadratic mass allowance is

\[
CNf(1+a_*^2),
\tag{11}
\]

independently of \(j\). The other costs are \(CN(h+j+1)\), the small source cost \(CN(h+j+1)\epsilon_{\rm eff}\), and the norms of the explicit periodic cross vectors. The latter are at most

\[
\exp\left[CN(h+j+1)/\beta\right].
\tag{12}
\]

This follows directly from \(|2\sinh\pi z|\le2e^{\pi|\operatorname{Re}z|}\): original physical external coordinates have size \(O(\beta^{-1})\), and released real parts have size \(O(D/\beta)\). The selected root contours stay in the spare source strip. There is no dependence on an unbounded imaginary tail height in these vector factors.

The external semilinear terms are linear in the already released tail lengths. Their periodic source norm contributes at most

\[
C(h+j+1)\epsilon\sum_{\rm tail}v_i
\tag{13}
\]

to the exponent. This is absorbed by the tail damping below. The source's remaining moment-linear part is exactly in the nuclear weighted class used for bounded operator translation. In particular the periodic mode \(p_0=m\) is kept in the one-body coefficient, rather than treated as a small fluctuating moment.

The good-cut construction supplies a strict holonomy margin and a bounded sum of logarithmic distances to flavor poles. The finite-height gamma estimate and exact integer shifts in [clipped-boundary.md](clipped-boundary.md) therefore apply even when a tail approaches a flavor-pole real part. A released coordinate contributes the damping \(-cNg(X)\), where

\[
g(X)=r^2\ge A_0^2\quad\text{on a physical bridge},
\qquad
g(X)=A^2+A_0v\quad\text{on a vertical tail}.
\tag{14}
\]

The positive gamma allowance for all released coordinates is at most \(Cj f(1+a_*^2)\), and is included in (11), since \(j\le N\). Combining the completed-minor bound with these exterior factors, and completing the linear FI terms against its negative Gaussian, gives a common pointwise majorant of the form

\[
\begin{aligned}
\exp\Bigl\{&CNf(1+a_*^2)
+CN(h+j+1)/\beta
+CN(h+j+1)\epsilon_{\rm eff}\\
&-cN\sum_{i=1}^jg(X_i)-c\ell^2\Bigr\}.
\end{aligned}
\tag{15}
\]

The same majorant holds for every admissible current clip. It is applied before integrating any FI-dependent exterior chain.

## Actual compact estimate

Let \(\mathcal S\) be the fixed actual segment. At current external parameters \(p\), let \(\Gamma_A\) be a selected completion, and put \(E_A=\Gamma_A-\mathcal S\). The exact normalized recursion is

\[
T_m(p)=A_m^{A(p)}(p)
-\sum_{r=1}^m\frac1{r!}
\int_{E_{A(p)}^r}T_{m-r}(p,X)\,d^rX.
\tag{16}
\]

Here \(T_m\) still integrates over \(\mathcal S^m\). A new good clip may be selected only after the current released coordinates are fixed. Strict measurable good-cut conditions allow a measurable selector. No contour selector is differentiated. This is the adaptive identity proved in [clipped-global.md](clipped-global.md).

At total release count \(j\), the absolute history coefficient is bounded by

\[
\sum_{r_1+\cdots+r_k=j}\frac1{r_1!\cdots r_k!}
=[z^j](2-e^z)^{-1}\le C^j.
\tag{17}
\]

Each exterior integration kernel, uniformly in the preceding coordinates and FI parameter, has the bound

\[
\int_{|E_A|}e^{-cNg(X)}|dX|
\le\frac C{NA_0}e^{-c'NA_0^2}.
\tag{18}
\]

Equations (15), (17), and (18) give an absolutely summable sparse history expansion when \(\beta\ll D^2\). Its bound is

\[
\exp\left[CNf(1+a_*^2)
+CN(h+1)/\beta+CN(h+1)\epsilon_{\rm eff}\right].
\tag{19}
\]

The stopped histories retain the same original full density on mixed bridge, tail, and compact chains. The direct estimate in clipped-boundary.md gives, for \(j\ge\kappa_1N\),

\[
\exp\left[CNf(1+a_*^2)+CN^2+CNh/\beta
-cNjA_0^2\right].
\tag{20}
\]

Choose \(\beta\) small after \(D,\kappa_0,\kappa_1\). The last term absorbs \(CN^2+CNh/\beta\) and the number of stopping values. The mass allowance is retained; it is not charged once per recursion step.

For the actual compact high-FI part, every endpoint curtain is retained. The same boundary theorem gives

\[
\exp\left[CNf(1+a_*^2)+CN^2+CNh/\beta\right]
\left(e^{-cN^2A_0}+e^{-cN^2A_0^2}\right).
\tag{21}
\]

The choice \(\kappa_0\ll D^2\), followed by sufficiently small \(\beta\), absorbs the two mass-independent positive terms. Again \(CNf(1+a_*^2)\) is retained. No uniform absorption of that quadratic mass cost into the linear high-FI decay is assumed.

Let \(\mathcal J_{\rm cmp}\) be the raw compact hyperbolic core, including the exact physical vector and modular source, with the original light-extraction scalar separated. The trace normalization is the one in clipped-global.md. Equations (19)–(21) prove

\[
\boxed{
\log\frac{|\mathcal J_{\rm cmp}|}{\sqrt n}
\le C\frac{Nw(4D)^2}{\beta^2}
+C\frac{N(h+1)}\beta
+CN(h+1)\epsilon_{\rm eff}.
}
\tag{22}
\]

All ranks, both signs of \(H_0\), arbitrary physical light displacements in (8), and every compact-completion term are included. The proof has established the analytic hypothesis of clipped-global.md, rather than identifying a compact contour with a completion.

## Weighted external action

Restore the physical light-extraction scalar exactly once. Put

\[
Q=\sum_{e=1}^h d_e^2,
\qquad c_H=\frac{3\sqrt3\pi^3}{5}.
\]

The exact action comparison in [mixed-action.md](mixed-action.md) and clipped-global.md gives

\[
\operatorname{Re}(E_{\rm mix,pol}+E_{\rm light})
\le-\frac{c_HNQ}{\beta^2}
+C\frac{Nw(4D)^2}{\beta^2}
+C\frac{NwD}{\beta}.
\tag{23}
\]

Every light wall label has \(d_e\ge1/3-4D\), whereas every other external label has \(d_e\ge D/2\). For \(4D\le1/12\),

\[
Q\ge(h-w)(D/2)^2+w/16.
\tag{24}
\]

The exact external–external pair factor costs only \(C h^2/\beta^2+C h^2/\beta\). Combining it with (22), (23), and the exact physical measure gives

\[
\begin{aligned}
\log|\rho_h|\le{}&\log\frac{|\tau|^{-h}}{h!}
-\frac{c_HNQ}{\beta^2}
+A\frac{Nw(4D)^2}{\beta^2}
+B\frac{h^2}{\beta^2}\\
&+C\frac{Nh}{\beta}+C'Nh\epsilon_{\rm eff},
\qquad h\ge1.
\end{aligned}
\tag{25}
\]

Choose \(D\) so small that \(A(4D)^2\le c_H/64\). Next choose \(\kappa_0\) so small that \(B\kappa_0\le c_H(D/2)^2/8\), within all preceding sparse-rank conditions. Finally choose \(\beta\) small enough for the analytic, endpoint, dense, high-FI, and source conditions, and so that \(C\beta+C'\beta^2\epsilon_{\rm eff}\le c_H(D/2)^2/8\). This hierarchy is consistent. Equations (24)–(25) yield

\[
\boxed{
|\rho_h|\le\frac{|\tau|^{-h}}{h!}
\exp\left[-\frac{c_H}{32}\frac N{\beta^2}
\left((h-w)(D/2)^2+w\right)\right].
}
\tag{26}
\]

The constants multiplying \(NwD^2\) were fixed before choosing \(D\). The bound covers all sparse external data. No empty wall-distance band or finite bound on \(w\) is used.

## Global summation

Use the exact mean-conditioned cover with its occupancy threshold small enough that every sparse intersection has \(h\le\kappa_0N\). Its exterior multiplicity is a fixed constant to the power \(h\), with the factorial and polynomial trace factors retained. Equation (26) consequently bounds the sum of all noncentral sparse terms by a polynomial factor times

\[
\sum_{h\ge1}\frac h{h!}
\left(\frac C\beta\right)^h
e^{-cNhD^2/\beta^2}
=x_Ne^{x_N},
\qquad
x_N=\frac C\beta e^{-cND^2/\beta^2}.
\tag{27}
\]

At fixed \(\beta\), this is \(O(e^{-c_\beta N})\) relative to the central normalization. The diffuse part of the original contour has the stronger macroscopic gap proved in [clump-gap.md](clump-gap.md). The cover's zero-external terms contain exactly \(N\) center copies, each with coefficient one and the same phase. Their asymmetric compact integrals equal the analytic central sector with relative error \(O(e^{-c_\beta N})\), by [clump-contour.md](clump-contour.md) and clump-decomposition.md. This proves (2).

The analytic central factor is nonzero and has a nonzero finite-rank-limit correction in cardy-lower.md. Its exact scalar modulus is the expression in square brackets in (3), multiplied by \(N^2-1\). This proves (3) and eventual nonvanishing.

The earlier signed collection \(R_{\rm blocked}\) in [clump-scale.md](clump-scale.md) is therefore controlled by the same estimate: its lack of an empty scale band no longer obstructs (26). That earlier reduction remains a valid intermediate identity, but is no longer the limiting canonical estimate on the specialization (1).

## Coefficient scope

The angle-uniform extension and exact optimized phase value are now proved in [cardy-optimized.md](cardy-optimized.md), using [optimized-boundary.md](optimized-boundary.md). An elementary nonlocal coefficient consequence is recorded in [canonical-coefficient.md](canonical-coefficient.md).

The result supplies a full-index canonical lower bound, not a local microcanonical lower bound. It uses the equal-angular slice and a specified fugacity phase. It does not establish a whole-torus maximum or a differentiable pressure bound under four independent radius tilts. Moreover a complex-neighborhood phase asymptotic, even if subsequently obtained, would not by itself close that gap, as [local-wkb-window.md](local-wkb-window.md) proves by explicit signed-integer countermodels.

One sufficient next input is a differentiable whole-torus upper bound meeting an actual phase value under independent radius tilts; eight Chernoff bounds would then localize the exact absolute coefficient norm. The present proof supplies neither that matching upper bound nor the genuinely dressed four-charge window asymptotic required by the original proposition.
