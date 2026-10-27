# Full gravitational pressure and a stronger interior test

Date: 2026-10-27. Batch 57, baseline `35a9ac0`. The original gravitational Legendre pressure at chemical scale one is now enclosed globally, rather than bounded using one trial core:

\[
\boxed{0.30682646<\mathcal P_{\mathrm{grav}}(1)<0.306827.}
\tag{1}
\]

The analytic reduction applies to all original regular cores, including unequal electric charges and possible negative individual charges. A separate simple rational core with strictly positive dressing gives an explicit fixed interior index charge whose entropy-minus-cost exceeds \(3/10\). If the original coefficient-window assertion holds at that charge, the actual exceptional-phase index norm must have at least that positive quadratic rate. No estimate for that signed index norm is supplied by this gravitational calculation.

The [entry](../ENTRY.md) and authoritative problem were read in full. This is new optimization of the fixed comparison in the problem, not a change to its gravitational domain or a rerun of an old index certificate. New derivations await separate independent review.

## Complete scalar reduction

Keep the original four-charge chemical weights

\[
\beta(c)=(c,c,c,c/17),\qquad
u=1/17,\quad v=50/17,\quad \chi=2\sqrt{uv}.
\tag{2}
\]

The [global electric symmetrization theorem](gravitational-electric-symmetrization-57.md) proves that every positive core pressure is increased or preserved by averaging the three electric angles. It accounts for the change in the core scale exactly. For the surviving equal-electric configurations, put

\[
\begin{gathered}
x=\cos t\in(1/2,1),\qquad D=4x^2-1,\\
d(x)=-2x(4x^2-3),\qquad
B_c(x)=\frac{2\pi}{c}\sqrt{1-x^2}\,D-6x.
\end{gathered}
\tag{3}
\]

Every spin split is represented by \(r>0\), and the exact entropy-minus-cost is

\[
\Phi_c(x,r)=\frac{c}{2D^3}
(r+r^{-1}+d)(B_c-ur-v/r).
\tag{4}
\]

At each \(x\) with \(B_c(x)>\chi\), its positive spin maximum is attained at the unique root \(r_c(x)>\sqrt{50}\) of

\[
2ur^4-(B_c-ud)r^3+(B_c-vd)r-2v=0.
\tag{5}
\]

The derivative of \((z+d)[B_c-(u+v)z/2+(v-u)\sqrt{z^2-4}/2]\), with \(z=r+r^{-1}\), is strictly decreasing after \(r=\sqrt{50}\). This proves both the root selection and the signs needed for interval bisection. Thus, defining

\[
G_c(x)=
\begin{cases}
\Phi_c(x,r_c(x)),&B_c(x)>\chi,\\
0,&B_c(x)\le\chi,
\end{cases}
\]

the full original comparison is

\[
\boxed{\mathcal P_{\mathrm{grav}}(c)=\max_{1/2<x<1}G_c(x).}
\tag{6}
\]

For \(c\ge c_*\), this value is zero by the preceding threshold theorem. For \(0<c<c_*\), its positive set is one compact interval in \((1/2,1)\). All positive dressing costs have already been accounted for: the supremum over the original interior domain equals the core supremum, since arbitrarily small strictly positive dressing approaches every regular core value from within that domain. Neither (4) nor (6) is an equal-flavor ansatz for the index.

## Outward global enclosure at scale one

The new [certificate script](gravitational-canonical-pressure-certificate-57.py) and [saved output](gravitational-canonical-pressure-certificate-57.json) use 192-bit Arb arithmetic. They certify the endpoint and derivative signs

\[
B_1(3/4)<\chi,\quad B_1(9/10)<\chi,
\qquad B_1'(3/4)>0,\quad B_1'(9/10)<0.
\tag{7}
\]

Together with the proved unimodality of \(B_c\), these signs put its entire positive-pressure set inside \([3/4,9/10]\). The computation therefore need not truncate an infinite charge domain or assume that a sampled stationary point is globally dominant.

On each electric interval \(I\), the script first discards it if \(B_1(I)<\chi\). Otherwise it encloses every maximizing positive spin root over that whole interval. The initial lower endpoint seven is below \(\sqrt{50}\), and the script checks a strictly positive quartic value at 128. Two outward bisections then find a common lower and upper root bound. For a trial radius above \(\sqrt{50}\), a negative quartic value places all roots above it, while a positive value places them below it. When an interval value straddles zero, the uncertain side is retained. This also covers intervals meeting the boundary \(B_1=\chi\), by applying the root statement only to their positive subset.

The complete envelope derivative in the positive region is

\[
\boxed{
G_1'(x)=\frac{-6D H+A B_1'-24xAH/D}{2D^3},
\quad A=r+r^{-1}+d,\quad H=B_1-ur-v/r,
}
\tag{8}
\]

evaluated at the selected spin root. No derivative of that root is needed. The function \(G_1\), extended by zero, is continuous and locally Lipschitz across the two positivity endpoints. Its derivative is zero outside the positive set and is given by (8) inside. Hence, with midpoint \(x_I\), interval radius \(\rho_I\), and the complete root enclosure \(R_I\),

\[
\sup_{x\in I}G_1(x)
\le G_1(x_I)+\rho_I
\sup_{x\in I,\,r\in R_I}|\partial_x\Phi_1(x,r)|.
\tag{9}
\]

The midpoint value is also enclosed with outward arithmetic and 128 root-bisection steps, or set to zero after a strict negative positivity test. Equation (9) is an interval bound on the complete optimized function. It is not an interpolation between sampled pressures.

An adaptive adjoining cover of 59 electric intervals certifies that every value in (9) is strictly below \(306827/10^6\), or that the interval has no positive pressure. The saved endpoints cover \([3/4,9/10]\) without gaps or overlaps; the script checks this exact rational contiguity. The complete run takes about one third of a second on one CPU.

