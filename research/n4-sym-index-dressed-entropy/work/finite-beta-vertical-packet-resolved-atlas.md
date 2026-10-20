# Quantitative resolved atlas for the vertical packet curve

Date: 2026-10-20. The actual vertical family \(N=3m\) admits a finite atlas, including its small- and large-multiplier regions and its resolved bases, in which the ordinary reduced source and its genuine first normal jet are bounded by

$$
|B_m|\exp[O(m\log m)].
\tag{1}
$$

The constants implicit here are independent of the point of the curve. The ordinary reduced jet also has a holomorphic continuation across the coincident-packet fiber \(\lambda=-1\), with the same bound. This continuation is a statement about the already reduced two-equation jet; identifying it, and any additional correction, with the full collision class is a separate proper-group question.

The inputs are the exact [determinant factorization](finite-beta-packet-determinant-factorization.md), the actual [resolved-base extension](finite-beta-packet-base-extension.md), and the [vertical determinant constant](finite-beta-vertical-packet-uniform-jet.md). Their geometric or spectral proofs are not repeated. The new input is quantitative control of the degenerating effective elliptic map, its nonzero normal coefficients, and the actual source derivative. The deductions below await independent review.

## Parameter and dual map

Use

$$
N=3m,\quad
\delta=\frac{\beta}{9m^2},\quad
\beta=\frac{\pi}{\sqrt{15}},\quad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\quad
k=\frac m\tau,
$$
$$
\log Q=-\frac{2\pi i}{\tau},\qquad
T=Q^{m/5},\qquad
u=e^{-\delta m/(2\tau)},\qquad
P=T^5,\qquad A=T^2u.
\tag{2}
$$

All powers use the displayed logarithm. In particular,

$$
|T|=\exp\!\left(-\frac{\pi\sqrt{15}}2m\right),\qquad
u=1+O(m^{-1}).
\tag{3}
$$

The dual coordinate is \(X=x^k\) on a local logarithmic lift. The original effective torus with period \(q=p^{1/m}\) becomes \(\mathbb C^*/P^{\mathbb Z}\), and the flavor point \(a\) becomes \(A\). Uniqueness from the divisor and the normalization at the identity gives the exact dual multiplier

$$
\mathscr R(X)
=-X\frac{\theta(A^2X;P)}{\theta(A^2/X;P)}
\left[\frac{\theta(A/X;P)}{\theta(AX;P)}\right]^2.
\tag{4}
$$

It satisfies

$$
\mathscr R(1)=-1,\qquad
(\mathscr R)=2[A]+[A^{-2}]-2[A^{-1}]-[A^2],
\qquad
\mathscr R(X^{-1})=\mathscr R(X)^{-1}.
\tag{5}
$$

The logarithmic derivatives in original and dual coordinates obey

$$
D_H(x)=k\,\mathscr D(X),\qquad
\mathscr D=X\partial_X\log\mathscr R.
\tag{6}
$$

The complete-curve restrictions, with the physical normalization retained, are

$$
\Delta_m=C_mF(\lambda)^{m-1},\qquad
\mathcal W_N=K_mF(\lambda)^m,\qquad
S_m|_C=B_mF(\lambda),
$$
$$
F(\lambda)=\frac{(\lambda+1)^2}{\lambda},
\qquad B_m=\frac{mK_m}{C_m},\qquad
\frac{\log|B_m|}{9m^2}\longrightarrow-\frac38\beta.
\tag{7}
$$

Equation (7) will fix the size of the source on the curve. Bounding the original gamma product term by term in absolute value would lose its cancellations and is not used below.

## Actual base coefficient

Put

$$
\kappa(P)=\prod_{n\ge1}(1-P^n)^2
=-\left.\frac{d}{dz}\theta(e^z;P)\right|_{z=0}.
\tag{8}
$$

The two local coefficients of the dual multiplier are exactly

