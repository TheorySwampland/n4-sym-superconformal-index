# Cumulative Macdonald obstruction

Date: 2026-10-25. Batch 42. Factoring one scalar denominator into a Macdonald reference removes its factor algebraically from the residual self operator. The finite/stable norm correction and its inverse have uniform physical Wiener bounds, and the homogeneous Cauchy compression admits an estimate that avoids a degree-by-degree Pieri loss. The unresolved step is quantitative control of the inverse compression at complex physical fugacities, followed by a bound preserving the normal-ordered self cancellation. No improved bound on the original coefficients is obtained here.

The [entry](../ENTRY.md) was reread in full. This note concerns the finite sectors of [the cumulative Fredholm bound](cumulative-fredholm-upper-41.md). It records the precise gap in a possible improvement, separately from [the exterior-factor improvement](cumulative-exterior-factor-42.md). No numerical calculation is used.

## Reference factor and finite norm

Retain the physical variables $x_1,x_2,x_3,p,q$, with $pq=x_1x_2x_3$, and grading $h(x_i)=2$, $h(p)=h(q)=3$. Define

$$
A_k=\frac{1-p^k}{1-x_1^k},\qquad
B_k=\frac{1-q^k}{(1-x_2^k)(1-x_3^k)},\qquad b_k=B_k-1.
\tag{1}
$$

Then $1+\gamma_k=A_kB_k$ and

$$
\gamma_k=(A_k-1)+A_kb_k.
\tag{2}
$$

Use Macdonald parameters $(q_M,t_M)=(x_1,p)$, distinguished from the physical $q$. On symmetric functions in abstract power sums $\mathsf p_k$, the stable bilinear pairing is

$$
\langle\mathsf p_\lambda,\mathsf p_\mu\rangle_A
=\delta_{\lambda\mu}\frac{z_\lambda}{A_\lambda},
\qquad A_\lambda=\prod_kA_k^{m_k(\lambda)}.
\tag{3}
$$

Let $P_\lambda=P_\lambda(\,\cdot\,;q_M,t_M)$ be the monic Macdonald basis, with stable norm $n_\lambda=\langle P_\lambda,P_\lambda\rangle_A$. Multiplying Haar measure on $U(m)$ by

$$
W_A(U)=\exp\left[-\sum_{k\ge1}\frac{A_k-1}{k}
|\operatorname{Tr}U^k|^2\right]
\tag{4}
$$

gives the finite Macdonald reference. Its normalization and finite/stable norm ratio are

$$
\begin{aligned}
Z_m&=\prod_{i=1}^m
\frac{(q_Mt_M^{i-1};q_M)_\infty}{(t_M^i;q_M)_\infty},\\
D_{m,\lambda}
&=\prod_{i=1}^m\prod_{j=0}^{\lambda_i-1}
\frac{1-q_M^jt_M^{m-i+1}}
{1-q_M^{j+1}t_M^{m-i}},\qquad \ell(\lambda)\le m,\\
\int_{U(m)}W_A(U)P_\lambda(U)P_\mu(U^{-1})\,dU
&=Z_m\delta_{\lambda\mu}\,n_\lambda D_{m,\lambda}.
\end{aligned}
\tag{5}
$$

