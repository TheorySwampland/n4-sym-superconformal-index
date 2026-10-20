# Fixed exterior scalar radius

Date: 2026-10-20. A scalar regulator need not vanish with rank for the coefficient-window comparison. The two-variable compact filter can be evaluated at fixed exterior radii and then compared with a retained polar signal before the window is shrunk. The required continuation estimate has a sharp linear outward action and a quadratic remainder; a generic \(O(\delta N^2)\) loss is insufficient for this lower-bound comparison.

At the source level, the existing fixed-temperature tube allows fixed scalar radial logs \(0<\delta_t,\delta_u\ll\beta\). The condition \(D\delta_{\max}\ll\beta\) was sufficient for a particular unrestricted component transport. Starting from a current already inside that tube, a stopped transport removes that geometric requirement for its subsequent motion while retaining its barrier faces and the original Fourier sign. This does not place the canonical attached current inside the tube: that current can evaluate the source on a positive axis extending to \(t^Dv\). Positive axes contained in the tube have bounded length at fixed radii, but mixed inverse/forward ribbons do not. Thus the order of limits is available; a source-compatible initial representation and a uniform fixed-radius dense-current estimate remain analytic tasks.

The one-scalar filter calculation is [scalar filter contour bound](scalar-filter-contour.md). The actual source margins are in [mixed signed core source](double-scalar-mixed-core-source.md), and the representative transport and original-root sign are in [damping-side exceptional prism](double-scalar-damping-prism.md). No pole, endpoint, inner face, or stopped-component term is discarded here.

## Exact two-variable filter

Fix the transverse coefficient, including its original extraction factor, and denote the remaining two-scalar generating function by \(C_N(t,u)\). Set \(n=N^2\). For \(i=1,2\), choose integers \(K_i,m_i\ge0\), phases \(|\zeta_i|=1\), and

$$
\Lambda_i=K_i+\frac{m_i}{2}
=(a_{0,i}+a_i)n+O(1),
\qquad
m_i/n=\omega_i+o(1).
\tag{1}
$$

The two support intervals lie strictly inside the chosen scalar-charge window. For a genuinely double-dressed target, \(a_1,a_2>0\). Define

$$
\mathcal F_N(c)=
\sum_{j_1=0}^{m_1}\sum_{j_2=0}^{m_2}
2^{-m_1-m_2}
\binom{m_1}{j_1}\binom{m_2}{j_2}
\zeta_1^{K_1+j_1}\zeta_2^{K_2+j_2}
c_{K_1+j_1,K_2+j_2}.
\tag{2}
$$

Its absolute coefficient weights sum to one. Hence

$$
|\mathcal F_N(c)|
\le
\max_{\substack{K_i\le k_i\le K_i+m_i\\i=1,2}}
|c_{k_1,k_2}|.
\tag{3}
$$

On an inner coefficient torus, its exact kernel is the product of

$$
\zeta_i^{K_i}z_i^{-K_i}
\left(\frac{1+\zeta_i/z_i}{2}\right)^{m_i}
\frac{dz_i}{2\pi i z_i},
\qquad z_1=t,\quad z_2=u.
\tag{4}
$$

For \(|z_i|=e^{\delta_i}\), the maximum modulus of the scalar factor in (4) is

$$
\exp\!\left[-\Lambda_i\delta_i
+m_i\log\cosh(\delta_i/2)\right]
\le
\exp\!\left[-\Lambda_i\delta_i+\frac{m_i\delta_i^2}{8}\right].
\tag{5}
$$

There is no assumption that \(N\delta_i\) or \(N^2\delta_i\) is small.

Let \(\mathcal O_N(\delta_1,\delta_2)\) be the outer-torus pairing of the continued full function with (4). Move the original inner product torus to this outer torus using the complete meromorphic deformation. Denote the full oriented polar current encountered by \(\mathcal P_N(\delta_1,\delta_2)\), with the same filter insertion. Then

$$
\boxed{
\mathcal F_N(c)=\mathcal O_N(\delta_1,\delta_2)
+\mathcal P_N(\delta_1,\delta_2).
}
\tag{6}
$$

