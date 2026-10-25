# An actual inner inverse for localized seam force

Date: 2026-10-25. A force supported on a slowly growing inner seam block can be inverted by the actual complete Dirichlet Jacobian with a rank-uniform logarithmic increment bound. If its unnormalized \(\ell^1\) size is \(S\), the displacement has physical strain \(O_M(S/\log N)\) and amplitude \(O_M(S\log(2R)/(N\log^2N))\), where \(R\) is the inner radius. Its weighted logarithmic increment norm is \(O_M(S)\), independent of rank and radius in the stated range.

This gives a concrete localized force component alongside a sampled coarse Dini force. The first few mesh rows are measured by their unweighted total force, rather than multiplied by \(\log^2N\). The same inverse gives an exact supported nonlinear solve under the condition \(S\log(2R)/\log N\ll_M1\). The radius can be as large as \(R=o((\log N)^2/(\log\log N)^3)\), including \(R=(\log N)^{3/2}\); it is not limited to the earlier \((\log N)^{1/4}\) window.

The actual theorem here uses localized \(\ell^1\) forcing. The larger bounded-primitive force class has an exact nonlinear inverse in the [uniform infinite model](finite-beta-inner-primitive-nonlinear-inverse-41.md). This note does not identify those two domains or claim an actual global bounded-primitive inverse. The new deductions await separate independent review.

## A uniform interval Green estimate

Let

\[
(Av)_a=2\sum_{b\ne a}\frac{v_a-v_b}{(a-b)^2}
\]

on \(\mathbb Z\), and let \(A_I\) be its Dirichlet restriction to a finite interval \(I\): extend \(v\) by zero outside \(I\), retaining every exterior interaction in its diagonal. The matrix is positive definite, real symmetric, and has nonpositive off-diagonal entries. Its inverse \(G_I=A_I^{-1}\) is entrywise nonnegative.

Use the full-line potential from the [infinite optical join](finite-beta-infinite-optical-join-35.md),

\[
G_m=\frac1{2\pi^2}\int_0^{2\pi}
\frac{1-\cos(m\theta)}\theta\,d\theta,
\qquad G_0=0.
\tag{1}
\]

It is increasing in \(m\ge0\), has \(G_m=O(\log(2+m))\), and the full-line effective resistance between two sites at separation \(m\) is \(2G_m\). The last assertion follows directly from the Fourier symbol \(2\pi|\theta|-\theta^2\) and the variational formula for the energy of a dipole.

For every Green column \(h_a=G_I(a,b)\), extended by zero, one has the uniform estimate

\[
\boxed{
|h_{a+m}-h_a|\le2G_m
\quad(a\in\mathbb Z,\ m\ge1).
}
\tag{2}
\]

Here is an elementary proof that also treats the interval boundary. A Green column attains its maximum at its source, by the maximum principle. For two interior sites \(b,c\),

\[
0\le G_I(b,b)-G_I(c,b)
\le G_I(b,b)+G_I(c,c)-2G_I(b,c)
\le2G_{|b-c|}.
\tag{3}
\]

The middle expression is the Dirichlet effective resistance. Its variational supremum is taken over vectors supported on \(I\), so it is no larger than the full-line dipole resistance.

If \(x\in I\) lies within \(m\) steps of an exterior site \(y\), the same variational comparison gives

\[
G_I(x,b)\le G_I(x,x)\le2G_{|x-y|}\le2G_m.
\tag{4}
\]

The first inequality follows from symmetry and the maximum principle for the column with source \(x\). Now \(h_{a+m}-h_a\) is \(A\)-harmonic wherever both sites lie in \(I\), except at the two shifted source sites. At those sites (3) gives the bound \(2G_m\); outside this overlap, at least one of the two values is zero and (4) gives the same bound. Applying the maximum principle to this difference proves (2).

Consequently, if \(v=A_I^{-1}g\), \(S=\|g\|_1\), and \(|I|\le C R\), then

\[
\boxed{
|v_a-v_b|\le2G_{|a-b|}S,
\qquad
\|v\|_\infty\le C\log(2R)S,
\qquad
\|\Delta v\|_\infty\le2G_1S.
}
\tag{5}
\]

The zero extension is used in every increment. This is stronger than an interior Lipschitz estimate, because it includes the jump from a boundary site to the fixed exterior.

The corresponding energy obeys

