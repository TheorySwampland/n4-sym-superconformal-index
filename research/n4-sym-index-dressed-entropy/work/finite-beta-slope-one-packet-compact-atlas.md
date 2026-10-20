# The actual slope-one packet curve and compact trace

Date: 2026-10-20. The subgroup

$$
H_1=\left\langle
\exp\!\left(\frac{\log p+2\pi i}{k}\right)
\right\rangle,\qquad N=3k,
\tag{1}
$$

has an actual degree-three quotient multiplier with a uniformly controlled resolved atlas. Its effective flavor is determined below from the physical balanced branch. Every integer \(k\) is included: the relevant small parameter has \(124\) possible phases, and no \(5\mid k\) degeneration occurs.

The atlas includes the two extreme multiplier regions, the physical bases over \(0,\infty\), and the complete square-quotient collision group over \(-1\). The [full-class transport](finite-beta-packet-full-class-transport.md) and [actual quotient first-jet construction](finite-beta-packet-quotient-normal-jet.md) therefore transfer to this subgroup with additional cost \(\exp[O(k\log k)]\). If \(B_k\) denotes its complete reduced source coefficient, the result is

$$
\boxed{
|\mathfrak T_{k,H_1}|
\le |B_k|\exp[O(k\log k)].
}
\tag{2}
$$

This is a bound for the proper group with its physical source class. It does not assign an independent trace to one labeled branch at a collision. The deductions below await independent review.

## Actual lattice and flavor

Keep the physical parameters

$$
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
p=e^{2\pi i\tau},\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
\delta=\frac{\beta}{9k^2}.
\tag{3}
$$

The balanced flavor point used by the physical multiplier is

$$
a=e^{-4\pi i/5-\delta/2},\qquad
t=a^2,\qquad v=p/a,\qquad
\alpha=-\frac25+\frac{i\delta}{4\pi}.
\tag{4}
$$

In particular, choosing the other square root of \(t\) without also changing \(v\) would change the problem.

Put

$$
\sigma=\tau+1=\frac9{10}+\frac{i}{2\sqrt{15}},
\qquad
\eta=\frac{\sigma}{k},\qquad
h=e^{2\pi i\eta}.
\tag{5}
$$

The generator has exact order \(k\) in \(E_\tau\). Indeed, the imaginary part of \(j\eta\in\mathbb Z+\tau\mathbb Z\) forces \(j/k\) to be an integer. The quotient lattice is exactly

$$
\mathbb Z+\tau\mathbb Z+\eta\mathbb Z
=\mathbb Z+\eta\mathbb Z,
\tag{6}
$$

because \(\tau=k\eta-1\). Thus this is the torus of modulus \((\tau+1)/k\), not that of modulus \(\tau/k\).

Apply the explicit dual coordinate \(w=z/\eta\), where \(x=e^{2\pi iz}\), and put

$$
X=e^{2\pi iw},\qquad
P=e^{-2\pi i/\eta}=Q_1^k,\qquad
\log Q_1=-\frac{2\pi i}{\sigma}.
\tag{7}
$$

All fractional powers below use this logarithm. Direct arithmetic gives

$$
\frac1\sigma=\frac{135}{124}-i\frac{5\sqrt{15}}{124},
\qquad
\log Q_1=-\frac{75}{62}\beta-\frac{135\pi i}{62}.
\tag{8}
$$

The reduced phase of \(Q_1\) is \(e^{-11\pi i/62}\), but replacing the logarithm in (8) by that reduced argument in a fractional power would be incorrect.

Define

$$
T=Q_1^{k/5},\qquad
u=e^{-\delta k/(2\sigma)},\qquad
A=e^{2\pi i\alpha/\eta}.
\tag{9}
$$

The actual flavor identification is then

$$
\boxed{
P=T^5,\qquad A=T^2u,\qquad
T=\exp\!\left[-\frac{15}{62}\beta k-\frac{27\pi i}{62}k\right],
\qquad u=1+O(k^{-1}).
}
\tag{10}
$$

The phase of \(T\) cycles through \(124\) classes. Its modulus is \(\exp[-15\beta k/62]\) in every class. The estimates below are analytic estimates for small complex \(T\) and \(u\) in a fixed neighborhood of one, so they do not select a phase subsequence.

