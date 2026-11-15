# Spectral determinant on the thick vertex region

The canonical antighost determinant and the all-NS superghost determinant have two-sided exponential valence bounds on the fixed-length elementary vertex region. A direct geometric count controls the relevant unitary-twisted Selberg products, and a spin-Dirac ladder identity identifies the precise superghost spectral prescription. This removes the all-NS spectral ratio from the normalization problem identified in [the critical comparison](string-critical-normalization.md). The finite-dimensional Gram quotient remains a distinct factor.

## Core geometry and closed geodesic count

Fix the intrinsic boundary length \(L>0\). Let \(X\) be the complete punctured hyperbolic surface obtained by conformally grafting a genus-zero elementary bordered vertex. The bordered metric \(g_0\) has every boundary length \(L\) and nonperipheral systole at least \(L\). Use [the metric comparison](grafted-metric-comparison.md): on the bordered core,

\[
a_L^{-2}g_0\leq g_*\leq g_0.
\tag{1}
\]

Trim a fixed proper outer collar from every boundary and call the remaining compact core \(Y\). Its \(g_0\) distance to the grafting seam is at least \(d_L>0\). The complement of \(Y\) consists of disjoint annular ends, each containing exactly one cusp.

There is a uniform \(\epsilon_L>0\) such that

\[
\operatorname{inj}_{g_*}(x)\geq\epsilon_L
\quad(x\in Y).
\tag{2}
\]

Indeed, a based loop that reaches a grafting seam already costs at least \(d_L/a_L\) in \(g_*\) length on its outward segment. A shorter noncontractible loop stays in the bordered core and has \(g_0\) length at least \(L\), including for a peripheral class whose geodesic boundary has length \(L\). Equation (1) then gives length at least \(L/a_L\). Any smaller fixed choice than \(\min(d_L,L)/(2a_L)\) is therefore a valid injectivity bound. Negative curvature supplies the absence of conjugate points used here.

Every closed geodesic intersects \(Y\). Otherwise it would lie in one annular end and represent a peripheral or trivial free homotopy class. A parabolic peripheral class has no closed geodesic in the complete hyperbolic metric, and neither does a trivial class. In particular, (2) also implies

\[
\ell(\gamma)\geq\ell_L:=2\epsilon_L
\tag{3}
\]

for every closed geodesic.

Choose a maximal \(\delta\)-separated net \(x_1,\ldots,x_M\) in \(Y\), where \(0<\delta<\epsilon_L/4\). The radius-\(\delta/2\) hyperbolic balls are embedded and disjoint, while the radius-\(\delta\) balls cover \(Y\). Since \(\operatorname{Area}(X)=2\pi(n-2)\),

\[
M\leq\frac{2\pi(n-2)}{v(\delta/2)}\leq C_Ln,
\qquad v(r)=2\pi(\cosh r-1).
\tag{4}
\]

Consider a primitive closed geodesic of length at most \(R\). Connect one of its points in \(Y\) to a net point by a path of length at most \(\delta\). The resulting based loop determines a representative \(g\) of its conjugacy class satisfying

\[
d_{\mathbb H}(\widetilde x_j,g\widetilde x_j)\leq R+2\delta.
\tag{5}
\]

Distinct orbit points at \(\widetilde x_j\) are separated by at least \(2\epsilon_L\), by (2). Packing radius-\(\epsilon_L/2\) balls into the ball of radius \(R+2\delta+\epsilon_L/2\) gives

\[
\#\{g:d(\widetilde x_j,g\widetilde x_j)\leq R+2\delta\}
\leq C_L e^R.
\tag{6}
\]

Assign one such representative to each primitive class. Distinct conjugacy classes cannot be assigned the same group element at the same net point. Summing (6) over (4) proves

\[
\boxed{N_X(R):=\#\{\gamma\text{ primitive}:\ell(\gamma)\leq R\}
\leq C_Ln e^R.}
\tag{7}
\]

Either oriented or unoriented counting is allowed after changing the fixed constant. This proof does not assume a diameter bound or a coupling-independent spectral gap for the scalar Laplacian. Long chains of thick pairs of pants are included.

## Twisted Selberg product

Let \(U_\gamma\) be unitary holonomy matrices of a fixed rank \(d\), compatible with taking powers. Spin signs are the rank-one case. For \(\operatorname{Re}s>1\), define the logarithm by its absolutely convergent series,

\[
\log Z_U(s)
=-\sum_{\gamma}\sum_{m\geq1}
\frac{\operatorname{tr}(U_\gamma^m)}m
\frac{e^{-ms\ell(\gamma)}}{1-e^{-m\ell(\gamma)}}.
\tag{8}
\]

This is the logarithm of the usual product over primitive classes and nonnegative oscillator index. Fix \(\sigma>1\). Using (3), unitarity, and the geometric sum over \(m\),

