# Odd fluctuation, translation Ward identity, and fixed trace

Date: 2026-10-25. Batch 41. The exact terminal **odd complex log-energy Hessian is boundedly invertible**, using the existing endpoint-linear inverse and the nonzero source. No separate odd-mode matrix calculation is required. Together with the [even Hessian bridge](finite-beta-terminal-complex-hessian-41.md), this proves bounded invertibility of the complete unconstrained complex fluctuation Hessian at the terminal equilibrium.

The holomorphic fixed-trace Hessian requires one further scalar. The [new one-right-hand-side certificate](finite-beta-terminal-odd-response-41.json) proves its nonvanishing and gives a strictly positive real fixed-trace antisymmetric outer curvature. Together with the [symmetric response certificate](finite-beta-terminal-response-41.md), this proves nondegeneracy of the full fixed-trace conditional Hessian and its two-source Gaussian border. The fixed-trace and unrestricted outer sine curvatures are different.

## Setting and parity

Use the complete conditional pair factor \(\mathcal P\), its force \(\mathcal K=\partial_\theta\log\mathcal P\), the terminal even equilibrium \(\mu\), and its odd positive-mass transport \(\chi\) from the [exact contour transfer](finite-beta-terminal-contour-transfer-40.md). The source is \(2g\cos\theta\), so

\[
\operatorname{PV}\int\mathcal K(\theta-\zeta)\,d\mu(\zeta)
=2g\sin\theta.
\tag{1}
\]

The normalized straight-cut representation is

\[
d\mu(bx)=\frac{\sqrt{1-x^2}}\pi A(x)\,dx,
\qquad A=2+\sum_{j\ge1}a_jU_{2j},\qquad A(1)\ne0.
\tag{2}
\]

On the mass contour, logarithmic-energy coordinates and the complex Hessian are

\[
y_k=\frac{2\nu[T_k]}{\sqrt{k}},\qquad
H=I-D,\qquad D_{kl}=\frac{\sqrt{kl}}4(K_\chi)_{kl}.
\tag{3}
\]

The form \(y^THy\) is complex bilinear. Simultaneous parity of the complete pair kernel makes the even and odd subspaces invariant, and analyticity makes both blocks identity minus trace class. Denote the odd block by \(H_{\rm o}\).

The analytic-null-vector argument of the [even bridge](finite-beta-terminal-complex-hessian-41.md) does not require evenness until its final endpoint decomposition. It therefore also applies to an odd null vector: exponential smoothing produces an analytic inverse-square-root measure on the mass contour; the Cauchy numerator extends through the mixed homotopy domain; deformation to the straight cut and the complete-force bootstrap extend its numerator to \(E_{1.13}\). Thus every odd null vector is represented on the straight cut by

\[
d\nu(bx)=\frac{B(x)}{\pi\sqrt{1-x^2}}\,dx,
\qquad B(-x)=-B(x),
\tag{4}
\]

with the required stronger analyticity. This step is essential before applying the endpoint inverse with coefficient radius \(\rho=1.08\).

## Primitive reduction of an odd null vector

Define the primitive in physical angular position by

\[
\kappa(\theta)=-\int_{-b}^{\theta}d\nu,
\qquad d\eta(\theta)=\kappa(\theta)\,d\theta.
\tag{5}
\]

Oddness of \(\nu\) implies zero total mass and makes \(\kappa\) even. The primitive vanishes at both endpoints. More explicitly, if \(B=\sum_{n\ge1,\ n\ {\rm odd}}B_nT_n\), then

\[
\kappa(bx)=\frac{\sqrt{1-x^2}}\pi
\sum_{n\ge1,\ n\ {\rm odd}}\frac{B_n}{n}U_{n-1}(x),
\tag{6}
\]

\[
d\eta(bx)=\frac{\sqrt{1-x^2}}\pi A_\eta(x)\,dx,
\qquad
A_\eta=b\sum_{n\ge1,\ n\ {\rm odd}}\frac{B_n}{n}U_{n-1}(x).
\tag{7}
\]

The primitive is therefore an even soft-edge density in the existing analytic coefficient space. Its mass need not vanish. Integration by parts gives the useful identity

\[
m:=\eta[1]=\nu[\theta].
\tag{8}
\]

For the transported symmetric logarithmic branch, another integration by parts gives

