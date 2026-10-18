# Schur triangularity of the marked Ward operator

The regular marked operator $K_d$ from [ward-baxter-finite.md](ward-baxter-finite.md) admits a parameter-independent triangular basis. Its diagonal entries are the corner monomials $q^i u^{\lambda'_{i+1}}$. This supplies an algebraic proof of the corner spectrum, including at parameter collisions, without introducing eigenvector denominators. It does not supply the full power-sum diagonal norm bound required by the Ward argument.

## Conjugated operator

Work in $V_d=\bigoplus_{i=0}^d y^i\Lambda_{d-i}$ and write $X$ for the alphabet whose power sums are $p_m$. Thus $p_m[X-y]=p_m[X]-y^m$; this is plethystic subtraction. Let

$$
(Sf)[X;y]=f[X-y;y],\qquad
(D_a f)[X;y]=f[X;ay],
$$

and define

$$
Q(v;X)=\exp\left(\sum_{m\ge1}\frac{1-u^m}{m}p_m[X]v^m\right).
$$

The block formula for $K$ gives

$$
\widetilde Kf[X;y]
:=(S^{-1}KS)f[X;y]
=\operatorname{CT}_w\frac{Q(w^{-1};X)}{1-qy/w}
f[X+qy-w;w].
$$

The factor $(1-qy/w)^{-1}$ is expanded in nonnegative powers of $y/w$. If $H_u$ denotes this operator at $q=1$, the entire $q$ dependence is auxiliary-variable scaling:

$$
\boxed{\widetilde K=D_qH_u.}
$$

In particular, $q^j$ multiplies an output with auxiliary degree $j$.

## Compact Schur formula

Define the $\Lambda$-linear triangular map

$$
\Gamma(y^i)=\sum_{r=0}^i h_r[X]y^{i-r},
\qquad
\Gamma^{-1}(y^i)=\sum_{r=0}^i(-1)^r e_r[X]y^{i-r}.
$$

At $q=1$, the original block formula reduces to

$$
K(y^if)=\sum_{j=0}^i u^j y^jQ_{i-j}f
=\Gamma^{-1}D_u\Gamma(y^if),
$$

because $Q(v)=H(v)E(-uv)$. Consequently, with $W=\Gamma S$,

$$
H_u=W^{-1}D_uW,\qquad H_uH_v=H_{uv}.
$$

The Bernstein identity and the inverse formula for $\Gamma$ give

$$
W(s_\lambda[X]y^i)
=\sum_{k\ge0}y^k s_{(i-k,\lambda)}[X],
\qquad
W^{-1}(s_\tau[X]y^k)
=(-1)^k e_k[X]s_\tau[X+y].
$$

Here $s_{(a,\lambda)}$ is the generalized Schur function defined by the Jacobi–Trudi determinant, including its usual straightening sign and vanishing cases. For completeness, the coefficient of $y^k$ in the first identity is

$$
\sum_{r\ge0}(-1)^r h_{i-k+r}e_r^\perp s_\lambda
=s_{(i-k,\lambda)}.
$$

For the second identity, apply $S^{-1}$ to $\Gamma^{-1}(s_\tau y^k)$ and use $e_r[X+y]=e_r[X]+ye_{r-1}[X]$; the sum telescopes. We obtain the finite formula

$$
\boxed{\displaystyle
H_u(s_\lambda[X]y^i)
=\sum_{k\ge0}(-u)^k e_k[X]s_{(i-k,\lambda)}[X+y].}
$$

Every nonzero summand has total degree $|\lambda|+i$; terms with $k>|\lambda|+i$ vanish.

## Dominance order

For a basis vector $s_\lambda y^i$, define its augmented partition

$$
\mu=\operatorname{sort}(\lambda\cup(i)),
$$

omitting zero parts. Order these basis vectors by any total order extending increasing dominance of $\mu$, and within a fixed $\mu$ by increasing $i$. We prove that every output of $H_u$ precedes or equals its input in this order.

Consider a nonzero generalized Schur function $s_{(i-k,\lambda)}$. Put $t=i-k$ and

$$
r=\#\{a\ge1:\lambda_a-a>t\}.
$$

Jacobi–Trudi straightening gives

$$
s_{(i-k,\lambda)}=(-1)^r s_\tau,
\qquad
\tau=(\lambda_1-1,\ldots,\lambda_r-1,i-k+r,
\lambda_{r+1},\ldots).
$$

Terms with a repeated shifted part or a negative terminal part vanish. Pad partitions with zeros and put $L_j=\sum_{a=1}^j\lambda_a$. The partial sums of $\eta=\tau+(1^k)$ satisfy

$$
\sum_{a=1}^j\eta_a
=
\begin{cases}
L_j-\max(0,j-k),&j\le r,\\
L_{j-1}+i-\max(0,k-j),&j\ge r+1.
\end{cases}
$$

On the other hand,

$$
\sum_{a=1}^j\mu_a=\max(L_j,L_{j-1}+i).
$$

Thus $\eta\preceq\mu$ in dominance order.

Suppose $s_\rho[X]y^j$ occurs in $e_k[X]s_\tau[X+y]$. This expression is coefficientwise contained in $(e_ks_\tau)[X+y]$, since

$$
e_k[X+y]s_\tau[X+y]
=e_k[X]s_\tau[X+y]+ye_{k-1}[X]s_\tau[X+y]
$$

and both summands are Schur-positive in $X,y$. By vertical Pieri, every partition $\sigma$ occurring in $e_ks_\tau$ satisfies $\sigma\preceq\tau+(1^k)=\eta$. By horizontal branching, $\sigma/\rho$ is a horizontal strip of size $j$, which implies

$$
\operatorname{sort}(\rho\cup(j))\preceq\sigma.
$$

One direct proof of the last implication uses the interlacing $\sigma_a\ge\rho_a\ge\sigma_{a+1}$. If $S_h$ and $R_h$ are the respective partial sums, then $S_h\ge R_h$ and

$$
S_h-R_{h-1}
=j+\sum_{a\ge h}\rho_a-\sum_{a\ge h+1}\sigma_a
\ge j.
$$

These are precisely the two inequalities required for the partial sums of $\operatorname{sort}(\rho\cup(j))$. Hence every output obeys

$$
\operatorname{sort}(\rho\cup(j))\preceq\mu.
$$

## Coefficient at fixed augmented partition

We first isolate a Pieri coefficient. Let $\mu=\tau+(1^k)$, and let $j$ be a part of $\mu$, allowing $j=0$ by zero padding. Let $\rho$ be obtained from $\mu$ by removing one part $j$. Then

$$
\boxed{\displaystyle
[s_\rho[X]y^j]e_k[X]s_\tau[X+y]
=\begin{cases}
1,&j\le\mu_{k+1},\\
0,&j>\mu_{k+1}.
\end{cases}}
$$

Indeed, the coefficient counts intermediate partitions $\beta$ such that $\tau/\beta$ is a horizontal strip of size $j$ and $\rho/\beta$ is a vertical strip of size $k$. When $k>0$, $\mu_k>\mu_{k+1}$.

If $j>\mu_{k+1}$, the removed part has index at most $k$. For every $a\ge k$, horizontal interlacing and containment force

$$
\rho_a\ge\beta_a\ge\tau_{a+1}=\mu_{a+1}=\rho_a.
$$

The vertical strip would then have to place $k$ boxes in the first $k-1$ rows, which is impossible.

If $j\le\mu_{k+1}$, choose the removed part at an index greater than $k$. For $a\le k$ we have $\rho_a=\mu_a$ and $\tau_a=\mu_a-1$, so the vertical-strip condition forces $\beta_a=\rho_a-1$. These already account for all $k$ vertical boxes, forcing $\beta_a=\rho_a$ for $a>k$. This is a partition and interlaces $\tau$, so there is exactly one such $\beta$. This argument also covers $k=0$ and $j=0$ with zero padding.

Return to the straightened term above. An output can have augmented partition exactly $\mu$ only if $\tau+(1^k)=\mu$. Equality in the partial-sum inequalities at $j=r$ and $j=r+1$ forces $r\le k\le r+1$; when $r=0$, the first inequality is vacuous and the same conclusion follows from $j=1$. Straightening then leaves exactly two possibilities:

* $k=r=a$, where $a=\#\{b:\lambda_b>i\}=\lambda'_{i+1}$. Here
    $$
    \tau=(\lambda_1-1,\ldots,\lambda_a-1,i,\lambda_{a+1},\ldots),
    \qquad \mu_{k+1}=i.
    $$
    The coefficient lemma permits only output marks $j\le i$.
* $k=r+1=b+1$, where $b=\#\{c:\lambda_c\ge i\}$ and $i\ge1$. Here
    $$
    \tau=(\lambda_1-1,\ldots,\lambda_b-1,i-1,\lambda_{b+1},\ldots),
    \qquad \mu_{k+1}=\lambda_{b+1}<i.
    $$
    The coefficient lemma permits only output marks $j<i$.

Only the first case can return the input $s_\lambda y^i$. Its branching coefficient is one, and its straightening sign gives

$$
[s_\lambda y^i]H_u(s_\lambda y^i)
=(-u)^a(-1)^a=u^a.
$$

This proves both triangularity and the exact diagonal formula

$$
\boxed{\displaystyle
[s_\lambda y^i]\widetilde K(s_\lambda y^i)
=q^iu^{\lambda'_{i+1}}.}
$$

Equivalently, $K$ is triangular in the fixed basis $s_\lambda[X-y]y^i$. The proof is polynomial in $q,u$ and requires no genericity assumption.

## Corner interpretation and limitation

The pair $(\lambda,i)$ corresponds to the addable corner of $\mu=\operatorname{sort}(\lambda\cup(i))$ at zero-based row $a=\lambda'_{i+1}$ and column $i$. Conversely, remove the row of length $i$ beginning at such a corner to recover $\lambda$; for the bottom corner $i=0$, remove no positive row. This is a bijection between the marked Schur basis and partitions of $d$ with a chosen addable corner. Therefore

$$
\det_{V_d}(1-zK_d)
=\prod_{|\lambda|+i=d}(1-zq^iu^{\lambda'_{i+1}})
=\prod_{\mu\vdash d}\ \prod_{(a,i)\in\operatorname{Add}(\mu)}
(1-zq^iu^a).
$$

An exact check of the compact formula through degree five found no violation of the stated triangular order or diagonal. The numbers of nonzero marked Schur matrix entries in degrees one through five were $3,10,27,67,151$.

The result proves a fixed triangular structure and the characteristic polynomial. It gives no estimate on the accumulated off-diagonal contribution in powers or resolvents, and no degree-uniform bound for the conversion to the power-sum diagonal. In particular, it does not establish the desired $\exp(O(d))$ bound for the complete Ward diagonal norm or an $O(d)$ budget for contributing paths. Those analytic estimates remain separate from this triangularity theorem.
