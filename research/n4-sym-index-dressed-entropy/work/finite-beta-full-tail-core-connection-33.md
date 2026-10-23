# Full-tail connection to a complex core

Date: 2026-10-23. Batch 33. This note gives an exact connection from the original scalar torus to a complex segment while retaining every physical regular mode. It permits independent deformation of the retained gauge variables, rather than only a synchronous motion of the entire contour. The connection includes explicit exterior and endpoint terms and preserves the finite-mode Gaussian penalty. No smallness or noncancellation assertion for these remainder terms is made.

The geometric input is a two-triangle domain. It reaches beyond the ordinary all-mode Gaussian source-action domain and includes the currently observed complex endpoints. The complete tail is continued by its product on core-core pairs and by its convergent Fourier germ on mixed core-exterior pairs. The latter distinction is necessary for the full torus connection.

## Parameter and domain

Write

\[
\gamma=\frac\pi5,\qquad \beta=\frac\pi{\sqrt{15}},\qquad
\zeta=e^{2i\gamma},\qquad
q=\zeta e^{-\delta},\quad p=e^{-\beta-i\gamma},\quad
v=p\zeta^2e^{\delta/2}.
\tag{1}
\]

At physical rank, \(\delta=\delta_N=\beta/N^2\). Fix \(a,u,h\) with

\[
0<a<\gamma,\qquad a<u<2\gamma,\qquad
0<h<\beta,\qquad \beta u-\gamma h>0,
\tag{2}
\]

and impose the finite-rank restriction

\[
0\le\delta\le\beta/4,\qquad h<\beta-\delta/2.
\tag{3}
\]

Every fixed endpoint satisfying (2) obeys (3) for all sufficiently large physical ranks. Define

\[
b=u-ih,\qquad b_v=\gamma-i\beta,\qquad
T=\operatorname{conv}\{0,a,b\},\qquad
\mathcal A=T\cup(-T).
\tag{4}
\]

The real arc is \(I=[-a,a]\); the complex core is \(\Gamma=[-b,b]\), oriented from \(-b\) to \(b\). Let \(E_-\) run from \(-a\) to \(-b\), and \(E_+\) from \(a\) to \(b\), along straight segments. Modulo the boundaries of the two triangular filling surfaces, the angular chain identity is

\[
I=\Gamma+E_--E_+.
\tag{5}
\]

Both triangular filling surfaces lie in \(\mathcal A\). Their full independent difference domain is exactly

\[
\mathcal D=\mathcal A-\mathcal A
=2T\ \cup\ (-2T)\ \cup\ (T-T).
\tag{6}
\]

Each set on the right is convex and contains zero, so \(\mathcal D\) is star-shaped. Its geometry is more useful here than the convex hull of \(\mathcal A\).

## Scalar denominator clearance

For

\[
K_q(z,w)=\frac1{1-qz/w},
\tag{7}
\]

the pair denominator divisors in the angular difference are

\[
d=\pm(2\gamma+i\delta)+2\pi\mathbb Z.
\]

They are absent from \(\mathcal D\). More quantitatively, the Euclidean distance from \(\mathcal D\) to these divisors is at least

\[
d_{\mathrm{sc}}=
\min\left\{2\gamma-u,
\frac{h(2\gamma-2a)}{\sqrt{(u-a)^2+h^2}}\right\}>0.
\tag{8}
\]

For \(T-T\), use \(|\Re d|\le u<2\gamma\). For \(2T\), the supporting line through \(2a\) and \(2b\) is

\[
h(x-2a)+(u-a)y=0,
\]

and the triangle lies in the nonpositive half-plane. At \(2\gamma+i\delta\), the left side is at least \(h(2\gamma-2a)\). The other triangle and the opposite divisor follow by reflection. Nonzero periodic lifts are farther away since \(|\Re d|\le2u<4\gamma\) on \(\mathcal D\).

Thus all core-core Cauchy denominators remain bounded away from zero under independent deformation. The same is true with one argument fixed in the old real core \(I\).

## Complete regular product

Use the full physical coefficient

\[
c_m(\delta)=\frac{1-q^m}{m}
\left[1-\frac{(1-v^m)^2}{(1-p^m)^2}\right].
\tag{9}
\]

The one-sided regular factor has the exact product

\[
K_\delta(x)=\prod_{\nu,k\ge0}(1-Q_\nu p^kx)^{-C_\nu(k+1)},
\quad
(Q_\nu)=(v,p,p^2,v^2,qv,qp,qp^2),
\quad
(C_\nu)=(2,-2,2,-1,-2,2,-1).
\tag{10}
\]

It agrees with \(\exp(\sum_{m\ge1}c_mx^m)\) on its Taylor disk. Combining the two pure \(p\) families gives the useful factorization

