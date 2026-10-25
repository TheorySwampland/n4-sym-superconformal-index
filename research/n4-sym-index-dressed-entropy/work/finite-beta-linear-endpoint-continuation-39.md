# Exact complex equilibrium continuation with endpoint as parameter

Date: 2026-10-25. Batch 39. A 200-box interval certificate constructs an exact holomorphic complex force-equilibrium family from the certified batch-36 core to the endpoint selected beyond the numerical batch-37 real-Hessian barrier. The full inverse norm stays below \(3.908131\), and the analytic density factor has modulus greater than \(0.03000573079\) on the whole straight cut. The complete conditional force becomes linear when the endpoint is prescribed and the source is included among the unknowns.

The certified object is an analytic complex force-equilibrium branch with normalized density, a nonvanishing analytic density factor on its straight cut, and regular square-root endpoints. A positive-mass cumulative-distribution contour, its injectivity and divisor clearance, and the real or complex fluctuation Hessian are additional objects. They are not consequences of the linear inverse proved here.

The [engine](finite-beta-linear-endpoint-continuation-39.py) uses 128-bit complex ball arithmetic with one numerical thread. The [cover driver](finite-beta-linear-endpoint-cover-39.py) saves every accepted endpoint box and a [coverage record](finite-beta-linear-endpoint-cover-39.json). The complete cover and its cache-only provenance replay both report `passed: true`. A [focused audit](finite-beta-linear-endpoint-audit-39.md) checks the new linear normalization, infinite-tail inverse and endpoint error logic.

## Exact linear equation

Keep the physical parameters and complete pair kernel of the [batch-36 equilibrium certificate](finite-beta-correlated-newton-36.md):

\[
\beta=\frac\pi{\sqrt{15}},\quad \gamma=\frac\pi5,
\quad p=e^{-\beta-i\gamma},\quad q=e^{2i\gamma},\quad v=pq^2,
\quad g_0=c_1(0)-\frac14.
\tag{1}
\]

The finite Gaussian head is exactly the first mode. Write the normalized even density on the straight endpoint segment as

\[
d\mu(y)=\frac{\sqrt{1-y^2}}\pi A(y)\,dy,
\qquad A(y)=\sum_{j\ge0}a_jU_{2j}(y),\qquad a_0=2,
\quad \theta=by.
\tag{2}
\]

The complete force, multiplied by \(b/2\), is

\[
\sum_{j\ge0}a_jT_{2j+1}(x)
+\sum_{j\ge0}a_jK_j(b,x)-bg\sin(bx)=0.
\tag{3}
\]

Each \(K_j\) includes the six exact physical Cauchy transforms and the integral of the entire smooth remainder. No physical Fourier mode is omitted from (3).

Fix \(\rho=1.08\). Introduce the weighted unknown

\[
z_0=-b^2g,\qquad z_j=\rho^{2j}a_j\ (j\ge1),
\qquad \|z\|_X=\sum_{j\ge0}|z_j|.
\tag{4}
\]

Use the weighted odd-Chebyshev output coordinates \(\rho^{2l}f_l\), again with the \(\ell^1\) norm. Equation (3) is precisely

\[
L(b)z=h(b),\qquad h(b)=-2(T_1+K_0(b)),
\tag{5}
\]

where the source column is \(S(b,x)=\sin(bx)/b\), and column \(j\ge1\) is

\[
\rho^{-2j}\bigl(T_{2j+1}+K_j(b)\bigr).
\tag{6}
\]

The identity in (6) is exact in the weighted coordinates. Only its compact correction is approximated numerically. The source column replaces the principal coordinate at index zero. The normalization in (4) makes the source derivative column comparable to the density columns without changing the physical source.

## Endpoint domain and complete force

All endpoint decimals in

\[
b_0=0.8732287215143614-0.6160069996394419i,
\qquad b_1=0.7444828430811031-0.7302720623697617i,
\tag{7}
\]

are exact rational numbers. Put \(b(t)=b_0+t(b_1-b_0)\), \(0\le t\le1\). The [endpoint-tube certificate](finite-beta-endpoint-tube-39.md) proves holomorphy on the closed radius-\(0.005\) neighborhood of this segment. It provides the safe rounded bounds

\[
|b|<B=1.076642,\quad |b|>1.034537,
\quad |R|<M_R=599,\quad |\operatorname{Im}d|<Y=1.673781.
\tag{8}
\]

