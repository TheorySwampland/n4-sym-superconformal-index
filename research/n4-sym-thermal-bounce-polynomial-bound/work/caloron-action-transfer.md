# Caloron action transfer

## Result and scope

For the aligned Harrington–Shepard chain and the antiperiodic fermionic data in [caloron-lifting.md](caloron-lifting.md), the finite-chain spacetime quartic action divided by the number of cells converges to the one-period classical thermal quartic action. Together with the already established matrix limit, this identifies

\[
S_{4,\beta}
=-\frac{32\pi^6}{3g_{\rm YM}^2}
\left(\frac{\rho}{\beta}\right)^4
\epsilon_{ABCD}B^{AB}B^{CD}
\tag{1}
\]

in the specified Dorey ADHM coordinates. The proof below uses the standard finite-charge ADHM gauge, fermion, and scalar field construction and controls its periodic limit. It does not invoke a new thermal nonrenormalization theorem or assume convergence of the uncomputed instanton determinant.

All estimates fix $\rho,\beta>0$. Their constants may depend on these parameters and on the chosen normalization of the sixteen Grassmann generators, but are independent of chain length and cell position. No estimate uniform in $\rho$, gauge rank, or coupling is asserted. The result concerns the classical scalar-exchange quartic restricted to these sixteen modes. It does not evaluate the thermal cubic correlator.

## Field formula

Rescale coordinates so that $\beta=1$ for the proof, and restore it in (1). The finite chain has centers $i=0,\ldots,K-1$. Put

\[
q_i=r^2+(\tau-i)^2,
\quad
\Pi_K=1+\rho^2\sum_iq_i^{-1},
\quad
v_i=\frac{x-in}{q_i},
\quad |v_i|=q_i^{-1/2}.
\tag{2}
\]

Here $r=|\mathbf x|$ and $x-in$ is written as a quaternion. The aligned ADHM factors are

\[
f_{K,ij}=\frac{\delta_{ij}}{q_i}
-\frac{\rho^2}{\Pi_Kq_iq_j},
\qquad
U_K=\Pi_K^{-1/2}
\begin{pmatrix}\mathbf1_2\\-\rho v\end{pmatrix}.
\tag{3}
\]

These follow by inverting $f_K^{-1}=\operatorname{diag}(q_i)+\rho^2\mathbf1\mathbf1^T$. In particular,

\[
0\leq f_K\leq\operatorname{diag}(q_i^{-1}),
\qquad \|f_K\|\leq r^{-2}\quad(r>0),
\qquad U_K^\dagger U_K=\mathbf1_2.
\tag{4}
\]

