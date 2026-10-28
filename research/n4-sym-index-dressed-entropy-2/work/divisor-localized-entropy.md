# Local transfer of the complete scalar-divisor channel

Date: 2026-10-28. Ninth analytic batch. Status: exact finite signed transport and evaluated local and complete Gaussian error, awaiting independent review. No new original-index entropy value, equality region, or counterexample is proved. All derivative modes, gauge invariants, Koszul annihilator terms, and scalar-torsion corrections remain.

The original physical divisor \(E=\operatorname{Tr}(X^2Y)\) admits a controlled local transport at both previously unresolved test charges. The transported object is a finite signed sum of coefficients of its complete derived channel. At the small-charge test its discarded error has local and full Gaussian rate below \(5/12\), with Gaussian strength \(\kappa\ge2048\). At the benchmark its error has local rate below \(6.071\) and full Gaussian rate below \(6.072\), with \(\kappa\ge256\). Each cap is strictly below the corresponding gravitational target.

The benchmark construction uses the global positive fine grading of the actual cohomology. It can cross the plane \(a_1=a_3\): the omitted fine-zero contribution cancels at every intermediate point of the completed telescope and survives only at its two endpoints. A physical half-space restriction would obstruct that particular transport. No individual intermediate term is replaced by an unsigned count or by the full-index rational multiplier.

The signed sum that remains is not evaluated. These results preserve the original local equality tests while replacing them by a concrete finite segment of one actual divisor channel. They do not infer pointwise channel entropy from the earlier global norm equivalence.

## Actual complete channel

Use the original finite relative complex and its cohomology \(H_N\), with

\[
c_N(a)=\operatorname{sdim}(H_N)_a,
\qquad j(a)=2(a_1+a_2+a_3)+3a_4.
\tag{1}
\]

The complete construction is recorded in [signed-cohomology-complex.md](signed-cohomology-complex.md). Let \(J_N\subset H_N\) be one of the actual collision/normal ideals specified below. The full odd operators of [scalar-divisor-spectral-bound.md](scalar-divisor-spectral-bound.md) preserve this ideal and satisfy

\[
\delta^2=\mathsf h^2=0,
\qquad \{\delta,\mathsf h\}=\nu,
\qquad \nu=n_1+n_3.
\tag{2}
\]

Here \(\delta\) lowers the second electric charge by one and \(\mathsf h\) raises it by one. Both include the complete derivative-current action. In a fine degree with second derivative count \(s\),

\[
\nu=a_1+a_3-2s\ge |a_1-a_3|.
\tag{3}
\]

Put

\[
J_N^+=(J_N)_{\nu>0},
\qquad K_N=\ker(\delta:J_N^+\to J_N^+),
\qquad F_N=\operatorname{sch}J_N^+.
\]

This is the full fine-positive part, including both physical half-spaces. Equation (2) gives

\[
F_N=(1-x_2)\operatorname{sch}K_N.
\tag{4}
\]

The omitted part \((J_N)_{\nu=0}\) is supported on the plane \(a_1=a_3\). It is not declared subquadratic on that plane.

The closed even scalars

\[
g=\operatorname{Tr}X^2,\qquad E=\operatorname{Tr}(X^2Y)
\]

have weights \(x_1^2\) and \(x_1^2x_2\). They are \(\delta\)-closed and preserve \(K_N\). Define their complete Koszul complexes on \(K_N\) by

\[
\mathbf D_w(K_N)=
\bigl(K_N\otimes\Lambda(\varepsilon_w),
\quad d(\varepsilon_w k)=wk\bigr),
\qquad w\in\{g,E\}.
\tag{5}
\]

Their homology includes both \(K_N/wK_N\) and \(\varepsilon_w\operatorname{Ann}_{K_N}(w)\). Write

\[
A_N=\operatorname{sch}\mathbf D_E(K_N),
\qquad G_N=\operatorname{sch}\mathbf D_g(K_N).
\]

Then the exact finite-graded identities are

\[
A_N=\frac{1-x_1^2x_2}{1-x_2}F_N,
\qquad G_N=\frac{1-x_1^2}{1-x_2}F_N,
\qquad F_N=A_N-x_2G_N.
\tag{6}
\]

These are the same complete derived channels used in [scalar-divisor-signed-entropy.md](scalar-divisor-signed-entropy.md). The unsaturated scalar-torsion terms have not been removed. Every inverse geometric series in (6) is in the original positive completion.

