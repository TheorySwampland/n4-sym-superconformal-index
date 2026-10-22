# Compact ruled support of a cyclic Darboux pair

Date: 2026-10-22. Batch 24. At a sufficiently deep simple auxiliary crossing covered by the [exact theta-pencil theorem](finite-beta-wall-exact-theta-pencil.md), the pencils of one selected character assemble into a smooth elliptic scroll of degree six. Its two endpoint curves are smooth plane cubics, and the Darboux endpoint map is an isomorphism. After identifying determinant characteristics by a center translation, that map is a translation of the elliptic base.

The complete finite center orbit consists of cycles of these scrolls. Adjacent scrolls meet cleanly along an endpoint cubic. The reduced physical image has a ruled normalization and a double curve obtained by gluing its two sections by a translation. This constructs a compact completion containing both signs of the selected soft character. It does not yet identify the entire nonreduced Bethe scheme near this completion or exclude another component meeting its contact locus. A quantitative nearby-flavor collar remains to be proved. The deductions await independent review.

## Character space

Keep the original rank \(N=3k\), original regulator, and cyclic subgroup \(H\subset E\) of order \(k\). Fix a determinant line \(M\) of degree \(N\). An \(H\)-linearization decomposes

$$
H^0(E,M)=\bigoplus_{r\in\mathbb Z/k\mathbb Z}V_r,
\qquad \dim V_r=3.
\tag{1}
$$

Each \(V_r\) is the degree-three section space on \(\bar E=E/H\) with its corresponding flat characteristic. The selected character \(n\) has order \(d=k/\gcd(k,n)>4\). All geometry below is at the auxiliary complex flavor \(\nu_*\), not at an unproved physical crossing. The selected block and its opposite have generic nullity one, with the regular complementary pivots supplied by the quartic theorem at the inversion fiber.

The quotient multiplier has six simple ramification points and distinct branch values in this deep region. The uniform cusp calculation in [cyclic ramification](finite-beta-cyclic-ramification.md), equations (22)--(26), applies throughout the primitive fifth-root flavor neighborhoods and for arbitrary sufficiently small complex nome. It therefore applies at the nearby auxiliary crossing without a CM argument for that auxiliary flavor.

Let \(C_r\subset\mathbb P(V_r)\) be the closure of the continuous three-center branch with that characteristic.

## The coefficient curve is a smooth plane cubic

Write \(R\) for the degree-three quotient multiplier. For an ordered triple put

$$
r_1=u_1-u_2,\qquad r_2=u_2-u_3,\qquad r_3=u_3-u_1.
$$

The regular three-center equations are

$$
r_1+r_2+r_3=0,\qquad R(r_1)=R(r_2)=R(r_3).
\tag{2}
$$

If the ratio points are not all equal, they constitute the complete inverse divisor of \(R\). Two distinct inverse points determine the third by the Abel sum of a degree-three fiber. A repeated ratio forces the corresponding ramification multiplicity. The remaining configurations have \(r_1=r_2=r_3\) and \(3r_1=0\); they are the finitely many three-torsion configurations. Such a configuration can lie on the continuous branch only at a totally ramified fiber, excluded here.

The normalized ordered ratio curve has genus four. Its cyclic particle-label subgroup of order three acts freely, since a fixed point would require a totally ramified fiber. Its quotient has genus two. The remaining particle transposition has exactly two fixed points on that quotient. Indeed, a configuration fixed by a particle transposition up to translation must have its two transposed centers equal: the third label forces the translation to vanish. The fiber \(R=-1\) is \(0,r,-r\), with three distinct points, and gives precisely two cyclic-label orbits of pair-collision configurations. Riemann--Hurwitz gives

$$
2=2(2g-2)+2,\qquad g=1.
\tag{3}
$$

Thus the unordered continuous curve modulo common translation, denoted \(C_{\rm phys}\), is elliptic. Fixing the center sum gives an étale cover of degree nine, by solving \(3t=-\sum u_i\). Its nine lifts differ by \(\bar E[3]\). This action is free on the continuous branch, because a nontrivial translation stabilizer would make the triple a three-torsion coset. Every normalization component of the determinant-fixed coefficient curve therefore has genus one.

Its plane degree is explicit. Impose a generic hyperplane \(Q(z_0)=0\), with the fixed determinant sum translated to zero. Write the centers as

