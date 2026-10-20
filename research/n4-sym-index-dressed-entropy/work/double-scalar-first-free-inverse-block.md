# First free inverse block

Date: 2026-10-20. A first free inverse auxiliary can be transported before expanding the positive primitive assignments. Its stopping weight is the winding difference of one prescribed sector and its damping translate. The inverse-root capture therefore has the same clipping function in every positive assignment. The competing auxiliary capture has an explicit three-slot-axis coefficient and its own transported clipping function. At color confluence, differentiating the clipping function produces a definite moving-face current; it must accompany the source derivative. All shared sector faces cancel for the actual common sweep. With the original unit-modulus roots, central sector cuts, and periodic height plateau, the inverse weight is constant across the whole root cloud; a common equal-modulus color wall therefore supplies a complete inverse-anchor block. These statements do not identify an already merged, assignment-dependent stopped component with this free-coordinate block. The deduction awaits independent review.

The primitive coefficient is equation (11) of [growing wall subset](double-scalar-growing-wall-subset.md). The label-dependent damping translation and its unchanged original-root trace are those of [damping-side exceptional prism](double-scalar-damping-prism.md). The required three-slot coefficient is the one used in [star cloud completion](double-scalar-star-cloud-completion.md).

## Primitive and free coordinate

Fix a positive primitive term

$$
\frac{(-1)^m\rho^m}{m!(D-m)!}\,
P_{D-m}(A^-_1,\ldots,A^-_{D-m}),
\qquad
\rho=\sum_{i,\ s\in S_w}\rho_{sv_i},
\tag{1}
$$

before evaluating its positive residues. Here \(S_w\) is the color set of the actual wall. Two-color attachment cancellation uses a wall containing both colors, as for the equal-modulus regulator, or a separately supplied complete pole patch with its common coefficient. Two distinct radial walls cannot be assigned one prewall polynomial merely by enlarging their annulus.

Expand only the residual polynomial into its actual closed-chain monomials and distinguish one still-free auxiliary label \(q\). Its chain and coefficient are then independent of which nodes are selected by \(\rho^m\). The physical density, including its original source and every remaining pair factor, is left intact. The following operation is linear in each residual monomial and hence in the residual polynomial itself.

Choose a local additive logarithm \(q=e^{2\pi iz}\). A closed negative-phase sector is

$$
C_q=\partial R,\qquad
R=I\times[h_0,h_1],
\qquad
I=[\theta_0,\theta_1].
\tag{2}
$$

The prescribed translation of this physical label is \(z\mapsto z+i\sigma h\), with \(h>0\) and \(\sigma=\operatorname{sign}\lambda\). It gives \(R_h=R+i\sigma h\) and \(C_{q,h}=\partial R_h\). Use the same \(h\) on adjacent sectors, as in the actual damping construction.

Define the winding difference

$$
\boxed{
n_q(z)=\mathbf1_R(z)-\mathbf1_{R_h}(z).
}
\tag{3}
$$

It is a signed function with values in \(\{-1,0,1\}\) away from the boundaries. Boundary contacts use the inherited joint punctured-current limit; no independent value of the indicator is assigned on a polar contact.

Assume first that the only \(q\)-poles in this swept phase patch are the inverse original-root nodes and the forward positive-auxiliary nodes,

$$
q=w_j/b,\qquad q=cx_a,\qquad b,c\in\{t,u\},
\tag{4}
$$

where \(x_a\) is one of the \(m\) positive primitive variables. Other physical pole families, if present, must be included in the same residue sum; they cannot be absorbed into a holomorphic spectator source. The formula below applies to a full local block satisfying (4).

## Exact transport and mixed term

Use the full physical \(Q\) and its logarithmic residue \(R_s\). Write \(\mathcal D(V,X,q;\mathcal X)\) for the full density without the \(dq/(2\pi iq)\) measure. The original Fourier factor is

$$
\Phi_\lambda(V)
=\exp\!\left(2\pi i\lambda
\sum_{\text{original labels}}z_j\right).
\tag{5}
$$

It is independent of every auxiliary coordinate. At fixed generic \(V,X\), the residue theorem gives

$$
\begin{aligned}
\int_{C_q}\mathcal D\,\frac{dq}{2\pi iq}
-\int_{C_{q,h}}\mathcal D\,\frac{dq}{2\pi iq}
={}&-\sum_{j,b}R_b\,
n_q(z_{w_j}-\ell_b)\,\mathcal D^-_{j,b}\\
&+\sum_{a,c}R_c\,
n_q(z_{x_a}+\ell_c)\,\mathcal D^+_{a,c},
\end{aligned}
\tag{6}
$$

where \(\ell_s=(\log s)/(2\pi i)\), and