## Finite signed transport

Put \(\mu=(2,1,0,0)\), \(z=x_1^2x_2\), and let \(L_N\) be a nonnegative integer. Define the actual transported channel

\[
\boxed{
B_N=(1-x_2)\sum_{r=0}^{L_N-1}z^r A_N
=(1-z^{L_N})F_N.}
\tag{7}
\]

For its coefficient array \(b_N(a)\), the first formula means

\[
b_N(a)=\sum_{r=0}^{L_N-1}
\bigl[A_N(a-r\mu)-A_N(a-r\mu-e_2)\bigr].
\tag{8}
\]

Every complete derived Euler coefficient is assembled before the finite signed sum in (8) is estimated. Its number of terms is \(O(N^2)\) below. Equation (7) is a polynomial identity, so it requires neither an infinite-inverse convergence assertion nor an Euler series on a discriminant complement.

Let \(d_N(a)=c_N(a)-F_N(a)\). This consists of the actual quotient \(H_N/J_N\) and the fine-zero part of \(J_N\). The entire original error is exactly

\[
\boxed{
c_N(a)-b_N(a)
=d_N(a)+c_N(a-L_N\mu)-d_N(a-L_N\mu).}
\tag{9}
\]

Only the original target and the terminal translated charge therefore require a quotient estimate. There is no sum of errors over the interior of the segment.

This also explains why crossing \(a_1=a_3\) is allowed. If the fine-zero series is denoted by \(Z_N\), its correction to the completed transport is \((1-z^{L_N})Z_N\). All intermediate translates of \(Z_N\) cancel algebraically. A modulus taken before this cancellation would lose precisely this fact.

## Complete signed facet estimate

The [charge-transport companion](divisor-charge-transport.md) evaluates a rank-uniform coefficient-norm tube of the full signed index. For \(0<\eta\le1\), set

\[
|x_1|=|x_3|=e^{-\eta},\qquad |p|=\frac1{16},
\qquad |x_2|=R(\eta)=\frac{\eta^2}{8192e^{14}}.
\tag{10}
\]

The original dependent fugacity is retained. The complete norm is bounded uniformly in \(N\), and

\[
\log R(\eta)^{-1}<24+2\log(1/\eta).
\tag{11}
\]

The derivation uses the input-pinned signed transposed Macdonald tube in [normalized-pieri.md](../../n4-sym-index-dressed-entropy/work/normalized-pieri.md), with explicit constants. It does not estimate a positive gauge-integrand majorant. Flavor permutation gives the same tube with any electric fugacity in the small position.

If \(\beta_\eta\) is the four-component vector of logarithmic inverse radii, (10) implies the local cap \(\beta_\eta\cdot\alpha'\) at a terminal center \(\alpha'\). It also gives the complete Gaussian cap

