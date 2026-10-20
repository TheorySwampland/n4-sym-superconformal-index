# Correlated creation and hole Gram bound

The Schur creation factor and the complete coherent hole graph admit a joint coefficient-majorant estimate with a universal source base. If $\mathsf J_{N,r}(q)$ is the degree-$r$ restriction of their Gaussian contraction, then

$$
\boxed{
\left\|\overline{\mathsf J}_{N,r}(Q)\right\|
\le \sqrt{K_Q}(1+Q)^{r/2}
\le \sqrt{K_Q}(\sqrt2)^r,
\qquad
K_Q=\sup_{h\ge0}\frac{Q^{h^2}}{(Q;Q)_h}<\infty.
}
\tag{1}
$$

Here the bar denotes the entrywise absolute value of every Taylor coefficient, evaluated at $0<Q<1$, and the matrix norm is the Hall-Schur operator norm. The prefactor is independent of the native rank $N$. This estimate uses an actual operator row-column factorization; it does not infer a source matrix bound from an unrelated positive diagonal quantity.

This does not yet give the complete node-channel estimate, because an additional compressed scattering factor shares the same Gaussian variables. The remaining correlated factor is identified below. The derivation awaits independent review.

## Coherent contraction

Use the filled-tail coordinates and notation of [the Gaussian hole Gram calculation](ward-node-gaussian-hole-gram.md). In particular,