$$
(u_1,u_2,u_3)=(z_0,v,-z_0-v).
$$

The first two oriented ratios are \(z_0-v,z_0+2v\). The elliptic function

$$
R(z_0-v)-R(z_0+2v)
\tag{4}
$$

has fifteen poles, counted with multiplicity, for generic \(z_0\): the two terms have degrees three and twelve, and disjoint pole divisors. Of its fifteen zeros, nine are the simple diagonal zeros \(3v=0\). Removing them leaves six complete inverse-fiber configurations by the Abel-sum argument. The exchange \(v\leftrightarrow-z_0-v\) pairs them, giving three unordered configurations. Generic \(z_0\) avoids all exceptional collisions and finite torsion configurations.

The full continuous coefficient curve thus has plane degree three. Each normalization component has genus one and hence plane degree at least three. There is exactly one component. Its arithmetic and normalization genera are both one, so it has no singularity:

$$
\boxed{C_r\subset\mathbb P(V_r)\simeq\mathbb P^2
\text{ is a smooth plane cubic}.}
\tag{5}
$$

Its degree-nine center cover of \(C_{\rm phys}\) is connected. The nine center translations act as its full three-torsion translation subgroup.

## Global endpoint map

On the ordinary open part of \(C_0\), the actual \(n\)-character kernel defines a projective line of vectors in \(V_n\). The exact theta interpolant makes this line intrinsic, independently of particle labels. It gives a rational map

$$
\tau_n:C_0\dashrightarrow\mathbb P(V_n).
\tag{6}
$$

Saturating the generic kernel line in \(V_n\otimes\mathcal O_{C_0}\) gives a line subbundle. Equivalently, a rational map from a smooth complete curve to projective space extends uniquely over every missing point. Write \(L_1\) for the extended tautological line and \(L_0=\mathcal O_{C_0}(-1)\subset V_0\otimes\mathcal O_{C_0}\).

The exact pencil identity extends along this saturated family. Every projective line

$$
\mathbb P(L_{0,q}\oplus L_{1,q})
\tag{7}
$$

lies in the theta-divisibility zero scheme, first on the ordinary kernel-one locus and then everywhere by the holomorphic section identity. The two endpoints never become proportional, because their characters differ.

An ordinary endpoint is \(H\)-invariant and satisfies the same three-center equations. Its image is therefore either \(C_n\) or one exceptional configuration. Nonconstancy requires an actual argument.

## Nonconstant endpoint at the deep crossing

At the inversion fiber use the nodal reference kernel \((p,1,1)\), with

$$
p=\frac{2(A^2-B)^2}{(A^2+1)(AB-1)^2},\qquad
\kappa=\frac{A-B}{AB-1},\qquad
Z=\left[\frac{(B-A)(B-A^2)}{(AB-1)(A^2B-1)}\right]^2.
\tag{8}
$$

Set

$$
c^2=\frac{p+2}{p+2Z},\qquad r_0=\kappa^{-2}.
\tag{9}
$$

The exact kernel and theta interpolant have controlled finite-nome perturbations of this frame. Their endpoint roots have representatives

$$
Y'_1=r_0(1+o(1)),\qquad
Y'_2=\sqrt P\,c(1+o(1)),\qquad
Y'_3=-\sqrt P\,c(1+o(1)).
\tag{10}
$$

The relative errors have the allowance \(O(|P|^{1/2}|\nu_*|^{-C})\), after increasing a fixed exponent. To see this directly, the outer-scale interpolant has leading factor \(X^2(\kappa^2X-1)\). On \(X=\sqrt P\,Y\), its leading quadratic is

$$
(p+2)-(p+2Z)Y^2.
\tag{11}
$$

The controlled kernel frames from the quartic theorem perturb these coefficients by nome times a fixed inverse power. All three reference roots have polynomial separation. Rouché's theorem on polynomially small relative circles proves (10). Every quantity in (9), and its inverse, has at most fixed polynomial size in \(k\).

More precisely,

$$
\left|\frac{r_0}{c}\right|\asymp
\begin{cases}
|\nu_*|,&\ell\equiv3\pmod5,\\
|\nu_*|^{-2},&\ell\equiv4\pmod5.
\end{cases}
\tag{12}
$$

