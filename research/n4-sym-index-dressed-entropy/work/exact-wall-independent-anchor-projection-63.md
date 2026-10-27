# Exact-wall independent-anchor projection

Batch 63. Baseline: `8597c34`.

Independent auxiliary anchors give a bounded projection of every complete seeded residue path to its unmarked internal flags and actual separated center-circle integrals. All anchor branches, kernel powers, center derivatives, and inherited representative shifts are retained. The projection has coefficient norm \(\exp[O(N\log N)]\).

There is an exact signed consequence: after this allowed anchor averaging, the sector in which **every terminal forest component is divisor-neutral** vanishes. In particular each neutral seedless terminal path has zero average. This is a statement about a precisely specified sector of an exact representation of the full index, not pointwise vanishing of that sector at a fixed common anchor.

General seeded forests remain. The all-singleton seeded forest still contains the original full-dimensional integral, so the projection alone does not bound the full index.

## Independent anchor circle

Keep the full physical wall pair, torsion group, and Cartan factor:

\[
 W(Rz)=W(z)=W(z^{-1}),\qquad
 R=p^{100},\qquad
 G=\{\pm p^k:0\le k<100\}\bmod R^{\mathbb Z},
 \qquad z_N=1.
 \tag{1}
\]

Let \(n=N-1\), \(\epsilon_i=i/N\), and use the original circles and annuli

\[
 C_i:\ |z_i|=P^{\epsilon_i},
 \qquad
 \mathcal B_i:\ P^{100+\epsilon_i}<|z_i|<P^{\epsilon_i},
 \qquad P=|p|.
 \tag{2}
\]

Introduce one independent anchor for each original integrated label, with

\[
 b_i\in D_i:\ |b_i|=P^{2+\epsilon_i},
 \qquad X_i=\Phi_R(z_i/b_i).
 \tag{3}
\]

Every \(D_i\) lies inside every \(\mathcal B_j\). No anchor belongs to \(G\), and distinct anchors never have ratio in \(G\), because their radial exponents differ by a nonzero number strictly between \(-1\) and \(1\). These assertions hold for every point of the anchor circles, not only generic phases.

The exact original period is

\[
 Z_N=
 \oint_{\prod_i\partial\mathcal B_i}
 F_N(z)\prod_i\Phi_R(z_i/b_i)\frac{dz_i}{2\pi iz_i},
 \quad F_N=\prod_{i<j}W(z_i/z_j),
 \qquad \mathcal I_{SU(N)}=\frac{C^n}{N!}Z_N.
 \tag{4}
\]

Each factor separately satisfies \((1-T_i)X_i=1\). Thus (4) is independent of every \(b_i\), and averaging it with normalized measure on \(\prod_iD_i\) leaves the physical index unchanged.

The complete [finite recursion](exact-wall-signed-period-recursion-60.md) works with these independent anchors. The lifted forest primitive and the bound

\[
 \deg Q_\gamma\le n,
 \qquad \|Q_\gamma\|_{\mathrm{coef},1}\le(16n)^n
 \tag{5}
\]

are unchanged: a component shift translates all of its original kernel variables by one, regardless of their anchors. Equation (5) is [the lifted-kernel theorem](exact-wall-lifted-kernel-norm-62.md). Use the empty product separately for \(N=1\).

## Actual component structure

Fix one complete geometric path \(\gamma\), including its full lifted polynomial and all original annular incidences. Its terminal forest has one component containing the fixed physical root. Every other component has one genuine kernel seed, labelled by an original kernel index \(s\). It contains the particle with that label.

A physical contraction multiplies a coordinate by an element of \(G\). Thus a component belongs either to the root coset \(G\) or to \(b_sG\). Distinct seeded components cannot merge through a physical pole because \(b_s/b_t\notin G\). Attaching later particles to an already seeded component does not create another seed.

Let \(S_\gamma\) be the set of seed labels. For each seeded component reroot its relative coordinates at its original seed particle. Its center is then \(s_A=z_s\), and its actual anchor residue is at

\[
 s_A=R^{\ell_s}b_s.
 \tag{6}
\]

The integer \(\ell_s\) is carried by the original path. It is not chosen afresh. The root component has center \(1\). Relative torsion sites and their extra period shifts are retained for every other particle.

This rerooting is an invertible logarithmic coordinate change. Physical poles internal to the component depend only on relative offsets; the seed kernel \(X_s\) depends only on the center. The induced internal cycle keeps the original flag orientation and order. It is not replaced by an unweighted collision sum.

All other kernels are holomorphic near that component's internal flag, uniformly over the anchor circles. Their arguments have a nonzero fractional radial separation of at least \(1/N\) from a kernel pole. Cross-component physical factors have the same separation from their divisor. Hence one can choose a small common neighborhood of each complete internal flag in which these factors are holomorphic for every center and anchor phase.

