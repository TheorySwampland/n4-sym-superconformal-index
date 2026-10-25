# A large real source anchors the complete conditional circle

Date: 2026-10-25. Batch 42. For every sufficiently large fixed positive real first-mode source \(g\), the original unrestricted conditional circle integral is exponentially close to a signed nonzero complex core integral, with the complete physical \(M=1\) pair bath retained:

\[
\boxed{\qquad
\mathcal J_{N,g}(\mathbb T)
=\mathcal J_{N,g}(\Gamma_g)\,[1+O(e^{-c(g)N})].
\qquad}
\tag{1}
\]

This holds along the original regulator \(\delta_N=\beta/N^2\), for all sufficiently large \(N\); the notation \(\Gamma_g\) in (1) denotes the corresponding \(\Gamma_{g,\delta_N}\). The core has an exact equilibrium, a whole-core analytic positive-mass transport, and a strictly stable real comparison after rescaling. Thus (1) identifies an actual signed contribution of the original conditional circle, rather than merely constructing an isolated local saddle.

The source threshold is not numerically evaluated. The order of quantifiers is important: choose one sufficiently large \(g\), then let \(N\to\infty\). The statement is for the unrestricted product torus. An exact \(SU(N)\) trace-sheet identification requires an additional global center-sector argument and is not inferred from (1).

## Complete physical model

Use the benchmark parameters and physical regulator

\[
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac\pi5,\qquad
p=e^{-\beta-i\gamma},\qquad
q_\delta=e^{2i\gamma-\delta},\qquad
v_\delta=p\,e^{4i\gamma+\delta/2}.
\tag{2}
\]

Let

\[
c_m(\delta)=\frac{1-q_\delta^m}{m}
\left[1-\frac{(1-v_\delta^m)^2}{(1-p^m)^2}\right],
\qquad
B_\delta(\theta,\phi)
=2\sum_{m\ge2}c_m(\delta)\cos m(\theta-\phi).
\tag{3}
\]

The first regular Gaussian mode is excluded from \(B_\delta\) and is represented by the source \(2g\cos\theta\). Every mode \(m\ge2\) remains in (3). The complete product representation in the [full-tail connection](finite-beta-full-tail-core-connection-33.md) fixes its analytic continuation and normalization.

For a sufficiently small fixed complex collar \(|\delta|\le\delta_0\), the coefficients in (3) satisfy

\[
|c_m(\delta)|\le C\,e^{-c_\beta m}/m,
\qquad c_\beta>\beta/2.
\tag{4}
\]

Choose a fixed angular strip \(|\operatorname{Im}\theta|<\sigma\), with \(2\sigma<c_\beta\). Then \(B_\delta\) is uniformly holomorphic and bounded for both arguments in this strip, including mixed complex-core and real-exterior arguments. Its bound is finite and independent of \(g,N\). It need not be small.

Up to the unchanged scalar and physical diagonal normalizations, the conditional integral is

\[
\mathcal J_{N,g}(C)
=\frac1{N!}\int_{C^N}
\det\!\left[\frac1{1-q_{\delta_N}z_i/z_j}\right]
\exp\!\left[
2Ng\sum_i\cos\theta_i+\sum_i h_{\delta_N}
+\sum_{i<j}B_{\delta_N}(\theta_i,\theta_j)
\right]\prod_i\frac{d\theta_i}{2\pi},
\quad z_i=e^{i\theta_i}.
\tag{5}
\]

Here \(h_\delta=\sum_{m\ge2}c_m(\delta)\) is the exact bounded pair-diagonal term. It is independent of \(g\). Multiplying (5) by the standard scalar vacuum normalization or physical diagonal prefactor multiplies both sides of (1) identically.

## Uniform local pair germ

Let \(\mathcal P_\delta(d)\) be the complete conditional pair factor in angular difference \(d\), including the scalar Cauchy pair and the bath (3). There is a fixed \(r_*>0\), independent of \(g,N\), on which

