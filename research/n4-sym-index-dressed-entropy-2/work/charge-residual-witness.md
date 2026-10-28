# Zero charge residual in the retained phase

Date: 2026-10-28. Status: complete analytic obstruction to the charge-flow upper functional at transverse radius \(t=1/2\). This is not a coefficient lower bound or a resolution of the entropy proposition. No independent review was performed.

## Result

The remaining region of the [benchmark phase cover](phase-cover.md) contains an explicit physical phase and a strictly positive probability density for which

\[
\mathcal R_{1/2}=(3,3,0),
\qquad
\mathcal E_{1/2}>\frac{63}{32}.
\tag{1}
\]

Here \(\mathcal R_t\) and \(\mathcal E_t\) are the complete response and energy in [the charge-residual contour](contour-flow.md), equations (18)–(20). Consequently, for every admissible step,

\[
6\log2+V_{1/2,\eta}(3,3,0)
>6\log2+\frac{63}{32}
>\frac{\pi\sqrt{15}}2+\frac{109}{5600}.
\tag{2}
\]

The squared charge-residual penalty vanishes exactly on this witness. Its continuous transverse radial flow is stationary as well. Thus a uniform charge-residual gap on the full remaining phase region is impossible, and a sharper evaluation of this particular \(t=1/2\) upper functional cannot reach the gravitational target.

The same witness has a nonzero gauge imaginary force, with an explicit positive squared-force bound below. The charge and gauge conditions are therefore distinct here.

## Physical phase

Choose

\[
x=\frac{-7-24i}{25},\qquad
u=v=-\frac i2,\qquad
p=q=\frac{4+3i}{10}.
\tag{3}
\]

These satisfy \(|x|=1\), \(|u|=|v|=|p|=|q|=1/2\), and \(pq=xuv\). They are the pinned common-moment phase family at \(t=1/2\), but the probability density below differs from its degree-four witness.

Direct substitution gives

\[
f_1-1=\frac{32}{9}-\frac{8i}{3},
\qquad \mathcal E_1=\frac{32}{9}>\frac32.
\tag{4}
\]

Also \(|\sin(\arg x)|=24/25\). Thus this phase lies outside both \(|\arg x|\le1/6\) and the antipodal arc of width \(1/100\). It belongs to the interior of the retained region in the phase cover.

All boundary expressions here are finite-mode values of the limiting variational functional. The finite-rank index remains on \(x_N=e^{-\tau/N^2}x\); no original contour is put through a scalar pole.

## Positive finite-moment density

Let \(d\lambda=d\varphi/(2\pi)\) and

\[
w_5(\varphi)=\frac{|1+e^{i\varphi}|^{10}}{\binom{10}{5}}.
\]

Then \(\int w_5\,d\lambda=1\), and its nonzero positive Fourier moments are

\[
(z_1,z_2,z_3,z_4,z_5)
=\left(\frac56,\frac{10}{21},\frac5{28},\frac5{126},\frac1{252}\right).
\tag{5}
\]

Every moment after the fifth vanishes. In particular, the full scalar tail and every regular-source term after the fifth contribute exactly zero to its continuum energy and response. This is one actual positive measure, rather than independent choices of Fourier moments.

Write

\[
A_m=\frac{(1-x^m)(1-u^m)^2}{(1-p^m)^2},
\quad
a_m=-\operatorname{Re}A_m,
\quad
d_m=\operatorname{Re}\left[
A_m\left(\frac{u^m}{1-u^m}-\frac{p^m}{1-p^m}\right)\right].
\tag{6}
\]

With \(w_m=z_m^2\), define the rational numbers

\[
E=\sum_{m=1}^{5}\frac{w_m a_m}{m},
\qquad R=\sum_{m=1}^{5}w_m d_m.
\tag{7}
\]

At the balanced phase (3), the complete energy of \(w_5\,d\lambda\) is \(E\), and its complete transverse response is \((R,R,0)\). Indeed,

\[
D_u f_m=mA_m\left(\frac{u^m}{1-u^m}-\frac{q^m}{1-q^m}\right),
\]
\[
D_p f_m=mA_m\left(\frac{q^m}{1-q^m}-\frac{p^m}{1-p^m}\right)=0.
\tag{8}
\]

The \(u,v\) symmetry supplies the other equality. These derivatives impose \(q=xuv/p\) throughout.

## Rational certificate

The first four values in (6) are

| \(m\) | \(a_m\) | \(d_m\) |
| --- | --- | --- |
| 1 | \(32/9\) | \(128/27\) |
| 2 | \(-16000/5043\) | \(-294400/620289\) |
| 3 | \(-204512/962361\) | \(17611264/944076141\) |
| 4 | \(-159936000/388917841\) | \(544540057600/7669848742361\) |

For the fifth mode, \(|u^5|=|p^5|=1/32\), so

