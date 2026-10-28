# Global normal quotient of the cyclic Bethe component

Date: 2026-10-28. Status: exact full-source cancellation of the complete nonzero Fourier normal product; the original component incidence and four-charge coefficient pressure remain unresolved. The entry and current report were reread in full for this batch. New deductions await independent review.

The complete gamma numerator and every nonzero cyclic normal block have the same dependence on the reduced Bethe fiber. Their quotient is an explicit nonzero scalar of size $\exp[O(N\log N)]$ times $(\xi+1)^2/\xi$. This identity holds on the entire normalized fiber, including its degenerate numerator ends. No Fourier edge label is omitted.

The residual cyclic denominator sum has an actual rational period formula with all ramification poles retained. Every specified winding period of subquadratic winding complexity has zero added-one $N^2$ rate, including the exponentially close ramification pair in the elliptic neck. Its identification with the component selected by the original gauge contour still requires the assigned chain differences and physical caps. A single local twisted residue is not used as a lower bound.

## Physical parameter and component

Set $N=3m$ and retain

\[
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
\delta_m=\frac{\beta}{9m^2},
\]
\[
a=e^{-4\pi i/5-\delta_m/2},\qquad
t=a^2,\qquad v=p/a,\qquad tv^2=p^2.
\tag{1}
\]

The full original kernel is

\[
W(z)=
\frac{\Gamma_e(tz;p,p)\Gamma_e(t/z;p,p)
\Gamma_e(vz;p,p)^2\Gamma_e(v/z;p,p)^2}
{\Gamma_e(z;p,p)\Gamma_e(1/z;p,p)},
\tag{2}
\]
\[
R(z)=-z
\frac{\theta_p(tz)\theta_p(vz)^2}
{\theta_p(t/z)\theta_p(v/z)^2},
\qquad W(pz)=R(z)W(z).
\tag{3}
\]

Let

\[
P=p^m,\qquad A=a^m,\qquad T=t^m=A^2,\qquad V=v^m=P/A.
\tag{4}
\]

The effective kernel $W_{\rm eff}$ and multiplier $R_{\rm eff}$ use $(P,T,V,V)$. A generic fiber has three elliptic points

\[
R_{\rm eff}(X)=R_{\rm eff}(Y)=R_{\rm eff}(Z)=\xi,
\qquad XYZ=1.
\tag{5}
\]

Representatives with the displayed exact product can be chosen locally. The reduced gauge configuration is $(1,XY,X)$; taking every $m$th root in each of these three orbits gives the exact regulated rank-$3m$ continuous Bethe family from [the previous construction](residue-noncancellation.md).

## Exact complete gamma norm

The following argument first allows three distinct effective electric fugacities $\mathbf T=(T_1,T_2,T_3)$ with $T_1T_2T_3=P^2$. The repeated-flavor result follows by meromorphic continuation.

Define the complete fiber product

\[
\Xi(\xi)=W_{\rm eff}(X)W_{\rm eff}(Y)W_{\rm eff}(Z),
\qquad XYZ=1.
\tag{6}
\]

It is independent of all representative choices. Replacing the three representatives by $P^{k_1}X,P^{k_2}Y,P^{k_3}Z$ while preserving their product requires $k_1+k_2+k_3=0$. The exact quasi-periodicity multiplies (6) by $\xi^{k_1+k_2+k_3}=1$. Permuting the three points also leaves (6) unchanged. Thus it descends to a single-valued meromorphic function of $\xi$, including across ordinary branch values of the degree-three elliptic map.

Its full divisor can be computed without truncating a gamma product:

* Near $\xi=\infty$, choose the inverse images close to $T_1,T_2,T_3$. Each physical gamma pole has the same local order as the corresponding multiplier pole. Their product is asymptotic to a nonzero constant times $\xi^3$. These representatives have product $P^2$; imposing product one contributes $\xi^{-2}$. Thus the complete norm has a simple pole at infinity.
* Near $\xi=0$, choose the inverse images close to $T_1^{-1},T_2^{-1},T_3^{-1}$. The raw product has order $\xi^{-3}$ and their product is $P^{-2}$. The representative correction contributes $\xi^2$, leaving a simple pole at zero.
* The vector divisor is the elliptic identity, where $R_{\rm eff}(1)=-1$ and $W_{\rm eff}$ has a double zero. Its symmetric norm therefore has a double zero at $\xi=-1$. If that fiber is ramified, the product over its inverse branches retains the same total zero order.
* Every other physical gamma zero or pole is a period translate of an electric or vector divisor already listed. No other point of the parameter sphere can be a zero or pole of the norm.

