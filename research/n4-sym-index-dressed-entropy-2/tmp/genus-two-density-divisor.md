# Genus-two source and normal divisor

Date: 2026-10-28. Fifteenth analytic batch. Status: a new exact full-source divisor, character-block identity, and conditional complete normal cancellation, awaiting independent review. The exploration entry and fifteenth coordination were read in full. No parameter scan, unchanged certificate, or quantitative-anchor calculation was run.

On the primitive elliptic base of a generic smooth genus-two Bethe family, the full original gamma source has one pole of order \(2M\) and two zeros of order \(M\), where \(M=N/d\) and \(d\) is the character order. Every nontrivial \(\ker\chi\)-character normal determinant has precisely the primitive version of this divisor, unless that block vanishes identically. The complete centered adjugate coefficient has the same divisor as the source, unless the family has larger excess. Their quotient is therefore constant.

These are exact divisor statements. They do not bound the constants, the first normal jet of the completed source, or the proper current assigned to this family. In particular, the scalar cancellation is not a replacement for the full zero-mode residue. The proper first-jet completion and the cover descent are kept explicit below.

## Primitive base and generic geometry

Use the exact family from [the genus-two completion](second-order-theta-unfolding.md), including its [continuation at the selected flavour](selected-theta-continuation.md). Let \(A\) be its genus-two Jacobian, \(C\subset A\) its smooth theta divisor, and \(E\subset A\) the elliptic subgroup in the physical shift direction. Put

\[
B=A/E,\qquad \pi:C\longrightarrow B,
\qquad \deg\pi=d=\operatorname{ord}\chi>2,
\]
\[
K=\ker\chi,\qquad M=|K|=N/d.
\tag{1}
\]

An ordinary fiber of \(\pi\) gives the \(d\) primitive roots. Each lifts to its complete \(K\)-orbit on the original torus, giving all \(N\) physical roots. A choice of origin on the elliptic torsor changes them by common translation only. Centering removes this direction in the original SU space.

The present local-order calculation is stated on the generic smooth stratum: the projection has two distinct simple ramification values \(r_1,r_2\), its three flavour-contact points are distinct and unramified, and there is no low-order flavour resonance. The selected nontorsion flavour has no such low-order resonance. Coincident branch or contact limits require their full limiting multiplicities and may create additional excess; they are not replaced by isolated generic points here.

Riemann–Hurwitz gives total ramification two. The exact theta identity gives the contact points \(W,P,\iota P\), with

\[
V=i(P)-i(W)\in E,
\qquad
\pi(W)=\pi(P)=\pi(\iota P)=:b_c.
\tag{2}
\]

Here \(W\) is Weierstrass. The complete shifted-theta divisors are

\[
D_V=[W]+[\iota P],\qquad D_{2V}=2[\iota P],
\tag{3}
\]

with the opposite shifts giving the reflected divisors. Thus there is one primitive contact target, with one three-root chain. It has exactly \(M\) original \(K\)-copies.

Choose a nonzero additive differential \(db\) on \(B\). At \(b_c\), local representatives can be ordered as

\[
u_p,\qquad u_m=u_p+\alpha+v,
\qquad u_q=u_p+2\alpha+u,
\]
\[
v=c_1(b-b_c)+O((b-b_c)^2),\qquad
u=c_2(b-b_c)^2+O((b-b_c)^3),
\qquad c_1c_2\ne0.
\tag{4}
\]

The simple and double orders in (4) follow from (3), because the three roots are simple in their elliptic fiber. The other short gap is \(u-v\). At a simple projection ramification, one primitive root pair instead has difference \(c\delta+O(\delta^2)\), with

\[
\delta^2=b-r_j,\qquad c\ne0.
\tag{5}
\]

All other root differences are regular at these generic points.

The hyperelliptic involution acts by inversion on \(B\). Its two generic ramification points are conjugate, and \(2b_c=0\) in a Weierstrass-based group coordinate. Therefore \(r_1+r_2=2b_c\). There is a degree-two elliptic function \(f_B\), unique up to scale, with

