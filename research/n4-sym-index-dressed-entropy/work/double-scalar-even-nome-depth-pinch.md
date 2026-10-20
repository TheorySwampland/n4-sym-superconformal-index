# Antipodal pinch at even nome depth

Date: 2026-10-20. The first-layer deficit-two current cannot be continued to all pure-\(p\) depths while retaining its two-term \(h^{-2},h^{-1}\) principal-part description. At every even depth
\(t_0^2=p^{-2a}\), \(t_0=-p^{-a}\), the original-root contour acquires an antipodal Poisson pinch. For \(N=4,D=2\), the complete physical Young sum has a generically nonzero \(h^{-3}\) coefficient. The other shape classes have smaller actual pole order and cannot cancel it.

This is an obstruction to the unchanged first-layer current and its fixed-gap estimate. It is not a statement about divergence of the complete index after other deficit sectors or scalar extractions are combined.

The depth convention here is \(t_0^2=p^{-A}\), with row length two fixed. The complete first-layer normalization is [deficit-two principal part](double-scalar-deficit-two-nome-principal-part.md). The full-root first-layer estimate is [sparse root closure](double-scalar-nome-sparse-root-closure.md).

## Exact fold at depth \(A\)

Set

$$
t_A=-p^{-A/2},\qquad
h=1-p^At^2,\qquad
t=t_A\sqrt{1-h},\qquad
0<h<1.
\tag{1}
$$

Choose the indicated branch of the logarithm of \(p\). Let
\(\Gamma=\Gamma_e(\,\cdot\,;p,q)\) and
\(\varkappa=(p;p)_\infty(q;q)_\infty\).
For \(x=t_Az\), repeated gamma shifting gives the exact identity

$$
\boxed{
\Gamma(t_Az)\Gamma(t_A/z)
=
\Gamma(x)\Gamma(p^{-A}/x)
=
-\frac{x}
{\theta(x;p)\theta(x;q)
 \displaystyle\prod_{j=1}^{A}\theta(p^{-j}/x;q)}.
}
\tag{2}
$$

There are \(A+2\) theta factors, including the vector-pair factor used in this fold. The entire full physical pair remains

$$
\mathfrak K_{t,u}(z)=
\frac{\Gamma(tz)\Gamma(uz)\Gamma(t/z)\Gamma(u/z)}
     {\Gamma(z)\Gamma(tuz)\Gamma(1/z)\Gamma(tu/z)}.
\tag{3}
$$

No regular exponential source is multiplied onto (3): it is already included.

On a unit root ratio, the logarithmic radii of the \(q\)-theta factors in (2) are

$$
\frac{A\beta_p}{2},
\qquad
\left(j-\frac A2\right)\beta_p,\quad 1\le j\le A,
\qquad \beta_p=-\log|p|.
\tag{4}
$$

The \(p\)-theta radius is \(A\beta_p/2\). At even depth the \(p\)-theta factor is on a zero radius, and the \(j=A/2\) factor in (4) is on the unit zero radius. This is an exact physical pole collision, not merely a small bound for a denominator.

## The nonzero original-root contact

Put \(A=2a\), \(a\ge1\), so \(t_A=-p^{-a}\). Define

$$
r_a:=
\lim_{w\to p^{-a}}(1-p^aw)\Gamma(w)
=
\frac{1}
{\varkappa\displaystyle\prod_{j=1}^{a}\theta(p^{-j};q)}.
\tag{5}
$$

Take generic nomes for which the denominator is nonzero. Write

$$
\zeta=-z,\qquad \alpha_h=\sqrt{1-h}.
\tag{6}
$$

Near the antipodal ratio \(z=-1\), the full pair (3) has the exact local factorization

$$
\mathfrak K_{t,u}(z)
=
\frac{\mathcal H_a(z,h)}
     {(1-\alpha_h\zeta)(1-\alpha_h/\zeta)},
\tag{7}
$$

where the canceled function \(\mathcal H_a\) is holomorphic and

