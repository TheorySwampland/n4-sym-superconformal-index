# The coherent original Bethe complement

Date: 2026-10-28. Fifteenth analytic batch, starting from `e8f2f40`. Status: a complete proper-target trace for the original supporting index, with an all-rank physical pole theorem and a quantified limitation of target-average modulus estimates. The signed rate of the whole nonstandard trace remains unresolved. New derivations await independent review.

The original primitive annular period can now be transferred to the complete proper generic Bethe fiber. The transfer retains every intermediate pole: residues belonging to a different coordinate cancel in that coordinate's full period difference, while the matching residues form complete proper partial traces. A new source-order inequality controls all physical and base ends, including wrapped contact chains and the omitted anchor coordinate.

This identifies the actual original complementary current with the nonstandard part of one complete holomorphic trace. It does not estimate that signed trace by the number of its roots, by the absence of finite-target poles, or by the already evaluated standard determinant. A separate fixed-domain theorem shows that enlarging the auxiliary target average removes artificial small-radius costs but preserves the original above-$P_0$ variation obstruction.

## Exact original trace

Retain the common supporting sequence and all original normalizations of [the standard theorem](soft-regulator-pressure.md). Write
\[
d=N-1,\qquad z_N=1,\qquad
c_N=\frac{\mathcal I_1^d}{N!},\qquad
T_i\mathcal W_N=A_i\mathcal W_N,
\qquad T_jA_i=A_i.
\]
The additional common phase selection excludes flavour torsion of order at most $2N$. It removes only finitely many points from the existing positive-measure allowed set and changes none of the previous quantitative source or determinant estimates. An irrational remaining displacement is sufficient.

For a generic auxiliary target $\boldsymbol\kappa$ near $\mathbf1$, use the pole-free source
\[
Z_{\boldsymbol\kappa}
=\mathcal W_N\prod_i
\frac{\theta_p(z_i/\kappa_i)}{\theta_p(z_i)},\qquad
f_i=1-\kappa_iA_i.
\tag{1}
\]
The complete proper generic-fiber trace is
\[
\boxed{
\mathcal T_N(\boldsymbol\kappa)
=c_N\sum_{A(\mathbf z)=\boldsymbol\kappa^{-1}}
\frac{Z_{\boldsymbol\kappa}(\mathbf z)}
{\det_{i,j}[z_j\partial_{z_j}f_i](\mathbf z)}.}
\tag{2}
\]
Every sheet is included. The sum uses the original ordered quotient coordinates and the original prefactor, with no additional Weyl, center, cover, or multiplicity normalization.

The [primitive transfer](../tmp/primitive-bethe-trace.md) gives
\[
\boxed{J_N(\boldsymbol\kappa)=\mathcal T_N(\boldsymbol\kappa),
\qquad I_N=\mathcal T_N(\mathbf1).}
\tag{3}
\]
Here $J_N$ is the complete compensated physical period. Both sides extend holomorphically across every finite nonzero target. The physical value in (3) is the proper trace limit, including every continuous or excess fiber; it is not an isolated-root formula applied to such a fiber.

The isolated standard branches are holomorphic on their actual local target charts and retain their established values $\mathcal B_H$ at the center. Consequently the actual geometric remainder from the preceding batch is
\[
\boxed{
\mathfrak R_N
=\left[
\mathcal T_N(\boldsymbol\kappa)
-\sum_H\widetilde{\mathcal B}_H(\boldsymbol\kappa)
\right]_{\boldsymbol\kappa=\mathbf1},
\qquad I_N=\sum_H\mathcal B_H+\mathfrak R_N.}
\tag{4}
\]
The earlier original side, deleted-corner, proper-face, base, and transport currents have been assembled through the complete transfer in (3). No individual cap has been declared small or zero. In particular, the different integer-cover representative still has its assigned basic cap $-b_N$ with rate $P_0$.

## A holomorphic whole-fiber source

The [coherent trace proof](../tmp/coherent-bethe-trace.md) replaces the auxiliary target in the theta section by the actual Bethe map:
\[
\boxed{
G_N(\mathbf z)
=\mathcal W_N(\mathbf z)
\prod_i\frac{\theta_p(z_iA_i(\mathbf z))}{\theta_p(z_i)}.}
\tag{5}
\]
Then $T_iG_N=G_N$ exactly. On $A_i=\kappa_i^{-1}$ it equals the source in (1). The anchor vector factor
\[
[\Gamma_e(z_i)\Gamma_e(z_i^{-1})]^{-1}
=-z_i^{-1}\theta_p(z_i)^2
\]
supplies the required zero for every theta division.

The complete source top form is regular over finite targets for a stronger reason than this coordinate cancellation. At a contact component, choose convenient lifts with particle centers $b\,a^{k_i}$, where $a=e^{2\pi i\alpha}$, and local deviations $t_i$. The full gamma divisor is
\[
\mathcal W_N\sim
\frac{\prod_{k_i=k_j}(t_i-t_j)^2}
{\prod_{|k_i-k_j|=2}(t_i-t_j)}.
\tag{6}
\]
All omitted factors are holomorphic units. The torsion exclusion makes the integer site labels consistent and prevents additional contacts.

