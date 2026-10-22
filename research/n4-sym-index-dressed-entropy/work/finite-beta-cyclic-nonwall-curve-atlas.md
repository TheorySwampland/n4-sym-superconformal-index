# Quantitative curve atlas at a nonwall cyclic cusp

Date: 2026-10-22. The actual nonwall cyclic quotient has a complete resolved curve atlas whose geometric coefficients, inverse normal coefficients, and every fixed-order regular-unit derivative have size at most \(e^{C_J\mathfrak h}k^{C_J}\). Here \(\mathfrak h\) is the reduced quotient height. The estimate includes the zero and pole bases, every ordinary ramification point, and the complete pair-collision quotient.

The actual normalized flavor is retained as \(A=T^\nu u\), with \(\nu=1,2\), \(P=T^5\), and \(u=e^{-\beta/(18kw)}\). The other two nonwall radial classes follow by flavor inversion. All phases of \(T\) are allowed. The radial-two chart is the complex-parameter version of the existing vertical atlas; the radial-one chart and its normal coefficients are derived below.

Combined with [the uniform nonwall spectrum](finite-beta-cyclic-nonwall-spectrum.md), these are quantitative inputs for the full source-class transfer. This note does not itself perform the global signed trace pairing. It keeps the restricted scalar \(B_{k,s}=kK_{k,s}/C_{\perp,k,s}\) exact and estimates relative source-unit derivatives, rather than taking an absolute product of its original pair factors. The new deductions await independent review.

## Actual parameter and bound

Use the physical parameters and reduced quotient coordinate

$$
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
\beta=\frac\pi{\sqrt{15}},\qquad
\delta=\frac{\beta}{9k^2},\qquad
\omega=\frac wk,\quad w=m\tau+r,
$$
$$
Z\in\mathbb H,\qquad \mathfrak h=\operatorname{Im}Z
=\frac{k\operatorname{Im}\tau}{|w|^2},\qquad
P=e^{2\pi iZ}.
\tag{1}
$$

Assume \(m\not\equiv0\pmod5\). After retaining the integer flavor period and its character, then using inversion if needed, the actual quotient flavor is exactly

$$
\boxed{
P=T^5,\qquad A=T^\nu u,\qquad
\nu\in\{1,2\},\qquad
u=e^\eta,\quad \eta=-\frac{\beta}{18kw}.
}
\tag{2}
$$

The phase of \(T\) is fixed by the actual marked flavor, as in the nonwall-spectrum theorem. It need not converge. Uniformly in the slope, \(|\eta|\le C/k\), and

$$
|T|=e^{-2\pi\mathfrak h/5},\qquad
c\le |w|\le C\sqrt k,\qquad \mathfrak h\le Ck.
\tag{3}
$$

Fix a sufficiently large constant \(\mathfrak h_*\). All estimates below hold for \(\mathfrak h\ge\mathfrak h_*\) and sufficiently large \(k\), with constants independent of the slope. For every fixed derivative order \(J\), the complete atlas can be chosen with radii and separations at least

$$
|T|^{C_J}k^{-C_J},
\tag{4}
$$

and with geometric transition derivatives, inverse residual normal coefficients, regular-unit relative derivatives, and individual Fourier-block inverse derivatives bounded by

