# Regulated Bethe component current

Date: 2026-10-28. Status: exact full-source normal-current and physical-regulator reductions, awaiting independent review. The entry and current report were reread. No completed original-cycle component amplitude or coefficient-window entropy bound is established.

The continuous fifth-root component now has an explicit intrinsic residue density and an exact local reduction at the positive physical regulator. Its remaining equations are constrained by a concrete elliptic Hamiltonian; generic regular points of the unregulated component do not persist. At rank ten, the complete leading algebraic shape-residue sum cancels exactly. This last sum has a specified common residue orientation, but its orientation multiplicities have not been identified with the original gauge cycle.

The remaining difficulty is quantitative and global: estimate the regulated tangent current with its actual incidence, including the resultant boundary, uniformly at $\delta_N=\beta/N^2$. The normal form alone does not supply that estimate.

## Physical parameter

Use the convention of [the boundary spectrum](bethe-spectrum.md):

\[
\beta=\frac{\pi}{\sqrt{15}},\quad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\quad
p=q=e^{2\pi i\tau},\quad
b=\frac25+e,\quad e=-\frac{i\delta}{4\pi},
\]
\[
\Delta_1=1-2b,\qquad \Delta_2=\Delta_3=\tau+b,
\qquad \delta_N=\frac{\beta}{N^2}.
\tag{1}
\]

For positive sufficiently small $\delta$, these are inside the original fugacity chamber. The complete elliptic multiplier is

\[
R_b(u)=
\frac{\theta_0(u-2b;\tau)\theta_0(u+b;\tau)^2}
{\theta_0(u+2b;\tau)\theta_0(u-b;\tau)^2},
\qquad
\mathcal A_i=\prod_{j\ne i}R_b(u_i-u_j).
\tag{2}
\]

No source mode has been omitted. At $e=0$, let $N=5K$ and choose a regular component

\[
\mathcal C=\mathcal C_{r,s}\subset
\mathbb P(V_r\oplus V_s),\qquad
Q=A+B,\quad r\ne s,
\]

as in the linked note. Its normal dimension is $3K$ and its tangent dimension is $d=2K-1$. Write $\mathscr R(A,B)$ for the elliptic resultant of the two degree-$K$ quotient sections on

\[
E'=E/\langle1/5\rangle,
\qquad E=\mathbb C/(\mathbb Z+\tau\mathbb Z).
\]

It has bidegree $(K,K)$. Its zero set is precisely the common-section zero locus. The ordinary discriminant of $Q$ is denoted $\mathscr D(Q)$.

## Complete normal density

Let $z=\exp[2\pi i(s-r)/5]$ and

\[
D_z=(1-z^4)(1-z^3)^2,
\qquad
c_2=c_4=5(z^2+z^3-2),\qquad
c_3=-5(z^2+z^3+3).
\]

The three missing character spaces are indexed by $j=2,3,4$. The exact normal Hessian is the quotient-curve residue pairing

