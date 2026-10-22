# Critical boundary of the complete binary ray

Date: 2026-10-22. This note analyzes the saddle geometry of the complete binary defect \(J_K\) from [the full center contour](finite-beta-center-poisson-contour.md). It keeps every binary factor and the Weyl phase.

Three exact facts identify the relevant mechanism. The joint radial and interior integrand has no ordinary interior critical point. Its radial derivative is a pinned-particle boundary integral and vanishes at every real half-integer. In the finite Gaussian expansion, each binary translate has the same critical action; its saddle enters the real clipped domain at an integer threshold between \(0\) and \(3(K-1)\).

These statements locate a boundary problem on the scale \(v=O(K)\). They do not prove a signed lower bound or a uniform leading asymptotic for the sum of its boundary contributions. All new deductions await independent review.

## Complete scaled source

Use

$$
Q_K(u)=K\sum_j u_j^2-\left(\sum_j u_j\right)^2,
\qquad
V_K(u)=\prod_{j<\ell}(2\sin\pi(u_j-u_\ell))^2.
$$

The exact defect is

$$
J_K(v)=\frac{v^{K-1}}{K!}
\int_{\Delta_{K-1}}
e^{i\pi v^2Q_K(y)}V_K(vy)
\prod_{j=1}^K
\left[1-e^{4\pi iv(Ky_j-1)}\right]dy.
\tag{1}
$$

Here \(\sum_jy_j=1\), \(y_j\ge0\), and \(dy=dy_1\cdots dy_{K-1}\). For \(K\ge2\), the complete bare strip is the absolutely convergent ray integral

$$
\mathcal Z_K=\int_0^{\infty e^{i\pi/4}}J_K(v)\,dv .
\tag{2}
$$

Set

$$
v=Kz,\qquad x_j=Ky_j-1,\qquad
\mathcal D_K=\{x_j\ge-1:\ \sum_jx_j=0\}.
$$

On the trace-zero hyperplane define

$$
\mathcal G_K(u)=
e^{i\pi K\sum_j u_j^2}V_K(u)
\prod_j(1-e^{4\pi iKu_j}).
$$

The exact scaled formula is

$$
\boxed{
J_K(Kz)=\frac{z^{K-1}}{K!}
\int_{\mathcal D_K}\mathcal G_K(zx)\,dx,
}
\tag{3}
$$

where \(dx=dx_1\cdots dx_{K-1}\) and \(x_K=-\sum_{j<K}x_j\).
The domain in (3) is independent of \(z\).

Since \(\sum_j u_j=0\), the full binary product has the identity

$$
\prod_j(1-e^{4\pi iKu_j})
=(-2i)^K\prod_j\sin(2\pi Ku_j).
\tag{4}
$$

In particular, (1) gives \(J_K(-v)=-J_K(v)\). This uses all binary factors; it does not select one population.

## Exact interior critical equation

Work away from zeros of the sine factors and choose any local logarithm of the nonzero integrand. Constrained variation of the \(x_j\)'s in (3) gives

$$
\boxed{
izx_j
+\frac1K\sum_{\ell\ne j}
\cot\!\left[\pi z(x_j-x_\ell)\right]
+\cot(2\pi Kzx_j)
=\Lambda,\qquad 1\le j\le K .
}
\tag{5}
$$

The common multiplier \(\Lambda\) enforces \(\sum_jx_j=0\). The final cotangent is the derivative of the complete binary factor; dropping it changes the critical equation.

There is an exact obstruction to using an ordinary interior saddle in both \(z\) and \(x\). Let
\(L(u)=\log\mathcal G_K(u)\), locally, and write \(d=K-1\).
The logarithm of the full joint integrand is

$$
d\log z+L(zx).
$$

At a constrained interior critical point in \(x\), all derivatives \(z\,\partial_{u_j}L\) equal a common multiplier. Therefore

$$
\sum_jx_j\partial_{u_j}L=0.
$$

The radial derivative at the same point is then

$$
\frac{\partial}{\partial z}
\left[d\log z+L(zx)\right]
=\frac dz\ne0.
\tag{6}
$$

Thus, for \(K\ge2\) and \(z\ne0\), no ordinary nonzero joint interior critical point exists. This is an exact homogeneity statement, not a large-\(K\) approximation. Boundary contact, zeros of the integrand, and changes of phase branch are not excluded by (6); those are precisely the places requiring further analysis.

## Exact pinned-particle current

For real \(v>0\), shift from the simplex coordinates to the trace-zero coordinates
\(u_j=v(y_j-1/K)\). Formula (1) becomes

$$
J_K(v)=\frac1{K!}
\int_{\mathbb R^K}
\delta\!\left(\sum_j u_j\right)
\prod_j\mathbf1_{\{u_j\ge-v/K\}}
\mathcal G_K(u)\,du.
\tag{7}
$$