Hence

\[
\boxed{
\Xi(\xi)=C_W(P,\mathbf T)\,\mathfrak n(\xi),
\qquad
\mathfrak n(\xi)=\frac{(\xi+1)^2}{\xi}.
}
\tag{7}
\]

The constant is nonzero in the regular physical domain. The fiber at $\xi=1$ consists of the three nonidentity two-torsion points. The theta quasi-periods give $R_{\rm eff}(-1)=R_{\rm eff}(\sqrt P)=R_{\rm eff}(-\sqrt P)=1$. Using their product $P$ to choose representatives of product one, which costs no factor at $\xi=1$, determines the phase-fixed constant:

\[
\boxed{
C_W=\frac14
W_{\rm eff}(-1)W_{\rm eff}(\sqrt P)W_{\rm eff}(-\sqrt P).
}
\tag{8}
\]

The square-root sign does not affect this product. Equations (7)–(8) control the complete norm at the degenerate ends, rather than only on a compact portion of the smooth component.

## Uniform size of the scalar constant

Write $\mathcal J=\mathcal I_1(p,t,v,v)$ and
$\mathcal J_m=\mathcal I_1(P,T,V,V)$ for the full abelian factors. These remain factors of the original SU normalization; no extra U(1) theory is introduced.

At the parameters (1),

\[
\mathcal J_m
=\frac{1+O(e^{-c m})}{1-T}.
\tag{9}
\]

The exact regular source proves (9): all effective transverse fugacities decay exponentially in $m$, while the scalar factor is retained exactly. If $5\nmid m$, $1-T$ stays separated from zero; if $5\mid m$, $1-T\asymp m^{-1}$. The original $\mathcal J$ stays bounded above and away from zero near its fixed nontrivial scalar root.

The constant (8) has a uniform nonzero limit on every residue class of $m$. Put $q=\sqrt P$. Gamma and theta shift identities give, for either sign of $q$,

\[
W_{\rm eff}(q)
=
T^{-1}
\frac{\theta_P(q)}{\theta_P(Tq)}
\frac{\Gamma_e(Tq;P,P)^2\Gamma_e(q/A;P,P)^4
\theta_P(q/A)^2}
{\Gamma_e(q;P,P)^2}.
\tag{10}
\]

Every displayed nonconstant argument is $O(|P|^{1/2})$, uniformly for $A$ near its possible fifth-root limits. Therefore

\[
W_{\rm eff}(\pm\sqrt P)
=T^{-1}[1+O(|P|^{1/2})].
\]

The exact two-root multiplication identity gives

\[
W_{\rm eff}(-1)
=
4\left[
\frac{\mathcal I_1(P^2,T^2,V^2,V^2)}
{\mathcal I_1(P,T,V,V)}
\right]^2
=
\frac4{(1+T)^2}[1+O(|P|)].
\]

Consequently

\[
\boxed{
C_W=\frac{1+O(|P|^{1/2})}{T^2(1+T)^2},
\qquad
0<c\le |C_W|\le C<\infty
}
\tag{11}
\]

for all sufficiently large $m$. None of the possible fifth-root limits of $T$ is $-1$, including the case $T\to1$.

## Complete normal determinant

Let $L_r$, $1\le r<m$, be the actual three-by-three Fourier blocks of the original logarithmic Bethe Jacobian. The [complete spectrum theorem](cyclic-bethe-spectrum.md) proves the exact meromorphic identity

\[
\boxed{
\det L_r(\xi)=m^3 d_{m,r}\,\mathfrak n(\xi),
\qquad
c\,m^{-16}\le |d_{m,r}|\le C\,m^3.
}
\tag{12}
\]

Every Fourier label is included. The proof retains the fixed edge parameter $p^r$ in the theta quotient; its lower bound does not discard labels of order one or logarithmic labels.

The exact dependence on $\xi$ is obtained globally. At either electric fiber, the weighted pole phases have product one around the three-orbit graph. Its leading pole matrix is therefore diagonally conjugate to the reduced rank-one Laplacian, so its determinant has at most a simple pole. At the vector collision the rows and columns coincide; inversion forces a double zero. Symmetric descent to the fiber sphere then gives (12), with no additional normal zeros hidden near $\xi=-1$. The remaining constants are bounded by the exact rational determinant and a uniform theta remainder.

Thus the entire nonzero-mode product is

\[
\Delta_{\perp,m}(\xi)
:=\prod_{r=1}^{m-1}\det L_r(\xi)
=
m^{3(m-1)}
\left(\prod_{r=1}^{m-1}d_{m,r}\right)
\mathfrak n(\xi)^{m-1},
\]
\[
\left|\log\left|\prod_{r=1}^{m-1}d_{m,r}\right|\right|
=O(m\log m).
\tag{13}
\]