For a diagonal subset $C$, let $n_k$ be its site multiplicities and put
\[
Q(C)=\frac12\sum_k(n_k-n_{k+2})^2,
\qquad E_j(C)=\sum_k n_kn_{k+j}.
\]
After the diagonal blowup, the top form $\mathcal W_N/\prod_i\theta_p(z_i)$ has logarithmic discrepancy
\[
b_C=
\begin{cases}
Q(C)-1,&N\notin C,\\
Q(C)-n_0,&N\in C.
\end{cases}
\tag{7}
\]
The anchored correction is essential: there are $n_0-1$ divided vector factors in that subset. Both cases in (7) are nonnegative.

Every zero-cost divisor is a pure-parity scalar-chain profile. Its Bethe valuation $p_{C,i}=\operatorname{ord}_C A_i$ satisfies
\[
\sum_i k_i p_{C,i}=2E_1(C)-2E_2(C)<0.
\tag{8}
\]
Positive combinations of these logarithmic-pole divisors therefore cannot have all Bethe targets finite and nonzero. Every finite-target exceptional valuation acquires positive logarithmic discrepancy. Thus on a proper graph resolution $f:Y\to(\mathbb P^1)^d$,
\[
\boxed{c_NG_N\,d\mu
\text{ is holomorphic on }f^{-1}((\mathbb C^*)^d).}
\tag{9}
\]

Its proper pushforward is a holomorphic top form on the complete finite target torus. On a regular fiber its coefficient is the ordinary Jacobian trace; this proves the extension of (2) across collisions, continuous fibers, and finite-target base ends. Individual divergent residues are never separately continued through such a collision.

The dynamic theta function in (5) can have essential singularities at target zero or infinity. No global residue theorem discards those ends. The original-band transfer instead uses the stronger carried statement below for the fixed source (1).

## Every carried physical end

On the actual physical sequence,
\[
\gamma=\frac{\operatorname{Im}\alpha}{\operatorname{Im}\tau}
=\frac1{2Q},\qquad 0<\gamma<\frac12.
\]
Let $\ell_i$ be the exact period carry putting the convenient contact lift in the single primitive band. For each unanchored component there are $s_i\in[0,1]$ with $\ell_i-s_i=-\gamma k_i-b$, where $b$ is common to that component. In the anchored component the original seam displacement is smaller than the $1/(2Q)$ height grid, so one can take
\[
\ell_i-s_i=-\gamma k_i,\qquad s_N=0.
\tag{10}
\]

For a divisorial valuation $p_i=\operatorname{ord}A_i$, the carry changes the source order by $\sum_i\ell_i p_i$. At a generic target, the original denominators contribute $\sum_{i<N}(-p_i)_+$. Consequently
\[
\sum_i\ell_i p_i+\sum_{i<N}(-p_i)_+
\ge-\gamma\sum_i k_i p_i.
\tag{11}
\]
This includes the omitted anchor rather than inserting a fictitious extra denominator.

Put $Q_1(C)=\sum_k(n_k-n_{k+1})^2$. The exact identity
\[
Q(C)-\gamma\,[2E_1(C)-2E_2(C)]
=(1-2\gamma)Q(C)+\gamma Q_1(C)
\tag{12}
\]
now controls mixed and wrapped profiles. Off the anchor, $Q\ge1$ and $Q_1\ge2$; at the anchor, $Q\ge n_0$ and $Q_1\ge2n_0$. Simultaneous equality is possible only for a singleton, which is not a boundary divisor. Thus every genuine boundary has strictly positive carried logarithmic discrepancy after (11). The same conclusion holds for every combined exceptional valuation, by summing the positive inequalities and retaining extra discrepancy. Integrality then makes its top-form order nonnegative.

The resulting theorem is
\[
\boxed{
\frac{Z_{\boldsymbol\kappa}}{f_1\cdots f_d}\,d\mu
\text{ has no additional physical, base, or target-end pole
on the resolved actual band at a generic target}.}
\tag{13}
\]
Only its strict actual target divisors remain. A finite target value constant on an exceptional divisor is excluded from the generic step and included later by proper holomorphic continuation.

## Transfer of the whole primitive cube

Equation (13) makes ordinary one-dimensional residue integration available at each actual annular coordinate, provided every pole is retained. The distinction between matching and other denominators supplies the coherent cancellation.

At the $z_i$ step, a residue from $f_j=0$ with $j\ne i$ obeys
\[
T_j Z_{\boldsymbol\kappa}
=\kappa_jA_jZ_{\boldsymbol\kappa}
=Z_{\boldsymbol\kappa}
\quad\text{on }f_j=0.
\]
Its complete pole set in the $z_i$ band and its residue Jacobian are unchanged under $T_j$. The remaining full corner difference in coordinate $j$ therefore cancels this contribution exactly. A residue from $f_i$ is instead invariant under $T_i$ and descends to the quotient elliptic coordinate already integrated.