These facts justify the needed Fubini operations. Internal residues from different components commute because there is no cross-component pole in these neighborhoods. The center kernel pole commutes with the inherited internal residue after the rerooting because its divisor depends only on the center. This also covers components that acquire additional particles after their seed residue in the original elimination order.

## Unused-anchor projection

For \(k\ge0\), define the fixed Laurent moment

\[
 M_k(L)=
 \oint_{|v|=r}\Phi_R(v)^k\frac{dv}{2\pi iv},
 \qquad |R|^{L+1}<r<|R|^L.
 \tag{7}
\]

It is independent of \(r\) within the indicated annulus. If an anchor label \(i\notin S_\gamma\) does not seed a component, it occurs only as the denominator of its original kernel variable. Consequently

\[
 \boxed{
 \oint_{b_i\in D_i}\Phi_R(z_i/b_i)^k\frac{db_i}{2\pi ib_i}
 =M_k(L_{\gamma,i}).
 }
 \tag{8}
\]

The chamber integer \(L_{\gamma,i}\) is fixed by the actual terminal representative and center circle. The radial separation above makes it constant in all internal offsets near the flag and in all remaining center phases. Thus every positive-order local derivative of the left side is zero. All unused-anchor kernel jets disappear exactly, including those created by previous high-order physical residues.

The identity is applied monomial by monomial to the actual \(Q_\gamma\). There is no positivity assumption. In particular,

\[
 M_0(L)=1,\qquad M_1(L)=-L,
 \qquad
 M_k(L)=\oint_{|v|=P^{50}}
 [\Phi_R(v)-L]^k\frac{dv}{2\pi iv}.
 \tag{9}
\]

The last formula also makes the moment bound independent of how close the original chamber radius was to its boundary.

## Seed projection and restored center

After the unused anchors have been averaged, only the seed kernels remain. For a seed label \(s\), separate one monomial \(X_s^k\). All remaining dependence on \(b_s\) is through the center relation (6); the physical amplitude and other seed kernels are independent of \(b_s\) when the center is held fixed.

For any such amplitude \(A\), the exact center identity is

\[
 \boxed{
 \oint_{b_s\in D_s}
 \operatorname{Res}_{s_A=R^{\ell_s}b_s}
 \left[A(s_A)\Phi_R(s_A/b_s)^k\frac{ds_A}{s_A}\right]
 \frac{db_s}{2\pi ib_s}
 =c_{k,\ell_s}
 \oint_{R^{\ell_s}D_s}A(s_A)\frac{ds_A}{2\pi is_A},
 }
 \tag{10}
\]

where

\[
 c_{k,\ell}=
 \operatorname{Res}_{t=0}[\Phi_R(e^t)-\ell]^kdt,
 \qquad c_{0,\ell}=0,\qquad c_{1,\ell}=1.
 \tag{11}
\]

To prove (10), use \(s_A=R^{\ell_s}b_se^t\) and expand \(A\) in logarithmic derivatives. Every term involving a positive derivative of \(A\) integrates to zero on its closed center circle. Equivalently, the center integral of \(A(R^{\ell_s}b_se^t)\) is constant for small \(t\) because the actual center circles avoid all remaining poles. The residue therefore selects only (11). This includes every high-order seed-kernel pole and every center derivative; none is discarded without integration.

The original seed lies inside its actual annulus for every anchor phase because its radial data are fixed. Thus (10) retains its positive Cauchy incidence. The internal coordinate change carries any orientation signs into the induced internal flag.

After every seed is projected, the remaining amplitude is purely physical. It is exactly \(R\)-periodic in each component center. Therefore \(R^{\ell_s}D_s\) becomes \(D_s\) by a change of variable, with all kernel-shift dependence already retained in (8) and (11). This step has no quasi-periodic inner-face defect.

## Bounded complete assembly

Write \(Q_\gamma=\sum_\alpha q_{\gamma,\alpha}\prod_iX_i^{\alpha_i}\). The scalar projection weight of the path is

\[
 \boxed{
 w_\gamma=
 \sum_\alpha q_{\gamma,\alpha}
 \prod_{i\notin S_\gamma}M_{\alpha_i}(L_{\gamma,i})
 \prod_{s\in S_\gamma}c_{\alpha_s,\ell_s}.
 }
 \tag{12}
\]

All internal physical factors remain inside the induced residue. The complete averaged path is exactly

\[
 \boxed{
 \mathbb A_{\mathbf b}\,\mathcal R_\gamma[F_NQ_\gamma]
 =w_\gamma
 \oint_{\prod_{s\in S_\gamma}D_s}
 \operatorname{Res}_{\prod_A\gamma_A}
 [F_N(s,t)\,dt_{\mathrm{internal}}]
 \prod_{s\in S_\gamma}\frac{ds}{2\pi is}.
 }
 \tag{13}
\]