\[
\boxed{\operatorname{div}f_B=[r_1]+[r_2]-2[b_c].}
\tag{6}
\]

For example, one may take \(f_B(b)=\wp_B(b-b_c)-\wp_B(r_1-b_c)\).

## Full original gamma source

Keep the physical fugacities \(a=e^{2\pi i\alpha}\), \(p=e^{2\pi i\tau}\), \(x=a^2\), and \(v_f=p/a\). The complete unordered pair kernel is

\[
\mathcal W(z)=
\frac{\Gamma_e(a^2z;p,p)\Gamma_e(a^2/z;p,p)
\Gamma_e(v_fz;p,p)^2\Gamma_e(v_f/z;p,p)^2}
{\Gamma_e(z;p,p)\Gamma_e(1/z;p,p)}.
\tag{7}
\]

The source is

\[
\mathcal Z=\mathcal I_1^{N-1}\prod_{i<j}
\mathcal W(e^{2\pi i(u_i-u_j)}),
\tag{8}
\]

with the original SU Cartan factor retained. The Weyl normalization \(1/N!\), gauge-frame Jacobians, and logarithmic equation normalizations are not absorbed into an assertion that they equal one; their constant factors can be included explicitly when the current is formed.

In the local representatives of (4), the exact gamma product has orders

\[
\mathcal W(e^{2\pi i\varepsilon})
=c_0\varepsilon^2(1+O(\varepsilon)),
\]
\[
\mathcal W(e^{2\pi i(\alpha+\varepsilon)})
=c_1'(1+O(\varepsilon)),
\qquad
\mathcal W(e^{2\pi i(2\alpha+\varepsilon)})
=c_2'\varepsilon^{-1}(1+O(\varepsilon)),
\tag{9}
\]

where the constants are nonzero on the stated generic stratum. The first order comes from the two vector gamma poles at one. The second is regular because the potentially special repeated-flavour argument is \(p\), where \(\Gamma_e(p;p,p)\) is regular and nonzero. The last has the simple gamma pole at argument one from \(\Gamma_e(a^2/z)\).

Thus one three-root contact contributes \(u^{-1}\), not a pole from each of its two short gaps. Equation (4) makes its base order \(-2\). Exactly \(M\) long pairs are singular on the original torus; cross-copy differences have a nonzero \(K\)-shift and are regular. At each simple projection branch, the \(M\) vector double zeros become \(M\) simple zeros in the base coordinate by (5).

Every gamma zero or pole projects to a vector or flavour-contact divisor already listed. The full physical automorphy is

\[
\mathcal Z(u+\tau k)=\mathcal Z(u)\prod_i A_i^{k_i}.
\tag{10}
\]

All rows equal one on the exact family. Consequently (10), permutations, and common translations make (8) a meromorphic function on \(B\). Different period representatives may redistribute individual pair orders, but cannot change the complete source order. The common SU adjustment also leaves every pair difference unchanged.

It follows that

\[
\boxed{
\operatorname{div}_B\mathcal Z
=M([r_1]+[r_2]-2[b_c]),
\qquad \mathcal Z=C_Z f_B^M,
\qquad C_Z\ne0.}
\tag{11}
\]

The source divisor has degree \(2M\), not degree independent of rank. Its complete normal cancellation is the next step.

## Every contact opening

For each of the \(M\) physical triples introduce its own coordinates \(u_h,v_h\), together with its center and all other root coordinates. Make the independent substitutions

\[
\boxed{u_h=\sigma_hv_h^2\qquad(h\in K).}
\tag{12}
\]

The three actual row multipliers take the exact form

\[
A_{p,h}=U_{p,h}\sigma_h,
\qquad
A_{m,h}=\frac{U_{m,h}}{(1-\sigma_hv_h)^2},
\qquad
A_{q,h}=U_{q,h}\frac{(1-\sigma_hv_h)^2}{\sigma_h},
\tag{13}
\]

where all cross-copy interactions and other particles remain in holomorphic nonzero units \(U\). At a finite nonzero physical target, \(\sigma_h\) has a finite nonzero limit. Conversely, bounded nonzero limits of the rows force \(u_h/v_h^2\) to have that property. Thus (12) retains every finite-target opening direction near this contact; no common opening parameter is imposed on generic target roots.

