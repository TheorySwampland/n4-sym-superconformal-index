# Complete genus-two end source estimate

Date: 2026-10-28. Sixteenth analytic batch, starting from 5427491. Status: a quantitative resolved-end source estimate and an inverse-free proper-trace inequality, with the complete-current conclusion still conditional on its target domain. The exploration entry, sixteenth coordination, and report completion requirement were read in full. No numerical scan or unchanged proof or certificate was rerun.

The ordinary wheel resolution is insufficient when a genus-two contact meets ramification. This note retains both simultaneous-contact profiles and every finite-target opening direction. In the endpoint-pair case, an explicit hierarchical arc approaches the physical target and requires a nested chart. Its scalar pole cancels the full input Jacobian, leaving a positive third power of the outer opening coordinate.

These complete charts give an \(L^2\) bound for the full resolved proper-source top form, without any inverse normal determinant. The bound has no negative opening-radius power and no extra \(d\log(1/|\rho|)\) loss. Combined with the new raw source-unit estimate, it bounds the entire end part of the source norm by \(|\mathcal Z_H|\exp[C N(Y+\log(NT+e))]\).

A complete proper-current bound additionally needs a proper target neighborhood with subquadratic total radius cost. That domain is not constructed here. Cutting an end off the physical elliptic curve does not produce a separately holomorphic trace, and the source-norm estimate is not mislabeled as the value of such an end trace.

## Target and source

Use the current selected physical flavour and the exact genus-two family from [the selected continuation](selected-theta-continuation.md). Put

\[
d=\operatorname{ord}\chi>2,\qquad K=\ker\chi,\qquad
M=|K|=N/d,\qquad T=144Q,
\]
\[
Y=\operatorname{Im}\sigma\le576Q\log(N+e).
\tag{1}
\]

All root, source, and equation normalizations are the original ones. In a fixed reference chart,

\[
\omega_N=c_N\mathcal G_N\,d\mu,\qquad
c_N=\frac{\mathcal I_1^{N-1}}{N!},
\]
\[
\mathcal G_N=\mathcal W_N
\prod_{i<N}\frac{\theta_p(z_iA_i)}{\theta_p(z_i)}.
\tag{2}
\]

The [original proper-trace theorem](../work/coherent-bethe-complement.md) makes the pullback of (2) holomorphic over finite nonzero targets on a proper graph resolution. The dynamic theta factors, the omitted SU row, period carries, and reference changes are retained in (2).

An end-source norm means the integral of the intrinsic positive form
\(i^{n^2}\omega_N\wedge\overline{\omega_N}\), \(n=N-1\), over the end pieces of a complete proper preimage. It is invariant under holomorphic coordinate change. It contains no inverse Bethe Jacobian.

The [projection theorem](genus-two-contact-projection.md) gives one primitive contact value and total ramification two. The contact indices are

\[
(e_W,e_P,e_{\iota P})=(1,1,1),\quad(3,1,1),\quad(1,2,2).
\tag{3}
\]

Ramification elsewhere in the same fiber is a separate pair or triple vector collision. The full original fiber has every \(K\)-copy of these clusters. None is replaced by a common opening parameter.

## Ordinary wheel

For one unramified triple, choose local representatives

\[
0,\qquad \alpha+v,\qquad 2\alpha+u.
\]

The complete scalar source has the form \(U/u\), with \(U\) a holomorphic unit after the other near-polar factors have been separated. The actual endpoint row is a unit times \(u/v^2\). Hence every approach with a finite nonzero endpoint target has

\[
u=\sigma v^2,\qquad 0<|\sigma|<\infty
\]

in its limiting chart. The exact top-form transformation is

\[
\boxed{\frac{U}{u}\,du\wedge dv
=U\,d\log\sigma\wedge dv.}
\tag{4}
\]

Use a bounded logarithmic disk in \(\sigma/\sigma_0\), rather than a disk whose size is proportional to the possibly small or large \(\sigma_0\). The source differential has no residual \(\sigma_0\) factor. For \(|v|\le R\le1\), its squared norm is at most \(C\|U\|_\infty^2R^2\).

The substitution is made separately for all \(M\) original triples. It retains mixed opening rates and all finite-target normal directions. A vanishing normal constant is not divided out.

## A triple middle root

At the simultaneous profile \((3,1,1)\), keep the two simple endpoint roots at

\[
0,\qquad 2\alpha+u,
\]

and the three middle roots at \(\alpha+v_1,\alpha+v_2,\alpha+v_3\). The local full gamma factor is

