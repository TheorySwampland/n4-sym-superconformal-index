# Signed completion of a three-cluster tube

Date: 2026-10-23. A physical three-cluster tube containing the mixed-chamber total-variation obstruction has an explicit signed completion at a shrinking scalar regulator. Increasing angular widths and increasing radial roofs give one fixed product of same-endpoint contours. It is the analytic continuation of the original tube from the inside/inside chamber, with every crossed forward-\(t\) residue and every original endpoint retained.

The completed tube has a scalar-regulator-independent norm. In the high-density physical source regime, its regular-source diffuse gap absorbs the fixed \(O(N^2\log(1/\beta))\) contour allowance. This gives a signed pressure gap for an actual completed diffuse component. For populations \((m,2m,m)\), the exact row recombination can reach deficit \(2m=N/2\); it is not a statement about the absolute value of each low-deficit term.

The construction is local in the chemical phase and in the physical gauge tube. It does not partition the whole complement into such tubes. Its separation hypothesis excludes the cubic return, where the directed phase graph closes into a cycle. The deduction has not undergone separate review.

## Physical tube

Fix a phase \(\alpha\) with

\[
d_\alpha=\min_{1\le k\le3}|1-e^{ik\alpha}|>0.
\tag{1}
\]

The case of interest has \(\alpha\) near, but different from, \(2\pi/3\). Choose

\[
0<L_0<L_1<L_2,\qquad
g=\min(L_1-L_0,L_2-L_1)>0,
\qquad
L_2\ll d_\alpha.
\tag{2}
\]

For definiteness, all angular deviations below are in radians. The scalar phases lie in the fixed neighborhood

\[
|\arg t-\alpha|,\ |\arg u-\alpha|<\nu,
\qquad
0<\nu<g/8,
\tag{3}
\]

and \(\nu+2L_2\) is small enough relative to the three nonzero phase distances in (1). Thus the only scalar pole incidence between the three groups is the forward incidence from group \(j-1\) to group \(j\), \(j=1,2\).

Let the group populations be \(n_0,n_1,n_2\), with \(N=n_0+n_1+n_2\) and \(n_0\ge1\). Choose one physical slot in group zero as an anchor \(v\). The original gauge variables are

\[
z_{0,1}=v,\qquad
z_{j,a}=v e^{ij\alpha+i x_{j,a}},
\qquad x_{j,a}\in[-L_j,L_j],
\tag{4}
\]

for the other \(N-1\) slots, and \(v\) runs over its complete unit circle. This is a literal labeled tube of the original physical gauge integration. The common rotation is factored with normalized measure one. The physical source remains evaluated on all \(N\) slots.

Use the exact density

\[
\Omega_N(Z;t,u)
=\frac{c(t,u)^N}{\mathcal A_1\,N!}
\prod_{a<b}Q_{t,u}(z_a/z_b)\,
e^{R_N(Z;t,u,w,p)}B_N(Z)\,d\mu^{N}(Z),
\tag{5}
\]

where