\[
|\log Z_U(s)|
\leq
\frac{d}{(1-e^{-\ell_L})(1-e^{-\sigma\ell_L})}
\sum_\gamma e^{-\sigma\ell(\gamma)}
\quad(\operatorname{Re}s\geq\sigma).
\tag{9}
\]

Stieltjes integration of (7) gives

\[
\sum_\gamma e^{-\sigma\ell(\gamma)}
=\sigma\int_0^\infty e^{-\sigma R}N_X(R)\,dR
\leq C_L n\frac{\sigma}{\sigma-1}.
\tag{10}
\]

Thus

\[
\boxed{
|\log Z_U(s)|\leq C_{L,\sigma}dn,
\qquad
e^{-C_{L,\sigma}dn}\leq|Z_U(s)|\leq e^{C_{L,\sigma}dn}.}
\tag{11}
\]

The bound is uniform over all permitted unitary spin signs. Differentiating the convergent series, or applying Cauchy's estimate with a smaller right-half-plane margin, also gives \(|\partial_s^k\log Z_U(s)|\leq C_{L,\sigma,k}dn\) for every fixed \(k\). This is spectral-parameter differentiation, not a bound for arbitrary derivatives on moduli space.

## Reciprocal antighost determinant

The exact prescription already fixed in [string ghost measure](string-ghost-measure.md) is

\[
D_c=C_2(n)Z_X(2),\qquad
C_2(n)=8e^{\kappa(n-2)}(3/2)^{A/2},
\qquad0\leq A\leq2n.
\tag{12}
\]

