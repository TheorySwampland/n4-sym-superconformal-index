# Holomorphic collective shear at finite rank

Date: 2026-10-25. Batch 38. A scalar holomorphic flow, evaluated at a configuration-dependent time of order \(N^{-1}\), gives a concrete finite-rank realization of a rank-one Gaussian shear. Its full Jacobian factors into the ordinary one-particle flow Jacobian and one explicit scalar factor. On a moderate-fluctuation tube, the map is injective, collision preserving, and invertible by a scalar contraction. These statements concern the actual \(N\)-particle coordinates, rather than only their limiting Gaussian statistics.

The construction does not connect a truncated tube to the full original integration cycle or bound its boundary current. It requires a fixed analytic core with positive noncoincidence-divisor clearance. The [triangular obstruction](finite-beta-triangular-analytic-obstruction-37.md) prevents using one fixed such core all the way to the vector-zero boundary.

## Normalization

Let

\[
d\mu(x)=\frac2\pi\sqrt{1-x^2}\,dx,
\qquad
f_k(x)=\frac{2T_k(x)}{\sqrt k},\quad k\ge1,
\tag{1}
\]

and put

\[
f_v=\sum_{k\ge1}v_kf_k,
\qquad
h=h_u=\sum_{k\ge1}\frac{u_kU_{k-1}}{2\sqrt k}.
\tag{2}
\]

The sums may be finite. More generally, assume that they and the derivatives used below converge uniformly on a fixed complex neighborhood of the core. A bare \(\ell^2\) bound on \(u,v\) does not imply this holomorphy assumption.