\[
\mathcal P_\delta(d)
=C_\delta d^2e^{L_\delta(d)},
\qquad L_\delta(0)=0,
\qquad L_\delta(-d)=L_\delta(d),
\tag{6}
\]

with \(C_\delta\ne0\), and \(L_\delta\) uniformly holomorphic in \(d,\delta\). In particular,

\[
|L_\delta(d)|\le C|d|^2,\qquad
|L_\delta'(d)|\le C|d|,
\quad |d|\le r_*.
\tag{7}
\]

The scalar shifted divisors remain near \(\pm2\gamma\), while the nearest regular-product divisor has nonzero distance from zero. Thus (6) is uniform even at \(\delta=0\); the small physical regulator is not needed to separate a local noncoincidence divisor. The constants \(C_\delta\) are retained in deterministic integral prefactors.

## Exact rescaled equilibrium

Put

\[
\varepsilon=g^{-1},\qquad d_0=\sqrt{2/g},\qquad
R=\log g.
\tag{8}
\]

All following estimates hold for sufficiently large positive \(g\), uniformly in the fixed regulator collar. Seek an endpoint and normalized even density

\[
b=d_0\sqrt{1+u},
\qquad
A(x)=2+\sum_{j\ge1}a_jU_{2j}(x),
\qquad
|u|+\sum_{j\ge1}|a_j|R^{2j}<\infty.
\tag{9}
\]

The square root in \(b\) is chosen near one. With
\(d\sigma(x)=\sqrt{1-x^2}\,dx/\pi\), the exact conditional force, multiplied by \(b/2\), is

\[
2T_1(x)+\sum_{j\ge1}a_jT_{2j+1}(x)
+\frac b2\int_{-1}^1
L_\delta'(b(x-y))A(y)\,d\sigma(y)
-gb\sin(bx)=0.
\tag{10}
\]

This is the complete force. Only its uniformly analytic local germ is used to estimate it.

Give an odd output \(f=\sum_{j\ge0}f_jT_{2j+1}\) the norm
\(\|f\|_{Y_R}=\sum_{j\ge0}|f_j|R^{2j}\). At \(\varepsilon=0\), equation (10) becomes

\[
-2uT_1+\sum_{j\ge1}a_jT_{2j+1}=0.
\tag{11}
\]

Its inverse has norm at most one in the sum norm of (9). This remains an elementary contraction at the growing radius \(R\). Here are the uniform estimates that justify that statement.

On the ellipse \(E_{2R}\), \(|x|\le C R\), while \(bR\to0\). Equation (7) gives

\[
\left\|
\frac b2\int L_\delta'(b(x-y))A(y)\,d\sigma(y)
\right\|_{Y_R}
\le \frac Cg(1+\|a\|_R).
\tag{12}
\]

Indeed, its supremum on \(E_{2R}\) is at most
\(CR(1+\|a\|_R)/g\); the odd Chebyshev coefficient estimate gains \(R^{-1}\) and a convergent geometric sum. The same estimate holds for its derivative in \(u\) and its operator derivative in \(a\), with the appropriate factor \(1+\|a\|_R\). Also

\[
gb\sin(bx)=2(1+u)x+E_g(u,x),
\qquad
\|E_g(u,\cdot)\|_{Y_R}
+\|\partial_uE_g(u,\cdot)\|_{Y_R}
\le C\frac{R^2}{g}
\tag{13}
\]

for \(|u|\le1/4\). This follows from the entire sine remainder, whose supremum on \(E_{2R}\) is \(O(R^3/g)\).

The inverse of (11), applied to the remaining terms, is therefore a contraction on a ball of radius \(C R^2/g\), since \(R^2/g\to0\). It proves an exact solution, unique in that ball, with

\[
\boxed{\qquad
|u|+\sum_{j\ge1}|a_j|R^{2j}
\le C\frac{R^2}{g}.
\qquad}
\tag{14}
\]

The solution depends holomorphically on the nearby source and regulator. Its normalization \(a_0=2\) is exact. On every smaller ellipse, \(A=2+O(R^2/g)\), so its endpoint values are nonzero. No numerical continuation seed or mode cutoff enters this argument.