The four divisor classes stay distinct even before taking the large-rank limit. Equality of two would imply \(r\alpha\in\mathbb Z+\eta\mathbb Z\) for some \(1\le |r|\le4\). Comparing imaginary parts would require the integer coefficient of \(\eta\) to equal \(r/(18k)\), which is impossible. Thus the physical regulator does not hide a divisor collision in an integer class.

## Exact degree-three map

Let \(R\) be the physical pair multiplier and set

$$
R_{H_1}(x)=\prod_{r=0}^{k-1}R(xh^r).
\tag{11}
$$

Its divisor on the quotient torus is
\(2[a]+[a^{-2}]-2[a^{-1}]-[a^2]\), and its value at the identity is \(-1\), as in the general cyclic-packet construction. After (7) and (10), uniqueness of a meromorphic function with that divisor and normalization gives

$$
\boxed{
\mathscr R(X)=
-X\frac{\theta(A^2X;P)}{\theta(A^2/X;P)}
\left[\frac{\theta(A/X;P)}{\theta(AX;P)}\right]^2,
\qquad R_{H_1}(x)=\mathscr R(X).
}
\tag{12}
$$

Thus the dual map is identified from the actual lattice, flavor point, divisor, and identity value. No modular transformation of a gamma-source action is inferred from this identity.

Representatives of its four divisor classes in the dual annulus are

$$
\boxed{
Tu^{-2},\qquad T^2u,\qquad T^3u^{-1},\qquad T^4u^2.
}
\tag{13}
$$

They occupy four distinct radial scales. This explains why a horizontal-type \(5\mid k\) flavor collapse does not occur here. Writing
\(\mathscr D=X\partial_X\log\mathscr R\), the physical logarithmic derivative is

$$
D_{H_1}(x)=\frac{k}{\sigma}\mathscr D(X).
\tag{14}
$$

## Base and ramification

The theta identities used in [the resolved vertical atlas](finite-beta-vertical-packet-resolved-atlas.md) are identities for the function (12) with \(P=T^5\) and \(A=T^2u\). Their product estimates are uniform for complex \(T\) in a small disk and \(u\) near one. They therefore apply to the actual sequence (10), without requiring \(\arg T\) to converge.

For clarity, the needed specialized estimates are recorded here. At the double zero and simple pole,

$$
\mathscr R(Ae^\zeta)=c_0\zeta^2[1+O(\zeta)],\qquad
\mathscr R(A^2e^\zeta)=\frac{c_\infty}{\zeta}[1+O(\zeta)],
$$
$$
\boxed{
c_0=Tu^{-2}[1+O(T)],\qquad
c_\infty=T^{-1}u^2[1+O(T)],\qquad
c_0c_\infty=1+O(T).
}
\tag{15}
$$

These follow by reducing \(\theta(A^3;P)\) and \(\theta(A^4;P)\) with one theta shift; every remaining factor is \(1+O(T)\). In physical logarithmic coordinates the coefficients are

$$
c_H=\left(\frac{k}{\sigma}\right)^2c_0,\qquad
c_{tH}=\frac{\sigma}{k}c_\infty.
\tag{16}
$$

Use the actual simultaneous base blowup \(u_r^{\mathrm{out}}=w_r^2\xi_r\). On its packet fixed surface the coordinates

$$
\zeta=\frac{k}{\sigma}w,\qquad
\nu=\frac{\sigma}{k}\xi
\tag{17}
$$

give a fixed-size holomorphic chart around \((0,1)\). One extreme multiplier has
\(|\partial_\nu A_{\mathrm{ext}}|\ge c>0\). This is the residual normal coordinate at the base; it does not require an exponentially small inverse minor. Inversion gives the same chart at infinity.

The two low-end ordinary critical points lie in \(X=T^{3/2}Y\). Direct expansion of (12) gives

$$
\frac{\mathscr R(T^{3/2}Y)}{Tu^{-2}}
=1-\sqrt T\left(u^2Y+\frac{2u}{Y}\right)+O(T).
\tag{18}
$$

Consequently,

$$
Y_\pm=\pm\sqrt{2/u}+O(\sqrt T),\qquad
\boxed{
\lambda_\pm=Tu^{-2}
\left[1\mp2\sqrt2\,u^{3/2}\sqrt T+O(T)\right].
}
\tag{19}
$$

These critical points are simple and their values have separation at least \(c|T|^{3/2}\). The third inverse point at either critical value has