$$
\mathscr R(Ae^\zeta)
=c_0\zeta^2[1+O(\zeta)],\qquad
c_0=
-\frac{A\,\theta(A^3;P)\kappa(P)^2}
{\theta(A;P)\theta(A^2;P)^2},
$$
$$
\mathscr R(A^2e^\zeta)
=\frac{c_\infty}{\zeta}[1+O(\zeta)],\qquad
c_\infty=
-\frac{\theta(A^4;P)\theta(A;P)^2}
{\kappa(P)\theta(A^3;P)^2}.
\tag{9}
$$

Theta quasiperiodicity reduces the only negative powers:

$$
\theta(A^3;P)
=-T^{-1}u^{-3}\theta(Tu^3;P),\qquad
\theta(A^4;P)
=-T^{-3}u^{-4}\theta(T^3u^4;P).
\tag{10}
$$

Every remaining theta factor is \(1+O(T)\), uniformly for \(u\) near one. Hence

$$
\boxed{
c_0=Tu^{-2}[1+O(T)],\qquad
c_\infty=T^{-1}u^2[1+O(T)],\qquad
c_0c_\infty=1+O(T).
}
\tag{11}
$$

In the physical logarithmic coordinate \(x=ae^w\), these become

$$
\boxed{
c_H=k^2Tu^{-2}[1+O(T)],\qquad
c_{tH}=k^{-1}T^{-1}u^2[1+O(T)],\qquad
\xi(0)=c_Hc_{tH}=k[1+O(T)].
}
\tag{12}
$$

Here \(c_H=[w^2]R_H(ae^w)\), \(c_{tH}\) is the pole coefficient at \(a^2\), and the actual resolved branch is \(u_{\mathrm{out}}=w^2\xi(w)\).

The useful resolved coordinates are

$$
\zeta=kw,\qquad \nu=\xi/k.
\tag{13}
$$

They give dual outer displacement \(k u_{\mathrm{out}}=\zeta^2\nu\). In a fixed small polydisk about \((\zeta,\nu)=(0,1)\), one extreme multiplier has the form

$$
A_{\mathrm{ext}}
=\frac{c_0c_\infty}{\nu}(1-\zeta\nu)^2
E_{\mathrm{base}}(\zeta,\nu;T,u),
\qquad E_{\mathrm{base}}(0,\nu;T,u)=1,
\tag{14}
$$

with an analytic unit whose derivatives of each fixed order are uniformly bounded after reducing the theta factors as in (10). Thus, on a sufficiently small fixed base chart,

$$
|\partial_\nu A_{\mathrm{ext}}|\ge c>0.
\tag{15}
$$

This is a nonzero actual normal coefficient; no inverse power of \(T\) is needed for its inverse.

## Resolved transverse block

Write \(L_s\) for the full nonzero Fourier block, including the \(m\)-particle sums. The established constant asymptotic is

$$
c_{m,s}
=k^3Tu^{-2}\,
\mathfrak a_s\mathfrak a_{m-s}
\,[1+O(|Q|^{m/10})],
\qquad
\det L_s=c_{m,s}F(\lambda),
\tag{16}
$$

uniformly in \(1\le s<m\). The factors \(\mathfrak a_s\) and their inverses are uniformly bounded. They are given explicitly in the uniform-jet note.

The actual simultaneous blowup multiplies each block determinant by \(w^2\). At the base,

$$
\boxed{
\det\widetilde L_s
=\frac{c_{m,s}}{c_H}
=k\,\mathfrak a_s\mathfrak a_{m-s}
\,[1+O(|Q|^{m/10})].
}
\tag{17}
$$

Thus the exponential smallness of the ordinary determinant cancels against the actual base coefficient.

This comparison holds on a whole fixed small base chart, not just at its center. Indeed,

$$
\lambda=\mathscr R(Ae^\zeta)
=Tu^{-2}(1-e^{-\zeta})^2[1+O(T)]
\tag{18}
$$

