# A compensated theta period with exponential accuracy

Date: 2026-10-28. Fourteenth analytic batch. Status: an exact full-period regularization with no new pole divisor, an exponentially accurate pointwise bridge, and an exact centered-average original-index decomposition. Every original physical, base, side, proper-face, and transport current remains. No signed nonstandard pressure is evaluated. New derivations await independent review.

A dual theta section makes the gamma numerator independent of period lifts on a generic ordinary Bethe fiber. Its apparent coordinate poles are canceled exactly by the original anchor-pair vector zeros at equal nomes. Thus the construction introduces no new pole current. An exponentially small auxiliary twist changes the entire original physical period by a completed negative-rate error, while all standard branches stay in their actual analytic charts and keep their evaluated amplitude.

## Exact compensator and vector cancellation

Use the common physical family of [the standard-pressure theorem](../work/soft-regulator-pressure.md):
\[
|x|=e^{-\delta_N},\quad |u|=|v|=\frac14,\quad
|p|=|q|=\frac14e^{-\delta_N/2},\quad xuv=pq,\quad p=q,
\]
with the selected vanishing real phase shift and
$\delta_N=2\log4/(2Q_N-1)$. Let $d=N-1$, $z_N=1$, and retain
\[
T_i\mathcal W=A_i\mathcal W,\qquad
T_jA_i=A_i,\qquad T_i:z_i\mapsto pz_i.
\tag{1}
\]

Define
\[
\boxed{
S_{\boldsymbol\kappa}(\mathbf z)
=\prod_{i=1}^d
\frac{\theta_p(z_i/\kappa_i)}{\theta_p(z_i)}.}
\tag{2}
\]
The section by itself is meromorphic. The complete product
$\mathcal W S_{\boldsymbol\kappa}$ has no additional pole, because the exact equal-nome vector identity is
\[
\frac1{\Gamma_e(z;p,p)\Gamma_e(z^{-1};p,p)}
=-z^{-1}\theta_p(z)^2.
\tag{3}
\]
For every anchor pair $(i,N)$, (3) supplies two factors of $\theta_p(z_i)$ and (2) removes only one. This is an algebraic cancellation valid at every period translate $z_i=p^k$, not merely at the original unit circle.

The conclusion also holds at simultaneous physical contacts. In the original clearing
\[
\mathcal P=\mathcal W\prod_iC_i,\qquad
F_i=C_i-\kappa_iB_i,
\]
the chiral gamma poles are canceled by the theta denominators $C_i$ before the vector factors are used. Hence $\mathcal P$ is divisible by $\prod_i\theta_p(z_i)^2$ as a holomorphic section. Consequently
\[
\boxed{
\widetilde{\mathcal P}_{\boldsymbol\kappa}
=\mathcal P\prod_i
\frac{\theta_p(z_i/\kappa_i)}{\theta_p(z_i)}
\quad\text{is holomorphic on the original period cell}.}
\tag{4}
\]
The compensated carrier has exactly the same cleared denominators $F_i$:
\[
\widetilde\Psi_{\boldsymbol\kappa}
=\frac{\widetilde{\mathcal P}_{\boldsymbol\kappa}}
{F_1\cdots F_d}\,d\mu
=\frac{\mathcal W S_{\boldsymbol\kappa}}
{\prod_i(1-\kappa_iA_i)}\,d\mu.
\tag{5}
\]
All pre-existing physical intersections, wheel strata, and excess zeros remain. Equation (4) removes only the apparent new coordinate divisor from the dual section.

## Exact full-period identity and scalar ordinary trace

Theta quasiperiodicity gives
\[
T_iS_{\boldsymbol\kappa}=\kappa_iS_{\boldsymbol\kappa},
\qquad
T_i\widetilde\Psi_{\boldsymbol\kappa}
=\kappa_iA_i\widetilde\Psi_{\boldsymbol\kappa}.
\]
Therefore
\[
\boxed{
\prod_{i=1}^d(1-T_i)\widetilde\Psi_{\boldsymbol\kappa}
=\mathcal W S_{\boldsymbol\kappa}\,d\mu.}
\tag{6}
\]
The modified physical period
\[
J_N(\boldsymbol\kappa)
=\frac{\mathcal I_1^d}{N!}
\int_{\mathcal A}\mathcal W S_{\boldsymbol\kappa}\,d\mu
\tag{7}
\]
is exactly its full annular-period integral. It has no separate twist proper-face prefactors. This is possible because the source was changed by (2); it does not assert that the original proper-face current vanished.