This is the integer-weight formula of [Teo, Theorem 6.2](https://arxiv.org/html/2104.00895#S6), in the same dual regularization used there. Its explicit prefactor has logarithm bounded in absolute value by \(Cn\). Applying (11) at \(s=2\) proves

\[
\boxed{e^{-C_Ln}\leq D_c(X)\leq e^{C_Ln}.}
\tag{13}
\]

The previously proved upper bound held without a systole restriction. The new reciprocal bound uses the fixed-length elementary geometry through (2)–(7). It removes this particular denominator from the scalar normalization problem without changing the regularization scheme.

## All-NS superghost spectrum

The all-NS comparison can be completed using the spin trace formula, without substituting a half-integer into (12). Fix the scalar operator scale

\[
\Delta_k=-4y^{2-2k}\partial_z(y^{2k}\partial_{\bar z}),
\qquad U_kf=y^kf,
\]

\[
U_k\Delta_kU_k^{-1}
=\mathscr D_k+k(k-1),
\qquad
\mathscr D_k=-y^2(\partial_x^2+\partial_y^2)+2iky\partial_x.
\tag{14}
\]

This specifies the Teo-scale Laplacian for any half-integral tensor weight as well. Let \(A=D^-D^+=\mathscr D_{1/2}-1/4\) denote one chirality of the spin Dirac square. In the unitary frames, direct composition of the Maass operators \(K_k=2iy\partial_z+k\), \(K_k^\dagger=-L_{k+1}\), gives

\[
K_{1/2}^\dagger K_{1/2}=A+1,
\qquad
K_{1/2}K_{1/2}^\dagger
=U_{3/2}\Delta_{3/2}U_{3/2}^{-1}.
\tag{15}
\]

The differential expressions agree with [Teo, section 2](https://arxiv.org/html/2104.00895#S2) and [Stan, section 2.6](https://arxiv.org/html/2212.11793#S2.SS6). Equation (15) is an operator calculation, rather than an analytic continuation in tensor weight. Closed-operator polar decomposition on the complete cusp domains consequently yields

\[
\boxed{\operatorname{Tr}'e^{-t\Delta_{3/2}}
=e^{-t}\operatorname{Tr}e^{-tA}.}
\tag{16}
\]

Only the \(n-2\) global beta zero modes on the punctured sphere are deleted. Any Dirac zero mode in a more general topology becomes an eigenvalue one after the shift and must remain in (16).

All NS cusps have antiperiodic spinors. The spin heat operator is trace class in this case; thus cusp truncation followed by a constant-term limit equals the ordinary trace. The canonical heat prescription in [the normalization note](string-critical-normalization.md) therefore requires no additional cusp normalization here. [Stan's Theorem 13 and section 6.2](https://arxiv.org/html/2212.11793#S6.SS2) give

\[
\begin{aligned}
\operatorname{Tr}e^{-tA}
={}&\frac{V}{4\pi}\int_{\mathbb R}
r\coth(\pi r)e^{-tr^2}\,dr
-\frac{n\log2}{\sqrt{4\pi t}}\\
&+\sum_{[\gamma]}\sum_{m\geq1}
\frac{\ell_\gamma\varepsilon(\gamma)^m
e^{-(m\ell_\gamma)^2/(4t)}}
{2\sinh(m\ell_\gamma/2)\sqrt{4\pi t}},
\qquad V=2\pi(n-2).
\end{aligned}
\tag{17}
\]

Here \([\gamma]\) runs over primitive hyperbolic conjugacy classes in Stan's convention, retaining opposite orientations when they are not conjugate. Use this same index set for \(Z_\varepsilon\) in (8). The spin class function is constant on conjugacy classes and satisfies \(\varepsilon(\gamma^m)=\varepsilon(\gamma)^m\); global multiplicativity is unnecessary.

## Mellin calculation and spectral ratio

Multiply (17) by \(e^{-t}\), divide its Mellin transform by \(\Gamma(s)\), and differentiate at \(s=0\). Each contribution can be evaluated explicitly. Put

\[
f(r)=r\coth(\pi r)-|r|,
\qquad I=\int_{\mathbb R}f(r)\log(1+r^2)\,dr.
\tag{18}
\]

The identity term has zeta function

\[
\zeta_{\rm id}(s)=\frac{V}{4\pi}
\left[\frac1{s-1}
+\int_{\mathbb R}f(r)(1+r^2)^{-s}\,dr\right],
\]

so its log determinant is \(V(1+I)/(4\pi)\). The integral is convergent and satisfies

\[
0<I<\int_{\mathbb R}f(r)r^2\,dr
=4\int_0^\infty\frac{r^3}{e^{2\pi r}-1}\,dr
=\frac1{60}.
\tag{19}
\]

The cusp zeta function is

\[
\zeta_{\rm cusp}(s)
=-\frac{n\log2}{2\sqrt\pi}
\frac{\Gamma(s-1/2)}{\Gamma(s)},
\tag{20}
\]

which contributes \(-n\log2\) to the log determinant. Finally,

\[
\int_0^\infty
\frac{e^{-t-b^2/(4t)}}{\sqrt{4\pi}\,t^{3/2}}\,dt
=\frac{e^{-b}}b
\tag{21}
\]

turns the hyperbolic contribution into \(\log Z_\varepsilon(3/2)\). The absolute estimate (11) justifies exchanging its sum and integral. Thus the precise canonical all-NS determinant is

\[
\boxed{
D_\gamma(X)
=\exp\left[\frac{V}{4\pi}(1+I)-n\log2\right]
Z_\varepsilon(3/2),
\qquad e^{-C_Ln}\leq D_\gamma(X)\leq e^{C_Ln}.}
\tag{22}
\]

Its operator-scale dependence is also explicit. Since \(\int_{\mathbb R}f(r)dr=1/6\), the heat constant term gives

\[
\zeta_\gamma(0)=-\frac{5V}{24\pi}
=-\frac{5(n-2)}{12}.
\tag{23}
\]

Replacing the Laplacian by \(c\Delta\), for one fixed \(c>0\), multiplies its determinant by \(c^{-5(n-2)/12}\). The earlier negative-weight \(L^2\) gap uses \(D^\dagger D=\Delta_{\rm Teo}/2\), so its gap \(1/2\) agrees with the unit shift in (15); this fixed scale difference costs only \(e^{O(n)}\).

Combining (13) and (22) establishes

\[
\boxed{e^{-C_Ln}\leq D_\gamma/D_c\leq e^{C_Ln}}
\tag{24}
\]

on the all-NS elementary region. Consequently the full all-NS scalar conversion has an exponential upper bound if and only if the explicit \(\mathfrak G_n\) in [the normalization comparison](string-critical-normalization.md) has one, after adjusting the fixed exponential constant. The finite-dimensional Gram/puncture factor is now the sole unresolved factor of that scalar ratio.

There is also a canonical integrated consequence. The normalized linear supercurrent coefficient in [string ghost insertion](string-ghost-insertion.md) is \(A_L^n\), while its scalar nonzero ghost factor is \(D_c/D_\gamma\). The normalized antighost zero factor is punctured WP volume and the selected odd constraints have unit zero-mode Jacobian. Multiplying these specified canonical factors and integrating over the grafted elementary image therefore gives

\[
\boxed{
\int_{\mathcal U_{0,n}(L)}
\frac{D_c}{D_\gamma}\,
\|\mathcal A_{\rm lin}\|_t\,dV_{\rm WP}
\leq n!A_L^n,
}
\tag{25}
\]

with real target-momentum damping retained, and with an additional \(e^{B_Ln\alpha'|\eta|^2}\) for the two complex current legs. This uses the existing punctured-volume argument, not a grafting-Jacobian estimate. It is an integrated bound on the displayed canonical linear density; the residual Gram/puncture conversion and nonlinear slice terms are not absorbed into it.

Mixed Ramond cusps have tangential spin zero modes and continuous spectrum. Neither the ordinary-trace identification nor (17) applies to them without a separate regularized scattering comparison. The unitary hyperbolic product bound (11) remains valid, but is not by itself the full mixed-spin determinant theorem. No assertion about the nonlinear supermoduli measure, external Ramond zero-mode maps, or the exact thermal current follows from the spectral estimate alone.