uniformly there, including the regularized value at \(\zeta=0\). Consequently

$$
w^2F(\lambda)
=k^{-2}T^{-1}u^2
\left(\frac{\zeta}{1-e^{-\zeta}}\right)^2[1+O(T)].
\tag{19}
$$

The final factor is bounded above and away from zero on a fixed sufficiently small disk. Equations (16) and (19) give upper and lower bounds of order \(|k|\) for every resolved block determinant.

The entries and any required fixed number of derivatives of these resolved blocks are bounded by a power of \(m\). To see this directly in the physical model, different triples are separated by a nonzero grid step \(q^\ell\). Their distance from a common physical divisor is at least \(c\min(\ell,m-\ell)/m\). All other flavor classes remain a fixed positive distance apart. The singular self-triple factors have already been removed by the actual coordinates \(u_r=w_r^2\xi_r\). Logarithmic derivatives of the remaining theta units are therefore bounded by sums of powers of \(m/\min(\ell,m-\ell)\), and hence by powers of \(m\), with a possible \(\log m\) at first order.

The adjugate formula and (17) then bound the resolved inverses and their required finite derivatives by powers of \(m\). If desired, scaling each triple-center logarithm by \(k\), in addition to (13), makes the resolved block determinant itself bounded above and away from zero. Such coordinate factors have total logarithm \(O(m\log m)\).

## Explicit neck and branch separation

The remaining finite critical points occur in the low and high necks. At the low neck, put \(X=T^{3/2}Y\). The exact theta product gives

$$
\frac{\mathscr R(T^{3/2}Y)}{Tu^{-2}}
=1-\sqrt T\left(u^2Y+\frac{2u}{Y}\right)+O(T),
\tag{20}
$$

uniformly with derivatives on fixed compact subsets of \(\mathbb C^*_Y\). Its two critical points and values are

$$
Y_\pm=\pm\sqrt{2/u}+O(\sqrt T),
$$
$$
\boxed{
\lambda_\pm
=Tu^{-2}
\left[1\mp2\sqrt2\,u^{3/2}\sqrt T+O(T)\right].
}
\tag{21}
$$

Both critical points are simple. At either value, the third inverse point is

$$
X_3=T^2\left(\frac u2+O(\sqrt T)\right),\qquad
\mathscr D(X_3)=-4+O(\sqrt T).
\tag{22}
$$

It supplies a nonzero normal coefficient even at the ramified fiber. Inversion supplies the two high critical points and the reciprocal high critical values.

Together with the double zero at \(A\) and double pole at \(A^{-1}\), these give six simple ramification points. A degree-three map from an elliptic curve has total ramification six, so there are no further ramification points. In particular, no totally ramified fiber occurs at these actual large ranks.

The smallest spherical separation of distinct branch values is bounded below by \(c|T|^{3/2}\). The pair separation in (21) has precisely this order; the distance to zero has order \(|T|\), and the high pair follows by inversion. Thus every branch coordinate and its inverse Jacobian can be chosen with at most a fixed power of \(|T|^{-1}\) and \(m\). This explicit discrimination prevents an unexamined smaller denominator from entering the atlas.

## A nonzero normal throughout each extreme region

A direct inverse branch also controls the entire low region, including the neck. Set

$$
X=\frac{A}{1+v}.
\tag{23}
$$

One theta shift gives the exact identity

$$
\frac{\mathscr R(X)}{Tu^{-2}}=v^2E(v;T,u),
$$
$$
E=
\frac{\theta(Tu^3/(1+v);P)}
{\theta(T^2u(1+v);P)}
\left[
\frac{\theta(1+v;P)}
{-v\,\theta(T^4u^2/(1+v);P)}
\right]^2.
\tag{24}
$$

The removable value at \(v=0\) is understood. For