\[
\boxed{
\mathcal E_I(v):=\langle v,A_Iv\rangle
\le C\log(2R)S^2.
}
\tag{6}
\]

Indeed \(\mathcal E_I(v)=\langle v,g\rangle\), and (5) bounds its absolute value. For complex \(g\), the energy is still real and nonnegative, and the same estimate follows by Cauchy–Schwarz in the pairing. Its edge expression includes every edge to the zero exterior.

## Actual inner geometry and normalization

Fix a stage and the original regulator. Use an actual joined array from the previous construction, allowing its existing exact seam correction. Put

\[
L=1+\log N,
\qquad 1\le R=o\!\left(\frac{L^2}{(\log L)^3}\right),
\qquad H=L^3.
\tag{7}
\]

Let \(I_N\) contain the sites at signed mass distance at most \(R\) from each seam. Each phase gives a translate of a consecutive integer interval; differences of its labels are integers. Let \(s_N\) be the common leading complex seam spacing, chosen from the endpoint expansion. It satisfies

\[
|s_N|\asymp_M\frac1{NL},
\qquad
\kappa_N=\frac1{Ns_N^2}.
\tag{8}
\]

Separate any old exact-seam correction from the joined coordinates by writing \(r=r^{\rm join}+k^0\), before a common translation. For labels within \(H\) of one seam, the quantile expansion and the joined-placement estimates give

\[
\boxed{
r_a^{\rm join}-r_b^{\rm join}\pmod{\mathbb Z}
=s_N(a-b)(1+\epsilon_{ab}),
\qquad
|\epsilon_{ab}|\le\eta_N,
}
\tag{9}
\]

where

\[
\eta_N\le C_M
\frac{1+\log L+\log(2H)}L
=O_M(\log L/L).
\tag{10}
\]

An old exact correction is permitted with support radius \(R_0\le L^{1/4}\) and
\(\|k^0\|_\infty\le C_MR_0g_0/(NL^2)\), where its pre-correction maximum force \(g_0\) is bounded at the fixed stage. It preserves the pair guard because its relative strain is \(O_M(R_0g_0/L)=o_M(1)\). Its weight error will be estimated on its actual support, rather than inserted into the uniform \(\eta_N\) over the enlarged block.

For clarity, (9) is a direct polylogarithmic endpoint estimate, not an inference from a statement with a fixed buffer. The quantile derivative differs from its leading constant by \(O_M((\log L+\log H)/L)\) on these labels. The optical and acoustic placement error has size \(O_M(\log(2H)/(NL^2))\); dividing its pair difference by \(|s_N(a-b)|\) gives the same relative bound, including adjacent labels. Reflection handles pairs across the seam. Thus the actual phase offsets and leftover sites are included. Nothing in this geometric estimate requires \(H\) or the new radius \(R\) to be below \(L^{1/4}\).

Outside this polylogarithmic window, the established global guard gives the normalized inverse-square tail

\[
\sup_{a\in I_N}
\sum_{b:\,\operatorname{dist}_{\rm index}(a,b)\ge H/2}
\left|\frac{1}{\kappa_N}\frac2N
\sum_{n\in\mathbb Z}\frac1{(r_a-r_b-n)^2}\right|
\le\frac{C_M}{H}+\frac{C_M}{NL^2}.
\tag{11}
\]

The Gaussian and complete smooth-source Jacobians have bounded row and column sums before normalization, so their normalized contribution is \(O_M((NL^2)^{-1})\). All original source modes and the original regulator remain present.

## A force-side perturbation estimate

Let \(A_0\) be the direct sum of the uniform Dirichlet matrices for the seam intervals, and define the actual normalized block by

\[
A_N=-\kappa_N^{-1}J_{I_NI_N}=A_0+E_N.
\tag{12}
\]

The physical sign and tangent square are retained in this identity. For an input \(g\), put \(v=A_0^{-1}g\), extended by zero outside its seam intervals, and let \(S=\|g\|_1\).

In the near window, (9) bounds the edge-weight error by
\(C_M\eta_N/(a-b)^2\). Therefore Cauchy–Schwarz against the uniform edge energy gives

\[
\begin{aligned}
\|E_N^{\rm near}v\|_1
&\le C_M\eta_N
\sum_{a\in I_N,b}\frac{|v_a-v_b|}{(a-b)^2}\\
&\le C_M\eta_N\sqrt{R\mathcal E(v)}
\le C_M\eta_N\sqrt{R\log(2R)}S.
\end{aligned}
\tag{13}
\]

