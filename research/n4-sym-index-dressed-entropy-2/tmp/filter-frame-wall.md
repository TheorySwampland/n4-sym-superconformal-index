# Gaussian frame and positive-density wall

Date: 2026-10-28. Eleventh analytical batch. Status: an exact all-mode Gaussian frame and its full conditional amplitude on a fixed small analytic source ball are constructed. A quantitative obstruction to completing the frame with a fixed uniformly positive center family is proved, and an actual disk of centers has a completed signed gauge amplitude with positive boundary pressure. The typical effective Gaussian field is small, but its reweighted first mode is unstable. An open set of actual gauge densities remains in the complementary current with an explicit quadratic coverage deficit. Its full-source modulus has an explicit lower rate; no signed-current lower rate is inferred. These new derivations await independent review.

The unit entry was read in full. The existing [complete filtered gauge amplitude](../work/complex-gauge-neighborhood.md) and [original four-charge period](../work/gauge-completed-period.md) are used within their stated regimes. The Markdown style skill is applied. No numerical scan, unchanged-proof review, report edit, or commit was performed.

## Setup

Keep the original physical source and SU subtraction:

\[
F_N(X,U)=\exp\left[\sum_{m\ge1}\frac{f_m(X)}m
\bigl(p_m(U)p_{-m}(U)-1\bigr)\right],
\qquad q=xuv/p.
\tag{1}
\]

The external fugacity stays in a fixed strict physical compact set, so \(|f_m(X)|\le C_fR_f^m\) for fixed \(R_f<1\). Write

\[
a_m=\Lambda\mathfrak q^m,\qquad 0<\mathfrak q<1,
\]
\[
\|s\|_a^2=\sum_{m\ge1}\frac{a_m}{m}|s_m|^2,
\quad
A=\sum_{m\ge1}\frac{a_m}{m}=-\Lambda\log(1-\mathfrak q),
\quad
B=\sum_{m\ge1}m a_m=\frac{\Lambda\mathfrak q}{(1-\mathfrak q)^2}.
\tag{2}
\]

Every trace sequence \(s_m(U)=p_m(U)/N\) has finite \(a\)-norm. For a probability density \(\rho_z\) with respect to \(d\theta/(2\pi)\), let \(z_m\) denote its moments. The evaluated all-mode filter is

\[
\Phi_{N,z}(U)=\int_0^{2\pi}
e^{-N^2\|s(U)-z^{(\psi)}\|_a^2}\frac{d\psi}{2\pi},
\qquad z_m^{(\psi)}=e^{im\psi}z_m.
\tag{3}
\]

Every identity below retains the source in (1). The common-rotation invariance of (1) and (3) permits the usual equality between the SU integral and the normalized U-eigenvalue integral. This does not add a decoupled abelian theory.

## Exact finite-head frame

For fixed \(K\), set

\[
\Psi_{N,K}(U,z)=
\exp\left[-N^2\sum_{m=1}^K\frac{a_m}{m}|s_m(U)-z_m|^2\right],
\quad
C_{N,K}=\prod_{m=1}^K\frac{N^2a_m}{\pi m}.
\tag{4}
\]

The ordinary finite-dimensional Gaussian integral gives the exact identity

\[
C_{N,K}\int_{\mathbb C^K}\Psi_{N,K}(U,z)\,d^{2K}z=1,
\]
\[
I_N(X)=C_{N,K}\int_{\mathbb C^K}
\left(\int_{U(N)}F_N(X,U)\Psi_{N,K}(U,z)\,dU\right)d^{2K}z.
\tag{5}
\]

Absolute Fubini is justified because \(\int |F_N|\,dU<\infty\) and the normalized Gaussian has mass one for every \(U\). The source modes above \(K\) are still present. The *filter* in (4) is a head filter, so its gauge amplitude is not automatically covered by the existing all-mode theorem.

To use that theorem without deleting a filter tail, define

\[
T_{N,K}(U)=\exp\left[-\sum_{m>K}\frac{a_m}{m}|p_m(U)|^2\right].
\tag{6}
\]