Differentiating the moving faces supplies \(K\) identical terms, each with normal speed \(1/K\). They cancel exactly. Pin \(u_1=-v/K\), then translate all coordinates by \(v/K\). The pinned coordinate becomes zero, and the remaining coordinates are nonnegative with sum \(v\).

Both sides are entire, so the resulting identity holds for complex \(v\):

$$
\boxed{
\begin{aligned}
J_K'(v)
={}&\frac{v^{K-2}}{K!}
\int_{\Delta_{K-2}}
e^{i\pi Q_K(w)}V_K(w)
\prod_{j=1}^K
\left[1-e^{4\pi i(Kw_j-v)}\right]d\eta,\\
&w_1=0,\qquad w_j=v\eta_j\ (j\ge2),\qquad
\sum_{j=2}^K\eta_j=1 .
\end{aligned}
}
\tag{8}
$$

The measure is \(d\eta_2\cdots d\eta_{K-1}\), and an empty simplex integral has its usual value for \(K=2\).
The pinned factor in (8) is \(1-e^{-4\pi iv}\). Consequently

$$
\boxed{
J_K'(v)=(1-e^{-4\pi iv})\,\mathcal A_K(v),
\qquad
\mathcal A_K\ \text{entire},
}
\tag{9}
$$

$$
\boxed{
J_K'(m/2)=0,\qquad m\in\mathbb Z .
}
\tag{10}
$$

The critical values \(J_K(m/2)\) are not evaluated by (10), and no phase sector for them follows from this identity.

The high-order zero at the origin and the Gaussian decay on the ray established in the companion note justify integration by parts:

$$
\boxed{
\mathcal Z_K
=-\int_0^{\infty e^{i\pi/4}}vJ_K'(v)\,dv .
}
\tag{11}
$$

This retains the complete binary source in a rank-\((K-1)\) pinned-particle integral. It identifies the actual boundary that replaces a nonexistent joint interior saddle.

## Force condition at a first contact

To state the boundary saddle without discarding its measure factor, rescale the pinned integral by \(v=Kz\). Its coordinates satisfy

$$
x_1=-1,\qquad x_j\ge-1\ (j\ge2),\qquad
\sum_{j=2}^Kx_j=1.
$$

The \(z\)-dependent integrand in (11), apart from a constant, is
\(z^{K-1}\mathcal G_K(zx)\).
Put \(p_j=\partial_{u_j}\log\mathcal G_K(u)\).
At an interior saddle of the remaining face coordinates,
\(p_j=p_{\rm bulk}\) for \(j\ge2\). The radial equation is exactly

$$
\boxed{
p_1-p_{\rm bulk}=\frac{K-1}{z}.
}
\tag{12}
$$

Indeed,
\(\sum_jx_jp_j=-p_1+p_{\rm bulk}\), since the remaining \(x_j\)'s sum to one.
The right side of (12) comes from the measure factor and must be retained in a finite-\(K\) saddle calculation.
Additional contacts or sine zeros require their own local treatment; (12) does not assume they are absent in the full integral.

## Finite Gaussian critical-point inventory

There is a separate exact way to organize the oscillatory components. Expanding the binary polynomial before any estimate gives

$$
\mathcal G_K(u)
=\sum_{\eta\in\{0,1\}^K}
(-1)^{|\eta|}
e^{i\pi K\|u+2\eta^\circ\|^2}
V_K(u+2\eta^\circ),
\qquad
\eta^\circ=\eta-\frac{|\eta|}{K}\mathbf1 .
\tag{13}
$$

The equality uses both the period of the vector factor and
\(e^{4\pi i|\eta|(K-|\eta|)}=1\).
Next expand the vector factor into its finite Weyl sum. Its frequency vectors are

$$
n=\sigma\rho-\tau\rho,\qquad
\rho=(0,\ldots,K-1),\qquad
\sigma,\tau\in S_K .
$$

For a fixed \((n,\eta)\), the Gaussian critical point is

$$
\boxed{
u_*=-a,\qquad
a=\frac nK+2\eta^\circ.
}
\tag{14}
$$

Its critical phase and Hessian satisfy

$$
\boxed{
e^{-i\pi K\|a\|^2}
=e^{-i\pi\|n\|^2/K},
\qquad
\nabla^2(i\pi K\|u+a\|^2)=2\pi iK\,I
\quad\text{on }\sum_j u_j=0.
}
\tag{15}
$$

To check the first identity,
\(K\|a\|^2=\|n\|^2/K+4n\cdot\eta+4r(K-r)\), \(r=|\eta|\); the latter two terms are multiples of four integers. Thus the binary translates have identical critical action for a fixed Weyl vector, including the exact phase, while retaining the alternating coefficients \((-1)^r\).

On the real radial domain in (7), the point (14) first satisfies all hard-wall inequalities at

$$
\boxed{
T_{n,\eta}
=K\max_j a_j
=\max_j\{n_j+2K\eta_j-2r\}.
}
\tag{16}
$$

These thresholds obey

