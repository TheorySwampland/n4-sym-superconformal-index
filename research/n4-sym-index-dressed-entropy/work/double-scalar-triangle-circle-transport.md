# Triangle circle transport

Date: 2026-10-22. Once adjacent angular cuts have been glued into a closed original-root cycle, the complete triangle–bare interaction admits an exact trace-preserving radial transport. All eight of its poles lie inside the unit ratio circle for the common exterior scalar regulator. Moving triangle anchors outward relative to bare roots therefore crosses no pole and removes the return denominator from the real root pairing at a temperature-scale cost. The full source, all triangle slots, the original Fourier marks and both same-species kernels remain intact.

This is an exact closed-current reduction and an analytic norm for its transported cross source. It is not a norm for the remaining triangle–triangle or bare–bare period. It also does not assume that a clipped phase current has already acquired the closing incidence needed for this transport. Those qualifications distinguish the result from the matched hard-endpoint growth in [triangle endpoint cone](double-scalar-triangle-endpoint-cone.md). The deduction awaits independent review.

## Full cross kernel

Use the complete triangle content set

$$
\mathcal T=\{1,t,u,t^2,tu,u^2\},
\qquad
K_{\triangle,1}(U)=\prod_{a\in\mathcal T}Q(aU).
\tag{1}
$$

The exact top packet formula, activity \(\mathcal A_\triangle\), and pair kernels are those of [top outgoing triangle](double-scalar-outgoing-top-triangle.md). In particular, the original-original pair factor is already contained in (1).

Define the two eight-element multisets

$$
\begin{aligned}
P={}&\{t^{-1},u^{-1},u/t^2,t/u^2,
 t^{-3},(t^2u)^{-1},(tu^2)^{-1},u^{-3}\},\\
B={}&\{tu,1,t^{-2},u^{-2},(tu)^{-1},
 (tu^3)^{-1},(t^2u^2)^{-1},(t^3u)^{-1}\}.
\end{aligned}
\tag{2}
$$

Directly from the exact rational factorization,

$$
\boxed{
K_{\triangle,1}(U)
=\frac{\prod_{b\in B}(1-b/U)}{\prod_{p\in P}(1-p/U)}.
}
\tag{3}
$$

The normalization at infinity is exactly one. Under

$$
|t|=|u|=e^\delta,\qquad \delta>0,
\tag{4}
$$

the first four poles in \(P\) have modulus \(e^{-\delta}\), and the last four have modulus \(e^{-3\delta}\). Thus **every** triangle–bare pole, including the off-central ones, lies strictly inside \(|U|=1\). General sufficiently small \(O(\beta)\) angular detunings do not change this radial fact.

The same statement holds for unequal radial regulators \(\delta_t=\log|t|\), \(\delta_u=\log|u|\) satisfying

$$
2\delta_t>\delta_u>0,
\qquad
2\delta_u>\delta_t>0.
\tag{5}
$$

Outside (5), one of the off-central poles \(u/t^2,t/u^2\) can be exterior; the no-crossing statement below then needs its actual residue correction. No unrestricted unequal-regulator claim is made.

For \(0<h\le h_0\), \(0<\delta\le h_0\), and \(|U|=1\), (3) gives the elementary uniform estimate

$$
|K_{\triangle,1}(e^hU)|
\le
\frac{(1+e^{2\delta-h})^8}
{(1-e^{-h-\delta})^8}
\le (C/h)^8.
\tag{6}
$$

The same bound, with another fixed \(C\), holds on the relative annular collar \(|\log|U||\le h/4\). This rough bound suffices to remove dependence on the inverse regulator. It does not discard any numerator zero in the exact current.

## Gluing before transport

Let \(C=\sum_\alpha C_\alpha\) be the oriented sum of the actual original-root angular cells for one specified packet density. Every cell carries its inherited coefficient, the same continued physical source, and the same original marks on a shared face. A common angular face then cancels with its opposite orientation. This cancellation is an identity at every finite positive regulator; it precedes an estimate or a regulator limit.

More precisely, let \(H_F\) be the common homotopy curtain over a shared face \(F\). The exact cancellation condition needed for transport is

$$
\boxed{
\sum_{\alpha\supset F}
\epsilon_{\alpha F}c_\alpha
H_{\alpha F}^{*}\Omega_{\alpha,\lambda}=0.
}
\tag{7a}
$$

The orientation incidence is \(\epsilon_{\alpha F}\), the coefficient is \(c_\alpha\), and the pullback includes the complete captured-node source evaluation, pair factors, Fourier multiplier and inherited stopping current. Thus (7a) is an equality of the actual source-valued curtain currents. A practical sufficient condition is equality of the complete analytic density germs on a common collar of \(F\), expressed in the same logarithmic volume form. Merely matching the geometric face or its numerical endpoint values is insufficient. An intrinsic pullback of the top form to the lower-dimensional face itself would vanish and is not the condition in (7a).

