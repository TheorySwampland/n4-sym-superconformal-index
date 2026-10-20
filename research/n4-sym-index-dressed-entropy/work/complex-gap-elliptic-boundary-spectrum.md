# Elliptic spectrum for the soft-gap boundary condition

Date: 2026-10-20. One of the two global matching conditions for the soft connection is an explicit Sturm–Liouville eigenvalue problem. An algebraic coordinate puts its parameter dependence into one square root on the fixed interval \([0,1]\). It also gives an elliptic Dirac factorization and a strict complex-sector restriction on every eigenvalue. Combined with the [central-circle energy identity](complex-gap-central-coercivity.md), this sector excludes the required second monodromy condition throughout the marked first-strip domain.

The starting connection is [complex-gap-soft-fuchsian.md](complex-gap-soft-fuchsian.md). The marked global matching conditions are [complex-gap-soft-matching.md](complex-gap-soft-matching.md). In this note \(q=e^{-\pi a}\) is the endpoint-cover parameter, not a Ward activity, and \(\Lambda=g^2\) is the spectral parameter. The new derivation awaits independent review.

## Algebraic interval

Write the connection as

$$
\psi_1'=gF_1(u)\psi_2,\qquad
\psi_2'=gF_2(u)\psi_1,
$$
$$
F_1(u)=\frac{1+q}{(u-1)(u+q)},\qquad
F_2(u)=\frac{1+q}{(u-q)(u+1)}.
\tag{1}
$$

Initially take \(0<q<1\) and \(q<u<1\). The canonical solution analytic at \(u=q\) has value in the line \(\mathbb C e_2\); the one analytic at \(u=1\) has value in \(\mathbb C e_1\). Their linear dependence is the right-pair determinant condition in the matching note.

Define

$$
k=\frac{1-q}{1+q},\qquad m=k^2,\qquad
x=\frac12\left[1+\frac{u^2-q}{(1-q)u}\right],
\qquad
D(x;m)=\sqrt{1-4m x(1-x)}.
\tag{2}
$$

The interval \(q<u<1\) maps increasingly to \(0<x<1\). Its inverse is

$$
\boxed{
u(x)=\frac{(1-q)(2x-1)+(1+q)D(x;m)}2.}
\tag{3}
$$

For complex \(m\notin[1,\infty)\), use the square root with positive real part; it equals one at both endpoints. Formula (3) then defines the continuation of the right path, with \(u(0)=q\), \(u(1)=1\). In particular, it is a definite marking for \(|q|<1\) away from the negative real segment. It does not identify the markings obtained by translating the original straight gap through additional matter collisions.

The identities

$$
u^2+q=(1+q)uD,\qquad
\frac{du}{dx}=\frac{2(1-q)u}{(1+q)D},
$$
$$
(u-1)(u+q)=-2(1-q)u(1-x),\qquad
(u-q)(u+1)=2(1-q)ux
$$

transform (1) exactly into

$$
\boxed{
\frac{d\psi_1}{dx}=-\frac{g}{(1-x)D}\psi_2,\qquad
\frac{d\psi_2}{dx}=\frac{g}{xD}\psi_1.}
\tag{4}
$$

For \(g\ne0\), set \(y=\psi_1\) and eliminate \(\psi_2\):