$$
\operatorname{Re}v\ge-\frac14,\qquad
|v|\le C|T|^{-1/2},
\tag{25}
$$

the product expansion gives

$$
E=1+O\!\left(|T|(1+|v|)\right),\qquad
|\partial_v\log E|\le C|T|,
\tag{26}
$$

with analogous bounds for every needed fixed derivative.

Choose a fixed sufficiently small \(\lambda_*>0\). For \(0<|\lambda|\le\lambda_*\), choose the square root

$$
v_0=\sqrt{\lambda/(Tu^{-2})},\qquad \operatorname{Re}v_0\ge0.
\tag{27}
$$

Rouché's theorem applied to (24) gives an actual inverse point with

$$
v=v_0+O\!\left(|T|\,|v_0|(1+|v_0|)\right).
\tag{28}
$$

Choosing \(\lambda_*\) small makes the absolute displacement in (28) smaller than \(1/4\), even at the largest allowed \(v_0\). Thus \(|1+v|\ge c(1+|v|)\). At this inverse point,

$$
\mathscr D
=-(1+v)\left(\frac2v+\partial_v\log E\right),
\qquad
\boxed{|\mathscr D|\ge c>0.}
\tag{29}
$$

The limit \(v=0\) is handled by the resolved base coordinate (13), rather than by an ordinary logarithmic derivative. Inversion gives the same conclusion throughout \(|\lambda|\ge\lambda_*^{-1}\). The middle region is the fixed compact annulus covered by the earlier uniform-jet calculation.

For the two-equation Bethe system, an off-diagonal logarithmic derivative is an individual edge weight \(D_H=k\mathscr D\). Choosing the equation, variable, and gauge according to the inverse point in (29) therefore gives a normal derivative of modulus at least \(c m\). At a base it is replaced by (15). This explicitly excludes simultaneous loss of all residual normal coefficients, including the potentially delicate neck fibers.

## Finite quantitative atlas

Use the six ordered inverse branches over cuts joining the six branch values. Near a simple branch value use its square-root coordinate; near zero and infinity use the actual resolved base chart. The two choices in (27), the inverse high chart, and the finitely many choices of ordered labels and gauge give a number of algebraic chart types bounded independently of \(m\).

Their coordinate ranges and cut lengths may grow with \(m\). Equations (21), (28), and (29) bound all needed coordinate derivatives and inverse normal coefficients by

$$
|T|^{-C}m^C=\exp[O(m)]\,m^C.
\tag{30}
$$

One can equivalently obtain bounded affine chart types from the fixed-degree Weierstrass fiber model \(y=h(\mu x+b)\). The six simple ramification values in (21), including zero and infinity, give the required nonzero discrimination for that model. No generic smoothness assumption or uncontrolled high-degree minor is needed.

After removing fixed small resolved-base neighborhoods, the remaining multipliers satisfy

$$
c|T|\le|\lambda|\le C|T|^{-1}.
\tag{31}
$$

The four divisor classes of \(\mathscr R\) have representatives

$$
T u^{-2},\quad T^2u,\quad T^3u^{-1},\quad T^4u^2.
\tag{32}
$$

Their mutual separations, and the theta units relating local coordinates to these divisors, involve only fixed powers of \(T\) and units near \(u=1\). Outside the removed base charts, (31) therefore keeps each inverse point at least \(|T|^C m^{-C}\) from any remaining chiral divisor. The same conclusion holds for the vector divisor away from a fixed neighborhood of \(\lambda=-1\), since an identity inverse point belongs precisely to that fiber.

Passing back to physical lifts introduces the factor \(1/k\) in logarithmic distances. Thus the original pair kernels, their logarithmic derivatives, and every fixed number of required derivatives are bounded by (30), once their explicitly resolved self factors have been removed.

## Genuine source jet on the atlas