Here the output ellipse has radius \(r_o=1.13\), the smooth quadrature ellipse has radius \(r_y=1.4\), and the smooth-kernel bound holds on the larger difference domain \(2bE_{1.45}\). All six Cauchy branches stay on their physical sheet. The smallest certified half-plane margin is greater than \(0.00606922\).

For the new repeated evaluations, the smooth product is regrouped more efficiently without changing it. At zero regulator set \(w=q^m\), \(z=p^m\). The exact coefficient identity is

\[
mc_m=(1-w)(w^2-1)\frac{z[2-(w^2+1)z]}{(1-z)^2}.
\tag{9}
\]

Extract the product factors at depths one and two. Their exponents, indexed by \(r=0,\ldots,4\), are respectively

\[
(2,-2,-2,2,0),\qquad(2,-3,-4,4,1),
\tag{10}
\]

at \(pq^r\) and \(p^2q^r\). The two \(r=0\) factors are already represented by the four shifted vector cotangents. The remaining seven factors are evaluated as exact rational trigonometric functions. After (10), the remaining Fourier coefficient is

\[
mc_m^{\rm tail}=(1-w)(w^2-1)z^3
\frac{(4-2w^2)+(w^2-3)z}{(1-z)^2}.
\tag{11}
\]

Consequently, after evaluating its first \(M=64\) terms, the omitted smooth force satisfies

\[
\epsilon_R\le
\frac{8(6+4|p|)}{(1-|p|)^2}
\frac{(|p|^3e^Y)^{M+1}}{1-|p|^3e^Y}
<1.359\times10^{-19}.
\tag{12}
\]

The scalar cotangent remainder \(r_0(d)=\cot(d/2)-2/d\) is evaluated by its Bernoulli series through degree 31 when \(|d|\le1\), with its explicit geometric remainder and derivative remainder. Elsewhere it is evaluated directly. Thus the removable diagonal singularity is treated analytically. The Cauchy term uses

\[
Q(z)=\frac1{z+\sqrt{z-1}\sqrt{z+1}},\qquad |Q(z)|<1,
\tag{13}
\]

on the separated upper or lower half-plane. This product of square roots avoids introducing the artificial branch cut of a principal evaluation of \(\sqrt{z^2-1}\).

## Represented calculation and analytic error

Each endpoint box uses a block of \(L=128\) unknowns, \(N_x=512\) ellipse samples, \(J=192\) retained output coefficients, and \(N_y=160\) second-kind Gauss–Chebyshev nodes. Oddness reduces the force evaluation to half the ellipse samples. For \(x=(w+w^{-1})/2\), \(|w|=\rho\), the discrete Fourier coefficient is multiplied by \(2/\rho\); its coordinate is therefore \(\rho^{2l}f_l\), as required by (4)–(6).

The smooth column quadrature and complete Fourier remainder have uniform sample error

\[
e_j\le
\frac{BM_R(2j+1)r_y^{2j-2N_y}}{1-1/r_y}
+\frac{B(2j+1)\epsilon_R}{4}.
\tag{14}
\]

The six Cauchy transforms are evaluated exactly and have no quadrature error. The entire column obeys

\[
\sup_{E_{r_o}}|K_j|\le M_j:=5+\frac{BM_R(2j+1)}4,
\qquad \sup_{E_{r_o}}|S|<1.438.
\tag{15}
\]

The source bound follows from the certified bound on \(|b\sin(bx)|\), because \(|b|>1\).

For \(u=\rho/r_o\), \(v=(\rho r_o)^{-1}\), define

\[
C_{\rm alias}=\frac{2J}{\rho}
\left[\frac{u^{N_x+1}}{1-u^{N_x}}
+\frac{v^{N_x-(2J-1)}}{1-v^{N_x}}\right],
\quad C_{\rm tail}=\frac{2u^{2J}}{r_o(1-u^2)},
\quad C_Y=\frac2{r_o(1-u^2)}.
\tag{16}
\]

The bound on a represented density column, including all unrepresented output coefficients, is

\[
E_j=\rho^{-2j}\left[M_j(C_{\rm alias}+C_{\rm tail})
+\frac{2Je_j}{\rho}\right],\qquad j\ge1.
\tag{17}
\]

For the source use \(E_0=1.438(C_{\rm alias}+C_{\rm tail})\). The right-hand side has error at most twice the unweighted \(j=0\) expression in (17). These errors include product truncation, quadrature, Fourier aliasing and the infinite output tail separately.

