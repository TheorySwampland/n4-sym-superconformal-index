# Moderate-filter amplitude on a small center disk

Date: 2026-10-28. Bounded eleventh-batch continuation. Status: the complete signed gauge amplitude is evaluated at first-mode filter strength \(a_1=2\), uniformly on a nonzero center disk and an open strict physical neighborhood near the rational witness. Its normalized center disk has a nonzero zero-pressure limit, and a fixed center annulus has negative quadratic pressure. Every physical mode, filter tail, and SU term remains. The larger-center and filter-tail complement is retained; no full four-torus or original-index bound is claimed.

The unit entry and tenth continuation were already read for this batch. The new [independent-slot conditional theorem](../tmp/filter-frame-wall.md), equations (40)–(53), is used. Only its changed first-mode estimates are derived below; the completed central, annular, exterior, and high-tail arguments are reused. The Markdown style skill is applied. No parameter scan or independent review is used.

## Strict physical patch and moderate first mode

Use the rational reference point

\[
x_0=\frac{161-240i}{289},\qquad
u_0=v_0=-\frac{1+4i}{15},\qquad
p_0=q_0=\frac{47+52i}{255}.
\tag{1}
\]

This reference has \(|x_0|=1\); it is not used as an original scalar contour. Choose a nearby fixed **strict** point, for example \(X_M^+\) from the [completed global source](scalar-global-period.md) with sufficiently large fixed \(M\), and then a compact holomorphic neighborhood \(\mathcal K\) inside the original physical chamber. Keep \(q=xuv/p\) in every mode.

Write \(p_m(U)=\operatorname{Tr}U^m\) and retain