For the lower bound, the script uses a different exact rational core. For any common electric charge \(q>0\) and spin \(j_2\), the original sheet determines

\[
\boxed{
j_1=\frac{32q^3+6q^2-(6q+1)j_2}{6q+1+2j_2},
\qquad
A=\frac{2q^3+6q^2j_2-j_2^2}{6q+1+2j_2}.
}
\tag{10}
\]

Taking \(q=383021/250000\) and \(j_2=456489/10^6\), the script checks every core charge is positive, the exact sheet identity holds, and its pressure is strictly above \(0.30682646\). An arbitrarily small positive dressing preserves any strict lower bound below that core value. This proves the lower side of (1) for the supremum on the original interior domain.

No uniqueness claim for the electric maximizing point is required. A floating-point discovery near \(x=0.81256517\), \(r=9.46642577\) suggested the lower witness, but the global upper and rational lower certificates do not depend on that solver's status or claimed optimum.

## A simple fixed interior charge

For a compact explicit coefficient test, use instead

\[
b_{57}=\left(\frac32,\frac32,\frac32,
\frac{1170}{109},\frac9{20}\right),
\qquad r_{57}=\left(\frac1{1000},\ldots,\frac1{1000}\right).
\tag{11}
\]

Every physical charge is positive, and exact arithmetic gives

\[
A(b_{57})=\frac{5049}{4360}>0,\qquad
P(b_{57})=\frac{25245}{4360}
=\left(\frac92+\frac12\right)A(b_{57}).
\tag{12}
\]

Thus this is a regular core on the unchanged physical sheet. The quotient of its strictly dressed charge is

\[
\boxed{
\alpha_{57}=\pi(b_{57}+r_{57})
=\left(\frac{244}{125},\frac{244}{125},\frac{244}{125},
\frac{22419}{2180}\right)\in\mathscr D.
}
\tag{13}
\]

The interior statement follows because a small open ball around \(r_{57}\) stays in the positive orthant and the surjective quotient map sends it to an open four-dimensional neighborhood. Its cost and gravitational margin are

\[
\begin{aligned}
\beta(1)\cdot\alpha_{57}&=\frac{5986059}{926500},\\
\widehat s_{\mathrm{dress}}(\alpha_{57})
-\beta(1)\cdot\alpha_{57}
&\ge\eta_{57}:=
2\pi\sqrt{\frac{5049}{4360}}-\frac{5986059}{926500}\\
&=0.30050378261938600284710211984649\ldots>\frac3{10}.
\end{aligned}
\tag{14}
\]

The new certificate verifies the exact core, dressing, quotient, cost, and strict gap. This simple witness gives a larger necessary index growth rate than the batch-56 witness, which remains valid.

## Consequence for the original coefficient problem

On the original four-phase torus at \(c=1\), keep \(q=x_1x_2x_3/p\), all source modes, and the physical \(SU(N)\) normalization. Let \(\mathcal E_1=\{\operatorname{Re}f_1>1\}\). The [window-to-norm implication](four-phase-gravitational-pressure-56.md) and the [complete stable-complement bound](one-nome-phase-torus-stable-bath-56.md) apply without alteration. If the original coefficient-window equality holds at the single point (13), they imply

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\left(\int_{\mathcal E_1}|\mathcal I_N|^2
\frac{d^4\vartheta}{(2\pi)^4}\right)^{1/2}
\ge\eta_{57}>\frac3{10}.
}
\tag{15}
\]

The first limit remains through all integer ranks, followed by the shrinking coefficient window. A single fixed window supplies the lower bound, so no assumption about escape to larger charge scales is used. The stable complement contributes only a polynomial to the squared norm and cannot supply a positive exponent.

If the equality holds at every point of \(\mathscr D\), the same implication can be applied separately to each fixed interior point and then optimized. It gives the stronger universal necessary condition

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}\log
\|\mathcal I_N\|_{L^2(\mathcal E_1)}
\ge\mathcal P_{\mathrm{grav}}(1)>0.30682646.
}
\tag{16}
\]

This is a supremum of lower bounds for one common quantity, not an exchange of a large-rank limit with a charge supremum. The explicit point (13) is enough whenever an actual exceptional-region upper rate below \(\eta_{57}\) is available. Neither (15) nor (16) asserts that the index has the gravitational rate.

The new [actual full-bath pressure-strip bound](one-nome-full-bath-pressure-strip-57.md) further localizes these two necessary conditions. Its upper rate is below \(3/10\) on \(\operatorname{Re}f_1\le41/30\), so (15) continues to hold with \(\mathcal E_1\) replaced by \(\{\operatorname{Re}f_1>41/30\}\). For the universal hypothesis, its upper rate on \(\operatorname{Re}f_1\le11/8\) is below \(0.306480\); hence (16) holds on \(\{\operatorname{Re}f_1>11/8\}\). The stable part of each set uses the earlier polynomial bound. These are actual full-source upper estimates, distinct from the gravitational optimization. The remaining task is the signed integral on the smaller exceptional region, or an alternative direct coefficient estimate that decides the original assertion.


The [fixed-strict-modulus synthesis](strict-modulus-canonical-equivalence-57.md) supplies the complementary conditional upper implication by combining the original universal local assertion with the established charge-tail, compact facet, and canonical norm bounds. Under that universal hypothesis, the full weighted absolute sum, phase \(L^2\) norm, and phase supremum must therefore have common limiting pressure exactly \(\mathcal P_{\mathrm{grav}}(1)\), in the interval (1). This also makes an actual full-index lower rate above \(0.306827\) a possible refutation. The statement is necessary, not sufficient for local equality, and gives no uniform charge-capture conclusion at rank-dependent boundary moduli.