All rows and their logarithmic derivatives are holomorphic in the resolved coordinates near the physical point. The input Jacobian is

\[
\det J_{\rm op}=\text{nonzero constant}\,
\prod_{h\in K}v_h^2.
\tag{14}
\]

The gamma source and volume transform as

\[
\mathcal Z\,d\mu
=\text{holomorphic nonzero unit}\,
\prod_h\sigma_h^{-1}\,d\sigma_h\,dv_h
\wedge d(\text{remaining coordinate}).
\tag{15}
\]

This is the exact source-pole cancellation before any normal inverse is taken. It does not assume that the resolved normal derivative is invertible.

## Nontrivial kernel-character block

The complete Jacobian on the \(K\)-invariant physical family decomposes under \(\widehat K\). For \(\psi\ne1\), its actual block \(B_\psi(b)\) has size \(d\times d\); every such block is retained. Monodromy permutes primitive roots and may shift their \(K\)-representatives. These operations conjugate \(B_\psi\), including the corresponding character phases, so \(\det B_\psi\) is a meromorphic scalar on \(B\).

At the contact, the Fourier transform of (14) gives one factor \(v^2\) in each character input block. Equation (13) makes the resolved derivative holomorphic. Therefore

\[
\boxed{\det B_\psi\text{ has pole order at most two at }b_c.}
\tag{16}
\]

There is no other possible pole.

At a simple vector collision, take the product of the \(M\) local two-root Weyl quotients. In each pair use its center and squared difference. The logarithmic map is a gradient. On the physical family, the saturated quotient gradient vanishes, so the Hessian transformation has no derivative-of-equation remainder:

\[
L=J_{\rm vec}^{\mathsf T}H_{\rm sat}J_{\rm vec}.
\tag{17}
\]

Each \(K\)-character receives one factor of \(\delta\) from the input Jacobian and one from the equation interpolation. Thus

\[
\det B_\psi=\delta^2\times
\text{holomorphic function},
\tag{18}
\]

at each ramification value. This conclusion includes a vanishing saturated determinant; invertibility has not been assumed.

The two required zeros and the pole budget (16) exhaust a nonzero meromorphic divisor on an elliptic curve. Hence the exact alternative is

\[
\boxed{
\det B_\psi\equiv0
\quad\text{or}\quad
\det B_\psi=C_\psi f_B,
\qquad C_\psi\ne0.}
\tag{19}
\]

If every nontrivial block is in the second case, then

\[
\boxed{
\frac{\mathcal Z}{\prod_{\psi\ne1}\det B_\psi}
=\frac{C_Z}{\prod_{\psi\ne1}C_\psi}\,f_B.}
\tag{20}
\]

This is a complete all-character identity, not a selected hard-mode product. It leaves the trivial \(K\)-character block, its one physical tangent mode, and its other \(d-2\) normal directions explicit. If a constant in (19) vanishes, the corresponding equations must remain in the larger excess current.

## Complete centered adjugate

There is a stronger invariant statement for all physical normal directions at once. Work in a fixed constant orthonormal frame of the original zero-sum root space, of dimension \(n=N-1\). Let

\[
L=D_uG\big|_{\sum_i du_i=0},
\qquad
v(b)=\frac{du(b)}{db}
\tag{21}
\]

with the common translation removed. The complete logarithmic map is symmetric, and \(Lv=0\).

On every regular fiber the centered tangent is nonzero. Indeed, if all primitive root velocities were equal, all \(d\) distinct points of the genus-two fiber would have the same constant tangent direction in the abelian surface. A holomorphic differential annihilating that direction would have at least \(d>2\) zeros on \(C\), contradicting \(\deg K_C=2\). This argument also applies at the unramified three-root contact. It prevents a hidden denominator from a vanishing centered tangent.

If the generic centered corank is greater than one, \(\operatorname{adj}L\equiv0\). This is the larger-excess alternative and must not be divided out. Otherwise the rank-one symmetric adjugate has the exact form