$$
\boxed{
\mathcal H_a(-1,0)=
r_a^2
\frac{\Gamma(-u)^2}
     {\Gamma(-1)^2\Gamma(p^{-a}u)^2}
\ne0
}
\tag{8}
$$

at generic \(u\). The original vector factor has no zero at an antipodal ratio.

For the normalized circle measure,

$$
\frac{1-\alpha_h^2}
     {(1-\alpha_h\zeta)(1-\alpha_h/\zeta)}
=P_{\alpha_h}(\zeta)
\longrightarrow\delta_1(\zeta).
\tag{9}
$$

Since \(1-\alpha_h^2=h\), equations (7)–(9) prove the actual current limit

$$
\boxed{
h\,\mathfrak K_{t,u}(z)
\longrightarrow
\mathcal H_a(-1,0)\,\delta_{-1}(z).
}
\tag{10}
$$

This contact is absent from the \(A=1\) radial patch. A bounded negative mass-normal theorem does not remove it: the physical pole gap at this wall is zero.

## Complete \(N=4,D=2\) coefficient

There are \(r=N-D=2\) original roots. A total deficit of two has exactly the existing shape types \(H,H\), \(H,V\), \(V,V\), and one of \(T=(3)\), \(L=(2,1)\), \(W=(1,1,1)\) together with a singleton. No additional shape type is introduced here.

Let

$$
T_A(y)=\frac{\Gamma(p^Ay)}{\Gamma(y)}
=\prod_{j=0}^{A-1}\theta(p^jy;q),
\qquad
V_A=
\prod_{j=1}^{2}
\frac{T_A(ut_A^j)}{T_A(t_A^j)}.
\tag{11}
$$

The full two-box activity, including its original Cartan normalization, obeys

$$
\mathfrak A_2(t,u)=\frac{V_A}{h}+O(1).
\tag{12}
$$

The generic nonzero coefficient (11) is the row formula of [successive nome layer](double-scalar-nome-layer-row.md), specialized to primitive row length two. The chosen negative branch is primitive even when \(A\) is even.

For two horizontal rows, the complete physical cross factor is

$$
\mathfrak R_{H,H}(z;t,u)
=\mathfrak K_{t,u}(z)^2
\mathfrak K_{t,u}(tz)\mathfrak K_{t,u}(z/t).
\tag{13}
$$

Canceling its gamma factors before taking the limit gives

$$
\boxed{
\mathfrak R_{H,H}(z;t,u)
=
\prod_{\varepsilon=\pm1}
\frac{
\Gamma(tz^\varepsilon)\Gamma(uz^\varepsilon)
\Gamma(t^2z^\varepsilon)\Gamma(uz^\varepsilon/t)}
{
\Gamma(z^\varepsilon)\Gamma(tuz^\varepsilon)
\Gamma(z^\varepsilon/t)\Gamma(t^2uz^\varepsilon)}.
}
\tag{14}
$$

At \(A=2a\), precisely the two factors
\(\Gamma(tz)\), \(\Gamma(t/z)\) in (14) produce the antipodal paired pinch. Thus

$$
h\,\mathfrak R_{H,H}
\longrightarrow C_a\,\delta_{-1},
\tag{15}
$$

with the complete physical coefficient

$$
\boxed{
C_a=
r_a^2
\left[
\frac{
\Gamma(-u)\Gamma(-p^{-2a})\Gamma(p^au)}
{
\Gamma(-1)\Gamma(p^{-a}u)
\Gamma(p^a)\Gamma(-p^{-2a}u)}
\right]^2
\ne0.
}
\tag{16}
$$

Every factor in (16) comes from the original four-slot density. In particular it is not the coefficient (8) with the row–row factors omitted.

The \(H,H\) term in the original \(r=2\) Weyl normalization is

$$
\frac12\,\mathfrak A_2(t,u)^2
\mathfrak R_{H,H}(v_1/v_2;t,u).
\tag{17}
$$

Its leading current therefore is