For every unrepresented input \(j\ge L\), the principal identity is exact, while

\[
\frac{\|K_j\|_Y}{\rho^{2j}}
\le C_Y\frac{M_L}{\rho^{2L}}.
\tag{18}
\]

The last ratio is decreasing for \(j\ge L\); the engine checks this inequality. Thus a finite matrix calculation controls the complete infinite input space, not only its represented block.

## Uniform inverse on one box

A parameter interval with midpoint \(t_c\) and half-width \(h\) is enclosed by the complex rectangle

\[
|\operatorname{Re}(b-b_c)|\le |\operatorname{Re}(b_1-b_0)|h+2\times10^{-6},
\]
\[
|\operatorname{Im}(b-b_c)|\le |\operatorname{Im}(b_1-b_0)|h+2\times10^{-6},
\qquad b_c=b(t_c).
\tag{19}
\]

Let its disk radius be \(r_c\). Every box has \(r_c<0.005\), so every point in that rectangle has a complex Cauchy disk of radius \(d_c=0.005-r_c\) lying in the certified endpoint tube. This observation is used for derivative bounds on every numerical error term, rather than silently differentiating an error estimate known only at a point.

Let \(B_c\) be the exact dyadic midpoint of the represented block of \(L(b_c)\), and set

\[
P=B_c^{-1}\oplus I_{j\ge L}.
\tag{20}
\]

Ball matrix inversion encloses the inverse of this fixed rational matrix. Preconditioning is performed before taking absolute values. At the center, the complete column bounds from (17) and (18) give

\[
Z_c\ge\|I-PL(b_c)\|.
\tag{21}
\]

The endpoint derivative of every represented column is evaluated on the whole rectangle. Its quadrature, product and coefficient errors are bounded by \(E_j/d_c\) using Cauchy's estimate on the common analytic tube. Independently, (15) bounds a represented derivative column by \(C_YM_j/(d_c\rho^{2j})\), and (18) supplies the same bound for the unrepresented tail. Taking the smaller valid estimate per column gives a uniform bound \(D_c\ge\sup\|PL'(b)\|\). Thus

\[
\boxed{\quad \|I-PL(b)\|\le Z_c+r_cD_c=:Z<1,
\qquad \|L(b)^{-1}\|\le\frac{\|P\|}{1-Z}.\quad}
\tag{22}
\]

This is a two-sided inverse. Since \(P\) is invertible and \(PL\) is within one of the identity, the Neumann inverse exists as a bounded map on the entire sequence space. No Fredholm index inference or finite-block determinant is being substituted for (22).

## Density regularity and attachment

Let \(z^{\rm ref}\) be the exact dyadic midpoint of the finite-block solution at the box center, extended by zero. The actual preconditioned residual and its endpoint derivative are evaluated, including their separate complete error bounds:

\[
Y_c\ge\|P[L(b_c)z^{\rm ref}-h(b_c)]\|,
\qquad D_F\ge\sup\|P[L'(b)z^{\rm ref}-h'(b)]\|.
\tag{23}
\]

Equation (22) then gives the uniform solution enclosure

\[
\|z(b)-z^{\rm ref}\|_1\le
\frac{Y_c+r_cD_F}{1-Z}=:\eta.
\tag{24}
\]

On the real cut, \(|U_{2j}(x)|\le2j+1\). Therefore

\[
\|A-A^{\rm ref}\|_{[-1,1]}
\le C_A\eta,\qquad
C_A=\max_{j\ge1}\frac{2j+1}{\rho^{2j}}<5.162479.
\tag{25}
\]

The reference density is evaluated at the uniform real grid \(x=k/1024\), \(0\le k\le1024\); evenness gives the other half. Its between-node error is bounded by

\[
\frac1{2048}\sum_{j=1}^{L-1}|a_j^{\rm ref}|
\frac{(2j)(2j+1)(2j+2)}3.
\tag{26}
\]