Then the integral in (5), with \(F_N\) replaced by \(F_NT_{N,K}\), is exactly \(I_N^{T_{N,K}}\). Every center has tail moments zero and the complete filter (3). The original current is the exact sum of this center integral and \(I_N^{1-T_{N,K}}\). Although \(T_{N,K}\to1\) uniformly at each fixed \(N\), this fixed-rank convergence is not a signed quadratic-pressure estimate for the tail current.

The normalized head integral is also an exact heat equation. With \(t_m=m/(N^2a_m)\),

\[
H_N^K(z;X)=\int F_N(X,U)
\prod_{m=1}^K\frac{e^{-|s_m(U)-z_m|^2/t_m}}{\pi t_m}\,dU
\]

satisfies

\[
\partial_{t_m}H_N^K=\frac14\Delta_{z_m}H_N^K.
\tag{7}
\]

For a smooth bounded center domain, its integrated heat evolution is exactly its boundary flux. Consequently heat evolution cannot discard the boundary current merely because the local positive-density solution has been evaluated.

## A finite center measure cannot resolve the head exactly

Suppose a finite complex measure \(\nu_N\) on \(\mathbb C^K\) satisfied

\[
\int e^{-N^2\sum_{m=1}^K(a_m/m)|s_m(U)-z_m|^2}\,d\nu_N(z)=1
\quad\text{for all }U\in SU(N),
\tag{8}
\]

where \(N>2K\). This is impossible.

Indeed, the trace-moment map has an open image in \(\mathbb C^K\): at equally spaced eigenangles its differential consists of the independent discrete sine and cosine modes of orders \(1,\ldots,K\). They remain independent after imposing the SU tangent constraint \(\sum_jd\theta_j=0\). The Gaussian convolution on the left of (8) is real analytic in all \(2K\) real center coordinates. Equality on that open image forces it to equal one everywhere. But the convolution of a Gaussian with a finite-total-variation measure tends to zero at spatial infinity, a contradiction.

Thus the flat measure in (5) is necessarily an infinite measure on the whole center space. A finite center packet can be useful, but it must retain its complementary packet. This statement does not prohibit other kernels, non-finite measures, or a separately controlled center contour.

## Honest all-mode frame

There is an exact probability-space version that avoids an undefined infinite-dimensional Lebesgue measure. Let \(Z_m\) be independent centered complex Gaussians with

\[
\mathbb E|Z_m|^2=\frac{m}{N^2a_m}.
\tag{9}
\]

Define the normal-ordered kernel

\[
\boxed{
R_N(U,Z)=\exp\left[
2N\operatorname{Re}\sum_{m\ge1}\frac{a_m}{m}p_m(U)\overline{Z_m}
-\sum_{m\ge1}\frac{a_m}{m}|p_m(U)|^2
\right].}
\tag{10}
\]

The random linear sum converges absolutely almost surely, uniformly in \(U\). One sufficient bound is

\[
\mathbb E\sum_m\frac{a_m}{m}|Z_m|
\le\frac{C}{N}\sum_m\sqrt{\frac{a_m}{m}}<\infty.
\]

The finite-section exponential Gaussian identities have total quadratic variation \(2\sum_m(a_m/m)|p_m|^2<\infty\); hence they converge in every fixed \(L^r\), \(r<\infty\). In particular

\[
R_N(U,Z)>0,\qquad \mathbb E_Z R_N(U,Z)=1.
\]

Therefore the exact complete original index is

\[
\boxed{
I_N(X)=\mathbb E_Z\left[
\int_{SU(N)}F_N(X,U)R_N(U,Z)\,dU\right].}
\tag{11}
\]

For the SU form one may rotation-average (10) first. Absolute Fubini follows from \(\mathbb E_ZR_N=1\), positivity of \(R_N\), and \(\int|F_N|<\infty\). This frame retains every physical source mode and all gauge configurations.

It cannot be evaluated by simply integrating the existing positive-center formula. In fact