These estimates follow from \(\kappa^2=Zc^2\), (8), and the primitive fifth-root limits. Increasing the fixed depth threshold makes the errors smaller than every polynomial margin used here.

The roots (10) are distinct and avoid the chiral shifts. Their heights modulo \(\log|P|\) are close to \(0,1/2,1/2\), incompatible with a three-torsion coset, whose heights are either equal or spaced by thirds. Their six oriented ratios are also distinct. A repeated oriented ratio would make one center the midpoint of the other two. The only height-compatible possibility would force \(|r_0/c|^2\) to be a power of \(|P|\), excluded by (12). The fiber \(R=1\) would require two-torsion differences and is excluded by the same margin; the fiber \(R=-1\) is excluded by distinctness.

If (6) were constant at this ordinary endpoint, every \(Q_0(q)\), obtained by differentiating its reversed pencil, would lie in the inverse-character kernel at that fixed endpoint. Since the plane cubic \(C_0\) spans all three dimensions of \(V_0\), the entire inverse-character block would vanish.

This is impossible. Its off-diagonal entries are values of one nonzero twisted Kronecker section at the six oriented ratios. That section has exactly four simple flavor poles with nonzero residues, and hence at most four zeros. The six distinct ratios would force six zeros. Therefore

$$
\boxed{\tau_n:C_0\longrightarrow C_n\text{ is nonconstant}.}
\tag{13}
$$

The inverse-character block has nullity one on a dense open subset of \(C_n\), by the same translated regular-pivot chart. At a generic endpoint, the reversed pencil has tangent \(Q_0\) in that kernel. Uniqueness yields

$$
\tau_{-n}\tau_n=\operatorname{id},\qquad
\tau_n\tau_{-n}=\operatorname{id}
\tag{14}
$$

on dense open subsets. The maps extend over the smooth complete cubics, so (14) holds everywhere. Thus the endpoint map is an isomorphism, including all exceptional endpoint parameters.

## The embedded elliptic scroll

Use the projective bundle in the line convention:

$$
\mathcal E=L_0\oplus L_1,\qquad
S_n=\mathbb P_{C_0}(\mathcal E).
\tag{15}
$$

Both line bundles have degree \(-3\), since \(\tau_n\) is an isomorphism onto a plane cubic. Fiber inclusion defines

$$
\iota:S_n\longrightarrow
\mathbb P(V_0\oplus V_n)\simeq\mathbb P^5.
\tag{16}
$$

This is a closed embedding. A nonzero \(V_0\)-projection recovers the unique base point on \(C_0\). At the other endpoint the \(V_n\)-projection recovers it through \(\tau_n^{-1}\). These projections also prove immersion in the base direction; the other character sector supplies an independent fiber tangent. Properness completes the embedding argument.

Let \(\mathcal M=L_1\otimes L_0^{-1}\). Then

$$
\boxed{S_n\simeq\mathbb P_{C_0}(\mathcal O\oplus\mathcal M),
\qquad \mathcal M\in\operatorname{Pic}^0(C_0).}
\tag{17}
$$

For the induced hyperplane class,

$$
\boxed{H_S^2=-\deg\mathcal E=6.}
\tag{18}
$$

The two endpoint sections have self-intersection zero, with normal lines \(\mathcal M,\mathcal M^{-1}\) on the same base. This is an actual degree-six elliptic scroll in the full coefficient space.

## The endpoint identification is a translation

A determinant-preserving center translation identifies \(V_n\) with \(V_0\) projectively and carries \(C_n\) to \(C_0\). Let \(\widehat\tau_n\) be the resulting endpoint automorphism. The actual kernel and pencil construction commutes with all effective determinant-preserving center translations \(\bar E[3]\), so \(\widehat\tau_n\) commutes with their action.

That action is free. Every fixed-point-free finite-order automorphism of an elliptic curve is a translation, so this faithful group of order nine is \(C_0[3]\). Write \(\widehat\tau_n\) as a translation followed by an origin-preserving automorphism \(u\). Commutation forces \(u\) to fix all nine three-torsion points. If \(u\ne1\), the isogeny \(u-1\) has degree at most four: the possible origin-preserving automorphisms have orders \(2,3,4,6\). It cannot annihilate the full order-nine subgroup. Hence

