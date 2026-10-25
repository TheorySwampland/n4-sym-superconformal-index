# Native Dini inversion and continuum Newton on the physical contour

Date: 2026-10-25. The mixed logarithmic forcing space can be defined directly on the exact complex coarse contour. Its Cauchy inverse has the same parity-resolved seam jets as the straightened problem, for arbitrary forcing in that space. Reflection also preserves the paired nonlinear kernel estimate. Together with the [native mass-space range theorem](finite-beta-native-contour-mass-inverse-41.md), this gives a fixed-stage continuum implicit-function theorem on the actual physical contour without analytically continuing the forcing.

The coordinate used near a seam is a regular physical projection. It is not the mass coordinate, whose derivative vanishes there. The result concerns continuum response and does not supply a uniform mixed-norm estimate for particle mesh rows, microscopic remainder patterns, or a discrete Newton step. The new deductions await separate independent review.

## A regular reflected physical chart

Translate a seam to zero. The [rotated projection bound](finite-beta-seam-clearance-optical-scale-35.md) gives a physical coordinate

\[
x=\operatorname{Re}(e^{i\pi/4}z),
\qquad z=\zeta(x),
\qquad \zeta(-x)=-\zeta(x).
\tag{1}
\]

After restricting to a fixed small seam neighborhood, the chart is regular and has

\[
\begin{gathered}
c_M|x-y|\le|\zeta(x)-\zeta(y)|\le C_M|x-y|,\\
c_M|x+y|\le|\zeta(x)+\zeta(y)|\le C_M|x+y|,\\
0<c_M\le|\zeta'(x)|\le C_M,
\qquad \zeta'(-x)=\zeta'(x).
\end{gathered}
\tag{2}
\]

The lower chord inequalities follow already by taking the projection in (1); the upper inequalities use its bounded slope. The projection bound is a positive fraction of arclength speed, not merely a positive mass derivative. Indeed, the established inequalities
\(\operatorname{Re}(e^{-i\pi/4}\rho)\ge1/3+M^{-1}L_-/8\) and \(|\rho|\le4+M^{-1}L_-\) bound that fraction below by a fixed positive constant.

Put \(L_r=1+\log(\delta/r)\). The logarithmic density and its differentiated endpoint bounds give, for each fixed finite derivative order,

\[
|\rho(\zeta(x))|\asymp_M L_{|x|},
\qquad
|D_z^k\rho(\zeta(x))|\le C_{M,k}|x|^{-k}
\quad(k\ge1),
\tag{3}
\]

with harmless weaker logarithmic terms absorbed on the fixed neighborhood. They also give uniform smooth bounds on the rescaled charts

\[
\zeta_r(s)=\frac{\zeta(rs)}r,
\qquad 1/4\le|s|\le4.
\tag{4}
\]