\[
\mathbb P(|Z_m|\le1)
=1-e^{-N^2a_m/m}\le\frac{N^2\Lambda\mathfrak q^m}{m},
\]

so

\[
\boxed{\mathbb P(|Z_m|\le1\text{ for every }m)=0.}
\tag{12}
\]

The center sequence of every probability density is bounded by one. Thus the entire physical center family, including every analytic strictly positive density, is a null set of this honest all-mode frame.

More sharply,

\[
\sum_m\frac{a_m}{m}|Z_m|^2
=\frac1{N^2}\sum_m E_m=\infty\quad\text{almost surely},
\tag{13}
\]

where the \(E_m\) are independent mean-one exponential variables. The unrenormalized all-mode Gaussian filter centered at this typical \(Z\) is zero for every unitary \(U\). Formula (10) is its well-defined normal-ordered form; it is not a product of two individually defined factors \(e^{N^2\|Z\|_a^2}\) and \(\Phi_{N,Z}\).

Equation (12) does not rule out another center coordinate or a contour deformation. The weighted linear coefficients \(a_mZ_m\) do decay. It does rule out treating the proved physical-center formula as an almost-everywhere amplitude in (11), or treating infinite-dimensional flat Gaussian normalization as a harmless constant.

## Quantitative all-mode coverage obstruction

Fix a positivity margin \(0<\delta<1\). Suppose every center in a family satisfies

\[
\rho_z(\theta)\ge\delta.
\tag{14}
\]

Since \(\rho_z=\delta+(1-\delta)\widetilde\rho_z\) for a probability density \(\widetilde\rho_z\),

\[
|z_m|\le1-\delta\quad(m\ge1).
\tag{15}
\]

At the identity matrix \(s_m(I)=1\), each rotated center obeys

\[
\|\mathbf1-z^{(\psi)}\|_a^2
\ge\delta^2 A.
\]

Let \(\nu_N\) be any complex center measure of finite total variation and put

\[
\Theta_N(U)=\int\Phi_{N,z}(U)\,d\nu_N(z).
\tag{16}
\]

Then

\[
\boxed{
|\Theta_N(I)|\le\|\nu_N\|_{\rm TV}
e^{-N^2\delta^2A}.}
\tag{17}
\]

Consequently any exact resolution \(\Theta_N\equiv1\) using this center family must pay

\[
\boxed{
\|\nu_N\|_{\rm TV}\ge
\exp\left[-N^2\delta^2\Lambda\log(1-\mathfrak q)\right].}
\tag{18}
\]

This is a strictly positive quadratic normalization cost. In particular a fixed uniformly positive center family with subquadratic normalization cannot provide even uniform asymptotic coverage of the original gauge cycle.

The exponent in (17) is sharp in the closure of the allowed family. Use

\[
\rho_{r,\delta}=\delta+(1-\delta)\frac{1-r^2}{1-2r\cos\theta+r^2},
\qquad z_m=(1-\delta)r^m.
\]

Its density is analytic and strictly greater than \(\delta\) for every fixed \(r<1\). The minimum rotation penalty at \(I\) occurs at \(\psi=0\), and

\[
\sum_m\frac{a_m}{m}\{1-(1-\delta)r^m\}^2
\longrightarrow\delta^2A\qquad(r\uparrow1).
\]

Ordinary one-variable Laplace bounds on the rotation average give this same quadratic rate. No improved uniform constant can be inferred from the positivity margin alone.

## An open gauge-density region remains

The obstruction is not restricted to the Haar-null identity matrix. Choose

\[
h=\frac{\delta\sqrt A}{4\sqrt B},\qquad r=1-h.
\tag{19}
\]

Since \(A\le B\), this gives \(3/4<r<1\). The Poisson density

\[
\rho_r(\theta)=\frac{1-r^2}{1-2r\cos\theta+r^2}
\tag{20}
\]

has moments \(r^m\), and \(1-r^m\le m(1-r)\) implies

