# Analytic amplitude and local noncancellation

Date: 2026-10-28. Status: analytic continuation of the pinned coefficient-detector result; no new finite-density entropy lower bound. The original dressed coefficient-window proposition remains unresolved. The new deductions below await independent review.

The pinned cache already proves the exact multivariate interpolation theorem for a complete collection of distinct charge characters, including a finite confluent version. This note does not claim that theorem as new. It supplies two further reductions: analytic amplitude germs produce the polynomial jets needed by that theorem, and the prescribed shrinking-window order extends lower bounds from a dense set of fixed charge centers. A separate exact symmetry statement removes cancellation within a gauge-center orbit. None of these statements supplies the missing complete finite-density saddle expansion.

## Lower rate at a phase interface

Write $n=N^2$, and retain the original definitions $L_{N,\epsilon}(\alpha)$ and $s_\pm(\alpha)$. Both local rates are upper semicontinuous:

\[
\boxed{
s_\pm(\alpha)\ge
\limsup_{\beta\to\alpha}s_\pm(\beta).
}
\tag{1}
\]

This follows directly from the windows, without any saddle representation. If $\|\beta-\alpha\|_\infty<\epsilon/2$, then

\[
W_{N,\epsilon/2}(\beta)\subset W_{N,\epsilon}(\alpha).
\]

Taking either rank limit gives

\[
s_\pm(\beta)\le
\underset{N\to\infty}{\operatorname{lim}_{\pm}}
L_{N,\epsilon}(\alpha).
\]

Take the supremum over $\beta$ in the smaller ball, then send $\epsilon\downarrow0$, to obtain (1). Here $\operatorname{lim}_{-}$ means liminf and $\operatorname{lim}_{+}$ means limsup. The proof uses the added-one convention unchanged and takes the rank limit through all integers.

Consequently, if $E$ is dense in an open set $U$, $S:U\to\mathbb R$ is continuous, and

\[
s_-(\beta)\ge S(\beta),\qquad \beta\in E,
\tag{2}
\]

then $s_-(\alpha)\ge S(\alpha)$ for every $\alpha\in U$. For each desired window one chooses a nearby fixed $\beta\in E$ before taking the rank limit. There is no need for a rank-uniform threshold as $\beta$ approaches an interface, or for a single moving sequence of charge centers.

In particular, once matching lower bounds have been proved on a dense collection of open phases, continuity of the fixed gravitational envelope transfers those lower bounds to their interior interfaces. This does not transfer upper bounds. An upper semicontinuous rate can have an upward spike on an interface. For example, an auxiliary integer coefficient array with vacuum one and an additional coefficient $\lfloor e^{Sn}\rfloor$ at the nearest lattice point to $n\alpha_0$, for a fixed nonzero interior $\alpha_0$, has rate $S$ at $\alpha_0$ and zero at every other fixed center. This example is not the index.

## Complete analytic coefficient family

The following is a sufficient noncancellation theorem, not a claim that the exact index has the required representation.

Fix a center $\alpha\in\operatorname{int}C$, where $C$ is the physical support cone. Let $F_g$, $1\le g\le G$, be holomorphic functions on a complex neighborhood of $\alpha$. Their original charge-shift multipliers are

\[
\zeta_g=
\left(e^{\partial_1F_g(\alpha)},\ldots,
e^{\partial_4F_g(\alpha)}\right)\in(\mathbb C^*)^4.
\tag{3}
\]

Assume these vectors are distinct. For each $g$, let $b_{g,1},\ldots,b_{g,J_g}$ be a finite linearly independent family of holomorphic amplitude germs at $\alpha$. Let $r_{g,j,N}\in\mathbb C$ be arbitrary rank-dependent numbers. They may contain powers of $N$, intersection numbers, and oscillatory factors.

Suppose the **complete original coefficients** on the finite charge set specified below have the representation

\[
c_N(a)=
\sum_{g=1}^{G}e^{nF_g(a/n)}
\sum_{j=1}^{J_g}r_{g,j,N}b_{g,j}(a/n)
+R_N(a).
\tag{4}
\]

