# Certified endpoint response and scalar border at the terminal equilibrium

Date: 2026-10-25. Batch 41. The exact terminal conditional equilibrium has a nonzero endpoint response and an invertible fixed-source Jacobian in the endpoint-density chart. A single local calculation, reusing the existing infinite-dimensional inverse, proves

\[
|g'(b)|>1.05175786,
\qquad
\|J_{g}^{-1}\|<18.504222436.
\tag{1}
\]

The same response gives the even outer Gaussian Schur curvature

\[
\operatorname{Re}\left(\frac2{c_1}-2\frac{\mu_1'(b)}{g'(b)}\right)
>0.5753045663.
\tag{2}
\]

This is the Schur complement for the symmetric outer source, not the Schur coefficient of the inner real soft direction. The [complex-Hessian bridge](finite-beta-terminal-complex-hessian-41.md) explains how (1) also excludes a kernel of the exact **even** complex fluctuation Hessian. The separate [odd Ward reduction](finite-beta-terminal-odd-ward-41.md) now establishes the odd sector, the trace restriction, and the trace-constrained antisymmetric outer Schur coefficient. The [finite-head construction](finite-beta-finite-head-descending-core-41.md) uses these nondegeneracy results to construct descending local cores without requiring the particular rank-one real-gap criterion of batch 38.

The [response calculation](finite-beta-terminal-response-41.py) and [certificate](finite-beta-terminal-response-41.json) take 13.48 seconds on one numerical thread. The [border postprocessor](finite-beta-terminal-response-border-41.py) and [certificate](finite-beta-terminal-response-border-41.json) use only those saved enclosures. No endpoint path, CDF cover, homotopy, or Hessian quadrature is rerun.

## Endpoint chart

The fixed endpoint and coefficient radius are

\[
b=0.7444828430811031-0.7302720623697617i,
\qquad \rho=1.08.
\tag{3}
\]

Write the normalized even density as \(A(x)=2+\sum_{j\ge1}a_jU_{2j}(x)\). Following the [endpoint-linear construction](finite-beta-linear-endpoint-continuation-39.md), use

\[
z_0=-b^2g,
\qquad z_j=\rho^{2j}a_j\quad(j\ge1),
\qquad \|z\|_X=|z_0|+\sum_{j\ge1}|z_j|.
\tag{4}
\]

The output norm for an odd Chebyshev series \(f=\sum_{j\ge0}f_jT_{2j+1}\) is \(\|f\|_Y=\sum_{j\ge0}\rho^{2j}|f_j|\). In these coordinates the complete conditional force is

\[
F(b,z)=h(b)+L(b)z,
\quad h=2(T_1+K_0),
\quad S_b(x)=\frac{\sin(bx)}b,
\]

\[
L(b)z=z_0S_b+
\sum_{j\ge1}\rho^{-2j}z_j(T_{2j+1}+K_j).
\tag{5}
\]

Here \(K_j\) is the complete compact force column, including the six shifted Cauchy poles, all extracted product factors, and the convergent Fourier remainder. The normalization \(a_0=2\) is exact.

The saved [terminal inverse](finite-beta-linear-endpoint-terminal-point-39.json) gives

\[
\|L^{-1}\|_{Y\to X}<3.376142195,
\qquad \|z-z^{\rm ref}\|_X<\eta=2.092943859\times10^{-9}.
\tag{6}
\]

The family is holomorphic near this endpoint. With a prime denoting complex differentiation in \(b\),

\[
v=z'(b)=-L^{-1}F_b(b,z),
\qquad
g'=-\frac{v_0}{b^2}+\frac{2z_0}{b^3}.
\tag{7}
\]

This derivative is with respect to the endpoint itself, not the earlier numerical continuation parameter \(s\).

## Response enclosure

The calculation evaluates \(F_b(b,z^{\rm ref})\) and the first 128 operator columns on the same 1,024-point ellipse transform and 160-node semicircle quadrature used by the saved terminal inverse. It retains 384 output coefficients. A midpoint finite solve supplies \(v^{\rm ref}\); its acceptance uses the exact residual