The total reference edge weight incident to \(I_N\) is \(O_M(R)\), which is the factor used in the second line. The far tail (11), its reference counterpart, and \(\|v\|_1\le C_MR\log(2R)S\) will supply the remaining terms below.

The old supported correction has a better bound than a uniform phase error. Put \(\delta_0=C_MR_0g_0/L\). The normalized weight change caused by \(k^0\), for a near pair, is at most
\(C_M\delta_0\mathbf1_{\{a\text{ or }b\in I_0\}}/|a-b|^3\).
Cauchy–Schwarz against the same energy, now summing the second weight only over edges incident to the old support, gives

\[
\|E_N^{\rm old}A_0^{-1}\|_{1\to1}
\le C_M\delta_0\sqrt{R_0\log(2R)}
\le C_M\frac{g_0R_0^{3/2}\sqrt{\log(2R)}}L.
\tag{13a}
\]

This localization is necessary when the new radius exceeds the old conservative range. Combining the near, old-support, far, and smooth-source terms yields

\[
\boxed{
\|E_NA_0^{-1}\|_{1\to1}
\le C_M\left[
\eta_N\sqrt{R\log(2R)}
+\frac{g_0R_0^{3/2}\sqrt{\log(2R)}}L
+\frac{R\log(2R)}H
+\frac{R\log(2R)}{NL^2}
\right]=:\theta_N.
}
\tag{14}
\]

Equations (7) and (10) imply \(\theta_N\to0\). The first term requires \(R\log(2R)(\log L)^2/L^2\to0\), which follows from (7); the old-support term tends to zero under \(R_0\le L^{1/4}\), independently of the enlarged new radius. Hence the actual block is inverted on the force side:

\[
A_N^{-1}=A_0^{-1}(I+E_NA_0^{-1})^{-1},
\qquad
\|(I+E_NA_0^{-1})^{-1}\|_{1\to1}\le2
\tag{15}
\]

for sufficiently large ranks. This is an inverse of the actual complete principal block; no exterior inverse appears.

The same estimates hold when the error force is measured on all output rows, since every affected edge is incident to the support of \(v\). The uniform Dirichlet exterior transfer has nonnegative entries and column sum one. Comparing the full actual transfer with that reference and using (15) therefore also proves

\[
\|J_{EI_N}J_{I_NI_N}^{-1}\|_{1\to1}
\le\frac{1+C_M\theta_N}{1-\theta_N}
=1+o_M(1).
\tag{15a}
\]

For several seams, perform the reference comparison on separate copies of the infinite lattice and collect their exterior rows; collecting cannot increase the \(\ell^1\) norm. The omitted remote reference tails are included in (11). Thus (15a) does not use the older phase-row estimate with its smaller allowed radius.

## Physical logarithmic increments

For an arbitrary inner force \(g\), let

\[
u_{I_N}=J_{I_NI_N}^{-1}g,
\qquad u_E=0,
\qquad S=\|g\|_1.
\tag{16}
\]

Equations (5), (8), and (15) imply, within one unwrapped seam catalog,

\[
\boxed{
|u_a-u_b|
\le C_M N|s_N|^2G_{|a-b|}S,
\qquad
\|u\|_\infty
\le C_M\frac{\log(2R)}{NL^2}S.
}
\tag{17}
\]

In the local window the actual gap is comparable to \(|s_N(a-b)|\); (5) therefore gives

\[
\boxed{
\|u\|_{\rm strain}
\le C_M\frac S L.
}
\tag{18}
\]

For pairs beyond that window, use the global chord guard and the amplitude bound in (17). Pairs at different seams have a fixed coarse separation. These estimates give the same bound globally, including every integer image and the boundary from \(I_N\) to its fixed exterior.

There is also the norm needed by the [actual primitive nonlinear estimate](finite-beta-discrete-primitive-newton-norm-41.md). Let \(m_{ij}\) be circular mass-index distance and let \(\Lambda_{ij}\) be its protected local logarithmic weight, with \(1\le\Lambda_{ij}\le C_ML\). Then

\[
\boxed{
\sup_{i\ne j}
\frac{N\Lambda_{ij}^2|u_i-u_j|}
{\log(2+m_{ij})}
\le C_MS.
}
\tag{19}
\]