Contributions with identical multiplier maps are assembled into their actual amplitude space before (4) is used. Accidental multiplier collisions at the chosen center are treated separately below. The remainder includes every original contribution not displayed; it is not an error for a selected gauge neighborhood or one residue alone.

Choose $a_N\in\mathbb Z^4$ by coordinatewise nearest-integer rounding of $n\alpha$, and put

\[
M_N=
\max_g
\left\{
e^{n\operatorname{Re}F_g(a_N/n)}
\|(r_{g,j,N})_{j=1}^{J_g}\|_\infty
\right\}.
\tag{5}
\]

There are a finite set $H\subset\mathbb Z_{\ge0}^4$, an integer $D\ge0$, and constants $c>0,N_0$, determined by the analytic germs and their distinct multiplier vectors, such that

\[
\boxed{
\max_{h\in H}|c_N(a_N+h)|
\ge c\,n^{-D}M_N
-\max_{h\in H}|R_N(a_N+h)|,
\qquad N\ge N_0.
}
\tag{6}
\]

Thus the amplitude at the central charge may vanish at every rank. Linear independence of the actual analytic amplitude germs nevertheless prevents all nearby coefficients from canceling, provided the complete remainder obeys

\[
\max_{h\in H}|R_N(a_N+h)|=o(n^{-D}M_N).
\tag{7}
\]

If $\liminf_Nn^{-1}\log M_N\ge S>0$, equations (6)–(7) imply

\[
\boxed{s_-(\alpha)\ge S.}
\tag{8}
\]

The set $H$ is fixed while $N$ grows, so every point in it lies in each prescribed four-charge window for all sufficiently large integer ranks. No rank subsequence and no Diophantine condition on the rank-dependent phases is used.

## Analytic germ proof

For a finite-dimensional space $V_g=\operatorname{span}\{b_{g,j}\}$, consider its filtration by vanishing order at $\alpha$:

\[
V_{g,d}=\{b\in V_g:\partial^\gamma b(\alpha)=0
\text{ for every }|\gamma|<d\}.
\tag{9}
\]

The filtration eventually reaches zero. Indeed, its dimensions can drop only finitely often, so the decreasing subspaces eventually stabilize. If their intersection contained a nonzero germ, all of its Taylor coefficients would vanish. Holomorphicity would then make the germ zero, a contradiction.

Choose a basis $\widetilde b_{g,j}$ adapted to (9). If $d_{g,j}$ is its first nonzero order, write

\[
\widetilde b_{g,j}(\alpha+w)
=P_{g,j}(w)+O(|w|^{d_{g,j}+1}),
\tag{10}
\]

where $P_{g,j}$ is homogeneous of degree $d_{g,j}$. For each fixed degree these leading polynomials are independent by the quotient construction $V_{g,d}/V_{g,d+1}$. Polynomials of different degrees are independent as well. Hence the complete family $P_{g,j}$, for a fixed $g$, is linearly independent. Put

\[
D=\max_{g,j}d_{g,j}.
\]

The basis change is a fixed invertible matrix, so the coefficient-vector norms in (5) change only by fixed factors.

Write $t=1/n$ and $d_N=a_N-n\alpha\in[-1/2,1/2]^4$. For every fixed shift $h$,

\[
\begin{aligned}
&t^{-d_{g,j}}
e^{n[F_g(a_N/n+th)-F_g(a_N/n)]}
\widetilde b_{g,j}(a_N/n+th)\\
&\hspace{2cm}
=\zeta_g^h P_{g,j}(d_N+h)+O(t).
\end{aligned}
\tag{11}
\]

The error is uniform for $d_N$ in its fixed compact cube and $h$ in any fixed finite set. This follows from (10) and the ordinary Taylor expansion

\[
n[F_g(\alpha+t(d+h))-F_g(\alpha+td)]
=\nabla F_g(\alpha)\cdot h+O(t).
\]

For an explicit finite sampling set, let