These are the finite Macdonald constant-term norm formulas, with the diagonal factors of (4) retained. They specialize to the Hall–Littlewood normalization in [the complete-sector trace](global-fredholm-hl-trace-36.md#normalization). All statements at complex parameters use the bilinear pairing, not an assumed positive Hermitian measure.

Let $\mathcal D_m$ act on the stable space by

$$
\mathcal D_mP_\lambda=
\begin{cases}
D_{m,\lambda}P_\lambda,&\ell(\lambda)\le m,\\
0,&\ell(\lambda)>m.
\end{cases}
\tag{6}
$$

Thus $\mathcal D_m$ includes the length projection. Equation (5) says that the finite reference pairing is $Z_m\langle F,\mathcal D_mG\rangle_A$.

For the physical Wiener norm $\|F\|_\tau=\sum_c|F_c|e^{-\tau h(c)}$, set $Q=e^{-2\tau}$ and $T=e^{-3\tau}$. Extending the product in (5) to all $(j,m-i)\in\mathbb Z_{\ge0}^2$ gives, uniformly in $m$ and $\lambda$,

$$
\boxed{
\|D_{m,\lambda}^{\pm1}\|_\tau,
\ \|Z_m^{\pm1}\|_\tau
\le\exp\left[\frac{\zeta(3)}{3\tau^2}
+\frac{5\zeta(2)}{6\tau}\right].
}
\tag{7}
$$

Indeed, the logarithm of either positive product majorant is at most

$$
\sum_{k\ge1}\frac{Q^k+T^k}
{k(1-Q^k)(1-T^k)}
\le\frac{\zeta(3)}{3\tau^2}+\frac{5\zeta(2)}{6\tau}.
$$

The last inequality follows by bounding the two summands at $s=k\tau$ by $1/(2s)+1/(6s^2)$ and $1/(3s)+1/(6s^2)$. This scalar correction does not force a degree-dependent exponential loss.

The stable diagonal norm factors are also inexpensive. For $b_\lambda=n_\lambda^{-1}$ and $\ell(\lambda)\le m$, the arm/leg product and extension of each row's arm coordinate to all nonnegative integers give

$$
\|b_\lambda^{\pm1}\|_\tau
\le\exp\left[m\sum_{k\ge1}\frac{Q^k+T^k}{k(1-Q^k)}\right]
\le\exp\left[\frac{\pi^2m}{6\tau}\right].
\tag{7a}
$$

Thus neither the finite correction nor the stable diagonal norm is the unresolved area-scale conditioning factor.

## Homogeneous Cauchy compression

On the degree-$d$ symmetric-function space with its ordinary positive Hall inner product, define

$$
\mathcal C_A\mathsf p_\lambda=A_\lambda\mathsf p_\lambda.
$$

Let $E_m$ be the restriction to the Schur coordinates with $\ell(\lambda)\le m$, and let $E_m^*$ be the inclusion of those coordinates. The homogeneous finite-variable Cauchy matrix is

$$
\mathcal B_{m,d}=E_m\mathcal C_AE_m^*.
\tag{8}
$$

Its integral kernel on the degree-$d$ polynomial characters of $U(m)$ is

$$
[r^d]\exp\left[\sum_{k\ge1}\frac{A_kr^k}{k}
\mathsf p_k(U)\mathsf p_k(V^{-1})\right].
\tag{9}
$$

For a physical series with operator coefficients, use
$\|\mathcal F\|_{\tau,\mathrm{op}}=\sum_c\|\mathcal F_c\|_{\mathrm{op}}e^{-\tau h(c)}$.
Since the two Haar measures are normalized and $|\mathsf p_k(U)|\le m$, coefficientwise majorization of (9) gives, for $0<r<1$,

$$
\|\mathcal B_{m,d}\|_{\tau,\mathrm{op}}
\le r^{-d}\exp\left[m^2\sum_{k\ge1}\frac{\|A_k\|_\tau r^k}{k}\right].
\tag{10}
$$

Here

$$
\|A_k\|_\tau=\frac{1+T^k}{1-Q^k}
\le1+\frac1{k\tau},\qquad
\|A_k^{-1}\|_\tau=\frac{1+Q^k}{1-T^k}
\le1+\frac2{3k\tau}.
\tag{11}
$$

For $d\ge1$, choose $r=d/(d+m^2)$. This proves the explicit homogeneous bounds

$$
\boxed{
\begin{aligned}
\log\|E_m\mathcal C_AE_m^*\|_{\tau,\mathrm{op}}
&\le m^2\left[\frac{\zeta(2)}\tau+1+
\log\left(1+\frac d{m^2}\right)\right],\\
\log\|E_m\mathcal C_A^{-1}E_m^*\|_{\tau,\mathrm{op}}
&\le m^2\left[\frac{2\zeta(2)}{3\tau}+1+
\log\left(1+\frac d{m^2}\right)\right].
\end{aligned}
}
\tag{12}
$$

In degree zero both operators are the identity. Thus estimating a whole homogeneous Cauchy operator avoids the $e^{O(d/\tau)}$ loss arising from successive use of a normalized-Pieri multiplication majorant. That earlier loss is not an unavoidable basis-conditioning theorem.

## Quantitative inverse gap

The inverse needed below is $\mathcal B_{m,d}^{-1}$, not the second compression in (12). It exists throughout $|q_M|,|t_M|<1$. To see this, the finite Macdonald Cauchy identity gives

$$
\mathcal B_{m,d}=U\,\operatorname{diag}(b_\lambda)\,U^{\mathsf T},
\qquad b_\lambda=n_\lambda^{-1},\quad
|\lambda|=d,\ \ell(\lambda)\le m,
\tag{13}
$$

where $U$ is the unitriangular change from the restricted Macdonald $P$ basis to Schur coordinates. Every factor of the Macdonald product $b_\lambda$ is nonzero in this bidisk. Consequently
$\det\mathcal B_{m,d}=\prod_\lambda b_\lambda\ne0$.
The issue is a useful uniform bound on the inverse, not an unknown zero or a failure of its definition.

The exact stable Macdonald projection onto length at most $m$ is

$$
\boxed{
\Pi_m^A
=\mathcal C_AE_m^*\mathcal B_{m,d}^{-1}E_m.
}
\tag{14}
$$

Indeed, the kernel of restriction to $m$ variables is spanned by the $P_\lambda$ with $\ell(\lambda)>m$, and its stable $A$-orthogonal complement is the span of the remaining $P_\lambda$. Since the stable pairing matrix in Hall coordinates is $\mathcal C_A^{-1}$, that complement is $\operatorname{im}(\mathcal C_AE_m^*)$, proving (14).

For positive $\mathcal C_A$, a Schur-complement inequality compares $(E_m\mathcal C_AE_m^*)^{-1}$ to $E_m\mathcal C_A^{-1}E_m^*$. This argument does not apply uniformly at the complex physical fugacities required by the coefficient norm. Equations (7) and (12) therefore do not by themselves bound (14), or the conjugation realizing the scalar corrections in $\mathcal D_m$. No quantitative inverse estimate sufficient for the cumulative problem is established here.

## Residual self operator

After extracting (4), the remaining self factor at either auxiliary node is

$$
\exp\left[-\sum_{k\ge1}\frac{A_kb_k}{k}
\mathsf p_k(U)\mathsf p_k(U^{-1})\right].
\tag{15}
$$

Let $M_{\mathsf p^{\mathbf n}}$ denote multiplication by $\prod_k\mathsf p_k^{n_k}$, and let $\dagger_A$ be the bilinear adjoint for (3). The exact operator representing (15) in the finite reference pairing is

$$
\begin{aligned}
\mathcal W_{m,b}
&=\sum_{\mathbf n}
\prod_k\frac{(-A_kb_k/k)^{n_k}}{n_k!}
M_{\mathsf p^{\mathbf n}}^{\dagger_A}
\mathcal D_mM_{\mathsf p^{\mathbf n}}\\
&=\boxed{\displaystyle
\sum_{\mathbf n}\frac{(-b)^{\mathbf n}}{\mathbf n!}
\partial_{\mathsf p}^{\mathbf n}
\mathcal D_mM_{\mathsf p^{\mathbf n}}.}
\end{aligned}
\tag{16}
$$

The second equality uses $M_{\mathsf p_k}^{\dagger_A}=(k/A_k)\partial_{\mathsf p_k}$. Every $A_k$ cancels before taking any norm. Each fixed physical jet of this formula is finite because $b_k$ has physical degree at least $2k$.

As a consistency case with no finite projection or correction, replace $\mathcal D_m$ by the identity. If $\Psi_c\mathsf p_\lambda=(\prod_kc_k^{m_k(\lambda)})\mathsf p_\lambda$, then the binomial series gives

$$
\boxed{
\mathcal W_{I,b}
=\prod_k(1+b_k)^{-1}\,
\Psi_{(1+b)^{-1}}.
}
\tag{17}
$$

Termwise absolute estimates in (16) discard even this elementary resummation. A useful finite-rank estimate must preserve its analogue with $\mathcal D_m$ inserted and with the rectangular determinant shifts of the complete two-node sector. The cross Cauchy coefficients in that representation are $\rho^{-k}(B_k-A_k^{-1})$ and $\rho^k(B_k+A_k^{-1})$; extracting the reference has not removed those kernels or the second node.

The precise outstanding tasks are therefore a quantitative complex-phase inverse estimate for (8), and a bound on the normal-ordered transform (16) in its complete shifted contraction. Scalar norm control of $D_{m,\lambda}$, or separate Pieri bounds, does not currently supply either task. No $\tau^{-2}$ or $\tau^{-1}$ sector estimate, and no improvement of the original coefficient entropy bound, is claimed from this route.