Every resulting partial fiber is kept whole. The required combined maps $(A_1,\ldots,A_i,[z_{i+1}],\ldots,[z_d])$ to $(\mathbb P^1)^i\times E^{d-i}$ are proper and dominant; brackets denote elliptic points, not globally defined multiplicative functions. Putting the first $i$ particles at distinct small displacements from the anchor scalar pole gives $A_j=c_j/t_j$ with regular nonzero $c_j$, a diagonally singular gauge derivative, and bounded cross derivatives. Generic partial fibers are therefore generically finite over the remaining gauge-coordinate base. Proper pushforward combines their projection ramification and period-boundary crossings without leaving an unassigned selected sheet.

Repeat the same cancellation on each successive compact partial curve. Generic target intersections are smooth on the resolution and transverse to its boundary, so adjunction gives no extra physical end in any partial residue. Perform the cancellation as an identity of complete period-covariant meromorphic residue currents before separately integrating collision terms. The common target-area prescription is linear and period-equivariant; no asymmetric boundary-value term is introduced.

After the final coordinate, exactly the complete fiber in (2) remains, with the original ordered residue orientation. One may start at small nonzero targets where every original corner denominator is a unit, and then use holomorphy of both complete periods on $(\mathbb C^*)^d$. Joint target/gauge absolute integrability and the same continuation recover the centered original average through its auxiliary crossings. This proves (3).

The previously exhibited normal-ray counterexample for a selected sheet is consistent with this argument. The present calculation never contracts one sheet while omitting its regular seam: it integrates the complete partial cover and keeps the full remaining cubical difference that cancels the other denominator.

## A fixed average and its unavoidable source cost

The [fixed-domain calculation](../tmp/coherent-standard-cap.md) allows independent disks $|\kappa_i-1|<r_i<1/4$, with
\[
\sum_i\log(1/r_i)=o(N^2).
\]
For the complete original weighted period-and-proper-face variation it proves
\[
\boxed{
\operatorname{TV}_N
\le\mathfrak V_N^{\rm face}(\mathbf r)
\le\operatorname{TV}_N
\prod_i(1+2r_i)(5+4/r_i).}
\tag{14}
\]
Thus fixed or moderately anisotropic domains remove the artificial tiny-target cost. Their complete absolute variation has exactly the original gauge-variation quadratic rates.

The compensated complete-corner variation likewise satisfies $\mathfrak V_N^\theta\ge\operatorname{TV}_N$. Simultaneous Cauchy row subtraction cancels every apparent anchor denominator and gives a finite all-mode upper bound. A direct Jensen certificate on the supporting family yields
\[
\boxed{\liminf_N N^{-2}\log\operatorname{TV}_N
>\frac7{120}>P_0.}
\tag{15}
\]
This conservative certificate is not claimed to improve the earlier $29/400$ variation witness. Its use is to make the obstruction for the new fixed-domain estimator explicit. It lower-bounds neither the signed index nor the signed remainder.

The [exact signed-average kernel](../tmp/signed-target-average.md) explains the radius conversion without root tracking. For $A\ne0$, let $b=A^{-1}-1$. Then
\[
\left\langle
\frac{\theta_p(z/\kappa)}{\theta_p(z)(1-\kappa A)}
\right\rangle_{D(1,r)}
=\frac1{1-A}
-\frac{\theta_p(zA)}{A\theta_p(z)}
\left(\frac1b-\frac{\bar b}{r^2}\right)
\mathbf1_{\{|b|<r\}}.
\tag{16}
\]
The singular terms are combined at $A=1$. The correction is supported away from target zero and infinity. Every nonempty-subset correction to the full carrier is periodic in at least one gauge coordinate and disappears in the complete signed corner difference. This retains every crossed target group; it does not make their absolute masses small.

## Remaining signed pressure

The coherent trace has a useful norm identity with no explicit inverse Jacobian. If $K$ is a compact finite-target domain and $D_N^{\rm map}$ is the ordinary map degree, then
\[
\int_K|\mathcal T_N(\mathbf a^{-1})|^2\,d\lambda_{\mathbf a}
\le D_N^{\rm map}
\int_{f^{-1}(K)}|c_NG_N\,d\mu|^2_{\rm can},
\tag{17}
\]
with $K$ expressed in the $\mathbf a=A$ target coordinates and the corresponding logarithmic volume convention. The squared Jacobian cancels the real change-of-variables Jacobian. The map degree has subquadratic logarithm. The complete source integral on the right is finite, but its required large-rank pressure has not been proved. Equation (17) is not a source-action theorem.

Equation (4) is now an actual whole-trace expression for the original remainder. A selected continuous curve contributes separately only after a complete proper packet is isolated, including all nearby roots at its electric, vector, and intersecting-component ends. An irreducible component meeting another component is not automatically such a packet. The zero-mode and nearby-pencil routes address that separate grouping problem.

The full nonstandard trace still includes every ordinary nonstandard root and every completed continuous or excess fiber outside those controlled packets. Its signed rate remains unknown. The complete isolated standard sum retains rate $P_0$; no estimate above turns that standard rate into an original-index lower bound. The independent fourth-charge extraction and the universal entropy equality remain unresolved.