\[
\mathcal H(E_j,E_l)
=-\frac{5c_j}{D_z}
\sum_{v\in\operatorname{div}_{E'}A}
\operatorname{Res}_{v}\frac{E_jE_l}{AB}\,du
\quad\text{if }j+l\equiv1\pmod5,
\tag{3}
\]

and is zero otherwise. Thus only the $(2,4)$, $(4,2)$ and $(3,3)$ blocks remain. Every indicated pairing is perfect: restriction of the missing character sections to $\operatorname{div}A$ is an isomorphism because its kernel and cokernel are cohomology groups of a nontrivial flat line on the elliptic curve. Residue duality on the finite divisor then applies, also at a repeated zero of $A$.

Each of the three $K\times K$ determinant factors is a nonzero constant divided by $\mathscr R$. Consequently

\[
\boxed{\det\mathcal H_{\mathrm{normal}}
=C_H\mathscr R^{-3},\qquad C_H\ne0.}
\tag{4}
\]

The complete numerator has a matching exact divisor formula. On the Bethe component, a root-period shift multiplies the physical pair product by $\mathcal A_i=1$, so the product descends to a meromorphic function of $Q$.

* A generic double root gives a simple zero in coefficient coordinates, from the vector quadratic zero.
* A generic common zero of $A,B$ creates one complete five-orbit. Its five adjacent scalar pairs give five simple poles; the other contacts have doubled-flavor argument $p$ and are regular and nonzero.
* Every chiral collision on this component forces such a common zero. There are no other polar divisors.

The fixed-Abel discriminant has degree $2N=10K$, equal to the degree of $\mathscr R^5$. Compactness therefore gives

\[
\boxed{\mathcal Z(Q)=C_Z\frac{\mathscr D(Q)}{\mathscr R(A,B)^5},
\qquad C_Z\ne0.}
\tag{5}
\]

Here $\mathcal Z$ is the full elliptic-gamma pair numerator, not a scalar specialization of that numerator. The physical gamma constant is retained in $C_Z$.

The square of the ordered holonomy volume descends to the coefficient space and has a simple pole on $\mathscr D=0$. In local coefficient coordinates,

\[
\nu_u^{\otimes2}
=C_{\mathrm{vol}}\frac{\Omega_{\mathbb P(V_N)}^{\otimes2}}{\mathscr D(Q)}.
\tag{6}
\]

The two powers of the coordinate Jacobian in a gradient residue are essential here. Combining (4)–(6), including the full $SU(N)$ Cartan prefactor and Weyl normalization, gives

\[
\boxed{\rho_0=C_N
\frac{\Omega_{\mathcal C}^{\otimes2}}{\mathscr R(A,B)^2},
\qquad C_N\ne0.}
\tag{7}
\]

The discriminant cancels from this normal density. The resultant remains with order two. Formula (7) is an intrinsic square-canonical tensor; it is not an ordinary tangent differential form until the remaining tangent equations and a residue current are supplied.

On a chart $Q=\widehat A+c\widehat B$ with normalized nonzero sections, it becomes

\[
\boxed{\rho_0=C_N
\frac{\bigl(\Omega_A\wedge\Omega_B\wedge dc/c\bigr)^{\otimes2}}
{\operatorname{Res}(\widehat A,\widehat B)^2}.}
\tag{8}
\]

The complete block, determinant, divisor and coordinate derivations, including a phase-fixed reference formula for $C_N$, are in [the normal-current derivation](../tmp/excess-bethe-current.md). The divisor proof does not bound the large-rank size of $C_N$.

## Exact positive-regulator current

Let $n=N-1$, let $w_i=\log(z_i/z_N)$ be the quotient logarithmic holonomies, and choose local logarithms of the Bethe multipliers. Their symmetric Jacobian gives a local potential $\Phi_{w,\delta}$ with

\[
\partial_{w_i}\Phi_{w,\delta}=\log\mathcal A_i.
\]

Keep the actual independent auxiliary twists, writing $\kappa_i=e^{-\eta_i}$. In a normal/tangent coefficient chart $q=(v,t)$, use

\[
\Phi_{\delta,\eta}(v,t)
=\Phi_{w,\delta}(v,t)-\sum_{i=1}^n\eta_iw_i(v,t).
\tag{9}
\]

This is the original twist expressed in the new coordinates. It is not replaced by an arbitrary linear tangent perturbation.

The invertible normal Hessian gives a local analytic solution of all normal equations,

\[
\partial_v\Phi_{\delta,\eta}=0,
\qquad v=\nu(t,\delta,\eta).
\]

Define

\[
\psi_{\delta,\eta}(t)
=\Phi_{\delta,\eta}(\nu(t,\delta,\eta),t),
\qquad G_{\delta,\eta}=\partial_t\psi_{\delta,\eta}.
\tag{10}
\]

Every full twisted Bethe point in the chart is a zero of this complete tangent system, and conversely. With

\[
J_w=\det\frac{\partial w}{\partial q},
\]

the exact scalar coefficient of the reduced residue density is

\[
\boxed{
\rho_{\delta,\eta}(t)=
(-1)^n\frac{\mathcal I_1(\delta)^n}{N!}
\left.
\frac{\mathcal Z_\delta(v,t)J_w(v,t)^2}
{\det\partial_v^2\Phi_{\delta,\eta}(v,t)}
\right|_{v=\nu(t,\delta,\eta)}.}
\tag{11}
\]

For an assigned local boundary enclosing a complete isolated zero group after a generic physical twist, its residue equals

\[
\boxed{
\operatorname{Res}_{\mathrm{assigned\ tangent\ current}}
\frac{\rho_{\delta,\eta}(t)\,dt_1\wedge\cdots\wedge dt_d}
{(2\pi i)^d\prod_{j=1}^dG_{\delta,\eta,j}(t)}.}
\tag{12}
\]

This follows by changing the volume and then the gradient equations; each contributes one factor $J_w$. The normal residues give the determinant in (11). Replacing $1-e^{\log\mathcal A_i-\eta_i}$ by $-(\log\mathcal A_i-\eta_i)$ changes the numerator by a unit equal to one modulo the full ideal, leaving the complete-intersection residue unchanged apart from the displayed sign. A common generic perturbation extends the identity to degenerate isolated groups.

If the zero set of $G_{\delta,0}$ is continuous, (12) retains its tangent current. Dividing by a determinant that vanishes identically is not a replacement for that current. All gamma factors and modes in (11) are exact at positive $\delta$; the existence neighborhood furnished by the implicit-function theorem is currently rank dependent.

## Physical tangent equation

Put $\sigma=5\tau$ and let $\alpha_1,\ldots,\alpha_K$ and $\beta_1,\ldots,\beta_K$ be the quotient zeros of $A$ and $B$ in the coordinate $w=5u$. Their fixed Abel classes are

\[
\sum_h\alpha_h=-r\tau,
\qquad \sum_l\beta_l=-s\tau
\quad\pmod{\mathbb Z+\sigma\mathbb Z}.
\]

Define

\[
\phi_\sigma(w)=\frac{\theta_0'(w;\sigma)}{\theta_0(w;\sigma)}-\pi i,
\qquad
\mathcal H(A,B)=\sum_{h,l}\phi_\sigma(\beta_l-\alpha_h),
\]
\[
\kappa_{s-r}=2\frac{1+z}{1-z}+\frac{1+z^2}{1-z^2}\ne0.
\tag{13}
\]

For the additive-holonomy Bethe potential $\mathcal W$ with $\Phi_w=2\pi i\mathcal W$, the exact reduced expansion is

\[
\boxed{\mathcal W_{\mathrm{red}}
=C_0+eC_1+25e^2\kappa_{s-r}\mathcal H(A,B)
+e^3\mathcal H_3(A,B)+O(e^4).}
\tag{14}
\]

Both displayed shape functions are independent of the relative amplitude $c$. Normal elimination begins at order $e^2$ and first changes the potential at order $e^4$, so this statement includes normal elimination through cubic order.

A useful exact trace behind (14) is

\[
\sum_{Q(u)=0}\frac{Q'(u)}{A(u)}
=50\sum_{h,l}\phi_\sigma(\beta_l-\alpha_h)
+20\pi i(r-s)K.
\tag{15}
\]

For $f=A/B$, its fiber trace $\sum_{f(u)=y}f'(u)$ is a polynomial of degree at most two. The covariance $f(u+1/5)=z^{-1}f(u)$ forces that polynomial to be linear. Expansion at the poles of $f$ gives (15). Applying the same trace argument to the complete cubic regulator derivative proves the amplitude independence at order $e^3$. The detailed derivation is in [the tangent-regulator note](../tmp/tangent-regulator.md).

At simple quotient divisors, the leading shape equations are exactly

\[
\boxed{
\sum_l\wp_\sigma(\beta_l-\alpha_h)=\lambda
\quad\text{for every }h,
\qquad
\sum_h\wp_\sigma(\beta_l-\alpha_h)=\lambda
\quad\text{for every }l.}
\tag{16}
\]

The two constants agree after summing. For $K\ge2$, $\mathcal H$ is nonconstant: an isolated common-root approach gives a simple pole. Thus a generic regular boundary point is excluded as a limit of physically regulated roots at fixed rank. More precisely, every compact regular set on which $|d\mathcal H|$ has a positive lower bound has a neighborhood free of regulated roots for sufficiently small nonzero $\delta$, with a rank-dependent threshold.

## Complete leading shape trace at rank ten

For $K=2$, the leading shape space is

\[
B=\mathbb P(V_r)\times\mathbb P(V_s)\cong\mathbb P^1\times\mathbb P^1.
\]

Its twelve critical points are explicit and nondegenerate. Write the quotient divisors as $a\pm x$ and $b\pm y$, and let $c_0=b-a$. Then $2c_0=-(s-r)\tau$ is nonzero five-torsion on $E_\sigma$. Equation (16) is equivalent to

\[
2x=2y=h\in E_\sigma[2]\setminus\{0\}.
\tag{17}
\]

Each of the three choices of $h$ has two divisor choices for each prescribed Abel sum, giving twelve pairs. No double quotient divisor is critical in its actual symmetric-divisor coordinates. All twelve are nondegenerate: with $u=x-y$, $v=x+y$,

\[
\det\operatorname{Hess}_{x,y}\mathcal H
=16\wp_\sigma'(c_0+u)\wp_\sigma'(c_0+v)\ne0.
\tag{18}
\]

Normal and shape equations therefore admit actual local holomorphic elimination near these patterns for small positive regulator. The one remaining amplitude equation starts no earlier than order $e^4$.

There is also an exact cancellation after summing the complete leading shape group with its ordinary common complex residue orientation:

\[
\boxed{
\sum_{x\in\operatorname{Crit}\mathcal H}
\frac{\Omega_B(x)^{\otimes2}}
{\mathscr R(x)^2\det\operatorname{Hess}\mathcal H(x)}=0.}
\tag{19}
\]

The notation denotes the invariant scalar local residue weight; coordinate frames cancel between the numerator and Hessian. Each individual term is nonzero.

Here is a global residue proof of (19), retaining all boundary points. The resultant divisor $D=\{\mathscr R=0\}$ is a smooth curve of bidegree $(2,2)$. A common zero $z$ uniquely determines both degree-two divisors,

\[
\{z,\eta_A-z\},\qquad\{z,\eta_B-z\},
\]

where $\eta_A\ne\eta_B$ are their Abel sums. The map from $E_\sigma$ to $D$ is injective, since two common zeros would equate the divisors. Its two projections cannot ramify simultaneously, since that would require $2z=\eta_A=\eta_B$. Hence $D$ is smooth.

The function $\mathcal H$ is meromorphic on $B$ with at most a simple pole on $D$, so

\[
\mathcal H=P/\mathscr R,
\qquad P\in H^0(B,\mathcal O(2,2)).
\]

Root lifts with the fixed Abel sums make this function single valued; changing a local theta normalization only adds a constant, which replaces $P$ by $P+\mathrm{constant}\cdot\mathscr R$ and changes none of the following equations.

The base set $P=\mathscr R=0$ consists exactly of the four points where the $A$ divisor is double and the four where the $B$ divisor is double. At a common simple root of both divisors the pole coefficient is nonzero. Near an $A$-double point, genuine local coordinates can be chosen so that, up to a nonzero analytic unit,

\[
\mathscr R=v^2-u,\qquad
\mathcal H=\frac{2v}{v^2-u}+\text{holomorphic}.
\tag{20}
\]

The analogous description holds at a $B$-double point. The two sets are disjoint because $\eta_A\ne\eta_B$.

Clear the two gradient denominators by defining

\[
s=\mathscr R\,dP-P\,d\mathscr R
=\mathscr R^2d\mathcal H.
\tag{21}
\]

Its components are global sections of $\mathcal O(2,4)$ and $\mathcal O(4,2)$. Its common zeros are the twelve ordinary critical points and these eight base points. At a base point, (20) gives, to first order, components proportional to $(v,-u)$, so that common zero is simple. The numerator $\mathscr R^2$ vanishes there; its local residue is therefore zero.

The global residue theorem on the compact surface gives zero for the sum of residues with numerator $\mathscr R^2$. Its bundle degree is exactly the required one,

\[
K_B\otimes\mathcal O(2,4)\otimes\mathcal O(4,2)
=\mathcal O(4,4),
\]

which contains $\mathscr R^2$. This form of the theorem follows by taking the residue along one divisor and applying the ordinary residue theorem on its compact normalization; a small common perturbation handles any nontransverse point. At an off-boundary critical point,

\[
\det Ds=\mathscr R^4\det\operatorname{Hess}\mathcal H,
\]

so its residue is exactly the summand of (19). The eight boundary residues vanish, proving (19).

Choose the fixed amplitude $c$ away from the finite set where one of the twelve sections $\widehat A+c\widehat B$ has a repeated root. All twelve normal and shape charts then exist simultaneously. The leading $e^{-4}$ shape-residue trace of the reduced physical density (8) cancels when these points are grouped with the stated common orientation. This is a concrete cancellation in the actual regulator's leading equations and full numerator density. It does not assert that the original gauge cycle assigns those twelve points equal incidence, or that higher regulator orders or the remaining amplitude current vanish.

## Required boundary chart

The complete component does not admit a uniform holomorphic regulator disk merely from the regular-point normal theorem. There is an explicit reason.

Choose a simple zero $v$ of $A$ with $B(v)\ne0$ and use the amplitude family $Q_c=A+cB$. Its five nearby roots obey

\[
u_j(c)=v+\frac j5-cz^j\frac{B(v)}{A'(v)}+O(c^2),
\qquad j=0,\ldots,4.
\tag{22}
\]

One scalar gamma factor consequently has a pole at a regulator value

\[
\boxed{\delta_j(c)
=2\pi i\,c z^j(z-1)\frac{B(v)}{A'(v)}+O(c^2).}
\tag{23}
\]

The linear coefficient is nonzero. Other factors at that generic contact are nonzero, so this is an actual pole of the full numerator evaluated on the undeformed boundary configuration. Such poles approach $\delta=0$ as $c\to0$. Their phases can be varied by the phase of $c$.

Equation (23) does not forbid continuation on an adapted deformed component. It proves that the existing regular-point Taylor and implicit-function estimates cannot be made uniform over the whole component without separate charts for its resultant boundary. For every fixed rank, regular points can be chosen with a complex regulator pole arbitrarily closer to zero than $\beta/N^2$.

For a selected compact region, a valid large-rank exclusion would need quantitative normal charts and a bound

\[
\|G_{\mathrm{tan},N}-e^2d\mathcal W_{2,N}\|
\le C_N^{\mathrm{rem}}|e|^3,
\qquad
\inf|d\mathcal W_{2,N}|\ge g_N,
\qquad
C_N^{\mathrm{rem}}/N^2=o(g_N).
\tag{24}
\]

These constants are distinct from the density normalization $C_N$ in (7). Neither (24) nor the corresponding boundary-current estimate is obtained here.

## Original-cycle obligation

The exact current identity in the pinned [physical Bethe closure](../../n4-sym-index-dressed-entropy/work/finite-beta-bethe-current-closure.md) retains every proper-face current before twist removal:

\[
\mathcal I_N=
\frac{\mathcal I_1^n}{N!}
\sum_{S\subseteq[n]}
\left(\prod_{i\in S}\kappa_i\right)
\left(\prod_{j\notin S}(1-\kappa_j)\right)J_S(\boldsymbol\kappa).
\tag{25}
\]

Each $J_S$ carries the annular boundary in the coordinates of $S$ and the original gauge circle in every other coordinate. A common continuation includes every crossed divisor. Equations (11)–(12) evaluate a local group only after such a transported current assigns it a boundary. They do not turn (25) into a positive sum over the regular family.

The new regulated rank-$3m$ construction in [residue-noncancellation.md](residue-noncancellation.md) is complementary: its continuous curve exists inside the chamber at every indicated rank. The present fifth-torsion normal density cannot be substituted for that curve's normal determinant or incidence. Both routes retain the same global-current requirement.

The usable advance is the exact normal cancellation and physically regulated tangent system, together with the concrete leading shape cancellation (19). A completed component amplitude still requires the full amplitude equation, the resultant boundary current, the large-rank normalization and uniform control, and the original incidence. All calculations remain on $p=q$; recovering the independent spin-difference charge and the four-charge windows is a further required step. No new entropy equality or counterexample is inferred.