Since \(f_k'=2\sqrt k\,U_{k-1}\) and \(\mu[U_jU_l]=\delta_{jl}\),

\[
\mu[f_k'h]=u_k,
\qquad
\mu[f_v'h]=v^Tu.
\tag{3}
\]

Here the pairing is bilinear, without conjugation. Assume

\[
v^Tu=0.
\tag{4}
\]

For a configuration \(X=(x_1,\ldots,x_N)\), define

\[
L_a(X)=\sum_{i=1}^Na(x_i)-N\mu[a],
\qquad
\ell(X)=L_{f_v}(X),\qquad w=f_v'h.
\tag{5}
\]

In particular \(\mu[w]=0\), so \(L_w(X)=\sum_iw(x_i)\). Centering in (5) is necessary: not every \(f_k\) has zero semicircle mean.

## Scalar flow and collective map

Let \(\phi_t\) be the holomorphic local flow

\[
\partial_t\phi_t(z)=h(\phi_t(z)),\qquad \phi_0(z)=z.
\tag{6}
\]

Fix a compact interval \(I\) containing \([-1,1]\), and two nested convex complex neighborhoods \(D_0\Subset D_1\) of \(I\). Assume \(h,f_v\), and the test functions below are holomorphic on a neighborhood of \(\overline D_1\). Their indicated uniform norms and the distance from \(\overline D_0\) to \(\partial D_1\) determine constants independent of \(N\).

For a fixed bounded complex shear parameter \(s\), set

\[
\boxed{\quad
t_s(X)=\frac{s\ell(X)}N,
\qquad
\Psi_s(X)_i=\phi_{t_s(X)}(x_i).
\quad}
\tag{7}
\]

Take initial configurations in \(D_0^N\) satisfying

\[
|\ell(X)|\le R,\qquad |L_w(X)|\le R,
\tag{8}
\]

where \(R\ge1\). There is a constant \(c>0\), depending only on the preceding analytic data and the bound on \(|s|\), such that (7) is defined whenever \(R/N<c\). Along the homotopy \(\Psi_{rs}\), \(0\le r\le1\),

\[
\max_i|\Psi_{rs}(X)_i-x_i|\le C\frac RN.
\tag{9}
\]

This follows directly by solving (6) for \(|t|\le|s|R/N\) inside \(D_1\). The map is permutation equivariant and holomorphic on an open neighborhood of each such tube.

## Exact Jacobian

Write \(Y=\Psi_s(X)\), \(t=t_s(X)\), and \(D=\operatorname{diag}(\phi_t'(x_i))\). Differentiating (7) gives the rank-one update

\[
D_X\Psi_s=D+h(Y)(\nabla t)^T,
\qquad
\nabla t=\frac sN\bigl(f_v'(x_i)\bigr)_{i=1}^N.
\tag{10}
\]

The autonomous scalar flow obeys

\[
\phi_t'(z)h(z)=h(\phi_t(z)),
\tag{11}
\]

including at zeros of \(h\), by uniqueness for the linear variational equation. The determinant lemma therefore yields the exact identity

\[
\boxed{\quad
\det D_X\Psi_s
=\left[\prod_{i=1}^N\phi_t'(x_i)\right]
\left[1+\frac sN\sum_{i=1}^Nf_v'(x_i)h(x_i)\right]
=\left[\prod_i\phi_t'(x_i)\right]
\left[1+\frac sNL_w(X)\right].
\quad}
\tag{12}
\]

The last factor is nonzero if \(|s|R/N<1\). For \(|s|R/N\le1/2\), its logarithm on the branch issuing from \(s=0\) obeys

\[
\left|\log\left(1+\frac sNL_w(X)\right)\right|
\le2|s|\frac RN.
\tag{13}
\]

The product in (12) need not be close to one: its logarithm can be of order \(R\). It must be combined with the transformed interaction and one-body terms, rather than omitted on the basis of the limiting Gaussian determinant \(\det(I+suv^T)=1\).

## Collision and divisor preservation

For a common scalar time \(t\), two solutions of (6) satisfy

\[
\phi_t(x)-\phi_t(y)
=(x-y)Q_t(x,y),
\]

\[
Q_t(x,y)=\exp\left[
t\int_0^1 h[\phi_{rt}(x),\phi_{rt}(y)]\,dr
\right],
\qquad
h[z,z']=\frac{h(z)-h(z')}{z-z'}.
\tag{14}
\]

The divided difference extends holomorphically to the diagonal. Convexity of \(D_1\) bounds its modulus by \(\sup_{D_1}|h'|\). Consequently \(Q_t\) is holomorphic and nonzero, with

\[
e^{-C|t|}\le|Q_t(x,y)|\le e^{C|t|}.
\tag{15}
\]

Although \(t\) depends on the whole configuration in (7), the same \(t\) is used for every coordinate. Therefore

\[
\boxed{\quad
\Psi_s(X)_i-\Psi_s(X)_j
=(x_i-x_j)Q_{t_s(X)}(x_i,x_j).
\quad}
\tag{16}
\]

No new collision occurs, and every original collision remains a collision of the same order. This statement requires no lower bound on the original spacings.

Suppose the original angular coordinate is a holomorphic injective transport \(\Theta\) on \(D_1\), and its complete physical pair product has noncoincidence-divisor clearance \(d_0>0\) on the relevant angular difference domain. Equation (9) changes each angular difference by at most \(C_\Theta R/N\). If this is less than \(d_0/2\), the collective homotopy meets no such divisor. This argument retains the full physical product; it does not use a Fourier truncation. It is uniform along the original regulator sequence whenever \(d_0\) and the analytic transport bounds are uniform on the chosen local parameter family.

## Injectivity and scalar inverse

Nonvanishing of (12) gives local invertibility. Global injectivity on the stated tube follows from the flow structure.

Given a possible image \(Y\), any preimage has the form

\[
X_i=\phi_{-t}(y_i),
\qquad
\boxed{\quad
t=\frac sN\ell(\phi_{-t}Y).
\quad}
\tag{17}
\]

Here \(\phi_{-t}Y\) means coordinatewise application. The derivative of the right side is

\[
-\frac sN\sum_iw(\phi_{-t}(y_i)).
\tag{18}
\]

If \(Y=\Psi_s(X_0)\) with (8), then for \(|t|\le|s|R/N\), all backward configurations in (18) lie on scalar-flow times at most \(2|s|R/N\) from \(X_0\). Uniform bounds on \(w'h\) give

\[
\left|\sum_iw(\phi_{-t}(y_i))\right|
\le R+CN\frac RN\le C'R.
\tag{19}
\]

For \(R/N\) sufficiently small, (18) has modulus strictly less than one throughout that time disk. Thus (17) has at most one solution there: for two solutions, integrate the derivative along the line segment between them to obtain a strict contraction estimate. Every preimage in the original tube has its time in this disk. Hence \(\Psi_s\) is injective there, and its holomorphic inverse on its image is specified by (17). A slightly enlarged time disk gives the usual local contraction algorithm around every image point.

This injectivity statement concerns labeled configurations. Permutation equivariance then descends it to the unordered configuration space. It does not identify or bound a boundary integral created by restricting the domain to the tube.

## Induced fluctuation shear

For any fixed holomorphic test function \(a\), put \(w_a=a'h\). Taylor expansion along the scalar flow gives

\[
L_a(\Psi_sX)-L_a(X)
=t_s(X)\,[N\mu[w_a]+L_{w_a}(X)]
+O\bigl(N|t_s(X)|^2\bigr),
\tag{20}
\]

uniformly on the core; the remainder constant uses \((h\partial)^2a\) on \(D_1\). If, in addition to (8), the selected tests satisfy \(|L_{w_a}(X)|\le CR\), then

\[
\boxed{\quad
L_a(\Psi_sX)=L_a(X)+s\mu[a'h]\,\ell(X)
+O\!\left(\frac{R^2}N\right).
\quad}
\tag{21}
\]

In particular, when \(v\) is supported in the finite set of selected normalized statistics,

\[
\mathbf L(\Psi_sX)
=(I+suv^T)\mathbf L(X)
+O\!\left(\frac{R^2}N\right),
\tag{22}
\]

where \(\ell=v^T\mathbf L\). Thus \(R=o(N^{1/2})\) suffices for uniform convergence of this finite-dimensional fluctuation map to the prescribed shear. A stronger restriction can arise from the energy expansion; no energy remainder estimate is asserted here.

The transverse statistic is conserved only to this order:

\[
\ell(\Psi_sX)=\ell(X)+O\!\left(\frac{R^2}N\right).
\tag{23}
\]

Condition (4) is a semicircle mean identity, not an exact finite-rank conservation law. Indeed,

\[
\left.\frac d{ds}\ell(\Psi_sX)\right|_{s=0}
=\frac{\ell(X)}N L_w(X),
\tag{24}
\]

which is generically nonzero. Claiming exact invariance from \(v^Tu=0\) would omit precisely the empirical term retained in (12).

## Autonomous variant

If an exact group of finite-rank diffeomorphisms is preferable, use the holomorphic collective vector field

\[
\frac{dx_i}{ds}=\frac{\ell(X)}N h(x_i).
\tag{25}
\]

Its flow still applies one common scalar map to every particle:

\[
X(s)_i=\phi_{\tau_s(X(0))}(x_i(0)),
\qquad
\frac{d\tau_s}{ds}=\frac1N\ell(\phi_{\tau_s}X(0)),
\quad \tau_0=0.
\tag{26}
\]

On the same moderate tube, \(\tau_s=s\ell(X(0))/N+O(R^2/N^2)\), so (21)--(23) remain valid. The exact Jacobian is the nonzero exponential of its divergence:

\[
\det D\widetilde\Psi_s
=\exp\int_0^s\left[
\frac{\ell(X(r))}N\sum_i h'(x_i(r))
+\frac1N\sum_iw(x_i(r))
\right]dr.
\tag{27}
\]

This variant automatically has inverse time \(-s\), but it does not make \(\ell\) exactly invariant either. The direct map (7) has the simpler explicit residual determinant (12), and already supplies the injectivity needed on the moderate tube.

## Exact deformation inside a statistic fiber

There is also a constructive correction that conserves \(\ell\) exactly, if a fixed-statistic disintegration is needed. Choose a holomorphic scalar velocity \(k\) satisfying

\[
\mu[f_v'k]=1.
\tag{28}
\]

For the intended real unit vector \(v\), one may take \(k=h_v\). More generally, a nonzero finite coefficient \(v_j\) permits \(k=U_{j-1}/(2\sqrt j\,v_j)\). Put

\[
w_0=f_v'h,\qquad w_1=f_v'k,
\qquad
A(X)=\frac1N\sum_iw_0(x_i),
\qquad
B(X)=\frac1N\sum_iw_1(x_i),
\qquad a(X)=\frac{A(X)}{B(X)}.
\tag{29}
\]

On a tube with \(|L_{w_0}|,|L_{w_1}|\le R\), equations (3), (4), and (28) imply

\[
A=O(R/N),\qquad B=1+O(R/N),\qquad a=O(R/N).
\tag{30}
\]

For \(R/N\) sufficiently small, define the autonomous holomorphic vector field

\[
\boxed{\quad
\frac{dx_i}{ds}
=\frac{\ell(X)}N\,[h(x_i)-a(X)k(x_i)].
\quad}
\tag{31}
\]

The normalization in (29) gives the exact conservation law

\[
\frac{d\ell(X(s))}{ds}
=\frac{\ell(X(s))}N
\sum_i f_v'(x_i)[h(x_i)-a(X(s))k(x_i)]
=\ell(X(s))[A-aB]=0.
\tag{32}
\]

All bounds above persist for bounded \(s\) after enlarging the tube constants. Indeed, \(\ell\) is fixed, the coordinate displacement is \(O(R/N)\), and the bounded analytic derivatives imply changes of \(A,B\) of order \(R/N\). Thus \(B\) stays separated from zero and \(a=O(R/N)\). Ordinary ODE uniqueness gives an injective holomorphic flow with inverse time \(-s\).

Along each fixed initial configuration, (31) applies the common time-dependent scalar field

\[
z' = \frac{\ell(X(0))}N[h(z)-a(X(s))k(z)]
\tag{33}
\]

to every particle. Hence collision differences again satisfy a scalar linear ODE with a bounded holomorphic divided-difference coefficient. Collision preservation, the displacement bound, and noncoincidence-divisor preservation follow exactly as before.

The statistics obey

\[
\frac{dL_b}{ds}
=\ell(X(0))\left[
\mu[b'h]+\frac{L_{b'h}}N
-a\left(\mu[b'k]+\frac{L_{b'k}}N\right)
\right].
\tag{34}
\]

For any fixed family of tests whose displayed fluctuations are \(O(R)\), integration gives

\[
L_b(X(s))=L_b(X(0))
+s\mu[b'h]\ell(X(0))+O(R^2/N).
\tag{35}
\]

Thus the exact-fiber deformation realizes the same limiting shear as (7), while (32) is exact at every rank.

Its Jacobian also separates into a one-particle factor and a small collective factor. Differentiating (29) yields

\[
\partial_{x_i}a
=\frac{w_0'(x_i)-a w_1'(x_i)}{NB}.
\tag{36}
\]

The derivative of the prefactor \(\ell/N\) in (31) contributes zero to the divergence after summation, by \(A-aB=0\). Therefore

\[
\operatorname{div}V
=\frac\ell N\sum_i[h'(x_i)-a k'(x_i)]
-\frac\ell{N^2B}\sum_i
k(x_i)[w_0'(x_i)-a w_1'(x_i)].
\tag{37}
\]

Let \(J_{\mathrm{one}}\) be the product of derivatives of the common scalar maps in (33), differentiating the initial scalar argument while holding the coefficient path \(a(X(s))\) fixed. Its logarithm is exactly the integral of the first term of (37). Liouville's determinant formula consequently gives

\[
\boxed{\quad
\frac{\det D\Psi_s^{\mathrm{fib}}}{J_{\mathrm{one}}}
=\exp\left[
-\int_0^s\frac{\ell(X(0))}{N^2B(X(r))}
\sum_i k(x_i(r))
\bigl(w_0'(x_i(r))-a(X(r))w_1'(x_i(r))\bigr)\,dr
\right].
\quad}
\tag{38}
\]

The exponent is \(O(R/N)\), uniformly on the tube. This is an exact nonzero Jacobian formula, including configurations with \(\ell=0\); no division by \(\ell\) occurs.

Finally, (28)--(30) imply \(d\ell\ne0\) on the tube, because \(\sum_i f_v'(x_i)k(x_i)=NB\ne0\). The level sets of \(\ell\) are smooth complex hypersurfaces there. Locally write the ambient holomorphic volume form as \(d\ell\wedge\omega\). Since the flow fixes \(\ell\) exactly, its fiber volume form transforms by the same full Jacobian as in (38), with the stated one-particle factor. Consequently (31) defines a literal holomorphic deformation within each soft-statistic fiber. It still leaves the control of that fiber's boundary and the disintegration of the original cycle to a separate argument.

## Remaining connection

Equations (7), (12), (16), (17), and (22) give a finite-rank lift of the Gaussian shear proposed in [the complex-stiffness argument](finite-beta-outer-coercivity-barrier-37.md). They preserve the original product geometry on every fixed regular core with a clearance margin.

The unresolved step is global analytic integration: connect the deformed tube to the original core cycle with all boundary currents included, combine the exact Jacobian with the transformed action, and control the complementary configurations. A small displacement and a nonzero Jacobian do not alone justify deleting those configurations, especially after the real comparison Hessian becomes indefinite.