\[
f_m=1-\frac{(1-x^m)(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},\qquad
F_N(X,U)=\exp\left[\sum_{m\ge1}\frac{f_m(X)}m
\{p_m(U)p_{-m}(U)-1\}\right].
\]

At the reference point,

\[
f_1(X_0)=\frac{297-240i}{169}.
\]

Fix

\[
a_1=2,\qquad a_m=\Lambda\mathfrak q^m\quad(m\ge2),
\tag{2}
\]

where \(\mathfrak q<1\) exceeds the physical decay radius on \(\mathcal K\), and \(\Lambda\) is sufficiently large and fixed. Thus

\[
|f_m(X)|\le a_m/2\qquad(m\ge2,\ X\in\mathcal K).
\tag{3}
\]

No such large-strength inequality is imposed on \(f_1\). Define

\[
b_m=a_m-f_m,\qquad D_m=1+b_m,\qquad
\gamma_m=\operatorname{Re}(1/b_m).
\tag{4}
\]

The exact first-mode reference values are

\[
b_1(X_0)=\frac{41+240i}{169},\qquad
D_1(X_0)=\frac{210+240i}{169},\qquad
\gamma_1(X_0)=\frac{6929}{59281}>\frac19.
\tag{5}
\]

In particular \(\operatorname{Re}b_1>0\), even though \(|f_1|\le a_1/2\) fails. The two compound constants used in the conditional Gaussian proof satisfy

\[
\boxed{
\frac{1+\gamma_1^{-1}}{|D_1|^2}
=\frac{372983}{138990}<3,\qquad
\frac1{\gamma_1|D_1|}
=\frac{59281}{41\sqrt{101700}}<5<9.}
\tag{6}
\]

Also \(|D_1|>1\) and \(\gamma_1<1\). All inequalities are strict. Shrinking the physical neighborhood once therefore preserves

\[
\operatorname{Re}b_1\ge\frac15,\qquad
\frac19\le\gamma_1\le1,\qquad |D_1|\ge1,
\]
\[
\frac{1+\gamma_1^{-1}}{|D_1|^2}\le3,\qquad
\frac1{\gamma_1|D_1|}\le9.
\tag{7}
\]

These are direct moderate-strength estimates, not an extrapolation of the previous large-\(\Lambda\) first-mode theorem.

## Completed conditional amplitude

Retain the complete SU subtraction

\[
\Gamma(X)=\sum_{m\ge1}\frac{f_m(X)}m,
\qquad
G_a(X)=e^{-\Gamma(X)}\prod_{m\ge1}D_m(X)^{-1}.
\tag{8}
\]

The product converges normally and is nonzero on \(\mathcal K\). For two independent complex linear slots \(w^+,w^-\), consider

\[
\mathcal J_N(w^+,w^-;X)=
e^{-\Gamma(X)}
\int_{U(N)}
\exp\left[
\sum_{m\ge1}
\frac{-b_mp_mp_{-m}+Nw_m^+p_m+Nw_m^-p_{-m}}m
\right]dU.
\tag{9}
\]

The source modes above the first are all present. Equivalently, this is the SU integral after the common rotation of the linear slots has been averaged; the unaveraged SU conditional integral is not identified with (9).

Let

\[
\|w\|_{\sigma,*}^2=
\sum_{m\ge1}\frac{e^{2\sigma m}}m|w_m|^2,
\qquad \mathfrak q e^{2\sigma}<1.
\]

There are fixed \(\varepsilon,c>0\) such that

\[
\boxed{
\mathcal J_N(w^+,w^-;X)=
G_a(X)\exp\left[
N^2\sum_{m\ge1}\frac{w_m^+w_m^-}{mD_m(X)}
\right]\{1+O(e^{-cN})\}}
\tag{10}
\]

uniformly for \(\|w^\pm\|_{\sigma,*}\le\varepsilon\) and \(X\) in a slightly smaller holomorphic neighborhood.

Here is the precise change from the fresh conditional theorem. Its effective slots are \(d_m^\pm=w_m^\pm/D_m\), with

\[
h_m=\frac{d_m^+-\overline{d_m^-}}{2i}.
\]

Its complete shifted Gaussian comparison uses

\[
L(w)=\sum_m\frac{|h_m|^2}{m}(1+\gamma_m^{-1}),
\qquad u_m=\frac{h_m}{m\gamma_m}.
\]

For the first mode, Cauchy–Schwarz and (7) give the same bounds as in that proof,

\[
L_1\le\frac32(|w_1^+|^2+|w_1^-|^2),\qquad
e^{2\sigma}|u_1|^2
\le\frac{81}{2}e^{2\sigma}(|w_1^+|^2+|w_1^-|^2).
\]

All remaining modes use (3) unchanged. Consequently the full bounds remain

\[
L(w)\le3\varepsilon^2,\qquad
\|u\|_{\sigma,\mathrm{aux}}\le9\varepsilon.
\tag{11}
\]

The first Gaussian covariance is uniformly finite by \(\gamma_1\ge1/9\); the complete higher covariance still has its geometric tail. The real linear density tends uniformly to the uniform density as the slots tend to zero. Thus the central Borodin–Okounkov radius and positive-density margin can first be fixed uniformly. The exterior and high-tail bounds then use the same complete Gaussian comparison. On the remaining compact nonzero auxiliary annulus, the [entire linear-source debit](toeplitz-annulus-debit.md) has a fixed positive gap; reducing \(\varepsilon\) so that \(3\varepsilon^2\) is smaller than half that gap completes the integral.

This is exactly the small-center mechanism: it reduces the shift cost while the moderate first-mode covariance remains fixed. No auxiliary region or high physical mode is discarded in (10).

## Actual one-center filter

For a complex center \(z\), set

\[
\Phi_{N,z}(U)=\int_0^{2\pi}
\exp\left[
-2(p_1-Nze^{i\psi})(p_{-1}-N\overline z e^{-i\psi})
-\sum_{m\ge2}\frac{a_m}{m}p_mp_{-m}
\right]\frac{d\psi}{2\pi}.
\tag{12}
\]

On unitary matrices, \(0<\Phi_{N,z}\le1\). It is an analytic gauge filter, independent of the external fugacity. Its common-rotation average makes its SU integral equal to the corresponding fixed-center normalized U integral.

In (9), use

\[
w_1^+=2\overline z,\qquad w_1^-=2z,\qquad
w_m^\pm=0\quad(m\ge2),
\]

and multiply by the exact center constant \(e^{-2N^2|z|^2}\). There is a fixed \(r_0>0\) for which (10) gives

\[
\boxed{
I_N^{\Phi_z}(X)=
G_a(X)e^{N^2K_1(X)|z|^2}
\{1+O(e^{-cN})\},
\qquad |z|\le r_0,}
\tag{13}
\]
\[
K_1(X)=\frac4{D_1(X)}-2
=\frac{2(f_1(X)-1)}{3-f_1(X)}.
\tag{14}
\]

Here \(I_N^{\Phi_z}=\int_{SU(N)}F_N(X,U)\Phi_{N,z}(U)\,dU\).

For instance, \(r_0\le\varepsilon e^{-\sigma}/2\) suffices. The prefactor in (8) retains **all** higher source and filter modes and the original SU subtraction.

At the rational reference,

\[
\boxed{
K_1(X_0)=-\frac{1024+2704i}{1695}.}
\tag{15}
\]

Shrinking the same strict physical patch if necessary, one may impose

\[
\operatorname{Re}K_1(X)\le-\frac12.
\tag{16}
\]

The complete gauge amplitude therefore decays quadratically at every fixed nonzero center in this disk. The estimate includes the center zero and is uniform there.

## Complete normalized disk

Fix \(0<R\le r_0\), and define the actual center packet

\[
\Theta_N^R(U)=
\frac{2N^2}{\pi}\int_{|z|\le R}\Phi_{N,z}(U)\,d^2z,
\qquad
J_N^R(X)=\int_{SU(N)}F_N(X,U)\Theta_N^R(U)\,dU.
\tag{17}
\]

The normalized first-mode center integral is a Gaussian probability, multiplied by the zero-center higher-mode tail filter. Hence

\[
0\le\Theta_N^R\le
T_N:=\exp\left[-\sum_{m\ge2}\frac{a_m}{m}|p_m|^2\right]\le1.
\tag{18}
\]

Integrating the entire signed center disk in (13) gives

\[
\boxed{
J_N^R(X)=
G_a(X)\frac2{K_1(X)}
\left(e^{N^2K_1(X)R^2}-1\right)+E_N(X),}
\tag{19}
\]
\[
|E_N(X)|
\le C|G_a(X)|e^{-cN}\,2N^2
\int_0^{R^2}e^{N^2\operatorname{Re}K_1(X)t}\,dt
\le C'|G_a(X)|e^{-cN}.
\tag{20}
\]

Thus

\[
\boxed{
J_N^R(X)=
-\frac{2G_a(X)}{K_1(X)}
\{1+O(e^{-c'N})\},\qquad
\lim_{N\to\infty}N^{-2}\log|J_N^R(X)|=0.}
\tag{21}
\]

This is a nonzero amplitude of a complete signed center packet, uniformly on the fixed physical patch. Its limit can also be written

\[
-\frac{2G_a}{K_1}
=
e^{-\Gamma(X)}
\frac1{1-f_1(X)}
\prod_{m\ge2}(1+a_m-f_m(X))^{-1}.
\tag{22}
\]

No first-mode SU normalization has been replaced in obtaining this expression.

The explicit outer-boundary term in (19) has magnitude at most \(Ce^{-N^2R^2/2}\). The larger \(e^{-cN}\) remainder in (20) must still be kept; it is not an evaluated boundary current by itself.

There is a separate actual annular statement. For fixed \(0<R_1<R_2\le r_0\), normalize the complete center annulus by the same measure in (17). Its signed gauge amplitude is

\[
\boxed{
J_N^{[R_1,R_2]}(X)=
-\frac{2G_a(X)}{K_1(X)}
e^{N^2K_1(X)R_1^2}
\{1+O(e^{-c''N})\},}
\tag{23}
\]
\[
\boxed{
\lim_{N\to\infty}N^{-2}\log
|J_N^{[R_1,R_2]}(X)|
=R_1^2\operatorname{Re}K_1(X)\le-R_1^2/2.}
\tag{24}
\]

Indeed the upper radial endpoint is exponentially smaller than the lower one, and the error estimate (20) restricted to the annulus is relative \(O(e^{-cN})\). This proves suppression for a complete fixed center annulus, with all its gauge configurations and physical modes retained.

## Exact residual and scope

The full first-mode center plane resolves the tail-filtered current, so

\[
I_N=
J_N^R+
I_N^{\,T-\Theta^R}
+I_N^{\,1-T}
\tag{25}
\]

is exact. Equivalently \(I_N=J_N^R+I_N^{\,1-\Theta^R}\). The term \(T-\Theta^R\) is the entire outside-disk center current, and \(1-T\) retains the entire higher-filter-tail complement. Neither is estimated by (21) or (24).

All filters and center domains are independent of \(X\), so (25) holds coefficientwise on the original four-charge lattice before any modulus or window limit. The **evaluated amplitude** is only uniform on the specified strict neighborhood near the rational witness. It is not a theorem on the complete four-fugacity torus, and does not by itself give an original four-charge coefficient bound.

In particular, positivity of \(\operatorname{Re}(a_1-f_1)\) and negativity of \(\operatorname{Re}K_1\) have been checked on this physical patch. They are not imposed globally by extrapolation. The actual completed disk has zero raw pressure there; the outside disk, other external phases, and original coherent sum remain.
