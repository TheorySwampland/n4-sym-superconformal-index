# Nonlinear static exterior with a bounded correction source

The retained Einstein, dilaton, sphere-breathing, and fixed-flux problem admits a nonlinear small-source construction on the entire black-brane exterior. The metric and scalar nonlinearities close in an explicit weighted Banach space without losing derivatives. Horizon scaling enforces the temperature and boundary clock exactly at every iteration.

The result is conditional on a small, compatible correction source map with the stated norm and Lipschitz bounds. The two-derivative nonlinearities are proved to satisfy the required estimates; a complete string-reduced correction map is not supplied by the known leading source. In particular, a finite higher-derivative action does not automatically satisfy the no-loss source hypothesis.

## Horizon-fixed geometry and retained action

Use the five-dimensional Einstein frame and fixed magnetic flux \(Q=4\) of [the breathing/flux calculation](black-brane-breathing-flux.md). Its exact two-derivative scalar potential is

\[
V(\nu)=8e^{-40\nu/3}-20e^{-16\nu/3},
\qquad U(\nu)=V(\nu)+12.
\tag{1}
\]

The scalar kinetic terms are \(-\tfrac12(\partial\Phi)^2-\tfrac{40}{3}(\partial\nu)^2\). Keep the invariant sector and field-frame qualifications of that note.

Set \(x=r/r_h\), and write

\[
f(r)=r_h^2F(x),\qquad
m(r)=r_h^4M(x),\qquad
F=x^2-\frac{M}{x^2}.
\]

Introduce

\[
F_0=x^2-x^{-2},
\qquad F=F_0(1+\eta),
\qquad M=1-(x^4-1)\eta.
\tag{2}
\]

Thus the horizon is always at \(x=1\), with \(M(1)=1\). Fix \(\chi(\infty)=0\), \(\Phi(\infty)=0\), and the nonnormalizable breathing mode to zero. Eliminate the physical horizon scale by

\[
\boxed{r_h(\eta,\chi)=\frac{e^{\chi(1)}}{1+\eta(1)}.}
\tag{3}
\]