Equation (6) first holds on ordinary nonsingular corner contours and then under a common continuation with every original auxiliary and physical crossing retained. Its coherent corner sum can also be defined by the exact pullback (6). The physical integral (7), using the extension (4) at vector collisions, is holomorphic in all twists near one.

On an ordinary target fiber $A_i=\kappa_i^{-1}$,
\[
\boxed{\mathcal W S_{\boldsymbol\kappa}
\text{ and its full logarithmic residue are invariant under every period lift}.}
\tag{8}
\]
Thus the finite ordinary fiber has a scalar residue trace. Off the fiber, the exact descent defect remains
\[
\boxed{
(T_i-1)\widetilde\Psi_{\boldsymbol\kappa}
=-\frac{\mathcal W S_{\boldsymbol\kappa}}
{\prod_{j\ne i}(1-\kappa_jA_j)}\,d\mu.}
\tag{9}
\]
This is a genuine lower-denominator cap carrier. Scalar fiber descent is not a global cancellation of (9).

## Complete error estimate despite the coordinate zero

Uniformly bounding $S-1$ would be incorrect near $z_i=1$. Instead use the complete scalar Cauchy identity before taking a modulus. Write
\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}g_m/m.
\]
At the physical radii,
\[
|h_m|\le8\,4^{-m},\qquad |g_m|\le16\,4^{-m},
\qquad
\sum_m|g_m|/m\le16\log(4/3).
\tag{10}
\]

The exact original scalar representation has prefactor
\[
\frac{(1-x)e^{-G}x^{-N(N-1)/2}}{N!}
\]
and Cauchy determinant
\[
D_N(\mathbf z)=\det\left[\frac1{1-xz_i/z_j}\right]_{i,j=1}^N.
\tag{11}
\]
Its regular source is the complete exponential
$\exp[\sum_mg_m p_m p_{-m}/m]$. This keeps the original single $SU(N)$ subtraction.

For $|\kappa_i-1|\le\epsilon\le1/4$ and $|z_i|=1$, the exact difference is
\[
\frac{\theta_p(z_i/\kappa_i)}{\theta_p(z_i)}-1
=(\kappa_i-1)\frac{H_i(z_i,\kappa_i)}{1-z_i},
\qquad |H_i|\le C,
\tag{12}
\]
with a constant uniform on the compact nome family. Indeed
$\theta_p(z)=(1-z)\Theta_p(z)$, where $\Theta_p$ is bounded above and away from zero on a fixed annulus about the unit circle, and the numerator difference has a uniformly bounded divided derivative in $\kappa_i$.

For a subset $J\subset[d]$, subtract row $N$ from every row $i\in J$ in (11). The exact row difference is
\[
\frac1{1-xz_i/z_j}-\frac1{1-x/z_j}
=\frac{x(z_i-1)/z_j}
{(1-xz_i/z_j)(1-x/z_j)}.
\tag{13}
\]
Thus division by $\prod_{i\in J}(1-z_i)$ is harmless in the complete determinant. With $r=|x|$ and $a_r=1-r$,
\[
\boxed{
\left|\frac{D_N(\mathbf z)}
{\prod_{i\in J}(1-z_i)}\right|
\le N^{N/2}a_r^{-N-|J|}.}
\tag{14}
\]
This follows by Hadamard after the row divisions. It is valid simultaneously for every subset, including coincident anchor limits.

Expanding $S-1$ over its nonempty subsets and using (10), (12), and (14) gives
\[
|J_N(\boldsymbol\kappa)-I_N|
\le
\frac{2e^{|G|+\delta_NN(N-1)/2}}{N!}
e^{16\log(4/3)N^2}
N^{N/2}a_r^{-N}
\left[\left(1+\frac{C\epsilon}{a_r}\right)^d-1\right].
\tag{15}
\]
Every source mode and every subset is included. In particular take
\[
\boxed{\epsilon_N=e^{-8N^2},\qquad
|\kappa_i-1|\le\epsilon_N.}
\tag{16}
\]
Since $\log(1/\delta_N)=O(\log\log N)$, all factors in (15) other than its displayed quadratic exponent and $\epsilon_N$ have subquadratic logarithm. Therefore
\[
\boxed{
\limsup_NN^{-2}\log
\sup_{|\kappa_i-1|\le\epsilon_N}
|J_N(\boldsymbol\kappa)-I_N|
\le16\log(4/3)-8<-3.}
\tag{17}
\]

