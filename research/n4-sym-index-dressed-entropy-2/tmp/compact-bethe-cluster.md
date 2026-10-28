# Compact quotient and complete one-row residue packet

Date: 2026-10-28. Twelfth analytic batch. Status: new compact-shape pole clearance, a quantitative physical row-jet anchor, and a complete one-variable signed residue bound, awaiting independent review. The exploration entry and specified input were read in full. No numerical scan or unchanged-proof review was used.

This note does **not** prove a complete multivariable Bethe-cluster bound or an inverse-determinant estimate. It controls the entire zero packet of one actual Bethe row while every other root is frozen at its standard value. The coupled soft equation left after hard-mode elimination remains unbounded. The distinction is essential: the other Bethe denominators are absent from the one-row residue below.

## Physical convention

Retain the exact supporting regulator of [the determinant note](../work/bethe-determinant-pressure.md):

\[
L=\log4,\qquad Q\in[\log^2N,2\log^2N]\text{ prime},\quad Q\nmid N,
\]
\[
\delta=\frac{2L}{2Q-1},\qquad
\tau=-\frac5{24}+\frac{iQ\delta}{2\pi},\qquad
\alpha=-\frac{17}{36}+\frac{i\delta}{4\pi}.
\tag{1}
\]

Write the full additive multiplier as

\[
R_\alpha(u;\tau)=
\frac{\theta_1(u+2\alpha;\tau)\theta_1(u-\alpha;\tau)^2}
{\theta_1(u-2\alpha;\tau)\theta_1(u+\alpha;\tau)^2}.
\tag{2}
\]

The conversion from the multiplicative theta convention introduces no additional factor in (2), because the balanced exponents cancel. Thus (2) is the actual multiplier in the physical equations

\[
A_i(\boldsymbol u)=\prod_{j\ne i}R_\alpha(u_i-u_j;\tau),
\qquad F_i=1-A_i.
\tag{3}
\]

Let \(H\subset E_\tau\) be a standard subgroup of order \(N\). Its quotient lattice is

\[
\Lambda_H=\mathbb Z+\tau\mathbb Z+H
=\omega_1(\mathbb Z+\tau_H\mathbb Z).
\tag{4}
\]

Choose a reduced oriented basis and suppose \(\tau_H\) belongs to a fixed compact set \(\mathcal K\) in the modular fundamental domain. Put

\[
\beta=\alpha/\omega_1\pmod{\mathbb Z+\tau_H\mathbb Z}.
\]

The covolume identity is exact:

\[
|\omega_1|^2\operatorname{Im}\tau_H
=\frac{\operatorname{Im}\tau}{N},
\qquad
c_{\mathcal K}N^{-1/2}\le|\omega_1|
\le C_{\mathcal K}N^{-1/2}.
\tag{5}
\]

Every constant below is uniform in \(N,Q,H\) subject to (1) and the fixed compact set \(\mathcal K\). An eventual threshold may depend on \(\mathcal K\).

## Compact pole clearance

The physical section is exactly

\[
\alpha=\frac{15-68Q}{144Q}+\frac{\tau}{2Q}.
\tag{6}
\]

For \(Q>5\), its order on the base elliptic curve is \(T=144Q\). Its image \(\beta\) on the quotient has order dividing \(T\), and that order is still divisible by \(Q\): the isogeny kernel has order \(N\), which is prime to \(Q\). In particular neither \(\beta\) nor \(2\beta\) is a period.

A nonzero point represented by coordinates in \(T^{-1}\mathbb Z^2\) on a compact normalized torus has distance at least \(c_{\mathcal K}/T\) from its period lattice. Therefore

\[
\boxed{
\min_{h\in H}\operatorname{dist}(h\pm\alpha,\mathbb Z+\tau\mathbb Z),\quad
\min_{h\in H}\operatorname{dist}(h\pm2\alpha,\mathbb Z+\tau\mathbb Z)
\ge\frac{c_{\mathcal K}}{Q\sqrt N}.}
\tag{7}
\]

For nonzero pair differences the vector clearance is