$$
\mathcal D^-_{j,b}
=\left.\frac{\mathcal D}{Q(q/w_j)}\right|_{q=w_j/b},
\qquad
\mathcal D^+_{a,c}
=\left.\frac{\mathcal D}{Q(q/x_a)}\right|_{q=cx_a}.
\tag{7}
$$

The opposite signs in (6) are the actual inverse and forward logarithmic residue signs. Neither term replaces the physical source by a scalar activity.

Pair (6) with \(\rho^m/m!\) before expanding the positive nodes. In the first line, the clipping function

$$
\boxed{n^-_{j,b}(w_j)=n_q(z_{w_j}-\ell_b)}
\tag{8}
$$

does not involve a positive assignment. It multiplies the complete positive primitive with its unchanged coefficient. In particular, the cross attachment and fork attachment which have identical physical slots at a same-side collision have the same factor (8). Their source-preserving core-residue cancellation remains valid with this clipping and with the original-root faces retained.

The second line has \(m\) equivalent choices of \(a\), so its normalization is \(1/(m-1)!\). At a subsequent primitive node \(x_a=sv_i\), the full density contains \(Q(cs)\). It kills \(c\ne s\) by the exact wheel zero \(Q(tu)=0\). The surviving coefficient and clipping are

$$
\boxed{
C_{3,s}=R_s^2Q(s^2),
\qquad
n^+_{i,s}(v_i)=n_q(z_{v_i}+2\ell_s).
}
\tag{9}
$$

Thus the mixed part of (6), after these two residues, is

$$
\boxed{
\frac1{(m-1)!}\sum_{i,\ s\in S_w}
C_{3,s}\,n_q(z_{v_i}+2\ell_s)
\int_{\rho^{m-1}}
\mathcal D_{i,s}^{(3,+)}.
}
\tag{10}
$$

**Correction, 2026-10-20.** Equation (10) describes the isolated pure-axis contribution, with all other positive-parent divisors separated. It is not the full mixed term for an arbitrary \(\rho^m\). At the positive fork \(x_1=tv,x_2=uv\), the shared node \(q=ux_1=tx_2=tu\,v\) has two scalar poles and only one wheel zero, leaving a nonzero square residue. The complete unexpanded equation (6) must be retained before that limit. The exact coefficient and the resulting common-block transport are in [simultaneous inverse transport](double-scalar-simultaneous-inverse-transport.md), equations (18)–(21). The inverse-root clipping, plateau completeness, and face identities below are unchanged.

Here \(\mathcal D_{i,s}^{(3,+)}\) is the exact remaining density with the physical alphabet \(\{v_i,sv_i,s^2v_i\}\) substituted, its three internal pair factors removed into \(C_{3,s}\), and every other interaction and source factor retained. The remaining positive contours in (10) have their inherited prescription. Replacing them by a broader common contour could cross further poles and is not part of this identity.

Equations (6)–(10) are initially read where the pole nodes clear the sector boundaries and each other. On contact, they denote the complete joint current obtained from the finite contours. Taking a residue of a discontinuous indicator at a boundary, term by term, is not a replacement for that current.

The mixed term (10) is the concrete correction encountered when the free \(q\) transport is placed before the positive assignment expansion. Its original marked root is \(v_i\), not \(s^2v_i\). Conversely the inverse three-slot axis marks its original upper root. Changing one mark into the other would change (5); these opposite-axis terms have not been canceled by relabeling their alphabets.

## Stopping face

For \(z=\theta+iy\), put

$$
J_h(y)=
\mathbf1_{[h_0,h_1]}(y)
-\mathbf1_{[h_0+\sigma h,h_1+\sigma h]}(y).
\tag{11}
$$

Then \(n_q(\theta,y)=\mathbf1_I(\theta)J_h(y)\). Its complete distributional derivative is

$$
\begin{aligned}
dn_q={}&
\bigl[\delta_{\theta_0}(\theta)
-\delta_{\theta_1}(\theta)\bigr]J_h(y)\,d\theta\\
&+\mathbf1_I(\theta)
\bigl[
\delta_{h_0}(y)-\delta_{h_1}(y)
-\delta_{h_0+\sigma h}(y)
+\delta_{h_1+\sigma h}(y)
\bigr]\,dy.
\end{aligned}
\tag{12}
$$

This retains the angular and radial sides of both rectangles. Their overlap has already canceled in the winding difference. Pulling (12) back by \(z_{w_j}-\ell_b\) gives every clipping face of the inverse-root branch; pulling it back by \(z_{v_i}+2\ell_s\) gives every clipping face of the mixed three-slot branch. These are actual sides of the prescribed free-\(q\) sweep.

For example, if \(\ell_b=\phi_b-i\delta_b\), then

$$
n^-_{j,b}(w_j)=
\mathbf1_I(\operatorname{Re}z_{w_j}-\phi_b)
\left[
\mathbf1_{[h_0,h_1]}(\operatorname{Im}z_{w_j}+\delta_b)
-\mathbf1_{[h_0+\sigma h,h_1+\sigma h]}
(\operatorname{Im}z_{w_j}+\delta_b)
\right].
\tag{13}
$$