\[
\begin{aligned}
K_\delta(x)
={}&\prod_{n\ge1}(1-p^nx)^2\\
&\times\prod_{k\ge0}
\frac{
(1-v^2p^kx)^{k+1}
(1-qvp^kx)^{2(k+1)}
(1-qp^{k+2}x)^{k+1}}
{(1-vp^kx)^{2(k+1)}(1-qp^{k+1}x)^{2(k+1)}}.
\end{aligned}
\tag{11}
\]

The product converges normally on compact sets away from its poles.

Here is the complete divisor list for \(K_\delta(e^{id})\); every entry also has its \(2\pi\mathbb Z\) translates. For the symmetric pair factor, include the negatives of all entries.

| Family | Type | Angular location |
| --- | --- | --- |
| \(p^n\), \(n\ge1\) | Zero | \(n\gamma-in\beta\) |
| \(vp^k\), \(k\ge0\) | Pole | \((k-3)\gamma-i[(k+1)\beta-\delta/2]\) |
| \(qp^{k+1}\), \(k\ge0\) | Pole | \((k-1)\gamma-i[(k+1)\beta+\delta]\) |
| \(v^2p^k\), \(k\ge0\) | Zero | \((k-6)\gamma-i[(k+2)\beta-\delta]\) |
| \(qvp^k\), \(k\ge0\) | Zero | \((k-5)\gamma-i[(k+1)\beta+\delta/2]\) |
| \(qp^{k+2}\), \(k\ge0\) | Zero | \(k\gamma-i[(k+2)\beta+\delta]\) |

Every listed divisor is absent from \(\mathcal D\). For the nearest vector zero \(b_v\), the line through zero and \(b\) is a separating line: \(hx+uy\ge0\) on \(2T\), while its value at \(b_v\) is \(h\gamma-u\beta<0\). The difference domain \(T-T\) has \(|\Im d|\le h<\beta\). The opposite triangle has nonnegative imaginary part. The vector family therefore has clearance at least

\[
d_{\mathrm{vec}}=
\min\left\{\frac{\beta u-\gamma h}{|b|},\ \beta-h\right\}>0.
\tag{12}
\]

For \(n\ge2\), the imaginary distance is at least \(2\beta-2h\); the nonzero periodic lifts of \(n=1\) also lie outside the real span of \(\mathcal D\). These bounds imply (12) for the whole vector family.

For the remaining families, condition (3) reduces the check to three low factors. The \(k=0\) poles of the \(v\) and \(qp\) families have negative real and negative imaginary parts, so they lie in neither \(2T\) nor \(-2T\), and their imaginary heights exceed \(h\), excluding \(T-T\). Their nearest nonzero lifts have real parts \(7\gamma\) and \(9\gamma\), outside \(|\Re d|<4\gamma\). The \(k=0\) zero of the \(qv\) family has real part congruent to \(5\gamma\), also outside that real span. All other nonvector divisors have imaginary height at least \(2\beta-\delta>2h\). This proves the claim.

Consequently the full pair product

\[
R_\delta(d)=K_\delta(e^{id})K_\delta(e^{-id})
\tag{13}
\]

is holomorphic and nonzero on a neighborhood of \(\mathcal D\). A slightly enlarged star-shaped neighborhood supports the unique logarithm continued from the physical germ at zero. This fixes the branch independently of any Fourier series outside its disk.

For any fixed finite prefix \(M\), define

\[
K_{>M}(x)=K_\delta(x)
\exp\!\left(-\sum_{m=1}^M c_mx^m\right),\qquad
R_{>M}(d)=K_{>M}(e^{id})K_{>M}(e^{-id}).
\tag{14}
\]

These factors have exactly the same divisor and continuation statements. No limit \(M\to\infty\) on the complex core is needed or asserted.

## Mixed exterior argument

The preceding core square alone would not justify a deformation inside the full torus integral. Original exterior variables must also be retained.

If \(\theta\in\mathcal A\) and \(\phi\) is real, then \(|\Im(\theta-\phi)|\le h<\beta-\delta/2\). Since

\[
|c_m(\delta)|\le C_\beta\frac{e^{-(\beta-\delta/2)m}}m,
\]

the complete logarithm

\[
\sum_{m\ge1}c_m
\bigl(e^{im(\theta-\phi)}+e^{-im(\theta-\phi)}\bigr)
\tag{15}
\]

converges absolutely and uniformly there. It is bounded on this mixed domain by a constant depending on the positive margin \(\beta-\delta/2-h\). The same holds after subtraction of any fixed prefix. This is the physical Fourier germ, so its mixed continuation is compatible with (13)--(14) wherever the domains overlap.

Scalar Cauchy poles can occur with one variable in the exterior. The determinant expansion below removes every such entry from the set of variables that is deformed. No corresponding removal is needed for the full regular bath because of (15).