$$
\boxed{
-\frac{d}{dx}\left[(1-x)D(x;m)y'(x)\right]
=\Lambda\,\frac{y(x)}{xD(x;m)},\qquad \Lambda=g^2.}
\tag{5}
$$

The analytic endpoint conditions are

$$
y(x)=O(x)\quad(x\to0),\qquad
y(x)=O(1),\quad
(1-x)D(x;m)y'(x)\to0\quad(x\to1).
\tag{6}
$$

At \(x=1\), (6) chooses the solution without a logarithm. At \(x=0\), the condition \(y(0)=0\) selects the analytic \(e_2\) line of the first-order system. Conversely, a nonzero solution of (5)–(6) reconstructs the analytic pair through

$$
\psi_2=-\frac{(1-x)D\,y'}{g}.
\tag{7}
$$

Thus (5)–(6) is exactly the right-pair matching condition, rather than a different scalar boundary problem. The value \(g=0\) does not give a nonzero solution with both endpoint conditions and is excluded by the nontrivial cusp monodromies.

## Real spectral problem

For real \(m<1\), put

$$
p_m(x)=(1-x)D(x;m),\qquad
w_m(x)=\frac1{xD(x;m)}.
\tag{8}
$$

Both coefficients are positive on the open interval. Use the quadratic form

$$
\mathfrak q_m[y]=\int_0^1p_m|y'|^2\,dx
$$

in \(L^2((0,1),w_m\,dx)\), with its finite-energy domain. The integrability condition at zero excludes the constant Frobenius branch. At one, the logarithmic branch has infinite form energy. The natural operator condition is exactly (6).

At \(m=0\), a complete orthogonal system is

$$
y_n(x)=x\,{}_2F_1(1-n,1+n;2;x)
=\frac{x}{n}P_{n-1}^{(1,0)}(1-2x),
\qquad n=1,2,\ldots,
\tag{9}
$$

with

$$
\Lambda_n(0)=n^2,\qquad
\int_0^1\frac{y_n(x)^2}{x}\,dx=\frac1{2n^3}.
\tag{10}
$$

The finite hypergeometric polynomial in (9) verifies (5) directly, and Jacobi polynomial orthogonality proves completeness. For every fixed real \(m<1\), \(D\) is bounded above and below by positive constants. Comparison with (10) therefore gives compact resolvent and a positive discrete spectrum

$$
0<\Lambda_1(m)<\Lambda_2(m)<\cdots,\qquad
\Lambda_n(m)\to\infty.
\tag{11}
$$

Simplicity follows from the constant Sturm Wronskian and the one-dimensional analytic endpoint line. In particular, the boundary form vanishes and

$$
\Lambda=\frac{\int_0^1p_m|y'|^2\,dx}
{\int_0^1w_m|y|^2\,dx}>0.
\tag{12}
$$

The min–max principle and the elementary bounds on \(D\) give

$$
\boxed{
\begin{array}{ll}
(1-m)n^2<\Lambda_n(m)<n^2,&0<m<1,\\[3pt]
n^2<\Lambda_n(m)<(1-m)n^2,&m<0.
\end{array}}
\tag{13}
$$

The bounds are strict: equality in either coefficient comparison would require a nonzero eigenfunction or its derivative to be supported on the endpoints or on the single midpoint.

Each simple real branch is locally analytic. Differentiating its Rayleigh identity gives

$$
\Lambda_n'(m)=
\frac{
-2\int_0^1\frac{x(1-x)^2}{D}|y_n'|^2\,dx
-2\Lambda_n(m)\int_0^1\frac{1-x}{D^3}|y_n|^2\,dx}
{\int_0^1w_m|y_n|^2\,dx}<0.
\tag{14}
$$

Here the eigenfunction in (14) is evaluated at \(m\), with arbitrary nonzero normalization. Thus the right-pair eigenvalues decrease strictly with the elliptic parameter. For the two computed real-\(q\) roots in the matching note, these inequalities provide an independent analytic localization, not the missing central matching condition.

## Complex sector

The same identity (12), with its complex coefficients and \(|y|^2,|y'|^2\), holds for any nonzero solution of (5)–(6) when \(m\notin[1,\infty)\). It follows by multiplying by \(\overline y\), integrating by parts on the real \(x\)-interval, and taking the endpoint limits. No Hermitian spectral theorem is being applied at complex \(m\).

Suppose \(\operatorname{Im}m>0\), and use principal arguments. Then

$$
\frac12\arg(1-m)<\arg D(x;m)<0
\qquad(0<x<1,\ x\ne\tfrac12),
$$

with equality at the midpoint allowed at the lower endpoint of this argument range. Both form integrals lie strictly inside their corresponding open cones. Consequently

$$
\boxed{
\arg(1-m)<\arg\Lambda<0,\qquad
\operatorname{Im}\Lambda<0,\qquad
\operatorname{Im}\frac{\Lambda}{1-m}>0.}
\tag{15}
$$

For \(\operatorname{Im}m<0\), conjugation reverses all the inequalities. Strictness follows because a nonzero analytic eigenfunction and its derivative cannot concentrate at a single point.

Since

$$
1-m=\frac{4q}{(1+q)^2},
\qquad
\operatorname{Re}\frac{1-q}{1+q}
=\frac{1-|q|^2}{|1+q|^2}>0
\quad(|q|<1),
$$

the sign of \(\operatorname{Im}m\) is opposite to that of \(\operatorname{Im}q\). Every nonreal right-pair match in the unit \(q\)-disk therefore obeys

$$
\boxed{
\operatorname{sgn}\operatorname{Im}\Lambda
=\operatorname{sgn}\operatorname{Im}q,\qquad
\operatorname{sgn}\operatorname{Im}
\left[\frac{(1+q)^2}{4q}\Lambda\right]
=-\operatorname{sgn}\operatorname{Im}q.}
\tag{16}
$$

These restrictions apply to every eigenvalue satisfying the indicated endpoint marking, without assuming that its analytic branch extends globally from a particular real eigenvalue. The [central-circle coercivity argument](complex-gap-central-coercivity.md) uses precisely this sector to exclude every unit-modulus central Floquet multiplier. In particular, it contradicts the required central trace one. The [operator-form derivation](complex-gap-soft-floquet-sector.md) obtains the trace-one contradiction directly from the two signs in (16).

## Elliptic Dirac form

For \(0<q<1\), define an increasing real coordinate

$$
t(u)=\int_q^u
\frac{1+q}{\sqrt{(1-v^2)(v^2-q^2)}}\,dv.
\tag{17}
$$

Then

$$
0<t<2K(k),\qquad
\frac{u^2-q}{(1-q)u}=-\operatorname{cn}(t,k),
\qquad
x=\frac{1-\operatorname{cn}(t,k)}2.
\tag{18}
$$

These identities follow by differentiating the algebraic coordinate and using its value at \(u=q\); they also fix the branch and endpoint of the elliptic integral. The Jacobi derivative conventions are those of [DLMF §22.13](https://dlmf.nist.gov/22.13). In particular,

$$
\frac{dx}{dt}
=\sqrt{x(1-x)}\,D(x;m).
$$

Set

$$
r(t)=\sqrt{\frac{x}{1-x}}
=\frac{\operatorname{sn}(t,k)}{1+\operatorname{cn}(t,k)},
\qquad
\phi_1=\frac{\psi_1}{\sqrt r},\qquad
\phi_2=\sqrt r\,\psi_2,
$$
$$
\mathfrak a(t)=\frac12\frac{r'}r
=\frac{\operatorname{dn}(t,k)}{2\operatorname{sn}(t,k)}.
\tag{19}
$$

Equation (4) becomes the exact Dirac system

$$
\boxed{
\phi_1'=-\mathfrak a\phi_1-g\phi_2,\qquad
\phi_2'=g\phi_1+\mathfrak a\phi_2.}
\tag{20}
$$

Its two scalar partners are

$$
\left[-\partial_t^2+V_\pm(t)\right]\phi_{1,2}
=\Lambda\phi_{1,2},
$$
$$
\boxed{
V_\pm(t)=
\frac{1\pm2\operatorname{cn}(t,k)}
{4\operatorname{sn}^2(t,k)}
-\frac{k^2}{4}.}
\tag{21}
$$

The upper sign belongs to \(\phi_1\). Indeed,
\(\mathfrak a'=-\operatorname{cn}/(2\operatorname{sn}^2)\), so
\(V_+=\mathfrak a^2-\mathfrak a'\) and
\(V_-=\mathfrak a^2+\mathfrak a'\).

The original analytic boundary lines become

$$
\begin{array}{lll}
t\to0:&\phi_1=O(t^{3/2}),&
\phi_2=O(t^{1/2}),\\
t\to2K:&\phi_1=O((2K-t)^{1/2}),&
\phi_2=O((2K-t)^{3/2}),
\end{array}
\tag{22}
$$

with no logarithm in either critical exponent-\(1/2\) branch. These conditions retain the original cusp regularity. They must not be replaced by arbitrary periodic or square-integrable conditions at the critical inverse-square endpoint.

The factorization

$$
-\partial_t^2+V_+
=(-\partial_t+\mathfrak a)(\partial_t+\mathfrak a)
\tag{23}
$$

is compatible with (22); its boundary terms vanish. Its zero-energy formal solution \(r^{-1/2}\) fails the left endpoint condition. This gives another direct explanation of the strict positivity in (12).

Equations (17)–(23) provide a fixed, explicit spectral interpretation of the right matching equation. Together with the companion central-circle result, they obstruct the second monodromy match in the marked first strip. They do not identify the full varying-gap Fredholm family with a Lamé or Painlevé family, extend the exclusion through additional matter-pole collisions, or construct a contributing finite-temperature saddle.