\[
\boxed{\operatorname{adj}L=F(b)\,v(b)v(b)^{\mathsf T}.}
\tag{22}
\]

Permutations are orthogonal in the centered frame, period carries are locally constant, and common translations have been removed. They transform both sides of (22) by the same conjugacy. Thus \(F\) is a single-valued meromorphic scalar on \(B\), for the fixed additive differential \(db\).

At the contact, \(LJ_{\rm op}=L_{\rm res}\) is holomorphic by (13). The algebraic adjugate identity gives

\[
\operatorname{adj}L
=\frac{J_{\rm op}\operatorname{adj}L_{\rm res}}
{\det J_{\rm op}}.
\tag{23}
\]

On the uniform physical branch, \(v_h\asymp b-b_c\). Equations (14) and (23) bound every adjugate entry by a pole of order \(2M\). Some centered tangent component is a unit there, so \(F\) has pole order at most \(2M\).

At a vector branch, (17) and \(\det J_{\rm vec}\asymp\delta^M\) imply

\[
\operatorname{adj}L
=(\det J_{\rm vec})^2
J_{\rm vec}^{-1}(\operatorname{adj}H_{\rm sat})
J_{\rm vec}^{-\mathsf T}
=O(\delta^{2M-2}).
\tag{24}
\]

At least one centered component of \(du/db\) has a genuine \(\delta^{-1}\) term. Therefore (22) has

\[
\operatorname{ord}_{r_j}F\ge M.
\tag{25}
\]

There are no other possible poles. The two zeros in (25) exhaust the contact pole budget. Consequently

\[
\boxed{
F\equiv0
\quad\text{or}\quad
F=C_F f_B^M,\qquad C_F\ne0.}
\tag{26}
\]

In the nonzero case,

\[
\boxed{\frac{\mathcal Z}{F}=\frac{C_Z}{C_F}
\quad\text{is constant on }B.}
\tag{27}
\]

Thus the complete leading source/normal scalar has divisor order zero, after keeping the zero-mode tangent tensor. This includes the primitive normal directions that (20) had left uneliminated. In the nonzero case the divisor argument also excludes any further regular normal degeneracy along this component. It does not prove that \(C_F\ne0\) at the selected rank-dependent physical parameters.

Under a constant change \(b'=cb\), one has \(F'=c^2F\). Hence the invariant leading object is the quadratic density

\[
\boxed{\frac{\mathcal Z}{F}(db)^2.}
\tag{28}
\]

It is not, by itself, the complete normal-residue one-form of the zero mode. Replacing the logarithmic equations by the original \(1-A_i\), or changing the fixed SU frame, retains its exact units and Jacobians; the corresponding nonzero constant normalizations belong in \(C_F\).

## Full first jet and period completion

The difference between (27) and a complete zero-mode current is concrete. Under an original period carry,

\[
\mathcal Z\longmapsto\mathcal Z e^{k\cdot G}.
\]

Its restriction to the physical curve is unchanged, as are \(L\) and \(F\), but its first normal derivative changes by

\[
\boxed{
\partial_n\mathcal Z\longmapsto
\partial_n\mathcal Z+
\mathcal Z\,k\mathbin{\cdot}(Ln).}
\tag{29}
\]

Such terms can survive the first-jet residue of a redundant normal denominator. The earlier [three-coset current calculation](continuous-zero-mode-geometry.md) gives an explicit nonzero carry residue of this kind. Thus the on-curve cancellation (27) cannot justify dropping the first normal jet or an old cap.

For the already established [proper trace of the original primitive period](primitive-bethe-trace.md), the correct completion is its full dynamically elliptic source. In a reference-root chart it is

\[
\boxed{\mathcal G_N=
\mathcal W_N\prod_{i\ne r}
\frac{\theta_p(z_iA_i)}{\theta_p(z_i)},
\qquad z_i=Z_i/Z_r.}
\tag{30}
\]

Under an original nome shift of a relative root, the ratio contributes \(A_i^{-1}\), exactly canceling \(\mathcal W_N\mapsto A_i\mathcal W_N\). This is off-shell ellipticity, not merely equality at \(A_i=1\). The first normal jet of the theta factors must be retained. It supplies the explicit correction to (29).