$$
\boxed{
T_{n,\eta}\in\mathbb Z,
\qquad
0\le T_{n,\eta}\le3(K-1).
}
\tag{17}
$$

The lower bound follows from \(\sum_ja_j=0\); the upper bound uses
\(|n_j|\le K-1\), and for a selected coordinate in a nontrivial binary population, \(r\ge1\).
The cases \(r=0,K\) have the smaller upper bound \(K-1\).

The quadratic normal scale around an individual component saddle is
\(\Delta u=O(K^{-1/2})\). Hence its hard-wall transition scale in the radial parameter is \(\Delta v=O(\sqrt K)\).
All component saddle thresholds therefore lie in a linear-in-\(K\) band, with a square-root transition scale.

These are critical points of the Gaussian components of the exact finite expansion. They must not be confused with critical points of the unexpanded logarithm in (5). There are at most \(2^K(K!)^2=e^{O(K\log K)}\) component labels, and all their critical phases in (15) have modulus one. Nevertheless, the binary sum cancels exactly after full completion. Its clipped weights and their relative phases still have to be summed; replacing them by independent positive saddle weights would destroy the mechanism.

## Controlled binary branch away from its Stokes layer

For any trace-zero configuration \(u\), put
\(\eta_j=1\) when \(\operatorname{Im}u_j<0\), and zero otherwise.
If all \(|\operatorname{Im}u_j|\ge\delta>0\), the exact binary product can be factored as

$$
\prod_j(1-e^{4\pi iKu_j})
=(-1)^{|\eta|}
e^{4\pi iK\sum_j\eta_j u_j}
\prod_j(1-\varepsilon_j),
\qquad
|\varepsilon_j|\le e^{-4\pi K\delta}.
\tag{18}
$$

In particular, the relative error in replacing the final product by one is at most
\(\exp[Kq/(1-q)]-1\), \(q=e^{-4\pi K\delta}\).
The corresponding force satisfies

$$
\left|
\cot(2\pi Ku_j)+i\,\operatorname{sgn}(\operatorname{Im}u_j)
\right|
\le\frac{2q}{1-q}.
\tag{19}
$$

These are uniform estimates only under the displayed distance condition. A full saddle argument must establish how many particles lie in the Stokes layer near \(\operatorname{Im}u=0\), where the binary zeros have microscopic spacing. Equations (18)–(19) cannot supply that fact themselves.

For example, on a real \(x\)-contour and \(\operatorname{Im}z>0\), the formal leading complex action associated with (18) is

$$
\begin{aligned}
\mathcal S_z[\varrho]
={}&i\pi z^2\int x^2\,d\varrho(x)
+\iint\log[2\sin\pi z(x-y)]\,d\varrho(x)d\varrho(y)\\
&+4\pi iz\int_{x<0}x\,d\varrho(x),
\end{aligned}
\tag{20}
$$

subject to mass one, mean zero, and the hard wall \(x\ge-1\).
Its branch choices, the Stokes layer, and the actual complex contour are part of the saddle problem. Maximizing the real part of (20) on real densities is not a signed lower-bound argument.

## A deterministic diagnostic of the fixed ray

Direct Gauss–Legendre integration of the complete two-dimensional simplex in (1) at \(K=3\), with 64 and 96 nodes in each Duffy coordinate, gives the following stable rounded diagnostics on \(v=3\mu e^{i\pi/4}\):

| \(\mu=t/K\) | \(\log|J_3(v)|\) | \(\arg J_3(v)\) |
|---:|---:|---:|
| \(0.25\) | \(4.954990\) | \(0.006843\) |
| \(0.50\) | \(14.840999\) | \(-0.466115\) |
| \(0.75\) | \(18.092265\) | \(1.027693\) |
| \(1.00\) | \(21.784886\) | \(-2.054781\) |

All binary factors were multiplied before integration. These are exploratory quadrature values, not interval certificates or a large-\(K\) asymptotic. They show why the positive Gaussian factor on this ray does not by itself give a mild-phase integrand.

As a normalization check for the new boundary formula, at \(K=3\), \(v=0.8+0.1i\), direct finite differences of the same complete integral agree with (8), with relative errors \(2.21\times10^{-7}\) and \(5.54\times10^{-8}\) when the difference step is halved from \(10^{-4}\) to \(5\times10^{-5}\). This is the expected second-order difference scaling; it is not used to prove (8).

## Remaining signed problem

The exact geometry places ordinary Gaussian component entries in the integer-level band (17), while (6) and (8) show that the full radial problem is controlled by boundary and branch structure. The half-integer stationary grid (10) does not determine the signs or phases of its critical values. A uniform sum of the clipped Gaussian contributions, or a boundary saddle analysis preserving their alternating coefficients, is still required for a lower bound on (2).

The complete physical \(h/v\) source is not inserted in this note. Its analytic continuation and poles differ from the entire bare source, so neither these remote ray contours nor the resulting saddle equations can be transferred to it without a separate argument.
