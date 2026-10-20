# Closed mean current

Date: 2026-10-20. On the actual common original-root chart, a simultaneous radial translation of the complete circular auxiliary current and the closed common-center circle has no relative-root endpoint face. Restoring that one center circle gives an exact annular residue identity. At deficit three only the inner auxiliary factors contribute to this identity, and their contraction is the complete $-P_2/2!$ slice. This supplies an all-rank integrated completion of the endpoint bookkeeping for the unsubdivided circular current. It does not supply a fixed-width norm for the resulting residue current: after a mean residue, its remaining inner circles meet forward root nodes, and the complete grouping must be retained. The new derivation awaits independent review.

The complete circular auxiliary chain is [double-scalar-annular-current.md](double-scalar-annular-current.md), and the real chart is [double-scalar-common-mean.md](double-scalar-common-mean.md). The individual endpoint obstruction in [double-scalar-deficit-three-endpoint-fiber.md](double-scalar-deficit-three-endpoint-fiber.md) concerns a different transport, with separately fixed root-arc endpoints. The present construction retains the closed mean variable before any pole is collapsed or angular sector is separated.

## Physical chart and circular fiber

Let $r=N-D\ge2$, let $I=[-L,L]$, and write

$$
\nu_i=e^{2\pi i\xi_i},\qquad
\xi\in T_0^{(r)}=\{\xi\in I^r:\sum_i\xi_i=0\},\qquad
V=z\nu,
\quad z\in\mathbb T.
\tag{1}
$$

The exact original-root measure is $\sqrt r\,d\mu(z)dH_{r-1}(\xi)$, with $d\mu(z)=dz/(2\pi iz)$. The chart indicator is a condition on the real offsets $\xi$, held fixed throughout the construction. It is not analytically continued as a function of all physical coordinates.

Use $Q$, $c$, and $\mathscr Q_r$ from the attached-current construction, and put

$$
\mathscr L_D(z,X;\nu)
=\prod_{a<b}Q(x_a/x_b)
\prod_{a=1}^D\prod_{i=1}^rQ(x_a/(z\nu_i))
F(z\nu,X).
\tag{2}
$$

Here $F=e^{R_N}B_N$ is the actual symmetric physical source. In particular $B_N$ may be the invariant central filter. It obeys

$$
F(\lambda Z)=F(Z)
\tag{3}
$$

on its gauge-ratio annulus. All balancing parameters and all physical slots are retained. No independent smaller-rank source is introduced.

Choose exterior scalars with

$$
1<q_{\min}\le |t|,|u|\le q_{\max},\qquad
q_{\min}^{-1}<b<1,
$$

$$
R_0>1,\qquad R_j>q_{\max}R_{j-1}\quad(1\le j\le D).
\tag{4}
$$

Write $C_b,C_{R_j}$ for positively oriented circles, $A_j=C_{R_j}-C_b$, and $\mathcal P_D=P_D(A_1,\ldots,A_D)$. Circle symbols act on the symmetric auxiliary integrand in their usual polarized interpretation. The complete compact contribution before abelian removal is

$$
\mathcal I_D=
\frac{\sqrt r\,c^N}{r!D!}
\int_{T_0^{(r)}}\mathscr Q_r(\nu)
\oint_{\mathbb T}\int_{\mathcal P_D}
\mathscr L_D(z,X;\nu)\,d\mu(X)d\mu(z)\,dH_{r-1}(\xi).
\tag{5}
$$

For $z\in\mathbb T$, multiplying every auxiliary circle by $z$ leaves that same circle as an oriented chain. Thus (5) is exactly the rotating-fiber common-chart current, not a replacement of its geometry. It is important here that $\mathcal P_D$ is the full circular current; an angularly restricted sector does not have this property separately.

## Joint translation without a relative face

Choose $R=e^H>1$ such that

$$
Rb>q_{\max}.
\tag{6}
$$

Take $H$ and the outer contour heights within a fixed spare part of the source annulus. At fixed deficit, this is possible with $H=O(\beta)$ and scalar radial gaps much smaller than $\beta$. The source is required on every configuration $X\in R\mathcal P_D$, $1\le|z|\le R$, together with an open neighborhood. This follows from the same exponential-decay annulus of $e^{R_N}$ after choosing all fixed height constants sufficiently small.

Scale the common center and every auxiliary by the same factor $R$, leaving $\xi$ fixed. Gauge homogeneity and logarithmic measures give the exact equality

$$
\oint_{\mathbb T}\int_{\mathcal P_D}\mathscr L_D
=\oint_{R\mathbb T}\int_{R\mathcal P_D}\mathscr L_D.
\tag{7}
$$

