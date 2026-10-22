# Grouped cyclic trace at bounded quotient height

Date: 2026-10-22. The bounded-height cyclic packet estimate can avoid an arithmetic lower bound on critical-value separation by grouping the finitely many rank-three companions that approach the continuous curve. The required grouping is rank dependent and is specified below. At the possible triple collision of all three packets, the appropriate local operation is an \(S_3\) quotient with the complete Vandermonde-square source. A pair-square quotient alone does not cover that collision.

The result is an upper bound for the signed sum of the specified complete proper groups. It need not bound a continuous group and its nearly colliding isolated companion separately. The new deductions, including the triple quotient and the quantitative grouping argument, await independent review.

## Statement

Keep the actual balanced parameters and the cyclic subgroup

$$
N=3k,\qquad
H_{k,s}=\left\langle\frac{\tau+s}{k}\right\rangle,\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
\delta_k=\frac{\beta}{9k^2}.
\tag{1}
$$

Let \(Z\) be a reduced quotient modulus, and fix \(H_0<\infty\). Restrict to

$$
\sqrt3/2\le\operatorname{Im}Z\le H_0.
\tag{2}
$$

Use the actual marked Tate coordinates \((b,c)\) of [the ramification calculation](finite-beta-cyclic-ramification.md). There is a constant \(A=A(H_0)>0\) with the following property. Start with the complete continuous packet group, including its resolved zero and pole bases and every labeled branch joined at a packet collision. If

$$
|c-1|<k^{-A},
\tag{3}
$$

add the complete group of the configuration with three coincident packet centers. If

$$
|c+1/8|<k^{-A},
\tag{4}
$$

add the isolated effective three-torsion configuration or configurations approaching the two reciprocal triple fibers on \(c=-1/8\), with their complete labeled orbits. These are the inverse images of the corresponding order-three quotient subgroup; inversion-related generators describe the same subgroup and are counted only once. Conditions (3) and (4) are disjoint for sufficiently large \(k\).

Call this union of complete proper groups \(\mathcal G_{k,s}\). Then

$$
\boxed{
\left|\mathcal I_{3k}(\mathcal G_{k,s})\right|
\le \exp\!\left[O_{H_0}(k\log(k+1))\right].
}
\tag{5}
$$

No division by \(c-1\), \(8c+1\), or a critical-value difference occurs in the estimate inside (3)–(4). Outside those windows those divisions have only polynomial cost. Thus qualitative nonvanishing of the physical discriminant is not being used as a quantitative separation bound.

An added nonzero three-torsion companion is a subgroup of order \(3k\) containing \(H_{k,s}\). Its quotient torus is related to \(E_Z\) by an isogeny of degree three. Its reduced height is bounded in terms of \(H_0\); this grouping cannot import the basic deep-cusp sector. The three-coincident-center group in (3) has zero ordinary weight whenever it is a regular isolated point, but the complete group is retained in the class comparison even when its original equations have embedded structure.

## Input and scale

The exact full source and full transverse determinant on the packet curve are

$$
\mathcal W_{3k}|_C=K_{k,s}F(\lambda)^k,\qquad
\Delta_{k,s}|_C=C_{\perp,k,s}F(\lambda)^{k-1},\qquad
F(\lambda)=\frac{(\lambda+1)^2}{\lambda}.
\tag{6}
$$

The scalar \(K_{k,s}\) is the complex finite-product scalar of [the uniform source calculation](finite-beta-cyclic-source-height.md), rather than an unsigned replacement. That calculation and [the physical thick spectrum](finite-beta-cyclic-thick-spectrum.md) give

$$
\log|K_{k,s}|=O_{H_0}(k\log(k+1)),\qquad
\log|C_{\perp,k,s}|=O_{H_0}(k\log(k+1)),
\tag{7}
$$
$$
k^{-C}\le |c_{k,\chi}|\le k^C
\quad(\chi\ne1),\qquad
C_{\perp,k,s}=\prod_{\chi\ne1}c_{k,\chi}.
\tag{8}
$$

Here and below the positive exponent \(C\) may increase, but depends only on \(H_0\). In the actual additive center coordinates, partial residue gives