This is the explicit capture-time condition. It is not a history-dependent choice of a new interval for \(w_j\).

If the original-root chain has boundary, multiplication by (13) retains both its original boundary and the pulled-back faces (12). At a common endpoint their intersection belongs to the joint current. No extension to an uncut root path has been made. The original roots remain on their inherited damping paths, so (5) still has modulus at most one on the limiting strata.

## Color difference with its moving cut

The two weights \(n_q(z_w-\ell_t)\) and \(n_q(z_w-\ell_u)\) generally differ. Their difference must not be discarded when pairing the scalar residues.

Write \(\alpha=\log t\), \(\beta=\log u\), and take the common-node path

$$
s_\tau=\beta+\tau(\alpha-\beta),
\qquad 0\le\tau\le1,
\qquad
(t_s,u_s)=(e^s,tu\,e^{-s}).
\tag{14}
$$

Let \(A_s\) be the regular coefficient obtained by removing the simple color pole of the inverse-root activity. Thus the paired inverse-root term is exactly the divided difference of

$$
K_s(V)=A_s(V)\,
n_q\!\left(z_w-\frac{s}{2\pi i}\right),
\tag{15}
$$

where \(A_s\) contains the complete common-node physical source and remaining primitive current. At the two endpoints its coefficient is chosen so that \(A_\alpha/(\alpha-\beta)\) and \(A_\beta/(\beta-\alpha)\) reproduce the two inverse residues. This choice is regular at \(\alpha=\beta\).

Put \(f_\tau=z_w-s_\tau/(2\pi i)\) and \(v=-(\alpha-\beta)/(2\pi i)\). As a current on the fixed original-root domain,

$$
\boxed{
\frac{K_\alpha-K_\beta}{\alpha-\beta}
=\int_0^1
\left[
n_q(f_\tau)\,\partial_sA_{s_\tau}
+\frac{A_{s_\tau}}{\alpha-\beta}
D_vn_q(f_\tau)
\right]d\tau .
}
\tag{16}
$$

Here \(D_v=(\operatorname{Re}v)\partial_\theta+
(\operatorname{Im}v)\partial_y\) is a real directional derivative of the winding function. Its entire face content is explicit in (12). Each face coefficient after division by \(\alpha-\beta\) has modulus at most \(1/(2\pi)\). There is no additional inverse color-gap coefficient hidden in this moving-cut term.

The analogous mixed-axis formula uses \(f_\tau=z_v+2s_\tau/(2\pi i)\), so its directional coefficient has modulus at most \(1/\pi\). It retains the same original mark \(v\). Along an equal-modulus color interpolation only the angular part of (12) moves; a general exterior interpolation also moves the radial cut.

Equation (16) separates the actual first source derivative from the omitted endpoint current. It makes no norm claim for the other factors restricted to those faces. The Fourier factor (5) is kept outside the color derivative because all original-root coordinates are held fixed. Parametrizing a moving face later must preserve that marked phase.

## Shared-face cancellation

Let adjacent closed auxiliary sectors partition a larger rectangle \(R\), and apply the same physical-label translation to each. Their winding functions satisfy

$$
\sum_\nu n_{q,\nu}
=\mathbf1_R-\mathbf1_{R+i\sigma h},
\qquad
\sum_\nu dn_{q,\nu}
=d\mathbf1_R-d\mathbf1_{R+i\sigma h}.
\tag{17}
$$

On a shared angular side, the two delta terms in (12) have opposite signs and the same radial factor. On a shared radial side they have the same cancellation. In the inverse term they multiply exactly the same density evaluated at \(q=w/b\); in the mixed term they multiply exactly the same density evaluated at \(q=s^2v_i\). Equation (1) supplies the same primitive coefficient. Thus (17) cancels the actual shared-sweep face current, including the moving-color term in (16), before any estimate. The outer faces in (17) remain.

An artificial partition of the original-root domain has the corresponding exact cancellation only for this entire common block. On a shared root face, the two copies of (6), including its inverse, mixed, and terminal pieces, have identical traces and opposite outward orientation. Their cut flux cancels. A local regular-minus-polar representation may be used there, but both pieces must be retained: the polar cut alone need not cancel. Original outer-root faces and the genuine swept-boundary faces (12) are not artificial partitions.

## Original plateau geometry

The original sector construction gives more than an arbitrary rectangle. In the notation of [sector support](double-scalar-sector-support.md), all original-root arguments lie in \([-\Theta_0,\Theta_0]\), while every central/complement cut lies at \(\pm\Theta_a\), with