For pairs in the same catalog, this is (17), \(G_m\le C\log(2+m)\), and \(N^2|s_N|^2\Lambda_{ij}^2\le C_M\). For different catalogs, each amplitude is bounded by \(C_MN|s_N|^2S\log(2R)\), while their index distance is much larger than \(R\). Thus (19) is uniform in both rank and the inner radius allowed by (7).

## An exact supported nonlinear solve

For displacements of the form (16), the full nonlinear remainder satisfies the stronger localized estimate

\[
\boxed{
\|Q_N(u)\|_1
\le C_M\frac{\log(2R)}L S^2,
}
\tag{20}
\]

provided the strain is below a fixed constant. The norm on the left is over the entire particle array. For two such displacements, with force sizes \(S,T\),

\[
\|Q_N(u)-Q_N(v)\|_1
\le C_M\frac{\log(2R)}L
(S+T)\|J_{I_NI_N}(u-v)_{I_N}\|_1.
\tag{21}
\]

To prove (20), write \(u=Ns_N^2\widetilde v\), where the sign can be absorbed into \(\widetilde v\). By (15), \(\widetilde v=A_0^{-1}\widetilde g\) with \(\|\widetilde g\|_1\le2S\), so its reference energy is at most \(C_M\log(2R)S^2\). The exact reciprocal Taylor identity bounds the nearest-image quadratic edge by

\[
\frac C N\frac{|u_a-u_b|^2}{|r_a-r_b-n_*|^3}.
\tag{22}
\]

For pairs in the local window, summing (22) over all affected edges gives

\[
C_M|Ns_N|\sum_{a,b}
\frac{|\widetilde v_a-\widetilde v_b|^2}{|a-b|^3}
\le\frac{C_M}{L}\mathcal E(\widetilde v).
\tag{23}
\]

The extra inverse power is bounded by the energy weight because \(|a-b|\ge1\). The strain bound controls the exact perturbed denominator, rather than only its second derivative at the base array.

For a far endpoint at index separation at least \(H/2\), the global guard gives a total contribution at most

\[
\frac{C_M}{LH^2}\|\widetilde v\|_2^2
\le\frac{C_MR}{LH^2}\mathcal E(\widetilde v).
\tag{24}
\]

The last inequality is the elementary Dirichlet escape estimate \(\|\widetilde v\|_2^2\le C_MR\mathcal E(\widetilde v)\). The analytic cotangent remainder and complete smooth source contribute at most \(C_M\sum_i|u_i|^2\), which is smaller than (23). The Gaussian has no quadratic remainder. This proves (20). Polarizing the edge remainder and applying Cauchy–Schwarz in the same energy proves (21).

Let \(g=f_{I_N}(r)\) be the actual inner residual and \(S=\|g\|_1\). If

\[
\boxed{
C_M\frac{S\log(2R)}L<1,
}
\tag{25}
\]

with a sufficiently small fixed right-hand threshold, the map
\(p\mapsto-g-Q_{N,I_N}(J_{I_NI_N}^{-1}p)\)
is a contraction on \(\|p\|_1\le2S\). It therefore gives an exact solution with the exterior held fixed:

\[
\boxed{
f_{I_N}(r+u_*)=0,
\qquad u_{*,E}=0,
\qquad
\|u_*\|_{\rm strain}\le C_M S/L,
\qquad
\|u_*\|_\infty\le C_M S\log(2R)/(NL^2).
}
\tag{26}
\]

Its logarithmic increment norm obeys (19) with a changed fixed constant. A final common translation restores exact trace zero without changing any force or increment. The actual enlarged-window transfer (15a), together with (20), gives

\[
\|f_E(r+u_*)-f_E(r)\|_1
\le
\left[1+C_M\theta_N
+C_M\frac{S\log(2R)}L\right]S.
\tag{26a}
\]

Indeed, write the solved inner linear force as \(p=-g-Q_{I_N}(u_*)\), use \(u_*=J_{I_NI_N}^{-1}p\), and apply (15a) to its exterior linear response before adding \(Q_E\). This keeps the exterior force rather than declaring it solved, and does not require a new row-dominance estimate along the nonlinear segment.

## Enlarged exact window

The existing matched arrays have a fixed-stage bound \(\max_i|f_i(r)|\le G_M\). Without any quantitative convergence rate, this gives \(S\le C_MG_MR\). Therefore the actual supported solve (26) is already verified on every window satisfying