This is directly a change of variables. It can also be viewed as a pole-free joint homotopy: every physical ratio is fixed under the common scaling, including all auxiliary–auxiliary and root–auxiliary ratios.

The real trace section is never moved. Its boundary does not generate the fixed-endpoint fiber of an independently transported root arc. For a differential-form verification, on a face of $T_0^{(r)}$ the $r$ logarithmic root forms span at most the common $d\log z$ direction and $r-2$ independent offset directions. Their $r$-fold wedge therefore vanishes. Equivalently, (7) holds pointwise in $\xi$, so no integration by parts in a relative-root coordinate is required.

The mean circle itself is closed. There is no endpoint in $z$, and no complex sum of attached-box holonomies is inserted in the physical Fourier trace. This applies at nonzero exterior regulator, before a boundary-value limit.

## Restoring the closed center

With $X$ fixed on a product component of $R\mathcal P_D$, apply the one-variable residue theorem in the mean annulus $1<|z|<R$. Define the complete grouped annular residue

$$
\mathfrak R_{1,R}[\mathscr L_D]
=\sum_{1<|z_*|<R}\operatorname*{Res}_{z=z_*}
\mathscr L_D(z,X;\nu)\frac{dz}{z}.
\tag{8}
$$

The sum is taken before resolving coincident mean poles. It is equivalently the difference of the two boundary integrals, so collisions inside the annulus have their canonical grouped continuation. The reference pair kernel has no root–root dependence on $z$.

For $z$ restored to $\mathbb T$, condition (6) places every root pole $t z\nu_i,u z\nu_i,z\nu_i/t,z\nu_i/u$ strictly below the terminal inner auxiliary circle. Hence

$$
\prod_{a,i}Q(x_a/(z\nu_i))F(z\nu,X)
\tag{9}
$$

is holomorphic as a symmetric auxiliary source on the terminal annulus. The full positive-deficit $P_D$ period with no poles anchored inside that annulus is zero, by the unanchored case of the annular-current identity. The auxiliary–auxiliary kernel is still present in this application. It is the complete $P_D$ combination that vanishes, not each product component.

Combining this terminal zero with (7)–(8) gives

$$
\boxed{
\mathcal I_D=
\frac{\sqrt r\,c^N}{r!D!}
\int_{T_0^{(r)}}\mathscr Q_r(\nu)
\int_{R\mathcal P_D}
\mathfrak R_{1,R}[\mathscr L_D]\,d\mu(X)\,dH_{r-1}(\xi).
}
\tag{10}
$$

The same exact abelian division as in (5) applies to both sides. This is an actual closed-center current identity with the original real trace section and the full physical source. It does not arise by adding independent endpoint fibers after an absolute estimate.

## Exact pole selection

The possible mean poles are

$$
z=\frac{x_a}{s\nu_i},\qquad z=\frac{s x_a}{\nu_i},\qquad s=t,u.
\tag{11}
$$

If $x_a$ lies on a terminal outer circle $|x_a|=RR_j$, both families lie outside $|z|=R$, by (4). If it lies on the terminal inner circle $|x_a|=Rb$, then

$$
1<\frac{Rb}{|s|}<R,
\qquad |s|Rb>R.
\tag{12}
$$

Consequently **only an inner auxiliary and a forward root attachment** contribute to (8). No inverse attachment or outer-circle mean pole is silently dropped. At a generic simple pole the marked auxiliary satisfies $x_a=sz\nu_i$, and

$$
\operatorname*{Res}_{z=x_a/(s\nu_i)}
Q(x_a/(z\nu_i))\frac{dz}{z}=-R_s,
\qquad
R_s=\operatorname*{Res}_{w=s}Q(w)\frac{dw}{w}.
\tag{13}
$$

The minus sign comes from the inverse dependence of the kernel argument on $z$. Contracting one inner-circle factor in $P_D$ gives

$$
\frac1{D!}\frac{\partial}{\partial C_b}
P_D(C_{R_1}-C_b,\ldots,C_{R_D}-C_b)
=-\frac{P_{D-1}(A_1,\ldots,A_{D-1})}{(D-1)!}.
\tag{14}
$$

Thus the two signs combine positively. For $D=3$, the marked-factor contraction in the mean residue current is the normalized $-P_2/2!$ inner slice, multiplied by the $-R_s$ generic simple mean residue, with the sum over every original root anchor and both colors. There is no extra auxiliary-label factorial.

