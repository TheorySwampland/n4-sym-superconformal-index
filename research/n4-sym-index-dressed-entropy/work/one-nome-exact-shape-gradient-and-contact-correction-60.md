# Exact shape gradient and contact correction

Date: 2026-10-27. Batch 60, clean baseline `7cf92a3`. The exploration entry was read in full. This note supplies an exact obstruction to interpreting the batch-59 cell optimizer as a physical saddle and a corrected finite upper-bound objective. It does not rerun that optimizer, certify its value near 1.8, or claim a pressure comparison. The companion [collective-flow construction](one-nome-regularized-collective-flow-60.md) treats a different contour family that depends on the complete empirical force.

The [batch-59 outcome](one-nome-shaped-cycle-outcome-59.md) retained all four physical phases, the positive vector variance, and the whole joint cycle. Those properties remain in force here. The gravitational comparison interval is the previously established \((0.30682646,0.306827)\); no gravitational calculation is repeated.

## Physical variation

Write the complete even additive pair product and its logarithmic force as

\[
\mathcal W(\zeta)=W(e^{i\zeta}),\qquad
K(\zeta)=\partial_\zeta\log\mathcal W(\zeta),\qquad
K(-\zeta)=-K(\zeta).
\tag{1}
\]

All quantities use

\[
p=e^{-1/17+i\alpha},\quad x_j=e^{-1+i\beta_j},\quad
q=x_1x_2x_3/p,
\quad
W(z)=-z^{-1}\theta(z;p)\theta(z;q)
\prod_{j=1}^3\Gamma_e(x_jz;p,q)\Gamma_e(x_j/z;p,q).
\tag{2}
\]

No first-mode replacement is made. On a graph \(\gamma(t)=t+iH(t)\), with \(\operatorname{osc}H<1\), let

\[
\mathscr E_H(\rho)=\frac12\iint
\log|\mathcal W(\gamma(t)-\gamma(s))|\,d\rho(t)d\rho(s),
\quad
F_\rho(t)=\operatorname{PV}\int K(\gamma(t)-\gamma(s))\,d\rho(s).
\tag{3}
\]

For a smooth density and a variation supported away from an unprescribed vector-contact singularity, differentiation gives the exact identity

\[
\begin{aligned}
D_H\mathscr E_H(\rho)[\eta]
&=-\frac12\iint\operatorname{Im}K(\gamma(t)-\gamma(s))
[\eta(t)-\eta(s)]\,d\rho(t)d\rho(s)\\
&=-\int\eta(t)\operatorname{Im}F_\rho(t)\,d\rho(t).
\end{aligned}
\tag{4}
\]

The first line cancels the diagonal principal singularity before integration. At a vector contact, (4) is used only with a specified limiting prescription for the actual curve; different sheet currents cannot be inserted independently. The formula follows directly from \(\delta\gamma=i\eta\), the real part of the holomorphic logarithmic derivative, and oddness of \(K\).

Consequently a degree-\(d\) sine optimization controls only

\[
\int\sin(kt)\operatorname{Im}F_\rho(t)\,d\rho(t),
\qquad 1\le k\le d.
\tag{5}
\]

It does not control the norm of the full force. A small gradient of a regularized energy further controls the regularized force in (5), which need not approximate the physical force.

The original real first-trace constraint is also relevant. Put
\(U_\rho(t)=\int\log|\mathcal W(\gamma(t)-\gamma(s))|d\rho(s)\).
At a smooth interior maximizer over densities satisfying
\(\int\cos t\,d\rho=r\), \(\int\sin t\,d\rho=0\), the variational equation is

