# Sector support of the attached current

Date: 2026-10-18. At generic exterior scalar parameters near a cubic phase, the complete fixed-deficit current has an exact representation by integrals of the original kernel in which at least $\lceil D/3\rceil$ auxiliary coordinates lie outside a fixed central angular arc. The construction uses the pure annular polynomial current, literal sector-chain subdivision, local absolute integrability at transverse scalar-pole intersections, and a finite central-pole capacity. It has no condition on $D$ times the scalar phase splitting. Its coefficient mass is exponential in $D$. Uniform integral norms and the limit at scalar confluence remain separate; no absolute bound on individual confluent sector terms is asserted. The new deduction awaits independent review.

## Annular current and angular margin

Retain the kernel, radii, holomorphic source and exterior-domain assumptions of [double-scalar-annular-current.md](double-scalar-annular-current.md). In particular, for $A_j=C_j-C_-$,

$$
\int_{P_D(A_1,\ldots,A_D)}K_{D\mid r}(X;V)F(V;X)\,d\mu(X)
=D!\,a_D^{(r)}[F](V).
\tag{1}
$$

All frozen-root angles lie in $[-\theta_0,\theta_0]$. Choose fixed margins

$$
0\le\theta_0<\theta_{\min}<\theta_{\max},
\tag{2}
$$

such that the closed angular wedge

$$
U=\{z:R_-\le |z|\le R_D,\ |\arg z|\le\theta_{\max}\}
$$

satisfies

