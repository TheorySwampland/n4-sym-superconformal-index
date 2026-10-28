# Finite-density exterior complement

Date: 2026-10-28. Status: new exact exterior identity and two obstructions to a modulus completion; no new original-index entropy density. The derivations await independent review. The unit entry and repository instruction were read in full. Every old-unit source below was read at commit `fa83ee2114784bf15feb4deebdc192b9a7d71d37`; no current old-unit file was used as an unpinned input.

The actual full-contour extension to \(s=2\) remains open. The existing diffuse obstruction is not merely a poor constant in a Cardy expansion. It survives the scalar reflection in the exterior singleton term, including the full SU factor and both contour scales used by the scalar-window argument. At a sufficiently large outward radius, a different phase gives a positive reflected-source integral with a coefficient-weighted rate strictly above the desired benchmark. These results delimit the possible contour replacement; neither is an index counterexample.

## Dependency and large-density condition

The pinned [scalar-dressed region](../../n4-sym-index-dressed-entropy/work/scalar-dressed-region.md) needs the following genuinely distinct inputs.

* The whole-torus physical upper pressure and its continuation to small negative first decay, from `scalar-onset.md` and `scalar-exterior-pressure.md`.
* A nonzero central amplitude smaller in error than the finite-dimensional Gaussian phase margin, from `source-amplitude.md` and `scalar-endpoint-amplitude.md`.
* Uniform root-disk bounds for every scalar root order, from `scalar-window-filter.md`. These bounds use the whole-torus onset upper estimate, including its quantitative rank threshold.
* A complete exterior deficit tail with loss \(\exp(-\gamma ND)\), and a fixed-annulus estimate for each bounded deficit, from `scalar-exterior-pressure.md`.

The large-density requirements are explicit in their logical form but their constants are not evaluated. In `scalar-onset.md` (11), diffuse coercivity \(c\kappa D^2N^2/\beta^2\) must absorb an \(CN^2/\beta\) error. Its phase-exterior estimate (14) comes from a strict limiting Cardy classification and an unevaluated small-temperature threshold. Its sparse estimate (27) also requires the \(CNh/\beta\) and source errors to be absorbed by the original external-distance action. In `scalar-exterior-pressure.md`, precisely the same hierarchy pays for string deficits and the diffuse and chemical-phase complements after global continuation. The root filter does not remove any of these requirements.

The pinned `finite-beta-source.md` adds a separate exact local obstruction. The completed pure moment tail and the first scalar-wall restriction require

\[
D>\frac{2s}{(s+1)(3s-1)},\qquad
D<\frac{s-1}{2(3s-1)}.
\]

Their simultaneous feasibility starts only at \(s>2+\sqrt5\). At \(s=5\), the permitted interval is only \(5/42<D<1/7\); its existence does not establish any of the global inequalities above. The pinned notes leave the FI, compact-source, sparse-cover, diffuse, and exterior constants unquantified. Substituting \(s=5\) or \(6\) therefore produces no licensed new equality density.

The present unit's [finite-density barrier](../work/finite-density-anchor.md) gives a stronger obstruction at \(s=2\): on the actual diffuse set and the original regulator, its complete absolute integral has rate \(E_2>P_2+209/1000\). This input is used at its recorded evidence status; its certificate is not rerun here.

## Exact scalar reflection

Write \(t=x_1\), \(u=x_2\), \(v=x_3\), and \(q=tuv/p\), and retain the complete physical modes

\[
f_m(t)=t^m+g_m(t),\qquad
g_m(t)=(1-t^m)h_m(t).
\tag{1}
\]

Let \(\mathcal T_{N,0}(t,u,v,p)\) denote the deficit-zero singleton term of the pinned global string continuation. Its normalization includes \(t^{-N(N-1)/2}\), the ordinary Weyl measure, and the full abelian inverse before any transverse extraction. For \(|t|>1\) in its convergent source annulus,

\[
\boxed{
\mathcal T_{N,0}
=(-t)^{-(N^2-1)}
\int_{SU(N)}dU\,
\exp\!\left[
\sum_{m\ge1}\frac{\widetilde f_m(t)}m
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)
\right],
\quad
\widetilde f_m(t)=t^{-m}+g_m(t).
}
\tag{2}
\]

