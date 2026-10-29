# Quantitative first jet of the genus-two density

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. Status: a new complete-normal inverse bound on the regular curve and end boundaries, followed by an explicit first-normal-jet bound for the dynamically elliptic source. The whole target-level assignment remains a separate interface. The exploration entry, sixteenth coordination, and report completion requirement were read in full. The path was checked absent before writing. No parameter scan or unchanged certificate was run.

The estimate below does not leave a normal derivative as an unknown input. A complete standard-product anchor controls the adjugate coefficient; a degree-two theta product transports it across the finite edge; an actual cofactor estimate then bounds the normal inverse. Direct logarithmic derivatives and a quantitative Cauchy radius bound the full first normal jet. The tiny smoothing parameter occurs only to a fixed power.

The result applies to a genus-two family admitted by the quantitative corank-one anchor. In particular it applies when the enlarged retained set from [the joint hard theorem](genus-two-joint-hard-estimate.md) consists of the selected inverse pair. The [weighted normal criterion](genus-two-normal-constant-estimate.md) supplies additional admitted cases. A remaining joint soft map is not divided out by this argument.

## Explicit scale and endpoint

Keep every original SU, gamma, equation, reference, and Weyl normalization. Write

\[
P=C\{1+Y+\log(NT+e)\},\qquad
\ell_\mu=\log^+(1/|\mu|),\qquad M=N/d,
\tag{1}
\]

where \(\mu=t_{H,\chi}\) is the nonzero cyclic smoothing parameter at the unchanged selected flavour. Constants in \(P\) may increase by a fixed factor. Put

\[
B_H=\log^+|\mathscr D_H|^{-1}+C(N+P),
\qquad
\boxed{S_H=B_H+CNP+C\ell_\mu.}
\tag{2}
\]

The complete standard theorem and the two-sided scalar normalization in [the node anchor](genus-two-anchor-estimate.md) give

\[
B_H=o(N^2),\qquad NP=o(N^2),\qquad
\ell_\mu=O(N(E_N+\log N)+P)=o(N^2).
\tag{3}
\]

Let

\[
\boxed{\mathfrak A_\Gamma=|C_Z/C_F|}
\tag{4}
\]

in the fixed original \(u\) frame and for \(db=da/(2\pi ia)\). The admitted node anchor proves that \(C_F\ne0\) and bounds (4); it is not an assumed generic nonvanishing.

The new coefficient estimate is

\[
\boxed{
|D_j(0,b)|+
\max_k|\partial_{\varepsilon_k}D_j(0,b)|
\le \mathfrak A_\Gamma e^{CS_H}.}
\tag{5}
\]

Here \(D_j\) is the actual complete normal-trace density in the coordinates
\((\varepsilon_i=G_i\ (i\ne j),b)\), with the dynamically elliptic proper source and all equation units retained. The rows are centered logarithmic Bethe rows in a fixed constant SU frame. A chart chooses a quantitatively nonzero tangent component \(v_j\). Equation (5) holds on the regular complement of complete end boxes and on their surrounding regular boundaries. Ordinary resolved vector and unramified contact charts have the corresponding continued estimate. Simultaneous and excess ends remain complete boundary groups; no individual singular residue inside them is estimated or omitted.

For a primitive two-row chart, the same bound gives the explicit zero-mode inequality

\[
\boxed{
|\eta_{jk}|
\le \mathfrak A_\Gamma e^{CS_H}
\bigl(|L_{jk}|^{-1}+|L_{jk}|^{-2}\bigr)|db|.}
\tag{6}
\]

The actual quantities \(L_{jk}\), the exact row-transition term, and the precise complete-current qualification are given below. Thus (5) is a bound for the needed derivative, while (6) leaves only the separately identified zero-mode level geometry.

## Admitted absolute normal anchor

The adjugate coefficient is defined by

\[
\operatorname{adj}L=F_u\,v v^{\mathsf T},
\qquad
L=D_uG\big|_{\sum_i du_i=0},\qquad
v=du/db.
\tag{7}
\]

At the balanced node, the anchor calculation gives the full outside-pair determinant, with distortion at most \(e^{CN}\), and the remaining scalar normal coefficient between \(e^{-P}\) and \(e^P\). The tangent square cancels exactly in defining \(F\). In quotient displacement coordinates its coefficient is

\[
F_z=\text{unit}\cdot\det D\,\varkappa,
\qquad e^{-P}\le|\text{unit}|,|\varkappa|\le e^P.
\]

