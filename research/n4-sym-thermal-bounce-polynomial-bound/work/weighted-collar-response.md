# A weighted clustering criterion for the thermal collar

The exterior-volume cost can be removed before the thermodynamic limit if the connected response to restoring the boundary interaction is controlled in a local weighted norm. This note states the required response bound explicitly and proves its consequence. It is stronger than an operator-norm clustering estimate, but it concerns boundary-to-interior connected correlations rather than a thermal-versus-vacuum divergence. The separate [boundary expansional theorem](boundary-gibbs-comparison.md) verifies an alternative sufficient condition for bounded interacting spin systems; neither condition is asserted here for continuum SYM.

## Normalized boundary interpolation

Work first with a finite tensor-product regulator. Let $A\subset C\subset\Lambda$ denote the inner subsystem, its fixed collar enlargement, and the full system. Split the Hamiltonian as

\[
H_\Lambda(\lambda)=H_C+H_{\Lambda\setminus C}+\lambda V_{\partial C},
\qquad
V_{\partial C}=\sum_{X\in\partial C}v_X,
\qquad0\leq\lambda\leq1,
\tag{1}
\]

where every $v_X$ crosses the boundary of $C$. Define normalized Gibbs states

\[
\rho_{\Lambda,\lambda}
=\frac{e^{-\beta H_\Lambda(\lambda)}}{Z_\Lambda(\lambda)},
\qquad
\tau_C=\frac{e^{-\beta H_C}}{Z_C},
\qquad
\tau_A=\operatorname{Tr}_{C\setminus A}\tau_C.
\tag{2}
\]

At $\lambda=0$, the state factors as $\tau_C\otimes\tau_{\Lambda\setminus C}$. Its restriction to $A$ is exactly $\tau_A$, independent of the exterior volume. The interaction terms and the collar are fixed while $\Lambda$ expands.

For an operator $O$ on $A$, introduce the connected Kubo–Mori response

\[
\begin{aligned}
\mathcal C_{\Lambda,\lambda,X}(O)
={}&\int_0^1
\operatorname{Tr}\!\left[
\rho_{\Lambda,\lambda}^{1-u}v_X
\rho_{\Lambda,\lambda}^{u}(O\otimes I)
\right]du\\
&-\rho_{\Lambda,\lambda}(v_X)
\rho_{\Lambda,\lambda}(O).
\end{aligned}
\tag{3}
\]

Differentiating both the Gibbs numerator and its partition denominator gives the exact identity

\[
\frac{d}{d\lambda}\rho_{\Lambda,\lambda}(O)
=-\beta\sum_{X\in\partial C}\mathcal C_{\Lambda,\lambda,X}(O).
\tag{4}
\]

