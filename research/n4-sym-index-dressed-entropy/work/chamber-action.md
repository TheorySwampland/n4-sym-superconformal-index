# Mixed-chamber external action

Date: 2026-10-17. This note gives a uniform scalar gap for a small exceptional set in any fixed heavy modular chamber. Near and far external particles may occur together and with either orientation. The estimate retains the trace-induced core center, the exact integer Chern–Simons level, and exact external–external elliptic pairs. It is an action estimate for a specified conditional core; by itself it does not replace a restricted compact core by a completed one.

## Physical cell

Use

\[
\tau=b(-1/\sqrt3+i),\qquad b=\beta/(2\pi),\qquad
\Delta=(1+2\tau)/3.
\]

Take \(h\) real external coordinates \(t_e\in[-1/2,1/2]\), \(n=N-h\) core coordinates, and the trace-free lift

\[
u_a=c+\xi_a,\qquad \sum_{a=1}^{n}\xi_a=0,
\qquad c=-\frac1n\sum_{e=1}^{h}t_e.
\tag{1}
\]

Write

\[
d_e=t_e-c,\qquad U=\sum_e d_e=-Nc,
\qquad r_e=(|d_e|-1/3)_+,
\qquad h_{\rm far}=\#\{e:|d_e|>1/3\}.
\tag{2}
\]

Fix \(0<\kappa\le1/10\) and assume \(h\le\kappa N\). Then

\[
|c|\le\frac{h}{2n},\qquad
|d_e|\le\frac1{2(1-\kappa)}\le\frac59.
\tag{3}
\]

More generally, one may assume \(|d_e|\le5/9\) directly and choose the common translation so that the complete lift has zero trace. The identities below depend only on the relative coordinates \(d_e\), so they remain valid. This version covers external representatives nearest the conditional mean followed by the small recentering in [clump-decomposition.md](clump-decomposition.md). It does not require each translated \(t_e\) to remain in the original representative interval.

For the heavy-chamber decomposition, impose a fixed distance \(\gamma>0\) from the light wall, \(\big||d_e|-1/3\big|\ge\gamma\). Choose a core width \(\delta<\min(\gamma/2,1/18)\). On the real core \(|\xi_a|\le\delta\), and on a bounded complex strip with the same physical bracket width, no core–external chiral branch changes. Core–core factors remain central. The constant \(\gamma\) is independent of rank; no claim about a limit \(\gamma\downarrow0\) is made here.

## Exact conditional polynomial

Remove the common all-clumped scalar, using the normalization of [clump-contour.md](clump-contour.md). Retain the core–core hyperbolic Vandermonde and every core–external hyperbolic vector factor separately. The central Gaussian polynomial is

\[
\frac{\pi i}{\tau^2}\sum_{i<j}(u_i-u_j)^2.
\]

For each far external–core pair, the exact branch correction from [wall-action.md, equation (6)](wall-action.md) is

\[
-\frac{3\pi i}{\tau^2}
\bigl(|d_e|-1/3-\sigma_e\xi_a\bigr)^2
-\frac{2\pi i}{\tau}
\bigl(|d_e|-1/3-\sigma_e\xi_a\bigr)
+\frac{\pi i}{6},
\qquad \sigma_e=\operatorname{sgn}(d_e).
\tag{4}
\]

This also applies to a negative far particle, since the full pair kernel is even in its difference. All linear terms in \(\xi_a\) cancel after summing the core, by (1). The trace identity gives

\[
\sum_{i<j}(u_i-u_j)^2
=N\sum_a\xi_a^2+N\sum_e d_e^2-U^2.
\tag{5}
\]

Consequently the conditional polynomial is exactly

\[
\begin{aligned}
E_{\rm pol}
={}&\frac{\pi iK}{\tau^2}\sum_a\xi_a^2
+\frac{\pi i}{\tau^2}\mathcal A_{N,h}
-\frac{2\pi in}{\tau}\sum_e r_e
+\frac{\pi in h_{\rm far}}6,\\
K={}&N-3h_{\rm far},\\
\mathcal A_{N,h}
={}&N\sum_e d_e^2-U^2-3n\sum_e r_e^2.
\end{aligned}
\tag{6}
\]

The remaining exact external–external factors are introduced below, rather than assigned an additional branch in (6). With \(\xi_a=-i\tau\lambda_a\), the conditional Gaussian is \(e^{-\pi iK\sum_a\lambda_a^2}\). In particular its level is positive and at least \((1-3\kappa)N\). The rank defect is

\[
K-n=h-3h_{\rm far}.
\tag{7}
\]

If (7) is negative, the completed periodic functional vanishes by the finite quadrature in [contour-tail.md](contour-tail.md). This algebraic fact alone does not dispose of a compact boundary or a nonperiodic insertion.

## Uniform positive scalar gap