The exact symbolic verification artifact linked in the spectrum note verifies its finite rational identities; it is not a numerical entropy calculation.

## Full numerator divided by the entire nonzero-mode product

Let $\mathcal W_{3m}$ denote the full pair product on the lifted configuration. Its exact intra-orbit factor is

\[
H_m=m^m\left(\frac{\mathcal J_m}{\mathcal J}\right)^m.
\]

Root-of-unity multiplication and (7) give

\[
\mathcal W_{3m}
=H_m^3\,C_W^m\,\mathfrak n(\xi)^m.
\tag{14}
\]

Include the complete original SU Cartan factor and Weyl normalization. In the displayed Fourier normalization, the scalar normal quotient is therefore

\[
\boxed{
\frac{\mathcal J^{3m-1}\mathcal W_{3m}}
{(3m)!\,\Delta_{\perp,m}}
=
\mathcal A_m\,\mathfrak n(\xi),
}
\tag{15}
\]
\[
\boxed{
\mathcal A_m
=
\frac{m^3}{(3m)!\,\mathcal J}
\frac{(\mathcal J_m^3 C_W)^m}
{\prod_{r=1}^{m-1}d_{m,r}},
\qquad
|\log|\mathcal A_m||=O(m\log m).
}
\tag{16}
\]

This is a signed meromorphic identity before absolute values are taken. Every phase of the original gamma factors and of the complete determinant product is retained.

The quotient has only simple norm poles at $\xi=0,\infty$ and a double zero at $\xi=-1$. The apparent order-$m$ singularities in the numerator and normal product cancel exactly, including at those degenerate fibers. This is not a comparison that covers only a compact smooth part of the component.

Equation (15) is the leading scalar normal quotient. A full original component current also contains the remaining zero-mode residue operation, its coordinate and conormal conversion, and the assigned cycles and caps. Those are not silently identified with the scalar quotient.

## Specified reduced cyclic period

The three effective quotient multipliers obey $A_0A_1A_2=1$. Put $F_i=1-A_i$. The exact denominator identity

\[
\frac1{F_1F_2}+\frac1{F_2F_0}+\frac1{F_0F_1}
=
\frac1{F_0}+\frac1{F_1}+\frac1{F_2}-1
\tag{17}
\]

removes the excess double pole of the cyclic sum. Let
$K(z)=z\partial_z\log R_{\rm eff}(z)$ and let $v_X=K(X)^{-1}$, with analogous definitions for $Y,Z$. Differentiating $XYZ=1$ gives $v_X+v_Y+v_Z=0$.

With the scalar quotient (15) and the stated reduced logarithmic measure, the resulting explicit cyclic one-form is

\[
\boxed{
\omega_m
=
-\frac{\mathcal A_m}{2}
\mathfrak n(\xi)
(v_X^2+v_Y^2+v_Z^2)
\frac{d\log\xi}{2\pi i}.
}
\tag{18}
\]

This is a genuine rational one-form on the fiber-parameter sphere. It is the displayed reduced cyclic normal-density current, not a declaration that the original three assigned component chains coincide.

The [current calculation](cyclic-bethe-current.md) gives an explicit Weierstrass form for (18), with a degree-six ramification polynomial. Thus every specified closed period is a finite sum of the complete Laurent residues weighted by its actual winding numbers. Reciprocal critical values have opposite residues; equal reciprocal windings give exact cancellation. All ramification poles remain in this period formula, including those outside the three norm fibers $\{0,\infty,-1\}$.

## Complete period pressure

The current calculation also controls every ramification pole at the actual parameters (4), without restricting the period to a fixed compact region.

At $P=0$, the two ordinary critical points of the exact balanced rational limit, in addition to its doubled zero and pole, solve

\[
A Z^2+(A+1)^2Z+A=0.
\tag{19}
\]

Its discriminant $(A^2+1)(A^2+4A+1)$ stays separated from zero near every possible fifth-root limit. The complete theta products preserve these two critical points and their polynomial inverse-derivative bounds. When $A\to1$, their critical values approach one only at the polynomial scale $|A-1|^3\asymp m^{-3}$.

The remaining two critical points are in the elliptic neck. The full theta expansion, rather than a discarded-mode model, gives

\[
R_{\rm eff}(\sqrt P\,s)
=1+c(A)\sqrt P\,(s-s^{-1})+O(P),
\qquad
c(A)=-\frac{(A-1)^3(A+1)}{A^2}.
\tag{20}
\]