One precise construction moves the first scalar circle while retaining the second, then moves the second circle at the first circle's outer radius. Each annular prism is punctured at its actual divisors; all intersecting divisors and the boundaries of earlier polar strata use the same induced prescription. Equivalently, (6) follows from the completed boundary of that product homotopy. A bivariate polynomial/proper-rational decomposition is unnecessary, and no one-variable pole decomposition has been assumed for the mixed scalar divisors.

The outer pairing in (6) is therefore not a replacement for the polar current. Any selected signal and any competing polar term must still be controlled in \(\mathcal P_N\).

## Fixed-radius suppression criterion

Let \(\mathcal E_N\) contain the physical reference action and the fixed transverse extraction factor. Suppose the actual continued outer function obeys, for every sufficiently small fixed positive \(\delta=(\delta_1,\delta_2)\),

$$
\sup_{\substack{|t|=e^{\delta_1}\\|u|=e^{\delta_2}}}
|C_N(t,u)|
\le
\exp\!\left[
\mathcal E_N+n\,a_0\cdot\delta
+n C_\beta\|\delta\|_2^2+o_\delta(n)
\right].
\tag{7}
$$

A sector version is enough if the angular complement and joining faces have the corresponding compact-filter suppression. All those pieces remain part of the outer pairing.

Combining (5) and (7) gives

$$
\boxed{
|\mathcal O_N(\delta)|
\le
\exp\!\left[
\mathcal E_N
-n\left\{
a\cdot\delta
-C_\beta\|\delta\|_2^2
-\frac18\sum_i\omega_i\delta_i^2
\right\}
+o_\delta(n)
\right].
}
\tag{8}
$$

For example, choose a fixed vector \(v\in\mathbb R_{>0}^2\), put \(\delta=rv\), and take \(r>0\) so small that the source domain is respected and

$$
r\left(C_\beta\|v\|_2^2+\frac18\sum_i\omega_i v_i^2\right)
<\frac12\,a\cdot v.
\tag{9}
$$

Then the exponent in braces in (8) is at least \(r\,a\cdot v/2>0\). This is an \(N^2\)-scale gap at one fixed exterior radius.

Suppose, in addition, the complete polar pairing in (6) has a nonzero signal after its other terms have been controlled, with

$$
|\mathcal P_N(\delta)|
\ge \exp[\mathcal E_N-o_\delta(n)].
\tag{10}
$$

Equations (6), (8), and (10) then imply

$$
|\mathcal F_N(c)|\ge \exp[\mathcal E_N-o_\delta(n)].
\tag{11}
$$

By (3), this is the desired lower bound for the selected coefficient window. Assumptions (7) and (10) are distinct. The present note proves their fixed-radius comparison, not the dense-current estimate needed for (7) or noncancellation of an uncontrolled polar sum in (10).

The sharp linear term matters. If (7) is replaced by a bound with an additional error \(n e_\beta(\delta)\), the actual condition is

$$
e_\beta(\delta)
<
a\cdot\delta
-\frac18\sum_i\omega_i\delta_i^2.
\tag{12}
$$

An unspecified \(e_\beta(\delta)=O(\|\delta\|)\), or mere convergence \(e_\beta(\delta)\to0\), does not establish (12). A remainder \(o(\|\delta\|)\) does, while the quadratic remainder in (7) gives the explicit choice (9).

## Window and radius limit

For each fixed coefficient window of radius \(\epsilon>0\), choose the filter supports strictly inside that window. Choose \(\delta>0\) after the fixed target displacement, temperature, and filter widths have been specified, and before taking \(N\to\infty\). The constants and the onset rank may depend on these fixed quantities.

If (7) and (10) hold for every such choice, (11) gives the lower rate for every fixed \(\epsilon\). Taking \(\epsilon\downarrow0\) afterward is exactly the order in the research question. There is no need for one exterior radius uniform in all \(\epsilon\), and there is no need to send \(\delta\) to zero with \(N\). One may take \(\delta\downarrow0\) after the large-rank estimate when it is useful to compare rates; this does not exchange the required window and rank limits.

There is also a direct reweighting bound. For a fixed four-charge window \(W_{N,\epsilon}(\alpha)\), let \(\widetilde\delta\) act only on the two scalar coordinates, and define