For \(1+\eta>0\), this enforces \(T=1/\pi\), since \(F'(1)=4[1+\eta(1)]\). The boundary time normalization is already fixed by \(\chi(\infty)=0\). The dependence of any correction source on the physical radius is evaluated using (3); there is no independent horizon-radius fixed-point variable.

## Exact retained radial equation

Factor the correction strength as \(\epsilon\), and denote its mixed Einstein components by \(S_\tau,S_r,S_x\), with scalar sources \(J_\Phi,J_\nu\). Define

\[
K=\frac14(\Phi')^2+\frac{20}{3}(\nu')^2,
\qquad
q_0=\frac{S_\tau-S_r}{F_0}.
\tag{4}
\]

The exact two-derivative equations with these correction sources are

\[
\begin{aligned}
M'&=\frac23x^3\left(FK+\frac U2-\epsilon S_\tau\right),\\
\chi'&=-\frac23xK+\frac{\epsilon xq_0}{3(1+\eta)},\\
(x^3Fe^{-\chi}\Phi')'&=\epsilon x^3e^{-\chi}J_\Phi,\\
(x^3Fe^{-\chi}\nu')'&=x^3e^{-\chi}
\left(\frac3{80}V'(\nu)+\epsilon J_\nu\right).
\end{aligned}
\tag{5}
\]

The scalar stress and potential have not been frozen at their background values. At the horizon these equations imply

\[
1+\eta(1)=1-\frac{U(\nu(1))}{12}
+\frac{\epsilon S_\tau(1)}6,
\tag{6}
\]

\[
\Phi'(1)=\frac{\epsilon J_\Phi(1)}{4(1+\eta(1))},
\qquad
\nu'(1)=\frac{(3/80)V'(\nu(1))+\epsilon J_\nu(1)}
{4(1+\eta(1))}.
\tag{7}
\]

Consequently the scalar boundary conditions are regularity conditions, not independent arbitrary Neumann data.

The correction source must satisfy the nonlinear radial Noether identity

\[
\boxed{
S_r'+\left(\frac{F'}{2F}-\chi'\right)(S_r-S_\tau)
+\frac3x(S_r-S_x)
=-\frac12J_\Phi\Phi'-\frac{40}{3}J_\nu\nu'.}
\tag{8}
\]

This identity follows by varying the correction functional covariantly, with the scalar-source normalizations used in (5). On the scalar equations, the divergence of their retained stress cancels the right side of (8). The remaining spatial Einstein equation then follows from the \(\tau\), radial, and scalar equations by the Bianchi identity. Separate conservation of the correction stress would be the wrong nonlinear condition.

The apparent tip pole in (8) is removable because \(S_r-S_\tau=-F_0q_0\). In particular \(F_0F'/F=F_0'+F_0\eta'/(1+\eta)\) is regular. Solving (8) algebraically for \(S_x\) preserves weight eight, with at most one fewer ordinary derivative than the independent source entries. This observation bounds the remaining component; it does not replace the requirement that the supplied physical correction obey the identity.

## Weighted Banach space

For an integer \(k\geq2\), define

\[
\|f\|_{k,\delta}
=\sum_{j=0}^k\sup_{x\geq1}x^{\delta+j}|\partial_x^jf(x)|.
\tag{9}
\]

Functions and the displayed derivatives extend continuously to \(x=1\). The metric uses a graph norm, while the scalars have one additional ordinary derivative:

\[
\boxed{
\begin{aligned}
\|Z\|_X={}&\|\eta\|_{k,4}+\|F_0\eta'\|_{k,3}
+\|\chi\|_{k+1,8}\\
&+\|\Phi\|_{k+1,4}+\|\nu\|_{k+1,8},
\qquad Z=(\eta,\chi,\Phi,\nu).
\end{aligned}}
\tag{10}
\]

This is a Banach space with the boundary conditions above. The graph condition controls the derivative actually entering the equations at the horizon, rather than dividing it by the vanishing lapse. In particular \(F_0\eta'\) vanishes at the tip, since \(\eta\) is \(C^1\) there.

The correction source space is

\[
\boxed{
\|\mathcal S\|_Y
=\|S_\tau\|_{k,8}+\|q_0\|_{k,10}
+\|J_\Phi\|_{k,8}+\|J_\nu\|_{k,12}.}
\tag{11}
\]

These weights also accommodate the nonlinear retained stress. A normalizable dilaton has \(\Phi'=O(x^{-5})\), so \(F(\Phi')^2=O(x^{-8})\), and its contribution gives \(\chi=O(x^{-8})\). The breathing nonlinear source begins at weight twelve through the metric factor multiplying its \(x^{-8}\) normalizable mode. The known leading string source decays faster than every required entry of (11).

## Explicit hypothesis on the correction

For \(\|Z\|_X\leq\delta_0\), suppose the complete specified correction defines a map

\[
\mathcal S_\epsilon(Z)=(S_\tau,q_0,J_\Phi,J_\nu)\in Y
\]

with constants \(M,L\) independent of sufficiently small \(\epsilon\), such that

\[
\|\mathcal S_\epsilon(Z)\|_Y\leq M,
\qquad
\|\mathcal S_\epsilon(Z)-\mathcal S_\epsilon(\widetilde Z)\|_Y
\leq L\|Z-\widetilde Z\|_X.
\tag{12}
\]

It must supply the regular tensor component \(S_r=S_\tau-F_0q_0\) and an \(S_x\) obeying (8). These are hypotheses on the correction evaluated in the actual global geometry, including its dependence on (3), fixed flux, and any corrected five-form constraint that has already been eliminated. They are not consequences of a flat vertex bound alone.

No source derivative beyond those in \(Y\) is assumed in the contraction. Smoothness or analyticity of the solution beyond order \(k\) requires corresponding regularity of this map. If a gauge-fixed or truncated source violates (8), the theorem does not turn its solution of two Einstein components into a complete solution.

## Removal of apparent derivative loss

Let

\[
\mathcal L_0v=\frac1{x^3}(x^3F_0v')',
\qquad \mathcal L_{32}=\mathcal L_0-32,
\]

and define

\[
D(Z)=\frac{F_0\eta'}{1+\eta}-F_0\chi',
\qquad
N(\nu)=\frac3{80}V'(\nu)-32\nu=O(\nu^2).
\tag{13}
\]

Dividing the scalar equations in (5) by \(1+\eta\) gives the exact identities

\[
\boxed{
\begin{aligned}
\mathcal L_0\Phi
&=\frac{\epsilon J_\Phi}{1+\eta}-D\Phi',\\
\mathcal L_{32}\nu
&=\frac{\epsilon J_\nu+N(\nu)-32\eta\nu}{1+\eta}
-D\nu'.
\end{aligned}}
\tag{14}
\]

No second scalar derivative occurs on the right. This avoids treating the quasilinear principal coefficient as a new differentiated source. Moreover,

\[
\|D\|_{k,3}\leq C_k\|Z\|_X,
\qquad
D\Phi'=O(x^{-8}),
\qquad D\nu',\eta\nu=O(x^{-12}),
\tag{15}
\]

while \(N(\nu)=O(x^{-16})\). The weighted product estimates follow directly from Leibniz's rule; the analytic functions \((1+\eta)^{-1}\), \(V(\nu)\), and \(N(\nu)\) are uniformly bounded on a small ball.

## Fixed-point operator

Let \(\mathcal G_0\) and \(\mathcal G_{32}\) be the exact scalar inverses in [the massless inverse](black-brane-massless-inverse.md) and [the breathing inverse](black-brane-breathing-flux.md), with zero boundary source and regular tip. Their integral formulas imply

\[
\|\mathcal G_0j\|_{k+1,4}\leq C_k\|j\|_{k,8},
\qquad
\|\mathcal G_{32}j\|_{k+1,8}\leq C_k\|j\|_{k,12}.
\tag{16}
\]

For derivatives near the tip, write a vanishing integral divided by \(x-1\) as the average of its integrand over \([1,x]\). Differentiating this average requires only the corresponding derivatives of the source. For the breathing equation, its first-order flux formula bootstraps the same estimate once the zeroth-order Green bound is known. At infinity, differentiating the convergent integral expressions retains the weights in (16).

Given \(Z\), compute the right sides

\[
g(Z)=\frac23x^3\left(FK+\frac U2-\epsilon S_\tau\right),
\qquad
h(Z)=-\frac23xK+\frac{\epsilon xq_0}{3(1+\eta)}.
\tag{17}
\]

Define the new metric variables by

\[
\eta_{\rm new}(x)=-\frac{\int_1^xg(Z)(s)ds}{x^4-1},
\qquad
\chi_{\rm new}(x)=-\int_x^\infty h(Z)(s)ds.
\tag{18}
\]

The first quotient is regular at \(x=1\). If \(\mu(x)=\int_1^xg(s)ds\), then

\[
F_0\eta_{\rm new}'=-\frac{g}{x^2}-4x\eta_{\rm new}.
\tag{19}
\]

This identity proves the graph estimate using \(g\), not one extra derivative of it. In particular \(g\in C^k_5\) gives the two metric terms in (10), and \(h\in C^k_9\) gives \(\chi_{\rm new}\in C^{k+1}_8\).

For the new scalar variables, apply (16) to the right sides of (14), evaluated on the old \(Z\). Equations (14), (18) define a map \(\mathcal T_\epsilon:X\to X\). Every retained nonlinear term has been included; only the correction map remains under hypothesis (12).

## Contraction theorem

For \(\delta\leq\delta_0\) sufficiently small, the preceding product, integral, and quotient estimates give a constant \(C\), depending on \(k\) and the fixed norms but not on \(\epsilon\), with

\[
\boxed{
\|\mathcal T_\epsilon Z\|_X
\leq C\left(|\epsilon|M+\delta^2\right),}
\tag{20}
\]

\[
\boxed{
\|\mathcal T_\epsilon Z-\mathcal T_\epsilon\widetilde Z\|_X
\leq C\left[\delta+|\epsilon|(M+L)\right]
\|Z-\widetilde Z\|_X.}
\tag{21}
\]

The term \(|\epsilon|M\) in the Lipschitz bound accounts for denominators such as \((1+\eta)^{-1}\). All other retained contributions are quadratic at the reference black brane, because \(U(0)=U'(0)=N(0)=N'(0)=0\) and scalar stress is quadratic.

Choose \(\delta=2CM|\epsilon|\). For sufficiently small \(|\epsilon|\), depending only on \(M,L,C,\delta_0\), equation (20) maps this ball to itself and (21) is at most \(1/2\). Banach's theorem gives a unique fixed point in this neighborhood and

\[
\boxed{\|Z_\epsilon\|_X\leq2CM|\epsilon|.}
\tag{22}
\]

For real sources the solution is real, with \(1+\eta\geq1/2\), \(r_h>0\), and \(F>0\) outside its simple horizon. The fixed point solves all equations (5); identity (8) supplies the remaining Einstein component. If the correction map is holomorphic in the complex Banach variables and \(\epsilon\), the fixed point is holomorphic in \(\epsilon\). Holomorphy in that parameter is optional and has not been established for the full string correction.

Near the tip, \(F=4(1+\eta_h)(x-1)+O((x-1)^2)\). The proper radial coordinate obeys \(x-1=(1+\eta_h)\rho^2+O(\rho^4)\). Using (3), the time-radial metric becomes \(d\rho^2+4\rho^2d\tau^2\) at leading order. With period \(\pi\) it is regular. Higher regularity follows from the stated function class, and smooth correction data give the corresponding smooth bootstrap. No comparison to a singular component ratio at a displaced old horizon is involved.

The ten-dimensional metric and flux are reconstructed in the same frame as before: external metric factor \(e^{-10\nu/3}\), sphere factor \(e^{2\nu}\), and fixed-flux relation (3) of the breathing/flux note, or its explicitly included corrected replacement. This reconstruction does not introduce a new integration constant.

## Two-derivative uniqueness and leading calibration

At \(\epsilon=0\), there is also a direct nonlinear uniqueness argument in the regular decaying class. Multiplying the dilaton equation by \(\Phi\) and integrating gives \(\Phi'=0\). The fixed boundary value then sets \(\Phi=0\). For the breathing field,

\[
V'(\nu)=\frac{320}{3}
\left(e^{-16\nu/3}-e^{-40\nu/3}\right),
\qquad \nu V'(\nu)\geq0.
\tag{23}
\]

Multiplying its equation by \(\nu\) gives a sum of two nonnegative integrals,
\(\int x^3Fe^{-\chi}(\nu')^2\) and
\(\int (3/80)x^3e^{-\chi}\nu V'(\nu)\), with vanishing boundary terms. Hence \(\nu=0\). Equations (5) then give \(M=1\), \(\chi=0\), and (3) sets \(r_h=1\). Thus the exact retained two-derivative problem has no additional scalar hair in this class.

The actual leading source from the preceding note lies in \(Y\). With \(\epsilon=\gamma\), its first-order solution in the present horizon-scaled coordinate is

\[
\eta_1=-75x^{-4}-75x^{-8}+285x^{-12},
\qquad \chi_1=120x^{-12},
\tag{24}
\]

together with the previously derived dilaton and breathing profiles. Equation (3) gives \(r_h=1+\gamma(120-135)+O(\gamma^2)=1-15\gamma+O(\gamma^2)\). The apparent difference from the fixed-temperature areal mass function is exactly the scaling \(M=m/r_h^4\); it is not a different physical background.

## Exact scope of the source hypothesis

This construction removes derivative loss from the actual retained Einstein/scalar geometry and potential. It does not remove derivative loss from an arbitrary higher-derivative correction functional. For example, knowing the leading \(C^4\) source at the unperturbed solution specifies \(\mathcal S_0(0)\), but does not prove that its unrestricted off-shell variation maps (10) to (11). Nor would freezing that tuple at all iterates automatically preserve the nonlinear identity (8).

The complete reduced string source would have to be shown to obey (12), with its corrected flux relation and gauge identities, in this global exterior frame. Order reduction, a stronger analytic norm, or a separately controlled nonlocal resummation may be needed to obtain such a map. None is supplied here by the finite-order background benchmark.

The proved contribution is a nonlinear global inverse framework for the retained fields, including exact temperature selection, potential, scalar stress, and a derivative-preserving contraction. Conditional on the explicit source hypotheses it gives a genuine nonlinear exterior solution. It does not establish those hypotheses for exact finite-coupling IIB or provide the all-frequency R-current continuation needed for the bounce proposition.

The scalar principal-part identity, metric graph identity, leading scaled solution, fixed-temperature horizon coefficient, and exact potential derivative were checked symbolically with `uv run --no-project --with sympy python`. The contraction estimates follow from the weighted product and inverse bounds displayed above. No separately commissioned review was performed.