The source size is read from (7), with its coordinate Jacobian. Away from a base, (31) gives \(|F(\lambda)|\le C|T|^{-1}\). At a base, the actual coordinate change replaces \(F\) by \(w^2F\), whose size is given by (19). Hence the reduced source coefficient, in every atlas chart, is at most

$$
|B_m|\,|T|^{-C}m^C.
\tag{33}
$$

The actual first normal derivative is estimated before restricting the off-curve source. In an ordinary chart,

$$
\partial\log S_m
=\sum_{\text{physical pairs}}\partial\log W
-\sum_{s=1}^{m-1}
\operatorname{tr}(L_s^{-1}\partial L_s).
\tag{34}
$$

The first sum has \(O(m^2)\) terms. Their derivatives are bounded by (30), so this sum has the same exponential scale. In a resolved base chart, replace the singular pair factors by the regularized factors of the actual holomorphic form. Their logarithmic derivatives are polynomially bounded as explained after (19).

For the second sum, every block has fixed size three. Outside the bases and the collision neighborhood, its determinant is bounded below using (16), \(F(\lambda)\), and the positive distance from \(-1\). Its entries and their derivatives satisfy (30). The adjugate formula therefore gives

$$
\|L_s^{-1}\|+\|L_s^{-1}\partial L_s\|
\le |T|^{-C}m^C,
\tag{35}
$$

uniformly in \(s\). At a base, use the actual resolved blocks and (17); their inverse bounds are polynomial.

The source and determinant sums in (34) do not multiply their \(m\)-dependent bounds: the number of summands only adds a polynomial factor. Dividing by the chosen normal coefficient, bounded below in (15) or (29), gives the same bound for the true normal logarithmic derivative. Changing from the ambient two-form to the normal chart adds the derivative of its normal Jacobian, also controlled by (30).

Consequently, if

$$
\Omega_m^{\mathrm{red}}
=(\omega_{m,0}+h_{\mathrm n}\omega_{m,1}+\cdots)
\,dh_{\mathrm n}\wedge dt_{\mathrm n},
\tag{36}
$$

then, throughout the resolved atlas outside the collision neighborhood,

$$
\boxed{
|\omega_{m,0}|+|\omega_{m,1}|
\le |B_m|\exp[Cm\log m].
}
\tag{37}
$$

The estimate retains the actual derivative in (34). Differentiating only the restriction \(B_mF\) would omit its determinant term.

## Continued ordinary jet at the collision

This paragraph concerns the ordinary reduced jet continued as a meromorphic object. It does not replace the full collision group by the ordinary elimination chart.

Take a fixed small disk about \(\lambda=-1\). For large \(m\) it contains no ramification value of the effective map. The residual rank-three normal coefficient is nonzero there, as in the fixed-annulus calculation. Every \(L_s\), and its normal derivative, is holomorphic in this disk. Since \(\det L_s=c_{m,s}F\),

$$
L_s^{-1}=\frac{\operatorname{adj}(L_s)}{c_{m,s}F}
\tag{38}
$$

has a pole of order at most two in \(\lambda+1\). The sum in (34) does not increase this pole order. The physical source logarithmic derivative has at most a simple pole, coming from the vector zeros of the coincident pairs.

Meanwhile \(S_m|_C=B_mF\) has a double zero. Thus the ordinary first normal source coefficient obtained from (34)–(36), including the normal-coordinate Jacobian, has no pole at \(-1\). It extends holomorphically there. The boundary of the fixed disk already satisfies (37); the maximum principle gives the same estimate for the continued coefficient inside.

The same calculation gives a useful bound for a collision correction involving inverse blocks. For any specified matrix entry,

$$
F(\lambda)\sum_{s=1}^{m-1}(L_s^{-1})_{ij}
=\sum_{s=1}^{m-1}
\frac{(\operatorname{adj}L_s)_{ij}}{c_{m,s}}
\tag{39}
$$

is holomorphic on this collision disk and has norm \(\exp[O(m\log m)]\). Formula (39) is a quantitative input for an independently derived correction formula, not a statement about which correction the full proper class requires.