$$
S_{N,\epsilon}(\widetilde\delta)
=1+\sum_{a\in W_{N,\epsilon}(\alpha)}
|c_N(a)|e^{-\widetilde\delta\cdot a}.
$$

Every exponent in that window satisfies

$$
\frac{|\widetilde\delta\cdot a|}{N^2}
\le
|\widetilde\delta\cdot\alpha|
+\epsilon\|\widetilde\delta\|_1.
$$

Bounding each weight between the corresponding two exponentials, including the added \(1\), gives

$$
\boxed{
\left|
\frac1{N^2}\log S_{N,\epsilon}(\widetilde\delta)
-L_{N,\epsilon}(\alpha)
\right|
\le
|\widetilde\delta\cdot\alpha|
+\epsilon\|\widetilde\delta\|_1.
}
\tag{13}
$$

Thus fixed-radius reweighting changes a bounded local charge rate by \(O(\|\delta\|)\), uniformly in rank. Equation (13) concerns coefficient magnitudes already separated by charge. It does not prevent cancellation between the polar and outer terms of (6); that is why the sharper criterion (12) remains necessary for the signed-filter proof.

## Retained-core source at fixed scalar radius

The source theorem separates the raw scalar poles from the retained signed core before estimating. Its outgoing shifted mass normals have the form

$$
\ell_\theta(Y_{v,e}+\text{assigned period})
=\ell_\theta(\text{assigned period})
+\frac{\varepsilon_e\rho_e-\delta_v}{2\pi|s|},
\qquad |s|\asymp\beta.
\tag{14}
$$

The third-flavor normal is

$$
A_b+B_b+
\frac{\delta_t+\delta_u+\varepsilon_e\rho_e}{2\pi|s|}.
\tag{15}
$$

Here each \(\rho_e\) is the actual physical external normal coordinate. The strict shifted-mass margins and the pole-only range therefore remain valid under

$$
|\rho_e|\le c_1\beta,\qquad
0<\delta_t,\delta_u\le c_2\beta,
\tag{16}
$$

for sufficiently small fixed constants. The finite clearing length stays bounded. Neither (14) nor (15) contains \(D\delta_v\).

Consequently, whenever every physical exceptional slot remains in its actual tube, the same retained-core construction has a fixed-width analytic domain at fixed \(\delta\). The original source, collective filter, real Fourier line, and the \(O(D)\) auxiliary-field coefficient remain unchanged. Varying the scalar logs from zero to fixed values satisfying (16) modifies the deterministic external source allowance by a fixed-temperature amount of order

$$
O_\beta(ND\,\delta_{\max})+O_\beta(D^2),
\tag{17}
$$

in addition to the existing terms. The principal full-rank action must still retain its exact linear variation in (7); (17) is not a substitute for that sharp action estimate.

The earlier requirement \(D\delta_{\max}\ll\beta\) bounded every constituent's displacement by an unrestricted sum of scalar edge logs. It was a convenient sufficient condition for fitting an entire translated component into the tube. It is not a requirement of the retained-core mass theorem itself.

## Source-preserving stopped transport

The distinction permits an exact modified transport when \(\delta\) is fixed. Choose a closed normal interval for each physical slot inside the available source strip. Original-root intervals lie in their damping half-plane. The initial current is included in these intervals, with a spare margin for its local source estimates.

On a capture stratum, write the component coordinates as

$$
x_\alpha=y+\gamma_\alpha.
\tag{18}
$$

Retain every inherited domain and sweep inequality. The additional admissible normal interval for the representative is the intersection of the translated slot intervals,

$$
\operatorname{Im}y\in
\bigcap_\alpha
\left([h_\alpha^-,h_\alpha^+]
-\operatorname{Im}\gamma_\alpha\right),
\tag{19}
$$

with the obvious sign convention for the opposite Fourier direction. An empty intersection contributes no stratum. From a nonempty stratum, move the representative in its original positive damping direction only until the earliest of:

* Its prescribed translation is completed.
* It becomes anchored at a retained original root.
* One constituent reaches the upper boundary of its admissible physical interval.

At the last event, stop the component on that actual barrier face. Keep the complete face and every simultaneous pole or barrier corner. Later processing skips eliminated labels as before. If another moving component reaches a stopped component, the merged component remains stopped and retains all the constituent inequalities.