\[
|a_5|\le2\left(\frac{33}{31}\right)^2<3,
\qquad
|d_5|\le\frac{4\cdot33^2}{31^3}<\frac15.
\tag{9}
\]

Cross multiplication in the table gives

\[
a_2>-\frac{16}{5},\quad a_3>-\frac14,\quad a_4>-\frac12,
\]
\[
-\frac12<d_2<-\frac9{20},\qquad
0<d_3<\frac1{50},\qquad
0<d_4<\frac3{40}.
\]

Substitution of (5) now proves

\[
\begin{aligned}
E&>\frac{200}{81}-\frac{160}{441}-\frac{25}{9408}
-\frac{25}{127008}-\frac1{105840}
=\frac{21}{10}+\frac{293}{84672},\\
R&>\frac{800}{243}-\frac{50}{441}-\frac1{317520}
=\frac{25}{8}+\frac{7321}{136080},\\
R&<\frac{800}{243}-\frac5{49}+\frac1{1568}
+\frac5{42336}+\frac1{317520}
=\frac{16}{5}-\frac{8669}{952560}.
\end{aligned}
\tag{10}
\]

Every comparison is rational. The first four table entries follow directly from the Gaussian rational fugacities in (3); the fifth-mode estimate retains the entire remaining contribution. Decimal estimates and numerical optimization are not needed for these inequalities.

## Exact charge matching

Set

\[
\sigma=\sqrt{\frac3R}\in(0,1),\qquad
d\rho_*=\bigl(1-\sigma+\sigma w_5(\varphi)\bigr)d\lambda.
\tag{11}
\]

This is a strictly positive probability density. Every nonzero Fourier moment in (5) is multiplied by \(\sigma\), so all the quadratic moment functionals are multiplied by \(\sigma^2\). Therefore

\[
\mathcal R_{1/2}(\theta_*,\rho_*)=(3,3,0),
\qquad
\mathcal E_{1/2}(\theta_*,\rho_*)=
\frac{3E}{R}>\frac{63}{32}.
\tag{12}
\]

The elementary comparisons \(\log2>69/100\), \(\pi<22/7\), and \(\sqrt{15}<31/8\) give

\[
6\log2+\frac{3E}{R}
>\frac{4887}{800},
\qquad
\frac{\pi\sqrt{15}}2<\frac{341}{56},
\qquad
\frac{4887}{800}-\frac{341}{56}=\frac{109}{5600}.
\tag{13}
\]

For example, \(\log2>2(1/3+1/81)=56/81>69/100\) follows from its positive \(\operatorname{arctanh}\) series. This proves the separation in (2).

At this point the initial velocity of the continuous radial flow in [contour-flow.md](contour-flow.md), equation (13a), is exactly zero in the limiting common-measure problem. The vector field is smooth on the strict transverse chamber, so uniqueness makes its entire radial trajectory constant. Its exact path-integrated action loss is zero, not merely bounded below by zero.

At the finite scalar regulator, evaluation of the same continuum measure in the exact finite-rank upper functional gives response \((3,3,0)+O(N^{-2})\). This includes both the retained SU subtraction and the change of \(x\) to \(x_N\). The penalty has normalized size \(O(N^{-4})\), while the energy tends to (12). Thus the obstruction applies to the actual rank-uniform upper expression, rather than depending on an order-of-limits change. It does not assert that \(\rho_*\) itself is an empirical eigenvalue measure at every rank.

## Distinct gauge force

The complete imaginary gauge force of this finite-moment density, understood as the scalar Abel limit, is

\[
v_*(\varphi)=-2\sum_{m=1}^{5}
\operatorname{Im}f_m\,\sigma z_m\sin(m\varphi).
\tag{14}
\]

By (4), its first sine coefficient is \(40\sigma/9\), which is nonzero. Equation (10) gives

\[
\sigma^2>\frac{15}{16},\qquad
\sigma^2<\frac{24}{25}<\left(\frac{49}{50}\right)^2.
\]

Since the density in (11) is at least \(1-\sigma>1/50\), Fourier orthogonality implies

\[
\int v_*^2\,d\rho_*
\ge(1-\sigma)\int v_*^2\,d\lambda
>\frac1{50}\frac12\left(\frac{40\sigma}{9}\right)^2
>\frac5{27}.
\tag{15}
\]

The regular-source gauge force is nonzero as well: \(\operatorname{Im}g_1=-128/75\), so its first sine coefficient is \(128\sigma/45\). Neither statement supplies a legal gauge descent with a sufficient complete action decrease; the scalar contact and Haar costs in the gauge construction remain to be controlled.

The conclusion is limited to the \(t=1/2\) charge-flow functional and its stationary radial evolution. There is no broad radius optimization, signed-index lower bound, or noncancellation claim. The witness identifies a concrete configuration in the surviving phase region on which progress must use information beyond the transverse charge residual.