The exact original-frame restoration is \(F_z=\omega^NF_u\). Combining this with every factor
\(\lambda_\psi=2\pi i\omega\Lambda_\psi\) in \(\det D\), and using the complete selected product rather than a power of its smallest factor, yields

\[
\boxed{|F_u(b_*)|\ge e^{-B_H}.}
\tag{8}
\]

Indeed, the omitted retained pair has modulus below one in the original normalization, so the outside-pair product is at least \(|\mathscr D_H|\). The remaining powers of \(2\pi\), \(\omega\), and the fixed two-column node frame cost only \(C(N+P)\). Formula (8) follows from the same proved anchor as (4); it is the additional absolute information that a bound for \(\mathfrak A_\Gamma\) alone would not supply.

The weighted anchor has the same complete-product lower estimate whenever its stated criterion holds. No estimate here applies when the normal coefficient is identically zero or when the still-retained joint map has larger corank.

## Finite edge instead of the full cylinder height

The root-box theorem in [the complete source estimate](genus-two-source-estimate.md) supplies all required geometric upper bounds. Every primitive contact or ramification value has a raw parameter representative

\[
e^{-P}\le |A_e|\le e^P.
\tag{9}
\]

The contact representative \(A_c\) is explicit and independent of \(\rho\). If both \(A\) and \(\rho/A\) are smaller than \(e^{-P}\), the complete section has one separated simple root near each standard root. Thus the long middle annulus has no end. One cyclic deck action moves the other end into (9).

Choose complete unions of small parameter disks around all \(d\) first-deck translates of the at most three primitive end values. Their radius can be a sufficiently small fixed power of \(e^{-P}/d\). Overlapping disks are grouped, not separated. Their outer boundaries stay at distance at least that radius from every end in the group. The source estimate's first-through-third root-jet anchor and degree-two contact Wronskians then give

\[
\boxed{
\text{every nonfactored original pair gap}\ge |\omega|e^{-CP},
\qquad
\|D_u^kG\|\le e^{CP}\quad(1\le k\le3)}
\tag{10}
\]

on the regular boundaries and their fixed-size root collars. Matrix dimension factors are included in \(P\). The same estimates hold on the regular complement. Near-polar factors are kept in their complete root clusters. The local ramification order is at most three, so taking fixed powers of the geometric scale absorbs every root-coordinate conversion. No estimate multiplies a root-separation logarithm by \(d\) before the matrix cofactor step.

Normalize the primitive divisor function by \(f_B(b_*)=1\). In the nonconstant case use

\[
x=(A/A_c)^d,\qquad q_B=\mu^d,
\]
\[
\boxed{
f_B(A)=c_*
\frac{\theta_{q_B}(x/x_1)\theta_{q_B}(x/x_2)}
{\theta_{q_B}(x)^2},\qquad x_1x_2=1.}
\tag{11}
\]

The representatives of the two zeros can be chosen in the finite edge; if they coincide, their multiplicities are retained. If the ramification divisor cancels the contact divisor completely, take \(f_B=1\). The relation \(x_1x_2=1\) is the elliptic Abel condition after choosing these finite-edge representatives. The much smaller \(q_B\) prevents an additional nonzero period power from occurring in that choice.

At the balanced node, all three theta arguments in (11) lie in the middle annulus, where the nonzero product tails are uniformly close to one. Hence \(c_*\) has a bounded logarithm. In the finite edge,

\[
\theta_{q_B}(x)=(1-x)
\prod_{n\ge1}(1-q_B^nx)(1-q_B^n/x).
\]

The tail is bounded above and below by fixed constants, after increasing \(P\). On the selected regular boundaries,

\[
1-(A/A_e)^d
=-A_e^{-d}\prod_{\zeta^d=1}(A-\zeta A_e)
\]

has upper and lower logarithmic size \(CdP\). This uses only distance from the complete end disks, and not separation between their centers. The same estimate holds in the long end-free annulus by the product formula. Therefore

\[
\boxed{e^{-CdP}\le |f_B|\le e^{CdP}}
\tag{12}
\]

on the regular region under consideration. The closed divisor identity is \(F_u=F_u(b_*)f_B^M\). Since \(Md=N\), (8) and (12) give

\[
\boxed{|F_u(b)|\ge \exp[-B_H-CNP].}
\tag{13}
\]

The cost is \(NP\), not \(Md\log(1/|\mu|)\). The normalized torus height is never used as a Green-function loss.

### Three selected velocities

The coefficient estimate can use one fixed two-plane of target combinations after passing to the ordered three-point primitive fiber product. The analytic conditioning needed for that construction is