$$
X_3=T^2\left(\frac u2+O(\sqrt T)\right),\qquad
\mathscr D(X_3)=-4+O(\sqrt T).
\tag{20}
$$

It supplies a nonzero residual normal coefficient at the ramified fiber. The reciprocal high-end pair follows by inversion. Together with the double zero and double pole, these are six simple ramification points. The degree-three elliptic map has total ramification six, so no additional or totally ramified fiber is omitted.

The ordered complete-fiber cover therefore has the same smooth genus-four normalization as the simply branched degree-three model. The smallest spherical separation of its branch values is bounded below by \(c|T|^{3/2}\). This controls the cut geometry and the inverse branch coordinates with fixed powers of \(|T|^{-1}\).

Throughout the low extreme region one can choose an inverse point of the form \(X=A/(1+v)\). The exact theta expression has

$$
\frac{\mathscr R(X)}{Tu^{-2}}=v^2E(v;T,u),\qquad
E=1+O\bigl(|T|(1+|v|)\bigr),\qquad
|\partial_v\log E|\le C|T|,
\tag{21}
$$

for \(\operatorname{Re}v\ge-1/4\), \(|v|\le C|T|^{-1/2}\). Choose the square root of \(\lambda/(Tu^{-2})\) with nonnegative real part and use the nearby actual inverse. Then \(|1+v|\ge c(1+|v|)\) and

$$
|\mathscr D|\ge c>0.
\tag{22}
$$

The point \(v=0\) uses (17). Inversion handles the whole high region. A fixed compact multiplier annulus handles the middle region. Thus the residual Bethe system always has a normal derivative bounded below by a constant times \(k\), or by a fixed constant in the scaled base chart.

## Normal block and physical separation

The cyclic-packet determinant identity applies to (1):

$$
\det M_s=c_{k,s}F(\lambda),\qquad
\Delta_k=C_k^\perp F(\lambda)^{k-1},\qquad
F(\lambda)=\frac{(\lambda+1)^2}{\lambda}.
\tag{23}
$$

The [slope-one spectral calculation](finite-beta-slope-one-soft-spectrum.md) gives, uniformly in \(1\le s<k\),

$$
c_{k,s}
=\left(\frac{k}{\sigma}\right)^3
Tu^{-2}\,\mathfrak a_s\mathfrak a_{k-s}
\left[1+O(|T|^{1/2})\right],
\tag{24}
$$

with \(\mathfrak a_s\) and their inverses bounded independently of \(k,s\). In particular, all constants are nonzero for sufficiently large \(k\). This uniform endpoint assertion is an input from that calculation; it is not inferred from a fixed-mode approximation.

At a physical base, the resolved block has determinant

$$
\frac{c_{k,s}}{c_H}
=\frac{k}{\sigma}\,
\mathfrak a_s\mathfrak a_{k-s}
[1+O(|T|^{1/2})].
\tag{25}
$$

Thus the exponentially small factors cancel in the actual blowup coordinate. Its entries, fixed-order derivatives, and inverse are polynomially bounded.

At the coincident-packet fiber, (12) gives
\(F_0(1)=(k/\sigma)[1+O(T)]\). The complete quotient block has determinant

$$
-2F_0(1)^2c_{k,s},
\tag{26}
$$

by the [full-mode collision theorem](finite-beta-packet-collision-full-mode.md). Its fixed-order inverse bounds are at most \(\exp[O(k)]\). The zero mode has rank one. Thus the full squared-difference quotient is a smooth curve at this actual collision; no separate even-block hypothesis is needed.

The physical kernel bounds also hold for this slope. In the basis \((1,\sigma)\), the transverse coordinate of the flavor point is

$$
-\frac25-\frac{9}{10}\frac1{18k^2}.
\tag{27}
$$

It stays a fixed distance from the slope circle and from its half-shifted circle. The nearest relevant half-shift separation tends to \(1/10\). Thus the chiral divisors stay uniformly away from the collision circles. Nonzero grid separations along the primitive slope cycle are at least \(c\min(r,k-r)/k\). At a base the specified self-triple poles have already been removed by the physical blowup; the remaining different-triple factors have these grid bounds or a fixed transverse separation.

Away from the base and collision cores, the dual divisor separation in (13) and the branch discrimination in (19) give physical distances at least \(|T|^Ck^{-C}\). Fixed-nome theta and gamma products then bound each required fixed-order logarithmic derivative by \(|T|^{-C_J}k^{C_J}\). Since
\(-\log|T|=15\beta k/62\), these are \(\exp[O_J(k)]\) times powers of \(k\).