$$
\boxed{\widehat\tau_n=t_a\text{ for some }a\in C_0.}
\tag{19}
$$

No torsion assertion about \(a\) is made. With \(L=\mathcal O_{C_0}(1)\),

$$
\mathcal M=L\otimes t_a^*L^{-1}.
\tag{20}
$$

Translation acts trivially on \(\operatorname{Pic}^0(C_0)\). After identifying the endpoints by (19), their normal lines are dual. Their normal product along the double curve is trivial. This is the line-bundle compatibility for a local smoothing equation \(xy=t\); it does not identify the physical parameter unfolding with that equation.

## Finite center orbit and physical double curve

The degree-\(N\) theta group acts projectively through \(E[N]\). Its commutator pairing maps center translations onto \(H^*\simeq\mathbb Z/k\mathbb Z\), so a center translation can shift \(V_r\) to \(V_{r+n}\). A lift can be chosen of order at most \(3d\).

The complete center orbit has one scroll \(S_r\) joining \(C_r\) to \(C_{r+n}\), for each \(r\in\mathbb Z/k\mathbb Z\). These \(k\) scrolls form \(k/d\) cycles of length \(d\). Character projections give

$$
S_r\cap S_{r+n}=C_{r+n},
\tag{21}
$$

while nonadjacent scrolls are disjoint. At \(C_r\), the two fiber tangent lines lie in the distinct relative sectors \(n,-n\); their common tangent is exactly \(T C_r\). The reduced union therefore has clean double-curve intersections.

The incoming ruling is precisely the opposite-character family. Thus this compact union includes both signs without an infinite addition of Bäcklund iterates.

The map to the common-translation quotient is the finite quotient by \(E[N]\), with fibers of cardinality at most \(N^2\). On a single scroll, its sector stabilizer has order \(9k\). The subgroup \(H\) acts on the ruling through the selected character, with kernel of order \(k/d\), hence effective degree \(d\). The remaining order-nine center action is free on the elliptic base. One scroll therefore maps generically with degree \(9d\) to the normalization of the physical image.

That normalization is again a degree-zero ruled surface over \(C_{\rm phys}\). The cyclic fiber quotient replaces the degree-zero line by a power; the free base quotient descends the ruled bundle. Its two sections are identified by the descended translation. There are no additional interior identifications: another translated scroll meets the original one only at an endpoint cubic.

Before the finite quotient the reduced local support is \(xy=0\). The packet stabilizer acts with opposite characters on \(x,y\), so the invariant reduced ring is

$$
\mathbb C\{q,X,Y\}/(XY),\qquad X=x^d,\quad Y=y^d.
\tag{22}
$$

The free center quotient preserves this double-curve form. Thus the compact reduced physical support has a ruled normalization whose two sections are glued by a translation. This is the usual rank-one semiabelic form; the corresponding section gluing is described in [Grushevsky--Hulek, Principally polarized semi-abelic varieties of small torus rank](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806164620761051138-1806164620761051138-8b6b4297225515aacf3d6c6dd90d67c6.pdf). Here the actual reduced Bethe support and its finite maps were constructed directly. No spectral source measure or physical smoothing is imported from that terminology.

## Remaining proper-group statement

The result is an actual compact zero subset at the auxiliary crossing, with finite normalization map, bounded-degree ruled pieces, and a precise double-curve geometry. Every ruling includes its repeated-root and chiral members in the theta-divisibility closure. The physical class must retain its contact resolution and target transport there.

The reduced equation (22) does not assert that the Bethe ideal is radical. Its actual normal multiplicity is the subject of the separate retained-potential calculation. Jet order must come from that ideal, not from the smooth scroll normalization.

For a nearby isolating group, it remains to prove that the compact union, with its physical contact resolution and normal multiplicity, is a complete connected zero group in a neighborhood. Character projections exclude other translated-scroll intersections beyond (21). They do not exclude a different nonpacket component meeting a contact point or another transverse degeneration. Those actual loci require a normal regularity proof or a complete merged local description.

Once that completeness is established, compactness supplies a qualitative isolating neighborhood. The required radius \(\exp[-C(H+\log^2k)]\), a lower target bound on its collar, and control of the physical parameter displacement require the quantitative normal model. The degree-six scroll and finite center cycle specify the global support on which that model must be built.