\[
\boxed{
\|(v_{i_1},v_{i_2},v_{i_3})\|
\ge \frac{e^{-CP}}{d\sqrt N}\,\|v_{\rm full}\|}
\tag{13a}
\]

for any three distinct primitive roots on the regular region. The full norm includes all \(M\) original copies.

In the node annulus the three leading rows are

\[
v_{i_j}=2\pi i\{r_+a\zeta_j-r_-b\zeta_j^{-1}\}
+O(e^P\max(|a|,|b|)^2),
\qquad \zeta_j^d=1,
\]

with distinct \(\zeta_j\). The matrix with rows \((\zeta_j,\zeta_j^{-1})\) has a two-by-two minor of modulus at least \(c/d\): three distinct roots of unity cannot all be an antipodal pair. Its smallest singular value is therefore at least \(c/d\). The two tangent scales have size between \(e^{-P}\) and \(e^P\). Reducing the geometric node radius by a fixed power of \(e^{-P}\), which already absorbs \(d\le N\), makes the remainder smaller than this lower bound. Comparison with the full \(N\)-root Hermitian norm gives (13a).

In the finite edge, the normalized root equation has \(|Q_A|\ge e^{-CP}\), fixed derivative upper bounds, and the regular root-gap lower bounds from (10). Hence every primitive \(|du_i/db|\) is between \(e^{-CP}\) and \(e^{CP}\). Comparison with the full norm gives the stronger bound \(e^{-CP}/\sqrt N\). These two regions prove (13a) without a growing-order derivative or a factor \(d\ell_\mu\).

## A complete normal inverse

In the finite edge, the local root equation has \(|\partial_AQ|\ge e^{-CP}\) and fixed-derivative upper bounds. Together with \(|A|\ge e^{-P}\), this bounds at least one original tangent component below by \(e^{-CP}\). The fixed Abel class makes the sum of the root velocities zero, so no uncontrolled common-translation subtraction is introduced.

On the long near-standard annulus, the node root expansion gives

\[
v=2\pi i(aS_a-bS_b),\qquad ab=\mu.
\]

Its leading two complete character vectors are distinct because \(d>2\), and are orthogonal for the Hermitian norm. The uniform theta-node derivative bound makes the nonlinear remainder smaller after choosing the geometric annulus radius. Consequently

\[
\max_j|v_j|^2
\ge \frac{e^{-CP}}N\max(|a|^2,|b|^2)
\ge \frac{e^{-CP}}N|\mu|.
\tag{14}
\]

Choose a maximal component in a fixed centered SU frame. The corresponding principal normal minor \(H_j\) has the exact determinant

\[
\boxed{\det H_j=F_u v_j^2.}
\tag{15}
\]

Its entries obey (10). A cofactor has size at most \((N-2)!e^{CNP}\). Equations (13)–(15) therefore prove the actual inverse estimate

\[
\boxed{
\|H_j^{-1}\|
\le\exp[B_H+CNP+C\ell_\mu]
\le e^{CS_H}.}
\tag{16}
\]

On finite-edge regular boundaries the \(\ell_\mu\) term is unnecessary. It is kept in the uniform notation. The only smoothing inverse comes from the one tangent square in (15); it is not raised to the matrix size.

This is a full \((N-2)\)-normal estimate. It includes every nontrivial \(K\)-block and every primitive normal direction. It neither transports separate inverses around the long cylinder nor estimates a product by \(m_\chi^{-(N-3)}\).

## Actual normal coordinates and Cauchy radius

Let \(G_i=\log A_i\) in the chosen constant centered frame. Use the \(N-2\) rows other than \(j\) as local normal target coordinates, and extend the additive curve coordinate \(b\) holomorphically to the local root chart. Normalize the extension by \(db(v)=1\). The inverse and tangent bounds give such a local extension with fixed-order norms at most \(e^{CS_H}\).

The determinant of the full coordinate change is not an unknown normal unit. Expanding its last row and using (7) gives

\[
\boxed{
\det\frac{\partial(G_{\widehat j},b)}{\partial u}
=\pm F_u v_j.}
\tag{17}
\]

The signs and fixed frame factors remain in the density. The proper source is

\[
\mathcal G_N=
\mathcal W_N\prod_{i\ne r}
\frac{\theta_p(z_iA_i)}{\theta_p(z_i)}.
\tag{18}
\]

At the physical curve it equals the original \(\mathcal W_N\). Hence the complete normal-trace density obeys the exact calibrated value