$$
\Theta_0<\Theta_{\min}<\Theta_a<\Theta_{\max},
\qquad
\operatorname{dist}(\arg b,2\pi\mathbb Z)>2\Theta_{\max}.
\tag{18}
$$

The same separation holds for two scalar steps. Consequently every inverse-root angle

$$
\arg w_j-\arg b
\tag{19}
$$

lies strictly inside the complementary sector, at distance at least \(\Theta_{\max}-\Theta_0>0\) from its central cuts. No new cut through the light phase near \(-2\pi/3\) is needed.

Choose the negative plateau of the periodic physical-angle height function from [cubic contour norm](double-scalar-cubic-contour-norm.md) to contain the union of the compact angle intervals (19), for both colors and their selected interpolation, with a positive margin. It can also contain the positive three-slot image angles \(\arg v_i+2\arg s\), which lie near the same negative cubic phase. Use the option in that construction which keeps each known initial radial offset and adds the same plateau increment \(h_-\). The offset is then an \(O(D\delta)\) level error; it does not alter angular membership.

Globally the complementary sector has the prescribed nonconstant periodic increment \(h(\theta)\). There is no subdivision at the plateau ends. Its exact winding function is

$$
n_q(\theta,y)=\mathbf1_I(\theta)
\left[
\mathbf1_{[h_0,h_1]}(y)
-\mathbf1_{[h_0+\sigma h(\theta),\,h_1+\sigma h(\theta)]}(y)
\right].
\tag{19a}
$$

This replaces the constant-height formula (3) for that global sweep. Other phase families, such as forward original-root poles in the positive plateau, remain in the full global residue sum with this same winding function. The following completeness assertion selects its inverse-root summand; it does not assert that the two families in (4) exhaust the global complementary sector. Its deformed radial-side currents are

$$
-\delta_{h_0+\sigma h(\theta)}(y)
\bigl(dy-\sigma h'(\theta)d\theta\bigr)
+\delta_{h_1+\sigma h(\theta)}(y)
\bigl(dy-\sigma h'(\theta)d\theta\bigr),
\tag{19b}
$$

in addition to the two initial radial sides and the inherited angular sides. Thus the transition-arc faces are retained rather than replaced by extra cuts. The residue identity (6), directional formula (16), and shared-face cancellation remain valid with (19a). On the inverse plateau \(h=h_-\) and \(h'=0\), so the simple rectangular formulas apply exactly to the root nodes.

This argument is made at the original primitive stage, where \(|w_j|=|v_i|=1\), before moving an original root onto a roof or endpoint curtain. On the entire inverse plateau, the transported annular sector has a constant height increment. Hence (13) reduces exactly to

$$
\boxed{
n^-_{j,b}=J_{h_-}(\delta_b),
\qquad
\delta_b=\frac{\log|b|}{2\pi},
}
\tag{20}
$$

independently of \(j\) and of the original-root angle. Similarly, on the stated plateau,

$$
\boxed{
n^+_{i,s}=J_{h_-}(-2\delta_s),
}
\tag{21}
$$

independently of the positive primitive anchor \(i\). These constants may be \(0,1\), or \(-1\); completeness means that the entire corresponding anchor cloud has that coefficient, not that every chosen transport crosses it with coefficient one.

If the primitive wall and color path have \(|t|=|u|\), (20) has the same value for both colors, and (21) does too. The inverse-root term in (6) is therefore that single constant times the complete inverse-anchor residue sum. The moving angular cut in (16) is absent on this cloud, and its radial cut does not move along the equal-modulus interpolation. Thus the complete inverse-cloud contour representation can be used for this first-free block without dropping a partial-anchor stopping face.

For distinct radial color paths, the radial membership can change at a side of the actual sweep. Equation (12) retains that event, simultaneously for the full unit-modulus root cloud. It does not authorize replacing different primitive prewall polynomials by one common polynomial. If roots already lie on endpoint curtains, their imaginary parts vary and (20) no longer follows; the full clipping function (13) must then be retained.

## Count and scope

One free-\(q\) operation introduces at most one new original anchor on each inverse-root branch. Its mixed branch (10) uses an original leaf already selected by the positive primitive. The face operation introduces no additional physical label. Repeating such operations for at most \(D\) originally free auxiliary labels therefore gives \(O(D)\) new original marks and \(O(D)\) local sweep events; each event has the fixed side list (12). The primitive normalization and the factor \(1/(m-1)!\) in (10) have been retained exactly.

This is an actual common-block cancellation for a first free coordinate with the prescribed sector translation and pole list (4). A component which already carries a history-dependent merged-root constraint can have additional inherited clipping. Its translation is not described by the single rectangle (2), and its stopped current has not been replaced by (6). Such a component requires its own mixed sweep and face assembly. Likewise, this note does not bound the remaining three-slot polar current, assert that all its nonreturn denominators clear a whole root cube, or remove the outer faces left in (17).