\[
\|(r^m)_{m\ge1}-\mathbf1\|_a\le h\sqrt B
=\frac{\delta\sqrt A}{4}.
\]

Consider the open weighted-moment neighborhood

\[
\mathcal V_r=\left\{s:
\|s-(r^m)_{m\ge1}\|_a<\frac{\delta\sqrt A}{4}\right\}.
\tag{21}
\]

For every \(s\in\mathcal V_r\), every center in (14), and every rotation,

\[
\|s-z^{(\psi)}\|_a\ge\frac{\delta\sqrt A}{2}.
\]

Hence the complete packet (16) satisfies

\[
\boxed{
\sup_{s(U)\in\mathcal V_r}|\Theta_N(U)|
\le\|\nu_N\|_{\rm TV}e^{-N^2\delta^2A/4}.}
\tag{22}
\]

If \(\log\|\nu_N\|_{\rm TV}=o(N^2)\), its exact complementary weight is uniformly

\[
1-\Theta_N(U)=1+O\left(e^{-N^2\delta^2A/8}\right)
\quad\text{on }\mathcal V_r
\tag{23}
\]

for all sufficiently large integer ranks. This holds for signed or complex center weights as well as positive ones. It follows from total variation and does not assume positivity of the signed source.

The exact complementary original current is

\[
I_N^{\rm rem}(X)=\int F_N(X,U)\{1-\Theta_N(U)\}\,dU,
\qquad I_N=I_N^\Theta+I_N^{\rm rem}.
\tag{24}
\]

Every boundary density, source interaction, and SU term is retained in (24). Since the filters are external-fugacity independent, the identity holds coefficientwise on the original four-charge lattice before any absolute value or window limit.

## Full-source modulus of the retained region

There is a quantitative modulus statement for the actual remainder in (24). For each fixed strict physical \(X\),

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\int |F_N(X,U)|\,|1-\Theta_N(U)|\,dU
\ge \mathcal E_X(\rho_r),}
\tag{25}
\]

where the full-source energy is explicitly

\[
\boxed{
\mathcal E_X(\rho_r)
=\sum_{m\ge1}\frac{\operatorname{Re}f_m(X)-1}{m}r^{2m}
=\log(1-r^2)+\operatorname{Re}\sum_{m\ge1}\frac{f_m(X)}m r^{2m}.}
\tag{26}
\]

All series converge absolutely. In particular the retained modulus rate is finite and admits the elementary lower bound

\[
\mathcal E_X(\rho_r)
\ge\log(1-r^2)+C_f\log(1-R_fr^2).
\tag{27}
\]

For completeness, (25) follows by placing eigenvalues in polynomially small boxes around quantiles of the fixed analytic positive density (20). Their moment sequences converge in the norm (2), so the boxes lie in (21). Their Vandermonde logarithm divided by \(N^2\) converges to

\[
\iint\log|e^{i\theta}-e^{i\phi}|\,d\rho_r(\theta)d\rho_r(\phi)
=-\sum_{m\ge1}\frac{r^{2m}}m=\log(1-r^2).
\]

The box volume and Weyl normalization cost only \(O(N\log N)\). The complete source converges uniformly on these boxes because \(f_m\) decays geometrically. The SU subtraction is \(O(1)\). Finally (23) makes the complementary weight \(1+o(1)\) in modulus there. This proves (25) through all integer ranks.

Equation (25) is a lower bound for the total variation of a specified signed current. It is **not** a lower bound for \(|I_N^{\rm rem}|\), for its signed coefficients, or for the original local entropy. The source phase on this region is not controlled, and the region can cancel with the rest of the exact remainder.

## Effective field and reweighted tail

The null-set observation (12) is not by itself an obstruction to extending the calculation in different variables. Put

\[
D_m(X)=1+a_m-f_m(X),\qquad
d_m(Z;X)=\frac{a_mZ_m}{D_m(X)}.
\tag{28}
\]