This is an identity for the actual signed term, not a saddle approximation. To prove it, the Cauchy determinant identity gives the scalar pair product

\[
t^{-N(N-1)/2}
\det\left[\frac1{1-tu_i/u_j}\right]
=\frac{\prod_{i<j}(1-u_i/u_j)(1-u_j/u_i)}
{\prod_{i,j}(1-tu_i/u_j)}.
\]

Inverting every denominator and using \(\prod_{i,j}u_i/u_j=1\) yields

\[
\prod_{i,j}(1-tu_i/u_j)^{-1}
=(-t)^{-N^2}
\prod_{i,j}(1-t^{-1}u_i/u_j)^{-1}.
\]

The abelian inverse is \((1-t)e^{-G(t)}\), where \(G=\sum_mg_m/m\). The constant part of the reflected scalar source supplies \((1-t^{-1})^{-1}\), and

\[
(-t)^{-N^2}\frac{1-t}{1-t^{-1}}
=(-t)^{-(N^2-1)}.
\]

This proves (2), including the SU subtraction. Center invariance permits the same formula in normalized U(N) Weyl coordinates. It also holds with any rotation-invariant gauge event inserted on both sides.

For the symmetric transverse radii \(|u|=|v|=|p|=r=e^{-\beta}\), this particular all-mode Fourier representation requires

\[
|t|^2r<1,\qquad 0<\log|t|<\beta/2.
\tag{3}
\]

Indeed \(g_m\) contains products of modulus \((|t|^2r)^m\). The weaker condition \(|q|<1\) alone does not ensure convergence of (1) on the singleton gauge torus. Further continuation can require extra contact terms; (2) does not discard them or claim a larger Fourier domain.

## The diffuse barrier survives the shrinking exterior circle

At the benchmark put

\[
\beta=\frac\pi{\sqrt{15}},\quad
P_2=\frac{\pi\sqrt{15}}{10},\quad
S_2=\frac{\pi\sqrt{15}}2,
\]
\[
\zeta=e^{-2\pi i/5},\quad
u=v=e^{-\beta-3\pi i/5},\quad
p=e^{-\beta+\pi i/5},\quad
t=\zeta e^\tau,\quad q=pe^\tau.
\tag{4}
\]

Define the complete positive diffuse norm of (2) by taking the modulus of its gauge integrand, including \(|t|^{-(N^2-1)}\), on the same rotation-invariant event \(\mathcal D_N\) used in the finite-density barrier. That event is contained in the exact old diffuse complement. Use the density

\[
h_*(\theta)=\frac25(1+\cos\theta)^3,
\quad
(\mu_1,\mu_2,\mu_3)=(3/4,3/10,1/20),
\]

with the positive mixture \((1-\eta)h_*+\eta\) before sending \(\eta\downarrow0\). The same conditioned Jensen argument gives the exterior rate lower bound

\[
V(\tau)=-\tau+
\frac9{16}\operatorname{Re}(\widetilde f_1-1)
+\frac9{200}\operatorname{Re}(\widetilde f_2-1)
+\frac1{1200}\operatorname{Re}(\widetilde f_3-1).
\tag{5}
\]

Every source mode is retained in this statement. The higher off-diagonal expectations vanish because the chosen density has finite Fourier support; the diagonal source sum, the SU subtraction, and the conditioning error are estimated with the complete series.

For \(\tau_N=c/N\), any fixed permitted \(c>0\), one has

\[
\sum_m\frac{|\widetilde f_m|}m=O_c(\log N),
\]

while the regular-source sum remains uniformly convergent. Thus the conditioning error is \(o(N^2)\), exactly as in the interior proof. Since \(\operatorname{Re}\zeta^{-m}=\operatorname{Re}\zeta^m\),

\[
\lim_{N\to\infty}V(c/N)=E_2,
\qquad
\boxed{
\liminf_NN^{-2}\log\operatorname{TV}^{\rm diff}(\mathcal T_{N,0})
\ge E_2>P_2+\frac{209}{1000}.
}
\tag{6}
\]