If two local original-angle lifts differ by an integer vector \(n_{\alpha\beta}\), their common periodic packet form acquires the Fourier transition \(e^{2\pi i\lambda\sum_j n_{\alpha\beta,j}}\). After the opposite orientations are accounted for, matching requires

$$
\boxed{
c_\alpha
=c_\beta e^{2\pi i\lambda\sum_jn_{\alpha\beta,j}}
}
\tag{7b}
$$

when the remaining source-valued forms agree. For nonzero coefficients independent of \(\lambda\), equality for every real \(\lambda\) requires \(\sum_jn_{\alpha\beta,j}=0\) and equal coefficients. An internal cut has no lift change. A trace-compatible closing seam changes two original lifts by opposite integers. A single-original-root closing seam generally fails this test.

For a pole-free homotopy \(H\) from the identity to \(\Phi_h\), Stokes' formula reads

$$
\boxed{
\int_C\Omega
=\int_{\Phi_h C}\Omega
-\int_{H(\partial C)}\Omega.
}
\tag{7}
$$

Here \(\Omega\) is the complete meromorphic top form, including the source and inherited coefficients. The homotopy avoids its poles. The last term is the exact curtain of the remaining boundary, with its original source evaluation. Internal faces cancel in \(\partial C\), as do their higher-codimension incidences. If \(\partial C=0\), there is no curtain term.

Equation (7) also identifies the missing datum when the angular completion is not established. Unequal packet coefficients, a change of the captured node set, or an unassembled stopping face leave a nonzero \(\partial C\). They cannot be removed by invoking a full-circle identity for the rational density alone.

A smooth partition can replace the cell indicators only as the exact identity \(\sum_\alpha\chi_\alpha=1\) on this same assembled cycle with its compatible lifts. If its terms are deformed separately, their \(d\chi_\alpha\) contributions and interface currents must remain until the complete sum is taken. The partition does not erase a true hard endpoint or supply a missing seam coefficient.

In particular, the local top-packet derivation used separated positive and negative phase components. Enlarging its negative outgoing annulus to every angle is not a proof of angular completion: it can enclose additional negative–negative captures. The present theorem applies to the closed packet cycle after its actual gluing, or directly to the globally defined rational packet period when that period is the specified current.

## Trace-preserving flow

Let there be \(k\ge1\) triangle anchors \(z_1,\ldots,z_k\), \(n\ge1\) bare original roots \(w_1,\ldots,w_n\), and \(r=k+n\). For \(0\le s\le h\), set

$$
\boxed{
\Phi_s:
\quad z_i\longmapsto e^{ns/r}z_i,
\qquad
w_j\longmapsto e^{-ks/r}w_j.
}
\tag{8}
$$

Every one of the six physical slots of a triangle moves by its anchor's factor. The five captured slots are not assigned new original Fourier marks.

The product of the original roots is fixed:

$$
\prod_i e^{ns/r}z_i\prod_j e^{-ks/r}w_j
=\prod_i z_i\prod_jw_j.
\tag{9}
$$

On a chosen logarithmic lift, the original additive displacements are

$$
\Delta\xi_i=-\frac{i n s}{2\pi r},
\qquad
\Delta\eta_j=\frac{i k s}{2\pi r},
\qquad
\sum_i\Delta\xi_i+\sum_j\Delta\eta_j=0.
\tag{10}
$$

Consequently the original multiplier
\(\exp(2\pi i\lambda[\sum_i\xi_i+\sum_j\eta_j])\) is unchanged for every real \(\lambda\). This equality concerns only the original marks. The sum over all physical slots generally changes, and no such sum replaces the trace.

Every same-species ratio is unchanged. Every triangle–bare ratio is multiplied by \(e^s\), so (2)–(4) show that the flow crosses no cross pole. The same-species rational factors also cross no pole because their arguments are fixed along the flow. The full source must be holomorphic on the swept physical-slot tube; a source width \(\rho\) allows \(h<c\rho\).

For a compact special-unitary root torus, use \(v_r=(v_1\cdots v_{r-1})^{-1}\) as an exact multiplicative trace coordinate. Equations (9)–(10) make (8) a flow inside that complex trace manifold. Its logarithmic differential measure is unchanged. It therefore preserves the original coarea and normalization rather than assigning weight six to a triangle anchor.

## Exact reduced operator

Let \(d\nu_r\) denote the original normalized measure on a genuinely closed original-root cycle, including the compact trace when specified. Define the same-species current