\[
\mathcal Z_\ell=\{\zeta_{g,\ell}:1\le g\le G\},\qquad
L_\ell=(D+1)|\mathcal Z_\ell|,
\]
\[
H=\{h\in\mathbb Z_{\ge0}^4:0\le h_\ell<L_\ell\}.
\tag{12}
\]

The finite Hermite matrix in the pinned cache shows that the exponential-polynomial functions

\[
h\longmapsto \zeta^h h^\gamma,
\qquad
\zeta\in\mathcal Z_1\times\cdots\times\mathcal Z_4,
\quad 0\le\gamma_\ell\le D,
\tag{13}
\]

are linearly independent on $H$. One can also see this directly: in each coordinate the corresponding matrix is, up to invertible triangular basis changes, the transpose of Hermite evaluation at distinct nonzero nodes. A polynomial of degree below $L_\ell$ whose first $D+1$ Taylor coefficients vanish at every node is zero. Taking tensor products proves the four-dimensional assertion.

For each fixed $d\in[-1/2,1/2]^4$, translation $P(h)\mapsto P(d+h)$ preserves polynomial independence. Therefore the matrix with columns

\[
\bigl(\zeta_g^hP_{g,j}(d+h)\bigr)_{h\in H}
\tag{14}
\]

has full column rank. Its least singular value is continuous and positive on this compact $d$-cube, hence has a positive uniform lower bound. Equation (11) preserves that bound at all sufficiently large ranks after the column factors $t^{d_{g,j}}$ are removed.

Multiplying the columns back by $t^{d_{g,j}}$ loses at most $n^D$. Multiplying each group by $e^{nF_g(a_N/n)}$, applying the lower singular-value bound, and using equivalence of the finitely many vector norms proves (6). The compact rounding cube is the reason the estimate holds through every integer rank without selecting a rounding subsequence.

This argument produces a controlled polynomial jet from actual analytic amplitude functions. It strengthens an assumption of nonzero amplitude at the central charge, but does not produce a nonzero amplitude space from a completely canceled group.

## Collision of physical multiplier vectors

Suppose the action functions are analytic on a connected charge neighborhood $U$. If two physical multiplier maps agree identically there, then