For example, put \(w=e^{-i\pi/4}\rho\). The positive projection parametrization gives the explicit derivative \(\zeta'=e^{-i\pi/4}\overline w/\operatorname{Re}w\), with \(\operatorname{Re}w\asymp_M L\). Differentiating this ratio using (3) proves \(|\zeta''(x)|\le C_M/(|x|L_{|x|})\). Further derivatives yield bounded fixed-order norms in (4). Only uniform rescaled \(C^{2,\alpha}\) control is needed below. The exact reflection of the coarse law gives

\[
\rho(\zeta(-x))=\rho(\zeta(x)).
\tag{5}
\]

Thus both the chart derivative and density are even. The physical mass element in this chart is

\[
dt=\mu(x)\,dx,
\qquad
\mu(x)=\rho(\zeta(x))\zeta'(x),
\tag{6}
\]

where \(\mu\) is real positive, even, and comparable to \(L_{|x|}\). On an annulus of radius \(r\), its size is \(O_M(L_r)\) and its scaled Hölder seminorm is \(O_M(1)\), using (3) and the derivative bound following (4).

## Native forcing and jet norm

Fix \(0<\alpha<1\). For a function pulled back by (1), use the same annular norms as in the [mixed Dini note](finite-beta-seam-dini-forcing-space-40.md):

\[
\|g\|_{\mathcal A_{p,q}^{\alpha}}
=\sup_{0<|x|<\delta}L_{|x|}^p|g(x)|
+\sup_{0<r<\delta/4}L_r^q r^\alpha
\max_\pm[g]_{C^\alpha(A_r^\pm)}.
\tag{7}
\]

Take \(A_r^+=[r/2,2r]\) and \(A_r^-=-A_r^+\). A native force \(f\) belongs to \(Y_\Gamma\) if it has finite one-sided limits at each seam, the remainder after subtracting them belongs to \(\mathcal A_{2,2}^\alpha\), and its restriction to the compact bulk belongs to ordinary physical \(C^\alpha\). This is a two-point norm. In particular its vanishing seam remainder obeys

\[
|g(x)-g(y)|\le C\|g\|_{\mathcal A_{2,2}^\alpha}L_{|x-y|}^{-2}.
\tag{8}
\]

No holomorphic extension of \(f\) is included in the definition. The physical coordinate (1) makes (8) equivalent, up to fixed constants, to the corresponding modulus in physical chord distance.

The displacement jet has the native form

\[
u(z)=U_j+\kappa_j(z-z_j)
+D_j\frac{z-z_j}{\rho(z)}+w_j(z).
\tag{9}
\]

Pull back the complex tangential derivative \(D_zw_j\) to the chart and split it into even and odd parts. Require

\[
\boxed{
(D_zw_j)_e\in\mathcal A_{2,3}^\alpha,
\qquad
(D_zw_j)_o\in\mathcal A_{3,3}^\alpha.
}
\tag{10}
\]

The coefficients in (9) are shared by the two sides. Include ordinary \(C^{1,\alpha}\) norms on fixed bulk patches and the full native force-graph norm \(\|\mathcal L_Mu\|_{Y_\Gamma}\). This defines the native graph space \(X_\Gamma\), on the trace-zero section. In particular its small balls have small physical relative strain, by (2), (9), and (10).

## Native parity estimate for the Cauchy operator

Let \(g_e,g_o\) be even and odd vanishing remainders in a seam chart. The local rational part of the native cotangent Cauchy operator is

\[
\mathsf H_\Gamma g(\zeta(x))
=\frac1\pi\operatorname{PV}\int
\frac{\zeta'(y)g(y)}{\zeta(x)-\zeta(y)}\,dy
+\text{regular term}.
\tag{11}
\]

Pairing the signs of \(y\), its even-input kernel is exactly

\[
\frac{2\zeta(x)}\pi\operatorname{PV}\int_0^\delta
\frac{\zeta'(y)g_e(y)}{\zeta(x)^2-\zeta(y)^2}\,dy.
\tag{12}
\]

For odd input, the endpoint value exists for \(\beta>1\), and subtracting it gives exactly

\[
\frac{2\zeta(x)^2}\pi\operatorname{PV}\int_0^\delta
\frac{\zeta'(y)g_o(y)}
{\zeta(y)[\zeta(x)^2-\zeta(y)^2]}\,dy.
\tag{13}
\]

The two-sided reflection has therefore preserved the cancellation itself, not merely a modulus estimate on an unrelated real kernel. From (2), the factors in these denominators have the same size as \((x-y)(x+y)\). Splitting into \(y<x/2\), \(y\asymp x\), and \(y>2x\) gives the same radial bounds as on the straight circle. In (13), the inner part costs
\(\int_0^x L_y^{-\beta}dy/y=O(L_x^{1-\beta})\); all other pieces cost \(O(L_x^{-\beta})\).

The annular Hölder estimate is also native. On a comparable annulus, rescale by (4). Its Cauchy kernel equals the ordinary \((s-t)^{-1}\) kernel plus a uniformly controlled regular divided difference. Subtracting the input value at the evaluation point gives the usual \(C^\alpha\) singular-integral bound. The two separated pieces have derivative at most \(C_Mr^{-1}L_r^{-\beta}\). Their two-point differences therefore have the correct scaled Hölder bound.

Consequently

\[
\boxed{
\begin{aligned}
g_e\in\mathcal A_{\beta,\beta}^\alpha
&\Longrightarrow
\mathsf H_\Gamma g_e\in\mathcal A_{\beta,\beta}^\alpha,
\\
g_o\in\mathcal A_{\beta,\beta}^\alpha
&\Longrightarrow
\mathsf H_\Gamma g_o-(\mathsf H_\Gamma g_o)(z_j)
\in\mathcal A_{\beta-1,\beta}^\alpha.
\end{aligned}
}
\tag{14}
\]

The respective outputs are odd and even for the reflected local part. Regular global contributions are handled by their Taylor constant and derivative. All constants are finite at the fixed stage and independent of the annular radius.

## Arbitrary native Dini forcing has the required inverse jet

Let \(f\in Y_\Gamma\) satisfy \(\int f\,dt=0\). It is bounded and hence belongs to mass \(L^2\). The [native range theorem](finite-beta-native-contour-mass-inverse-41.md) supplies its unique weak solution, with

\[
q=\rho u=q_0[U]+r,
\qquad r\in W^{1,2}(\Gamma),
\qquad
D_zr=\frac1{2\pi}\mathsf H_\Gamma(f-\mathcal E q).
\tag{15}
\]

The complete source \(\mathcal E q\) is piecewise analytic in the physical position, with a controlled norm from the mass-space inverse. After subtracting its one-sided seam constants it belongs to \(Y_\Gamma\). Equation (14) therefore applies to (15).

The explicit force jump produces the native seam logarithm. Subtracting the corresponding \(\kappa_j(z-z_j)\rho(z)\) from \(q-U_j\rho\), and then subtracting its common regular coefficient \(D_j(z-z_j)\), leaves a flux derivative with even part in \(\mathcal A_{1,2}^\alpha\) and odd part in \(\mathcal A_{2,2}^\alpha\). This uses the native logarithm basis and finite-part condition from the range theorem; a real logarithm is not substituted for it.

Integrating along the physical arc and dividing by the even density yields (9)–(10). The key averaging identity remains valid on the arc:

\[
\frac1z\int_0^z v_e(w)\,dw
=v_e(z)+O(L_{|z|}^{-2})
\quad\text{when }v_e\in\mathcal A_{1,2}^\alpha.
\tag{16}
\]

Subtract the endpoint value inside the integral and use the annular seminorm; (2) bounds each geometric subarc by its radius. The dyadic subarc lengths form a convergent geometric sum. Multiplication by \(1/\rho\) adds one logarithmic power, and its annular variation adds a further power. This proves the even estimate in (10). The odd component has amplitude and local variation \(L^{-2}\), and division by \(\rho\) gives the third power in both.

Ordinary Cauchy Hölder estimates on compact bulk arcs complete the global bound:

\[
\boxed{
\|\mathcal R_M f\|_{X_\Gamma}
\le C_{M,\alpha}\|f\|_{Y_\Gamma},
\qquad
f\in Y_\Gamma,\quad \int f\,dt=0.
}
\tag{17}
\]

Here \(\mathcal R_M\) is the native inverse, not the straightened resolvent. Taking its range with the indicated jet and force-graph norm gives a Banach displacement space, because that norm is equivalent to \(\|\mathcal L_Mu\|_{Y_\Gamma}\) on the range.

## Native nonlinear pairing

The local singular part of the material nonlinear remainder is

\[
Q_\Gamma(u)(x)
=\operatorname{PV}\int
\frac{\mu(y)}{\zeta(x)-\zeta(y)}
R\!\left(
\frac{u(\zeta(x))-u(\zeta(y))}
{\zeta(x)-\zeta(y)}\right)dy,
\qquad R(s)=\frac{s^2}{1+s}.
\tag{18}
\]

This is the actual physical kernel and actual mass element (6). The [continuum logarithmic quadratic proof](finite-beta-continuum-logarithmic-quadratic-40.md) extends directly, with the following native identities and estimates making the change explicit.

First remove the common translation and the affine part, and write \(v=Dz/\rho+w\). The quotient

\[
m(x)=\frac{v(\zeta(x))}{\zeta(x)}=h(x)+k(x)
\tag{19}
\]

has even \(h\) and odd \(k\). For a jet of norm at most \(\varepsilon\), (9)–(10), (16), and the density bounds give

\[
\begin{gathered}
|h(x)|\le C_M\varepsilon/L_x,
\qquad |x h'(x)|\le C_M\varepsilon/L_x^2,\\
|k(x)|+|xk'(x)|\le C_M\varepsilon/L_x^3,\\
p(x):=D_zv(\zeta(x)),
\qquad |p(x)-m(x)|\le C_M\varepsilon/L_x^2,
\qquad r^\alpha[p]_{C^\alpha(A_r^\pm)}
\le C_M\varepsilon/L_r^2.
\end{gathered}
\tag{20}
\]

Thus the radial difference gain
\(|h(y)-h(x)|\le C_M\varepsilon\log(y/x)/(L_xL_y)\)
is unchanged. The identity for the acoustic divided difference is also exact over complex coordinates:

\[
s_v(x,y)
=m(y)+\frac{\zeta(x)[m(x)-m(y)]}{\zeta(x)-\zeta(y)}.
\tag{21}
\]

Subtract \(R(p(x))\) times the base rational force from (18). That base force belongs to \(Y_\Gamma\): exact coarse stationarity expresses the full cotangent force as a bounded piecewise analytic source function, while its difference from the localized rational part is regular near this seam. On the comparable annulus, the rescaled chart (4) and (20) give the same local Hölder cancellation as in the real-chart proof. The density factor has size \(L_r\), the coefficient \(R'\) has size \(\varepsilon/L_r\), and the derivative oscillation has size \(\varepsilon/L_r^2\). Their product is \(\varepsilon^2/L_r^2\), including the annular \(C^\alpha\) seminorm.

For \(|y|\ge4|x|\), the leading kernel is

\[
-\frac{\mu(y)}{\zeta(y)}
\bigl[R(m(y))-R(p(x))\bigr].
\tag{22}
\]

Since \(\mu\) is even and \(\zeta\) is odd, the \(R(p(x))\) term cancels exactly in the reflected pair. The remaining asymmetric part has size

\[
\left|\frac{\mu(y)}{\zeta(y)}
\bigl[R(h(y)+k(y))-R(h(y)-k(y))\bigr]\right|
\le\frac{C_M\varepsilon^2}{|y|L_y^3}.
\tag{23}
\]

Its inner tail is \(O_M(\varepsilon^2/L_x^2)\). The error in replacing the exact kernel by (22) is bounded by

\[
C_M\varepsilon^2\frac{|x|}{|y|^2}
\left[
\frac{1+\log(|y|/|x|)}{L_xL_y}+L_y^{-3}
\right].
\tag{24}
\]

This follows from (21), the radial difference gain, and (2). The integral is \(O_M(\varepsilon^2/L_x^2)\). For its annular Hölder bound, hold \(p(x)\) temporarily fixed. Differentiation in the physical chart introduces only the bounded factor \(\zeta'(x)\); the remaining derivative is \(O_M(\varepsilon^2/(rL_r^2))\). The separate variation of \(p(x)\) uses its annular seminorm in (20), multiplied by the same bounded reciprocal integral as in the straight proof. This gives \(r^\alpha[Q_\Gamma]_{C^\alpha(A_r^\pm)}\le C_M\varepsilon^2/L_r^2\).

The affine reduction is exact for this physical rational kernel as well:

\[
F_\Gamma(\kappa z+v)
=(1+\kappa)^{-1}F_\Gamma\bigl(v/(1+\kappa)\bigr).
\tag{25}
\]

Hence its cross term is a bounded coefficient times the known linear response, controlled by the graph norm. No complex tangent is rotated out of the operator, and no affine scaling identity is asserted for the full cotangent kernel. The difference between cotangent and its local rational pole, separated interactions, and every complete smooth-source term have piecewise Lipschitz quadratic difference bounds for a small Lipschitz displacement; they belong to \(Y_\Gamma\).

Polarizing these same paired identities proves the native bound

\[
\boxed{
\|Q_\Gamma(u)-Q_\Gamma(v)\|_{Y_\Gamma}
\le C_{M,\alpha}
\bigl(\|u\|_{X_\Gamma}+\|v\|_{X_\Gamma}\bigr)
\|u-v\|_{X_\Gamma}
}
\tag{26}
\]

on a sufficiently small geometric ball. This is a genuine two-point norm estimate on the physical contour, not a one-point logarithmic decay statement.

## Physical continuum implicit-function theorem

Let \(F_M(u)\) be the complete material coarse force after displacing each original mass point by \(u\), with its mass and color label transported together. The exact contour has \(F_M(0)=0\), its derivative is \(\mathcal L_M\), and its nonlinear remainder satisfies (26). Pairwise oddness gives

\[
\int F_M(u)\,dt=0,
\qquad
\int Q_\Gamma(u)\,dt=0
\tag{27}
\]

on the trace-zero domain. Thus the map

\[
u\longmapsto\mathcal R_M\bigl(g-Q_\Gamma(u)\bigr)
\tag{28}
\]

preserves the compatible graph space. Equations (17) and (26) make it a contraction on a ball of radius \(2C_{M,\alpha}\|g\|_{Y_\Gamma}\), after choosing a fixed-stage smallness threshold and preserving the contour chord and source tube.

Consequently there is \(\eta_{M,\alpha}>0\) such that

\[
\boxed{
g\in Y_\Gamma,
\quad \int g\,dt=0,
\quad \|g\|_{Y_\Gamma}<\eta_{M,\alpha}
\quad\Longrightarrow\quad
\exists!\ u\text{ in the stated small trace-zero }X_\Gamma\text{ ball},
\quad F_M(u)=g.
}
\tag{29}
\]

The force \(g\) can be any function in the native mixed space. It need not have an analytic continuation between the physical contour and the real circle. This removes that continuum forcing-transfer limitation, at a fixed stage and with the complete original source retained.

No numerical threshold or stage-uniform bound is claimed. More importantly, the theorem does not identify the residual of a finite particle array with a small element of \(Y_\Gamma\), nor does it control discrete phase offsets or the first rows outside an exact seam block in that norm. Those remain the actual discrete tasks before finite-rank criticality can follow.