$$
\mathcal P_{k,n}[G]
=\int
\left[\prod_{i<i'}K_{\triangle,\triangle}(z_i/z_{i'})\right]
\left[\prod_{j<j'}Q(w_j/w_{j'})\right]
G(Z,W)\,d\nu_r.
\tag{11}
$$

Its measure and original marks are those of the original period. It is not replaced by an absolute or positive measure.

Write \(F\circ\Phi_h\) for the actual full source evaluated at all its transported physical slots, and put

$$
G_h(Z,W)
=(F\circ\Phi_h)(Z,W)
\prod_{i=1}^k\prod_{j=1}^n
K_{\triangle,1}(e^h z_i/w_j).
\tag{12}
$$

When the closing incidence in (7) vanishes, the complete fixed-assignment triangle period satisfies

$$
\boxed{
\mathcal T_{k,n}[F]
=\mathcal A_\triangle^k\,\mathcal P_{k,n}[G_h].
}
\tag{13}
$$

All unordered original-root subset sums and original normalization factors stay outside or inside (13) exactly as in the top-packet formula. The transport introduces no factorial or new capture coefficient. For an unclosed chain, the exact curtain term in (7) must be added with the displayed orientation before using (13).

Suppose the transported source has a supplied Banach-valued bound

$$
\sup_{Z,W\ \mathrm{on\ the\ required\ collar}}
\|(F\circ\Phi_h)(Z,W)\|_{\mathcal B}\le M.
\tag{14}
$$

A Banach norm may contain an already integrated signed analytic core, provided its holomorphy and its inherited faces are actually established on this tube. It is not inferred by replacing a signed core with its pointwise modulus. Equations (6) and (12) give

$$
\boxed{
\|G_h\|_{\mathcal B,\infty}
\le (C/h)^{8kn}M.
}
\tag{15}
$$

The cross factor is holomorphic on an independent anchor collar of width \(ch\). If that collar also lies in the source tube, Cauchy's estimate in local logarithmic anchor variables gives its normalized source jets:

$$
\boxed{
\left\|\frac{\partial^\alpha G_h}{\alpha!}\right\|_{\mathcal B,\infty}
\le (C/h)^{8kn+|\alpha|}M.
}
\tag{16}
$$

With \(h\asymp\beta\), the cross-source allowance is \(O(kn[1+|\log\beta|])\), with no \(kn\log(1/\delta)\). The physical collective source remains evaluated on its original number of slots. No collective filter coefficient expansion is used.

## Original Fourier seam

Trace preservation of the flow does not by itself make a branch-cut Fourier integrand periodic. At a single closing angular seam, a noninteger real Fourier multiplier changes by \(e^{2\pi i\lambda}\). Thus a cube with one fixed logarithmic branch and real \(\lambda\) is not automatically a closed torus cycle. Its seam belongs to \(\partial C\) in (7).

There are two direct closed settings. On a full product torus, an integer determinant character is single valued, and the original marks remain unchanged under (8). On the compact trace torus, a trace-compatible lift changes one original angle by one turn while compensating another original angle by the opposite turn; their sum, and hence the real Fourier phase, is unchanged. The latter uses the actual trace gluing, not a replacement of the original real-Fourier integral by an integer sum.

For rank greater than two, a single affine slice of one angular cube need not contain every winding component of the compact trace torus. Its other trace components and their seam incidence must be included if that is the specified full-circle current. Equation (13) does not silently add those components to a stopped compact chart.

The companion [triangle circle gluing](double-scalar-triangle-circle-gluing.md) gives an explicit rank-two Hardy coefficient formula and the exact noninteger-Fourier seam. In that setting the constant-source full trace circle has period \(2\mathcal A_\triangle\) with normalized circle measure, so the divergent matched-cut endpoint terms do cancel after the actual adjacent arcs are assembled.

## Remaining full current

The cross return divisor has been removed from the original unit ratio torus in (13). Two exact same-species factors remain: \(Q(w_j/w_{j'})\) and \(K_{\triangle,\triangle}(z_i/z_{i'})\). The latter retains the full factorization and all shifted zeros of the top-triangle note. On a full circle its off-central scalar poles can approach angular configurations, although it has no central pole on a small common phase chart. Radial separation between the two species does not estimate that remaining period.

The result therefore supplies a usable full-source operator reduction: actual cut gluing removes artificial endpoint curtains; balanced radial transport removes the entire triangle–bare denominator without a scalar-gap loss; the remaining task is the exact same-species signed period and its physical source bound. If the captured-layer incidence has not yet closed, the precise additional object is the boundary current \(H(\partial C)\), not an independently assigned hard-endpoint norm.