$$
\mathsf G_N(T)
=e^{\sum_m t_ma_m}\Pi_Ne^{-\sum_m t_ma_m}
=\sum_{A,B}\varepsilon_{A,B}s_{\lambda(A,B)'}[T]\mathsf F_{A,B},
\qquad
p_m[T]=\sqrt m\,t_m.
\tag{2}
$$

The finite sets $A,B\subset\mathbb Z_{\ge0}$ have equal cardinality, $\lambda(A,B)$ has Frobenius arms $A$ and legs $B$, and $\mathsf F_{A,B}$ fills precisely the tail holes $B$ while deleting the occupied upper sites $A$. It is a signed partial isometry. Its source-degree shift is $-|\lambda(A,B)|$.

On $\operatorname{Ran}\Pi_N$, write $c_m=\Pi_Na_m\Pi_N$. Schur creation is ordinary multiplication in the symmetric polynomial space on $N$ variables:

$$
\exp\!\left(\sum_m w_mc_m^\dagger\right)
=\sum_\sigma s_\sigma[W]M_{s_\sigma},
\qquad p_m[W]=\sqrt m\,w_m.
\tag{3}
$$

All multiplication coefficients in the Schur basis are nonnegative Littlewood–Richardson integers. The finite-variable multiplication operator is the compression of ordinary Hall-Fock multiplication to partitions of length at most $N$.

Let $\mathbb E_q$ denote the formal Gaussian pairing with covariance $q^m$ in mode $m$. Thus

$$
\mathbb E_q\bigl(s_\sigma[W]s_\tau[T]\bigr)
=\delta_{\sigma\tau}q^{|\sigma|}.
\tag{4}
$$

Define the correlated creation-hole operator

$$
\begin{aligned}
\mathsf J_N(q)
&=\mathbb E_q\!\left[
\exp\!\left(\sum_m w_mc_m^\dagger\right)\mathsf G_N(T)
\right]\\
&=\sum_{A,B}\varepsilon_{A,B}q^{|\lambda(A,B)|}
M_{s_{\lambda(A,B)'}}\mathsf F_{A,B}.
\end{aligned}
\tag{5}
$$

The creation and deletion degrees cancel, so (5) preserves source degree. At degree $r$, only $|\lambda(A,B)|\le r$ can contribute. Thus (5) is a finite polynomial in $q$ on each degree block, with no analytic interchange needed for the coefficient-majorant statement.

There is an additional exact rank restriction:

$$
M_{s_{\lambda'}}=0\quad\text{if}\quad\lambda_1>N.
\tag{6}
$$

For nonempty Frobenius data, $\lambda_1=\max A+1$. Consequently (5) can be restricted to $A\subset\{0,\ldots,N-1\}$.

## Operator row and column

Let $|\mathsf F_{A,B}|$ be the entrywise absolute-value matrix in the wedge-Schur basis. This is again a partial isometry: its nonzero entries are $1$, with no repeated input or output. Since multiplication has nonnegative Schur coefficients, (5) gives the entrywise bound

$$
\overline{\mathsf J}_{N,r}(Q)
\le
\sum_{A,B}Q^{|\lambda|}
M_{s_{\lambda'}}|\mathsf F_{A,B}|
\big|_{\mathcal H_r}.
\tag{7}
$$

Factor the right side as an operator row times an operator column, assigning $Q^{|\lambda|/2}$ to each factor. Their intermediate summand is the finite-variable space of degree $r-|\lambda|$.

For the row Gram operator, enlargement from the finite-variable space to the full Hall space gives

$$
\begin{aligned}
\mathsf R\mathsf R^\dagger
&=\sum_{A,B}Q^{|\lambda|}
M_{s_{\lambda'}}M_{s_{\lambda'}}^\dagger
\big|_{\Pi_N\mathcal H_r}\\
&\le
\Pi_N\left(\sum_\sigma Q^{|\sigma|}M_{s_\sigma}M_{s_\sigma}^\dagger\right)\Pi_N
\big|_{\mathcal H_r}.
\end{aligned}
\tag{8}
$$

Every partition has exactly one Frobenius pair $(A,B)$, so this enlargement introduces no multiplicity. The normal-ordered Cauchy identity evaluates the full-space operator in (8):

$$
\sum_\sigma Q^{|\sigma|}M_{s_\sigma}M_{s_\sigma}^\dagger
=\Psi_{1+Q},
\qquad
\Psi_{1+Q}(p_m)=(1+Q^m)p_m.
\tag{9}
$$

For example, on a power-sum monomial $p_\nu$ its eigenvalue is $\prod_j(1+Q^{\nu_j})$. Since $1+Q^m\le(1+Q)^m$, its degree-$r$ operator norm is at most $(1+Q)^r$. Hence

$$
\|\mathsf R\mathsf R^\dagger\|\le(1+Q)^r.
\tag{10}
$$

The column Gram operator is diagonal. An input basis vector $|S;B\rangle$ with $|B|=h$, $|S|=N+h$ has eigenvalue

$$
Q^{h+\sum_{b\in B}b}
\,e_h\!\left[Q^a:a\in S\cap\{0,\ldots,N-1\}\right].
\tag{11}
$$

This follows because the only surviving terms have exactly its hole set $B$, while the deleted particles form any $h$-element subset of $S\cap\{0,\ldots,N-1\}$. The signs disappear in $|\mathsf F_{A,B}|^\dagger|\mathsf F_{A,B}|$.

The maximum over all inputs in the $h$-hole sector is

$$
\left\|\mathsf C_h^\dagger\mathsf C_h\right\|
=Q^{h^2}{N\brack h}_Q
\le\frac{Q^{h^2}}{(Q;Q)_h}
\quad(0\le h\le N),
\tag{12}
$$

and the sector is zero for $h>N$. The maximum is attained by $B=\{0,\ldots,h-1\}$ and $S=\{0,\ldots,N+h-1\}$, whose partition is the rectangle $(h^{N+h})$. Thus the full value in (12) is first attained at source degree $h(N+h)$. At a smaller fixed degree it remains a valid upper bound.

The different hole sectors are orthogonal input blocks. Therefore

$$
\|\mathsf C^\dagger\mathsf C\|\le K_Q.
\tag{13}
$$

Combining (7), the nonnegative-matrix monotonicity of the operator norm, and (10)–(13) proves (1). One can retain the sharper finite-rank expression

$$
K_{N,r}(Q)
=\max_{\substack{0\le h\le N\\h(N+h)\le r}}
Q^{h^2}{N\brack h}_Q
\le K_Q
\tag{14}
$$

in the same bound.

## Remaining channel correlation

After the exact vacuum-loop resummation from [the Gaussian hole calculation](ward-node-gaussian-hole-gram.md), the right node channel contains

$$
\left(\prod_{m\ge1}(1-q^m)\right)
\mathbb E_q\!\left[
 e^{\sum t_mc_m}e^{\sum w_mc_m^\dagger}
 \Pi_Ne^{-\sum t_ma_m}
\right].
\tag{15}
$$

Since $\Pi_Ne^{-\sum t_ma_m}=e^{-\sum t_mc_m}\mathsf G_N(T)$, its integrand is

$$
 e^{C(T)}e^{C^\dagger(W)}e^{-C(T)}\mathsf G_N(T),
\qquad C(T)=\sum_m t_mc_m.
\tag{16}
$$

Inserting $e^{C^\dagger(W)}e^{-C^\dagger(W)}$ on the left separates the compressed commutator exactly:

$$
 e^{C^\dagger(W)}\mathsf R_N(T,W)\mathsf G_N(T),
\quad
\mathsf R_N(T,W)
=e^{-C^\dagger(W)}e^{C(T)}e^{C^\dagger(W)}e^{-C(T)}.
\tag{17}
$$

The theorem (1) estimates the Gaussian contraction with $\mathsf R_N$ replaced by the identity. The complete channel retains $\mathsf R_N$, which depends on both variables appearing in the same contraction. A pointwise bound on $\mathsf R_N$ cannot be multiplied by (1), since (1) is a coefficient-majorant bound after the correlated Gaussian contraction.

In particular, separating the creation factor before summing its shared contractions leads to the annihilation-before-creation bath

$$
\mathsf S_Q
=\mathbb E_Q\!\left[
 e^{\sum t_mc_m}e^{\sum\overline{t_m}c_m^\dagger}
\right]
=\sum_\sigma Q^{|\sigma|}M_{s_\sigma}^\dagger M_{s_\sigma}.
\tag{18}
$$

This differs from the normal-ordered row Gram in (9). Bounding it independently restores parameter-dependent source growth or a quadratic native-rank background. Thus the new conclusion is precisely the full coefficient-majorant estimate (1) for the concrete correlated creation-hole contraction (5). Keeping the compressed scattering factor through the shared Gaussian pairing, and then through the opposite physical channel, remains open in the critical range $N\asymp\sqrt r$.