This is a bound for the entire modified original period. It does not multiply a small local residue by an unestimated inverse determinant. There is no new theta-pole current hidden in it, by (3)–(4).

## Every standard branch stays in its actual chart

The completed standard theorem gives a uniform logarithmic inverse-determinant cost $o(N^2)$. Every individual standard eigenvalue has a polynomial upper bound, so the smallest one is at least $e^{-o(N^2)}$. The quotient-coordinate norm conversion is polynomial, and the complete theta products give polynomial bounds on the second derivatives of the logarithmic Bethe map in a polynomial pole-free chart.

A quantitative holomorphic inverse-function estimate therefore gives a common target polydisk of radius $e^{-o(N^2)}$ on which every actual standard branch is unique and remains in its regular chart. The much smaller disk (16) lies in all these domains. Its gauge displacement is
\[
O(e^{-8N^2+o(N^2)}).
\tag{18}
\]
No standard root escapes through a chart boundary.

Every nonanchor standard coordinate is a nonzero $N$-torsion point, separated from the zeros of $\theta_p(z_i)$ by at least $c/N$. Thus the compensator changes its numerator by a uniformly negligible relative amount. The full gamma logarithmic derivative and the Jacobian derivative are controlled on the same chart. Consequently
\[
\boxed{
\widetilde{\mathcal B}_H(\boldsymbol\kappa)
=\mathcal B_H(\mathbf1)
[1+O(e^{-8N^2+o(N^2)})]}
\tag{19}
\]
uniformly over all standard labels and labelings.

At a nonsymmetric target, a grouped term means the sum of its actual labeled continuations with the original prefactor. No auxiliary Weyl symmetry is assumed. Their number is subquadratic in its logarithm, so the entire compensated standard sum retains rate $P_0$, and its complete nonbasic absolute sum retains zero upper pressure. Equation (19) concerns genuinely confined standard branches, not averaged roots allowed to leave a spatial cell.

## Generic ordinary target and exact remainder

The meromorphic Bethe map is dominant by the nonzero basic Jacobian. Its graph resolution has a proper discriminant locus. Choose a target in (16) outside that locus. Its ordinary fiber is finite and simple, while persistent base and excess pieces remain separate currents.

The scalar trace in (8) is now well defined on that ordinary fiber without choosing a period lift, and its numerator has no additional pole divisor. A global localization must still retain the original nonstandard ordinary roots, excess/base current, annular sides, and transport seams. Equation (9) records the unresolved descent defect exactly.

Let
\[
E_N=I_N-\sum_H\mathcal B_H(\mathbf1),\qquad
\widetilde E_N(\boldsymbol\kappa)
=J_N(\boldsymbol\kappa)
-\sum_H\widetilde{\mathcal B}_H(\boldsymbol\kappa).
\]
Equations (17) and (19) give
\[
\boxed{
\limsup_NN^{-2}\log
|\widetilde E_N(\boldsymbol\kappa_N)-E_N|<-3}
\tag{20}
\]
for a generic choice in (16). Thus this full-period regularization is an exponentially accurate supporting-point remainder carrier with a scalar finite ordinary trace.

Neither remainder's signed rate is evaluated. No original four-charge coefficient theorem is asserted: the construction is rank-dependent and has been estimated only at the stated supporting physical family.

## Exact centered average on the original chain

The [global-chain construction](global-bethe-incidence-chain.md) applies to (5) without changing any geometric chain. Its cleared denominators are the same $F_i$, and (4) is holomorphic on the same shifted primitive band. Thus retain its actual $C,K,T,S,D$ and all its coorientations. Choose a centered twist polydisk of radius
\[
0<r_N\le\frac12\min(e^{-N^3},e^{-8N^2})
\]
inside every tracked standard chart, and generic level sizes as in that construction. Let $\langle\cdot\rangle$ denote normalized product area average on this disk, and write $c_N=\mathcal I_1^d/N!$. At finite initial ranks the disk and levels may be smaller.