This follows from the endpoint maximum of \(|U_{2j}'|\). Subtracting (26) and (25) from the least grid modulus proves a positive lower bound for \(|A(x)|\) on the full real cut. In particular \(A(\pm1)\ne0\), so the endpoints retain their square-root type. The same coefficient norm gives analyticity on every ellipse strictly inside \(E_\rho\). A uniform positive real-cut modulus therefore also supplies some common smaller complex neighborhood of the cut on which the factor is nonzero. No explicit width of that smaller neighborhood is claimed.

Adjacent boxes overlap by their positive padding, and their exact solutions agree there because (22) gives uniqueness in the entire weighted sequence space at each fixed endpoint. Their local holomorphic solutions therefore glue to one holomorphic family on an open neighborhood of the endpoint path.

The batch-36 exact endpoint \(b_*\) satisfies \(|b_*-b_0|<1.336\times10^{-6}\). It lies in the first box by the \(2\times10^{-6}\) padding in each coordinate. Its density belongs to the stronger weighted space of radius \(1.2\), hence also to the radius-\(1.08\) space here, and it solves exactly the same force equation with source \(g_0\). Uniqueness of (5) at \(b_*\) identifies it with the present family. This proves attachment to the previously certified physical conditional equilibrium rather than merely proximity of two represented polynomials.

## Cover conclusion

The cover begins with fifty parameter intervals of length \(0.01\) on \([0,0.5]\), followed by one hundred intervals of length \(0.005\) on \([0.5,1]\). A box is bisected when its complete inverse or density modulus test fails; no more than two bisections are allowed. The accepted leaf intervals must cover \([0,1]\) consecutively, and the driver checks every shared endpoint exactly using decimal rational arithmetic. The coverage record includes the engine hash and each cell records the geometry-certificate hash.

An optional [second one-thread producer](finite-beta-linear-endpoint-precompute-39.py) computes future second-half boxes in reverse order. It publishes each complete cell atomically, verifies the unchanged engine hash, and stops before approaching the sequential driver's active frontier. It does not accept a cell or modify the cover summary; the sequential driver remains the sole acceptance and aggregation authority. Its [provenance record](finite-beta-linear-endpoint-precompute-39.json) lists the published cell hashes. The final cache-only replay also checks every cell's parameter interval, padding, geometry hash and numerical settings.

All 200 accepted boxes pass. The final outward-rounded bounds are

\[
\boxed{\quad
\sup Z<0.143987027,\qquad
\sup\|L(b)^{-1}\|<3.908131,\qquad
\inf_{b,\,x\in[-1,1]}|A_b(x)|>0.03000573079.
\quad}
\tag{26a}
\]

Every accepted parameter interval has length \(0.005\). The fifty initially wider first-half boxes were bisected once; no second bisection was needed. Their failures were enclosure failures, not branch obstructions. The sole contiguous driver verified all shared endpoints and accepted the 96 cells supplied by the reverse producer. The final cache-only replay applied the stored-parameter, geometry and engine checks to the entire cover, and all 96 published cell hashes were separately verified.

Consequently, (5) has a unique normalized solution for every endpoint in an open neighborhood of the segment (7), including the exact batch-36 endpoint in the first padded rectangle. The solutions form one holomorphic family, satisfy the complete complex Euler–Lagrange identity on their connected straight cuts, and retain nonzero square-root edge factors throughout. There is no complex force-map obstruction on this path.

The terminal endpoint in (7) was selected from the batch-37 diagnostic at outer-residual parameter \(s=0.78\). Its diagnostic real-Hessian eigenvalue was negative. This cover reaches that exact endpoint along a new, endpoint-parametrized equilibrium path; it does not certify the sign of the exact real Hessian there, identify this parameter with the earlier \(s\), or establish an actual spectral crossing. Those conclusions additionally require a positive-mass transport and a complete pulled-back operator certificate.

## Terminal source and outer residual

One additional calculation fixes \(b=b_1\), uses 1,024 ellipse samples and 384 retained output coefficients, and keeps the same block, complete product and infinite input tail. Its [point certificate](finite-beta-linear-endpoint-terminal-point-39.json) gives a weighted coefficient correction less than \(2.092944\times10^{-9}\). The [moment calculation](finite-beta-linear-endpoint-terminal-39.py) and [result](finite-beta-linear-endpoint-terminal-39.json) then prove

\[
\left|g(b_1)-
\left(3.32031391495676037+1.69700585306948712i\right)\right|
<1.924455\times10^{-9},
\tag{27}
\]

\[
\left|\mu_1(b_1)-
\left(1.01086612942359036+0.10251307008879338i\right)\right|
<6.908098\times10^{-9}.
\tag{28}
\]

These are bounds for the exact equilibrium at the exact rational endpoint, not solely for its represented density. The complete outer residual obeys

\[
g(b_1)-c_1\mu_1(b_1)
=0.00203244625040051-0.08486284998514688i+\varepsilon,
\quad |\varepsilon|<2.753235\times10^{-8},
\]
\[
\boxed{\quad |g(b_1)-c_1\mu_1(b_1)|>0.08488715727.\quad}
\tag{29}
\]

The moment uses the exact identity

\[
\mu_1=\sum_{j\ge0}a_j(-1)^j(2j+1)\frac{J_{2j+1}(b_1)}{b_1}.
\tag{30}
\]

Each represented Bessel function is evaluated by its convergent power series through order 64 with a geometric tail bound. If \(\eta\) is the point correction, the unrepresented density and coefficient perturbation contribute at most \(C_A\eta\cosh(|\operatorname{Im}b_1|)/2\) to the moment. The source contributes at most \(\eta/|b_1|^2\). These errors and ball arithmetic give (27)–(29).

The same calculation proves \(|g(b_1)-g_0|>0.31648749916\). Hence the holomorphic source map on the connected endpoint neighborhood is nonconstant. Its image is a connected open source set containing both the original certified source and the terminal source, with exact complex force equilibria over that image. This statement does not assert a globally single-valued inverse parametrization by source. Equation (29) also proves that the terminal equilibrium is still not outer stationary.

## Original regulator and remaining implication

For complex regulator \(\delta\), use the original fugacities

\[
q_\delta=e^{2i\gamma-\delta},\qquad
v_\delta=pe^{4i\gamma+\delta/2},\qquad
\delta_N=\beta/N^2.
\tag{31}
\]

The compact column family is jointly holomorphic in \((b,\delta)\), with the scalar poles moving to \(\pm(2\gamma+i\delta)\), the vector poles fixed, and the entire product tail normally convergent on a common slightly smaller domain. The strict endpoint-tube margins establish this for a uniform complex neighborhood of \(\delta=0\). The finite cover with (22) and its positive density margins preserves invertibility and regularity after shrinking that regulator neighborhood. Thus the exact family extends to \((b,\delta)\), including every original \(\delta_N\) for sufficiently large rank. The terminal outer residual remains nonzero by its strict margin in (29). The root-of-unity regrouping (9)–(12) is used only for the explicit zero-regulator certificate; the regulator conclusion uses the original complete product and holomorphic perturbation, not a false periodicity at \(\delta\ne0\). No explicit regulator radius or rank threshold is claimed.

This continuation solves the conditional force equation. It does not solve the outer equation \(g=c_1(\delta)\mu_1\), certify a positive-mass transport along the full family, or prove that its core belongs to the original gauge cycle. The Schur-gap hypothesis of the [finite-particle shear theorem](finite-beta-collective-core-crossing-38.md), exterior and cap estimates, and signed full-cycle noncancellation remain separate requirements.

There is a concrete way to address the missing CDF domain without assuming that the density's Chebyshev series converges on one larger global ellipse. Set

\[
F(x)=\sum_{j\ge0}a_jT_{2j+1}(x)
=bg\sin(bx)-\sum_{j\ge0}a_jK_j(b,x),
\quad S(v)=\sum_{j\ge0}a_jv^j.
\tag{32}
\]

For \(w=x+\sqrt{x^2-1}\) with \(|w|>1\), the Chebyshev identities imply

\[
\boxed{\quad A(x)=
\frac{2\left[F(x)-w^{-1}S(w^{-2})\right]}{w-w^{-1}}.\quad}
\tag{33}
\]

The series \(S(w^{-2})\) converges using the present coefficient norm. The right side for \(F\) in (32) can be evaluated by its direct complete Cauchy and smooth density integrals whenever their shifted cuts and product divisors stay separated from the target domain. Thus (33) is a possible analytic continuation of the density to the curved CDF image beyond the currently certified output ellipse. It still requires a common domain containing that image, consistency of the Cauchy branches, and an explicit removable-endpoint enclosure near \(x=\pm1\). A global inverse-CDF and divided-difference certificate must follow. None of these extra domain bounds is asserted by the present cover.

Reproduce the new continuation with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-linear-endpoint-cover-39.py
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-linear-endpoint-continuation-39.py --center 1 --half-width 0 --padding 0 --fft 1024 --output 384 --destination research/n4-sym-index-dressed-entropy/work/finite-beta-linear-endpoint-terminal-point-39.json
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-linear-endpoint-terminal-39.py
~~~

The driver resumes previously saved accepted calculations. Individual cell files retain all represented reference coefficients, column defects, derivative bounds and scalar error budgets. No unchanged batch-35 or batch-36 calculation is rerun.