The finite-charge fermion and scalar fields used below are [Dorey et al., hep-th/9901128v3, equations (2.46) and (2.71)](https://arxiv.org/pdf/hep-th/9901128). Their algebraic structures are

\[
\lambda_\alpha
=\bar U\mathcal M f\bar b_\alpha U
-\bar U b_\alpha f\bar{\mathcal M}U,
\tag{5}
\]

and

\[
i\phi^{AB}
=\frac1{2\sqrt2}\bar U
\bigl(\mathcal M^Bf\bar{\mathcal M}^A
-\mathcal M^Af\bar{\mathcal M}^B\bigr)U
+\bar U_{\rm low}(\mathcal A^{AB}\otimes\mathbf1_2)U_{\rm low},
\qquad \mathcal A^{AB}=L_K^{-1}\Lambda^{AB}.
\tag{6}
\]

Factors fixed by spinor-index conventions in (5) do not affect the estimates; the action normalization remains the source's exact convention. The fields satisfy the scalar equation $D^2\phi^{AB}=\sqrt2 i[\lambda^A,\lambda^B]$.

Every absolute value below can be read as the sum of matrix norms of coefficients in the fixed sixteen-generator Grassmann algebra. This is a finite-dimensional submultiplicative norm, so an estimate on $\phi\lambda\lambda$ controls every quartic coefficient separately.

The off-diagonal fermionic matrix is a commutator of the sign matrix $S_{ii}=(-1)^i$ with the discrete Hilbert transform $H_{ij}=1/(i-j)$, $H_{ii}=0$. The full-line transform has norm $\pi$, and finite sections cannot increase this norm. Consequently the data of the preceding note obey

\[
\|\mathcal M'_K\|
\leq4|\xi|+8\pi\rho^2|t|,
\tag{7}
\]

uniformly in $K$. Its upper block is $\mu_i=4\rho(-1)^i\bar\eta$ and must be treated with the weights in $f$, rather than bounded by its unweighted $\sqrt K$ norm.

The scalar matrix also has a uniform operator bound. The exact finite-chain row formula from the preceding note writes, after stripping fixed Grassmann factors,

\[
\Omega_{ij}=\frac{\lambda_{ij}}{(i-j)^2}
-\rho^2\frac{r_i-r_j}{(i-j)^2},
\quad
r=(\mathbf1+\rho^2\mathsf A_K)^{-1}b.
\tag{8}
\]

The positive Laplacian gives $\|r\|_\infty\leq\|b\|_\infty\leq C$. Thus $|\Omega_{ij}|\leq C(|i-j|^{-3}+|i-j|^{-2})$, and the Schur test gives

\[
\sup_K\|\mathcal A_K\|<\infty.
\tag{9}
\]

## Uniform field bound

For $p>1$, define $S_p=\sum_iq_i^{-p/2}$. At $r\geq1$, comparison with the full integer line gives

\[
\sup_{\tau,K}S_p\leq C_pr^{1-p}.
\tag{10}
\]

Writing $s_i=(-1)^i$, formula (3) implies

\[
|s^Tf_Kv|\leq2S_3,
\qquad
\|f_Kv\|\leq2\sqrt{S_6},
\qquad
\|v\|=\sqrt{S_2}.
\tag{11}
\]

For example, the rank-one part of the first expression is bounded by $(\rho^2S_2/\Pi_K)S_3\leq S_3$. For the second, Cauchy–Schwarz gives $S_3^2\leq S_2S_4$ and $S_4^2\leq S_2S_6$, which bounds the rank-one term by $\sqrt{S_6}$.

Expanding (5) into its upper $\mu$ and lower $\mathcal M'$ pieces therefore gives

\[
|\lambda_K|
\leq C\Pi_K^{-1}
\left(S_3+\sqrt{S_2S_6}\right)
\leq Cr^{-2}\qquad(r\geq1).
\tag{12}
\]

The $\mathcal M'$ term is bounded by $Cr^{-3}$; the displayed weaker bound includes the upper block.

For the first term of (6), use $f_K\leq\operatorname{diag}(q_i^{-1})$, (7), and $\|f_K\|\leq r^{-2}$. The quadratic form is bounded by

\[
C\frac{\rho^2S_2}{\Pi_K}
\left(1+\|\mathcal M'_K\|^2r^{-2}\right).
\]

The second term is at most $\|\mathcal A_K\|\rho^2S_2/\Pi_K$. Hence

\[
|\phi_K|\leq Cr^{-1}\qquad(r\geq1).
\tag{13}
\]

The apparent singularities of these bounds near an instanton center are removable uniformly in $K$. If $q_k<1/16$, all other $q_j$ are bounded below by a constant times $(j-k)^2$. Put $R=\sum_{j\ne k}q_j^{-1}$ and $T=\sum_{j\ne k}s_jq_j^{-1}$, both uniformly bounded. The Schur complement gives

\[
f_{kk}=\frac{1+\rho^2R}{q_k+\rho^2+q_k\rho^2R},
\qquad
f_{kj}=-\frac{\rho^2}{q_k+\rho^2+q_k\rho^2R}\frac1{q_j},
\tag{14}
\]

and

\[
(f_Ks)_k
=\frac{s_k(1+\rho^2R)-\rho^2T}
{q_k+\rho^2+q_k\rho^2R}.
\tag{15}
\]

Equations (14)–(15), together with the square-summable $q_j^{-1}$ tails, bound $\|f_K\|$ and $\|f_Ks\|_2$ uniformly in the core. Away from these disjoint core neighborhoods the same bounds are immediate. Formula (5), $\|U_K\|=1$, and (7) now give a uniform core bound for $\lambda_K$. For (6), use $\rho^2S_2/\Pi_K\leq1$ and the core bound for $f_K$ to obtain the analogous scalar bound.

Combining core and large-$r$ estimates proves

\[
\boxed{
|\lambda_K|\leq C(1+r)^{-2},\qquad
|\phi_K|\leq C(1+r)^{-1}.
}
\tag{16}
\]

These are coefficientwise bounds, not positivity claims about nilpotent fields.

## Chain end and spatial tail

Let $I_K=[-1/2,K-1/2]$ be the union of the $K$ time cells and let $d$ be the distance of $\tau$ from $I_K$. For $\tau\notin I_K$, the same sums obey the half-line estimate

\[
S_p\leq C_p(1+\sqrt{r^2+d^2})^{1-p}
\]

away from the uniformly controlled edge core. Repeating (11)–(12) yields

\[
|\lambda_K|\leq C(1+\sqrt{r^2+d^2})^{-2}
\qquad(\tau\notin I_K).
\tag{17}
\]

Use the on-shell quartic density in Dorey's equation (3.5), after dropping its scalar divergence,

\[
\mathcal D_K
=\frac{i\sqrt2}{g_{\rm YM}^2}
\epsilon_{1BCD}\operatorname{tr}
\bigl(\lambda_K^1[\lambda_K^B,\phi_K^{CD}]\bigr).
\tag{18}
\]

Its coefficient norm is bounded by $C|\phi_K||\lambda_K|^2$. Equations (16)–(17) imply the uniform exterior estimate

\[
\int_{\tau\notin I_K}d\tau\,d^3\mathbf x\,|\mathcal D_K|
\leq C\int_0^\infty\frac{r^2\,dr}{1+r}
\int_0^\infty\frac{dd}{(1+r+d)^4}
<\infty,
\tag{19}
\]

with a bound independent of $K$. Its contribution divided by $K$ vanishes. Inside $I_K$, the length of the time interval cancels the factor $1/K$, and (16) gives

\[
\frac1K\int_{I_K}d\tau\int_{r>R}d^3\mathbf x\,|\mathcal D_K|
\leq C\int_R^\infty\frac{r^2\,dr}{(1+r)^5}
\leq\frac{C'}{R^2}
\qquad(R\geq1).
\tag{20}
\]

Thus neither the chain ends nor a spatial tail can carry a nonvanishing action density missed by taking the local periodic limit.

## Interior convergence

Translate a cell with index $j_K$ to the origin and assume both distances to the chain ends tend to infinity. The scalar sum in $\Pi_K$, the vectors $v_K$ and $u_{K,i}=q_i^{-1}$, and the diagonal-plus-rank-one formula for $f_K$ converge on compact subsets away from the removable gauge singularities. Their spatial and time derivatives converge there as well. The $\ell^2$ tails of $v_K,u_K$ make these statements compatible with products of uniformly bounded ADHM matrices.

The fermion matrices $\mathcal M'_K$ are finite compressions of a bounded full-line Hilbert-transform commutator and therefore converge strongly after this translation. A common factor $(-1)^{j_K}$ multiplies all fermionic coordinates; it disappears from the scalar and quartic densities. The upper block presents no unweighted summation problem: explicitly,

\[
f_Ks=\operatorname{diag}(q_i^{-1})s
-\frac{\rho^2}{\Pi_K}u_K\sum_i\frac{s_i}{q_i},
\qquad
s^Tf_Ks=S_2-\frac{\rho^2}{\Pi_K}
\left(\sum_i\frac{s_i}{q_i}\right)^2.
\tag{21}
\]

Every sum in (21) converges absolutely locally. These formulas control all upper-block terms in (5)–(6).

It remains to check that the finite-chain scalar matrix has the intended interior limit. The row equation in (8) has a uniform maximum bound. Every pointwise subsequential limit of its translated rows obeys

\[
(1+\rho^2a)r_i
=\rho^2\sum_{n\ne0}\frac{r_{i+n}}{n^2},
\qquad a=\sum_{n\ne0}n^{-2},
\tag{22}
\]

because $b_i\to0$ in interior cells and the kernel $n^{-2}$ is summable. Taking the supremum of absolute values in (22) gives

\[
\|r\|_\infty
\leq\frac{\rho^2a}{1+\rho^2a}\|r\|_\infty,
\]

so the only bounded limit is zero. Hence the row correction in (8) vanishes entrywise in interior cells. Its uniform $|i-j|^{-2}$ Schur bound upgrades this to strong convergence on $\ell^2$. The limiting scalar matrix is precisely the odd $1/(i-j)^3$ solution already found in the matrix calculation.

Substitution into (5)–(6) proves local convergence of the physical fermion and scalar fields, and hence of $\mathcal D_K$. The uniform core bounds permit dominated convergence through the instanton centers without choosing a common singular-gauge representative there. The limiting fields are antiperiodic for $\lambda$ and periodic for $\phi$ by the index-shift argument, and the density $\mathcal D_\beta$ is periodic.

## Action limit and thermal boundary

For each fixed spatial radius $R$, interior cell integrals converge to

\[
\int_{-1/2}^{1/2}d\tau\int_{r\leq R}d^3\mathbf x\,\mathcal D_\beta.
\]

This convergence is uniform over cells whose distance from both ends tends to infinity: otherwise a sequence of such cells would contradict the preceding translated-cell limit. All cell integrals are bounded by (16). Removing a fixed number of end cells, taking $K\to\infty$, and then increasing the number removed is the elementary Cesàro argument for

\[
\lim_{K\to\infty}\frac1K
\int_{I_K}d\tau\int_{r\leq R}d^3\mathbf x\,\mathcal D_K
=\int_{-1/2}^{1/2}d\tau\int_{r\leq R}d^3\mathbf x\,\mathcal D_\beta.
\tag{23}
\]

The exterior estimate (19) and the uniform spatial tail (20) then allow $R\to\infty$, giving

\[
\lim_{K\to\infty}\frac1K\int_{\mathbb R^4}\mathcal D_K
=\int_{S^1\times\mathbb R^3}\mathcal D_\beta.
\tag{24}
\]

For every finite chain, the left integral is exactly its quartic action by the finite-charge field equations and Dorey's equation (3.5). For the limiting thermal fields, the same local identity applies. Its two temporal faces cancel because the scalar bilinear is periodic. Differentiating (3) and (6) in the large-$r$ estimates gives $D_r\phi_\beta=O(r^{-2})$, while $\phi_\beta=O(r^{-1})$. Thus the spatial scalar surface term is $O(r^2r^{-1}r^{-2})=O(r^{-1})$ and vanishes. Therefore the right side of (24) is the one-period classical quartic action.

Equation (24) closes the action-transfer step. Inserting the previously proved finite-chain matrix limit yields (1), with no additional factor of the period or of two. Changing from these ADHM fermionic coordinates to a normalized zero-mode basis remains a change of variables with its accompanying Jacobian; it is not part of the action identity. The determinant, operator insertions, and integration over caloron moduli remain outside this result.
