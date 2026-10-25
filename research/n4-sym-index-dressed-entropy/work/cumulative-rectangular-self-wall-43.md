# Rectangular self wall

Date: 2026-10-25. Batch 43. For the $q$-Whittaker reference, the scalar finite norm correction saturates exponentially above a rectangular shift, uniformly in the remaining partition. The length projection does not saturate in the same sense: its first normal-ordered return has exact normalized amplitude $1-w^L$ above the rectangle $(L^m)$. Its constant term is one for every $L,m\ge1$. A rectangle therefore cannot supply a large physical-degree barrier for an individual self contraction. A smaller covariance obtained by dualizing that self integral still has the auxiliary rank-$m$ barrier. This note supplies these precise comparisons, not a stronger entropy estimate.

The [entry](../ENTRY.md) was reread in full. The $q$-Whittaker reference and its now-controlled inverse and oblique correction are defined in [the companion batch-43 note](cumulative-whittaker-inverse-43.md). The complete normal-ordered self operator is the one in [batch 42](cumulative-macdonald-obstruction-42.md#residual-self-operator). The present calculation does not review those results or remove either auxiliary gauge projection.

## Scalar correction above a rectangle

Write $w=x_1$, with physical grading $h(w)=2$, and use

$$
A_k=(1-w^k)^{-1},\qquad
B_k=\frac{(1-p^k)(1-q^k)}{(1-x_2^k)(1-x_3^k)},
\qquad b_k=B_k-1.
\tag{1}
$$

The physical balancing relation remains $pq=wx_2x_3$. The stable $q$-Whittaker pairing has

$$
\langle\mathsf p_\lambda,\mathsf p_\mu\rangle_A
=\delta_{\lambda\mu}z_\lambda\prod_j(1-w^{\lambda_j}).
$$

Let $P_\lambda=P_\lambda(\,\cdot\,;w,0)$, pad partitions of length at most $m$ by zeros, and define

$$
Z(w)=(w;w)_\infty,\qquad
D_{m,\lambda}=(w;w)_{\lambda_m}^{-1}.
\tag{2}
$$

The full operator $\mathcal D_m$ includes the $q$-Whittaker length projection: it acts as $D_{m,\lambda}$ on $P_\lambda$ for $\ell(\lambda)\le m$, and vanishes on the remaining $P_\lambda$.

For every integer $L\ge1$ and every $\ell(\lambda)\le m$, the shifted scalar correction satisfies

$$
\boxed{
Z(w)D_{m,\lambda+(L^m)}
=(w^{\lambda_m+L+1};w)_\infty
=1+O(w^{L+1}).
}
\tag{3}
$$

This is an exact product identity. Its physical correction begins at height at least $2L+2$.

For $Q=e^{-2\tau}\in(0,1)$ and the scalar coefficient Wiener norm, one has the uniform bound

$$
\boxed{
\left\|Z D_{m,\lambda+(L^m)}-1\right\|_\tau
\le\exp\left(\frac{Q^{L+1}}{1-Q}\right)-1.
}
\tag{4}
$$

Indeed, for $K=\lambda_m+L+1$, the absolute coefficients of $(w^K;w)_\infty-1$ are bounded by $\prod_{j\ge K}(1+Q^j)-1$. Its logarithm is at most $Q^K/(1-Q)$. The reciprocal comparison is also uniform:

$$
\left\|(Z D_{m,\lambda+(L^m)})^{-1}-1\right\|_\tau
\le
\exp\left(\frac{Q^{L+1}}{(1-Q)(1-Q^{L+1})}\right)-1.
\tag{5}
$$

At every fixed $\tau>0$, these scalar deviations are $O_\tau(e^{-2\tau L})$. This statement concerns the scalar correction on its diagonal. It does not assert that the full oblique operator, after conjugation and normal ordering, differs from the identity by the same bound.

## Exact shifted multiplication

Let $\Pi_m^A$ be the stable $q$-Whittaker projection onto $\ell(\lambda)\le m$, and let

$$
S_LP_\lambda=P_{\lambda+(L^m)}
\qquad(\ell(\lambda)\le m).
$$

For every symmetric polynomial $F$, restriction to $m$ variables and
$P_{\lambda+(L^m)}(U)=\det(U)^LP_\lambda(U)$ give

$$
\boxed{
\Pi_m^A M_F S_L=S_L\Pi_m^A M_F
\quad\text{on the length-at-most-$m$ subspace}.
}
\tag{6}
$$

Here $M_F$ denotes multiplication by $F$. Define a diagonal operator on that subspace by

$$
T_LP_\mu=(w^{\mu_m+L+1};w)_\infty P_\mu.
$$

Equations (3) and (6) yield the exact intertwining identity

$$
\boxed{
Z\mathcal D_mM_FS_L
=S_LT_L\Pi_m^AM_F.
}
\tag{7}
$$

Thus the scalar correction can be isolated before applying the derivatives in the normal-ordered self operator. The projection remains between multiplication and those derivatives. It cannot be omitted merely because $T_L$ has the high-degree onset in (3).

## First length-wall return

Let $R=(L^m)$ and let $Q_m^A=I-\Pi_m^A$. The one-box $q$-Whittaker Pieri rule gives

$$
\mathsf p_1P_R
=P_{(L+1,L^{m-1})}
+(1-w^L)P_{(L^m,1)}.
\tag{8}
$$

Only the second summand crosses the length wall. The stable norms are

$$
n_R=(w;w)_L,\qquad
n_{(L^m,1)}=(w;w)_{L-1}(1-w),
$$

so their ratio is $(1-w)/(1-w^L)$. Since multiplication by $\mathsf p_1$ has bilinear adjoint $(1-w)\partial_{\mathsf p_1}$, orthogonality and (8) prove

$$
\begin{aligned}
\frac{\left\langle P_R,
\partial_{\mathsf p_1}Q_m^AM_{\mathsf p_1}P_R
\right\rangle_A}{n_R}
&=\frac{(1-w^L)^2}{1-w}\,
\frac{n_{(L^m,1)}}{n_R}\\
&=\boxed{1-w^L.}
\end{aligned}
\tag{9}
$$

This is a bilinear identity throughout $|w|<1$, where the displayed norm denominators are nonzero. It does not rely on a positive measure at complex phases.

At $w=0$, the statement reduces to the ordinary Schur calculation

$$
\mathsf p_1s_{(L^m)}
=s_{(L+1,L^{m-1})}+s_{(L^m,1)},
\qquad
\left\langle s_R,
\partial_{\mathsf p_1}(I-E_m^*E_m)
\mathsf p_1s_R\right\rangle=1.
\tag{10}
$$

Thus the first wall return has nonzero constant physical coefficient for every $L,m$. Its scalar Wiener norm is $1+Q^L$, and $|1-w^L|\ge1-Q^L$ on $|w|\le Q$. It is not exponentially suppressed as the rectangle widens.

The complete normal-ordered self operator is

$$
\mathcal W_{m,b}
=\sum_{\mathbf n}\frac{(-b)^{\mathbf n}}{\mathbf n!}
\partial_{\mathsf p}^{\mathbf n}\mathcal D_mM_{\mathsf p}^{\mathbf n}.
\tag{11}
$$

The first residual $b_1$ begins with $x_2+x_3$ at physical height two. Consequently the length-wall term diagnosed by (9) can occur at height two, even when $L=N+m$ is arbitrarily large. The scalar saturation in (3) therefore does not raise the first physical degree of the normal-ordered wall correction to order $N$. Higher contractions can still cancel this term in a complete two-node sector; no lower bound on that full sector follows from (9).

## Self duality does not raise the rank barrier

An individual self integral is the auxiliary unitary index with single-letter source $f^{\rm self}=-\gamma$. Its dual covariance is

$$
\frac{f^{\rm self}}{1-f^{\rm self}}
=-\frac\gamma{1+\gamma}=-f.
\tag{12}
$$

The physical Wiener growth of $f$ has only two denominator directions. This makes a self-dual expansion attractive, but its finite-rank cutoff is still the auxiliary rank $m$. A rectangular determinant on both polynomial legs does not change that cutoff: it cancels pointwise against its inverse because the self weight is neutral under the central $U(1)$.

The rank-one case makes this obstruction explicit. For every $L\ge0$,

$$
\int_{U(1)}\operatorname{PE}[-\gamma]
\det(U)^L\det(U)^{-L}\,dU
=\operatorname{PE}[-\gamma].
\tag{13}
$$

Let $J_1$ denote this auxiliary index and $J_\infty=\prod_{k\ge1}(1+\gamma_k)^{-1}$ its stable index. The minimum-degree character-cutoff calculation, with leading letter $-x_1-x_2-x_3$, gives

$$
\boxed{
\frac{J_1}{J_\infty}
=1-e_2(x_1,x_2,x_3)+O_h(5).
}
\tag{14}
$$

Indeed, the omitted column at source degree two contributes $-h_2[-(x_1+x_2+x_3)]=-e_2(x_1,x_2,x_3)$. It has physical height four, independently of $L$. A claim that rectangular insertion alone replaces the rank-$m$ onset by an onset involving $N+m$ is therefore false even before taking a large-rank limit.

The exact norm bounds in the companion note remain useful: the finite inverse and oblique correction no longer force an uncontrolled basis cost. Equations (9) and (14) identify what they do not remove. A stronger coefficient estimate must retain the joint two-node projection, its cross kernels, and its rectangular selection while controlling the normal-ordered wall returns. No complete $O(\tau^{-2})$ sector pressure or stronger original coefficient entropy bound is proved here.