For every \(0\le d\le5/9\),

\[
d^2-3(d-1/3)_+^2\ge\frac12d^2.
\tag{8}
\]

Below \(1/3\) this is immediate. Above \(1/3\), subtracting the right side gives the concave quadratic \(-5d^2/2+2d-1/3\). Its values at \(1/3\) and \(5/9\) are \(1/18\) and \(1/162\), respectively, so it is positive throughout that interval.

Since \(n\le N\) and \(U^2\le h\sum_e d_e^2\), equations (3), (6), and (8) imply

\[
\boxed{
\mathcal A_{N,h}
\ge\left(\frac12-\frac hN\right)N\sum_e d_e^2
\ge\frac25N\sum_e d_e^2.
}
\tag{9}
\]

This includes all orientations and all choices of near and far labels. It keeps the potentially unfavorable common displacement term \(-U^2\); no independent displacement cost has been substituted for it.

The scalar part of (6) has real part

\[
\operatorname{Re}E_{\rm scalar}
=-\frac{3\sqrt3\pi}{8b^2}\mathcal A_{N,h}
-\frac{3\pi n}{2b}\sum_e r_e.
\tag{10}
\]

The finite-\(\beta\) term is favorable. In particular, if every external particle is at distance at least \(d_0>0\) from the conditional core center, then

\[
\operatorname{Re}E_{\rm scalar}
\le-\frac{3\sqrt3\pi}{20}\frac{Nh d_0^2}{b^2}.
\tag{11}
\]

This is a fixed physical separation hypothesis. Being outside an arbitrary interval does not imply it if the conditional core mean is near that interval's endpoint.

## Exact external interaction

Let

\[
F_\tau(d)=
\frac{\Gamma_{\rm e}(\Delta+d)^3\Gamma_{\rm e}(\Delta-d)^3}
{\Gamma_{\rm e}(d)\Gamma_{\rm e}(-d)},
\qquad
K_\tau=\exp\left[-\frac{2\pi i\Delta^3}{\tau^2}
+\frac{5\pi i}{6}\right].
\]

The baseline Gaussian in (5) contains the external pairs. To replace their baselines by their exact values, multiply by

\[
\mathcal R_{\rm ext}
=\prod_{e<f}
\frac{F_\tau(t_e-t_f)}
{K_\tau e^{\pi i(t_e-t_f)^2/\tau^2}}.
\tag{12}
\]

The uniform real-pair estimate in [wall-multiple-action.md, equations (42)–(45)](wall-multiple-action.md) gives, for \(0<b\le b_0\),

\[
|\mathcal R_{\rm ext}|
\le\exp\left[C\frac{h^2}{b^2}+C\frac{h^2}{b}\right].
\tag{13}
\]

It includes external coincidences and opposite-wall differences. No division by a vanishing external hyperbolic vector has been made. Core–external hyperbolic vectors are still retained in the conditional test. On a bounded core strip their elementary exponential growth costs at most \(\exp[CNh/b]\).

Combining (11) and (13) shows why a sufficiently small exceptional fraction is sufficient. Choose \(\kappa\le c d_0^2\), with the absolute constant small enough to absorb the \(Ch^2/b^2\) term, and then choose \(b\) small compared with \(d_0^2\). Any completed-core estimate of size

\[
\exp\left[C\frac{N(h+1)}b
+CN(h+1)\varepsilon_{\beta,\gamma}\right],
\qquad
\varepsilon_{\beta,\gamma}\le C_\gamma\beta^{-P}e^{-c\gamma/\beta},
\tag{14}
\]

then leaves a combined bound \(\exp[-cNh d_0^2/\beta^2]\) for \(h\ge1\). Factors polynomial in rank for each fixed number of externals, and the usual \(|\tau|^{-h}/h!\) external measure, can be absorbed at sufficiently large rank. The required bound for the actual compact heavy cell is now proved in [far-wall-compact.md, equation (41)](far-wall-compact.md), with the normalized physical density in its equation (51). Its strict chamber and compact-width assumptions remain part of that application.

## Scope

The scalar gap (9)–(11) and external-pair estimate (13) are uniform before taking the large-rank limit. They show that mixed near and far labels do not create a new leading-action obstruction inside a pole-free heavy chamber. The leading cost is \(Nh/\beta^2\), while exact external–external interactions cost \(h^2/\beta^2\).

The exact mean-conditioned decomposition in [clump-decomposition.md](clump-decomposition.md) supplies full conditional cubes and the lower separation \(d_0\). The compact estimate in far-wall-compact.md applies to its cells when their whole enlarged core stays in a heavy chamber. Physical configurations whose compact core meets a light wall require the separate hyperbolic treatment. A uniform choice of local charts across all simultaneous wall distances remains a distinct analytic and geometric requirement. No complete-index or local-coefficient lower bound follows from this action estimate alone.