$$
\boxed{|T|^{-C_J}k^{C_J}=e^{C'_J\mathfrak h}k^{C_J}.}
\tag{5}
$$

Any fixed \(J\), in particular \(J\ge6\), is allowed. This supplies the source through order four and the target through order five needed in the existing pair-quotient class construction. A polynomial number of charts of bounded type is sufficient. No factor of the form \(e^{Ck\mathfrak h}\) is introduced by multiplying individual inverse bounds.

## Exact map and base coefficient

Uniqueness from the elliptic divisor and the value at the identity identifies the actual quotient multiplier with

$$
\mathscr R(X)
=\frac{\theta(A^2X;P)\theta(X/A;P)^2}
{\theta(X/A^2;P)\theta(AX;P)^2}
=-X\frac{\theta(A^2X;P)}{\theta(A^2/X;P)}
\left[\frac{\theta(A/X;P)}{\theta(AX;P)}\right]^2.
\tag{6}
$$

Its divisor is \(2[A]+[A^{-2}]-2[A^{-1}]-[A^2]\), and
\(\mathscr R(X^{-1})=\mathscr R(X)^{-1}\), \(\mathscr R(1)=-1\). Write \(\mathscr D=X\partial_X\log\mathscr R\). In the original logarithmic coordinate,

$$
D_H=\omega^{-1}\mathscr D.
\tag{7}
$$

Let \(E(P)=(P;P)_\infty\). The exact double-zero and simple-pole coefficients are

$$
c_0=-\frac{A\theta(A^3;P)E(P)^4}
{\theta(A;P)\theta(A^2;P)^2},\qquad
c_t=-\frac{\theta(A^4;P)\theta(A;P)^2}
{E(P)^2\theta(A^3;P)^2},
\tag{8}
$$

so that \(\mathscr R(Ae^z)=c_0z^2[1+O(z)]\) and
\(\mathscr R(A^2e^z)=c_tz^{-1}[1+O(z)]\). Theta shifts give, uniformly for complex \(T\) and \(u\) in a fixed neighborhood of one,

| Radial class | \(c_0\) | \(c_t\) | \(g:=c_0c_t\) |
| --- | --- | --- | --- |
| \(\nu=1\) | \(-Tu[1+O(T)]\) | \(-1+O(T)\) | \(Tu[1+O(T)]\) |
| \(\nu=2\) | \(Tu^{-2}[1+O(T)]\) | \(T^{-1}u^2[1+O(T)]\) | \(1+O(T)\) |

For \(\nu=1\), every theta argument \(A^j\), \(1\le j\le4\), lies between the nome boundaries, so the first row follows directly. The second row is obtained by one period shift in \(A^3\) and \(A^4\), exactly as in [the vertical resolved atlas](finite-beta-vertical-packet-resolved-atlas.md). The errors and every fixed number of scaled derivatives are uniform.

## Radial-one branch geometry

Suppose \(A=Tu\). On \(X=AY\), for \(Y\) in a fixed neighborhood of \(-1\), the theta product gives

$$
\mathscr R(AY)=-Tu\,\frac{(Y-1)^2}{Y}[1+O(T)]
\tag{9}
$$

with uniform derivatives. The limiting derivative has a simple zero at \(Y=-1\). Hence there is one ordinary critical point

$$
X_{\mathrm{lo}}=-A[1+O(T)],\qquad
\boxed{\lambda_{\mathrm{lo}}=4Tu[1+O(T)].}
\tag{10}
$$

Inversion supplies its high reciprocal point and value.

The remaining two ordinary critical points lie in the central neck. Put \(X=T^{5/2}Y\), with a local square-root choice. Reducing the large theta arguments gives

$$
\mathscr R(T^{5/2}Y)
=1+\sqrt T\,u^{-2}(Y-Y^{-1})+O(T),
$$
$$
\mathscr D(T^{5/2}Y)
=\sqrt T\,u^{-2}(Y+Y^{-1})+O(T).
\tag{11}
$$

The error is uniform with fixed-order derivatives near \(Y=\pm i\). Consequently

$$
Y_\pm=\pm i+O(\sqrt T),\qquad
\boxed{\lambda_{\mathrm n,\pm}
=1\pm2i\sqrt T\,u^{-2}+O(T).}
\tag{12}
$$

Together with the double zero at \(A\) and double pole at \(A^{-1}\), (10) and (12) give six simple ramification points. Riemann–Hurwitz excludes any additional ramification. The branch values are distinct, and their least spherical separation is bounded below by

$$
\boxed{c|T|,\qquad \nu=1.}
\tag{13}
$$

The low value is at distance comparable to \(|T|\) from zero; the high value has the same spherical distance from infinity. The neck pair has separation comparable to \(|T|^{1/2}\), and stays near one. All these statements retain the phase and the actual \(u\).

## Radial-two branch geometry

For \(A=T^2u\), the theta expansions in the vertical resolved atlas apply as identities in small complex \(T\) and nearby complex \(u\). In the low neck \(X=T^{3/2}Y\),

$$
\frac{\mathscr R(T^{3/2}Y)}{Tu^{-2}}
=1-\sqrt T\left(u^2Y+\frac{2u}{Y}\right)+O(T).
\tag{14}
$$

Thus

$$
Y_\pm=\pm\sqrt{2/u}+O(\sqrt T),\qquad
\boxed{\lambda_\pm
=Tu^{-2}\left[1\mp2\sqrt2\,u^{3/2}\sqrt T+O(T)\right].}
\tag{15}
$$

Inversion gives the high pair. The double zero and double pole again exhaust the remaining ramification. The least spherical separation is

$$
\boxed{c|T|^{3/2},\qquad \nu=2.}
\tag{16}
$$

In both radial classes, a fixed disk about \(\lambda=-1\) contains no branch value. Hence the deep cusp has no approaching triple-collision fiber of the type requiring the bounded-height exceptional grouping.

## A normal coefficient on every ordinary fiber

There is a uniform nonzero residual normal coefficient, rather than only a nonzero discriminant. For either radial class, on a fixed outer annulus,

$$
\mathscr R(X)=-X[1+O(T)],\qquad \mathscr D(X)=1+O(T).
\tag{17}
$$

Thus every multiplier in a fixed middle annulus has an inverse point near \(-\lambda\) with \(|\mathscr D|\ge c\). This includes the neck values near one and the collision value minus one in the radial-one class.

For the radial-one low region, use the companion near the simple zero rather than the two coalescing points near \(A\). Set \(X=(P/A^2)Z_0=T^3u^{-2}Z_0\). Direct theta inversion gives the exact identity

$$
\mathscr R((P/A^2)Z_0)
=-\frac{\theta(Z_0;P)}{Z_0}
\frac{\theta(T^2u^{-3}Z_0;P)^2}
{\theta(Tu^{-4}Z_0;P)\theta(T^4u^{-1}Z_0;P)^2}.
\tag{18}
$$

On a fixed neighborhood of \(Z_0=1\), this is

$$
\mathscr R=(1-Z_0^{-1})\mathcal E(Z_0),\qquad
\mathcal E=1+O(T),
\tag{19}
$$

including derivatives and the removable value at \(Z_0=1\). For a fixed sufficiently small \(\lambda_*>0\), its inverse is analytic on \(|\lambda|<\lambda_*\), with

$$
Z_0=(1-\lambda)^{-1}+O(T|\lambda|),\qquad
|\mathscr D|\ge c/|\lambda|\quad(0<|\lambda|\le\lambda_*).
\tag{20}
$$

Inversion controls the high region. The base value itself uses the resolved coordinate below.

For the radial-two low region, use the exact inverse construction from the vertical atlas:

$$
X=\frac{A}{1+v},\qquad
\frac{\mathscr R(X)}{Tu^{-2}}=v^2\mathcal E_2(v),
$$
$$
\mathcal E_2=1+O(|T|(1+|v|)),\qquad
|\partial_v\log\mathcal E_2|\le C|T|,
\quad \operatorname{Re}v\ge-1/4,
\quad |v|\le C|T|^{-1/2}.
\tag{21}
$$

Choosing the square root of \(\lambda/(Tu^{-2})\) with nonnegative real part gives an actual inverse with \(|1+v|\ge c(1+|v|)\). Hence \(|\mathscr D|\ge c\) throughout the low region away from the base; inversion covers the high region.

An edge weight of the residual rank-three Bethe Jacobian is \(\omega^{-1}\mathscr D\). Choosing the gauge, variable, and equation according to the inverse point just constructed gives a physical normal coefficient at least \(c/|\omega|\), or a coefficient at least \(c\) in scaled center coordinates. Only finitely many choices are required. This applies at ordinary ramification values too, since the chosen companion is regular.

## Fixed-degree algebraic chart

The preceding branch and normal bounds can be implemented in an atlas of fixed algebraic degree. Here is an explicit control of the marked Tate coordinates, useful for ruling out hidden small denominators in that implementation.

On the nodal Tate model \(Y^2+XY=X^3+a_4(P)X+a_6(P)\), use

$$
X(z)=\sum_{n\in\mathbb Z}\frac{P^nz}{(1-P^nz)^2}
-2\sum_{n\ge1}\frac{nP^n}{1-P^n},\qquad
Y(z)=\frac{zX'(z)-X(z)}2.
\tag{22}
$$

The Tate parametrization is recalled in [Cremona, *Computing in component groups of elliptic curves*, Section 2.1](https://johncremona.github.io/papers/component.pdf). The differential formula for \(Y\) fixes the normalization in (22). The convergent series give

$$
X(A)=A+P/A+O(A^2+(P/A)^2+P),
$$
$$
Y(A)=A^2-P/A+O(A^3+(P/A)^2+P).
\tag{23}
$$

Let \(\mu=dY/dX\) at the actual marked point. Translation to that point followed by subtraction of its tangent line gives

$$
a'_1=1+2\mu,\qquad
a'_2=3X(A)-\mu-\mu^2,\qquad
a'_3=2Y(A)+X(A).
$$
$$
s_T=a'_3/a'_2,\qquad
b=-\frac{(a'_2)^3}{(a'_3)^2},\qquad
c=1-\frac{a'_1a'_2}{a'_3}.
\tag{24}
$$

The resulting model is \(y^2+(1-c)xy-by=x^3-bx^2\). Expanding (22) and its derivatives at \(A=T^\nu u\) gives

| Class | \(a'_2\) | \(a'_3\) | \(s_T\) | \(b\) | \(c\) |
| --- | --- | --- | --- | --- | --- |
| \(\nu=1\) | \(Tu[1+O(T)]\) | \(Tu[1+O(T)]\) | \(1+O(T)\) | \(-Tu[1+O(T)]\) | \(-Tu[1+O(T)]\) |
| \(\nu=2\) | \(-Tu^{-2}[1+O(T)]\) | \(T^2u[1+O(T)]\) | \(-Tu^3[1+O(T)]\) | \(T^{-1}u^{-8}[1+O(T)]\) | \(T^{-1}u^{-3}[1+O(T)]\) |

For the cancellation in the radial-one entry for \(c\), the nodal terms give \(\mu=2A+A^2+O(A^3+P/A^2)\); substitution into (24) gives \(c=-A+O(T^2)\). Thus that entry is an actual leading term, rather than subtraction of two uncontrolled approximations.

The discriminant of the nodal Tate model is \(P\prod_{n\ge1}(1-P^n)^{24}\). The scaling in (24) therefore gives

$$
\Delta(b,c)=
\begin{cases}
T^5[1+O(T)],&\nu=1,\\
T^{-7}u^{-36}[1+O(T)],&\nu=2.
\end{cases}
\tag{25}
$$

Every needed coefficient and inverse is a fixed power of \(T\) times a bounded nonzero unit. In particular \(c-1\) and \(8c+1\) stay uniformly away from zero in the small-\(c\) chart, or have size comparable to \(|c|\) in the large-\(c\) chart. The two exceptional ramification parameters from [the general cyclic ramification test](finite-beta-cyclic-ramification.md) cannot approach this deep atlas.

The fiber cubic

$$
x^3-bx^2+\frac{\lambda}{(1+\lambda)^2}
\bigl((1-c)x-b\bigr)^2=0
\tag{26}
$$

has fixed degree. Its coefficient bounds, (25), and the branch separations (13), (16) give affine/projective root charts and square-root branch charts with derivatives and inverse nonzero Jacobians bounded by \(|T|^{-C_J}\). At a simple branch, use the square-root parameter before inverting a Jacobian. The zero/pole bases and the particle collision use their physical charts below. This construction uses bounded-degree equations with explicit lower discriminants, rather than qualitative nondegeneracy of a growing-degree system.

## Actual scaled base chart

Use each physical triple

$$
z_{0,r}=b_r,\qquad
z_{1,r}=a_{\rm phys}b_re^{w_r^{\rm phys}},\qquad
z_{2,r}=a_{\rm phys}^2b_re^{(w_r^{\rm phys})^2\xi_r^{\rm phys}}.
\tag{27}
$$

At a packet base the exact branch value is
\(\xi^{\rm phys}=g/\omega\), where \(g=c_0c_t\). Use the coordinates

$$
\log b_r=\omega\beta_r,\qquad
w_r^{\rm phys}=\omega\zeta_r,\qquad
\xi_r^{\rm phys}=\frac g\omega\nu_r.
\tag{28}
$$

The common translation is removed in the usual way. The dual outer displacement is \(\zeta_r^2g\nu_r\). At the packet base \(\zeta=0,\nu=1\), one extreme multiplier has exactly the limit \(\nu^{-1}\). Its \(\nu\)-derivative is \(-1\). After extracting the specified local zero and pole factors, theta products make the remaining functions analytic with uniform scaled derivatives on a fixed effective base chart. Thus the residual base normal coefficient stays bounded away from zero.

The nonzero Fourier block undergoes an actual coordinate change. The original blowup has determinant \((w^{\rm phys})^2\), and (28) contributes \(\omega g\) in each three-coordinate block. At the base,

$$
\boxed{
\det\widetilde L_{k,n}^{\rm scaled}
=\omega g\frac{c_{k,n}}{c_H}
=\omega^3c_t c_{k,n}
=c_t\mathscr C_{k,n},\qquad c_H=\omega^{-2}c_0.
}
\tag{29}
$$

This is an equality of the genuine resolved block determinants. The nonwall endpoint estimates imply

$$
c|w|^{-4}\le
|\det\widetilde L_{k,n}^{\rm scaled}|
\le C|w|.
\tag{30}
$$

The small factor \(T\) in the radial-two ordinary determinant cancels against \(c_t\). In the radial-one chart the small base factor is instead in \(g\), and (28) retains it in the coordinate change. These two cancellations must not be conflated.

On a nearby resolved curve point, the ratio of (29) to its base value is an analytic unit: \(\lambda=\mathscr R(Ae^\zeta)=c_0\zeta^2\) times a uniform unit, and the determinant is exactly \(c_{k,n}F(\lambda)\), with \(F=(\lambda+1)^2/\lambda\). Thus the same lower bound holds after shrinking the base chart by a fixed amount.

For the full physical neighborhood, one may further shrink its scaled radius by a power of \(k\). This keeps different triples away from one another's physical divisors. Their nonzero grid distances are at least \(c/k\); the self-triple factors have already been removed by (27). The entries of the scaled resolved block, their fixed-order derivatives, and their inverses are then bounded by powers of \(k\), using (30) and the fixed-size adjugate formula. No exponentially small inverse minor is needed at the base.

## Collision coefficient and complete quotient

At the identity, for either radial class,

$$
\mathscr D(1)=1+O(T),\qquad
\boxed{F_0(1)=\omega^{-1}[1+O(T)].}
\tag{31}
$$

The fiber over \(-1\) is unramified, and a fixed multiplier disk about it avoids every branch value. The complete pair-square quotient therefore uses the all-mode identity

$$
\boxed{\det\overline J_{k,n}=-2F_0(1)^2c_{k,n}.}
\tag{32}
$$

It is the physical quotient of all coincident pairs, not an elimination of an assumed even subblock. Equations (31), (32), and the individual coefficient bounds in the nonwall-spectrum theorem give inverse bounds of the form (5) for every nonzero quotient block. The zero-mode residual normal coefficient is nonzero by (17) and (31).

The source used here is the actual quotient source. In particular, the punctured off-curve block is \(M_n-LP_{\mathrm o}\), with \(L=0\) only after restriction to the curve, as in [the quotient normal-jet identity](finite-beta-packet-quotient-normal-jet.md). Its fixed-order derivatives are controlled by the same entry and inverse bounds. Thus the first normal correction is retained. The explicit comparison factor \(2^{k-1}\) between the two partial-elimination routes is also retained; it has logarithm \(O(k)\) and is not replaced by a slope-dependent unit.

After the vector squares and odd target factors are removed, the physical source and quotient targets are holomorphic. The collision regular units have fixed-order relative derivatives bounded by (5). In the residual pair coordinate \(d\),

$$
\lambda+1=-2F_0(1)d+O(d^2),\qquad
F(\lambda)/d^2=-4F_0(1)^2[1+O(d)],
\tag{33}
$$

so this local cancellation has only polynomial coordinate cost. Every labeled branch in the pair collision is part of the same quotient chart.

## Physical clearance and actual source jet

Away from the base and collision cores, take the finite-degree branch charts from (26). The divisor classes \(\pm A,\pm2A\) occupy distinct radial scales, and the branch separations are at least fixed powers of \(|T|\). After reducing the chart radii as in (4), every unremoved effective divisor has clearance at least \(|T|^Ck^{-C}\). Physical clearance is at least \(|\omega|\) times this amount, hence has the same form. The original nome \(p\) is fixed, so logarithmic derivatives of each physical theta or elliptic-gamma unit through every fixed order are bounded by (5).

At a base, extract the simple scalar pole and the actual blowup factors first. The other-triple units have polynomial clearance, as after (30). At a collision, extract the exact vector squares and divide the odd target separately. Finite-order analytic division and the quotient formula preserve (5). This is a bound on regular-unit derivative ratios, not on the absolute product of \(O(k^2)\) pair units.

On the ordinary curve the exact source and determinant restrictions are

$$
\mathcal W_{3k}=K_{k,s}F^k,\qquad
\Delta_{k,s}=C_{\perp,k,s}F^{k-1},\qquad
S^{\rm red}|_C=B_{k,s}F,\qquad
B_{k,s}=\frac{kK_{k,s}}{C_{\perp,k,s}}.
\tag{34}
$$

Outside the base charts, \(|F|\le |T|^{-C}k^C\). At a base the resolved source instead has the exact regular factor \((w^{\rm phys})^2F\); the residual scaling in (28) introduces only one factor \(g\) after the regular Fourier determinants have been eliminated. For example, on the curve its scalar size is bounded by \(|B_{k,s}|\,|\omega|^2|c_t|\) times a uniform unit. There is no uncancelled \(g^k\) estimate. At the collision use (33) and the exact quotient source, including its fixed comparison factors.

For an ordinary normal derivative one must use the off-curve expression:

$$
\partial\log S^{\rm red}
=\sum_{\rm physical\ pairs}\partial\log W
-\sum_{n=1}^{k-1}\operatorname{tr}(L_n^{-1}\partial L_n).
\tag{35}
$$

At a base or collision, use the corresponding resolved or quotient matrices and regularized source units. There are polynomially many summands, each satisfying (5). Fixed higher derivatives give only fixed-length products of these terms. Dividing by the residual normal coefficient established above and changing the two remaining coordinates preserves (5).

Thus every required fixed-order source/map jet is controlled on the complete actual atlas. With the explicit fixed Fourier, target-frame, gauge, and pair-quotient constants retained, the source coefficients through any fixed order obey the sufficient bound

$$
\boxed{
\|\text{actual reduced source jet through order }J\|_{\rm atlas}
\le |B_{k,s}|\exp\!\left[C_J\mathfrak h+C_Jk\log(k+1)\right].
}
\tag{36}
$$

The geometric and regular-unit part of this bound is (5); the separate \(O(k\log k)\) allowance covers only known finite-dimensional normalization and complete-orbit constants. In particular, (36) does not multiply \(k\) unrelated inverse-block norms or bound the source numerator by an absolute pair product.

## Period and transition scale

The two reduced quotient periods are \(\omega=w/k\) and \(\omega Z=w_2/k\), where \(w,w_2\) belong to the original lattice. Since \(|\operatorname{Re}Z|\le1/2\),

$$
|w|=O(\sqrt k),\qquad
|w_2|=O(|w|(1+\mathfrak h))=O(k).
\tag{37}
$$

Their integer coefficients in the original basis \((1,\tau)\) are therefore \(O(k)\). A shift by either quotient period cycles the packets and moves a corresponding integral number of original particles through the physical period. The source seam is the corresponding integer power of the effective Bethe character; its exponent is \(O(k)\), not an unspecified bounded character.

On the Bethe curve these characters equal one. Choose normal collar widths of the form (4), with an additional polynomial factor small enough that every seam exponent times the logarithmic target displacement remains bounded. The seam unit is then bounded, and each fixed-order derivative is of the form (5). This avoids exponentiating an \(e^{C\mathfrak h}\) upper bound to an order-\(k\) power. Period representatives on the reduced parallelogram have size polynomial in \(k\), and cutoff derivatives on the collars have the same bound (5).

The atlas therefore supplies the actual quantitative input for the two-equation full-class transfer: complete base and pair-collision source, source derivatives through order four, target derivatives through order five, inverse regular blocks, period characters, and controlled overlap collars. The global pairing and the scalar action comparison remain the responsibility of that transfer calculation.
