# Ordinary Bethe incidence and a coupled rank-four cell

Date: 2026-10-28. Thirteenth analytic batch. Status: the ordinary primary-source theorem does not establish the basic root's global incidence under the present hypotheses. A new physical rank-four calculation nevertheless evaluates a complete local cell and its two coupled normal tubes exactly. The all-rank signed pressure and basic incidence remain unresolved. New derivations await independent review.

The [entry](../ENTRY.md) and [twelfth continuation](../output/twelfth-continuation.md) were read in full. The source audit concerns Benini–Milan and Benini–Rizi; the generalized 2024 framework is handled separately in [the companion audit](generalized-bethe-incidence.md). The rank-four calculation below retains the original three denominators, physical gamma source, and exact exterior.

## Scope of the ordinary source theorem

[Benini–Milan, Sections 3 and 3.2](https://arxiv.org/html/1811.04107#S3) works with commensurable angular nomes and the physical convergence chamber. Section 3 describes a finite solution set on the gauge torus. Equations (3.44)–(3.50) convert the original integral into a signed annular corner current by exact shift identities. The next step, (3.53)–(3.55), treats its poles as ordinary simple Bethe roots and evaluates their inverse Jacobians. The physical-pole argument in Section 3.2.3 is separate from that localization step. The paper does not supply a localized incidence theorem for one regular root in a system with other positive-dimensional or indeterminate components.

[Benini–Rizi, Section 4](https://arxiv.org/html/2102.03638#S4), immediately before (4.13), explicitly identifies the earlier hypothesis as “all solutions to the BAEs are isolated.” Its rank-three analysis finds a continuous component and explains why the ordinary formula must be modified. The reduced-sector cancellation in Section 2 removes other center sectors; it does not remove that continuous component or determine its contour. The paper's usual isolated summands and their multiplicities therefore do not constitute a new proof of the required local-to-global incidence statement.

At the present physical $p=q$, repeated-flavor supporting point, the nome and chamber requirements hold, and the basic root is regular and separated from physical poles. Global isolation fails already in the actual rank-three system, while the all-rank cleared system retains common-zero strata. The missing assertion is a contour statement: the complete current induced from the original gauge torus must project to the positively oriented local Leray torus around the basic root with coefficient one, with the rest of the current and every contact or face term retained. Local nonsingularity does not prove that assertion.

There is a simple mathematical distinction. For $F_1=z_1+z_2$, $F_2=z_1-z_2$, the origin is the sole common zero and has nonzero Jacobian. Its Grothendieck residue for $dz_1dz_2/(F_1F_2)$ is $-1/2$. Nevertheless the product-circle integral with $0<|z_2|<|z_1|$ is zero, by expanding $1/(z_1^2-z_2^2)$. Thus regularity, clearance on the product cycle, and an interior location alone do not identify that cycle with a positively oriented local residue torus. This example does not decide the physical Bethe incidence; it isolates the extra topological input that is needed.

The local physical normalization is already fixed. With $d=N-1$, quotient logarithmic Jacobian $D$, and the determinant-one convention $H_{\mathrm{SU}}$, the pinned [current closure](../../n4-sym-index-dressed-entropy/work/finite-beta-bethe-current-closure.md), equations (25)–(27), gives

\[
H_{\mathrm{SU}}=(-1)^dN^2\det D,
\qquad
\operatorname{Res}_{\rm positive\ local}\Psi
=\frac{N^2\mathcal W}{H_{\mathrm{SU}}}.
\tag{1}
\]

If the $(N-1)!$ quotient labelings have the common induced coefficient $+1$, their grouped weight is exactly

\[
\frac{\mathcal I_1^d}{N!}(N-1)!
\frac{N^2\mathcal W}{H_{\mathrm{SU}}}
=N\mathcal I_1^d\frac{\mathcal W}{H_{\mathrm{SU}}}
=\mathcal B_N.
\tag{2}
\]

No center, Weyl, or original $SU(N)$ factor is missing. Equation (2) is a conditional incidence statement, not a proof of coefficient $+1$.

## The physical rank-four base point

Retain the full physical supporting family

\[
x=e^{-\delta}e^{2\pi i/18},\qquad
u=v=\frac14e^{2\pi i19/72},\qquad
p=q=\frac14e^{-\delta/2}e^{-2\pi i5/24},
\qquad xu^2=p^2.
\tag{3}
\]

The calculation is at a fixed positive regulator for which the indicated theta and gamma units are regular. Every sufficiently small positive regulator has this property. The supporting prime regulators with sufficiently large prime have it as well. No limit of a truncated source is used.

Set $a=p/u$, so $x=a^2$, and let $\xi$ be a nonidentity two-torsion point of $E=\mathbb C^*/p^{\mathbb Z}$. Choose one of the representatives

\[
\xi\in\{-1,\sqrt p,-\sqrt p\}.
\]

All four holonomies below have representatives inside the original one-period filling except the fixed vertex:

\[
z_4=1,\qquad z_1=a^2e^s,\qquad
z_2=ae^w,\qquad z_3=a\xi e^v.
\tag{4}
\]

Use the exact multiplier

\[
R(z)=-z\frac{\theta_p(xz)\theta_p(uz)^2}
{\theta_p(x/z)\theta_p(u/z)^2},
\qquad R(pz)=R(z),\quad R(z^{-1})=R(z)^{-1}.
\tag{5}
\]

Near the origin define holomorphic units $H,K$ and nonzero constants $c_a,c_t$ by

\[
R(ae^t)=c_a t^2H(t),\quad H(0)=1,
\qquad
R(a^2e^t)=\frac{c_t}{t}K(t),\quad K(0)=1.
\tag{6}
\]

Also define the actual regular spectator functions

\[
f(t)=R(a\xi e^t),\qquad g(t)=R(\xi e^t),
\qquad r=f(0)\ne0,\quad g(0)=1,
\qquad c=c_ac_t\ne0.
\tag{7}
\]

Ellipticity and $\xi^2\in p^{\mathbb Z}$ give the exact three Bethe multipliers

\[
\begin{aligned}
A_1=R(a^2e^s)R(ae^{s-w})f(s-v),\\
A_2=\frac{R(ae^w)}{R(ae^{s-w})}\,g(w-v),\\
A_3=\frac{f(v)}{f(s-v)}\,g(v-w).
\end{aligned}
\tag{8}
\]

The last equation is retained. Its coupling to both $s$ and $w$ is essential below.

After the full theta-denominator clearing, and division only by holomorphic units, the complete form has the exact local representation

\[
\Psi_{\boldsymbol\kappa}
=\frac{P(s,w,v)(s-w)^2}{f_1f_2f_3}
\frac{ds\,dw\,dv}{(2\pi i)^3},
\qquad P(0,0,0)\ne0,
\tag{9}
\]

where

\[
\begin{aligned}
f_1&=s-\kappa_1\alpha(s,w,v)(s-w)^2,
&\alpha&=cK(s)H(s-w)f(s-v),\\
f_2&=(s-w)^2-\kappa_2b(s,w,v)w^2,
&b&=\frac{H(w)}{H(s-w)}g(w-v),\\
f_3&=1-\kappa_3\frac{f(v)}{f(s-v)}g(v-w).
\end{aligned}
\tag{10}
\]

Here $P$ contains the full six physical gamma pair factors, including the cancelled scalar contact and the holomorphic clearing factors. The global prefactor $\mathcal I_1^3/24$ can be multiplied in at the end. No spectator determinant or source mode is set to one.

## Two nonzero spectator derivatives

Put

\[
G=g'(0),\qquad J=(\log f)'(0),\qquad D=2J+G.
\tag{11}
\]

Both $G$ and $D$ are nonzero at the stated physical base point. This follows exactly from the degree-three maps, without a numerical lower-bound estimate.

The divisor of $R$ is $2[a]+[a^{-2}]-2[a^{-1}]-[a^2]$. It has degree three and takes the value one at all three nonidentity two-torsion points. These distinct points exhaust that fiber, so each is simple; hence $G\ne0$.

Likewise, for

\[
S(b)=R(ab)R(b)R(b/a),
\]

the divisor calculation from [the previous cluster note](bethe-cluster-bound.md), equations (24)–(26), gives

\[
\operatorname{div}S
=[a^{-3}]+[a]+[a^2]-[a^{-2}]-[a^{-1}]-[a^3].
\tag{12}
\]

It also has degree three, with its value-one fiber exactly the nonidentity two-torsion points. Since

\[
S(\xi e^v)=\frac{f(v)}{f(-v)}g(v),
\]

the derivative of this function at zero is $D\ne0$. This proves the required regularity of the actual third equation, not of a frozen spectator approximation.

## A cell cut from the original filling

Let $L_1,L_2,L_3$ be the original annular two-chains, with $\partial L_i=\mathcal A_i-p\mathcal A_i$. Choose constants $M$ and $K_0$ in that order, then choose $R_0>0$ sufficiently small. In the local logarithms use

\[
D_s=\{|s|<M R_0^2\},\quad
D_w=\{|w|<R_0\},\quad
D_v=\{|v|<K_0R_0\}.
\tag{13}
\]

Their closures lie inside the respective physical fillings. Refine each $L_i$ as its displayed disk plus its exact exterior $E_i$. Expanding

\[
\partial L_1\times\partial L_2\times\partial L_3
=\prod_{i=1}^3(\partial D_i+\partial E_i)
\tag{14}
\]

assigns the eight cells with their original orientations. The cell studied here is

\[
J_D(\boldsymbol\kappa)=
\int_{\partial D_s\times\partial D_w\times\partial D_v}
\Psi_{\boldsymbol\kappa}.
\tag{15}
\]

It is the literal local subcurrent of the full period face $J_{123}$. In the complete twist identity its coefficient is $\kappa_1\kappa_2\kappa_3$. The other seven cells and all seven original proper-face terms remain in the exact complement.

The constants in (13) can be chosen so that the following elementary contour statements hold for every twist in a sufficiently small fixed neighborhood of $(1,1,1)$:

* $f_1$ has exactly one zero in $D_s$, for each $|w|\le R_0$ and $|v|\le K_0R_0$, and it has no zero on $\partial D_s$.
* When $|w|=R_0$, $|v|=K_0R_0$, both $f_2$ and $f_3$ have no zero anywhere in the closed $s$-disk.
* After the $f_1$ residue, the two remaining functions each have one simple $v$-zero in $D_v$, and none on its boundary, for every $|w|\le R_0$.

Here is the ordering of choices. Take $M$ larger than a fixed bound on $|\alpha|$. The first assertion follows from Rouché's theorem, because the quadratic term is $O(R_0^2)$ on the normal disk. Next take $K_0$ large compared with $M/|G|$, $|G/D|$, and the fixed coefficient bounds. On the indicated product boundary,

\[
\frac{f_2}{w^2}=Gv+O(MR_0)+O(K_0^2R_0^2)
\]

at the physical twist, while $f_3=-Dv+Gw+O(MR_0^2+K_0^2R_0^2)$. The large $v$-circle separates both denominators there. Finally decrease $R_0$, and only then decrease the twist neighborhood relative to $R_0$. The nonzero derivatives in (11) and the implicit-function theorem give the third assertion. These are fixed-rank contour choices; no rank-uniform radius is claimed.

## Exact coupled normal cancellation

The first contour integration takes only the genuine $f_1$ root,

\[
s=h(w,v;\kappa_1),\qquad h=O(w^2).
\tag{16}
\]

The divisibility $h=w^2\ell(w,v;\kappa_1)$ is exact. Define

\[
\nu=1-h/w,
\quad
q(w,v)=\nu^2-\kappa_2b(h,w,v),
\quad
q_3(w,v)=f_3(h,w,v),
\]
\[
\mathcal H(w,v)=
\frac{P(h,w,v)\nu^2}{\partial_s f_1(h,w,v)}.
\tag{17}
\]

All four functions are holomorphic. The factor $w^2$ in the exact numerator cancels the one in $f_2(h,w,v)$, leaving

\[
\operatorname{Res}_{s=h}\Psi_{\boldsymbol\kappa}
=\frac{\mathcal H(w,v)}{q(w,v)q_3(w,v)}
\frac{dw\,dv}{(2\pi i)^2}.
\tag{18}
\]

This is the coupled normal reduction with all three original equations accounted for. At $w=0$ it retains the exact spectator dependence

\[
q(0,v)=1-\kappa_2g(-v),\qquad
q_3(0,v)=1-\kappa_3\frac{f(v)}{f(-v)}g(v).
\tag{19}
\]

At the physical twist their $v$-derivatives are $G$ and $-D$. Factor them by their unique local roots:

\[
q=U_2(w,v)[v-r_2(w)],\qquad
q_3=U_3(w,v)[v-r_3(w)],
\tag{20}
\]

where the $U_i$ are holomorphic units and the roots are holomorphic in $w$ and the nearby twists. Set $\mathcal V=\mathcal H/(U_2U_3)$.

The original positive $v$-circle encloses both roots, with the same orientation. Its exact integral is therefore

\[
\boxed{
\left[
\frac{\mathcal V(w,r_2(w))}{r_2(w)-r_3(w)}
+\frac{\mathcal V(w,r_3(w))}{r_3(w)-r_2(w)}
\right]\frac{dw}{2\pi i}
=\frac{\mathcal V(w,r_2(w))-\mathcal V(w,r_3(w))}
{r_2(w)-r_3(w)}\frac{dw}{2\pi i}.}
\tag{21}
\]

The divided difference is holomorphic, including at every meeting of the two roots. At equality its value is $\partial_v\mathcal V(w,r_2(w))$. It is also holomorphic at $w=0$: unlike an individual tube, (18) has no leftover power of $w$ in its numerator or denominator.

Integrating the complete tangent circle proves

\[
\boxed{
J_D(\boldsymbol\kappa)=0
\quad\text{for all nearby twists, including the physical endpoint.}}
\tag{22}
\]

The two terms on the left of (21) are the actual two coupled normal tubes. One takes $F_1$ and then $F_2$, leaving the full third equation; the other takes $F_1$ and then $F_3$, retaining the full second equation. Their tangent integrals are opposite wherever separate tube values are defined, and their common value is defined by the holomorphic expression when the tubes meet. Consequently the second tube is a compulsory local cap for any attempt to retain the first alone.

No identity asserting that $f_2$ is divisible by $f_1$ after the spectator elimination has been assumed. If the coupled physical equations yield a continuous branch, it is included by the coincident-root limit of (21). If instead they give isolated meetings, all of those meetings are included by the same formula. The cancellation does not require deciding between those possibilities.

## A local coefficient that can be read off without factorization

The pair of tube integrals can be made more explicit away from its exceptional twist. Set $\kappa_2=\kappa_3=1$ and write

\[
\ell_H=H'(0).
\]

At $w=0$ both roots in (20) are zero. Direct differentiation of the exact equations gives

\[
r_2'(0)=\frac{2\kappa_1cr+2\ell_H+G}{G},
\qquad
r_3'(0)=\frac{G}{D},
\]
\[
\sigma(\kappa_1)
=\frac{2\kappa_1cr+2\ell_H+G}{G}-\frac{G}{D}.
\tag{23}
\]

This is an affine nonconstant function of $\kappa_1$. If $\sigma(\kappa_1)\ne0$, choose the tangent disk small enough that the only root meeting in it is $w=0$. Since $U_2(0,0)=G$, $U_3(0,0)=-D$, and $\mathcal H(0,0)=P(0,0,0)=:P_*$, the two complete tube values are exactly

\[
\boxed{
J_{F_2\text{-tube}}=-\frac{P_*}{GD\,\sigma(\kappa_1)},
\qquad
J_{F_3\text{-tube}}=+\frac{P_*}{GD\,\sigma(\kappa_1)}.}
\tag{24}
\]

Only the one-variable residues at $w=0$ enter these values. The normalization $P_*$ is the full physical unit in (9), not an unspecified unit set to one. At a zero of $\sigma$, formula (24) cannot be used by termwise substitution; the common expression (21) remains the exact finite completion. No claim about the order or dimension of the physical common-zero set is needed for (21)–(22).

## Original continuation and exact complement

For sufficiently small twists, the same local cell has zero analytic germ. After the $f_1$ residue, the factor $w^2$ cancels as in (17)–(18), and the other denominators are units on a sufficiently small patch. The remaining holomorphic form integrates to zero. Its common continuation, with every crossed auxiliary divisor and cell-boundary cap retained, is consequently zero.

Equation (22) additionally evaluates a direct endpoint representative, while (21) identifies its internal coupled caps. A chosen twist path can cross the cell boundary; its transport caps remain part of the completed assigned current. The equality of the two zero periods does not assert that the continued cell chain and the fixed endpoint chain are identical in homology, or that every intervening cap separately vanishes.

The global original index still retains the other seven refined period cells, all proper faces, every exterior branch, and all twist-transport terms belonging to those currents. Multiplication of (22) by $\kappa_1\kappa_2\kappa_3\mathcal I_1^3/24$ preserves its exact zero. The three choices of $\xi$ give three physical local constructions of the same type, but no coverage of all rank-four components is asserted.

This is an evaluated full-source local cancellation beyond the previously completed rank-three cell. It does not establish the basic root's incidence or a large-rank complementary pressure bound. The independent fourth-charge coefficient extraction remains outside the $p=q$, repeated-flavor specialization used here.