\[
R=o\!\left(\frac{L}{\log L}\right),
\qquad\text{for example}\qquad
R=\frac{L}{(\log L)^2}.
\tag{26b0}
\]

This lies inside the geometric range (7), makes \(S\log(2R)/L\to0\), and gives vanishing strain. It improves the previously used \(L^{1/4}\) radius using only the bounded-force property already available. Its exterior total backreaction need not vanish when \(S\) grows, so it is a supported exactness statement rather than a new globally small-force construction.

Suppose the pre-solve central force has the quantitative bound

\[
\max_{i\in I_N}|f_i(r)|
\le C_M\frac{(\log L)^2}L.
\tag{26b}
\]

Then \(S\le C_MR(\log L)^2/L\). The nonlinear condition (25) follows from the same radius restriction that controls the geometric perturbation:

\[
\frac{S\log(2R)}L
\le C_M\frac{R\log(2R)(\log L)^2}{L^2}
\longrightarrow0.
\tag{26c}
\]

Consequently every choice \(R=L^p\), \(1<p<2\), is allowed; in particular \(R=L^{3/2}\) gives an exact seam block. More generally (7) suffices. The resulting relative strain is at most \(C_MR(\log L)^2/L^2\to0\), and its exterior total backreaction is \((1+o_M(1))S\). Since \(S\) may grow, this total-force estimate alone does not imply a vanishing exterior maximum force. The force hypothesis (26b) is an explicit input to this corollary; no Dini norm of the remaining exterior force is inferred from it.

There is a direct verified application that does not require the maximum bound (26b). On the optical-only joined array over the exact coarse contour, the known inverse-label quadrature bound and growing optical-match error give

\[
S_R\le C_M\left[
\log(2R)+\frac{R(\log L)^2}{L}
+\frac{RL^8}{N}
\right].
\tag{26d}
\]

The [discrete defect note](finite-beta-discrete-seam-optical-defect-41.md), equations (39)–(42), derives this estimate directly from the actual construction. The first term sums the scalar quantile anomaly; it is not replaced by its largest row. Compact cell-parameter detours are allowed because the coarse contour is still exact and their support is away from the shrinking seam windows.

Equation (26d) verifies (25) throughout the geometric range (7), including \(R=L^{3/2}\). The exact supported solve can therefore replace the approximate phase-acoustic correction on these windows. For a geometrically detoured coarse contour, add \(C_MR\tau_{N,R}\) to (26d), where \(\tau_{N,R}\) is its conditional averaged-force error in the window, and require \(R\tau_{N,R}\log(2R)/L\to0\). Neither application proves a vanishing exterior maximum force or a mixed-Dini norm for that exterior. The stronger phase-acoustic maximum-rate assertion (26b) remains a separate, unproved upgrade for the old acoustic-cutoff construction.

## Hybrid force component and remaining distinction

At a fixed inner radius or any radius satisfying (7), a natural hybrid decomposition is

\[
f_i=f_{\rm coarse}(z_i)+g_i,
\qquad
\operatorname{supp}g\subset I_N,
\qquad
\|f_{\rm coarse}\|_{Y_2}+\|g\|_1.
\tag{27}
\]

Take the infimum over such decompositions when defining a norm on their sum. The coarse component uses the genuine annular two-point Dini norm. The inner component is a localized force atom and carries no artificial \(L^2\) weight. Equations (17)–(19) prove its actual inverse contribution in the compatible displacement scale. Equation (20) gives a rank-uniform nonlinear estimate, with the additional small factor \(\log(2R)/L\), for a supported inner move.

This is a component theorem, not yet a full hybrid inverse. The exterior backreaction must still be decomposed and inverted together with the coarse and bulk components. In particular, a bounded primitive on a long inner interval need not have uniformly bounded \(\ell^1\) norm. The actual result above cannot replace \(S\) by that larger-domain primitive norm without another estimate. The separate [uniform infinite primitive theorem](finite-beta-inner-primitive-nonlinear-inverse-41.md) and the [frozen Bloch primitive estimate](finite-beta-discrete-primitive-newton-norm-41.md) solve their respective frozen models; transfer of the complete bounded-primitive space to the actual varying array remains open.

The concrete advances here are the finite-interval logarithmic increment bound (2), the actual force-side perturbation estimate (14), the rank-uniform inner inverse (19), and the supported nonlinear solve (26). No global critical array, physical-cycle contribution, or signed coefficient asymptotic follows from these inner results alone.