\[
\mathcal W_{\rm loc}
=U\,\frac{\Delta(v_1,v_2,v_3)^2}{u},
\qquad
\Delta(v_1,v_2,v_3)=\prod_{i<j}(v_i-v_j).
\tag{5}
\]

The two short-flavour gamma factors are regular; the only scalar pole is the endpoint separation \(2\alpha\). The lower endpoint multiplier is a unit times

\[
\frac{u}{(v_1v_2v_3)^2}.
\]

Thus every finite nonzero target approach is covered by

\[
\boxed{u=\sigma(v_1v_2v_3)^2.}
\tag{6}
\]

For each \(j\),

\[
\frac{u}{v_j}
=\sigma v_j\prod_{k\ne j}v_k^2
\]

is holomorphic and tends to zero. The other endpoint ratios and every middle row consequently extend holomorphically in this chart. No relative-rate assumption on the \(v_j\) is used.

The complete input Jacobian cancels the scalar pole:

\[
\boxed{
\frac{\Delta(v)^2}{u}\,
du\wedge dv_1\wedge dv_2\wedge dv_3
=\Delta(v)^2\,d\log\sigma\wedge dv_1\wedge dv_2\wedge dv_3.}
\tag{7}
\]

This retains the entire \(S_3\) vector orbit and all split-root directions. The established finite Weyl-current pushforward can be used subsequently; it is not necessary to divide by a vector discriminant in the source-norm estimate.

On \(|v_j|\le R\), the physical source top form in (7) has squared norm at most

\[
\boxed{C\|U\|_\infty^2R^{18}.}
\tag{8}
\]

Indeed \(|\Delta(v)|^4\le C R^{12}\), and the three complex root variables supply volume \(O(R^6)\). The logarithmic \(\sigma\) disk has bounded volume. If \(\sigma_0\) is large, the physical \(v\)-box can be made smaller so that \(u/v_j\) stays in the chosen chart; the positive power in (8) decreases the source norm rather than introducing an inverse-radius loss.

## Two ramified endpoint pairs

For the profile \((1,2,2)\), keep the simple middle root at \(\alpha\). Let

\[
x_1,x_2,\qquad 2\alpha+y_1,2\alpha+y_2
\]

be the two endpoint pairs. Put

\[
X(t)=(t-x_1)(t-x_2),\qquad
Y(t)=(t-y_1)(t-y_2).
\]

The actual singular parts of the four endpoint rows are

\[
A_{x_i}=U_{x_i}\frac{Y(x_i)}{x_i^2},
\qquad
A_{y_j}=V_{y_j}\frac{y_j^2}{X(y_j)}.
\tag{9}
\]

The middle row has a unit times
\((x_1x_2/(y_1y_2))^2\). At this physical ramified contact the units satisfy
\(U_{x_i}\to1/2\), \(V_{y_j}\to2\), and the middle unit tends to one. One way to read these constants is from the actual local fiber:
the lower deviations are \(\pm\delta+O(\delta^2)\), while the upper deviations are \(\pm i\delta+O(\delta^2)\). Both normalized endpoint polynomial ratios tend to two.

The full local source is

\[
\boxed{
\mathcal W_{\rm loc}
=U\,
\frac{(x_1-x_2)^2(y_1-y_2)^2}
{\prod_{i,j}(y_j-x_i)}.}
\tag{10}
\]

A single common projective opening with all ratios bounded away from zero does not retain every finite-target branch. The explicit arc

\[
x_1=t,\quad x_2=t^2,\quad
y_2=-t,\quad y_1=t^2-2t^3
\tag{11}
\]

has

\[
\frac{Y(x_i)}{x_i^2}\longrightarrow2,\qquad
\frac{X(y_j)}{y_j^2}\longrightarrow2,\qquad
\left(\frac{x_1x_2}{y_1y_2}\right)^2\longrightarrow1.
\]

Every actual row therefore approaches one, including the regular outside rows. For \(t\ne0\) all displayed roots and scalar gaps are distinct. Arbitrarily small generic perturbations preserve these leading orders and avoid the critical-value set. Thus (11) is an actual finite-target direction that belongs in a complete packet. Its long gap \(y_1-x_2\) has order three, while the other long gaps have order one.

The required nested chart is

\[
\boxed{
x_1=v,\qquad x_2=vs,\qquad
y_2=v\tau,\qquad
y_1=v(s+\sigma s^2).}
\tag{12}
\]

The physical limit of (11) is \(s\to0\), \(\sigma\to-2\), \(\tau\to-1\). Its input Jacobian is \(v^3s^2\). Substitution in (10) gives the exact cancellation