\[
Lv^{\rm ref}+F_b(b,z)
=Lv^{\rm ref}+F_b(b,z^{\rm ref})+L'(z-z^{\rm ref}).
\tag{8}
\]

All coefficient, quadrature and infinite product errors are retained. The 0.005 endpoint disk already certified in batch 39 bounds derivative errors by Cauchy's estimate. The new raw operator derivative bound is

\[
\|L'\|_{X\to Y}<13.471499982.
\tag{9}
\]

The residual contributions are:

| Contribution | Upper bound |
| --- | ---: |
| Represented response residual | \(5.101776211\times10^{-7}\) |
| Representation error in \(F_b(z^{\rm ref})\) | \(2.987413277\times10^{-9}\) |
| Representation error in \(Lv^{\rm ref}\) | \(4.913448928\times10^{-11}\) |
| Unknown-equilibrium term \(\|L'\|\eta\) | \(2.819509316\times10^{-8}\) |
| Complete residual | \(5.414092621\times10^{-7}\) |

Multiplying by the existing inverse bound proves

\[
\|v-v^{\rm ref}\|_X<1.827874655\times10^{-6}.
\tag{10}
\]

No new inverse test is needed. In particular, the large-mode input tail is controlled by the previously proved infinite operator inverse rather than discarded from (8).

The first moment is

\[
\mu_1(b)=\frac1\pi\int_{-1}^1
\cos(bx)\sqrt{1-x^2}A(x)\,dx
=\sum_{j\ge0}a_j\frac{(-1)^j(2j+1)J_{2j+1}(b)}b.
\tag{11}
\]

Differentiate the entire Bessel series and the coefficients in (11). Each Bessel value uses a finite Taylor series with a geometric remainder. Orthogonality gives

\[
\frac1\pi\int_{-1}^1|U_{2j}(x)|\sqrt{1-x^2}\,dx\le\frac12.
\tag{12}
\]

Consequently both the moment functional and its explicit endpoint derivative, restricted to the weighted density coordinates, have norm at most \(\cosh(|\operatorname{Im}b|)/(2\rho^2)\). Combining (6), (10) and the series error yields

\[
\begin{aligned}
g'&=-1.0140338509688029-0.2791671598041276i+e_g,
&|e_g|&<1.684414664\times10^{-6},\\
\mu_1'&=-0.0137035688783287+0.2016358131016814i+e_\mu,
&|e_\mu|&<1.003086736\times10^{-6}.
\end{aligned}
\tag{13}
\]

The machine-readable complex balls enclose the corresponding error disks. In particular, \(g'\ne0\), so \(g\) is a local holomorphic coordinate on this exact equilibrium branch.

## Fixed-source border

Return from \((b,z_0,z_d)\) to the fixed-source chart \((b,z_d)\), where \(z_d=(z_j)_{j\ge1}\). At fixed \(g\), \(\partial_bz_0=2z_0/b\), so

\[
J_g(u,w)=q\,u+L(0,w),
\qquad q=F_b+\frac{2z_0}bL e_0.
\tag{14}
\]

Using (7),

\[
L^{-1}q=-v+\frac{2z_0}be_0
=\begin{pmatrix}b^2g'\\-v_d\end{pmatrix}.
\tag{15}
\]

Thus the endpoint column replaces the source column by an exact rank-one border. For \(r=L^{-1}f\), the inverse is explicitly

\[
u=\frac{r_0}{b^2g'},
\qquad w=r_d+v_d\frac{r_0}{b^2g'}.
\tag{16}
\]

This proves the equivalence

\[
J_g\text{ is invertible}\quad\Longleftrightarrow\quad g'(b)\ne0,
\tag{17}
\]

given the already proved inverse of \(L\). The norm on its input is \(|u|+\|w\|_1\), and its output uses \(Y\). Since

\[
|b^2g'|>1.1438412853,
\qquad \|v_d\|_1<5.269254182,
\tag{18}
\]

equation (16) gives the explicit bound in (1):

\[
\|J_g^{-1}\|
\le\|L^{-1}\|
\max\left\{1,\frac{1+\|v_d\|_1}{|b^2g'|}\right\}
<18.504222436.
\tag{19}
\]

This is a bound in a density/endpoint coefficient chart. It is not an asserted bound of 18.51 for the complex logarithmic-energy Hessian on \(\ell^2\).

## Outer residual border

Define the outer stationarity residual

\[
R(b)=g(b)-c_1\mu_1(b),
\qquad
R_b=g'-c_1\mu_1'.
\tag{20}
\]

The certificate gives

\[
\left|R_b\right|>1.1697706682,
\qquad
\frac{dR}{dg}=1-c_1\frac{\mu_1'}{g'}
\simeq0.8648+0.69936i,
\]

\[
\left|\frac{dR}{dg}\right|>1.11220058,
\qquad
\operatorname{Re}\frac{dR}{dg}>0.8648091954.
\tag{21}
\]

These also invert the joint map \((b,z)\mapsto(F,R)\). Indeed, let \(R_z\) denote its fixed-endpoint coefficient functional. Then

\[
\dot z=L^{-1}f+v\dot b,
\qquad
\dot b=\frac{r-R_zL^{-1}f}{R_b}.
\tag{22}
\]

The explicit bounds \(\|R_z\|<2.031937617\) and \(\|v\|_X<12.471930646\) imply

\[
\|D(F,R)^{-1}\|<82.382167069
\tag{23}
\]

with the sum norm on \(Y\oplus\mathbb C\) and on \(\mathbb C\oplus X\). This is a local inverse around the **nonzero** terminal residual. The [earlier residual certificate](finite-beta-linear-endpoint-terminal-39.json) proves \(|R|>0.0848871572\); equations (21)--(23) do not establish a solution of \(R=0\).

## Gaussian meaning

Let \(\Phi(g)\) be the local holomorphic conditional action evaluated at its exact even equilibrium. The Euler–Lagrange equation and normalization give \(\Phi'(g)=2\mu_1(g)\). The negative effective action for the symmetric outer source is

\[
\mathcal E_{\rm out}(g)=\frac{g^2}{c_1}-\Phi(g),
\qquad
\mathcal E_{\rm out}''(g)=\frac2{c_1}-2\frac{\mu_1'}{g'}.
\tag{24}
\]

The interval enclosure is approximately \(0.57531+0.17060i\), with the strictly positive real lower bound in (2).

To identify the corresponding operator, write \(f(x)=\cos\chi(x)=\sum f_kT_k(x)\) on the terminal mass contour and let \(\ell_k=\sqrt{k}f_k/2\). In the logarithmic-energy coordinate \(y_k=2\nu[T_k]/\sqrt{k}\), the complex conditional Hessian is \(H=I-D_R-iD_I\). Once the [even inverse bridge](finite-beta-terminal-complex-hessian-41.md) is used,

\[
\frac{d\mu_1}{dg}=2\ell^TH_{\rm even}^{-1}\ell,
\qquad
\mathcal E_{\rm out}''
=\frac2{c_1}-4\ell^TH_{\rm even}^{-1}\ell.
\tag{25}
\]

The last expression is the Schur complement of the even density block in

\[
\begin{pmatrix}
2/c_1&-2\ell^T\\
-2\ell&H_{\rm even}
\end{pmatrix}.
\tag{26}
\]

The transpose is complex bilinear, not a Hermitian adjoint. The vector \(\ell\) is generally complex and is not the real unstable direction from batch 40. Therefore (25) does not determine the inner soft-direction scalar \((v^TH^{-1}v)^{-1}\), its real part, or positivity of the real complement \(v^\perp\). That particular shear is unnecessary for the more general [finite-head descending contour](finite-beta-finite-head-descending-core-41.md). The odd conditional sector and antisymmetric outer source use the separate primitive and Ward argument in the [odd-sector note](finite-beta-terminal-odd-ward-41.md).

All response and inverse margins are strict, so they persist in some local endpoint/regulator neighborhood. The original \(\delta_N=\beta/N^2\) is included for all sufficiently large ranks after continuation; no explicit threshold is claimed. The nonzero outer residual and the physical-cycle incidence problem remain unchanged.

Reproduce the new local certificate with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-response-41.py
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-response-border-41.py
~~~