\[
U_\rho(t)=c+\lambda\cos t+\mu\sin t,
\qquad
\operatorname{Re}\bigl[(1+iH'(t))F_\rho(t)\bigr]
=-\lambda\sin t+\mu\cos t
\tag{6}
\]

on the occupied interior. Even after unrestricted shape stationarity gives \(\operatorname{Im}F_\rho=0\), (6) leaves the constraint force \(-\lambda\sin t+\mu\cos t\). Where a differentiable constrained envelope and an interior optimal \(r\) exist, its derivative in \(r\) is \(\lambda\). An actual saddle therefore requires the constraint multipliers to disappear as well. These are conditional Euler equations, not existence assertions.

## Exact cell-density obstruction

Suppose the density with respect to \(dt\) is piecewise constant on a uniform angular grid and has a nonzero jump
\(\Delta\rho_b=\rho(b+)-\rho(b-)\) at a cell boundary \(b\). Let \(H\) be any smooth graph shape. The complete pair product has its collision zero of order two, so

\[
K(\zeta)=\frac2\zeta+O(1)\quad(\zeta\longrightarrow0).
\tag{7}
\]

The collision contribution to the force therefore obeys

\[
F_\rho(t)
=\frac{2\Delta\rho_b}{1+iH'(b)}\log|t-b|+O(1)
\quad(t\longrightarrow b),
\tag{8}
\]

provided no translated vector divisor connects this target boundary to another density jump. To check the sign and coefficient, integrate \(1/(t-s)\) separately over \((b-\varepsilon,b)\) and \((b,b+\varepsilon)\): the logarithmic coefficients are \(-\rho(b-)\) and \(+\rho(b+)\). Replacing \(\gamma(t)-\gamma(s)\) by \(\gamma'(b)(t-s)\) changes only the bounded remainder.

For completeness, an off-diagonal simple vector zero whose source point lies in the interior of a constant-density cell gives a locally bounded Cauchy integral, possibly with a sheet jump. In a local source coordinate its singular part is a nonzero constant times
\(\int_{-\varepsilon}^{\varepsilon}(z-s)^{-1}ds\).
The two endpoint logarithms remain bounded as \(z\to0\); crossing the source arc can change their difference by a finite multiple of \(2\pi i\). Thus an interior contact cannot cancel the logarithm in (8). A logarithm of that type can come from an off-diagonal divisor only when the source point is another density boundary.

At the actual batch-59 source,

\[
\alpha=\frac{3209109977740863}{10^{16}}\ne0.
\tag{9}
\]

Inside \(|\operatorname{Im}(\gamma(t)-\gamma(s))|<1\), the only off-diagonal vector zeros are the finitely many \(p^{\pm n}\) allowed by \(n/17<1\). A boundary-to-boundary contact on a uniform grid of \(M\) cells would require

\[
\frac{2\pi k}{M}=n\alpha+2\pi l,
\qquad k,l\in\mathbb Z,\quad n\in\mathbb Z\setminus\{0\}.
\tag{10}
\]

This is impossible: the right-side condition would equate the nonzero rational \(n\alpha\) with a rational multiple of \(\pi\). The \(q\)-vector zeros lie outside this height tube because \(-\log|q|=50/17>1\); the chiral factors have no zero or pole in the tube. Hence the nonresonance needed for (8) holds for every smooth graph in this family, without a global vector-clearance calculation.

The saved nonuniform cell density, interpreted as in the batch-59 force diagnostic by clipping tiny negative numerical weights and normalizing, has nonzero cell jumps. Equation (8) proves that **no smooth change of its graph shape can make it an exact physical saddle**. It also cannot solve the smooth constrained equation (6), whose right side is bounded. At a boundary with \(H'(b)=0\), the divergent term can be purely real; this does not remove the full-force obstruction.

This statement concerns a fixed piecewise-constant density ansatz. Such cells can still approximate an upper variational problem, and a sequence of refined cell approximations can converge to a smooth equilibrium. It does not obstruct a continuous density, a square-root endpoint law, or the full graph-cycle construction. It does show that increasing only the nine shape modes cannot repair the saved density into a saddle. The actual-saddle continuation needs an appropriate continuous density and the complete contour prescription.

## Exact heat remainder

For either nome \(s=e^{-\ell+i\alpha_s}\), let
\(\mathbb T_s=\mathbb R^2/\langle(2\pi,0),(\alpha_s,\ell)\rangle\), with area \(A_s=2\pi\ell\). Use the Green function and heat kernel normalized by

\[
-\Delta G_s=2\pi(\delta_0-A_s^{-1}),\qquad
G_{s,u}=e^{u\Delta}G_s,
\qquad
K_{s,v}(x)=\frac1{4\pi v}
\sum_{\lambda\in\Lambda_s}e^{-|x+\lambda|^2/(4v)}.
\tag{11}
\]

The exact identity is

\[
G_s-G_{s,u}=2\pi\int_0^u(K_{s,v}-A_s^{-1})\,dv.
\tag{12}
\]

Let \(\mu_s\) be the pushforward of \(\rho\) by \(t\mapsto(t,H(t))\) to this torus, and put

\[
J_s(v)=\iint K_{s,v}(x-y)\,d\mu_s(x)d\mu_s(y)
=\|e^{v\Delta/2}\mu_s\|_{L^2(\mathbb T_s)}^2.
\tag{13}
\]

Let \(\mathscr E_u\) denote the exact continuum energy with both \(G_s\) replaced by \(G_{s,u}\), retaining the positive variance, all constants, and every chiral mode. Then, whenever the original logarithmic energy is finite,

\[
\boxed{\quad
\mathscr E_H(\rho)
=\mathscr E_u(\rho)
-\pi\sum_{s=p,q}\int_0^u[J_s(v)-A_s^{-1}]\,dv.
\quad}
\tag{14}
\]

The integrands are nonnegative by the constant Fourier mode and decrease with \(v\). For a finite-energy graph measure their singularity at zero is integrable. Thus the continuum heat energy is an upper energy, and its omitted term has a definite sign. Differentiating (14), where justified, gives the exact missing contribution to (4). A bound on the value of this positive remainder gives no bound on its shape derivative.

One elementary local model makes the derivative issue quantitative. For smooth compactly supported densities on two parallel segments near a simple translated vector zero, the singular cross interaction reduces, after a linear coordinate change, to

\[
V(\delta)=\int_{\mathbb R} C(v)\log\sqrt{v^2+\delta^2}\,dv,
\qquad
V'(\delta)=\int_{\mathbb R}\frac{\delta C(v)}{v^2+\delta^2}\,dv,
\qquad
\lim_{\delta\to0^\pm}V'(\delta)=\pm\pi C(0).
\tag{15}
\]

Here \(C\) is the smooth overlap correlation and \(C(0)>0\). These limits are the elementary Poisson-kernel approximation to the identity. Any fixed positive heat time makes the corresponding interaction a smooth even function of \(\delta\), whose derivative at zero is zero. Hence an arbitrarily small separation can leave a force error approaching \(\pi C(0)\), even as the associated value discrepancy becomes small when the heat time is reduced. This is a mechanism available near translated vector contacts, not a claim that all of the saved numerical residual has been assigned to it. Finite mode projection, cell jumps, and quadrature remain separate effects in that saved calculation.

## Finite contact correction

The overlap in (14) can be retained through finite localized features instead of discarded or inferred from a force sample. Choose fixed \(0<a<u\), a partition
\(a=v_0<v_1<\cdots<v_J=u\), and for every \((s,j)\) a finite orthonormal family of real, mean-zero functions \(\psi_{s,j,l}\) in \(L^2(\mathbb T_s)\). Define the smooth one-variable features

\[
B_{s,j,l}(t)
=\bigl(e^{v_j\Delta/2}\psi_{s,j,l}\bigr)(t,H(t)),
\qquad
Q_{s,j}(\rho)=\sum_l\left|\int B_{s,j,l}(t)d\rho(t)\right|^2.
\tag{16}
\]

Bessel's inequality and monotonicity of (13) give

\[
\int_a^u[J_s(v)-A_s^{-1}]\,dv
\ge\sum_{j=1}^J(v_j-v_{j-1})Q_{s,j}(\rho).
\tag{17}
\]

The projected quantity \(Q_{s,j}\) itself need not be monotone. The proof uses the monotone full quantity \(J_s(v)\ge J_s(v_j)\) on each interval, and only then projects at its right endpoint.

Thus a corrected finite upper energy is

\[
\mathscr E_H(\rho)\le
\mathscr E_u(\rho)
-\pi\sum_{s,j}(v_j-v_{j-1})Q_{s,j}(\rho).
\tag{18}
\]

For localized contact resolution, take a finite measurable partition \(R_l\) of the torus and project onto its cellwise-constant functions, including the constant mode. If
\(b_l(x)=e^{v_j\Delta/2}\mathbf1_{R_l}(x)\), the mean-zero projection norm is explicitly

\[
Q_{s,j}(\rho)=
\sum_l\frac{\left[\int b_l(t,H(t))d\rho(t)-|R_l|/A_s\right]^2}{|R_l|}.
\tag{19}
\]

This is exactly a finite sum of negative squares in (18). The cells may be concentrated around the relevant curve images and their contacts. The features are Gaussian cell integrals on the flat torus, with positive periodized Gaussian tails. At positive \(v_j\), their values and derivatives admit direct interval enclosures. They do not involve a branch choice for a logarithmic force.

Truncate the already heat-weighted Green features at time \(u\) to any finite set and the chiral sum at \(M\), as in the [complete Green certificate](one-nome-fixed-trace-green-dual-59.md). Dropping other negative Green squares remains favorable. Append
\(\sqrt{\pi(v_j-v_{j-1})}B_{s,j,l}\) to the negative-feature vector. The same finite PSD/Jensen scalar dual applies without a new concavity assumption. This yields a complete-source finite upper certificate that actually retains selected heat-overlap information. A stationary point of this upper objective is still not automatically a physical saddle; an upper certificate only needs its global bound.

## Finite-rank accounting

The continuum statement (18) must not be applied to an atomic empirical measure with its divergent unregularized diagonal. The correct finite-rank estimate retains the positive lower time \(a\). Write

\[
C_{\rm vec}=\frac{\ell_p+\ell_q}{24},\qquad
\kappa=\frac12\left(\ell_p^{-1}+\ell_q^{-1}\right),\qquad
S_{\rm chi}=\sum_{m\ge1}\frac{h_m}{m},\qquad
h_m=\frac{\sum_jx_j^m-\sum_{j<k}(x_jx_k)^m}{(1-p^m)(1-q^m)}.
\tag{20}
\]

Let \(\mathcal F_{u,\mathrm{fin}}\) be the finite-feature energy obtained from \(\mathscr E_u\) by retaining any heat-Green head, the exact positive variance, a chiral head, and all the correction squares in (18), with the explicit chiral tail added. For pair-height spread \(\omega<1\), one such tail is

\[
T_M(\omega)=\frac{128e^{-(M+1)(1-\omega)}}{(M+1)(1-e^{-(1-\omega)})}.
\tag{21}
\]

For every configuration \(\gamma(t_1),\ldots,\gamma(t_N)\) on this graph and its empirical probability measure \(\rho_N\),

\[
\begin{aligned}
\log\left|\prod_{i<j}\mathcal W(\gamma(t_i)-\gamma(t_j))\right|
\le{}&N^2[\mathcal F_{u,\mathrm{fin}}(\rho_N)+\kappa a]\\
&+N\left[-C_{\rm vec}-\kappa a+
\frac{G_{p,a}(0)+G_{q,a}(0)}2-\operatorname{Re}S_{\rm chi}\right].
\end{aligned}
\tag{22}
\]

To prove (22), use positivity of the heat kernel only on \((0,a)\) in the off-diagonal pair sum, then use (17) on \([a,u]\) after adding and subtracting the empirical diagonal. For each nome, the diagonal identity

\[
\pi\int_a^u[K_{s,v}(0)-A_s^{-1}]\,dv
=\frac{G_{s,a}(0)-G_{s,u}(0)}2
\tag{23}
\]

combines with the heat-\(u\) diagonal to give exactly the heat-\(a\) diagonal in (22). The small-time pointwise cost is \(a/(2\ell_s)\) in the rate, not \(u/(2\ell_s)\). No unregularized self-energy has been substituted. Coincident points have a vanishing physical product, so their upper bound follows by a limit as well.

For a globally patched shape \(H(r,t)\) satisfying the batch-59 regularity assumptions, suppose the finite scalar dual bounds
\(\mathcal F_{u,\mathrm{fin}}\le U\) uniformly in \(r\), both moment constraints, and the required four-phase domain. The complete joint cycle then obeys

\[
\begin{aligned}
\log|\mathcal I_N|\le{}&N^2(U+\kappa a)\\
&+N\left[-C_{\rm vec}-\kappa a+
\frac{G_{p,a}(0)+G_{q,a}(0)}2-\operatorname{Re}S_{\rm chi}
+\frac12\log(1+T^2)\right]\\
&+(N-1)\log|\mathcal C|-\log N!+3\log(1+D),
\end{aligned}
\tag{24}
\]

where \(T=\|H_t\|_\infty\), \(D=T+\|H_r\|_\infty+T/r_0\), and \(\mathcal C=\exp\sum_m f_m/m\). The positive variance, complete source, Jacobian, and physical scalar have all been retained. The existing Gaussian-lattice diagonal bound applies at the fixed positive time \(a\). The exact SU constraint and fixed holomorphic coarea insertions are preserved by the same joint graph homotopy as before.

Equation (24) is the promised corrected finite certificate. It requires a certified global finite dual; none was evaluated in this batch. The actual comparison remains open. The concrete change in the next step is to use smooth physical density and inherited contact data for a saddle calculation, or to optimize and certify a finite upper objective such as (18) or the companion collective-flow objective without interpreting its numerical optimizer as a saddle.

## Scope and verification

All results above are analytic. No old optimization, source scan, vector-clearance calculation, or numerical pressure calculation was run. Mechanical checks cover new-file equation delimiters, distinct equation tags, control characters, and local links after the companion note is available. No earlier-batch file, report, or commit is changed by this branch.