\[
\min_{h\in H\setminus\{0\}}
\operatorname{dist}(h,\mathbb Z+\tau\mathbb Z)
\ge c_{\mathcal K}N^{-1/2}.
\tag{8}
\]

These improve the general-label \(1/(QN)\) and \(1/N\) clearances. They concern the original physical torus; no modular asymptotic gamma action is substituted.

Let \(\mathcal Z(\boldsymbol u)\) be the complete physical gamma numerator, including the original Cartan factor. Convergent gamma products and (7) give a logarithmic derivative bound \(C_{\mathcal K}Q\sqrt N\) per moving pair in a sufficiently small neighborhood. Consequently, for

\[
r_N=\frac{c_{\mathcal K}}{Q^3\sqrt N},
\tag{9}
\]

the numerator is holomorphic and nonzero throughout the corresponding gauge polydisc, and

\[
\boxed{
\sup_{\|\boldsymbol u-\boldsymbol u_H\|_\infty\le r_N}
\left|\log\left|\frac{\mathcal Z(\boldsymbol u)}{\mathcal Z_H}\right|\right|
\le C_{\mathcal K}\frac{N^2}{Q^2}.}
\tag{10}
\]

If only one root moves relative to the others, only \(O(N)\) pair factors vary. The stronger bound is then

\[
\boxed{
\sup_{|t|\le r_N}
\left|\log\left|\frac{\mathcal Z_i(t)}{\mathcal Z_H}\right|\right|
\le C_{\mathcal K}\frac{N}{Q^2}.}
\tag{11}
\]

Subtracting \(t/N\) from every root restores the determinant-one representative and leaves every pair difference unchanged. Thus the one-root slice in (11) is a valid original SU slice.

## Exact row norm

The quotient norm of the full multiplier is particularly simple:

\[
\boxed{
\prod_{h\in H}R_\alpha(t+h;\tau)
=R_\beta(t/\omega_1;\tau_H).}
\tag{12}
\]

Both sides descend to the quotient torus and have the same divisor: a double zero at the image of \(\alpha\), a simple zero at the image of \(-2\alpha\), and the corresponding opposite poles. Their ratio is constant. At \(t=0\), reciprocal pairs cancel because \(R(-u)R(u)=1\). Each nonzero two-torsion point has multiplier one, while \(R(0)=-1\). Thus both sides of (12) equal \(-1\), fixing the constant exactly. The regulator excludes the flavor coincidences that could make this evaluation indeterminate.

Fix one label \(i\) and move that root by \(t\), keeping the other pair differences frozen. Since \(A_i(\boldsymbol u_H)=1\), (12) gives the actual row identity

\[
\boxed{
A_i(t)=\frac{R_\beta(t/\omega_1;\tau_H)}{R_\alpha(t;\tau)}.}
\tag{13}
\]

It includes the self-factor correction \(R_\alpha(t)^{-1}\); dropping that factor would change the physical equation.

## Uniform first-or-third jet

For a normalized elliptic curve let

\[
X=\wp(\beta),\quad Y=\wp'(\beta),\quad
M=6X^2-g_2/2,
\]
\[
B_1=\left.\partial_v\log R_\beta(v)\right|_{v=0},\qquad
B_3=\left.\partial_v^3\log R_\beta(v)\right|_{v=0}.
\]

The zeta duplication formula and the elliptic-curve group law give

\[
\boxed{
B_1=\frac{M}{Y},\qquad
B_3=6Y-6XB_1+\frac{B_1^3}{2}.}
\tag{14}
\]

In particular, a zero of the first jet forces \(B_3=6Y\ne0\). Compactness makes this quantitative, uniformly in \(\beta\).

Here is one explicit choice of compact-set dependence. Set

\[
G=\max\left(1,\sup_{\tau_H\in\mathcal K}|g_2(\tau_H)|,
\sup_{\tau_H\in\mathcal K}|g_3(\tau_H)|\right),
\]
\[
d=\inf_{\tau_H\in\mathcal K}|g_2^3-27g_3^2|>0,
\quad R_*=16(G+1),
\quad y_* =\sqrt{\frac{d}{1200R_*^3}},
\]
\[
c_* =\min\left(1,\frac{y_*}{4(R_*+1)}\right).
\tag{15}
\]