\[
\boxed{
\limsup_N G^{\mathrm{term}}_{N,\kappa}(\alpha')
\le \left[\beta_\eta\cdot\alpha'
+\frac{|\beta_\eta|_2^2}{4\kappa}\right]_+.}
\tag{12}
\]

The entire charge tail is bounded before completing the square. No cutoff in the fourth charge or in the Gaussian charge sum is used.

The fine-zero part requires a different estimate. Its ordinary cochain dimension is bounded by the complete one-color alphabet from [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md). Restricting the Gaussian to \(a_1=a_3\) costs \(\kappa(\alpha_1-\alpha_3)^2/2\). The same formula applies to the translated fine-zero plane. Both planes have negative rate at the Gaussian strengths used below. No signed tube bound is applied to an individual fine-zero coefficient on its plane.

## Small-charge transfer

Set

\[
b=\frac{544}{3375},\qquad
\alpha_\star=(1,b,b,0),\qquad
S_\star=\frac{8\pi\sqrt2}{75}.
\tag{13}
\]

Use the actual ideal \(J_N\) formed as in the collision/normal construction, now with

\[
M_{\mathrm{coll}}=\max\{1,\lfloor N/1024\rfloor\},
\qquad \dim\mathfrak l_\pi\le N^2/1024,
\qquad R_{\mathrm{normal}}=\lfloor N^2/1024\rfloor.
\tag{14}
\]

The [local-window companion](divisor-local-window-transfer.md) evaluates its complete discarded quotient at the physical-grade radius \(e^{-1/10}\), with normal marker \(1/4096\). The exact upper constant is

\[
\boxed{
C_\star=\frac{7065737}{17280000}<\frac5{12}.}
\tag{15}
\]

It applies at every translated center in (9), because the physical grade decreases along \(-\mu\). The full Gaussian quotient cap is \(C_\star+21/(400\kappa)<5/12\) for \(\kappa\ge16\). These are dimension estimates only for an actual discarded quotient; the complete signed remainder is retained.

Choose the longer terminal cut

\[
\delta=\eta=\frac1{128},\qquad
L_N=\left\lfloor
\left(b-\frac1{128}\right)N^2\right\rfloor
=\left\lfloor\frac{66257N^2}{432000}\right\rfloor.
\tag{16}
\]

Its terminal center is

\[
\alpha_\star'
=\left(1-2b+\frac1{64},\frac1{128},b,0\right).
\tag{17}
\]

Both centers are a fixed distance from \(a_1=a_3\). In fact the terminal difference is \(1-3b+1/64>1/2\). The two non-small electric coordinates have sum \(1-b+1/64<1\). At the tube (10),

\[
\log R(1/128)^{-1}=14+27\log2<33.
\]

Consequently the full signed terminal local cap is less than \(17/64\). Its chemical vector has squared norm less than \(1099\), so

\[
\boxed{
\frac{17}{64}+\frac{1099}{4\kappa}<\frac5{12},
\qquad \kappa\ge2048.}
\tag{18}
\]

For the fine-zero endpoint terms one may use the deliberately coarse complete cochain bound \(e^{13N^2}\) at physical-grade radius \(e^{-1}\). Both endpoint grades are below \(8/3\), both distances in the first-minus-third coordinate exceed \(1/2\), and hence their raw Gaussian cap is at most

\[
13+\frac83+\frac{21}{4\kappa}-\frac{\kappa}{8}<0
\qquad(\kappa\ge2048).
\tag{19}
\]

Combining (9), (15), and (18)–(19) proves

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N
L^{\,c-b}_{N,\epsilon}(\alpha_\star)
\le C_\star<\frac5{12}<S_\star,}
\tag{20}
\]

\[
\boxed{
\limsup_N G^{\,c-b}_{N,\kappa}(\alpha_\star)
<\frac5{12}<S_\star,
\qquad \kappa\ge2048.}
\tag{21}
\]

Here \(L^{c-b}\) and \(G^{c-b}\) use the original added-one definitions with the complete error coefficient array. All integer ranks are retained. The gravitational gap above \(5/12\) is greater than \(1/20\): the existing comparison \(S_\star>7/15\) already gives that strict inequality.

A shorter segment remains available. The companion's choice \(\delta=1/75\), \(L_N=\lfloor499N^2/3375\rfloor\), removes a longer terminal interval but has local error cap \(34/75\) and full Gaussian cap \(7/15\) for \(\kappa\ge32768\). The choice (16) trades a slightly longer retained segment for the smaller error threshold (20)–(21).

## Benchmark transfer through the plane

At the finite dressed benchmark, put

\[
\alpha_{\mathrm B}=(5,3,3,0),
\qquad S_{\mathrm B}=\frac{\pi\sqrt{15}}2.
\tag{22}
\]

Use the established actual ideal with collision cutoff \(N/14\), Levi color cutoff \(N^2/24\), and normal cutoff \(N^2/10\). Its complete quotient has local cap

\[
C_{\mathrm B}=\frac{27319}{4500}<6.071
\]

and full Gaussian cap \(C_{\mathrm B}+21/(121\kappa)\), by [macroscopic-collision-geometry.md](macroscopic-collision-geometry.md). These estimates also control the finite multiplier in (7): at the estimating radii its coefficient norm is bounded independently of \(L_N\).

For the same original divisor \(E=\operatorname{Tr}(X^2Y)\), choose

\[
L_N=\left\lfloor\frac{49N^2}{20}\right\rfloor,
\qquad
\alpha_{\mathrm B}'=
\left(\frac1{10},\frac{11}{20},3,0\right).
\tag{23}
\]

The inverse segment crosses \(a_1=a_3\), while both endpoints remain off that plane. The first electric charge is small at the terminal point. Permute the complete signed tube (10) accordingly and take \(\eta=1/20\). Then