The factor in front of (2) costs only \(cN+o(N)\) at this radius. Thus reflection to the first exterior contour does not remove the benchmark's exponentially large diffuse absolute contribution.

There is also an explicit fixed-radius version. For \(0\le\tau\le1/20\), the exact derivative

\[
\partial_\tau f_m
=m\frac{(1-u^m)^2}{1-p^m}
\frac{t^m-q^m}{(1-q^m)^2}
\tag{7}
\]

and \(\partial_\tau\widetilde f_m=\partial_\tau f_m-mt^m-mt^{-m}\) imply \(|V'(\tau)|<36\). One elementary common bound for \(m\le3\) uses \(|u|,|p|<1/2\), \(|t|^m<6/5\), \(|q|^m<3/5\), and gives \(|\partial_\tau\widetilde f_m|<53m\). Since

\[
\frac9{16}+\frac{18}{200}+\frac3{1200}=\frac{131}{200},
\]

the derivative bound follows after including the derivative of \(-\tau\).

Consequently, for \(0<\tau\le1/10000\), the scalar binomial filter in a benchmark window with \(K_N+M_N\le(5+\epsilon)N^2\), \(\epsilon<1/2\), cannot repair this absolute-integrand estimate. Near the selected scalar phase, its modulus is bounded below by

\[
\exp[-6\tau N^2]
\left|\cos(\vartheta/2)\right|^{M_N},
\]

where \(\vartheta\) is displacement from \(\arg\zeta\). Choose a fixed sufficiently small four-phase cube so the source energy loses less than \(1/200\) and the filter loses less than \(1/200\). The transverse extraction costs \(6\beta N^2+o(N^2)\). Its positive full gauge-and-phase estimator has rate strictly greater than

\[
S_2+\frac{209}{1000}-\frac{42}{10000}-\frac1{100}
>S_2+\frac{19}{100}.
\tag{8}
\]

Equation (8) rules out completing the polynomial filter by taking the modulus of the singleton diffuse gauge integral on either of these nearby outer contours. It is not a lower bound on the signed singleton integral, the polynomial quotient, or a physical coefficient. The old exterior estimates take the signed gauge integrals first; (6)–(8) specify the cancellation that a new proof of those estimates would have to retain.

## A positive phase near the outer Fourier boundary

A larger outward move is genuinely different from the small-\(\tau\) Taylor argument. It also encounters another exact phase. Keep \(r=e^{-\beta}\), but now set

\[
t=R=e^\tau>1,\qquad u=v=-r,\qquad p=r,\qquad q=Rr.
\tag{9}
\]

All reflected modes in (2) are real, so its gauge integrand is strictly positive. There is no signed gauge cancellation at (9). Put \(z=R^m\), \(a=r^m\), and \(e_m=\widetilde f_m-1\). Direct algebra gives

\[
e_m^{\rm even}
=\frac{(z-1)(z^2a-1)}{z(1-za)},
\]
\[
e_m^{\rm odd}
=e_m^{\rm even}
+\frac{4(z-1)a}{(1-a)(1-za)}.
\tag{10}
\]

As \(\tau\uparrow\beta/2\), their finite-mode limits are

\[
\boxed{
e_m\longrightarrow
\begin{cases}
0,&m\text{ even},\\
2/\sinh(m\beta/2),&m\text{ odd}.
\end{cases}}
\tag{11}
\]

Take the normalized positive trigonometric density proportional to \((1+\cos\theta)^8\). Its Fourier coefficients are

\[
\mu_m=\binom{16}{8-m}/\binom{16}{8},\qquad 0\le m\le8,
\quad \mu_1=8/9.
\]

Jensen's inequality on the complete positive integral in (2) gives, for every fixed \(0<\tau<\beta/2\),

\[
\liminf_NN^{-2}\log|\mathcal T_{N,0}|
\ge-\tau+\sum_{m=1}^8\frac{e_m(\tau)}m\mu_m^2.
\tag{12}
\]

The same bound holds on an actual diffuse event if desired: this density has maximum \(4^8/\binom{16}{8}<51/10\). Every arc of length \(1/12\) lies in one of 132 grid arcs of length \(1/11\), each of mass less than \(51/110<1/2\). A fixed Chernoff bound again makes the excluded probability exponentially small. Positivity makes this a signed singleton lower bound on that real phase, unlike (6).

The edge lower bound is quantitatively above the benchmark after scalar coefficient weighting. Elementary inequalities give

\[
\frac45<\beta<\frac{13}{16},\qquad
e^{-\beta/2}>\frac{33}{50}.
\]

For the last inequality, the factorial estimate \(n!\ge2\,3^{n-2}\) for \(n\ge2\) gives

\[
e^{13/32}\le1+\frac{13}{32}
+\frac{(13/32)^2}{2(1-13/96)}
=\frac{7977}{5312}<\frac{50}{33}.
\]

Therefore the first odd mode alone has limiting contribution

\[
\frac{64}{81}\frac{4e^{-\beta/2}}{1-e^{-\beta}}
>\frac{422400}{114291}
>\frac{117}{32}+\frac3{100}
>\frac92\beta+\frac3{100}.
\tag{13}
\]

Since \(S_2=15\beta/2\), the coefficient-weighted rate from (12), including the scalar prefactor \(-\tau\), scalar extraction \(-5\tau\), and transverse extraction \(6\beta\), satisfies at the edge

\[
6\beta-6(\beta/2)
+\sum_{m=1}^8\frac{e_m(\beta/2)}m\mu_m^2
>S_2+\frac3{100}.
\tag{14}
\]

This does not rely on taking the actual source to the boundary. For example take the fixed legal radius

\[
\tau_*:=\frac\beta2-10^{-8}.
\tag{15}
\]

For \(m\le8\) and \(\tau\le\beta/2\), one has \(R^m<43\), \((Rr)^m<7/10\), \(r^m<1/2\), and hence \(|\partial_\tau e_m|<3300m\) from (7) and reflection. The total derivative of the finite sum in (12) is less than 26400. Moving from the limit to (15) thus costs less than \(0.000264\); the scalar cost improves when moving inward.

For a binomial filter supported in a sufficiently small benchmark window, \(M_N\le2\epsilon N^2\). At the scalar phase (9),

\[
\left|\frac{1+\zeta/R}{2}\right|
\ge R^{-1}\cos(\pi/5)>\frac1{2R},
\]

so its cost beyond \(-5\tau_*N^2\) is at most \(2\epsilon N^2+o(N^2)\). Taking \(\epsilon\le1/1000\), equations (12)–(15) imply that the complete signed singleton term times the Cauchy/filter weight has all-phase supremum lower rate

\[
\boxed{\text{rate}>S_2+\frac1{50}.}
\tag{16}
\]

All ranks are retained. Equation (16) rules out a sufficiently sharp all-phase singleton bound at this explicit large outward radius. It does not lower-bound the complete scalar polynomial or index: the other deficit terms and the final four-phase integration can cancel it. A hypothetical intermediate radius is not excluded by these two endpoint obstructions.

## Remaining requirement

No new density of the original signed index has been evaluated. At \(s=2\), the complete proof still needs either a signed cancellation estimate for the actual diffuse and exterior currents, or a globally assigned deformed contour with all crossing/contact terms. In the present continuation, the singleton itself has different cancellation demands at different exterior phases. Discarding it, keeping one scalar root only, or estimating the uncompleted polynomial as a low-degree function of charge would not resolve the missing step.

For \(s=5\) or \(6\), the local pure-tail geometry is no longer impossible, but no exact all-phase or diffuse estimate has been supplied at those parameters. Neither a root-packet amplitude nor the necessary interval for its central width extends the original-index equality by itself. The useful next analytic target is an actual finite-\(s\) signed global estimate, not another substitution into the inherited asymptotic hierarchy.

## Literature scope

A primary-source check located no shortcut supplying the needed complete finite-density dominance. [Benini et al., arXiv:2005.12308](https://arxiv.org/abs/2005.12308) evaluate a universal Bethe contribution and describe its dominance as conjectural. [González Lezcano et al., arXiv:2101.12233](https://arxiv.org/abs/2101.12233) explicitly find that standard Bethe solutions do not reconstruct the full index for \(N\ge3\), with continuous nonstandard families already relevant at finite rank. These sources do not control the completed four-charge coefficient window and are not used as proof inputs above.