Then

\[
\boxed{\max(|B_1|,|B_3|)\ge c_*.}
\tag{16}
\]

For completeness, if \(|B_1|\le1\), the equation \(M=B_1Y\) and \(Y^2=4X^3-g_2X-g_3\) imply \(|X|\le R_*\) and \(|Y|\le3R_*^{3/2}\). The exact identity

\[
g_2^3-27g_3^2
=Y^2\bigl(36X^2B_1^2-8B_1^3Y-432X^3
+108B_1XY-27Y^2\bigr)
\tag{17}
\]

therefore yields \(|Y|\ge y_*\). If \(|B_1|<c_*\), (14) gives \(|B_3|\ge4y_*\), proving (16). The identity (17) was checked by exact polynomial expansion; no numerical evaluation is needed.

Now use the normalized slice variable \(v=t/\omega_1\) and the local logarithm

\[
G_i(v)=\log A_i(\omega_1v),\qquad G_i(0)=0.
\tag{18}
\]

The identity \(A_i(-t)A_i(t)=1\) makes \(G_i\) odd. Its first and third jets are

\[
G_i'(0)=B_1(\beta;\tau_H)-\omega_1B_1(\alpha;\tau),
\]
\[
G_i'''(0)=B_3(\beta;\tau_H)-\omega_1^3B_3(\alpha;\tau).
\tag{19}
\]

At the original physical point, \(\alpha\to-17/36\) stays a fixed distance from zero and the half-periods on a fixed compact base torus. Hence both base jets in (19) are uniformly bounded. Equations (5), (16), and (19) give, for every sufficiently large integer rank,

\[
\boxed{
\max(|G_i'(0)|,|G_i'''(0)|)\ge c_*/2.}
\tag{20}
\]

Thus every physical row has a nonzero first or third normalized jet with a rank-independent lower bound. This is analytic-prefactor information, rather than a bound on the number of zeros.

## Complete one-row packet

The quotient pole clearance gives a holomorphic logarithm on \(|v|\le c_{\mathcal K}/Q\), with Taylor estimate

\[
G_i(v)=a_1v+\frac{a_3}{6}v^3+E_i(v),
\qquad |E_i(v)|\le C_{\mathcal K}Q^5|v|^5,
\tag{21}
\]

for \(|v|\le c_{\mathcal K}/(2Q)\). Here \(a_1=G_i'(0)\), \(a_3=G_i'''(0)\), and (20) holds. The bound follows directly from the convergent theta product on a disc separated from \(\pm\beta,\pm2\beta\); the physical self-factor has bounded base derivatives and contributes only powers of \(\omega_1\).

Choose

\[
\rho=c_{\mathcal K}Q^{-3}.
\tag{22}
\]

For the cubic \(p(v)=a_1v+a_3v^3/6\), one of the two radii \(r=\rho/2\) and \(r=\rho\) satisfies

\[
\min_{|v|=r}|p(v)|\ge c_{\mathcal K}\rho^3.
\tag{23}
\]

Indeed, when \(|a_3|\) is bounded below, the two nonzero cubic roots have a common modulus; at least one selected radius has squared-radius separation at least \(3\rho^2/8\) from that modulus. When \(|a_3|\) is small, (20) makes the linear coefficient bounded below and the claim is immediate.

The relative fifth-order remainder on this circle is at most

\[
C_{\mathcal K}Q^5\rho^2=O_{\mathcal K}(Q^{-1}).
\tag{24}
\]

Also \(\sup_{|v|\le\rho}|G_i(v)|=O_{\mathcal K}(Q^{-2})\). Rouché's theorem and \(F_i=1-e^{G_i}\) consequently give