$$
\boxed{
\frac{V_{2a}^{\,2}C_a}{2h^3}
\,\delta_{-1}(v_1/v_2).
}
\tag{18}
$$

The coefficient is generically nonzero.

## Why the other shapes cannot cancel (18)

Choose \(\beta_q/\beta_p\) irrational and take \(u\) in a generic compact radial patch. At each fixed depth this separates every additional unforced gamma pole or zero radius of the finite deficit-two formula. This assumption excludes extra intersections; it does not exclude the forced antipodal contact just derived.

The actual normal orders on the full root circle then satisfy:

| Shape class | Internal activity order | Additional root-pair order | Total negative order |
|---|---:|---:|---:|
| \(H,H\) | \(2\) | \(1\) | \(3\) |
| \(T\) with singleton | \(1\) | \(1\) | \(2\) |
| \(H,V\) | \(1\) | \(0\) | at most \(1\) |
| \(V,V\) | \(0\) | \(1\) | at most \(1\) |
| \(L\) or \(W\) with singleton | \(0\) | no third-order contribution | below \(3\) |

These root orders follow from the literal canceled spectator and pair products, rather than from their internal hook orders alone.

For the three-box horizontal row,

$$
\mathfrak S_3(z;t,u)=
\frac{\Gamma(t^3z)\Gamma(uz)\Gamma(t/z)\Gamma(ut^{-2}/z)}
     {\Gamma(z)\Gamma(ut^3z)\Gamma(t^{-2}/z)\Gamma(tu/z)}.
\tag{19}
$$

At \(z=-1\), the only forced paired poles in (19) are
\(\Gamma(t^3z)\) and \(\Gamma(t/z)\). Their denominator is

$$
(1-\alpha_h^3\zeta)(1-\alpha_h/\zeta).
\tag{20}
$$

Its circle integral is \(1/(1-\alpha_h^4)=1/(2h)+O(1)\), and its distributional mass has the same \(O(h^{-1})\) order. Multiplying by the simple internal activity gives at most \(h^{-2}\).

For \(H,V\), use the exact canceled cross factor

$$
\mathfrak R_{H,V}(z;t,u)=
\frac{\Gamma(uz)\Gamma(t/z)\Gamma(t^2z/u)\Gamma(u^2/(tz))}
     {\Gamma(ut^2z)\Gamma(1/(tz))\Gamma(z/u)\Gamma(tu^2/z)}.
\tag{21}
$$

Only \(\Gamma(t/z)\) has the forced unit-circle antipodal pole. It is one-sided, so its Cauchy current has no \(h^{-1}\) mass. The internal activity is simple.

For \(V,V\), the formula obtained from (14) by interchanging \(t,u\) contains \(\Gamma(tz)\Gamma(t/z)\), hence one paired antipodal factor, but its internal activity is regular. For \(L\), the product
\(\mathfrak K(z)\mathfrak K(tz)\mathfrak K(uz)\) cancels the two antipodal denominators between the vector and chiral factors. Its remaining diagonal one-sided pole has at worst the familiar fixed-rank logarithmic absolute bound. The vertical triple has only one forced antipodal orientation in its spectator and no internal pure-\(t\) nome pole.

The same radial separation rules out another unlisted root-pair pinch contributing order three. The original \(z=1\) horizontal-row contact remains the bounded \(Q_{1-h}\) normal factor; it supplies no competing \(h^{-1}\) root mass at that location.

Consequently the complete \(N=4,D=2\) current satisfies

$$
\boxed{
\lim_{h\downarrow0}
h^3\,G_{4,2}^{\mathrm{full}}(h)
=\frac12 V_{2a}^{\,2}C_a
}
\tag{22}
$$

in the original normalized \(U\)-root period convention. Equation (22) is a statement about the sum of all deficit-two shape classes, not an isolated summand.

## Trace and source

The contact relation is \(v_2=-v_1\). Both are still original roots. In additive coordinates \(\xi_2=\xi_1+1/2\) modulo one, their inherited Fourier factor is