\[
\int\log\mathcal P(\theta-\zeta)\,d\nu(\zeta)
=-\operatorname{PV}\int\mathcal K(\theta-\zeta)\,d\eta(\zeta).
\tag{9}
\]

There is no endpoint term because \(\kappa\) has square-root zeros. At an interior coincidence, the derivative of the logarithm is understood as the same principal value as in (1); symmetric exclusion and a limit justify (9).

If \(H_{\rm o}y=0\), the left side of (9) is constant on the cut. It is also odd, so that constant is zero. Hence

\[
\mathcal K*\eta=0.
\tag{10}
\]

Now subtract \(m\mu\). This is an even zero-mass soft-edge density, and (1), (10) give

\[
\mathcal K*(\eta-m\mu)=2(-mg)\sin\theta.
\tag{11}
\]

The [existing fixed-endpoint operator](finite-beta-linear-endpoint-continuation-39.md) is invertible simultaneously in the zero-mass even density coefficients and the scalar source. Equation (11) is its homogeneous equation for the pair \((\eta-m\mu,-mg)\). Therefore

\[
\boxed{\qquad \eta=m\mu,\qquad mg=0.\qquad}
\tag{12}
\]

**Theorem.** Under the existing regular-edge, endpoint-inverse and contour-transfer hypotheses,

\[
\ker H_{\rm o}=
\begin{cases}
\{0\},&g\ne0,\\[2mm]
\operatorname{span}\{y_{\rm tr}\},&g=0,
\end{cases}
\tag{13}
\]

where \(\nu_{\rm tr}=-\partial_\theta\mu\) is the distributional translation derivative and \(y_{\rm tr}\) its logarithmic-energy coordinate.

Indeed, (12) and \(\nu=-\partial_\theta\eta\) prove the necessity. At \(g=0\), differentiating the zero-source equilibrium under translation gives this null vector. It is nonzero because