\[
\boxed{
\min_{|v|=r}|F_i(\omega_1v)|\ge c_{\mathcal K}\rho^3,
\qquad
\#\{F_i=0:\ |v|<r\}\le3,}
\tag{25}
\]

where zeros are counted with multiplicity. No selected root is discarded: the packet below includes every zero inside this nonsingular circle. It remains valid if those zeros collide or the standard row derivative is arbitrarily small.

For any holomorphic numerator \(H_i(t)\) on the slice disc define the complete packet by its contour, or equivalently by all enclosed one-variable residues:

\[
\mathfrak R_{H,i}[H_i]
=\frac1{2\pi i}\oint_{|v|=r}
\frac{H_i(\omega_1v)\,\omega_1\,dv}
{1-A_i(\omega_1v)}.
\tag{26}
\]

Equation (25) evaluates the analytic prefactor:

\[
\boxed{
|\mathfrak R_{H,i}[H_i]|
\le C_{\mathcal K}\frac{Q^6}{\sqrt N}
\sup_{|t|\le|\omega_1|\rho}|H_i(t)|.}
\tag{27}
\]

Taking \(H_i=\mathcal Z_i\), with every physical gamma factor and the original Cartan factor retained, gives the signed bound

\[
\boxed{
|\mathfrak R_{H,i}[\mathcal Z_i]|
\le C_{\mathcal K}\frac{Q^6}{\sqrt N}\,
|\mathcal Z_H|\,
\exp\left(C_{\mathcal K}\frac{N}{Q^2}\right).}
\tag{28}
\]

For compact nonbasic labels the inherited complete numerator theorem therefore makes these complete one-row packets have zero upper quadratic pressure, uniformly through all ranks and all labels in \(\mathcal K\). Polynomial center, Weyl, or coordinate constants can be restored without changing this conclusion. Equation (28) is not the grouped \((N-1)\)-dimensional Bethe residue \(\mathcal B_H\).

## Coupled soft direction

The complete hard-mode product estimate in the [companion compact-spectrum route](../work/compact-bethe-spectrum.md) leaves at most \(144Q\) possible exceptional characters. This alone does not convert (28) into a multivariable estimate: after eliminating hard modes, the remaining soft equations have different analytic factors.

The first coupled coefficient can be written exactly. Let \(g=\log R_\alpha\), \(K=g'\), and use additive eigenvalues \(\lambda_\chi=2\pi i\Lambda_\chi\). For \(q(h)=\chi(h)^{-1}\), define

\[
T_\chi=\sum_{h\in H}K'(h)(1-q(h))^2,
\]
\[
U_\chi=\sum_{h\in H}K''(h)(1-q(h))^2(1-q(h)^{-1}).
\tag{29}
\]

Take a soft pair \(\chi,\chi^{-1}\), with coordinates \(a,b\), and suppose \(\chi^2\) is hard and distinct from that pair and the trivial character. Its quadratic response is

\[
u_{\chi^2}=-\frac{T_\chi}{2\lambda_{\chi^2}}a^2,
\qquad
u_{\chi^{-2}}=\frac{T_\chi}{2\lambda_{\chi^2}}b^2.
\]

The coefficient of \(a^2b\) in the reduced \(\chi\) equation is exactly

\[
\boxed{
C_{\chi,\mathrm{red}}
=\frac12\left(U_\chi+\frac{T_\chi^2}{\lambda_{\chi^2}}\right).}
\tag{30}
\]

This follows by expanding the complete pair interaction. The mixed quadratic contraction is
\(\sum_HK'(1-q^{-1})(1-q^2)=-T_\chi\), because \(K'\) is odd. For order-three characters, \(\chi^2\) is itself soft and must be retained; (30) cannot be used to eliminate it. Other soft characters likewise remain in the full reduced system.

No lower bound for (30), or for a higher nonzero reduced jet, has been proved here. The frozen-row identity (13) does not establish one. Even gradient maps can have uniformly large coordinate-row jets while an entire reduced soft sector has an arbitrarily small multiplicative factor. For example, in suitable linear coordinates a potential can have a fixed nondegenerate hard quadratic part plus \(\varepsilon\) times a complete soft potential; a fixed mixing of hard and soft coordinates makes every displayed row jet large without removing the factor \(\varepsilon\) from the complete soft residue.

Thus the new bound controls an actual complete one-variable signed packet and a larger compact-shape gamma neighborhood. The needed full-cluster analytic prefactor, all coupled soft modes, and the original-cycle incidence remain open. No complete standard-residue sum, full-index pressure, or four-charge coefficient-window conclusion follows from this note.
