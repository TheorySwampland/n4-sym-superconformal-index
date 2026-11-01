# Nonlinear massive response in an analytic radial algebra

A massive scalar with cubic and quartic self-interactions has a unique small static solution on the Euclidean black brane at sufficiently large mass. The contraction can be performed in one analytic Banach algebra, with no analytic-radius loss in the resolvent or the nonlinear product. The solution has a uniform Gevrey-2 expansion in the inverse squared mass. Its pairing with the previously controlled Maxwell source gives a genuinely nonlinear current contribution and a uniform logarithmic-frequency remainder.

The analytic algebra uses hyperbolic isometry derivatives. This is necessary because the exact solution can contain a noninteger power at the AdS boundary even when the forcing is a polynomial in \(x\). Ordinary holomorphy in \(x\) at zero is appropriate for the formal coefficients, but is not imposed on the exact solution.

## Nonlinear model

Keep the static radial operator and measure

\[
P=-x^2\partial_x[(1-x)\partial_x],
\qquad H=L^2((0,1),dx/x^2),
\qquad m=ML/4,
\qquad h=m^{-2}.
\]

Consider

\[
\boxed{(m^2+P)\phi+g_2\phi^2+g_3\phi^3=J,
\qquad J(x)=x^2F(x).}
\tag{1}
\]

The equation comes from cubic and quartic scalar interactions \(g_2\phi^3/3+g_3\phi^4/4\). The forcing quotient \(F\) is bounded and holomorphic on \(\Omega_\delta=\{z:\operatorname{dist}(z,[0,1])<\delta\}\), \(0<\delta\leq1\), with norm \(M_\delta\). Couplings are fixed and bounded as \(m\to\infty\). The contraction establishes the branch connected to \(\phi=0\) as \(h\to0\); it does not assert uniqueness of arbitrarily large solutions of a nonconvex potential.

## Hyperbolic analytic algebra

Set \(z=2/x-1=\cosh\eta\). The radial operator becomes the positive Laplacian on the hyperbolic plane of curvature minus one. Work first with the full plane and measure \(dV/(4\pi)\). Its radial \(L^2\) norm is exactly \(H\), because \(dV=\sinh\eta\,d\eta\,d\vartheta\) and \(dx/x^2=dz/2\). Define

\[
X=L^\infty(\mathbb H^2)\cap L^2(\mathbb H^2,dV/(4\pi)),
\qquad \|f\|_X=\max(\|f\|_\infty,\|f\|_2).
\]

This is a Banach algebra with \(\|fg\|_X\leq\|f\|_X\|g\|_X\). Use the Killing generators

\[
\begin{aligned}
X_0&=\partial_\vartheta,\\
X_1&=\cos\vartheta\,\partial_\eta
-\coth\eta\sin\vartheta\,\partial_\vartheta,\\
X_2&=\sin\vartheta\,\partial_\eta
+\coth\eta\cos\vartheta\,\partial_\vartheta.
\end{aligned}
\]

Their polar-coordinate singularities at \(\eta=0\) are removable as vector fields on the plane. Direct multiplication gives the Casimir identity

\[
P=-X_1^2-X_2^2+X_0^2,
\qquad [P,X_i]=0.
\tag{2}
\]

For all ordered words \(w\) of length \(k\) in these three generators, put

\[
D_k(f)=\sum_{|w|=k}\|X_wf\|_X,
\qquad
\|f\|_\tau=\sum_{k\geq0}\frac{\tau^k}{k!}D_k(f).
\tag{3}
\]

The space \(\mathcal B_\tau\) of finite-norm functions is complete when derivatives are defined distributionally and closed in \(X\). Its radial subspace is closed. The sum contains all \(3^k\) words, so generator multiplicities are already included in this norm.

Three estimates are central. First, wordwise Leibniz expansion gives

\[
D_k(fg)\leq\sum_{j=0}^k\binom kjD_j(f)D_{k-j}(g),
\qquad
\boxed{\|fg\|_\tau\leq\|f\|_\tau\|g\|_\tau.}
\tag{4}
\]

Second, the positive heat semigroup is contractive on both \(L^\infty\) and \(L^2\). Its isometry invariance gives commutation with every Killing word. The Laplace representation of the massive resolvent therefore gives

\[
\boxed{\|(m^2+P)^{-1}f\|_\tau\leq m^{-2}\|f\|_\tau.}
\tag{5}
\]

