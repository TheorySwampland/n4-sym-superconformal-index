# Exact positive-mass transport at the terminal equilibrium

Date: 2026-10-25. Batch 40. The exact terminal equilibrium from batch 39 has an analytic, injective positive-mass transport on the filled ellipse \(E_{1.005}\). Its angular derivative satisfies

\[
\boxed{\quad \operatorname{Re}\chi'(x)>0.4671457380,
\qquad |\chi'(x)|<2.639060173.\quad}
\tag{1}
\]

The complete physical product is free of noncoincidence divisors on the transported biellipse. A separate mixed-homotopy bound also permits deformation from the straight segment to this contour and transfers the exact force and Euler–Lagrange equation. This establishes terminal transport and a local parameter neighborhood; it does not certify transport along the entire batch-39 endpoint path or a real-Hessian crossing.

The [CDF script](finite-beta-terminal-cdf-40.py) and [certificate](finite-beta-terminal-cdf-40.json) check all 1,280 patches in 128-bit ball arithmetic. They reuse the [density reconstruction](finite-beta-terminal-density-bootstrap-40.md) and do not rerun the batch-39 equilibrium inverse or path cover. The [homotopy postprocessor](finite-beta-terminal-homotopy-40.py) uses the saved root enclosures to produce its [mixed-pair certificate](finite-beta-terminal-homotopy-40.json).

## Exact density input

Fix

\[
b=0.7444828430811031-0.7302720623697617i.
\tag{2}
\]

The [terminal equilibrium certificate](finite-beta-linear-endpoint-continuation-39.md) gives an exact normalized even density \(A_*\) and source \(g_*\). Its saved weighted error is initially on \(E_{1.08}\). The new force reconstruction uses the exact conditional equation to extend the density analytically and proves

\[
\|A_*-A^{\rm new}\|_{E_{1.11}}
<\varepsilon_A=0.000152021352,
\qquad A^{\rm new}(y)=\sum_{j=0}^{255}a_j^{\rm new}U_{2j}(y),
\quad a_0^{\rm new}=2.
\tag{3}
\]

The reconstruction is needed: merely extrapolating the old 128-coefficient polynomial would give a bound larger than \(0.03\) on this domain. Equation (3) includes the complete force, its infinite tails, the old inverse correction, and the measured residual-coefficient tail of the new reference.

## Normalized CDF equation

Define

\[
F_A(t)=\int_0^t\sin^2u\,A(\cos u)\,du=t^3G_A(t),
\qquad F_{\rm sc}(\phi)=\phi-\tfrac12\sin(2\phi)
=\phi^3G_{\rm sc}(\phi).
\tag{4}
\]

The removable values at zero are included. Solve

\[
f_A(q,\phi)=q^3G_A(q\phi)-G_{\rm sc}(\phi)=0,
\qquad \chi(\cos\phi)=b\cos(q\phi).
\tag{5}
\]

For the polynomial reference, its primitive is evaluated by the exact finite trigonometric sum. Near the endpoint, a degree-94 even Taylor polynomial is used on \(|t|\le1/32\), with remainder less than \(4.036\times10^{-68}\). This smaller endpoint disk accommodates the reconstructed density's frequencies through 512. Outside that disk, a centered sixth-order expansion in the shared \(\phi\) variable encloses the fixed-\(q\) residual without losing the cancellation between the two cumulative masses.

The half rectangle

\[
0\le\operatorname{Re}\phi\le\frac\pi2,
\qquad |\operatorname{Im}\phi|\le\log(1.005)
\tag{6}
\]

is covered by \(320\times4\) patches, inflated from half a mesh width to \(0.51\) of a mesh width. Each patch uses a fixed dyadic numerical center \(q_c\), a radius \(r_q=0.005\), and a fixed inverse \(\alpha\). All calculations that accept a patch use ball arithmetic; floating-point iteration supplies only its center.

The full Newton disks satisfy

\[
\exp\bigl(|\operatorname{Im}(q\phi)|\bigr)<1.106038764<1.11.
\tag{7}
\]

Thus every density value in a Newton disk and every primitive integration point \(\cos(sq\phi)\), \(0\le s\le1\), lies in the certified domain (3). The exact density perturbation obeys

\[
|\delta f|\le\frac{|q|^3\cosh^2H}{3}\varepsilon_A,
\qquad |\delta f_q|\le|q|^2\cosh^2H\varepsilon_A,
\quad H=|\operatorname{Im}(q\phi)|.
\tag{8}
\]

Adding these errors to the reference residual and contraction gives, on every patch,

\[
e_*+L_*r_q<r_q,
\qquad L_*<0.341801220,
\qquad |q_*-q_c|<0.001752103.
\tag{9}
\]

The actual interval maxima are stored in the certificate. The unperturbed residual is less than \(0.001409901\), and the reference contraction on doubled root disks is below \(0.463576601\).

## Gluing and endpoint descent

Neighboring dyadic centers have distance less than \(0.001978607\). Hence their center separation plus the uniform exact posterior radius in (9) is less than \(r_q\). On an overlap, the root from either patch lies in the other patch's uniqueness disk. The exact roots therefore glue to one holomorphic function on an open neighborhood of (6).

At the real midpoint \(\phi=\pi/2\), evenness and the exact normalization \(a_0=2\) give the exact root \(q=1\). The relevant root disks contain that value. Reflection extends the solution by

\[
\tau(\pi-\phi)=\pi-\tau(\phi),\qquad \tau=q\phi.
\tag{10}
\]

Near zero the equation in (5) is even in \(\phi\), and local uniqueness gives \(q(-\phi)=q(\phi)\). Consequently \(b\cos(q\phi)\) is analytic in \(\phi^2\), hence in \(x=\cos\phi\), across the endpoint \(x=1\). Reflection gives the same conclusion at \(x=-1\). This proves analyticity on a neighborhood of the **filled** ellipse, not just on its boundary.

## Exact derivative and positive mass

At each enclosed exact root, evaluate

\[
\chi'(x)=
\frac{2b\operatorname{sinc}\phi}
{q\,D_A(q\phi)},
\qquad
D_A(t)=\operatorname{sinc}(t)A(\cos t).
\tag{11}
\]

The reference denominator is its finite sinc sum. Its exact-density error is bounded directly by

\[
|D_{A_*}(t)-D_{A^{\rm new}}(t)|
\le\cosh(|\operatorname{Im}t|)\varepsilon_A.
\tag{12}
\]

This calculation needs no derivative of the unknown density. The resulting interval bounds prove (1) throughout the filled ellipse. Since the ellipse is convex,

\[
\operatorname{Re}\frac{\chi(x)-\chi(y)}{x-y}>0.4671457380
\tag{13}
\]

for distinct points; the diagonal value is \(\chi'\). Thus the map is injective and every divided difference is nonzero.

For real \(\phi\), equation (5) equates the exact cumulative mass to the real semicircle cumulative mass. Therefore \(\chi\) pushes

\[
\frac2\pi\sqrt{1-x^2}\,dx
\tag{14}
\]

to the exact complex density one-form on its curved contour, with positive mass parameter. The endpoints are \(\pm b\), and their nonzero analytic derivative preserves the regular square-root behavior.

## Complete pair domain

For every patch, the exact root enclosure gives an interval for \(\chi\). Reflection supplies the other half ellipse. Testing every ordered pair of image boxes gives the following conservative coordinate-distance lower bounds from the explicit noncoincidence divisors:

| Divisor | Certified angular distance |
| --- | ---: |
| \(\pm2\gamma\) | \(>0.6030155625\) |
| \(\pm b_v\) | \(>0.0099655421\) |
| \(\pm2b_v\) | \(>0.1772397629\) |

Here \(b_v=\gamma-i\beta\). The pair-box calculation converts ball endpoints to outward-rounded binary64 intervals and rounds every coordinate subtraction outward with `nextafter`. The maximum of the nonnegative real and imaginary coordinate separations is a lower bound for the complex modulus. This proof uses only directed coordinate inequalities; no sampled minimum is promoted to a domain claim.

All normalized image points lie in \(E_{1.11}\), so every pair difference lies in \(2bE_{1.11}\subset2bE_{1.45}\). The latter is the already certified complete smooth-product domain from [batch 39](finite-beta-endpoint-tube-39.md). Its remaining product factors are holomorphic and nonzero there, with a normally convergent infinite tail. The three displayed guards cover the six explicit shifted divisors. Equation (13) handles ordinary coincidence after its standard quadratic factor is removed.

Consequently the complete pulled-back regular pair kernel is holomorphic on a neighborhood of \(E_{1.005}^2\), with a consistently continued logarithm. Its real and imaginary Chebyshev operators are trace class. No sign or inverse margin of those operators is inferred from this domain statement.

## Straight-to-CDF deformation

The saved image boxes additionally prove

\[
\sup_{E_{1.005}}
\max\{|\operatorname{Im}x|,
|\operatorname{Im}(\chi(x)/b)|\}
<0.065706218115.
\tag{15}
\]

Define

\[
H_t(x)=(1-t)bx+t\chi(x),\qquad 0\le t\le1.
\tag{16}
\]

The normalized images remain in the convex ellipse \(E_{1.11}\). For **all** parameters \(t,s\in[0,1]\), the imaginary parts in (15) give

\[
\left|\operatorname{Im}\left(
\frac{a-H_t(x)+H_s(y)}b\right)\right|
>0.001958713077
\tag{17}
\]

for the nearest shifted divisor \(a=\pm b_v\); the other four margins are larger. In angular modulus, the nearest mixed-homotopy divisor distance exceeds \(0.002042658832\). Moreover

\[
\operatorname{Re}H_t'(x)
\ge\min\{\operatorname{Re}b,\inf\operatorname{Re}\chi'\}
>0.4671457380.
\tag{18}
\]

The entire homotopy is injective. The mixed guard, rather than just an endpoint contour test, permits deformation of each compact force integral while its target point moves. Separating the diagonal Cauchy term and applying its Plemelj continuation transfers the exact force identity to the new contour. Integrating along that connected contour gives the complex Euler–Lagrange identity.

All domain, inverse and derivative margins are strict. Together with the batch-39 analytic endpoint/regulator family, they persist on some common local complex neighborhood of \((b,\delta)=(b_1,0)\). This includes the original regulators \(\delta_N=\beta/N^2\) for sufficiently large rank. No numerical regulator radius or threshold rank is asserted.

The terminal source still satisfies the certified nonzero outer residual from batch 39. The present result establishes the exact positive-mass contour and its analytic complete kernel. The separate [Hessian witness](finite-beta-terminal-hessian-witness-40.md) now proves a bounded, trace-preserving direction with negative real energy second variation. A complex Schur gap, enlarged-core cap terms, and signed physical-cycle contributions remain unresolved.

Reproduce the new calculation with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-density-bootstrap-40.py
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-cdf-40.py
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-homotopy-40.py
~~~