\[
\beta_\eta\cdot\alpha_{\mathrm B}'
<3+\frac1{20}\left(\frac{11}{20}+3\right)
=\frac{1271}{400}.
\tag{24}
\]

The companion proves the full Gaussian terminal cap below \(21/4\) for \(\kappa\ge128\). Its unshifted and shifted fine-zero plane terms both have negative Gaussian rate. The quotient error is therefore the largest remaining error in (9). In particular,

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N
L^{\,c-b}_{N,\epsilon}(\alpha_{\mathrm B})
\le\frac{27319}{4500}<S_{\mathrm B},}
\tag{25}
\]

\[
\boxed{
\limsup_N G^{\,c-b}_{N,\kappa}(\alpha_{\mathrm B})
<6.072<S_{\mathrm B},
\qquad \kappa\ge256.}
\tag{26}
\]

Indeed \(C_{\mathrm B}<6.071\) and \(21/(121\cdot256)<1/1000\). The final gravitational comparison has a gap greater than \(11/1000\), using the existing rational lower bound for \(S_{\mathrm B}\).

This conclusion does not use an entropy value for the intermediate point \((3,2,3,0)\). That point was the stopping wall of the physical half-space construction. It is an interior point of the present signed telescope, whose fine-zero correction cancels before any estimate.

## Local equivalence and the remaining segment

For two coefficient arrays \(u_N,v_N\), an error with local upper rate at most \(E\) implies

\[
\boxed{
\max\{s_-^u,E\}=\max\{s_-^v,E\},
\qquad
\max\{s_+^u,E\}=\max\{s_+^v,E\}.}
\tag{27}
\]

This follows from the two triangle inequalities for their window norms, including the added one. The same assertion holds for each complete Gaussian rank limit, with its corresponding error cap. Equations (20)–(21) and (25)–(26) therefore preserve both original equality tests at their gravitational targets. They are local transfers above controlled thresholds, not global pressure comparisons.

The local-window companion also gives a complementary direct transport along the second electric direction. On

\[
\mathcal S_{128}
=\{(1,t,b,0):1/128\le t\le b\},
\]

the actual arrays \(F_N,A_N,G_N\) agree, above error threshold \(5/12\), with the full-index arrays

\[
I_N,\qquad
\frac{1-x_1^2x_2}{1-x_2}I_N,\qquad
\frac{1-x_1^2}{1-x_2}I_N,
\tag{28}
\]

respectively. This holds for both local rates and complete Gaussian rank limits, the latter for \(\kappa\ge16\). The exceptional fine-zero correction is controlled throughout the Gaussian tail.

Let \(\sigma_\pm^I(\mathcal S_{128})\) denote the original window prescription applied to a shrinking neighborhood of this compact segment, and let \(\sigma_\pm^{\rm pair}\) use the sum of the two completed channel absolute values. The finite recurrences and the controlled terminal band give

\[
\boxed{
\max\{5/12,\sigma_\pm^{\rm pair}(\mathcal S_{128})\}
=\max\{5/12,\sigma_\pm^I(\mathcal S_{128})\}.}
\tag{29}
\]

There is also a complete Gaussian endpoint-to-segment comparison with threshold \(5/12\) for \(\kappa\ge2048\). Neither assertion contracts the segment to its upper endpoint, and no supremum is interchanged with a lower rank limit.

The finite-transport identity provides a general way to make its terminal error small. With the original \(\mu=(2,1,0,0)\), continue toward whichever of the first two electric facets is reached first. For a fixed asymmetric zero-spin target and a small terminal electric charge \(\delta>0\), the signed tube gives a terminal cap \(O_\alpha(\delta\log(1/\delta))\). The target and endpoint must remain off \(a_1=a_3\); sufficiently small fixed choices of \(\delta\) provide this. The positive fine sector, rather than a physical half-space, allows any interior crossing to cancel as in (7).

The collision and normal cutoff fractions can independently be chosen smaller to make the discarded quotient error arbitrarily small at a fixed bounded charge. Every choice is fixed before the rank limit. This gives arbitrarily accurate finite signed transport at asymmetric zero-spin centers, while leaving its retained amplitude to be estimated.

No lower estimate for that amplitude, no enlarged original-index equality region, and no interior counterexample follows here. The new result is the controlled removal of the actual terminal and quotient errors at two previously uncontrolled densities, with the same original physical divisor and all derived endpoints retained.