$$
qU\cap U=\varnothing,\qquad
qq'U\cap U=\varnothing
\quad(q,q'\in\{t,u\}).
\tag{3}
$$

Require the distances of $\arg q$ and $\arg(qq')$ from $2\pi\mathbb Z$ to exceed $2\theta_{\max}$, so that (3) follows from angular separation alone. These inequalities hold near the cubic scalar phase for a fixed sufficiently narrow central wedge. No content-depth bound is used.

Assign each auxiliary label $a$ a cut angle $\theta_a\in(\theta_{\min},\theta_{\max})$. For every level $j$, let $U_{j,a}$ be the annular sector

$$
R_-<|z|<R_j,\qquad -\theta_a<\arg z<\theta_a,
$$

and let $H_{j,a}$ be its complementary angular sector in the same annulus. With their positive boundary orientations,

$$
A_j=\partial U_{j,a}+\partial H_{j,a}
\tag{4}
$$

as literal one-dimensional chains. The shared radial faces cancel. Every point on $\partial H_{j,a}$ has angular distance at least $\theta_{\min}$ from zero, including its radial faces. Its angular distance from the root arc is at least $\theta_{\min}-\theta_0>0$.

## Generic boundary intersection

Work first with distinct scalar poles $t,u,t^{-1},u^{-1}$, and choose the cuts outside the finite set of relations

$$
\sigma\theta_a+\arg\kappa
\equiv\tau\theta_b+\arg\kappa'\pmod{2\pi},
\tag{5}
$$

where $(a,\sigma)$ and $(b,\tau)$ are distinct radial faces, $\sigma,\tau\in\{+1,-1\}$ and $\kappa,\kappa'\in\{t,u,t^{-1},u^{-1}\}$. There are arbitrarily close admissible choices in the fixed interval (2). Scalar moduli and the radii may also be chosen generically to exclude accidental additional pole coincidences. The following argument applies simultaneously to the finite set of all level assignments in $P_D$.

Decompose a product of sector boundaries into its elementary angular-arc and radial-side pieces.

* Two angular arcs cannot meet an auxiliary scalar divisor: their radius ratio is either one or is separated from $|t|^{\pm1},|u|^{\pm1}$ by the annular radius guards.
* Two radial sides cannot meet such a divisor: all side-angle differences lie in $[-2\theta_{\max},2\theta_{\max}]$, whereas (3) excludes the scalar angles there.
* An angular-arc variable cannot simultaneously meet poles from two distinct radial-side variables, by (5). Distinct scalar factors for the same pair do not collide at generic parameters.

Consequently the polar incidence graph at any boundary intersection is a disjoint union of stars, each with one radial-side center and some angular-arc leaves. No root–auxiliary divisor meets these sector boundaries. The arc radii avoid all scalar translates of the frozen roots, while the radial sides have the fixed angular margin from their translates. Pole intersections are also away from radial-segment endpoints, whose radius ratios obey the same guards.

Near a star with $m$ leaves, use the displacement $\rho$ of the side's logarithmic radius and the leaf angle displacements $\eta_1,\ldots,\eta_m$. Up to bounded smooth factors, the absolute singularity is bounded by

$$
\prod_{j=1}^m\frac1{|\rho+i\eta_j|}.
\tag{6}
$$

It is locally integrable, because

$$
\int_{-\varepsilon}^{\varepsilon}
\prod_{j=1}^m
\left[\int_{-\varepsilon}^{\varepsilon}
\frac{d\eta_j}{\sqrt{\rho^2+\eta_j^2}}\right]d\rho
\le C_{m,\varepsilon}
\int_{-\varepsilon}^{\varepsilon}
\left[1+\log\frac{\varepsilon}{|\rho|}\right]^m d\rho
<\infty.
\tag{7}
$$

Disjoint stars have independent variables. All remaining kernel factors and the holomorphic source are bounded locally at the fixed generic parameter point. Thus each elementary product, and hence each product of closed sector boundaries, has an absolutely integrable pullback of the original meromorphic differential form.

This assertion concerns integration on the intersecting real chains. It does not claim that the chains lie in the complement of the scalar divisors. Local integrability is sufficient for linearity and ordinary Fubini here.

## Central capacity

Consider one sector-product term with $\ell$ central labels on boundaries $\partial U_{j,a}$ and $k=D-\ell$ noncentral labels on boundaries $\partial H_{j,a}$. Fix a generic tuple $Y=(y_1,\ldots,y_k)$ of the latter coordinates.

There are no central–central poles by (3), and no central–root poles by the root phase margin. A central variable can only have poles at

$$
ty_b,\ uy_b,\ y_b/t,\ y_b/u,
\qquad 1\le b\le k.
\tag{8}
$$

At most two of the four candidates from any one $y_b$ can lie in $U$. Indeed, if a forward image $qy_b$ and an inverse image $y_b/q'$ both lay there, then $qq'U\cap U$ would be nonempty. Each central domain lies in the common wedge $U$, so all central residue pools are subsets of one set $\mathcal P(Y)$ with

$$
|\mathcal P(Y)|\le2k.
\tag{9}
$$

For generic $Y$, these candidate poles are simple and distinct. Integrate the central variables successively. A candidate already used by one variable cannot be used by another: their factor $Q(x_a/x_b)$ has a double zero at equality, which removes the remaining simple candidate pole. There are no central–central denominator poles to compensate for that zero. Only injective assignments of the central variables to $\mathcal P(Y)$ survive.

It follows that the full closed central period vanishes whenever $\ell>2k$, for every holomorphic source:

$$
\boxed{
\ell>2k
\quad\Longrightarrow\quad
\int_{\prod_{a\text{ central}}\partial U_{j_a,a}}
K_{D\mid r}(X;V)F(V;X)\,d\mu(X_{\mathrm{central}})=0.
}
\tag{10}
$$

Candidate nodes on central boundaries, or coinciding candidate nodes, occur only on exceptional lower-dimensional subsets of the generic noncentral boundary tuple. Equation (7) justifies Fubini, so (10) holds almost everywhere in the outer integration and annihilates the entire sector-product term. Different central labels need not use the same domain.

## Exact support and coefficient

Expand every labeled annular factor in the ordered-set-partition representation of $P_D$ using (4). By absolute integrability, the radial-face cancellations and this literal chain expansion remain valid after integration. Apply (10) to each resulting term before making any estimate.

Every surviving term obeys

$$
\ell\le2k,\qquad
\boxed{k\ge\left\lceil\frac D3\right\rceil.}
\tag{11}
$$

Thus (1) becomes an exact sum of integrals of the original kernel and full source, supported where at least $\lceil D/3\rceil$ physical auxiliary coordinates lie outside the fixed central arc. No frozen-root label has been selected in this construction. All original root cycles and their signed Weyl normalization can remain unchanged.

The annular polynomial has coefficient mass at most $D!2^{D-1}$. The central/complementary expansion introduces at most $2^D$ choices. Consequently the coefficient mass after the original $1/D!$ normalization is at most

$$
\boxed{2^{2D-1}\le4^D.}
\tag{12}
$$

Decomposing each closed sector boundary into its four elementary pieces introduces at most a further $4^D$. These counts do not depend on the number of frozen roots. They also do not bound the values of the sector integrals.

## Limit of the result

The result holds at fixed generic exterior parameters, with finite fixed $D$, for the complete holomorphic source. It is an exact support representation, not a uniform norm estimate. Generic cut separations and local integrability constants may shrink as $D$ grows. The initial inner annular wall can also remain much closer to scalar-translated roots than the temperature scale.

At $t=u$, or at other multiple scalar-pole coincidences, separate star factors may cease to be absolutely integrable. Only the complete sum is then continued using the grouped attached current; individual sector limits are not asserted. The exterior holomorphy theorem controls that complete analytic continuation but does not bound it by the absolute norms of the displayed sector terms.

Further deformation to broader radial walls must retain every crossed root or auxiliary residue current. If it is carried out while preserving the noncentral angular domains, (11) remains a geometric support condition. A uniform bound for those grouped corrections, with the original signed core retained, is the remaining analytic task.
