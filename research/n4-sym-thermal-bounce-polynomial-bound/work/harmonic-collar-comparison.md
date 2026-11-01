# A harmonic collar comparison with uniform cutoff control

A massive one-dimensional harmonic chain gives a concrete noncommuting model in which a finite-order local Gibbs comparison is uniform in the exterior volume and in the lattice spacing at fixed physical collar width. The local algebra controlled here is the full algebra of **one central oscillator**, including its field and momentum. It is not the algebra of all oscillators in a fixed physical interval. That restriction is essential when interpreting the ultraviolet statement.

The proof compares normalized Gaussian marginals directly. A resolvent identity controls their covariance ratios, and a one-mode Gaussian Petz estimate supplies a sandwiched Rényi bound. No global partition ratio or Hilbert-space occupation cutoff appears. This provides a concrete realization of the normalized local comparison sought in [relative-partition-collar.md](relative-partition-collar.md), without claiming an interacting SYM estimate.

## Model and result

Fix a physical mass $m>0$, inverse temperature $\beta>0$, and collar width $\delta>0$. On the chain $\{-M,\ldots,M\}$ use canonical variables $[q_j,p_k]=i\delta_{jk}$ and the stable quadratic Hamiltonian

\[
H_{a,M}=\frac1{2a}\left(p^{\mathsf T}p+q^{\mathsf T}K_{a,M}q\right),
\qquad
K_{a,M}=(m^2a^2+2)I-\mathsf A_M,
\tag{1}
\]

where $\mathsf A_M$ is the nearest-neighbor adjacency matrix and $a>0$ is the lattice spacing. The principal-matrix convention in (1) imposes Dirichlet conditions at $\pm(M+1)$; the diagonal spring terms at the boundary are retained.

Let $\rho_{a,M}$ be the central-oscillator marginal of the normalized Gibbs state of (1). Choose a collar index $L\geq1$ with

\[
M\geq L,\qquad (L+1)a\geq\delta,\qquad 0<ma\leq1,
\tag{2}
\]

and let $\sigma_{a,L}=\rho_{a,L}$ be the central marginal of the collar Hamiltonian alone. Define the dimensionless constants

\[
c_0=2\operatorname{arsinh}(1/2),\qquad
R_\delta=\coth(c_0m\delta),\qquad
\ell_\beta=\frac12\tanh(\beta m/2),
\tag{3}
\]

\[
\nu_* =\frac12\sqrt{\frac{51}{50}},\qquad
t_* =\log\frac{\nu_*+1/2}{\nu_*-1/2},\qquad
A_* =\nu_* t_*,
\tag{4}
\]

\[
\epsilon_*=
\min\left\{t_*^{-1},\,[2eA_*R_\delta]^{-1}\right\}>0,
\qquad
C_{\beta,m,\delta}
=-\frac12\log\ell_\beta+2eA_*R_\delta.
\tag{5}
\]

Then, for the full one-oscillator quantum states,

\[
\boxed{
\widetilde D_q(\rho_{a,M}\Vert\sigma_{a,L})
\leq C_{\beta,m,\delta},
\qquad 1<q\leq1+\epsilon_*.
}
\tag{6}
\]

The constants are independent of $M$, $L$, and $a$ under (2). The same bound holds for the marginal of the infinite-chain thermal state obtained by $M\to\infty$. It also holds for $n$ independent copies with right side $nC_{\beta,m,\delta}$ and the same order interval.

This is a cutoff-uniform family of one-mode estimates. The algebra at site zero shrinks in physical extent as $a\to0$, and the theorem does not identify that family with a fixed continuum local algebra.

## Exact covariance comparison

Put $\mu=ma$ and $w=\beta/a$. All the central marginals have zero mean and diagonal covariance matrices

\[
V_{a,M}=\begin{pmatrix}x_M&0\\0&y_M\end{pmatrix},
\]

where normal-mode diagonalization gives