\[
Q_{t,u}(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad
q=tuw/p.
\tag{6}
\]

Here \(R_N\) is the complete physical two-scalar regular source, \(\mathcal A_1\) is the single physical abelian factor, and \(B_N\) is either one or the original collective analytic filter. The original Weyl factor in (5) can instead be combined with the exact label sum for this tube. Either convention is kept consistently throughout.

## Fixed same-endpoint contour

Choose \(h>0\) with

\[
2h<c_{\rm src}\beta.
\tag{7}
\]

Write \(A_j=i[-L_j,L_j]\) in the logarithmic coordinate relative to \(v e^{ij\alpha}\). For \(j=1,2\), replace it by the path

\[
\Gamma_j
=
[-iL_j,\ jh-iL_j]
+[jh-iL_j,\ jh+iL_j]
+[jh+iL_j,\ iL_j].
\tag{8}
\]

The three terms are the lower endpoint connector, outward roof, and upper endpoint connector, with their displayed orientations. Set \(\Gamma_0=A_0\). The anchor remains fixed. Every \(\Gamma_j\) has exactly the same boundary as \(A_j\).

The completed tube is the full product of these paths, with all \(3^{n_1+n_2}\) roof/connector terms retained:

\[
\boxed{
\mathcal J_{\mathbf n}^{\mathrm{comp}}(t,u)
=
\int_{v\in\mathbb T}
\int_{\Gamma_0^{n_0-1}\times
\Gamma_1^{n_1}\times\Gamma_2^{n_2}}
\Omega_N.
}
\tag{9}
\]

This definition does not discard a boundary face or select only roof terms. It also does not take an independent modulus of any residue coefficient.

## Pole-free initial deformation

First take both scalar logarithmic radii negative:

\[
\log|t|<0,\qquad\log|u|<0.
\tag{10}
\]

Move group two to \(\Gamma_2\) first, then group one to \(\Gamma_1\), keeping every endpoint connector. This homotopy crosses no physical scalar divisor.

For an adjacent pair, a child roof is radially farther out than every point of its lower parent group. A forward scalar image in (10) is instead inward of its provider, so it cannot meet that roof. A child endpoint connector has angular deviation \(\pm L_j\), outside the entire parent interval by at least \(g\); (3) preserves a strict tangential gap. An already moved child roof is radially above a later parent deformation, while its endpoint connectors lie outside that parent's angular interval. Within a group and between groups zero and two, (1)–(3) give a fixed phase gap. These statements apply to both \(t\) and \(u\), and to the inverse orientations as well.

The source is holomorphic throughout by (7). Consequently,

\[
\mathcal J_{\mathbf n}^{\mathrm{comp}}(t,u)
=\mathcal J_{\mathbf n}^{\mathrm{original}}(t,u)
\qquad \text{in the initial chamber (10)}.
\tag{11}
\]

The right side is precisely the original real tube (4), with the density and normalization (5).

## Mixed continuation and exact residue content

Now allow

\[
|\log|t||,\ |\log|u||<h/4
\tag{12}
\]

while retaining the phase neighborhood (3). On the full final product in (9), every scalar denominator has a fixed lower bound

\[
\boxed{
|1-tz_a/z_b|,\ |1-tz_b/z_a|,\
|1-uz_a/z_b|,\ |1-uz_b/z_a|
\ge c\min(h,g,d_\alpha).
}
\tag{13}
\]

For the potentially resonant adjacent orientation, if the child is on its roof, its radial height exceeds every parent height by at least \(h\). If it is on a connector, its endpoint phase lies outside the parent interval by at least \(g-\nu\). The nonresonant orientations use (1)–(3). This proves (13) for every roof/connector assignment, including two endpoint connectors.

Thus (9) is jointly holomorphic throughout (12), with a fixed physical source tube. By (11), it is the analytic continuation of the original physical tube, not a new mixed branch.

At a target point

\[
|t|=e^\delta,\qquad |u|=e^{-\varepsilon},
\qquad 0<\varepsilon\le\delta/2,\qquad \delta<h/4,
\tag{14}
\]

the difference between the original real product and (9) is computed by the same descending group deformation. It crosses only forward-\(t\) divisors. The \(u\) images remain inward. Inverse images of an already transported child roof lie beyond the parent's filling, and child endpoint phases remain outside the parent interval. There is no clipped forward capture at an endpoint because of the strict nesting in (2)–(3).

Expand this actual finite deformation by its successive logarithmic residues, retaining its generic-parameter prescription through collisions. Repeated occupancy of one child vanishes by the physical vector zero. The resulting connected components are pure \(t\)-rows, with at most one step across each adjacent group boundary. Their weights are the physical canceled row activities and cross-row kernels, with \(F_N\) still evaluated on all original physical slots.

Let \(\mathcal J_{\mathbf n,D}^{t|u}\) denote the sum of these actual tube row terms at deficit \(D\), including the original \(D=0\) tube. Then

\[
\boxed{
\mathcal J_{\mathbf n}^{\mathrm{comp}}
=
\sum_{D=0}^{D_{\max}}
\mathcal J_{\mathbf n,D}^{t|u},
\qquad
D_{\max}
=\min(n_0,n_1)+\min(n_1,n_2).
}
\tag{15}
\]

The formula includes the original signs of the logarithmic residues. Its normalization is inherited from (5); no new row measure is imposed. It is a local incidence restriction of the complete first-wall current, with its full endpoint completion specified by (8)–(9).

There can be a forward matching across each of the two group boundaries, of sizes at most the two minima in (15). A middle slot can have one incoming and one outgoing edge, forming a length-three row. Those constraints attain the displayed maximum. No further step is possible because the return from group two to group zero is separated by \(d_\alpha\).

In particular, for the total-variation witness

\[
(n_0,n_1,n_2)=(m,2m,m),\qquad N=4m,
\]

the completion can use

\[
D_{\max}=2m=N/2.
\tag{16}
\]

Thus a uniform norm for the completed tube need not distribute over a prefix \(D=o(N)\). Equation (15) identifies the precise macroscopic row recombination kept in the present estimate.

## Regulator-independent norm

Let
\[
\rho_*=\min(h,g,d_\alpha).
\]
Every numerator in the physical \(Q\) is uniformly bounded on (9), and its complete denominators obey (13). All logarithmic path lengths are bounded in terms of the fixed tube geometry. Therefore

\[
\begin{aligned}
\log|\mathcal J_{\mathbf n}^{\mathrm{comp}}|
\le{}&
\sup_{\Gamma}\Re R_N
+\log\sup_{\Gamma}|B_N|\\
&+C N^2\left(1+\log\frac1{\rho_*}\right)
+C_{\beta,\alpha}N+O(N\log(N+1)).
\end{aligned}
\tag{17}
\]

The final term permits the full physical label sum and original normalization. The bound is independent of \(\delta,\varepsilon\) in (14). It is obtained on the single completed current (9), after the exact signed recombination (15), rather than by an absolute estimate on its individual row summands.

The original source, balanced nome, Cartan factor, and single abelian division all remain in (17). Common rotation was factored before any deformation. No auxiliary complex height is inserted into an original real Fourier trace.

## Physical diffuse pressure

For the populations \((m,2m,m)\), every point of (9) has real angles in the three prescribed phase arcs. Its normalized first moment differs by at most \(C L_2\) from

\[
\frac{1+2e^{i\alpha}+e^{2i\alpha}}4
=e^{i\alpha}\cos^2(\alpha/2).
\tag{18}
\]

For \(\alpha\) sufficiently close to \(2\pi/3\) and \(L_2\) sufficiently small, the actual real-angle collective statistic consequently satisfies

\[
Q_N(z^0)=1-\left|\frac1N\sum_jz_j^0\right|^2
\ge q_*>0,
\tag{19}
\]

with \(q_*\) independent of rank. This includes the endpoint connectors: their real angles are simply the corresponding arc endpoints.

Use the physical two-scalar regular-source coercivity on the compact chemical box, continued by its small radial parameter margin:

\[
\Re R_N(z^0)
\le (N^2-1)P(-\delta,\varepsilon,b_\perp)
-\frac{\gamma_*N^2}{\beta^2}
+\frac{C N^2}{\beta}+C_\beta.
\tag{20}
\]

Here \(\gamma_*>0\) incorporates (19). The regular-source input is the same one used in [analytic two-scalar localization](double-scalar-analytic-localization.md), equations (12)–(15), and in the mixed-prefix physical estimate. The chemical radial margin is chosen small enough before (12); this is an actual source condition, not an independent change of \(q=tuw/p\).

After a common radial rescaling, the entire contour has logarithmic annulus half-width at most \(h\). The regular-source displacement estimate gives

\[
|\Re R_N(z)-\Re R_N(z^0)|
\le C hN^2/\beta^2.
\tag{21}
\]

For the original collective binomial filters of degree
\(K=\lceil\Lambda N^2/\beta^2\rceil\), the quadratic annulus bound in analytic-localization (36) also gives

\[
\log\sup_\Gamma|B_N|
\le 2Kh^2
\tag{22}
\]

when \(B_N=C_K(Q_N)\) or \(D_K(Q_N)\); for insertion one this term is zero.

A sufficient simultaneous choice is

\[
h\asymp\beta,\qquad
g\asymp\beta,\qquad
d_\alpha\asymp\beta,\qquad
L_2\asymp\beta,
\tag{23}
\]

with their fixed small ratios satisfying (2)–(3), and then a sufficiently small fixed \(\beta\). For example, take
\(\alpha=2\pi/3+\chi\beta\), with a fixed nonzero \(\chi\), and choose the interval widths and phase neighborhood substantially smaller than \(|\chi|\beta\). The source and shifted chemical-radius margins are retained by reducing the constant in \(h\).

Under this hierarchy, the costs in (17), (21), and (22) are
\[
O\!\left(N^2\log(1/\beta)\right)+O(N^2/\beta)+O_\Lambda(N^2),
\]
which are absorbed into a fixed fraction of the negative term in (20). Therefore

\[
\boxed{
\log|\mathcal J_{(m,2m,m)}^{\mathrm{comp}}|
\le
(N^2-1)P(-\delta,\varepsilon,b_\perp)
-\frac{\gamma N^2}{\beta^2}
+C_\beta N\log(N+1),
\qquad \gamma>0,
}
\tag{24}
\]

uniformly for (14), including every shrinking regulator sequence allowed there. The original transverse Cauchy factor can be restored exactly as in the main coefficient interface; it changes the common reference, not the signed suppression mechanism.

This controls a physical diffuse component whose uncompleted \(D=0\) total variation has the growth proved in [mixed complement obstruction](double-scalar-mixed-complement-obstruction.md), equation (13). There is no contradiction: (24) estimates the completed sum (15), on its fixed actual contour, and keeps the residues responsible for the cancellation.

## Scope and next interface

The construction extends verbatim to a fixed finite directed phase chain if successive angular intervals strictly widen, successive roofs increase, all nonadjacent scalar incidences have fixed phase separation, and the total physical height remains in the source tube. The same-endpoint connectors then remain uniformly guarded in the descending transport order. A diffuse regular-source gap gives the corresponding completed chain bound.

A cyclic phase incidence does not satisfy this argument. At the exact cubic return one would need both increasing heights and increasing endpoint intervals around a cycle; the required strict ordering is impossible. The physical wheel can change that cyclic current, but its contribution is not removed by (8).

Nor has the whole mixed complement been decomposed into these acyclic tubes plus a controlled cyclic remainder. A global use requires an exact phase-sector sum with every overlap and boundary, or a compatible analytic partition, before estimating the completed pieces. The current result is the explicit source-preserving completion and pressure bound for the stated noncubic three-cluster tube, including the macroscopic row depths in (16).