## Whole-core mass transport

A direct analytic transport gives control beyond the shrinking equilibrium support. Define

\[
A_s=2+s(A-2),\qquad
\mathcal B(x)=
\sum_{j\ge1}\frac{a_jU_{2j}'(x)}{(2j)(2j+2)},
\quad 0\le s\le1.
\tag{15}
\]

The Gegenbauer differential identity gives

\[
\frac d{dx}\left[(1-x^2)^{3/2}U_n'(x)\right]
=-n(n+2)\sqrt{1-x^2}\,U_n(x).
\tag{16}
\]

Hence the holomorphic velocity

\[
\boxed{\qquad
w_s(x)=\frac{(1-x^2)\mathcal B(x)}{A_s(x)}
\qquad}
\tag{17}
\]

solves the exact continuity equation for the density
\(\sqrt{1-x^2}A_s(x)\,dx/\pi\). It vanishes at \(\pm1\) and is odd. Let
\(\partial_s\psi_s=w_s\circ\psi_s\), \(\psi_0(x)=x\).

The coefficient bound (14), Cauchy's estimate on nested large disks inside \(E_R\), and \(A_s=2+O(R^2/g)\) give

\[
\sup_{D_{R/8}}|w_s|\le C\frac{R^3}{g},
\qquad
\sup_{D_{R/16}}|w_s'|\le C\frac{R^2}{g}.
\tag{18}
\]

For example, \(\mathcal B\) is \(O(\|a\|_R/R)\) on these smaller disks. The flow consequently exists on \(D_{R/32}\), fixes both endpoints, and satisfies

\[
\psi_1(x)=x+O(R^3/g),\qquad
\psi_1'(x)=1+O(R^2/g).
\tag{19}
\]

It is injective on a slightly smaller convex domain. By the continuity equation, it pushes the real semicircle probability measure to the exact density in (9).

Fix \(K=64\), and choose the angular core half-width

\[
a_g=\sqrt{\frac{K\log g}{g}},
\qquad
\Lambda_g=\frac{a_g}{d_0}
=\sqrt{\frac K2\log g}.
\tag{20}
\]

Since \(\Lambda_g/R\to0\), the whole interval
\([-\Lambda_g,\Lambda_g]\), with a fixed relative complex neighborhood, lies in the flow domain for large \(g\). Define an angular parametrization on \(I_g=[-a_g,a_g]\) by

\[
\chi_g(\theta)=b\,\psi_1(\theta/d_0),
\qquad
\Gamma_g=\chi_g(I_g).
\tag{21}
\]

Equations (14) and (19) imply

\[
\sup_{I_g}|\chi_g(\theta)-\theta|=o(a_g),
\qquad
\sup_{I_g}|\chi_g'(\theta)-1|=o(1).
\tag{22}
\]

The same estimates hold on a slightly larger angular neighborhood and uniformly in the regulator. Thus this is the near-real whole-core contour required by the access theorem, rather than only a parametrization of the equilibrium support.

The straight equilibrium and the curved mass contour lie in one shrinking simply connected pair domain. Their common-endpoint homotopy remains there even when target and integration variables move independently. The analytic compact force therefore deforms by Cauchy's theorem, while its ordinary \(2/d\) part transfers by the Plemelj identity. This is the [contour-transfer argument](finite-beta-terminal-contour-transfer-40.md) in a small disk with uniform clearance. It transfers the exact force from (10), and then the complete Euler–Lagrange identity, to the mass contour in (21).

## Signed noncancellation on the full core

In semicircle coordinates \(x=\theta/d_0\), remove the constant \(2\log b\) from the divided-difference logarithm and include it in the deterministic prefactor. The complete regular pulled-back kernel is

\[
\widetilde K_g(x,y)
=2\log\frac{\psi_1(x)-\psi_1(y)}{x-y}
+L_\delta\!\left(b[\psi_1(x)-\psi_1(y)]\right).
\tag{23}
\]

On a fixed relative biellipse around
\([-\Lambda_g,\Lambda_g]^2\), equations (7), (18), and (19) give

\[
\|\widetilde K_g\|
\le C\frac{(\log g)^2}{g}\longrightarrow0.
\tag{24}
\]

The logarithm is continued from the identity transport; its divided difference stays near one. Rescaling the interval to \([-1,1]\) in the logarithmic-energy estimate shows that the regular pair operator has norm \(o(1)\). Therefore the real energy has a uniform positive gap, for example \(1/2\), on the entire enlarged core once \(g\) is large.

The exact force equation and the mass transport give the complete Euler–Lagrange identity. Its real part has the semicircle exterior gap beyond the support, as in the [core endpoint theorem](finite-beta-core-endpoint-ward-34.md). Thus the real comparison gas has a unique regular equilibrium on the whole core, and the [analytic quadratic-phase theorem](finite-beta-quadratic-gaussian-continuation-34.md) applies. For each fixed sufficiently large \(g\), it yields

\[
\boxed{\qquad
|\mathcal J_{N,g}(\Gamma_g)|
\ge c_{\rm core}(g)\frac{Z_{N,g}^{\Gamma_g}}{N!},
\qquad c_{\rm core}(g)>0,
\qquad N\ge N_0(g).
\qquad}
\tag{25}
\]

This estimate concerns the full product core \(\Gamma_g^N\). A moderate-fluctuation subchain alone would not supply the lower bound required for the global exterior comparison. All constants in (25) can be chosen uniformly on a smaller regulator collar, so the original \(\delta_N\) is included.

## Explicit source gap

Let the insertion subarc be the image of
\([-a_g/4,a_g/4]\). Its monotone projection has length at least \(c a_g\), by (22). The source is \(V_g(\theta)=2g\cos\theta\). Along the short endpoint connectors, every point differs from the corresponding real endpoint by \(o(a_g)\). Consequently the source quantities of the [global access theorem](finite-beta-complex-core-access-32.md) obey

\[
\begin{aligned}
S_{\rm in}&\ge 2g-\frac K{16}\log g+o(\log g),\\
S_{\rm real}&=2g,\\
S_{\rm out}&=2g-K\log g+o(\log g),\\
S_{\rm conn}&\le2g-K\log g+o(\log g).
\end{aligned}
\tag{26}
\]

For the complex arc and connectors, the error follows from
\(|V_g(z)-V_g(\theta)|\le Cga_g|z-\theta|+
Cg|z-\theta|^2\) in this small neighborhood. Hence the two relevant source margins are

\[
\begin{aligned}
S_{\rm in}-S_{\rm out}
-2(S_{\rm real}-S_{\rm in})_+
&\ge \frac{13K}{16}\log g+o(\log g),\\
S_{\rm in}-S_{\rm conn}
&\ge \frac{15K}{16}\log g+o(\log g).
\end{aligned}
\tag{27}
\]

It remains to track the access constant when the core shrinks. The only growing cost in its proof is the insertion projection length. The exact Cauchy insertion estimate gives

\[
Z_{m+1}^{\Gamma_g}
\ge
\exp\!\left[N S_{\rm in}-N C_{\rm ins}(g)\right]
Z_m^{\Gamma_g},
\qquad
C_{\rm ins}(g)\le2\log(1/a_g)+C.
\tag{28}
\]

Here the projection radius is a fixed multiple of \(a_g\); its factor has power \(2m+1\le2N\). The remaining scalar denominator, contour derivative, diagonal, and bath costs are uniformly bounded. Thus

\[
C_{\rm ins}(g)
\le\log g-\log\log g+C.
\tag{29}
\]

All other linear costs in the access proof are \(C N(k+\ell)\) with \(C\) independent of \(g\). The local scalar denominators stay a fixed distance from zero because \(a_g\to0\), the complex contour derivatives stay bounded, and the complete mixed bath has the fixed bound from (4). The near-pole exterior minors remain on the real circle and contribute only \(C(k+\ell)\log N\) in the original polynomial regulator collar.

For \(k\) exterior variables, at most two further real-core variables are discarded per exterior variable. The insertion cost is therefore at most \(3kNC_{\rm ins}\); a connector costs at most \(NC_{\rm ins}\). Combining (27)--(29), the exterior and connector exponents have strict margins at least

\[
\left(\frac{13K}{16}-3\right)\log g+o(\log g),
\qquad
\left(\frac{15K}{16}-1\right)\log g+o(\log g).
\tag{30}
\]

Both are positive for \(K=64\) and sufficiently large \(g\). This verifies the source-gap inequalities with the complete physical bath, rather than assuming that bath small on the original torus.

## Original-circle identification

The hypotheses of the global access proof now all hold:

* The complete bath is bounded and holomorphic on the required fixed mixed domain.
* The core curve and its connectors have the near-identity geometry in (22), with scalar denominator clearance independent of the regulator.
* Equations (28)--(30) dominate every exterior and connector term.
* Equation (25) supplies signed noncancellation on the same full complex core.

The exact determinant expansion and connector accounting of batch 32 therefore give

\[
|\mathcal J_{N,g}(\mathbb T)-\mathcal J_{N,g}(\Gamma_g)|
\le Ce^{-c(g)N}\frac{Z_{N,g}^{\Gamma_g}}{N!}.
\tag{31}
\]

Combining (31) and (25) proves (1). In particular, the original conditional circle integral is eventually nonzero and has the same leading \(N^2\) logarithm as its exact core. The scalar vacuum normalization and the complete physical diagonal constants remain identical on both sides.

Choose one such fixed \(g_*\). The equilibrium construction, whole-core transport, source inequalities, and nonzero Gaussian phase persist on a sufficiently small complex neighborhood of \(g_*\) and a smaller regulator collar. The global circle comparison still uses the positive polynomial regulator collar of the access theorem, including the physical sequence; no zero-free circle integral on an entire complex \(\delta\)-disk through zero is asserted. Thus the anchor is an open conditional source domain, suitable for a later analytic continuation argument. This statement does not assert that the domain contains the earlier numerical source \(g=50\), nor that a certified path from this domain to the terminal source has already been constructed.

## Independent first-mode source

The unrestricted anchor also gives an open domain for the two independent holomorphic first-mode sources. Write the potential as \(2g\cos\theta+2h\sin\theta=u e^{i\theta}+v e^{-i\theta}\), with \(u=g-ih\) and \(v=g+ih\). The finite-rank original circle integral is entire in \(u,v\). A common real angular translation proves \(\mathcal J_N(u e^{is},v e^{-is})=\mathcal J_N(u,v)\); analyticity extends this identity to complex \(s\). Near \((g,h)=(g_*,0)\), choose \(e^{2is}=v/u\) and the square root near \(g_*\). Then

\[
\mathcal J_N(g,h)=\mathcal J_N\!\left(\sqrt{g^2+h^2},0\right).
\tag{32}
\]

The corresponding core is the common translate \(\Gamma_{\sqrt{g^2+h^2}}+s\); every pair difference and diagonal normalization is unchanged. Equation (1) therefore holds locally uniformly on a sufficiently small complex two-source neighborhood, with this translated core. This exact translation argument concerns the unrestricted torus and does not impose a fixed angular trace.

## Trace and outer scope

The determinant expansion used in (31) is an unrestricted product-torus argument: retained gauge variables are deformed independently. Imposing \(\sum_i\theta_i=0\pmod{2\pi}\) changes that global domain. The local exact-trace construction from batch 41 proves a trace-fiber core, but does not by itself justify applying (31) on every global center sector. A separate center-sector or trace-projection estimate is needed to identify the original \(SU(N)\) conditional integral.

Likewise, this positive real source is a conditional anchor, not an outer stationary source. At large \(g\), the equation \(g=c_1\mu_1\) is not solved by the construction. The finite-dimensional Gaussian penalty, outer contour deformation, continuation to another conditional branch, and signed full-index coefficient extraction remain separate tasks. The new result is the actual original-circle identification (1) for the complete physical conditional bath.