This is the generalized-covariance perturbation formula of [Kliesch, Gogolin, Kastoryano, Riera and Eisert, arXiv:1309.0816v4, Theorem 1 and Corollary 1](https://arxiv.org/html/1309.0816#S2.SS1), here applied to the boundary cut. The subtraction in (3) is precisely the derivative of $\log Z_\Lambda(\lambda)$. Dropping it would lose the cancellation of disconnected exterior contributions.

## Testable weighted response hypothesis

Fix $q>1$, put $\gamma=(q-1)/q$ and $p=1/\gamma$, and use the finite-collar reference $\tau_A$ to define

\[
\|O\|_{p,\tau_A}^{\mathrm{obs}}
=\|\tau_A^{\gamma/2}O\tau_A^{\gamma/2}\|_p.
\tag{5}
\]

Assume the connected functionals in (3) obey

\[
|\mathcal C_{\Lambda,\lambda,X}(O)|
\leq g_{\lambda,X}\,
\|O\|_{p,\tau_A}^{\mathrm{obs}},
\qquad
\mathcal G:=\sum_{X\in\partial C}\int_0^1g_{\lambda,X}\,d\lambda<\infty,
\tag{6}
\]

uniformly in the exterior region $\Lambda$. This is the required weighted clustering input. For example, a sufficient geometric estimate is

\[
g_{\lambda,X}\leq g_0\,w_X
e^{-\operatorname{dist}(A,X)/\xi},
\qquad
\mathcal G\leq g_0
\sum_{X\in\partial C}w_Xe^{-\operatorname{dist}(A,X)/\xi}.
\tag{7}
\]

The coefficients $w_X$, correlation length $\xi$, order $q$, and their cutoff and rank dependence must be stated in an application. No decay law is assumed to follow merely from nuclearity or a screening mass for finitely many specified observables.

The hypothesis can be evaluated directly in a regulated Hamiltonian. Set

\[
J_{\Lambda,\lambda,X}
=\operatorname{Tr}_{\Lambda\setminus A}\!
\left[\int_0^1\rho_{\Lambda,\lambda}^{1-u}
\bigl(v_X-\rho_{\Lambda,\lambda}(v_X)I\bigr)
\rho_{\Lambda,\lambda}^{u}\,du\right].
\tag{8}
\]

Then the optimal $g_{\lambda,X}$ in (6) is the concrete Schatten norm

\[
\boxed{
g_{\lambda,X}
=\|\tau_A^{-\gamma/2}J_{\Lambda,\lambda,X}
\tau_A^{-\gamma/2}\|_q.
}
\tag{9}
\]

Thus (6) is a bound on the integrated imaginary-time connected boundary response after the actual local reference weights are applied. It is not an assumed bound on the final divergence. Cancellations between boundary terms or between interpolation parameters may improve (6); the displayed sum of norms is only a sufficient criterion.

## Local comparison theorem

Integrate (4), use (6), and apply weighted norm duality. The result is

\[
\boxed{
\|\rho_{\Lambda,1}|_A-\tau_A\|_{q,\tau_A}
\leq\beta\mathcal G.
}
\tag{10}
\]

The reference state has weighted norm one. The triangle inequality therefore gives

\[
\boxed{
\widetilde D_q
\bigl(\rho_{\Lambda,1}|_A\Vert\tau_A\bigr)
\leq\frac1\gamma\log(1+\beta\mathcal G).
}
\tag{11}
\]

There is no global partition ratio in (10)–(11). The exterior Gibbs normalization canceled at $\lambda=0$, and only the centered boundary response was integrated. When (7) holds, the cost depends on the inner region, its collar, and the interaction crossing the collar boundary, rather than the size of the spectator region.

At a fixed regulator, every local thermodynamic-limit point of $\rho_{\Lambda,1}$ inherits (11), because the reference $\tau_A$ is fixed and sandwiched divergence is lower semicontinuous. No uniqueness of the global Gibbs phase is needed for this implication. Identifying a particular limit point with the canonical phase specified in problem 117 is still necessary when applying it there.

The same argument applies to a differentiable family of normal states on a fixed local von Neumann algebra, provided (4) is established in its predual and the connected functionals are Bochner integrable in the weighted $L^q$ norm. This gives a continuum formulation of the hypothesis. It does not justify removing a regulator merely from an unweighted response estimate.

## Combination with a local preparation

Suppose the finite-collar reference additionally satisfies

\[
\widetilde D_t(\tau_A\Vert\omega_A)\leq L_C,
\qquad t>1,
\qquad a=\frac{t-1}{t}.
\tag{12}
\]

Let $r=(1-a\gamma)^{-1}$. The reference-change theorem in [thermal-reference-transfer.md](thermal-reference-transfer.md), applied after the local thermodynamic limit, yields

\[
\boxed{
\widetilde D_r(\rho_{\beta,A}\Vert\omega_A)
\leq L_C+
\frac1{a\gamma}\log(1+\beta\mathcal G).
}
\tag{13}
\]

This makes the remaining requirements local: a finite-collar vacuum comparison and a weighted connected response bound. If the chosen finite-collar state is a Buchholz–Junglas preparation, [collar-gibbs-comparison.md](collar-gibbs-comparison.md) is one possible source of (12), conditional on its heat-map input. An ordinary cut Hamiltonian Gibbs state is not automatically that preparation; identifying the two references requires its own construction or comparison.

For a rank sequence, fixed orders $q,t>1$ and

\[
L_{C,N}=O(c_N),\qquad
\log(1+\beta\mathcal G_N)=O(c_N)
\tag{14}
\]

give the desired $O(c_N)$ local thermal Rényi budget at a fixed order above one. The constants in (14) must be uniform in the ultraviolet and fixed-rank flat limits required by the problem. A cutoff-dependent order tending to one does not establish this statement.

## Why ordinary screening is weaker

The cited high-temperature clustering theorem bounds (3) using $\|O\|_\infty$; see [Kliesch et al., Theorem 2 and Corollary 2](https://arxiv.org/html/1309.0816#S2.SS4). That yields ordinary state-norm locality. At a finite regulator one can convert it to (6), but the conversion exposes the inverse-density cost:

\[
\|O\|_\infty
\leq\lambda_{\min}(\tau_A)^{-\gamma}
\|O\|_{p,\tau_A}^{\mathrm{obs}}.
\tag{15}
\]

Indeed, write $O=\tau_A^{-\gamma/2}Y\tau_A^{-\gamma/2}$ and use $\|Y\|_\infty\leq\|Y\|_p$. Thus an ordinary clustering constant $g^{(\infty)}_{\lambda,X}$ gives only

\[
g_{\lambda,X}
\leq\lambda_{\min}(\tau_A)^{-\gamma}
g^{(\infty)}_{\lambda,X}.
\tag{16}
\]

This factor depends on the smallest local Gibbs weight, not the exterior volume. For a finite tensor factor it is finite. It need not stay finite in the ultraviolet limit. For example, the elementary estimate

\[
\lambda_{\min}(\tau_A)
\geq\frac{e^{-\beta\operatorname{osc}(H_C)}}{\dim\mathcal H_A},
\qquad
\operatorname{osc}(H_C)=E_{\max}(H_C)-E_{\min}(H_C),
\tag{17}
\]

follows by bounding the smallest eigenvalue of $\tau_C$ and taking the partial trace. It makes the cutoff dependence of a naive conversion explicit. Sharper locality estimates can improve (17), but a claim of ultraviolet-uniform weighted clustering must supply that improvement.

The independent boundary expansional criterion in [boundary-gibbs-comparison.md](boundary-gibbs-comparison.md) supplies actual noncommuting spin examples with a cost independent of the exterior volume. Its high-temperature condition involves the local interaction norm $J$, which generally grows when a continuum regulator is removed. The three-spin example in [relative-partition-collar.md](relative-partition-collar.md) gives a complementary obstruction: a vanishing ordinary error and a partition ratio tending to one can coexist with divergent fixed-order Rényi comparison because the cut Hamiltonian changes vacuum dressing.

Consequently, a continuum application should test the weighted response of a physically suitable collar reference, including its vacuum correlations. The positive thermal-noise cutoff in [analytic-thermal-preparation.md](analytic-thermal-preparation.md) preserves the actual free vacuum for precisely this reason. No analogous weighted response or vacuum-dressed Gibbs factorization has been proved here for interacting SYM.

The weighted response theorem and its use in (13) are new derivations in this unit and remain subject to independent mathematical review.