For sufficiently large fixed \(\Lambda\), \(\operatorname{Re}D_m\ge1+a_m/2\) on the compact external set. Choose \(\sigma>0\) with \(\mathfrak q e^{2\sigma}<1\), and use \(\|d\|_\sigma^2=\sum_me^{2\sigma m}|d_m|^2\). Then

\[
\boxed{
\mathbb E\|d\|_\sigma^2
=\frac1{N^2}\sum_{m\ge1}
\frac{m a_me^{2\sigma m}}{|D_m(X)|^2}
=O(N^{-2}).}
\tag{29}
\]

The trace on the right is finite, uniformly in \(X\). For sufficiently small fixed \(c>0\), the independent Gaussian exponential moment also gives

\[
\mathbb E e^{cN^2\|d\|_\sigma^2}
=\prod_m\left(1-\frac{c m a_me^{2\sigma m}}{|D_m|^2}\right)^{-1}
\le C,
\]
\[
\mathbb P(\|d\|_\sigma>\eta)\le Ce^{-c\eta^2N^2}.
\tag{30}
\]

Thus the effective linear moments are analytic and typically of size \(N^{-1}\). A direct extension of the linear-source argument to these variables is possible in principle; typical-field smallness is real.

The difficulty is the weight multiplying this Gaussian probability. The nominal full-support amplitude of the normal-ordered current (10), obtained by the same Gaussian square, is

\[
G_\Lambda(X)
\exp\left[N^2\sum_m\frac{a_m^2|Z_m|^2}{mD_m(X)}\right].
\tag{31}
\]

In a finite section, multiplying (31) by the density of \(Z\) leaves the exponent

\[
N^2\sum_m C_m(X)|Z_m|^2,
\qquad
C_m(X)=\frac{a_m(f_m(X)-1)}{mD_m(X)}.
\tag{32}
\]

At the rational witness, write \(F_1=f_1-1=(128-240i)/169\). Direct algebra gives

\[
\operatorname{Re}C_1
=\frac{a_1\{a_1\operatorname{Re}F_1-|F_1|^2\}}
{|a_1-F_1|^2}>0
\quad\Longleftrightarrow\quad
a_1>\frac{578}{169}.
\tag{33}
\]

The sufficiently strong filter satisfies this inequality, and a strict margin persists at the actual nearby strict-chamber witness. The first-coordinate integral of the modulus of (32) over its whole plane therefore diverges. The exact finite-rank frame (11) is absolutely integrable; this follows from the earlier Fubini bound. Hence the nominal full-support formula cannot be substituted throughout that plane. The weighted macroscopic field and its finite-rank correction are essential even though the unweighted effective field obeys (29)–(30).

This identifies the missing estimate more precisely than Gaussian nullity alone: it is an unstable *reweighted* center direction, already present in the first original trace mode.

## An evaluated boundary-dominated center packet

The same calculation completes an actual signed packet rather than only a formal Gaussian comparison. Fix \(0<R<1/2\). Take the all-mode centers

\[
z_1=z,\qquad z_m=0\ (m\ge2),\qquad |z|\le R.
\tag{34}
\]

Their density is \(1+2\operatorname{Re}(ze^{-i\theta})\ge1-2R\). Common rotations reduce the whole family to the even real centers \(0\le z\le R\). All positive-density and analytic bounds in the existing strong-filter proof are therefore uniform on this compact family. For a sufficiently large fixed \(\Lambda\), its already-completed signed gauge amplitude is

\[
I_N^{\Phi_z}(X)=G_\Lambda(X)e^{N^2C_1(X)|z|^2}
\{1+O(e^{-cN})\},
\tag{35}
\]

uniformly near the complete fixed external torus. Every physical source mode and every filter mode is retained in \(G_\Lambda\) and (35).

Define the actual center packet

\[
\Theta_N^R(U)=\frac{N^2a_1}{\pi}\int_{|z|\le R}\Phi_{N,z}(U)\,d^2z,
\qquad J_N^R(X)=\int F_N(X,U)\Theta_N^R(U)\,dU.
\tag{36}
\]