\[
e^{\partial_\ell F_g}=e^{\partial_\ell F_{g'}}
\quad(1\le\ell\le4)
\]

implies

\[
F_g(\beta)-F_{g'}(\beta)
=2\pi i\,m\cdot\beta+C,
\qquad m\in\mathbb Z^4,\quad C\in\mathbb C.
\tag{15}
\]

Each continuous derivative difference takes values in the discrete set $2\pi i\mathbb Z$, and is therefore constant. Integration gives (15). At an exact lattice charge $a$,

\[
e^{nF_g(a/n)}=e^{nC}e^{nF_{g'}(a/n)},
\tag{16}
\]

because $e^{2\pi i m\cdot a}=1$. These contributions belong to one coherent amplitude space; a logarithm lift is not a distinct interpolation node.

After identically equal multiplier maps are grouped, each remaining pair coincides only on a closed real-analytic set with empty interior. Their finite union is nowhere dense. Therefore the coefficient theorem can be used at nearby fixed centers outside that union. If its target rate is continuous, (1) transfers the resulting lower bound back to every collision point. No uniform inverse-Hermite bound at the collision, growing charge shift, or special caustic normal form is needed for this lower-bound transfer.

The completeness and error hypotheses must hold at those nearby fixed centers through all sufficiently large ranks. A dense set of rank subsequences is insufficient. If the expansion is known only away from the collision set, its upper-rate control at the collision remains a separate task.

## Exact cancellation still allowed

Equation (15) leaves a real obstruction when the analytic amplitudes are dependent. For example, the two terms with the same constant amplitude and actions differing by $i\pi$ have combined coefficient $1+e^{i\pi N^2}=1+(-1)^N$. It vanishes at every odd rank and is invisible to every charge-shift detector.

This can occur in an auxiliary sequence with real integer coefficients, the physical support cone, and vacuum one:

\[
F_N(X)=1+
[1+(-1)^N]
(x_1x_2x_3y)^n
\prod_{\ell=1}^4(1+X_\ell)^n,
\qquad X=(x_1,x_2,x_3,y).
\tag{17}
\]

At a fixed $\alpha\in(1,2)^4$, the lower window rate is zero because every odd-rank window is empty. The upper window rate is

\[
\sum_{\ell=1}^4
\bigl[-(\alpha_\ell-1)\log(\alpha_\ell-1)
-(2-\alpha_\ell)\log(2-\alpha_\ell)\bigr]>0,
\tag{18}
\]

by the elementary binomial asymptotic on even ranks. This is not an index counterexample. It shows why integrality, a vacuum, cone support, and individually large coherent branches do not establish the required all-rank lower rate. In (6), the exactly assembled coefficient-vector norm $M_N$ is zero on the obstructing subsequence.

## Exact gauge-center assembly

One physically present source of identical multiplier vectors can be handled without asymptotics. Let

\[
z_N=e^{2\pi i/N}\mathbf1_N\in SU(N).
\]

For every integer $k$, every fugacity in the legal chamber, and every $U\in SU(N)$,

\[
\operatorname{Tr}(z_N^kU)^m
\operatorname{Tr}(z_N^kU)^{-m}
=\operatorname{Tr}U^m\operatorname{Tr}U^{-m}.
\tag{19}
\]

The full original integrand, including its SU subtraction, is invariant under $U\mapsto z_N^kU$, and Haar measure is preserved. If a measurable gauge region $A$ has disjoint center translates $z_N^kA$, then its exact signed contribution satisfies

\[
\int_{\bigcup_{k\in K}z_N^kA}dU\,
\exp\!\left[\sum_{m\ge1}\frac{f_m}{m}\chi_m(U)\right]
=|K|\int_A dU\,
\exp\!\left[\sum_{m\ge1}\frac{f_m}{m}\chi_m(U)\right].
\tag{20}
\]

The same identity holds after the complete original four-variable Cauchy extraction. For an orbit of regions with a stabilizer, use the number of distinct translates in place of $|K|$. Center-related gauge pieces therefore add with a positive integer multiplicity. Their common fugacity dependence does not produce an alternating-rank cancellation.

This exact fact only concerns the complete center orbit. Different gauge shapes, different residue sectors, and the complementary gauge region remain in the integral and may cancel that orbit. Equation (20) is not a lower bound for the full coefficient, and it does not justify treating a large center orbit as the entire coherent group.

## Consequence for the research target

The analytic-amplitude theorem reduces one finite-density noncancellation obligation: a group whose leading value cancels can still be detected from its actual charge dependence, at a polynomial cost. The dense-center theorem removes separate lower-bound work at isolated multiplier collisions and interior phase interfaces once the adjacent dense set has a continuous target lower rate. Gauge-center degeneracy is exactly constructive within its orbit.

The companion [positivity obstruction](noncancellation-anchor.md) proves that no global fugacity-character twist makes all original coefficients nonnegative, using seven rank-uniform exact coefficients. It rules out a positivity shortcut but does not locate an interior entropy discrepancy.

No complete analytic coefficient expansion of the form (4), no matching remainder estimate at finite intensive dressed charges, and no target-size amplitude norm $M_N$ have been obtained for the full index in this batch. In particular, the benchmark $\alpha_*=(5,3,3,0)$ has no new lower bound here. The remaining substantive target is a nonzero, fully assembled physical amplitude space with its full complementary contribution controlled; the interpolating algebra alone cannot supply it.

## Source

The current [entry](../ENTRY.md), [authoritative input](../input/81-n4-sym-index-dressed-entropy.md), and [report](../output/report.md) were read before this continuation. The pinned old note [quantitative-core-coefficient.md](../../n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md), read at fa83ee2, gives the high-density two-neighbor cosine mechanism. The pinned cache's [eleventh continuation](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/output/eleventh-continuation.md) and its linked charge-stencil proof supply the earlier exact multivariate and finite-Hermite detector. The present note derives (1), the analytic-germ lower estimate (6), its collision transfer, and the center-orbit identity from the stated definitions. No numerical computation, old-file modification, or independently commissioned review was performed.