$$
\Omega^{\mathrm{red}}
=\frac{k\mathcal W_{3k}}{\Delta_{k,s}}\,
d\log x_1\wedge d\log x_2,
\qquad
B_{k,s}=\frac{kK_{k,s}}{C_{\perp,k,s}}.
\tag{9}
$$

Thus the ordinary restricted coefficient is \(B_{k,s}F\), with

$$
\log|B_{k,s}|=O_{H_0}(k\log(k+1)).
\tag{10}
$$

Changing to the normalized quotient coordinates multiplies the canonical two-form by a known power of the short period \(\omega\). Under (2), \( |\omega|\asymp k^{-1/2}\), so this change and its inverse cost powers of \(k\). Fixed Fourier and gauge-coordinate determinants likewise have total logarithm \(O(k\log k)\). They are retained in the local source; (10) does not discard their phase.

There are only 24 nonzero limiting five-torsion characteristics. In the thick region, their marked elliptic curves form a compact family. The actual normalized flavor differs by \(O(k^{-3/2})\). In particular, all four nonzero divisor classes \(\pm P,\pm2P\) stay separated on the normalized quotient, and every fixed-order derivative of their regular theta units is uniformly bounded there. Their lifts to the original fixed torus have separation at least \(k^{-C}\). The same lower bound holds for distinct elements of \(H_{k,s}\). Consequently, after the explicit physical vector factors and base factors are removed, every fixed-order logarithmic derivative of an original pair unit is \(k^C\). Summing over \(O(k^2)\) pairs preserves a polynomial bound.

These estimates concern logarithmic derivatives and fixed-size block inverses. Multiplying \(k\) separate inverse-matrix norms is not used: the complete determinant product is already in \(B_{k,s}\).

## Effective exceptional parameter

The actual quotient multiplier in Tate coordinates is

$$
R(x,y)=-\frac{y}{y+(1-c)x-b}.
\tag{11}
$$

Its fiber cubic and ramification polynomial are

$$
x^3-bx^2+t((1-c)x-b)^2=0,\qquad
t=\frac{\lambda}{(1+\lambda)^2},
\tag{12}
$$
$$
Q(t)=4c(c-1)^3t^2+b(1-20c-8c^2)t+4b^2,
\qquad
\operatorname{disc}Q=b^2(8c+1)^3.
\tag{13}
$$

On the compact marked family, \(b\), the elliptic discriminant, and the needed coordinate changes are bounded above and away from zero. Thus the only degenerating ramification patterns are \(c=1\) and \(c=-1/8\). Formula (13), the quadratic map from \(\lambda\) to \(t\), and the monic cubic (12) show directly that, whenever

$$
\min(|c-1|,|c+1/8|)\ge k^{-A},
\tag{14}
$$

all nonzero separations and normal minors needed in the ordinary resolved atlas have inverse at most \(k^{C_A}\). One can obtain this statement by factoring the discriminants into their finitely many root differences: the remaining factors are bounded on the compact family, and the degree is fixed. There is no rank-growing discriminant degree in this step.

At \(c=-1/8\), the two triple inverse points are nonzero three-torsion points. Their configurations have distinct packet centers. Near either point, \(F(\lambda)\) is a bounded nonzero unit. The ordinary nonzero Fourier blocks therefore remain available at the singular limiting fiber, using (8), (6), and the polynomially small parameter comparison specified below, even though the two effective center equations no longer have a nonzero normal minor. Retaining both center equations is essential here.