\[
\boxed{
\mathcal W_{\rm loc}\,
dx_1\wedge dx_2\wedge dy_1\wedge dy_2
=v^3U\,J(s,\sigma,\tau)\,
d\log\sigma\wedge dv\wedge ds\wedge d\tau,}
\tag{13}
\]
\[
J(s,\sigma,\tau)
=\pm\frac{(1-s)^2(s+\sigma s^2-\tau)^2}
{(s+\sigma s^2-1)(\tau-1)(\tau-s)}.
\]

The sign depends only on the displayed wedge order. The function \(J\) is holomorphic and bounded on fixed disks about \(s=0,\sigma=-2,\tau=-1\). No \(s^{-1}\) remains. Every actual row is holomorphic and nonzero there; for example the potentially singular normalized ratios reduce to

\[
\frac{Y(x_2)}{x_2^2}=\sigma(\tau-s),\qquad
\frac{y_1^2}{X(y_1)}
=\frac{(1+\sigma s)^2}
{\sigma(s+\sigma s^2-1)}.
\tag{14}
\]

Consequently, with \(|v|\le R\le1\) and fixed ratio disks,

\[
\boxed{\|\omega_{\rm loc}\|_2^2
\le C\|U\|_\infty^2R^8.}
\tag{15}
\]

The factor is \(\int_{|v|\le R}|v|^6\,d^2v=O(R^8)\). It is independent of the relative rate at which \(s\) tends to zero.

### Completeness of these projective charts

There are only finitely many choices of the largest endpoint deviation and of the nested opposite pair. To see that no unlisted hierarchy is needed, first take \(x_1=v\) and set \(x_2=vr\), \(y_1=vs\), \(y_2=v\tau\), with bounded ratios. The finite physical target conditions are

\[
(s-1)(\tau-1)\to2,\qquad
\frac{(s-r)(\tau-r)}{r^2}\to2,
\]
\[
\frac{(s-1)(s-r)}{s^2}\to2,\qquad
\frac{(\tau-1)(\tau-r)}{\tau^2}\to2.
\tag{16}
\]

If all three ratios stay nonzero, every opposite-pair difference stays nonzero as well. This is the ordinary projective chart; same-side vector coincidences are retained.

If \(r\to0\), exactly one of \(s,\tau\) tends to zero. After exchanging the upper roots, it is \(s\), and the first relation gives \(\tau\to-1\). The remaining relations give

\[
s-r=-2r^2+o(r^2),
\]

which is precisely (12). If one upper ratio tends to zero while \(r\) does not, its own equation in (16) is impossible. Exchanging the lower and upper groups covers the other choices. Thus an ordinary projective chart and four nested opposite-pair charts cover all finite-target limits. The statement is about complete approaches to the physical fiber, not only points of the chosen genus-two curve.

## Full proper source and all copies

The sharp powers (8) and (15) were stated for the physical gamma source. The dynamically elliptic source in (2) also contains anchor theta divisions. At a vector cluster, each such division consumes at most one of the already present vector factors. The numerator theta function is bounded on a finite target neighborhood. Therefore the pulled-back full proper source still has no negative coordinate power.

For example, a middle triple containing the reference root loses at most two powers of its Vandermonde degree, so the weaker squared-norm power is \(R^{14}\). An endpoint pair containing the reference root loses at most one outer power in (13), giving \(R^6\). A pure vector pair or triple likewise keeps a positive integrable power. The whole Weyl/reference orbit and its target frames remain included; no asymmetric first jet is saturated by hand.

A uniform conservative bound for every displayed end type is therefore

\[
\|\omega_{\rm loc}^{\rm proper}\|_2^2
\le C\,U_N^2R^2,\qquad 0<R\le1,
\tag{17}
\]

where \(U_N\) is the supremum of the remaining explicit holomorphic gamma/theta coefficient, with no normal inverse. Extra background-coordinate boxes of radius at most one only add \(C^N\) to this bound.

Apply the charts independently to every \(h\in K\). Their number is at most \(C^M\), with the actual finite Weyl/reference and \(d^2\) cover multiplicities retained. All coordinate and ordering costs are bounded by \(\exp[C N\log(N+e)]\). There is no product of \(M\) inverse opening radii. Summing the positive integrals over this full chart cover gives

\[
\boxed{
\|\omega_N\|_{L^2(\text{end})}
\le U_N\,\exp[C N\log(N+e)].}
\tag{18}
\]

This estimate is valid without assuming any \(C_\psi\) or \(C_F\) is nonzero. All ambient opening and background variables remain present. Larger-excess branches are not removed by a normal inverse.

