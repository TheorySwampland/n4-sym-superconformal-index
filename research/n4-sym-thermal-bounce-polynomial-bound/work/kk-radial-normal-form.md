# Completed KK radial equation in the bounce scaling region

The four functions in [kk-lower-kernel.md](kk-lower-kernel.md) determine the full radial equation at the first protected eight-derivative action order. Their inclusion changes the fixed-temperature optical primitive and gives a nonzero leading core perturbation even at zero spatial momentum. The calculation supplies an actual probe-dependent matching equation; it does not solve its interior completion or bound the exact continued correlator.

All formulas use the horizon-regular, equation-of-motion-reduced field convention of that note. A characteristic extracted after this field reduction is a convention-dependent perturbative datum. No invariant finite-coupling bounce location is assigned to it.

## Complete radial coefficient

Set the horizon and AdS radii to one, with $w=r^{-4}$ and $F=r^2-r^{-2}$. The Lorentzian radial equation is

\[
-(P\phi')'+Q\phi=\omega^2W\phi,
\tag{1}
\]

where, through the displayed effective order,

\[
P=r^3F(1+\gamma a),\qquad W=\frac{r^3}{F}(1+\gamma b),
\]

\[
Q=r^3\left[\frac{k^2}{r^2}-3
+\gamma\left(c\frac{k^2}{r^2}+d-48w^2\frac{k^4}{r^4}\right)\right],
\tag{2}
\]

\[
\boxed{\begin{aligned}
a&=-75w-165w^2+501w^3,\\
b&=75w+129w^2+27w^3,\\
c&=1014w^2-1720w^3,\\
d&=-4050w^2+3816w^3+\frac{135}{4}w^4.
\end{aligned}}
\tag{3}
\]

The symbols $P,Q,W$ here denote radial coefficients; they do not denote the local momentum invariant of the principal-vertex note. The frequency is the dimensionless horizon frequency. Conversion to physical temperature is made below.

## Liouville reduction

Define the optical coordinate $x$ and transformed field by

\[
\frac{dx}{dr}=\sqrt{\frac WP}=\frac1F(1+\gamma A),\qquad
\psi=(PW)^{1/4}\phi=r^{3/2}(1+\gamma h)\phi,
\tag{4}
\]

\[
A=75w+147w^2-237w^3,\qquad h=-9w^2+132w^3.
\tag{5}
\]

Branches in (4) are transported from the exterior. The result is $-\psi_{xx}+V\psi=\omega^2\psi$, with

\[
V=V_0+\gamma V_1+O(\gamma^2),\qquad
V_0=k^2(1-r^{-4})+\frac34r^2+\frac{3}{2r^2}-\frac9{4r^6},
\tag{6}
\]

\[
\boxed{\begin{aligned}
V_1={}&\frac{9(r^4-1)}{4r^{18}}
\left(50r^{12}-1812r^8+5436r^4-6063\right)\\
&-\frac{(r^4-1)k^2}{r^{16}}
\left(75r^8-885r^4+1747\right)
-48\frac{(r^4-1)k^4}{r^{14}}.
\end{aligned}}
\tag{7}
\]

Here $V(r)$ is expressed parametrically in the corrected coordinate $x(r)$. Holding the uncorrected coordinate fixed instead requires an additional coordinate expansion; simply retaining (7) and dropping the correction in (4) would be inconsistent.

For a direct derivation, let $D=F\partial_r$, $L=3F/(2r)$ and $V_{\mathrm{fr},0}=DL+L^2$. Expanding $Q/W+(PW)^{-1/4}\partial_x^2(PW)^{1/4}$ gives

\[
\begin{aligned}
V_1={}&F\left[\frac{k^2}{r^2}(c-b)+d+3b
-48w^2\frac{k^4}{r^4}\right]\\
&+D^2h+2L\,Dh-(DA)L-2A V_{\mathrm{fr},0},
\end{aligned}
\tag{8}
\]

which yields (7). The factor $r^4-1$ in every term also keeps the potential regular and vanishing at each unperturbed horizon root, in this formal order.

## Fixed-temperature optical primitive

Let $r_h$ be restored temporarily, so $T=r_h(1+15\gamma)/\pi$. The thermal coordinate is $u=x/(r_h\beta)$ when $x$ is the dimensionless coordinate in (4). Anchoring it to zero at the boundary gives

\[
\frac{du}{dr}=\frac1\pi\left[\frac1F+\gamma\frac{15+A}{F}\right],
\qquad
\frac{15+A}{F}=237r^{-10}+90r^{-6}+15r^{-2},
\tag{9}
\]

\[
\boxed{u(r)=u_0(r)-\frac\gamma\pi
\left[\frac{79}{3r^9}+\frac{18}{r^5}+\frac{15}{r}\right]+O(\gamma^2).}
\tag{10}
\]

The direct two-derivative terms change the ninth-order primitive coefficient from the background-only $55/3$ in [thermal-optical-core.md](thermal-optical-core.md) to $79/3$. The additional numerator is $(d_t-d_r)/2=72w^2(1-w)$, so it adds $72r^{-10}$ to (9). The fixed-temperature correction still has no logarithmic horizon residue.

The expansion is not uniform at $r=0$. Its leading ratio to $u_0(r)-u_0(0)=-r^3/(3\pi)+O(r^7)$ is $79\gamma/r^{12}$. Thus the same matching powers $r\sim\gamma^{1/12}$ and $|\delta u|\sim\gamma^{1/4}$ follow, while the coefficient changes. Equation (10) cannot be evaluated at the singular endpoint to define a bounce-time shift.

## Correlated core equation

Use a fixed transported cube root and put

\[
r=\omega^{-1/3}y,\qquad k=\kappa\omega^{1/3},\qquad
\Gamma=\gamma\omega^4.
\tag{11}
\]

In the formal large-frequency limit at fixed nonzero $y,\kappa$, through first order in $\Gamma$,

\[
\boxed{\xi=\omega[x(r)-x_0(0)]
=-\frac13\left(y^3+79\Gamma y^{-9}\right)+o(1),}
\tag{12}
\]

\[
\psi\ \propto\ y^{3/2}(1+132\Gamma y^{-12})\phi,
\]

\[
\boxed{\frac V{\omega^2}
=-\frac9{4y^6}-\frac{\kappa^2}{y^4}
+\Gamma\left[\frac{48\kappa^4}{y^{14}}
+\frac{1747\kappa^2}{y^{16}}+\frac{54567}{4y^{18}}\right]+o(1).}
\tag{13}
\]

The coordinate reference in (12) is the classical endpoint value, not an asserted endpoint of the corrected solution. An analytic constant from temperature conversion is subleading in this correlated limit.

For an equivalent equation without a frequency-dependent optical coordinate, expand (1) directly in $y$. The original scalar satisfies

\[
\boxed{\begin{aligned}
0={}&\phi_{yy}+\left(\frac1y-\frac{6012\Gamma}{y^{13}}\right)\phi_y\\
&+\left[y^4+\kappa^2+\Gamma\left(
-\frac{474}{y^8}-\frac{48\kappa^4}{y^{10}}
-\frac{2221\kappa^2}{y^{12}}+\frac{135}{4y^{14}}\right)\right]\phi.
\end{aligned}}
\tag{14}
\]

The error notation in (12)–(14) refers only to terms subleading in frequency at the displayed effective order. It does not bound omitted effective-action orders. In particular, these equations supply a perturbative outer core expansion where $|\Gamma|/|y|^{12}\ll1$. Treating the truncated equation at finite $\Gamma$ all the way to $y=0$ would impose an uncontrolled interior completion.

## Canonical Stokes variable

For comparison with the classical connection problem in [recent-continuation-reference.md](recent-continuation-reference.md), set $q=y^2$ and

\[
\chi=\sqrt q\left(1+\frac{501}{2}\Gamma q^{-6}\right)\phi.
\tag{15}
\]

Removing the first derivative in (14) gives

\[
\chi_{qq}+\left[\frac14\left(q+\frac{\kappa^2}{q}+\frac1{q^2}\right)
+\Gamma\,\delta\mathcal Q(q,\kappa)\right]\chi=0,
\tag{16}
\]

\[
\boxed{\delta\mathcal Q
=-\frac{237}{2q^5}-\frac{12\kappa^4}{q^6}
-\frac{2221\kappa^2}{4q^7}-\frac{144153}{16q^8}.}
\tag{17}
\]

The fields $\chi$ and $\psi$ remove first derivatives in different coordinates and must not be identified. Formula (17) is the supplied first-order deformation for a contour-defined variation of the inherited classical Stokes coefficient. Its stronger pole at zero requires keeping that contour and perturbative interpretation; a small-frequency-order truncation is not an exact singularity boundary condition.

## Scope and reproduction

The $\kappa^4$ term in (13) reproduces the previously computed principal vertex. The other two terms show explicitly why its zero at $\kappa=0$ did not imply a zero full core perturbation. At tree level $\Gamma=\zeta(3)\omega^4/(8\lambda^{3/2})$, so all three terms enter at the same candidate scale $\omega\sim\lambda^{3/8}$; along $\lambda_N=\sqrt N$, this is $N^{3/16}$. The protected coefficient's loop and instanton hierarchy remains as recorded in [kk-principal-bounce-scaling.md](kk-principal-bounce-scaling.md).

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/kk-radial-normal-form.py`. The exact calculation derives (7), verifies (9)–(10), extracts the core directly from the original Sturm–Liouville equation, derives (17), and checks that the Liouville core transforms back to (14). These are algebraic checks of the new reduction, not a separate review of the input effective-action coefficients.

Neither the sign of the displayed potential on a real ray nor its onset fixes amplification on the prescribed complex continuation. A resummed core response, its exterior matching, the full spatial-momentum integral, and a continued remainder uniform along the finite-rank sequence remain necessary for the original proposition.