Here $|c(A)|\ge c m^{-3}$. The two critical points are near $s=\pm i$, and their critical values are separated by at least $c m^{-3}|P|^{1/2}$. Their inverse second derivatives can therefore cost $m^K e^{\beta m/2}$; that exponential-in-$m$ cost is explicitly retained.

Together with the fixed doubled-zero and doubled-pole fibers, these are all six ramification points. They are distinct and simple at every sufficiently large regulated rank. The exact rational residue formula then proves

\[
\boxed{
\sum_b
\left|
\operatorname{Res}_b\left(\frac{\omega_{\rm eff}}{C_W}\right)
\right|
\le C m^K e^{\beta m/2}.
}
\tag{21}
\]

The sum includes both neck poles and both ordinary critical poles as well as zero and infinity. Thus complete coalescing boundary groups are controlled, not excluded.

For a specified closed winding current $\gamma_m$, put
$W_m=1+\sum_b|n_{m,b}|$, where $n_{m,b}$ are its actual integer windings around these poles. Equations (16), (18), and (21) give the whole signed-period bound

\[
\boxed{
\left|\int_{\gamma_m}\omega_m\right|
\le |\mathcal A_m|\,C W_m m^K e^{\beta m/2}.
}
\tag{22}
\]

In particular, if $\log W_m=o(m^2)$, then

\[
\boxed{
\lim_{m\to\infty}
\frac1{(3m)^2}
\log\left(1+
\left|\int_{\gamma_m}\omega_m\right|\right)=0.
}
\tag{23}
\]

For $W_m\le e^{O(m\log m)}$, the unnormalized bound in (22) is $e^{O(m\log m)}$. Possible exact cancellation of the period is included by the added one. This is a bound for the entire displayed physical reduced cyclic period with its prescribed winding chain. It is not a bound on an isolated residue or solely on the numerator.

## Original current and remaining boundary data

The unsymmetrized physical normal form is not generally a bare meromorphic form on the elliptic quotient. Gauge-period transport changes it by an explicit nonzero simple-pole residue. The current note constructs a representative-invariant completion using logarithmic heights, a swept two-chain, and the corresponding puncture caps. At the actual doubled-flavor base point, one such cap has exactly the nonzero residue $p_*/(2c)$ fixed in the preceding batch.

Averaging the three exact Bethe contour identities retains their three transported component chains. The average splits into the rational cyclic period and a second term pairing differences of those chains with differences of the unsymmetrized normal forms. The root-of-unity lift does not determine that second term. Nor does the nonzero-mode determinant control the integer incidence assigned by the original gauge torus.

The [incidence calculation](cyclic-bethe-incidence.md) records the available exact complexity bounds: the raw cubical coefficient norm is at most $\prod_i(2|\kappa_i|+|1-\kappa_i|)=e^{O(N)}$ on fixed bounded twist sets, and the generic ordinary Bethe fiber has at most $3^{N-1}N^{N-2}$ points. Neither bound has been transferred to the component winding in (22). The actual physical rank-three cleared base point remains a common zero for every twist, so ordinary fiber counting does not include its exceptional and cap current. A quantitative relative-chain transport is still needed.

For this reason, (15)–(23) do not yet prove a pressure bound for the full original regulated component. They prove a zero-rate upper bound for every complete specified cyclic period of subquadratic winding complexity, with all ramification boundaries controlled. The original assigned winding numbers, zero-mode conversion, incidence-difference pairing, and physical caps have not been bounded by that statement. The remaining obstruction is this explicitly specified original current, rather than a hidden Fourier edge or an omitted degenerating pole.

The original four-charge extraction remains separate: these Bethe formulas are on $p=q$ and do not resolve the independent spin difference by themselves. No finite-density coefficient lower bound or new entropy equality region follows.

## Source

The [entry](../ENTRY.md), current [report](../output/report.md), and previous [cyclic-family note](residue-noncancellation.md) were read for this batch. Equations (7)–(11) are derived here from the complete gamma products and their physical quasi-periods. The all-mode determinant theorem is [cyclic-bethe-spectrum.md](cyclic-bethe-spectrum.md), with its exact symbolic artifact. The actual period, complete ramification estimate, cap cocycle, and incidence-difference identity are [cyclic-bethe-current.md](cyclic-bethe-current.md). The remaining original-chain issue is [cyclic-bethe-incidence.md](cyclic-bethe-incidence.md). All inherited identities retain the original SU factor and full physical balance. No old-source edit, independent review, report modification, or commit is included.