\[
x_M=\frac12
\left[K_{a,M}^{-1/2}\coth\!\left(\frac w2K_{a,M}^{1/2}\right)\right]_{00},
\qquad
y_M=\frac12
\left[K_{a,M}^{1/2}\coth\!\left(\frac w2K_{a,M}^{1/2}\right)\right]_{00}.
\tag{7}
\]

The vacuum covariance of a unit-frequency isolated oscillator in this convention is $I_2/2$.

For $s\geq0$, let

\[
\cosh\eta_s=1+\frac{\mu^2+s^2}{2}.
\]

Solving the second-order difference equation for the resolvent gives the exact central Green functions

\[
G_\infty(s)
=\frac1{2\sinh\eta_s}
=\frac1{\sqrt{(\mu^2+s^2)(\mu^2+s^2+4)}},
\]

\[
\boxed{
G_L(s):=[(K_{a,L}+s^2I)^{-1}]_{00}
=G_\infty(s)\tanh((L+1)\eta_s).
}
\tag{8}
\]

The finite-volume formula follows by joining the two homogeneous solutions that vanish at $\pm(L+1)$ and fixing the derivative jump at zero. In particular, $G_L(s)\leq G_M(s)\leq G_\infty(s)$ for $M\geq L$.

The scalar Matsubara identity supplies a positive resolvent expansion,

\[
\frac1{2\sqrt\lambda}\coth\frac{w\sqrt\lambda}{2}
=\frac1w\sum_{n\in\mathbb Z}
\frac1{\lambda+(2\pi n/w)^2},\qquad\lambda>0.
\tag{9}
\]

Combining (8)–(9) term by term proves

\[
1\leq\frac{x_M}{x_L}
\leq\coth((L+1)\eta_0)
\leq R_\delta.
\tag{10}
\]

The last step uses $\eta_0=2\operatorname{arsinh}(\mu/2)\geq c_0\mu$ for $0<\mu\leq1$, followed by (2).

Multiplying (9) by $\lambda$ gives a convergent positive expansion for the momentum covariance. For each nonzero Matsubara frequency,

\[
[K_{a,M}(K_{a,M}+s^2I)^{-1}]_{00}
=1-s^2G_M(s).
\]

The zero-frequency term is independent of $M$. Thus $y_M\leq y_L$. For a lower ratio bound, use

\[
\mu^2I\leq K_{a,M}\leq(\mu^2+4)I,
\qquad
K_{a,M}^{1/2}\geq\frac{K_{a,M}}{\sqrt{\mu^2+4}}.
\]

Equation (7) consequently implies

\[
y_M\geq\frac{\mu^2+2}{2\sqrt{\mu^2+4}},
\qquad
y_L\leq\frac{\sqrt{\mu^2+4}}2\coth(\beta m/2).
\]

Therefore

\[
\boxed{
1\leq\frac{x_M}{x_L}\leq R_\delta,
\qquad
\ell_\beta\leq\frac{y_M}{y_L}\leq1.
}
\tag{11}
\]

These are relative covariance bounds, not an estimate of ordinary state distance. Their constants already have no exterior-volume or lattice-spacing dependence.

## A uniform amount of reference-state mixing

The central marginal of the collar retains quantum mixing even at zero temperature. This is the property that permits a fixed order above one.

Let $\mathbb E$ denote the spectral measure of $K_{a,L}$ at the central basis vector, and put $r=\sqrt\lambda$. Its support lies in $(0,R_a]$, with $R_a=\sqrt{\mu^2+4}\leq\sqrt5$. Since $L\geq1$, the central site has two neighbors and

\[
\operatorname{Var}(r^2)
=[K_{a,L}^2]_{00}-[K_{a,L}]_{00}^2=2.
\tag{12}
\]

For independent copies $r,r'$, the Lipschitz bound $|r^2-r'^2|\leq2R_a|r-r'|$ gives

\[
\operatorname{Var}(r)\geq\frac1{2R_a^2}.
\]

Also,