## Exact full-torus connection

Let \(V\) and \(h_N\) be single-valued holomorphic angular functions on a neighborhood of the paths used below, including the original real circle. A finite Laurent source is sufficient. For fixed finite \(M\), set

\[
\mathscr W_N(\boldsymbol\theta)
=K_{>M}(1)^N
\exp\!\left[N\sum_iV(\theta_i)+\sum_i h_N(\theta_i)\right]
\prod_{i<j}R_{>M}(\theta_i-\theta_j).
\tag{16}
\]

The diagonal factor in (16) is exact: on the original torus, the tail equals \(\exp(\sum_{m>M}c_mP_mP_{-m})\), with \(P_m=\sum_i e^{im\theta_i}\). Define

\[
\mathcal J_N(C)=\frac1{N!}
\int_{C^N}\det[K_q(e^{i\theta_i},e^{i\theta_j})]
\mathscr W_N(\boldsymbol\theta)
\prod_i\frac{d\theta_i}{2\pi}.
\tag{17}
\]

At \(\delta>0\), the original circle integral is an ordinary finite signed integral. Under (2)--(3),

\[
\boxed{\quad
\mathcal J_N(\mathbb T)=\mathcal J_N(\Gamma)
+\mathcal R_N^{\mathrm{ext}}+\mathcal R_N^{\mathrm{cap}}.
\quad}
\tag{18}
\]

Both remainders in (18) are explicit finite sums of ordinary contour integrals. The following construction specifies them and proves the identity without a residue contribution.

Partition the original labeled integration domain by the set \(O\) of exterior indices, with \(k=|O|\), and write \(C=O^c\) for the original real-core indices. Thus the variables indexed by \(O\) range over \(\mathbb T\setminus I\), and those indexed by \(C\) initially range over \(I\).

Expand the determinant along the rows \(O\). For each column set \(J\), \(|J|=k\), define

\[
J_C=J\cap C,\qquad L=O\setminus J,\qquad
\ell=|J_C|=|L|.
\]

Expand the remaining determinant along its columns \(L\). Its selected row set is some \(B\subset C\) of size \(\ell\). Each signed term is exactly

\[
\varepsilon_{OJB}
\det K_{O,J}\,\det K_{B,L}\,
\det K_{C\setminus B,\,C\setminus J_C},
\tag{19}
\]

where \(\varepsilon_{OJB}\in\{\pm1\}\) is the usual product of Laplace signs for increasing label order. Empty determinants equal one.

Put

\[
U=B\cup J_C,\qquad T_0=C\setminus U,\qquad |U|\le2k.
\]

The Cauchy determinant formula factors the last minor as

\[
\det K_{C\setminus B,\,C\setminus J_C}
=\det K_{T_0,T_0}\,H_{JB}.
\tag{20}
\]

Here \(H_{JB}\) extends holomorphically through collisions of retained variables. Indeed, division cancels both retained Vandermonde factors and all retained-retained denominators. The remaining Vandermonde factors are numerators. Every remaining denominator has its two angular arguments in \(\mathcal A\), because the discarded variables indexed by \(U\) stay in \(I\). Equation (8) makes those denominators safe. The additional column factors in the Cauchy formula are nonzero exponentials and cause no singularity.

Keep the variables in \(O\cup U\) on their original real contours. Neither small determinant in (19) contains an index from \(T_0\). Every scalar entry that can approach a pole on the mixed exterior domain is therefore frozen in those two small determinants. Equations (8), (13), and (15) imply that

\[
\det K_{T_0,T_0}\,H_{JB}\,\mathscr W_N
\]

is jointly holomorphic while each retained variable independently ranges over \(\mathcal A\). Apply (5) separately to those variables and expand the tensor product. A choice

\[
\sigma:T_0\longrightarrow\{\Gamma,E_-,E_+\}
\]

contributes the integral of the factor in (19), times \(\mathscr W_N\), over

\[
(\mathbb T\setminus I)^O\times I^U
\times\prod_{j\in T_0}\sigma(j),
\tag{21}
\]

with coefficient \(\varepsilon_{OJB}(-1)^{|\sigma^{-1}(E_+)|}/N!\). All angular differentials remain exactly those in (17).

The sum over \(O\ne\varnothing\) in (21) defines \(\mathcal R_N^{\mathrm{ext}}\). For \(O=\varnothing\), both small minors are empty, \(T_0\) is the full index set, and the choice \(\sigma\equiv\Gamma\) is exactly \(\mathcal J_N(\Gamma)\). The other choices define \(\mathcal R_N^{\mathrm{cap}}\). This proves (18). It is the same two-stage determinant mechanism used in the [global access proof](finite-beta-complex-core-access-32.md), now on a larger explicit physical domain with the complete tail.