\[
\boxed{D_j(0,b)=\pm(C_Z/C_F)/v_j,}
\tag{19}
\]

with the unchanged Cartan, SU, and measure conventions included. Equation (19) is used only as the value to which the actual nearby density is compared.

There are direct off-curve derivative bounds. The original nome stays in a compact physical range, and (10) keeps every unfactored gamma or theta divisor away. Therefore the logarithmic derivative of the complete gamma product is bounded by \(e^{CP}\). Every removed physical factor is replaced by its explicit analytic unit in an end chart. For the dynamic correction, its full first derivative at the curve is

\[
\boxed{
d\log(\mathcal G_N/\mathcal W_N)
=\sum_{i\ne r}\frac{z_i\theta_p'(z_i)}{\theta_p(z_i)}\,dA_i.}
\tag{20}
\]

All terms in (20) are retained. On regular charts they have the same upper bound. Vector quotients use the full Weyl/reference average before canceling the Vandermonde square, as in the completed-current input.

For every actual normal block,

\[
d\log\det H=\operatorname{tr}(H^{-1}dH).
\tag{21}
\]

Combining (10), (16), and the implicit-coordinate derivative gives a bound \(e^{CS_H}\) for (21) and for the fixed second derivatives needed in the normal coordinate Jacobian. Summing over all modes contributes a factor at most \(N\); it does not multiply an inverse logarithm by \(N\).

Choose a root-normal radius, then its actual target radius, sufficiently small that

\[
\boxed{r_u\ge e^{-CS_H},\qquad
r_\varepsilon\ge e^{-CS_H},}
\tag{22}
\]

and \(\|H_j^{-1}\delta H_j\|\le1/(10N)\) and every complete logarithmic density variation is at most one. The quantitative inverse theorem with (10), (16) gives (22): its radius uses only a fixed number of inverse factors. Integrating (20)–(21) on this polydisk proves

\[
\sup_{|\varepsilon|<r_\varepsilon}|D_j(\varepsilon,b)|
\le e\,|D_j(0,b)|
\tag{23}
\]

after including the coordinate units. Cauchy in one normal target coordinate now proves (5). This does not insert the inverse polydisk volume \(r_\varepsilon^{-(N-2)}\). The normal Jacobian has already been evaluated in (17); only a fixed first derivative is taken.

The exact conversion to the original denominators contributes

\[
\prod_i\frac{G_i}{1-A_i},\qquad
d\log\frac{G_i}{1-A_i}\bigg|_{G_i=0}=-\frac12dG_i.
\tag{24}
\]

Its value and full first jet have the same bound and are included in (5). It is not legitimate to replace this product by its curve value before differentiation.

## Primitive zero-mode form and transition

Set all normal targets except \(\varepsilon_k=h\) to zero. The remaining actual row has the exact form

\[
G_j=hL_{jk}(h,b),\qquad
\boxed{L_{jk}(0,b)=-v_k/v_j.}
\tag{25}
\]

The last equality is the full left-kernel relation. The reduced carrier is

\[
\Psi_{jk}=
\frac{D_j(h,b)\,dh\wedge db}
{(2\pi i)^2h^2L_{jk}(h,b)}.
\tag{26}
\]

The actual first-normal-jet residue is

\[
\boxed{
\eta_{jk}=
\left.\partial_h\left(\frac{D_j}{L_{jk}}\right)\right|_0
\frac{db}{2\pi i}.}
\tag{27}
\]

The implicit-coordinate bounds also give \(|\partial_hL_{jk}|\le e^{CS_H}\). Thus (5) proves (6), with no remaining unknown normal derivative. In particular the coefficient norm on an actual regular level with \(|L_{jk}|\) bounded above and below is at most \(\mathfrak A_\Gamma e^{CS_H}\).

Changing from a moving \(L\)-level to a fixed curve parameter retains the exact differential

\[
\boxed{
K_{jk}=\left.\frac{D_j L_h}{L L_b}\right|_0,
\qquad
|K_{jk}|\le
\mathfrak A_\Gamma e^{CS_H}|L|^{-1}|L_b|^{-1}.}
\tag{28}
\]

Every seam and end term of \(d_bK_{jk}\) remains in the current. A primitive-row zero can occur away from a physical end; it is not removed by saying that \(C_Z/C_F\) is constant. The separate level/current argument must retain all inverse branches and choose or group its critical levels. Its remaining geometric denominator is precisely \(L_b\), not an unestimated normal derivative.

## End completion and all copies

An ordinary end below means an ordinary root box separated from every other end by the fixed geometric scale. Closer or coincident ends belong to one merged complete group; their individual small first derivatives are not inverted.

At an ordinary contact, make every independent substitution \(u_h=\sigma_hv_h^2\). The full source pole and input Jacobian cancel before normal division. The row units, their fixed derivatives, and their coefficient normalizations are controlled by the root boxes of the source estimate. The complete adjugate factor cancels the full \(2M\) contact order. In the corank-one stratum this gives the same normal inverse and Cauchy estimate in the resolved coordinates, with a change \(CNP\) in the exponent.

After the other normal equations are solved, choose the endpoint row as the primitive normal equation \(h\). At zero opening, all middle and background rows are independent of the remaining endpoint-ratio coordinate. Their actual hard solution is therefore constant along that ratio. The other retained contact row vanishes both on \(h=0\) and on \(v=0\), giving

\[
F_{\rm middle}=hv\,U(h,v),\qquad U(0,0)\ne0.
\tag{29}
\]

The fixed contact jets bound the nonzero unit and its inverse on the generic ordinary chart. The completed local residue has at most the simple intrinsic factor

\[
\left.\partial_h(D/U)\right|_0\frac{dv}{2\pi iv},
\qquad
\left|\partial_h(D/U)|_0\right|
\le\mathfrak A_\Gamma e^{CS_H}.
\tag{30}
\]

At an ordinary vector end the complete finite Weyl quotient cancels the full Vandermonde square between the averaged proper source, input Jacobian, and equation interpolation. The saturated first jet is regular and obeys the corresponding estimate. The fixed-anchor source is not divided by a Vandermonde before that grouping.

When contact and ramification coincide, an ordinary wheel chart is insufficient. The [complete end estimate](genus-two-end-estimate.md) retains the index-three middle profile and the nested opposite-pair profile, independently for every \(K\)-copy. No common nonzero projective opening is imposed. The coefficient bound in (5) applies on the surrounding regular boundary of the whole cluster, uniformly as its internal ends merge. The complete internal trace is retained; this note does not divide an additional singular normal block inside the limiting chart.

For a completed Laurent end group represented by such a surrounding boundary, (5) gives a subquadratic bound for its complete first-jet coefficient. If the primitive-level and transition factors of that representation are controlled as in the complete-current interface below, its boundary integral satisfies

\[
\boxed{\left|\int_{\partial U_{\rm end}}\eta_{\rm completed}\right|
\le \mathfrak A_\Gamma e^{CS_H},}
\tag{31}
\]

with its actual transition terms included. The current qualification is essential: a small normal coefficient norm alone does not control an untracked factor \(L_b^{-1}\) or a separated primitive-row pole. This is a bound for the complete boundary group under that coherent level representation, not for separate residues whose large terms may cancel. It does not assert that cutting this group away from the remaining elliptic curve creates a separately proper target trace.

All \(M\) original copies, the finite Weyl/reference orbits, and the \(d^2\) parameter cover are retained. Their combinatorial and fixed-frame costs are at most \(e^{CN\log(N+e)}\), already in (2). The two exact parameter actions are common translations plus the explicit section units. The balanced Bethe ratios cancel those section units; the dynamic source (18) cancels original-period carries off shell. Its first jet (20) is consequently part of the descended completed density. Equality of the on-curve gamma values alone would not establish this descent.

## Complete-current interface

The estimate required from the normal analysis is now explicit: \(S_H=o(N^2)\), (5) controls the complete first normal jet, and (6), (28), and (31) control the primitive-level and full end-boundary coefficients. No independent inverse normal constant or source derivative remains in these formulas for an admitted corank-one family.

If the actual complete target-level construction has total normalized length, inverse-critical-level cost, and seam/winding multiplicity at most \(e^{o(N^2)}\), while keeping its complete end groups, these inequalities give

\[
\boxed{
|\mathcal T_\Gamma(\mathbf1)|
\le\mathfrak A_\Gamma\exp[o(N^2)].}
\tag{32}
\]

This last statement retains its stated current hypothesis. The [whole-level estimate](genus-two-level-estimate.md), when completed, is the appropriate place to supply it. A fixed divisor or a node annulus alone does not prove that every far-edge generic-target root and every incident excess component lies in such a packet.

The unresolved part is therefore narrower than an unknown transverse derivative: it is the complete primitive-row/level assignment and the still-retained joint-soft or excess map when the corank-one anchor is unavailable. The original proper trace contains those components. They have not been dropped, and no unconditional full genus-two packet pressure or original four-charge entropy conclusion is asserted here.