\[
\mathbb E r\,\mathbb E r^{-1}-1
=\frac12\mathbb E\frac{(r-r')^2}{rr'}
\geq\frac{\operatorname{Var}(r)}{R_a^2}
\geq\frac1{2R_a^4}\geq\frac1{50}.
\tag{13}
\]

The zero-temperature central symplectic eigenvalue is $\frac12\sqrt{\mathbb E r\,\mathbb E r^{-1}}$. Each thermal variance in (7) is at least its zero-temperature value. Hence the actual reference state satisfies

\[
\boxed{
\nu_L:=\sqrt{x_Ly_L}\geq\nu_*>
\frac12.
}
\tag{14}
\]

This lower bound does not assert a lower spectral eigenvalue for the reference density matrix; that spectrum still accumulates at zero. It controls the one-mode thermal parameter after Williamson diagonalization.

## A one-mode finite-order estimate

Here is the Gaussian estimate used to convert (11)–(14) into (6). Let $\rho,\sigma$ be centered one-mode Gaussian states with diagonal covariances $\operatorname{diag}(x,y)$ and $\operatorname{diag}(X,Y)$. Suppose

\[
\nu_\sigma=\sqrt{XY}\geq\nu_*>1/2,
\qquad
\max\{x/X,y/Y\}\leq R,
\qquad
\nu_\rho\geq d\nu_\sigma,
\quad0<d\leq1.
\tag{15}
\]

Define $t_*$ and $A_*$ from $\nu_*$ as in (4). Then

\[
\boxed{
\widetilde D_{1+\epsilon}(\rho\Vert\sigma)
\leq-\log d+2eA_*R,
\quad
0<\epsilon\leq\min\{t_*^{-1},[2eA_*R]^{-1}\}.
}
\tag{16}
\]

The proof keeps normalization factors that would be lost in the rough estimate $\|X\|_q\leq\operatorname{Tr}X$. Squeeze $\sigma$ to the thermal form

\[
\sigma=(1-e^{-t})e^{-tN},\qquad
t=\log\frac{\nu_\sigma+1/2}{\nu_\sigma-1/2}.
\]

In these coordinates the covariance of $\rho$ is $\nu_\sigma\operatorname{diag}(x/X,y/Y)$. Write $q=1+\epsilon$ and $t_\rho=\log[(\nu_\rho+1/2)/(\nu_\rho-1/2)]$. The normalized state $\rho^q/\operatorname{Tr}\rho^q$ has covariance $V_q=b_qV_\rho$, with

\[
b_q=\frac{\coth(qt_\rho/2)}{\coth(t_\rho/2)}\leq1.
\]

For a centered one-mode Gaussian state with covariance $V$, the number generating function is

\[
\operatorname{Tr}(\rho_V z^N)
=\det\!\left[I-(z-1)(V-I/2)\right]^{-1/2},
\tag{17}
\]

on its positive convergence domain. It follows either by evaluating the Gaussian overlap with a thermal state for $0<z<1$ and continuing inside the positive domain, or from [Cardin and Quesada, arXiv:2212.06067v6, equations (28)–(31)](https://arxiv.org/html/2212.06067#S3). The positive-power and inverse-Gaussian trace needed here are covered directly by [Seshadreesan, Lami and Wilde, arXiv:1706.09885v2, Theorem 19](https://arxiv.org/html/1706.09885#S4); their covariance convention is twice the one used here.

Set $z=e^{\epsilon t}$ and $B=I-(z-1)(V_q-I/2)$. The function $\nu\log[(\nu+1/2)/(\nu-1/2)]$ decreases on $(1/2,\infty)$, so $t\leq t_*$ and $\nu_\sigma t\leq A_*$. The assumptions on $\epsilon$ yield

\[
B\geq(1-\lambda_\epsilon)I,
\qquad
\lambda_\epsilon=\epsilon eA_*R\leq\frac12.
\tag{18}
\]

In particular, the inverse-Gaussian trace is finite. Its determinant factor contributes at most $-\log(1-\lambda_\epsilon)\leq2\epsilon eA_*R$ to the logarithm.

The exact Petz trace is

\[
\operatorname{Tr}\rho^q\sigma^{1-q}
=\frac{(1-e^{-t_\rho})^q}{1-e^{-qt_\rho}}
(1-e^{-t})^{-\epsilon}\det(B)^{-1/2}.
\tag{19}
\]

Since $1-e^{-qt_\rho}\geq1-e^{-t_\rho}$ and $1-e^{-t}=1/(\nu_\sigma+1/2)$, its scalar prefactor is at most

\[
\left(\frac{\nu_\sigma+1/2}{\nu_\rho+1/2}\right)^\epsilon
\leq d^{-\epsilon}.
\tag{20}
\]

Combining (18)–(20), dividing by $\epsilon$, and using the standard inequality $\widetilde D_q\leq D_q^{\rm P}$ for $q>1$ proves (16). The latter inequality follows from Araki–Lieb–Thirring and applies here because the positive Petz trace has just been proved finite. No commutation of $\rho$ and $\sigma$ is assumed: their squeezing parameters generally differ.

Apply (16) with $R=R_\delta$ and $d=\sqrt{\ell_\beta}$, using (11) and (14). This proves (6). For $M\to\infty$, (8)–(9) give convergence of the one-mode covariance; the same derivation applies to its limiting Gaussian state. Tensor-product additivity supplies the independent-species version.

## What fails when the collar is discarded

The role of the retained quantum mixing can be seen in two coupled oscillators. Let

\[
H_\Omega=\frac\Omega2
\left[p_1^2+p_2^2+q_1^2+q_2^2+2\kappa q_1q_2\right],
\qquad0<\kappa<1,
\tag{21}
\]

and compare its first-oscillator Gibbs marginal $\rho_w$, $w=\beta\Omega$, with the isolated Gibbs state $\sigma_w=(1-e^{-w})e^{-wN}$. The limiting position variance of $\rho_w$ as $w\to\infty$ is

\[
x_* =\frac14\left[(1+\kappa)^{-1/2}+(1-\kappa)^{-1/2}\right]>
\frac12,
\qquad x_w\geq x_*.
\tag{22}
\]

Equation (17) shows that the photon-number generating function of $\rho_w$ has a positive singularity at

\[
r_w=\frac{2x_w+1}{2x_w-1}
\leq r_*:=\frac{2x_*+1}{2x_*-1}<\infty.
\tag{23}
\]

For this model $x_w$ is its larger quadrature variance. The Gaussian uncertainty relation places any negative generating-function singularity no closer to the origin than $r_w$, so (23) is the radius of convergence of its nonnegative photon-probability series.

If the measured classical order-$q$ divergence relative to the geometric photon distribution of $\sigma_w$ were finite, Hölder's inequality would make that generating function finite at every $1<z<e^{(q-1)w/q}$. Therefore measurement data processing gives the explicit obstruction

\[
\boxed{
\widetilde D_q(\rho_w\Vert\sigma_w)=\infty
\quad\text{whenever}\quad
\frac{q-1}{q}w>\log r_*.
}
\tag{24}
\]

Both Hamiltonians are stable and both thermal density matrices are faithful at every finite $w$. Nevertheless, at every fixed $q>1$, the comparison becomes infinite at sufficiently large oscillator frequency. The isolated reference loses the shared ground-state entanglement; multiplying by a scalar partition normalization cannot restore it.

## Scope of the conclusion

Equation (6) proves an actual finite-order comparison in a stable noncommuting bosonic model, uniform in exterior volume and the ultraviolet scale for a central oscillator protected by a fixed physical collar. Equation (24) shows why replacing that reference by the bare isolated oscillator can destroy every fixed order above one. The distinction is visible in normalized marginal states themselves, not only in an upper-bound artifact.

The central-mode proof uses an exact scalar resolvent and a one-mode lower bound on reference mixing. For all modes in a fixed physical interval, the number of modes grows as $a^{-1}$ and the smallest symplectic mixing margin need not remain bounded away from $1/2$. A proof for that full algebra would have to compare boundary-induced changes to those mode-dependent margins, retaining the cancellation of their determinant normalizations. No such many-mode continuum estimate, gauge-theory transfer or four-dimensional SYM result is claimed here. The derivation is new work in this unit and remains subject to independent mathematical review.