The proof supplies an exact connection, not a bound that permits deletion of its remainder. The constants in modulus estimates may grow as (2)--(3) approach their boundaries, and no source-gap or signed-core lower bound has been established here at the physical complex saddle.

## Exact Gaussian penalty

Let \(\langle\cdot\rangle_{N,q}\) denote the normalized original scalar canonical functional, with the same scalar Cauchy determinant as in (17). Its normalization can be multiplied into every term of (18). For a fixed finite prefix \(M\), choose \(s_m^2=c_m\) and put

\[
V_{\boldsymbol\xi,\boldsymbol\nu}(\theta)
=\sum_{m=1}^M s_m
\left[(\xi_m+i\nu_m)e^{im\theta}
+(\xi_m-i\nu_m)e^{-im\theta}\right].
\tag{22}
\]

Then the exact complete physical quadratic source factor is

\[
\begin{aligned}
\mathcal H_N
&=\left\langle\exp\!\left(\sum_{m\ge1}c_mP_mP_{-m}\right)
\right\rangle_{N,q}\\
&=\frac{N^{2M}}{\pi^M}\int_{\mathbb R^{2M}}
e^{-N^2\sum_{m=1}^M(\xi_m^2+\nu_m^2)}
\mathcal C_{N,M}(\boldsymbol\xi,\boldsymbol\nu)
\,d\boldsymbol\xi\,d\boldsymbol\nu,
\end{aligned}
\tag{23}
\]

where

\[
\mathcal C_{N,M}
=\left\langle
\exp\!\left[N\sum_iV_{\boldsymbol\xi,\boldsymbol\nu}(\theta_i)\right]
K_{>M}(1)^N\prod_{i<j}R_{>M}(\theta_i-\theta_j)
\right\rangle_{N,q}.
\tag{24}
\]

Equation (23) is the finite-dimensional Gaussian identity after the scaling of each real Cartesian coordinate by \(N\). It retains every mode above \(M\) through (14), rather than replacing that tail by a truncated source action.

Apply (18) pointwise to (24). Each main, exterior, and cap integral has exactly the same multiplier

\[
\boxed{\quad
\frac{N^{2M}}{\pi^M}
\exp\!\left[-N^2\sum_{m=1}^M(\xi_m^2+\nu_m^2)\right].
\quad}
\tag{25}
\]

For fixed rank and fixed geometry, every contour is compact and the conditional source grows at most exponentially linearly in the finite Cartesian coordinates. Gaussian integrability therefore justifies the finite remainder sum under (23).

Arbitrary finite complex Cartesian translations are also legitimate. Under \(\xi\mapsto\xi+\eta\), \(\nu\mapsto\nu+\chi\), their exact penalty is

\[
\exp\!\left[-N^2\sum_m
\bigl((\xi_m+\eta_m)^2+(\nu_m+\chi_m)^2\bigr)\right],
\tag{26}
\]

with the shifted arguments in (24). Finite rectangle shifts follow from the same linear growth and Gaussian decay; the [source-domain proof](finite-beta-full-source-gaussian-domain.md) establishes the corresponding original identity. No stationary value has been substituted for (25) or (26). The physical pair-diagonal subtraction and the \(SU(N)\) Cartan prefactor, when restored, multiply both sides unchanged.

## Reach and limitation

The straight homotopy

\[
b_s=a+(\gamma-a)s-i\beta s,\qquad 0<s<1,
\]

satisfies the wedge condition because \(\beta\Re b_s-\gamma|\Im b_s|=a\beta(1-s)>0\). At fixed \(s<1\), it is available at all sufficiently large physical ranks. The boundary \(s=1\) is the vector-zero wall and is excluded.

The more general condition (2) also includes the observed endpoint \(b\approx0.87323-0.61601i\): its real part is less than \(2\gamma\), its height is less than \(\beta\), and \(\beta u-\gamma h\approx0.321>0\). This is only a geometric inclusion; it does not certify the numerical saddle. Its height exceeds \(\beta/2\), so the ordinary all-mode stationary Gaussian action is outside its established domain, while the finite-prefix identity (23) and complete-tail connection (18) remain valid.

The [collinear endpoint-current identity](finite-beta-collinear-endpoint-current-33.md) complements this decomposition: it permits synchronous continuation to the vector-zero wall and expresses the core boundary contribution through an exact endpoint derivative. Its joint source and endpoint transport identity gives a weaker sufficient condition for preservation of the normalized logarithm than exponential deletion of each cap term.

The next missing estimates are quantitative control of the explicit exterior and cap sums at the relevant complex source and a signed asymptotic for the main core integral with its full tail. An exact connection to that core does not by itself prove that it dominates the original physical integral.