There is an explicit two-equation model at that singularity. Let \(q_0\ne0\) be the three-torsion point and write the three ratio points in additive coordinates as \(q_0+z_1,q_0+z_2,q_0-z_1-z_2\). Their group sum is zero, so their points on the Tate cubic lie on one chord \(y=Mx+L\). Near \(q_0\), its slope and intercept are holomorphic divided differences: \(x'(q_0)\ne0\), because a nonzero three-torsion point is not a two-torsion point. For any two points on that chord, direct use of (11) gives

$$
[-y_i][y_j+(1-c)x_j-b]
-[-y_j][y_i+(1-c)x_i-b]
=(x_i-x_j)\,[(1-c)L+bM].
\tag{13a}
$$

Define \(h=(1-c)L+bM\). The denominator factors in the corresponding multiplier difference are nonzero here. Hence, after an invertible holomorphic target change, the actual effective ideal is

$$
\boxed{(f_1,f_2)=h\,(z_1-z_2,\ z_1+2z_2).}
\tag{13b}
$$

At the limiting triple fiber, \(R'(q_0)=R''(q_0)=0\) and \(R'''(q_0)\ne0\). Dividing \(R(q_0+z_1)-R(q_0+z_2)\) by \(x(q_0+z_1)-x(q_0+z_2)\) in (13a) shows

$$
h=\gamma(z_1^2+z_1z_2+z_2^2)+O(\|z\|^3),
\qquad \gamma\ne0.
\tag{13c}
$$

All units and \(\gamma^{-1}\) are uniformly bounded on the nearby limiting marked family. The quadratic is nondegenerate. Thus \(h\) is a product of two transverse smooth branches in suitable uniformly controlled local coordinates. Equations (13b)–(13c) imply the concrete boundary estimate

$$
|f_1|+|f_2|\ge c\,\operatorname{dist}(z,\{h=0\})^3.
\tag{13d}
$$

Indeed, \(|h|\) is bounded below by a constant times the square of the distance to its union of branches, while \(|z_1-z_2|+|z_1+2z_2|\) controls \(\|z\|\), which is at least that distance. The extra factor in (13b) is the torsion companion, including its embedded structure at the limiting curve. A normal-source formula that divided this factor away would lose the required group.

The physical class in this chart is the ordinary two-equation class obtained by eliminating only the nonzero Fourier modes. The invertible target change leading to (13b) multiplies its source by the exact determinant of that change; its derivatives and period homotopy are retained. In particular, neither \(h\) nor either linear factor in (13b) is canceled from the complex. For nearby parameters the origin is the isolated torsion configuration and the divisor \(h=0\) is the continuous group. Their sum is consequently the proper trace of this same class on the merged support. Although the two separate residue expressions can have inverse powers of \(h(0)\), the supported class and the collar construction below have no such denominator.

At \(c=1\), the triple inverse point is the identity and \(\lambda=-1\). All three packet centers coalesce. The ordinary blocks vanish there, and the following three-particle quotient replaces them.

## Triple quotient

Work first with one cluster of three original particles, in logarithmic additive coordinates

$$
z_i=a+d_i,\qquad d_1+d_2+d_3=0,\qquad
u=\sum_i d_i^2,\qquad v=\sum_i d_i^3,
\tag{15}
$$
$$
\mathcal D(d)=\prod_{i<j}(d_i-d_j).
\tag{16}
$$

The other clusters are temporarily parameters. The full logarithmic Bethe map is equivariant under permutations of these three particles. Its three entries consequently have the exact holomorphic interpolation form

$$
\ell_i=h+B d_i+C(d_i^2-u/3).
\tag{17}
$$

Here \(h,B,C\) are holomorphic functions of \(a,u,v\) and the variables of all other clusters. To verify holomorphicity at a collision, solve (17) by Cramer's rule where the \(d_i\) are distinct. Each numerator that is divided by the Vandermonde is alternating; analytic divisibility by each reflection hyperplane, followed by symmetry, gives a holomorphic symmetric quotient. This proves (17) across pair and triple collisions, and also when multiple clusters collide internally.

The interpolation matrix \(V\), with rows \((1,d_i,d_i^2-u/3)\), and the invariant-coordinate Jacobian satisfy

$$
\det V=-\mathcal D,\qquad
\det\frac{\partial(a,u,v)}{\partial(z_1,z_2,z_3)}=-2\mathcal D.
\tag{18}
$$

For the second identity, use \(d_3=-d_1-d_2\): the determinant of \(\partial(u,v)/\partial(d_1,d_2)\) is \(-6\mathcal D\), and the determinant of \(\partial(z_1,z_2,z_3)/\partial(a,d_1,d_2)\) is three.

Do this independently in the \(k\) clusters. In a local period gauge, the physical source is

$$
\Omega=\left(\prod_{r=1}^k\mathcal D_r^2\right)
U\,\bigwedge_{r,i}dz_{r,i},
\tag{19}
$$

with \(U\) holomorphic and invariant under \(S_3^k\). The vector zeros give exactly the displayed factors; all cross-cluster and chiral factors remain in \(U\). To avoid a special reference particle in this symmetric calculation, one may temporarily restore the common translation coordinate and add its regular equation. Taking its elementary residue at the end recovers the original gauge quotient with its fixed normalization.

Let \(G\) be the original logarithmic target, and \(F\) the target consisting of all \((h_r,B_r,C_r)\). Equation (17) is \(G=VF\) with block diagonal \(V\). The [complementary Koszul map](finite-beta-packet-full-class-transport.md) applies even when \(\det V=0\). The physical source has the holomorphic preimage

$$
\Omega_F=\frac{\Omega}{\det V}
=(-1)^k\left(\prod_r\mathcal D_r\right)U\,\bigwedge_{r,i}dz_{r,i}.
\tag{20}
$$

Under the finite quotient \(\pi:(a,d)\mapsto(a,u,v)\), of degree \(6^k\), (18) gives

$$
\Omega_F=2^{-k}\pi^*\!\left(U\,\bigwedge_r da_r\wedge du_r\wedge dv_r\right).
\tag{21}
$$

Its finite canonical trace is therefore \(3^k U\,\bigwedge_r da_r\wedge du_r\wedge dv_r\), with the same orientation as (18). This is an identity of the complete weighted local class. It does not assign a separate inverse-Jacobian weight to a branch of the diagonal. The harmless auxiliary translation residue is taken on both sides. Every constant from it remains fixed by that identical regular-factor operation.

The factor \(3^k\) in this convention is explicit. Its logarithm is \(O(k)\). Choosing other elementary symmetric coordinates changes (18) and (21) by their explicit constant Jacobian; it does not change the trace.

## Nonzero mode at the triple collision

On the packet fixed surface, every triple has the same \(d_i\). For a nonzero Fourier character, the transformation of its three-dimensional block follows from differentiating (17) on the zero fiber and using (18):

$$
\boxed{
\det\overline M_\chi
=\frac{\det M_\chi}{2\mathcal D^2}
=\frac{c_{k,\chi}}2\,
\frac{F(\lambda)}{\mathcal D^2}.
}
\tag{22}
$$

The derivatives of \(V\) multiply \(F\) and vanish on this zero fiber. Thus (22) is the actual quotient block identity, rather than a restriction guessed from the source cancellation.

The last ratio is a holomorphic unit in a common neighborhood of the \(c=1\) triple fiber. Here is a local verification that also covers nearby pair collisions. Let \(r_1,r_2,r_3\) be the three oriented center differences. They are the three small inverse points of \(R(r)=\lambda\), with

$$
r_1+r_2+r_3=0,\qquad
\mathcal D^2=(r_1r_2r_3)^2.
\tag{23}
$$

Set \(g=(\lambda+1)/(\lambda-1)\). The odd local function

$$
\frac{R(r)+1}{R(r)-1}
\tag{24}
$$

has a nonzero cubic coefficient at \(c=1\). Weierstrass preparation for its three small inverse points gives a monic cubic whose constant coefficient is \(g\) times a holomorphic unit. Indeed, at \(g=0\) one root is the identity for every nearby marked curve, and the derivative of that constant coefficient with respect to \(g\) is nonzero at the triple point. Therefore

$$
r_1r_2r_3=g\,q(g,b,c),\qquad q(0,b,1)\ne0.
\tag{25}
$$

After shrinking the fixed marked neighborhood, \(q\) and its inverse are bounded. Consequently

$$
\boxed{
\frac{F(\lambda)}{\mathcal D^2}
=\frac{(\lambda-1)^2}{\lambda\,q(g,b,c)^2}
}
\tag{26}
$$

is a bounded nonzero holomorphic unit through the triple collision and its nearby pair collisions. Equations (8), (22), and fixed-size adjugates give polynomial inverse bounds for every nonzero quotient Fourier block. The quotient entries and their required fixed-order derivatives are polynomially bounded: analytic divided differences in (17) use only finitely many extra derivatives of the original pair functions.

The source normalization after eliminating these regular quotient blocks is also fixed. Comparing (18)–(21) with the ordinary reduced two-form on their common unramified locus replaces its restricted coefficient by the known constant orbit factor times

$$
B_{k,s}\frac{F(\lambda)}{\mathcal D^2}.
\tag{27}
$$

Formula (26) makes this a nonzero holomorphic unit times \(B_{k,s}\), up to the explicit coordinate and orbit factors of logarithmic size \(O(k\log k)\). Thus the absolute source size at the triple chart is fixed by the actual scalar (10). No separate estimate of its large numerator and determinant denominator is substituted for that normalization.

The zero Fourier block has a uniformly regular residual normal coordinate in this quotient. At \(c=1\), the effective logarithmic pair multiplier has a nonzero cubic term at the origin. Summing that term over the three centers in (17) gives

$$
B=\gamma_1 u+O(u^2,uv,v^2),\qquad \gamma_1\ne0.
\tag{27a}
$$

The continuous full-fiber curve supplies the common zero through this point. Therefore the other residual equation \(C\) vanishes on the smooth local divisor \(B=0\), and is divisible by \(B\). This can also be read directly from (25). The same divisor description persists on a common sufficiently small marked neighborhood: \(\partial_u B\) remains nonzero. The triple quotient consequently has a regular normal coordinate even at \(c=1\). The original isolated three-coincident-center scheme is handled by the weighted complementary map, not by an additional singular inverse normal minor.

## Actual unit and period class

The logarithmic target change has the source unit

$$
u_\ell=\prod_{i=1}^{3k-1}\frac{\ell_i}{1-e^{\ell_i}},\qquad
u_\ell=(-1)^{3k-1}\left(1-\frac12\sum_i\ell_i+O(\ell^2)\right).
\tag{28}
$$

It cannot be omitted when transporting the physical class. A reference-particle choice can make this unit noninvariant under a triple permutation. The following explicit local homotopy permits the invariant representative (19), without discarding (28).

First flatten the local period gauge using the compactly supported homotopy

$$
\alpha(\rho_1)-\alpha(\rho_0)
=D\left[-\int_0^1(\sigma\cdot e)
\alpha(\rho_0+t\sigma)\,dt\right],
\qquad \sigma=\rho_1-\rho_0,
\tag{29}
$$

from [full class transport](finite-beta-packet-full-class-transport.md). In its holomorphic core, write exactly

$$
u_\ell-u_\ell(0)=\sum_i\ell_i v_i(\ell),
\qquad
v_i(\ell)=\int_0^1\partial_i u_\ell(t\ell)\,dt.
\tag{30}
$$

The difference between the source with (28) and the invariant source \(u_\ell(0)\Omega\) is \(D(\Omega\sum_i v_i e_i)\) there. Multiplying this primitive by an inner cutoff replaces the source only in that core and retains the exact annular correction. Formula (30) handles its complete first normal unit, not merely its value on the fiber. On a polynomially small neighborhood where \(\sum_i|\ell_i|\le1\), the unit, the primitive, and the finitely many derivatives needed here have polynomial bounds.

Place every triple-quotient ramification point of the chosen support inside this flat core. On the transition annulus, each \(\mathcal D_r\) is nonzero. This can be enforced on the full normal support, not only on the packet curve: its curve value has a polynomial lower bound on the annulus, while its fixed derivatives are polynomially bounded, so a thinner polynomial normal radius retains that lower bound. The finite map is then étale on the transition support. Equations (29)–(30), the complementary map for \(V\), and finite canonical trace transport every correction there. The core is the holomorphic quotient (21). Thus no unsupported pushforward of a merely invariant smooth function through a branched quotient is required.

The effective period character is also explicit. In the original quotient basis \(1,\eta=(\tau+s)/k\), a center shift by \(1\) has trivial source character, while a shift by \(\eta\) permutes its \(k\) particles and moves exactly one particle by the original \(\tau\)-period. Its source character is the corresponding effective multiplier \(A_a\). If the reduced quotient basis is

$$
\omega=m\eta-n,\qquad \omega Z=a\eta+b,
\tag{31}
$$

the two characters are \(A_a^m\) and \(A_a^a\), respectively. Under (2), \(m,a=O_{H_0}(\sqrt k)\), since the imaginary parts of both short basis vectors are their integer coefficients times \(y/k\). The descended two-equation class therefore uses the actual period coordinate

$$
r_a=m\rho_{1,a}+a\rho_{Z,a},
\tag{32}
$$

with these transition integers. Its needed derivatives have polynomial norm. It is not replaced by a horizontal \(k\)-character or an arbitrarily chosen scalar source. The local flattening (29) and annular homotopies retain (32) across the triple quotient, just as they do across the pair quotient.

## Polynomial neighborhood and actual source jet

The physical zero and pole bases use the simultaneous weighted blowups of [packet base extension](finite-beta-packet-base-extension.md). Their resolved nonzero block determinant is a nonzero fixed local unit times \(c_{k,\chi}\). The physical pole is canceled by the actual coordinate Jacobian. In the thick marked family those local units and their inverses are bounded; the original pair units and their fixed derivatives have the polynomial bounds established after (10).

Away from the triple region, an ordinary pair collision uses [the complete pair quotient](finite-beta-packet-collision-full-mode.md). Its determinant is proportional to \(F_0(1)^2c_{k,\chi}\). Whenever that factor becomes small through \(c\to1\), the triple chart (15)–(26) is used instead. There is no division by a small \(F_0(1)\) left inside the triple region.

In each chart, eliminate the \(3(k-1)\) nonzero Fourier equations after the appropriate quotient or base resolution. Exact packet symmetry makes their zero locus the packet surface, so this is the same exact regular-factor elimination used in [packet normal trace](finite-beta-packet-normal-trace.md). It introduces no unknown off-packet displacement of that surface.

The first normal derivative of the actual reduced source includes

$$
\partial\log U
-\sum_{\chi\ne1}\operatorname{tr}
\left(\overline M_\chi^{-1}\partial\overline M_\chi\right),
\tag{33}
$$

with the ordinary, base, pair, or triple quotient blocks appropriate to that chart. All terms in (33) have polynomial size. At a source zero the undivided holomorphic derivative is used instead. The source normalization is supplied by (6), the actual base comparison, the pair comparison, or (27). The target units and the correction (30) are included in the same class. These give, on a polynomially small two-dimensional neighborhood of the curve,

$$
|\Omega^{\mathrm{red}}|+
|\nabla\Omega^{\mathrm{red}}|
\le |B_{k,s}|\exp[O(k\log(k+1))],
\tag{34}
$$

and the analogous fixed-order bounds on overlaps. One can obtain the neighborhood itself from the polynomial derivative bounds and the polynomial inverse blocks. This is a fixed-dimensional continuation of the reduced source. A Cauchy estimate in all \(3k-1\) original variables is not involved.

## Choosing the merged support

Only a polynomial-scale dichotomy is needed. Here are the choices in the order that avoids a circular separation assumption.

At \(c=1\) and \(c=-1/8\), take the complete limiting effective fiber consisting of the continuous curve and precisely the torsion or coincident-center points that meet it. Use the triple quotient at the first value, and ordinary packet coordinates at the second. The other effective three-torsion configurations are a fixed positive distance away on a sufficiently small marked-parameter neighborhood. The base charts remain the ones already described.

After regular-factor elimination, the residual map has two equations on a resolved surface. On the compact limiting marked family, choose a tube of radius \(r=k^{-D}\) about the stated fiber. Its boundary can be chosen with

$$
|f_1|+|f_2|\ge c r^3
\tag{35}
$$

in fixed normalized effective coordinates; replacing the target frame introduces only a known polynomial factor in \(k\). Near the two nonzero triple fibers this is exactly (13d). Near the identity triple fiber the quotient coordinate (27a) gives the stronger bound \(c r\). At the remaining ordinary points, simple ramification points, resolved bases, and pair quotients, a uniformly nonzero normal minor gives the same stronger bound. These charts cover the complete limiting fiber. Thus (35) is supplied by the actual local equations, including the singular torsion factor, rather than by an unspecified compactness or inverse-normal assertion.

Let \(C\ge1\) dominate all fixed-order derivative, coordinate-change, and inverse-block exponents in the limiting charts, before using an inverse residual normal minor. One admissible explicit order of choices is

$$
D=2C+4,\qquad A=12(C+2)^2,\qquad r=k^{-D}.
\tag{35a}
$$

Then the polynomial inverse bounds of the nonzero Fourier blocks persist throughout the tube. Within (3) or (4), compare the actual marked parameter to \((b,1)\) or \((b,-1/8)\), respectively. The parameter displacement is at most \(k^{-A}\). The inequalities \(A>C+3D\) and \(A>2C\) make its change of the boundary map less than half the right side of (35), and its change of each transverse block less than half the inverse-bound margin, for sufficiently large \(k\). This comparison is in a local marked elliptic parameter chart; if the underlying original torus and flavor are analytically varied to make it, their changes and derivatives cost only additional fixed powers of \(k\), already included in \(C\).

The spectral comparison at the auxiliary limiting parameter uses no new nonvanishing theorem. Evaluate its constants at a fixed ordinary curve value, for example \(\lambda=1\), where the fixed-coordinate block entries have the polynomial derivative bound. Their change from the actual physical constants is \(k^C k^{-A}\), smaller than their physical lower bound (8). This first gives the limiting lower bound; the exact complete-curve determinant identity then transports it to the limiting charts. The same ordinary point and the logarithmic source derivative bound transport the actual scalar normalization (10) to that auxiliary comparison. The limiting family is used only to choose and estimate a collar; the trace evaluated in (38) still has the actual parameters.

The nearby curve and added companions are at distance \(O(k^{-A/3})\) from the limiting support; the exponent \(1/3\) is a loose uniform bound from the degree-three local fiber, and (13c) gives the stronger square-root scale at the nonzero torsion point. Since \(A/3>D\), they lie inside the tube. The boundary stays away from the zero fiber, and no other effective torsion point enters. Exact regular-factor elimination excludes an additional nonpacket component in the corresponding full neighborhood. The remaining zero equations are exactly the effective two equations, with their full scheme structure. Their complete fiber inside this support is the grouping in (3)–(4).

This construction also explains why a possible transverse resonance at a nearby but larger displacement is irrelevant. A small nonzero Fourier character can have a different off-curve scale; no fixed-radius invertibility claim is made. The tube is chosen first from polynomial block bounds, and the parameter window is then chosen much smaller. Outside that window, (14) supplies polynomial ordinary ramification margins instead. The two cases cover every physical parameter in (2).

## Fixed-dimensional proper pairing

Use the actual transported two-equation cocycle \(\alpha\), including (28)–(32), on the support just constructed. Let \(\chi\) be a cutoff equal to one near its complete zero fiber. On its collar, take the explicit Koszul contraction

$$
s=\frac{\overline f_1e_1+\overline f_2e_2}
{|f_1|^2+|f_2|^2},
\qquad
\mathcal H=s-s\bar\partial s.
\tag{36}
$$

In the appropriate Hermitian line frame this is the usual metric dual formula. The localized representative is

$$
\widehat\alpha=\chi\alpha+(\bar\partial\chi)\mathcal H\alpha.
\tag{37}
$$

All collar denominators in (36), cutoff derivatives, coordinate and target transitions, and period coefficients have polynomial bounds by (14) or (35). The number of polynomial-size charts needed is polynomial. The complex and the ambient surface now have dimension two; its exterior series and derivative order are fixed. Combining (34) with (36)–(37) gives

$$
\left|\frac1{(2\pi i)^2}
\int\widehat\alpha_{\mathrm{top}}\right|
\le |B_{k,s}|\exp[O_{H_0}(k\log(k+1))].
\tag{38}
$$

This is the complete proper trace of the grouped fiber. It stays regular as the two effective equations cease to define a reduced normal divisor. The estimate uses their full Koszul complex; no scalar restriction or first-normal formula is continued through such a point.

The global physical normalization is \( (-1)^{N-1}I_1^{N-1}/N!\). Its logarithm and the complete particle-labeling orbit contribute at most \(O(N\log N)\). The finite pair and triple orbit factors have the same permissible size. Combining (10) and (38), with the exact physical trace identity, proves (5).

## Scope

The grouping is part of the statement. It provides no lower bound and does not show that a nearly coalescing continuous group is individually small. It covers bounded reduced quotient height for the actual cyclic three-packet family. It does not cover growing height, other continuous packet structures, or an unrestricted sum of all Bethe groups. The usefulness of the construction is that a missing arithmetic critical-value margin is replaced by an explicit full-class local quotient and a polynomial-scale grouped residue, while the actual source scalar, determinant product, target unit, period character, and base structure all remain in the calculation.