Third, powers of the Casimir use a subset of the words already counted in (3):

\[
D_k(P^Nf)\leq D_{k+2N}(f).
\]

For \(0\leq\tau'<\tau\), the binomial inequality

\[
\tau^{k+2N}\geq
\binom{k+2N}{2N}(\tau-\tau')^{2N}(\tau')^k
\]

yields the controlled radius loss

\[
\boxed{\|P^Nf\|_{\tau'}
\leq\frac{(2N)!}{(\tau-\tau')^{2N}}\|f\|_\tau.}
\tag{6}
\]

In particular, there is no assumption that the earlier spectral norm \(\|e^{\tau\sqrt P}f\|\) is an algebra. The product estimate used here is the explicit identity (4).

## Curvature forcing belongs to the algebra

Noncompact isometry generators require a uniform estimate at large radius. Embed the hyperbolic plane as \(Z_0^2-Z_1^2-Z_2^2=1\), \(Z_0>0\), with \(x=2/(1+Z_0)\). The three generators are represented by two boosts and one spatial rotation, each with Euclidean matrix norm one.

Choose

\[
\epsilon=\min(1/2,\delta/4),
\qquad r=\log(1+\epsilon/\sqrt2).
\]

For a product of complexified isometries \(g=\prod_j\exp(t_jX_{i_j})\) with \(\sum_j|t_j|\leq r\),

\[
|(gZ)_0-Z_0|\leq\epsilon Z_0,
\qquad
|x_g|\leq2x,
\qquad |x_g-x|\leq\delta/2,
\quad x_g=\frac2{1+(gZ)_0}.
\]

These estimates are uniform for all \(Z_0\geq1\): use \(\|g-I\|\leq e^r-1\) and \(\|Z\|\leq\sqrt2 Z_0\). Consequently

\[
|J(gZ)|\leq4M_\delta x^2,
\qquad
\|J\circ g\|_X\leq4M_\delta.
\]

The preserved \(x^2\) decay controls the noncompact \(L^2\) integral as well as the supremum. Multivariable Cauchy estimates with radii \(r/k\), followed by \(k^k\leq e^kk!\), give

\[
\|X_wJ\|_X\leq4M_\delta(e/r)^kk!,
\qquad
\boxed{\|J\|_\tau\leq
\frac{4M_\delta}{1-3e\tau/r},
\quad 0<\tau<r/(3e).}
\tag{7}
\]

This establishes a positive, mass-independent analytic radius for every source considered in [the summed-curvature theorem](analytic-curvature-source.md).

## Same-norm nonlinear contraction

Choose such a \(\tau\), let \(A_\tau=\|J\|_\tau\), and set \(R=2hA_\tau\). Equation (1) is the fixed-point problem

\[
\phi=\mathcal T_h(\phi)
=(m^2+P)^{-1}(J-g_2\phi^2-g_3\phi^3).
\]

On the ball \(\|\phi\|_\tau\leq R\), (4)–(5) give Lipschitz constant

\[
q=h(2|g_2|R+3|g_3|R^2)
=4|g_2|A_\tau h^2+12|g_3|A_\tau^2h^3.
\tag{8}
\]

If \(q\leq1/2\), the map preserves the ball and contracts it. There is therefore a unique small solution in \(\mathcal B_\tau\), with \(\|\phi\|_\tau\leq2hA_\tau\). The iteration preserves rotations, so this solution is radial and solves the original black-brane equation. The constants are uniform when the source width and norm and the couplings are uniformly bounded.

The analytic space includes the resolvent's allowed \(x^{h_M}\) boundary term, with \(h_M=1/2+\sqrt{m^2+1/4}\). That exponent is generally noninteger. The solution is smooth at the hyperbolic origin, corresponding to the regular Euclidean horizon, and excludes the growing nonnormalizable boundary branch. No Taylor-series condition at \(x=0\) is imposed on the exact solution.

## Nonlinear Gevrey expansion

Write formally \(\phi=\sum_{k\geq1}h^k\phi_k\). The equation determines

\[
\begin{aligned}
\phi_1&=J,\\
\phi_k&=-P\phi_{k-1}
-g_2\!\!\sum_{i+j=k-1}\phi_i\phi_j
-g_3\!\!\sum_{i+j+\ell=k-1}\phi_i\phi_j\phi_\ell,
\end{aligned}
\tag{9}
\]

where all summed indices are positive. In particular,

\[
\phi_2=-PJ,\qquad
\phi_3=P^2J-g_2J^2,
\]

\[
\phi_4=-P^3J+g_2P(J^2)+2g_2J(PJ)-g_3J^3.
\tag{10}
\]

Here is an explicit majorant that includes the nonlinear products. Put \(\phi=h x^2U\) in the formal equation, so

\[
U+hQU+g_2h^2x^2U^2+g_3h^3x^4U^3=F,
\]

with \(Q=x^{-2}Px^2\) given in [the analytic source calculation](analytic-curvature-source.md). For a holomorphic function use the Nagumo norms

\[
\|u\|_p=\sup_{z\in\Omega_\delta}
d(z)^p|u(z)|,
\qquad d(z)=\operatorname{dist}(z,\partial\Omega_\delta).
\]

They obey \(\|uv\|_{p+q}\leq\|u\|_p\|v\|_q\) and \(\|u'\|_{p+1}\leq e(p+1)\|u\|_p\). The polynomial coefficients of \(Q\) give

\[
\|Qu\|_{p+2}\leq C_Q(p+1)(p+2)\|u\|_p,
\qquad C_Q=8e^2+14e+5.
\]

For \(U=\sum h^nu_n\), set \(\alpha_n=\|u_n\|_{2n}/(2n)!\). A positive coefficient majorant has generating equation

\[
\mathcal A(z)=M_\delta+C_Qz\mathcal A
+D_2z^2\mathcal A^2+D_3z^3\mathcal A^3,
\quad
D_2=4|g_2|\delta^4,
\quad D_3=16|g_3|\delta^6.
\tag{11}
\]

For example, \(B_0=16(1+C_Q+D_2M_\delta+D_3M_\delta^2)\) makes the right-hand side a contraction on \(|\mathcal A|\leq2M_\delta\), \(|z|\leq B_0^{-1}\). Cauchy's coefficient estimate then gives \(\alpha_n\leq2M_\delta B_0^n\). On the real interval, \(d(x)=\delta\). With \(A=B_0/\delta^2\geq1\), and an enlarged constant \(C\geq\max(2M_\delta,A_\tau,1)\),

\[
\boxed{\|\phi_k\|_X\leq C A^{k-1}(2k-2)!,
\qquad \|P\phi_N\|_X\leq C A^N(2N)!.}
\tag{12}
\]

The exact solution need not be holomorphic in \(x\) at zero for this coefficient argument: only the recursively defined coefficients are used in (11).

## Uniform remainder at every order

Let \(\phi^{[N]}=\sum_{k=1}^Nh^k\phi_k\), and choose a mass threshold such that the contraction condition holds with \(C\) in place of \(A_\tau\). For

\[
N\leq\frac1{12\sqrt{Ah}},
\]

the coefficient sequence (12) shows that \(\phi^{[N]}\) also lies in the ball \(\|\phi\|_X\leq2Ch\). Its equation residual

\[
E_N=(h^{-1}+P)\phi^{[N]}
+g_2(\phi^{[N]})^2+g_3(\phi^{[N]})^3-J
\]

starts at order \(h^N\). The factorial convolution estimates

\[
\sum_{i=0}^k(2i)!(2k-2i)!\leq3(2k)!,
\qquad
\sum_{i+j+\ell=k}(2i)!(2j)!(2\ell)!\leq9(2k)!
\]

control the quadratic and cubic tails. Up through degree \(3N\), their consecutive majorants have ratio at most \(36AhN^2\leq1/4\). Consequently, with

\[
C_R=C+4|g_2|C^2+12|g_3|C^3,
\]

one has \(\|E_N\|_X\leq C_R A^N(2N)!h^N\). Apply the exact resolvent to the difference equation and absorb the nonlinear Lipschitz term using \(q\leq1/2\):

\[
\|\phi-\phi^{[N]}\|_X\leq2h\|E_N\|_X.
\]

The estimate extends to every truncation order with a mass threshold independent of \(N\). Put \(N_0=\lfloor(12\sqrt{Ah})^{-1}\rfloor\), \(B=576A\), and require \(h\leq(576A)^{-1}\). For \(N\geq N_0\), the majorant \(h^{N+1}B^N(2N)!\) increases by a factor at least four. Telescoping from \(N_0\), using (12) for the added terms, gives

\[
\boxed{
\left\|\phi(h)-\sum_{k=1}^Nh^k\phi_k\right\|_X
\leq2C_R B^N(2N)!h^{N+1},
\qquad N\geq0.
}
\tag{13}
\]

This is a Gevrey-2 remainder theorem for the nonlinear solution, rather than only a bound on its formal coefficients. Optimal truncation gives an upper error of order \(h^{3/4}e^{-c/\sqrt h}\), with \(c>0\) determined by the source and coupling bounds. The argument supplies an upper Gevrey order; it does not prove that nonlinear cancellations cannot improve that order in a special model.

## A nonzero nonlinear current contribution

Couple the scalar to the Maxwell invariant by a probe term \(\zeta\phi F^2\), with its fixed normalization absorbed into \(\zeta\). The coefficient linear in \(\zeta\) of the current response is the pairing

\[
\mathcal E_n(h)=\int_0^1g_n(x)\phi(h,x)\frac{dx}{x^2}.
\tag{14}
\]

All scalar self-interactions in (1) are included in \(\phi\). The function \(g_n\) is the classical Maxwell insertion, so (14) specifies the first variation in the probe coupling, rather than assuming that the Maxwell profile remains classical at finite \(\zeta\).

For the explicit source \(J=x^2\),

\[
\phi_3=4x^2-32x^3+(36-g_2)x^4.
\]

Relative to the linear massive model, the leading nonlinear response is therefore

\[
\boxed{
\mathcal E_n(h)-\mathcal E_n^{\rm linear}(h)
=-g_2h^3\int_0^1g_n(x)x^4\frac{dx}{x^2}+O(h^4).
}
\tag{15}
\]

For real Matsubara \(n\geq1\), \(g_n>0\) on the open radial interval. Thus the coefficient in (15) is nonzero whenever \(g_2\ne0\). This is a concrete nonlinear response, with a controlled error.

On \(\operatorname{Re}n=\sigma\in(1/2,1)\), the established bound \(\|g_n\|_H\leq C_\sigma(1+|n|)^{14}\) and (13) give

\[
\boxed{
\left|\mathcal E_n(h)-\sum_{k=1}^Nh^k
\int g_n\phi_k\frac{dx}{x^2}\right|
\leq2C_\sigma C_R(1+|n|)^{14}
B^N(2N)!h^{N+1}.
}
\tag{16}
\]

The logarithmic-frequency window and the exponentially damped Euclidean contour are therefore controlled exactly as in the linear model. The theorem introduces no frequency-dependent normalization of the boundary current.

## Nonlinear weighted tower with mixing

The sufficient majorant for an interacting scalar tower can also be stated explicitly. Let \(m_\ell=\mu_\ell m_*\), \(\mu_\ell\geq1\), \(h=m_*^{-2}\), and choose positive weights \(w_\ell\). Use the common analytic space

\[
\mathcal Y_\tau=\ell^1(w_\ell;\mathcal B_\tau),
\qquad \|\Phi\|_{\mathcal Y_\tau}
=\sum_\ell w_\ell\|\phi_\ell\|_\tau.
\]

Consider the coupled equations

\[
(m_*^2\mu_\ell^2+P)\phi_\ell
+\sum_j\Gamma^{(1)}_{\ell;j}\phi_j
+\sum_{i,j}\Gamma^{(2)}_{\ell;i,j}\phi_i\phi_j
+\sum_{i,j,k}\Gamma^{(3)}_{\ell;i,j,k}\phi_i\phi_j\phi_k
=J_\ell.
\tag{17}
\]

The coefficients may be constants or analytic radial multiplication functions. For the latter, let \(\|\cdot\|_{\tau,\infty}\) denote (3) using only the supremum norm, so constants are allowed. Leibniz gives \(\|af\|_\tau\leq\|a\|_{\tau,\infty}\|f\|_\tau\). All symmetry factors are included in the displayed \(\Gamma\)'s.

Define the source and interaction majorants

\[
A_w=\sum_\ell w_\ell\mu_\ell^{-2}\|J_\ell\|_\tau,
\]

\[
\boxed{
L_d=\sup_{i_1,\ldots,i_d}
\frac{\sum_\ell w_\ell\mu_\ell^{-2}
\|\Gamma^{(d)}_{\ell;i_1,\ldots,i_d}\|_{\tau,\infty}}
{w_{i_1}\cdots w_{i_d}},
\qquad d=1,2,3.
}
\tag{18}
\]

These are concrete absolute column-sum conditions, including the output mass weight. If \(A_w,L_1,L_2,L_3\) are finite, the diagonal resolvent and the algebra estimate bound the fixed-point map by

\[
\|\mathcal T_h(\Phi)\|_{\mathcal Y_\tau}
\leq hA_w+hL_1\|\Phi\|+hL_2\|\Phi\|^2+hL_3\|\Phi\|^3.
\]

On the ball of radius \(R=2hA_w\), its Lipschitz constant is

\[
\boxed{q_w=h(L_1+2L_2R+3L_3R^2).}
\tag{19}
\]

The condition \(q_w\leq1/2\) makes this map invariant and contractive. It proves existence and uniqueness of the small coupled branch, including nonzero linear mixing and nonlinear interactions. It is stronger than summability of independent exchange graphs: the vertices must define bounded multilinear maps in the weighted space after their output propagator mass factor is included.

A uniform Gevrey-2 remainder follows from a uniform analytic version of these same bounds. One sufficient formulation uses a common stadium \(\Omega_\delta\), \(J_\ell=x^2F_\ell\), and

\[
M_w=\sum_\ell w_\ell\mu_\ell^{-2}
\|F_\ell\|_{\Omega_\delta}<\infty,
\]

\[
K_d=\sup_{i_1,\ldots,i_d}
\frac{\sum_\ell w_\ell\mu_\ell^{-2}
\|\Gamma^{(d)}_{\ell;i_1,\ldots,i_d}\|_{\Omega_\delta}}
{w_{i_1}\cdots w_{i_d}}<\infty.
\tag{20}
\]

Complex isometry Cauchy estimates as above turn (20) into finite \(A_w,L_d\) at a sufficiently small common \(\tau\). The Banach-valued Nagumo recurrence has the same form as (11), with \(M_\delta\) replaced by \(M_w\), \(C_Q\) enlarged to \(C_Q+K_1\delta^2\), and \(|g_2|,|g_3|\) replaced by \(K_2,K_3\). The diagonal factor \(\mu_\ell^{-2}\) in front of \(P\) has norm at most one. Thus the coefficient and residual argument gives

\[
\left\|\Phi(h)-\sum_{k=1}^Nh^k\Phi_k\right\|_{\ell^1(w;X)}
\leq C_w B_w^N(2N)!h^{N+1}
\tag{21}
\]

with a threshold independent of \(N\) and of a finite truncation of the tower. Absolute convergence and the contraction then give the infinite-tower statement.

If the physical current insertion satisfies the dual bound

\[
\sup_\ell\frac{\|G_{\ell,n}\|_H}{w_\ell}
\leq C_\sigma(1+|n|)^p,
\]

pairing (21) with these insertions yields the same current remainder multiplied by \(C_\sigma(1+|n|)^p\). A logarithmic frequency window follows immediately.

The common analytic radius is a sufficient condition for this nonlinear theorem. The weaker mass-weighted radius condition in the linear [summed-source criterion](analytic-curvature-source.md) cannot simply be reused: multiplication mixes input fields, and must land in the output analytic space. More general level-dependent radii are possible only with an explicit bounded multilinear-map estimate replacing (18). Derivative or nonlocal mixing likewise requires its operator norm in that space; it is not included by merely inserting its coefficient into a multiplication bound.

## Relation to the pole calibration and to IIB

The exact positive operator sum in [the digamma pole calibration](digamma-pole-tower.md),

\[
\mathcal R_h=\sum_{\ell\geq1}\frac1\ell(\ell/h+P)^{-1},
\]

also commutes with every Killing generator and satisfies \(\|\mathcal R_h\|_{\mathcal B_\tau\to\mathcal B_\tau}\leq\zeta(2)h\). It therefore admits the same nonlinear fixed-point construction with this adjusted resolvent bound. This supplies a direct existence corollary for an explicitly summed linear pole kernel; the coefficient recurrence (9) belongs to the local differential model (1) and is not silently reused for a different kernel.

For IIB, the [supermultiplet calculation](massive-supermultiplet-coupling.md) establishes nonzero physical vacuum cubic couplings, while the [analytic source criterion](analytic-curvature-source.md) identifies the missing background-multiplicity and level bounds. The present theorem adds nonlinear propagation and a precise interaction majorant. No estimate of (18) or (20) has been established for the complete string vertices on the black brane, and their field/source map, induced local terms, and current insertion still have to be controlled together. The result is a nonlinear model theorem and a concrete sufficient tower criterion, not a finite-coupling IIB continuation theorem.