## Fixed higher jet

The estimates above hold for each fixed derivative order, not only for the first normal derivative. In particular, they supply the regularized source through order four and the regularized target through order five required by the quotient-jet construction.

On an ordinary or resolved-base chart, choose a smaller complex neighborhood whose radius is at least \(|T|^C m^{-C}\). Such a radius follows from the divisor separation, the explicit normal coefficients, and the block inverse bounds already proved. Cauchy estimates of any fixed order \(J\) lose at most \(|T|^{-C_J}m^{C_J}\). Differentiating a product or an inverse a fixed number of times has the same bound: the source is handled through its logarithmic derivatives, and the transverse determinant through the sum of traces of fixed-size block inverses. Thus every fixed-order jet of the genuine reduced source on these regular charts is bounded by

$$
|B_m|\exp[C_Jm\log m].
\tag{39a}
$$

At the collision, the relevant higher-order input is the regular quotient primitive, not the higher ordinary punctured jet. Remove the explicit even vector factors \(d_i^2\) from the physical source and divide the corresponding odd target by \(d_i\), as prescribed by the quotient construction. The resulting pair-source factors and divided target are analytic. All other particle separations are nonzero grid separations, at least \(c/m\) from their possible vector collision; the chiral divisors stay a fixed distance away on this collision chart. Their fixed-order logarithmic derivatives, and the divided target's fixed-order derivatives, are therefore bounded by powers of \(m\). Analytic division by \(d_i\) costs one additional Cauchy derivative, of fixed order.

More explicitly, if \(U\) denotes the nonzero source unit after these specified vector factors are removed, the quantities \(\partial^\alpha U/U\) have norm at most \(\exp[C_Jm\log m]\) for \(|\alpha|\le J\); the same bound holds for the derivatives of the divided target. These are relative source-unit bounds. They do not assign a separate absolute bound to \(U\) or to a large product of quotient Jacobians. The regular quotient source must be bounded as their quotient, using its actual zeroth-order normalization and the independently established quotient inverse.

Taking \(J=4\) for the regularized source and \(J=5\) for the regularized target gives the stated input. There is no derivative order growing with \(m\). The number of components in a fixed-order derivative tensor contributes only a power of \(m\), and thus does not change the exponent in (39a).

## Period transition and consequence

The vertical family has the single effective character \(A_b^*\). A center shift through the effective \(q\)-period cycles its packet and moves one original particle through the physical \(p\)-period. The first normal derivative of the corresponding transition unit is therefore a sum of the same controlled logarithmic Bethe derivatives. Finite chart changes, center relabelings, and physical lift adjustments contribute at most polynomially many such terms.

Dual period lengths have size \(O(m)\). Period coordinates can be chosen in a fundamental parallelogram, and their derivatives in the atlas are bounded by (30). Thus the lower source-descent coefficients and fixed smooth period representatives introduce no quadratic growth. This statement controls their norms; the global identification and pairing of the descended class remain the responsibility of the compact trace construction.

Combining (7) and (37) proves the quantitative whole-atlas input

$$
\boxed{
\limsup_{m\to\infty}\frac1{N^2}
\log\|\text{ordinary reduced zeroth and first normal jet}\|_{\mathrm{atlas}}
\le-\frac38\beta.
}
\tag{40}
$$

The norm includes the resolved zero and infinity bases, both degenerating necks, the middle annulus, and the holomorphically continued ordinary jet at \(-1\). Atlas changes and the finite cut geometry have logarithmic cost \(O(m\log m)\).

The remaining condition for turning (40) into a whole-component trace bound is precise: the complete collision class must be identified with the controlled continued jet plus its specified correction, and that class must be paired with the global source descent. Neither a new base-norm hypothesis nor an unquantified simultaneous vanishing of the rank-three normal coefficients remains in this atlas estimate.