The first-mode disk integral is a Gaussian probability and all higher modes form the zero-center tail factor (6). Consequently \(0\le\Theta_N^R\le1\), and \(I_N=J_N^R+I_N^{1-\Theta_N^R}\) is an exact original-current decomposition.

The complete center integral of the leading signed amplitude is elementary:

\[
\boxed{
J_N^R(X)=G_\Lambda(X)\frac{a_1}{C_1(X)}
\left(e^{N^2C_1(X)R^2}-1\right)+E_N(X).}
\tag{37}
\]

The expression at \(C_1=0\) is its removable value \(G_\Lambda a_1N^2R^2\). Uniformly on the external neighborhood,

\[
|E_N(X)|\le C e^{-cN}a_1N^2
\int_0^{R^2}e^{N^2\operatorname{Re}C_1(X)t}\,dt.
\tag{38}
\]

On any compact part where \(\operatorname{Re}C_1\ge\gamma>0\), this becomes the evaluated relative amplitude

\[
\boxed{
J_N^R(X)=G_\Lambda(X)\frac{a_1}{C_1(X)}
e^{N^2C_1(X)R^2}\{1+O(e^{-c'N})\},
\qquad
\lim_{N\to\infty}N^{-2}\log|J_N^R(X)|
=R^2\operatorname{Re}C_1(X).}
\tag{39}
\]

The rate is positive at the actual strong-filter witness. It comes from the entire radial disk and is carried by its outer center boundary. This is a completed signed gauge amplitude with a fixed nonnegative original-cycle filter, not a Gaussian approximation evaluated at a selected center. Its full four-charge coefficient saddle has not been completed here, and the exact complementary current in (36) remains unestimated.

## Direct conditional amplitude on an analytic source ball

The effective-field suggestion can be completed on a fixed small analytic ball. This is a new parameter domain for the conditional amplitude; it does not use a nonanalytic raw center as a positive density.

Fix the external compact set and a fixed \(\Lambda\) such that \(|f_m|\le a_m/2\). Put \(b_m=a_m-f_m\), \(D_m=1+b_m\), and

\[
\|w\|_{\sigma,*}^2=\sum_{m\ge1}\frac{e^{2\sigma m}}m|w_m|^2,
\qquad \mathfrak q e^{2\sigma}<1.
\tag{40}
\]

Let \(w^+\) and \(w^-\) be two **independent complex** sequences. Define

\[
\mathcal J_N(w^+,w^-;X)=e^{-\Gamma(X)}
\int_{U(N)}\exp\left[
\sum_{m\ge1}\frac{-b_m p_mp_{-m}
+Nw_m^+p_m+Nw_m^-p_{-m}}m
\right]dU,
\quad \Gamma=\sum_m f_m/m.
\tag{41}
\]

Equivalently, (41) is the SU integral with the common rotation of the linear slots averaged. The unaveraged SU conditional integral is not identified with (41). This distinction leaves the original frame exact: its physical source and Gaussian law are common-rotation invariant, so that averaging the conditional current before taking its Gaussian expectation preserves the original SU index. For \(w_m=a_mZ_m\), the normal-ordered frame uses the physical slice \((w^+,w^-)=(\overline w,w)\).

There are fixed \(\varepsilon,c>0\) such that, whenever \(\|w^\pm\|_{\sigma,*}\le\varepsilon\),

\[
\boxed{
\mathcal J_N(w^+,w^-;X)
=G_\Lambda(X)
\exp\left[N^2\sum_{m\ge1}
\frac{w_m^+w_m^-}{mD_m(X)}\right]
\{1+O(e^{-cN})\}.}
\tag{42}
\]

The estimate is uniform on this ball and on a slightly smaller holomorphic neighborhood of the full external torus. The sum in (42) converges normally and is holomorphic in both independent slots and in \(X\). The complete prefactor remains

\[
G_\Lambda=e^{-\Gamma}\prod_{m\ge1}D_m^{-1}.
\]

In particular there is no divergent raw-center constant in (42).

### Exact conditional Gaussian identity

Set \(d_m^\pm=w_m^\pm/D_m\). In every finite section, the Fourier Gaussian for \(-b_mp_mp_{-m}/m\) is translated in its two independent complexified coordinates by

\[
\xi_m\longmapsto\xi_m+\frac{iNb_md_m^+}{m},
\qquad
\overline{\xi_m}\longmapsto\overline{\xi_m}+\frac{iNb_md_m^-}{m}.
\tag{43}
\]

These two translations are legitimate entire contour translations in the two real Gaussian coordinates. They need not be conjugate. The original source and all linear potentials are entire in these auxiliary coordinates.

Write

\[
T_N(d^+,d^-;\xi)=\int_{U(N)}
\exp\left[\sum_m\left\{
\frac{N(d_m^+p_m+d_m^-p_{-m})}{m}
+i(\xi_mp_m+\overline{\xi_m}p_{-m})\right\}\right]dU,
\]
\[
\mathcal R_N=T_N\exp\left[
-N^2\sum_m\frac{d_m^+d_m^-}{m}
-iN\sum_m(d_m^-\xi_m+d_m^+\overline{\xi_m})
+\sum_m m|\xi_m|^2\right].
\tag{44}
\]

The exact completed square gives

\[
\mathcal J_N
=G_\Lambda e^{N^2\sum_m w_m^+w_m^-/(mD_m)}
\int\mathcal R_N\,d\nu_c,
\quad
d\nu_c=\prod_m\frac{mc_m}{\pi}e^{-mc_m|\xi_m|^2}d^2\xi_m,
\quad c_m=1+b_m^{-1}.
\tag{45}
\]

All mode limits are legitimate. The linear series converge in a narrower analytic norm; the shifts have finite Gaussian square norm because \(b_m\) decays and \(w^\pm\) have the norm (40). The Gaussian comparison below supplies uniform integrability of the translated finite sections. This uses no original scalar contour deformation.

### Uniform comparison for the new slot domain

For the estimate only, decompose the two effective slots as

\[
r_m=\frac{d_m^++\overline{d_m^-}}2,
\qquad
h_m=\frac{d_m^+-\overline{d_m^-}}{2i}.
\tag{46}
\]

Then \(d_m^+=r_m+ih_m\) and \(d_m^-=\overline r_m+i\overline h_m\). For sufficiently small initial \(\varepsilon_0\), the real linear equilibrium density

\[
1+2\operatorname{Re}\sum_m r_me^{im\theta}
\]

is at least \(1/2\), uniformly on \(\|w^\pm\|_{\sigma,*}\le\varepsilon_0\). The finite-rank real-source Schur bound gives

\[
|T_N|\le\exp\left[N^2\sum_m|r_m|^2/m\right].
\]

Put \(\gamma_m=\operatorname{Re}(1/b_m)\) and \(u_m=h_m/(m\gamma_m)\). Completing the real square in (44)–(45) gives the exact measure comparison

\[
|\mathcal R_N\,d\nu_c|
\le B_\Lambda e^{N^2L(w)}d\mathbb P_{Nu,\gamma},
\]
\[
L(w)=\sum_m\frac{|h_m|^2}{m}\left(1+\frac1{\gamma_m}\right),
\qquad B_\Lambda=\prod_m\frac{|c_m|}{\gamma_m}<\infty.
\tag{47}
\]

Here \(\mathbb P_{Nu,\gamma}\) is the positive Gaussian of mean \(Nu_m\) and precision \(m\gamma_m\). Since \(|f_m|\le a_m/2\),

\[
\frac{2}{9a_m}\le\gamma_m\le\frac2{a_m},
\qquad |D_m|\ge1+a_m/2.
\]

Using \((1+9a/2)/(1+a/2)^2\le3\) and (46) yields the explicit new-domain bound

\[
\boxed{
L(w)\le\frac32\sum_m\frac{|w_m^+|^2+|w_m^-|^2}{m}
\le3\varepsilon^2.}
\tag{48}
\]

For the auxiliary norm \(\|u\|_{\sigma,\mathrm{aux}}^2=\sum_m m e^{2\sigma m}|u_m|^2\), the same inequalities give

\[
\|u\|_{\sigma,\mathrm{aux}}\le9\varepsilon.
\tag{49}
\]

On a narrower strip \(0<\sigma_0<\sigma\), the tails of (49) are uniformly exponentially small in the head length. The ball in (40) is compact in the analytic norms used for the Toeplitz contours on still narrower strips.

### Completion of the auxiliary region

The central varying-symbol Toeplitz estimate now applies uniformly for \(\|\xi\|_{\sigma_0,\mathrm{aux}}\le\eta N\), with fixed sufficiently small \(\eta>0\). Its positive-density margin is \(1/2\); the exact Borodin–Okounkov determinant therefore gives

\[
\mathcal R_N=1+O(e^{-c_1N})
\quad\text{throughout this central region.}
\tag{50}
\]

There is no circular choice of the remaining constants. First fix the initial \(\varepsilon_0\) and the central radius \(\eta\). Using (47)–(49) with \(\varepsilon_0\), choose a large outer radius and a finite head so that the complete Gaussian exterior and the region with a large tail but small head each have integrated bound \(e^{-c_2N^2}\). The geometric decay \(\mathfrak q e^{2\sigma_0}<1\) gives exactly the exponential-moment bounds needed for those choices.

On the remaining bounded macroscopic annulus, set \(y=\xi/N\). Its phase force is

\[
\int|W'|^2\frac{d\theta}{2\pi}
=2\sum_m|h_m+m y_m|^2.
\tag{51}
\]

At \(w^\pm=0\), the fixed nonzero head gives a strict uniform lower bound in (51). It persists after reducing \(\varepsilon\), because that head is finite and (46) tends uniformly to zero. The real equilibrium densities remain positive. The complete linear-source annulus theorem used in the earlier filtered calculation therefore supplies a uniform signed debit \(d_*>0\) on this compact family. Finally reduce \(\varepsilon\) again so that \(3\varepsilon^2<d_*/2\). By (47)–(48), the whole annulus is then bounded by

\[
\exp[-d_*N^2/2+O(N\log N)].
\tag{52}
\]

The normalized complex Gaussian in (45) has mass one and exponentially small mass outside the central region. Equations (47)–(52) consequently prove

\[
\int\mathcal R_N\,d\nu_c=1+O(e^{-cN}),
\]

which establishes (42) for both independent holomorphic slots. No auxiliary annulus, high source mode, or scalar contact has been omitted.

For the actual Gaussian frame, \(w=aZ\) satisfies

\[
\mathbb E\|w\|_{\sigma,*}^2
=N^{-2}\sum_m a_me^{2\sigma m}=O(N^{-2}).
\tag{53}
\]

Thus (42) directly evaluates a typical conditional field region. Integrating that region at quadratic precision is a further signed operation. The unstable reweighting (32)–(33) shows why the probability estimate (53) alone does not control its entire weighted complement or complete the original index.

## Consequence for completion

A compact uniformly positive family of the evaluated centers can be assembled into actual original-current packets. Equations (17)–(23) show precisely why such a packet does not finish the original gauge cycle at subquadratic normalization: an open family of more concentrated densities remains almost entirely in the complement. The exact all-mode probability frame (11) does resolve the cycle. Although its typical raw centers lie outside the old filtered theorem, the direct conditional theorem (42) now evaluates its whole fixed small analytic-source ball. The remaining issue is the complete weighted Gaussian complement, whose first nominal precision is already unstable at the witness.

Letting the positivity margin tend to zero with rank, continuing to a different center contour, or absorbing the Gaussian field into effective linear moments may still be useful. Each option requires a new uniform boundary or weighted-tail estimate. The existing fixed-margin, fixed-strength theorem supplies none of these estimates automatically. No full pressure or four-charge entropy conclusion is established by this frame obstruction alone.