The first-hitting rule is piecewise smooth after separating which of the finitely many slot bounds is attained first. On each such piece it is an ordinary truncated prism. The common internal faces cancel; the terminal barrier pieces remain. Thus the original chain-homotopy identity continues to hold with all newly created barrier currents included. This is a stopped deformation of the original current, not a truncation of its integral.

Every original root begins in the damping half-plane and every performed displacement is nonnegative in that direction. Stopping cannot reverse the sign. Hence the original real-Fourier factor still has modulus at most one on every uncollapsed stratum. Its confluent residues retain their finite-order interpretation on that same supported current.

Most importantly, the physical source remains in its prescribed strip by construction. No estimate of the form \(D\delta_{\max}\) is used to enlarge the strip. The extra stop condition does not create a new original-root label. A component that stops on a retained original root still contains an auxiliary and cannot recruit another retained root afterward, so the previous sparse original-root count remains available.

This modification gives a valid fixed-radius source geometry conditional on an admissible initial current. The standard annular polynomial uses radii \(R_j>q_{\max}R_{j-1}\), and therefore does not meet that premise at fixed \(\delta>0\) and unbounded \(D\). Nor does a source-preserving stop remove the far-alphabet evaluations in the canonical positive Young current. [The fixed-radius fiber-source obstruction](double-scalar-fixed-radius-fiber-source.md) makes this precise: once a nonzero positive-axis alphabet exceeds the source tube, the complete fixed-root current is an unbounded functional of the tube norm, even for symmetric gauge-invariant Laurent-polynomial sources. Those evaluations must therefore be reorganized by an additional identity or estimated using further properties of the physical source. The stopping construction also does not prove the norm of its barrier-stopped components or their dense affine intersections. In particular, the free plateau norm cannot simply be assigned to a component which stopped at a barrier.

## Positive-axis cap and mixed exception

If a positive pure axis \(v,sv,\ldots,s^{L-1}v\) lies in a physical logarithmic radial interval of width \(W\), then

$$
(L-1)\log|s|\le W,
\qquad
L\le1+\frac{W}{\log|s|}.
\tag{20}
$$

For \(W=O(\beta)\) and fixed \(\log|s|>0\), its length is bounded independently of rank. A positive two-color path likewise has at most \(1+W/\delta_{\min}\) steps. This is an exact consequence of the actual slot constraints, including their endpoint clipping.

There is no corresponding bound for a general mixed component. Take radial logs

$$
\log|t|=\delta,\qquad
\log|u|=2\delta,
$$

and repeat the three-step word

$$
t^{-1},\quad t^{-1},\quad u.
\tag{21}
$$

Starting at any radial level, its successive radial offsets are \(-\delta,-2\delta,0\), and the pattern repeats. Thus arbitrarily many distinct generic lattice contents remain in radial width \(2\delta\). In exponent coordinates the path uses negative \(t\) and positive \(u\) steps, so it has no displacement \((1,1)\) that would force a distance-two \(tu\) wheel zero. Generic phases avoid an exact repeated physical point. This is the same type of mixed-direction ribbon that prevents replacing all capture components by positive Young axes.

Equation (21) does not assert a nonzero coefficient for that ribbon in every completed physical current. It shows why the geometric cap (20), by itself, cannot close the dense mixed problem at fixed radius.

## Fixed-radius analytic target

At fixed \(\beta,\delta>0\), a bound of the form

$$
\exp\!\left[
C_{\beta,\delta}D^2
+C_{\beta,\delta}D\log N
\right]
\tag{22}
$$

for the actual completed exceptional current would be compatible with the retained core's negative \(c_\beta ND\) term for sufficiently small fixed \(D/N\). Its constant may depend on the fixed radius. Combined with the sharp full-rank outward action and the same real-Fourier assembly, this would supply the relevant sparse continuation input in (7).

The order-of-limits argument does not require that constant to remain bounded as \(\delta\downarrow0\). It does require an actual estimate of every retained barrier, curtain, endpoint, and mixed return term, with no hidden \(D^2\log N\) factor. Fixed radius changes that analytic target and bounds positive-axis lengths; it does not by itself prove (22), the remaining deficit tail, or the complete two-scalar lower bound.