This contraction is not a formula for the complete finite jump of the inner circle across all root anchors. If $\rho$ is the sum of its crossed pole loops, the full normalized polynomial difference is $-\rho P_2/2!+\rho^2P_1/2!-\rho^3/3!$. Distinct-anchor captures in the last two terms need not vanish; the exact subset expansion is in [double-scalar-paired-endpoint-ward.md](double-scalar-paired-endpoint-ward.md). In (10) these simultaneous contacts remain inside the grouped mean residue and its inherited remaining-auxiliary prescription; they are not replaced by an ordinary separate $P_2$ period with those contacts discarded.

At a generic residue only one original root label is marked. Its original offset $a=\xi_i$ remains real and the remaining offsets obey

$$
\sum_{k\ne i}\xi_k+a=0.
\tag{15}
$$

The complete root-label sum cancels the original Weyl factor as $r/r!=1/(r-1)!$; the corresponding affine coarea is still $r/\sqrt{r-1}$. The capture evaluates one auxiliary at $s\nu_i$ after a common rescaling, but it does not remove $a$ from the real trace or reconstruct a new rank-dependent source.

## Residual coupled contour

Equation (10) deliberately retains its grouped mean residue. Collapsing (13) and then estimating each marked term separately would lose a necessary cancellation. To see the geometry, choose $x_a$ on $|x_a|=Rb$, set $z_*=x_a/(s\nu_i)$, and rescale all physical coordinates by $z_*^{-1}$. Gauge homogeneity restores the original compact roots $\nu$, while the captured slot becomes $s\nu_i$.

The other auxiliary circles now have radii

$$
|s|\frac{R_j}{b}\quad\hbox{for an outer factor},
\qquad |s|\quad\hbox{for another inner factor}.
\tag{16}
$$

The remaining inner circle therefore meets every forward node $s\nu_k$. The occupied node $s\nu_i$ is canceled by the diagonal auxiliary zero, but the other forward root nodes are not removed individually. They are supplied with the joint prescription inherited from (8), not an arbitrarily chosen ordinary contour through poles.

One concrete definition uses distinct infinitesimal radial offsets for the auxiliary labels, smaller than their original scalar clearance, followed by the complete symmetric sum and the zero-offset limit. The original auxiliary periods do not change under this regularization. After a mean residue, (16) has the corresponding relative offsets and becomes a pole-free product before the limit. The result is an exact joint current. Assigning the same one-sided prescription to every collapsed term would be an additional assertion and is not part of (10).

Equivalently, equal values of $x_a/(s\nu_i)$ produce colliding interior mean poles. Their complete sum is holomorphic through that collision as long as the two boundary mean circles remain clear. Individual residue expressions can have artificial denominators there. A single marked formula is consequently insufficient for a norm, even though the original source is holomorphic and the full exceptional pair kernel has never been discarded.

There is a further geometric obstruction to replacing the inherited separating mean cycle by one with a uniform temperature-scale clearance. A forward and an inverse mean node coincide on

$$
\frac{x_a}{s\nu_i}=\frac{q x_b}{\nu_j}
\quad\Longleftrightarrow\quad
\frac{x_a}{x_b}=sq\frac{\nu_i}{\nu_j}.
\tag{17}
$$

These families lie on opposite sides of the original separating cycle. Their radial separation can tend to zero with the scalar regulator. The wheel zero removes some coincident-root mixed instances, but (17) is not identically canceled for arbitrary distinct roots. The full grouped external/core capture current must decide its continuation. The exact mixed-square periods in [double-scalar-trace-square-period.md](double-scalar-trace-square-period.md) provide a concrete instance in which a closed captured current is nonzero. Thus closed mean transport removes a relative-endpoint bookkeeping obstruction; it does not imply that all capture periods vanish.

## Scope

The original physical compact current admits the closed-center representation (10) for every fixed $D$ whose contours fit in the source annulus. In particular, the complete $D=3$ endpoint slice can be retained without moving any relative-root face or changing the real trace. The local fixed-endpoint logarithms and nonzero individual endpoint fibers are compatible with this identity: they belong to a different decomposition, whose extra pieces must be summed before comparison.

This result supplies exact cycles and pole selection, not a new compact-deficit estimate. The existing compact $D=3$ bound remains the one in [double-scalar-deficit-three-compact.md](double-scalar-deficit-three-compact.md). The next analytic requirement for (10) is a norm of its completed mean-residue current that handles (16)–(17) jointly with the signed retained core. Neither a fixed-width source norm after separate residue collapse nor a growing-deficit bound follows merely from the absence of relative endpoint faces.
