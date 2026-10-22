# First negative-slit boundary anchor

Date: 2026-10-22. A deterministic Sturm shooting calculation constructs the first negative-slit boundary point from [the proved boundary spectrum](complex-gap-negative-modulus-boundary-spectrum.md). On the lower \(m\)-lip its marked character is \(\chi_2=(3,1,2)\).

The anchor is

$$
\boxed{
\begin{aligned}
m_0&=-1.3768107919978818526697787675986937975062
\times10^{-9},\\
h_0&=-0.02346242171219268306143183762863300006992649.
\end{aligned}}
\tag{1}
$$

The corresponding logarithmic interval length is

$$
L_0=20.403496033974280260608808697492436846016109038\ldots.
\tag{2}
$$

The [script](complex_gap_boundary_anchor.py) and [full data](complex-gap-boundary-anchor.json) retain both precision runs, the deterministic bracket, residuals, and node diagnostics. Their agreement supports at least 45 significant digits numerically. The additional digits in the 90-digit run are working-precision output; these computations are not interval-arithmetic enclosures.

## Exact shooting coordinate

Write \(m=-\mu\), \(h=-r\), with \(\mu,r>0\). The short matching problem is

$$
-((t+\mu)v')'
=r\frac{v}{t(1-t)},\qquad v(0)=v(1)=0.
\tag{3}
$$

Normalize \((t+\mu)v'(0)=1\), and set

$$
L=\log(1+1/\mu),\qquad
t=\mu(e^s-1),\qquad 0<s<L.
\tag{4}
$$

Then the flux is \(v_s\), and the equation becomes

$$
v_{ss}+rW_L(s)v=0,
\qquad
W_L(s)=
\frac{1-e^{-L}}{(1-e^{-s})(1-e^{s-L})}.
\tag{5}
$$

The weight is exactly symmetric under \(s\mapsto L-s\). The first Dirichlet eigenfunction is positive and symmetric. Its matching condition is therefore

$$
v_s(L/2)=0,\qquad v(s)>0\quad(0<s\le L/2).
\tag{6}
$$

This avoids integration through the second singular endpoint. In physical coordinates the matching point is

$$
t_{\rm mid}=\sqrt{\mu(1+\mu)}-\mu.
\tag{7}
$$

The implementation starts at \(t=\mu/4\) using the analytic Frobenius series in \(z=t/\mu\). With \(v(z)=\sum a_jz^j\), \(a_0=0,a_1=1\), its exact recurrence is

$$
n(n+1)a_{n+1}
=-\bigl[(1-\mu)n^2+\mu n+r\bigr]a_n
+\mu(n-1)^2a_{n-1},
\qquad n\ge1.
\tag{8}
$$

It then continues the polynomial-coefficient equation

$$
t(1-t)(t+\mu)v''+t(1-t)v'+rv=0
\tag{9}
$$

by local Taylor series, carrying \((v,(t+\mu)v')\). At center \(c\), the coordinate \((t-c)/(c+\mu)\) keeps the coefficient scale bounded. The two runs use geometric steps \(\Delta t\le c/2\) and \(\Delta t\le0.35c\), respectively.

## Canonical trace-three condition

For each \(\mu\), the unique positive radius is determined by

$$
r(\mu)\Delta_{-\mu}(-r(\mu))^2
=\kappa,\qquad
\kappa=\frac1{4\pi^2}.
\tag{10}
$$

Its proved bracket is

$$
\left[\frac{\operatorname{arsinh}(1/2)}{\pi}\right]^2
<r(\mu)<\kappa.
\tag{11}
$$

The determinant is evaluated from analytic endpoint columns, without integrating a logarithmically divergent component to its opposite endpoint. In the exact coordinate \(t=-\mu x\), the canonical right-pair system is

$$
Y_x=\frac{V}{x(1+\mu x)},\qquad
V_x=\frac{rY}{1-x}.
\tag{12}
$$

The \(D\)-column is normalized to \((1,0)^{\mathsf T}\) at \(x=0\), and the \(C\)-column to \((0,1)^{\mathsf T}\) at \(x=1\). Their convergent Frobenius series are matched at \(x=1/2\) in the first run and at \(x=0.4\) in the second. The canonical value is

$$
\Delta=Y_DV_C-Y_CV_D.
\tag{13}
$$

The first boundary point is the common zero of the midpoint flux (6) and the trace-three residual (10). Thus the calculation solves the actual normalized target conditions rather than an arbitrary Sturm eigenvalue.

## Deterministic bracket and spectral index

The scan starts at

$$
\mu=\frac{\kappa}{2},\qquad
L=\log(1+2/\kappa).
\tag{14}
$$

The proved bound \(\lambda_1(\mu)\ge2\mu>r(\mu)\) places this start before the first crossing. Increasing \(L\) in exact unit increments yields the first sign bracket

$$
\boxed{
20.38148692916799848520576558183867
<L_0<
21.38148692916799848520576558183867.}
\tag{15}
$$

The midpoint flux is approximately \(0.00162498234881926808\) at the left end and \(-0.0721397863877138649\) at the right end.

Node counting uses the continuous Prüfer angle

$$
\vartheta=\arg\bigl(v_s+i\sqrt r\,v\bigr),
\qquad
\vartheta_s
=\sqrt r\bigl(\cos^2\vartheta+W_L\sin^2\vartheta\bigr)>0.
\tag{16}
$$

All scan points have zero nodes before the midpoint. At the refined zero, \(\vartheta(L/2)=\pi/2\). The finer run's maximum recorded phase increment is below \(0.046\) radians; the initial regular branch is positive. Symmetric reflection therefore gives a positive Dirichlet eigenfunction with no interior node, selecting \(\lambda_1\). The proved strict monotonicity of \(\lambda_1(\mu)/r(\mu)\) makes its crossing unique.

## Precision and residual

| Quantity | First run | Refined run |
|---|---:|---:|
| Decimal working precision | 55 | 90 |
| Taylor degree for the Dirichlet shot | 260 | 400 |
| Geometric step fraction | \(0.5\) | \(0.35\) |
| Right-pair matching point | \(0.5\) | \(0.4\) |
| Midpoint flux residual | \(1.82\times10^{-47}\) | \(2.20\times10^{-79}\) |
| \(r\Delta^2-\kappa\) | \(-6.49\times10^{-49}\) | \(-7.85\times10^{-81}\) |
| Midpoint Prüfer-angle error | \(-1.89\times10^{-47}\) | \(-2.28\times10^{-79}\) |

The stored outputs differ by \(2.04\times10^{-48}\) relatively in \(\mu\), by \(5.03\times10^{-49}\) absolutely in \(h\), and by \(2.37\times10^{-46}\) in \(L\). These comparisons include rounding of the stored lower-precision strings. The final eight-term Taylor indicators are much smaller than the root residuals. They are diagnostics, not rigorous truncation enclosures.

## Lower-lip normalization

The first-mode symmetry also fixes the unsquared sign. With unit initial flux, the reflected eigenfunction has terminal flux \(-1\). In the first-order system this says \(f_D(1)=-f_B(1)\), hence \(R/C=1\). Therefore

$$
R=C=
-1.0390434605868289781828282838283975868419985111559314866\ldots.
\tag{17}
$$

The lower-lip reflected marking gives

$$
S=-2\pi i hCR=\frac{i}{2\pi}.
\tag{18}
$$

Equations (17)–(18) use the exact determinant and reflection identities; \(C\) and \(S\) were not independently evaluated by complex contour integration. They imply \(R+2\pi iCS=0\), selecting the lower-lip character \((3,1,2)\).

For this lip,

$$
q_0=\frac{1+i\sqrt{\mu_1}}{1-i\sqrt{\mu_1}}
\approx
0.99999999724637841979545220336432486249
+0.00007421080213032779088762459637217706\,i.
\tag{19}
$$

This is a boundary anchor for directed continuation. It is not an interior target or a certified physical saddle.

## Reproduction

From the repository root:

    uv run research/n4-sym-index-dressed-entropy/work/complex_gap_boundary_anchor.py \
        --output research/n4-sym-index-dressed-entropy/work/complex-gap-boundary-anchor.json

The script declares its sole dependency, mpmath 1.3.0, in inline metadata. It uses no random seeds or random starting points.