The fixed-reference source can have an asymmetric vector order. Therefore the vector transformation (17) for the current uses the entire finite Weyl/reference orbit, with the source, omitted equation, target, coordinate Jacobian, and residue orientation transformed together. The invariant averaged source has the full local Vandermonde square, and the complete finite quotient cancels it against the input and equation factors. This is the same exact complete-current transformation used in the linked three-coset note. A pointwise replacement of an unaveraged source by its restriction to the physical curve would not establish it.

The contact opening (12) retains all finite-target directions. The vector quotient retains all local sheets. These facts do not, alone, prove that a neighborhood of this genus-two component contains every generic-target branch assigned to its eventual packet, especially when another component or extra soft sector meets it. That isolation problem remains part of the proper trace.

## Both parameter-cover actions

The cyclic theta sections obey two transformations of their root divisor.

* If \(h\in H\) has \(\chi(h)=\zeta_d\), character covariance identifies \(a\mapsto\zeta_da\) with common translation of all roots by \(-h\), up to the common theta multiplier.
* The one-step cyclic transform follows by shifting the summation index:
  \[
  \mathcal Q(ta,t;z)=a^{-1}\mathcal Q_{-1}(a,t;z).
  \]
  The translated section \(\mathcal Q_{-1}\) is the common dual-point translate of \(\mathcal Q\), up to its fixed nonzero linear exponential multiplier.

The scalar projective factors do not change the root divisor. The common exponential factors cancel from the balanced Bethe ratio. Both transformations therefore act by common physical translations together with permutations and original-period representative carries. The SU Abel class is fixed throughout; its local re-centering changes no pair difference.

Consequently the complete scalar functions \(\mathcal Z\), \(F\), and \(\det B_\psi\) descend under both actions, with all representative carries treated by (10) and the corresponding Jacobian conjugacy. Their divisors must be counted on the primitive \(B\), not separately on each redundant parameter sheet.

For the full zero-target density, use (30) and the complete Weyl/reference grouping just described. Common translations leave the relative coordinates unchanged. The remaining period carries cancel off shell in (30), and permutations carry the whole current into its grouped reference orbit. Thus a complete packet invariant under these actions has a descended zero-target current. This is not a claim that its untwisted first-jet representative is separately periodic, or that packet isolation has already been proved.

The original theta parameter curve is the \(d^2\)-cover of this primitive base. Once the complete density is descended, the cover contributes its actual multiplicity or its quotient normalization, with logarithmic cost \(O(\log d)\). Pulling a divisor back to all \(d^2\) sheets multiplies its degree, but is unnecessary for the descended current and is not an additional source of normal divisor complexity.

## What is controlled

The generic-stratum divisor calculation gives the following exact hierarchy.

* The full gamma source has pole degree \(2M\): it is \(O(M)\), including every original \(K\)-copy.
* Each nonzero nontrivial \(K\)-character determinant has pole degree two. Dividing their complete product leaves the degree-two primitive factor (20).
* If the complete centered corank is generically one, the adjugate coefficient has the entire source divisor, and the leading combined scalar (27) is constant. If its coefficient vanishes identically, the larger excess must be retained instead of applying this division.

No lower bound for the constants \(C_\psi\) or \(C_F\), and no upper bound for the combined constant \(C_Z/C_F\), has been established. Their dependence on all physical parameters and rank remains. A fixed divisor does not bound an arbitrarily small normal constant.

The complete first normal jet in (30), its zero-mode residue, all intersections with other families, and the proper generic-target packet assignment also remain. Their polar degree and coefficient norm are not supplied solely by the genus-two projection or by (27). Equation (29) is the explicit obstruction to identifying the on-curve scalar with that full current.

All generic target roots, contact openings, vector sheets, SU factors, original-period carries, and original level, side, physical-base, deleted-corner, proper-face, and transport terms remain in the proper trace. No pressure bound or full-index conclusion is asserted. The next quantitative task would need a combined normalization anchor and the completed first-jet current; it has not been started in this batch.