Here \(\mathbb A_{\mathbf b}\) is normalized averaging over all independent anchor circles. The product of induced internal cycles is oriented by the original path; it is not an independently chosen product of cluster cycles. Formula (13) is a projection of every complete path, including seeded paths, so summing it over the full recursion retains all original incidences and the prefactor \(C^n/N!\).

The projection is bounded. On the fixed middle circle in (9), \(\Phi_R\) has a finite bound \(B_0\). On a fixed small logarithmic circle around zero, \(\Phi_R(e^t)\) has a finite bound \(B_1\). Cauchy's residue estimate and (9) imply, after increasing a fixed constant \(B\),

\[
 |M_k(L)|\le(B+|L|)^k,
 \qquad |c_{k,\ell}|\le(B+|\ell|)^k.
 \tag{14}
\]

The inherited forest has at most \(n\) edges. Its carried period shifts, and hence all \(|L_{\gamma,i}|\) and \(|\ell_s|\), are \(O(N)\) uniformly. Combining (5), (12), and (14),

\[
 \boxed{|w_\gamma|\le(16n)^n(B+B' N)^n
 =\exp[O(N\log N)].}
 \tag{15}
\]

The constants depend only on the fixed physical wall and the representative convention. The independent anchors add only a polynomial number of pole slots per step, so their geometric path count remains \(\exp[O(N\log N)]\). Equation (15) removes both the kernel polynomial and the anchor-center jet operation as separate quadratic-pressure costs. The unmarked internal rational residues and the actual center integrals remain visible.

## Exact averaged neutral-sector cancellation

Suppose every terminal forest component in (13), including the physical-root component, has divisor-neutral occupation. The component's physical internal residue selects one internal Taylor degree and has no physical linear regular term. Since the projected insertion in (13) is constant, a single neutral root component already has zero internal residue.

For several neutral components, use the exact [neutral-block matching identity](exact-wall-neutral-block-matching-62.md) with this constant insertion. No unmatched derivative can survive. If the number of components is odd, the result is zero. If it is even, every surviving term is a perfect matching, with covariance factors

\[
 \mathcal B_{AB}(s_A/s_B)=
 -\sum_{i,j}\ell_{Ai}\ell_{Bj}
 D^2\log W\!\left((s_A/s_B)(g_{Ai}/g_{Bj})\right).
 \tag{16}
\]

The exact collapsed physical orbit factors are constants, so they do not alter the center integrations. Every matching edge has at least one integrated center, since only the physical-root center is fixed. For that endpoint,

\[
 \oint_{D_A}\mathcal B_{AB}(s_A/s_B)
 \frac{ds_A}{2\pi is_A}=0.
 \tag{17}
\]

This is the period of the derivative of the single-valued meromorphic function \(D\log W\). The separated center radii avoid every pole. Each matching uses a center only once, so no other factor depends on that endpoint. Therefore every perfect-matching contribution also vanishes.

We obtain the exact complete-sector statement

\[
 \boxed{
 \mathbb A_{\mathbf b}
 \mathcal I_N^{\text{every forest component neutral}}=0.
 }
 \tag{18}
\]

In fact each projected path in this sector is zero, before summing its inherited sign. This includes all seeded components in that sector, not only the seedless \(G\) component. It does not say that the sector at one fixed common anchor is zero, or that a state with one nonneutral component is covered by (18).

## Rank-two normalization and remaining sector

The projection preserves the full rank-two anchor constant. The seeded branch is \(W(b_1)\); its average is

\[
 \oint_{D_1}W(s)\frac{ds}{2\pi is}=Z_2,
 \tag{19}
\]

because \(D_1\) lies in the original physical pole-free chamber. Here the seed weight is \(c_{1,\ell}=1\). The physical factor \(C/2\) is retained. The physical pole branches average to zero: their unused-anchor moment is \(M_1(0)=0\). Thus the rank-two elliptic constant from [the off-orbit analysis](exact-wall-off-orbit-anchor-62.md) is preserved as an actual center-circle integral, not set to zero.

At general rank the all-singleton seeded forest likewise leaves the full physical center integral. It is outside the neutral sector because a singleton is not divisor-neutral. Consequently (13) is not, by itself, a reduction of the dimension of every contribution or a full-index estimate.

Mixed forests with nonneutral components, primitive internal rational flags in those components, and their coupling to neutral components remain. The bounded projection (15) and exact neutral cancellation (18) isolate those requirements without an omitted anchor block or a new contour-incidence assumption. No heavy computation or finite-rank numerical test is used.