The exact full-period identity gives, with every corner crossing interpreted in the same complete prescription,
\[
J_N(\boldsymbol\kappa)
=c_N\int_C\widetilde\Psi_{\boldsymbol\kappa}
=c_N\left(
\int_{T_{\rm std}}\widetilde\Psi_{\boldsymbol\kappa}
+\int_{T_{\rm rem}}\widetilde\Psi_{\boldsymbol\kappa}
+\int_S\widetilde\Psi_{\boldsymbol\kappa}
+\int_D\widetilde\Psi_{\boldsymbol\kappa}\right).
\tag{21}
\]
The corner integrability proof uses the holomorphic cleared numerator and is unchanged when $\mathcal P$ is replaced by (4). At fixed rank that replacement is uniformly bounded on the closed band and twist disk. The level and side currents avoid every individual $F_i=0$, and the same finite semialgebraic-volume estimate applies. Hence all terms in (21) can be averaged together. Any initial displaced-slab interfaces remain in the same prescription; their complete physical integral is zero because the modified source has no pole in that slab.

The physical integral $J_N$ is holomorphic in the whole disk, with $J_N(\mathbf1)=I_N$. Each actually tracked standard residue is holomorphic there as well. Product mean value therefore gives the two exact identities
\[
\boxed{\langle J_N\rangle=I_N,\qquad
\left\langle\widetilde{\mathcal B}_H\right\rangle
=\mathcal B_H(\mathbf1).}
\tag{22}
\]
The level orientation is still $+1$ at every simple standard component. Consequently
\[
\boxed{
I_N=\sum_H\mathcal B_H(\mathbf1)
+\widetilde{\mathfrak R}_N,\qquad
\widetilde{\mathfrak R}_N
=c_N\left\langle
\int_{T_{\rm rem}}\widetilde\Psi
+\int_S\widetilde\Psi
+\int_D\widetilde\Psi
\right\rangle.}
\tag{23}
\]
This is an exact original supporting-index identity, with no exponential error term. The geometric component coefficient bound $\exp(O(N\log N))$ is unchanged. It still supplies no amplitude bound.

The disappearance of separate twist proper-face prefactors in (23) has an exact coherent meaning; those original currents have not been set to zero. Put $k(\boldsymbol\kappa)=\prod_i\kappa_i$ and retain the complete original proper-face value
\[
\mathcal P_N^{\rm face}(\boldsymbol\kappa)
=c_N\sum_{J\subsetneq[d]}
\left(\prod_{i\in J}\kappa_i\right)
\left(\prod_{j\notin J}(1-\kappa_j)\right)
\int_{C_J}\Psi_{\boldsymbol\kappa}.
\tag{24}
\]
The original weighted period identity and (6) imply
\[
J_N-I_N
=c_N\int_C\Phi_{\boldsymbol\kappa}
-\mathcal P_N^{\rm face},\qquad
\Phi_{\boldsymbol\kappa}
=\widetilde\Psi_{\boldsymbol\kappa}
-k(\boldsymbol\kappa)\Psi_{\boldsymbol\kappa}.
\tag{25}
\]
The same chain identity applies to $\Phi$. Its complete standard part has area average zero: both $\widetilde{\mathcal B}_H$ and $k\mathcal B_H(\boldsymbol\kappa)$ average to $\mathcal B_H(\mathbf1)$. Averaging (25), retaining every piece, yields
\[
\boxed{
c_N\left\langle
\int_{T_{\rm rem}}\Phi+\int_S\Phi+\int_D\Phi
\right\rangle
=\left\langle\mathcal P_N^{\rm face}\right\rangle.}
\tag{26}
\]
Thus the compensated remainder in (23) equals the complete original remainder of the global-chain construction, including (24). Equation (26) is an equality of their coherently averaged values, not a componentwise cancellation or an identification of individual cycles. It explicitly records where the original proper-face contribution has gone.

The pointwise estimate (20) remains useful before averaging and on generic finite ordinary fibers. After centered averaging, (23) is exact. Neither statement evaluates the signed complement or assigns cap-free net standard incidence. In particular the separate original-cover basic-cell cap of [the localization construction](basic-cycle-localization.md) still has value $-b_N$ and rate $P_0$; no component of (23) is silently identified with that different representative.