The full source magnitude is not estimated by multiplying such pairwise bounds. Its restricted size is kept exactly as \(B_kF(\lambda)\). Actual normal derivatives use the sum of pair logarithmic derivatives and the sum
\(\sum_s\operatorname{tr}(M_s^{-1}\partial M_s)\). At a collision use the analytic quotient blocks and the corrected off-fiber source from the quotient-jet theorem. At a base use the resolved blocks (25). The number of summands adds polynomial factors.

Consequently the actual zeroth and first normal source coefficients on the complete resolved atlas satisfy

$$
|\omega_{k,0}|+|\omega_{k,1}|
\le |B_k|\exp[O(k\log k)].
\tag{28}
$$

The same argument gives every fixed derivative order needed for the quotient reconstruction. In particular it includes the original regularized source through order four and target through order five. Each known vector square or odd target factor is removed separately; there is no derivative order growing with \(k\).

## Period and full-class transfer

A center shift by \(h\) cycles its packet. Its last particle moves by \(h^k=p\,e^{2\pi i}=p\). The extra angular loop leaves the multiplicative gamma source unchanged. Therefore the reduced source has the single effective character \(A_b^*\), rather than its \(k\)-th power.

The dual period has length \(O(k)\), and the period representatives can be bounded explicitly. If \(\tau'=-k/\sigma\), then

$$
\rho(w)=\operatorname{Re}w
-\frac{\operatorname{Re}\tau'}{\operatorname{Im}\tau'}
\operatorname{Im}w
\tag{29}
$$

increases by one under \(w\mapsto w+1\) and is unchanged under \(w\mapsto w+\tau'\). It is bounded between zero and one on the corresponding fundamental parallelogram; its linear derivative coefficients are independent of \(k\). Composing it with the quantitative atlas and smoothing the cuts costs at most \(\exp[O(k\log k)]\).

All logarithmic target units and their first normal derivatives remain part of the source. The whole-cocycle complementary map, local period-gauge homotopy, and finite square pushforward in the earlier full-class theorem apply verbatim to these actual coordinates. Its transition annuli can be chosen to avoid every ramification divisor, with normal radii at least \(\exp[-O(k\log k)]\), using (28) and the bounded quotient coordinate derivatives.

After the regular Fourier factors are eliminated, only two-equation transitions remain. The compact trace construction uses their controlled source and map jets, period representatives, and cutoff derivatives. There is no unknown global primitive and no product estimate on the original high-dimensional Koszul exterior powers. Applying that construction to (28) proves (2), with the physical bases and the full collision orbit retained.

## Physical quadratic bound

Write the full physical source restriction as
\(\mathcal W_{3k}|_C=K_kF(\lambda)^k\). The cofactor normalization for this cyclic slope gives

$$
B_k=\frac{kK_k}{C_k^\perp}.
\tag{30}
$$

The separate [actual gamma-source calculation](finite-beta-slope-one-gamma-source.md) and [spectral calculation](finite-beta-slope-one-soft-spectrum.md), combined in [the reduced-source calculation](finite-beta-slope-one-reduced-source.md), give

$$
\log|K_k|
=-\frac{1019}{23064}\beta(3k)^2+O(k\log k),
\qquad
\log|C_k^\perp|
=-\frac5{186}\beta(3k)^2+O(k\log k).
\tag{31}
$$

These are slope-one input rates, not rates obtained by renaming the vertical nome. Subtracting them yields

$$
\log|B_k|
=-\frac{133}{7688}\beta(3k)^2+O(k\log k).
\tag{32}
$$

The physical Cartan and Weyl normalization, finite packet choices, and complete labeled orbit change the logarithm by at most \(O(k\log k)\). Equations (2) and (32) therefore imply the signed proper-group upper bound

$$
\boxed{
\left|\mathcal I^{H_1}_{3k,\mathrm{packet}}\right|
\le
\exp\!\left[
-\frac{133}{7688}\beta(3k)^2+O(k\log k)
\right].
}
\tag{33}
$$

No nonzero lower bound is asserted. This controls the specified slope-one continuous group for all sufficiently large integers \(k\), with the physical regulator fixed as in (3). It does not classify or bound other cyclic slopes or the sum over all remaining Bethe groups.