The [new complete-source estimate](genus-two-source-estimate.md), equation (26), supplies, on the required root boxes after every near-polar cluster is factored,

\[
U_N\le|\mathcal Z_H|
\exp[C N\{Y+\log(NT+e)\}].
\tag{19}
\]

Its root-box radius is \(|\omega|e^{-C\{Y+\log(NT+e)\}}/N^3\); its finite-jet construction handles branch/contact coincidence without using the slope of the primitive projection. Combining (18) and (19) gives the quantitative endpoint

\[
\boxed{
\|\omega_N\|_{L^2(\text{end})}
\le|\mathcal Z_H|\,
\exp[C N\{Y+\log(NT+e)\}].}
\tag{20}
\]

The root boxes also make the row-unit control quantitative. After the displayed local contact monomials are removed, the logarithmic derivative of each remaining row unit is at most \(CN/(|\omega|\delta_N)\), where \(\delta_N=e^{-C\{Y+\log(NT+e)\}}\). Its relative variation on a root box is therefore \(O(N^{-2})\). On a fixed sufficiently small finite-target polydisk, the ordinary and middle-triple charts have bounded \(\log(\sigma/\sigma_0)\), and the endpoint-pair ratios in (16) remain in a fixed neighborhood of two. The ordinary and nested projective chart cover thus has rank-independent ratio disks. No small projection slope is inserted into those disks.

Equation (20) does not estimate the inverse normal constant or the completed residue one-form. It estimates the full resolved source integral used by a complete proper trace, including every generic branch lying in the displayed root boxes.

## Inverse-free trace inequality

Let \(F:X_\Gamma\to P_{\mathbf r}\) be a complete proper generic-finite packet over a target polydisk centered at the physical target, of generic degree at most \(D\). The fiber may have positive dimension at the center. Let \(\omega=g\,dz_1\wedge\cdots\wedge dz_n\) be its holomorphic resolved top form.

At a regular target, write

\[
F_*\omega=T_\Gamma(w)\,dw_1\wedge\cdots\wedge dw_n,\qquad
T_\Gamma(w)=\sum_{F(z)=w}\frac{g(z)}{\det DF(z)}.
\]

Cauchy–Schwarz and change of variables give the exact estimate

\[
\boxed{\|T_\Gamma\|_{L^2(P_{\mathbf r})}^2
\le D\,\|\omega\|_{L^2(X_\Gamma)}^2.}
\tag{21}
\]

The factor \(|\det DF|^{-2}\) in each squared residue cancels the Jacobian of the target-volume change. Critical sets have measure zero; holomorphic proper pushforward extends the identity and bound through their values. No lower bound on a normal singular value is used.

The holomorphic mean-value inequality then yields

\[
\boxed{
|T_\Gamma(\mathbf1)|
\le
\frac{\sqrt D}{\pi^{n/2}\prod_{i=1}^n r_i}
\,\|\omega\|_{L^2(X_\Gamma)}.}
\tag{22}
\]

All original normalization factors can be included in \(\omega\); fixed powers of \(2\pi\) only cost \(e^{O(N)}\). The inherited full Bethe-map degree is \(e^{O(N\log N)}\), so the degree factor is subquadratic.

The end estimate (20) may be inserted into the positive source integral in (22), alongside the regular pieces. It remains valid for a joint packet containing several intersecting families and excess components, provided its full preimage and source are included.

## Remaining complete-current condition

There is no independently holomorphic trace obtained by cutting a short open end off the physical elliptic curve: the zero-target curve reaches the cut boundary. Applying (22) to such a cut would be incorrect.

For a complete packet, the sufficient remaining conditions are

\[
\sum_{i=1}^{N-1}\log(1/r_i)=o(N^2)
\tag{23}
\]

and a matching subquadratic source norm on its regular pieces. Under those conditions, (20)–(22) give the intended complete-packet bound relative to \(|\mathcal Z_H|\). The target polydisk must contain every nearby generic root at intersections and ends. It cannot be chosen by freezing an identically singular block or by omitting branches such as (11).

No such complete domain with (23) has been proved here. A tiny unresolved normal constant may force an inadmissible radius unless the packet is enlarged and its cancellations are estimated. The \(L^2\) inequality does not manufacture the missing radius, and taking a small target limit alone loses one power for an excess curve before the required first-jet cancellation.

The new controlled quantity is the entire resolved end source norm, including the two simultaneous-contact profiles, all \(M\) copies, and all finite-target openings. The full genus-two proper-current pressure remains dependent on the quantitative normalization, completed first jet, and complete target-domain estimate pursued by the other tasks.