$$
\exp\!\left[2\pi i\lambda(2\xi_1+1/2)\right].
\tag{23}
$$

No attached box receives a new mark, and the factor \(1/2\) in (18) remains the original \(1/2!\).

For the full torus, the normalized antipodal delta has integral one. On the normalized determinant-one root fiber, the two solutions of
\(\xi_1+\xi_2=0\), \(\xi_1-\xi_2=1/2\) give the same total after the determinant-two coarea factor. Thus projection does not cancel (22). If the convention includes the original \(U\)-to-\(SU\) scalar divisor, multiply (22) by that divisor exactly once; it is finite and nonzero at generic parameters here.

The full gamma products in (14), (16), and (19) retain the physical exponential source and every slot. The central and diffuse filters have been paired on this same completed current before taking the normal limit. No arbitrary probe source is used to obtain the nonzero coefficient.

The logarithmic scalar measure is still \(dt/t=-dh/[2(1-h)]\). A third-order current requires its further normal coefficients for a scalar residue. Applying only the first-layer expression
\(-\tfrac12(A_{-1}+A_{-2})\) at this depth would therefore omit required data.

## Explicit dependence of the gap and clearing degree

The fold (2) also identifies the parameter that any odd-depth extension must retain. For odd \(A\), define

$$
\eta_A=
\min\left\{
\frac12,\quad
\min_{0\le j\le A}
\operatorname{dist}\!\left[
\left(j-\frac A2\right)\frac{\beta_p}{\beta_q},
\mathbb Z
\right]
\right\}.
\tag{24}
$$

When \(\eta_A>0\), the folded physical pair has a radial pole-free tube of width at most a constant times
\(\beta\eta_A\). Each of the \(A+1\) \(q\)-theta factors can be cleared with one moment-alphabet factor for its nearby lattice. The \(p\)-theta contributes a fixed additional number in a fixed scaled saddle box. Thus one far root requires at most \(C(A+1)\) clearing directions, and \(h_{\mathrm{far}}\) far roots require

$$
d_{\mathrm{clear}}\le C(A+1)h_{\mathrm{far}}.
\tag{25}
$$

The constant does not include a new rank dependence. The coefficients of the clearing polynomials do depend on depth.

For comparable \(\beta_p,\beta_q\asymp\beta\), a conservative explicit upper allowance for a single folded pair, after subtracting its exact baseline polynomial and clearing the fixed box, is

$$
B_A\le C\left[
\frac{A+1}{\beta}
+(A+1)^2+\beta(A+1)^3
+(A+1)\log\frac C{\eta_A}
\right].
\tag{26}
$$

This follows by theta quasi-periodicity, reducing each logarithmic radius in (4) to one fundamental radial annulus, and the elementary theta bounds there. The sum of squared radii is \(O(\beta^2(A+1)^3)\). The exact baseline polynomial has degree three in \(A\sigma\), and is bounded by the first three terms in (26). The pole-clearing coefficient norms fit the same allowance. No cancellation of these conservative depth terms is claimed.

At even depth the corresponding gap is exactly zero and (26) does not apply; the replacement is the nonzero current (10). At odd depth with irrational \(\beta_p/\beta_q\), the sequence of half-integer multiples is dense modulo one, so the running minimum \(\eta_A\) tends to zero along the odd depths. Irrationality by itself gives no uniform lower bound for (24).

Moreover, the existing sparse moment proof requires the boundary-row fraction
\((A+1)h_{\mathrm{far}}/N\) to remain small. A fixed sparse fraction \(\kappa\) therefore requires \((A+1)\kappa\ll1\). This is a further explicit depth dependence, separate from the exact even-depth pinch.

Equations (22), (24), and (25) prevent an unchanged first-layer argument from yielding an infinite-depth sum. A continued proof must include the new antipodal root-contact sectors and their higher principal parts before estimating or summing them. The nonzero coefficient (22) does not decide whether a larger completion cancels them.