\[
\nu_{\rm tr}[f]=\mu[f'],\qquad
\nu_{\rm tr}[\theta]=1.
\tag{14}
\]

For \(g\ne0\), injectivity and the index-zero Fredholm property give bounded invertibility. The [new scalar certificate](finite-beta-terminal-odd-response-41.json), using the existing source enclosure, gives \(|g|>3.7288487955\), so the terminal odd block is invertible. Combined with the nonzero \(g'(b)\) and the even bridge, the full unconstrained \(H\) is boundedly invertible and has nonzero Fredholm determinant. No numerical Hilbert inverse norm follows from this argument.

## Translation Ward identity

For an analytic observable \(f(\chi(x))=\sum_{k\ge0}f_kT_k(x)\), let

\[
(\ell_f)_k=\frac{\sqrt{k}}2f_k.
\tag{15}
\]

Then \(\nu[f]=\ell_f^Ty\). Write

\[
t=\ell_\theta,\qquad s=\ell_{\sin\theta},
\qquad \mu_1=\mu[\cos\theta].
\tag{16}
\]

Both \(t\) and \(s\) lie in the odd space and are generally complex. The logarithmic potential of the translation derivative is, by (1),

\[
\log\mathcal P*\nu_{\rm tr}=-\mathcal K*\mu=-2g\sin\theta.
\tag{17}
\]

The potential-to-Hessian coefficient identity therefore gives

\[
\boxed{\qquad
H_{\rm o}y_{\rm tr}=2g s,
\qquad t^Ty_{\rm tr}=1,
\qquad s^Ty_{\rm tr}=\mu_1.
\qquad}
\tag{18}
\]

Introduce odd sources by adding \(2h\sin\theta+2k\theta\) to the one-body potential. Here \(k\) is an auxiliary local holomorphic Lagrange source on the chosen angular trace sheet, not a new global periodic fugacity. The source response equation is \(H_{\rm o}\dot y=2s\dot h+2t\dot k\). Define the unrestricted susceptibility matrix by

\[
C_{tt}=2t^TH_{\rm o}^{-1}t,\qquad
C_{ts}=2t^TH_{\rm o}^{-1}s,
\qquad
C_{ss}=2s^TH_{\rm o}^{-1}s.
\tag{19}
\]

Symmetry of \(H_{\rm o}^{-1}\) gives \(C_{st}=C_{ts}\). Equation (18) proves the exact Ward formulas

\[
\boxed{\qquad C_{ts}=\frac1g,\qquad C_{ss}=\frac{\mu_1}{g}.\qquad}
\tag{20}
\]

In particular, the response to the source \(2h\sin\theta\) is \(\nu_h=\nu_{\rm tr}/g\). These identities describe unrestricted translation of the conditional equilibrium, before imposing fixed trace.

## Trace susceptibility from one endpoint solve

Let \(e_0=T_1\) denote the first unit vector in the weighted odd-force output space, and solve

\[
w=L(b)^{-1}e_0.
\tag{21}
\]

This uses the same complete infinite-dimensional inverse as the endpoint continuation. There is no new odd operator to invert.

To see what (21) computes, seek an even zero-mass density \(\eta_0\) and a source \(r\) satisfying

\[
\mathcal K*\eta_0-2r\sin\theta=2\theta.
\tag{22}
\]

Multiplication by \(b/2\) makes its right side \(b^2T_1\). In the endpoint source coordinate \(z_0=-b^2r\), its solution is \(z=b^2w\), so \(r=-w_0\). Consequently

\[
\eta=\eta_0+\frac{w_0}{g}\mu
\tag{23}
\]

satisfies \(\mathcal K*\eta=2\theta\). Its derivative \(\nu=-\partial_\theta\eta\) is exactly the response to a unit trace source \(2k\theta\): equation (9) gives \(\log\mathcal P*\nu=-2\theta\), equivalently \(H_{\rm o}y=2t\). By (8), its trace is the mass of \(\eta\). Thus

\[
\boxed{\qquad C_{tt}=\frac{w_0}{g},
\qquad t^TH_{\rm o}^{-1}t=\frac{w_0}{2g}.
\qquad}
\tag{24}
\]

The same analytic bootstrap justifies the construction and its transfer back to the mass contour. In particular, a rigorous enclosure for the single scalar \(w_0\) answers the trace-compression nondegeneracy question.

The [new calculation](finite-beta-terminal-odd-response-41.py) evaluates this one right-hand side with the saved 128-dimensional represented block, 1,024-point ellipse transform, 384 output coefficients, and 160-node quadrature. It reuses the complete infinite inverse and retains the column quadrature, coefficient and physical product errors. The accepted residual and response bounds are

\[
\|Lw^{\rm ref}-e_0\|_Y<3.125404034\times10^{-10},
\qquad
\|w-w^{\rm ref}\|_X<1.055180844\times10^{-9}.
\tag{24a}
\]

The second inequality is the first multiplied by the existing inverse bound. The computation takes 9.06 seconds on one numerical thread; it does not repeat a path, CDF, homotopy, or Hessian quadrature. Its [certificate](finite-beta-terminal-odd-response-41.json) gives

\[
\begin{aligned}
w_0&\simeq0.9767944439163394-0.0820395930965050i,\\
C_{tt}&\simeq0.223243136-0.138807508i,
\end{aligned}
\qquad
\boxed{|C_{tt}|>0.2628783398.}
\tag{24b}
\]

Thus the trace-compression nondegeneracy condition is verified for the exact terminal equilibrium.

## Holomorphic fixed trace

The local fixed-trace fluctuation space is the complex hyperplane

\[
W=\{y\in\mathscr H_{\rm o}:t^Ty=0\}.
\tag{25}
\]

Because \(\chi\) and \(t\) are complex, this statement refers to the holomorphic angular trace constraint. It is not an ordinary real orthogonal projection on the original positive-mass contour.

Given the already proved inverse of \(H_{\rm o}\), its bilinear restriction to \(W\) is boundedly nondegenerate if and only if

\[
\kappa_{\rm tr}:=t^TH_{\rm o}^{-1}t=\frac{C_{tt}}2\ne0.
\tag{26}
\]

If this scalar vanishes, \(H_{\rm o}^{-1}t\) is a nonzero constrained null vector. If it does not vanish, the constrained Green operator is

\[
G_{\rm tr}=H_{\rm o}^{-1}
-H_{\rm o}^{-1}t\,\kappa_{\rm tr}^{-1}t^TH_{\rm o}^{-1}.
\tag{27}
\]

It maps forcing covectors to \(W\), with forcing understood modulo the trace multiplier. This proves both necessity and sufficiency without choosing a real inner-product compression.

To preserve trace while changing \(h\), choose

\[
\dot k=-\frac{C_{ts}}{C_{tt}}\dot h.
\tag{28}
\]

The sine response at fixed trace is consequently

\[
\boxed{\quad
C_{ss}^{\rm tr}=2s^TG_{\rm tr}s
=C_{ss}-\frac{C_{ts}^2}{C_{tt}}
=\frac{\mu_1}{g}-\frac1{g^2C_{tt}}.
\quad}
\tag{29}
\]

The strict scalar bound in (24b) validates (27)--(29) at the terminal point. In particular, the odd fixed-trace bilinear Hessian is boundedly nondegenerate. Since the even sector already preserves trace and is boundedly invertible, the full fixed-trace conditional Hessian is boundedly nondegenerate.

## Antisymmetric outer Gaussian curvature

Write the first outer source as \(2g\cos\theta+2h\sin\theta\). In the corresponding holomorphic Gaussian coordinates its penalty is \((g^2+h^2)/c_1\). At the even equilibrium, the first derivative in \(h\) vanishes by parity. The unrestricted negative-action curvature is

\[
S_{\rm o}^{\rm free}=\frac2{c_1}-2C_{ss}
=\frac2{c_1}-\frac{2\mu_1}{g}
=\frac{2(g-c_1\mu_1)}{c_1g}.
\tag{30}
\]

At a true outer stationary point \(g=c_1\mu_1\), this unrestricted coefficient vanishes. This is the common-translation symmetry of the conditional pair interaction and rotating first-mode source, rather than a contradiction with the conditional odd inverse at fixed source.

When the holomorphic trace is fixed and (26) holds, the relevant curvature instead is

\[
\boxed{\quad
S_{\rm o}^{\rm tr}=\frac2{c_1}-2C_{ss}^{\rm tr}
=\frac2{c_1}-\frac{2\mu_1}{g}+\frac2{g^2C_{tt}}.
\quad}
\tag{31}
\]

Equations (24), (29), and (31) reduce the trace inverse and the fixed-trace antisymmetric outer curvature to one scalar from \(L^{-1}\), together with the previously enclosed \(g\), \(\mu_1\), and \(c_1\). The accepted enclosures are

\[
\begin{aligned}
C_{ss}^{\rm tr}&\simeq0.00072504+0.00478902i,\\
S_{\rm o}^{\rm free}&\simeq-0.00914821-0.0081955i,\\
S_{\rm o}^{\rm tr}&\simeq0.4972093-0.2155640i,
\end{aligned}
\qquad
\boxed{\operatorname{Re}S_{\rm o}^{\rm tr}>0.4972093199.}
\tag{32}
\]

Parity makes the mixed symmetric/antisymmetric outer response zero, including after the trace constraint. The symmetric coefficient remains the one in the [endpoint response certificate](finite-beta-terminal-response-41.md), so the complete two-source Schur block after eliminating fixed-trace conditional fluctuations is

\[
\begin{pmatrix}S_{\rm e}&0\\0&S_{\rm o}^{\rm tr}\end{pmatrix},
\qquad
\operatorname{Re}S_{\rm e}>0.5753045663,
\quad
\operatorname{Re}S_{\rm o}^{\rm tr}>0.4972093199.
\tag{33}
\]

It follows that the full fixed-trace conditional-plus-outer Gaussian bilinear form is nondegenerate. Both outer Schur coordinates have positive real curvature. This does not make the original conditional real Hessian positive: its certified negative even witness also obeys the trace constraint.

All scalar margins and operator invertibility persist on some smaller holomorphic endpoint/regulator neighborhood; no quantitative neighborhood radius or rank threshold is supplied. The [finite-head descending-core theorem](finite-beta-finite-head-descending-core-41.md), together with its [exact trace chart](finite-beta-trace-fiber-core-41.md), now turns this nondegeneracy into actual nonzero unrestricted and fixed-trace local conditional cycles. It bypasses the particular real complementary gap and inner soft-vector Schur criterion of the earlier rank-one shear. An outer stationary solution and the coefficient of the local core in the original physical cycle remain unresolved.

Reproduce the new scalar certificate with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-odd-response-41.py
~~~
