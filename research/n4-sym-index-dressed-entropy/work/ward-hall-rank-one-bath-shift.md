# Rank-one Hall bath shift

The rank-one term of the finite Macdonald source admits a uniform all-source-degree estimate with a universal exponential base and one thermal pole per cell. The proof keeps the factor $1-u^m$ in each cycle until it has acted on the complete bath. An exact two-term shift converts each cycle into either a shifted bath or a cancelled thermal denominator. This is a new derivation awaiting independent review; the estimate is proved only at finite rank one.

## Statement

Use $W_N$ and $K_{N,r}$ from [the thermal-source note](ward-hall-thermal-source.md). For $\eta\vdash r$, define the complete rank-one Schur insertion

\begin{equation}
\mathcal C_\eta(h,u)
=W_1(h,u)\left\langle K_{1,r}(A,B),s_\eta[AB]\right\rangle_{A,B},
\qquad
W_1(h,u)=\frac{1}{(u;h)_\infty}.
\tag{1}
\end{equation}

The pairing in (1) is the ordinary Hall pairing in the two source alphabets. For a formal series $F(h,u)$ and $0\leq H,U<1$, write

\begin{equation}
\|F\|_{H,U}
=\sum_{a,b\geq0}\left|[h^a u^b]F\right|H^aU^b,
\qquad
\delta=1-H,
\qquad
\mathcal Z(H)=\frac{1}{(H;H)_\infty}.
\tag{2}
\end{equation}

For every $r\geq1$ and every $\eta\vdash r$,

\begin{equation}
\boxed{
\|\mathcal C_\eta\|_{H,U}
\leq
\frac{f^\eta}{1-U}\,
\mathcal Z(H)\,
\delta^{-1}\left(1+\frac{2}{\delta}\right)^{r-1}
\leq
\frac{3^{r-1}f^\eta}{1-U}\,
\delta^{-r}\mathcal Z(H).
}
\tag{3}
\end{equation}

The base $3$ is independent of both strict radii. The norm includes the thermal coefficients, so (3) is stronger than a bound obtained by evaluating the signed source at positive real $h$. The unrestricted partition factor $\mathcal Z(H)$ is part of the result; the proof spends its initial thermal factors to recover the missing pole cancellations.

## Exact Schur contraction

At rank one, the normalized finite Macdonald pairing of $z^r$ with itself is one, independently of its parameters. The source kernel therefore has

\begin{equation}
K_{1,r}(A,B)
=\sum_{\alpha,\beta\vdash r}
s_\alpha[A]s_\beta[B]
s_\alpha\!\left[\frac{\epsilon}{1-h}\right]
s_\beta\!\left[\frac{\epsilon(u-1)}{1-h}\right],
\qquad p_m[\epsilon]=(-1)^{m-1}.
\tag{4}
\end{equation}

The internal Cauchy identity, or equivalently the Kronecker expansion of $s_\eta[XY]$, contracts (4) exactly:

\begin{equation}
\boxed{
\mathcal C_\eta(h,u)
=\frac{1}{(u;h)_\infty}
s_\eta\!\left[\frac{u-1}{(1-h)^2}\right]
=\frac{(-1)^r}{(u;h)_\infty}
s_{\eta'}\!\left[\frac{1-u}{(1-h)^2}\right].
}
\tag{5}
\end{equation}

All alphabet operations in (4) and (5) are plethystic. In particular, the $m$th power sum of the alphabet on the right is $(1-u^m)/(1-h^m)^2$, and $p_m[\epsilon^2]=1$. No estimate of the two source alphabets separately is used.

## Cycle shift

For integers $k\geq0$ and $m\geq1$, put

\begin{equation}
F_k(h,u)=\frac{1}{(u h^k;h)_\infty},
\qquad
A_m(h,u)=\frac{1-u^m}{(1-h^m)^2},
\qquad
[k]_x=1+x+\cdots+x^{k-1},
\qquad [0]_x=0.
\tag{6}
\end{equation}

The exact identity is

\begin{equation}
\boxed{
A_m F_k
=\frac{[m]_{u h^k}}{(1-h^m)^2}F_{k+1}
-\frac{u^m[k]_{h^m}}{1-h^m}F_k.
}
\tag{7}
\end{equation}

Indeed, $F_{k+1}=(1-u h^k)F_k$, and

\begin{equation}
1-u^m
=[m]_{u h^k}(1-u h^k)-u^m(1-h^{km}).
\tag{8}
\end{equation}

The second term in (8) contains $1-h^{km}=(1-h^m)[k]_{h^m}$, cancelling one source denominator before its coefficient norm is taken. Equation (7) is valid also at $k=0$; its second term then vanishes.

Let $\nu=(m_1,\ldots,m_\ell)$ be any ordered list of positive integers. Apply (7) successively to $F_0\prod_{i=1}^{\ell}A_{m_i}$. A term is indexed by a path whose bath index starts at zero and at each step either advances by one or stays fixed. The first step must advance. If the terminal index is $k$, then there are $k$ advance steps and $\ell-k$ stay steps. Every term has a fixed sign, a numerator with nonnegative coefficients, and only positive reciprocal bath and thermal factors.

At the radii in (2), each advance numerator has norm at most $m_i$, and a stay numerator at bath index $j$ has norm at most $j\leq k$. Thus the numerator of one path is at most

\begin{equation}
\left(\prod_{i=1}^{\ell}m_i\right)k^{\ell-k}.
\tag{9}
\end{equation}

There are $\ell+k$ remaining factors of the form $(1-h^{m_i})^{-1}$, counted with multiplicity. Their product is bounded by $\delta^{-\ell-k}$ in coefficient norm. This count is the first gain from retaining the signed cycle numerator: each stay has already cancelled one thermal factor.

## Bath pressure

For every $k\geq1$, the shifted bath has the positive-coefficient estimate

\begin{equation}
\boxed{
F_k(H,U)
\leq\frac{\mathcal Z(H)}{1-U}(H;H)_k
\leq\frac{\mathcal Z(H)}{1-U}\,\delta^k k!.
}
\tag{10}
\end{equation}

To prove the first inequality, divide by $\mathcal Z(H)$:

\begin{equation}
\frac{F_k(H,U)}{\mathcal Z(H)}
=\left(\prod_{j=1}^{k-1}(1-H^j)\right)
\prod_{j\geq k}\frac{1-H^j}{1-UH^j}.
\tag{11}
\end{equation}

Every ratio in the final product is at most one. Its $j=k$ factor is at most $(1-H^k)/(1-U)$. This proves the first inequality in (10); the second follows from $1-H^j\leq j\delta$.

The $k$ powers of $\delta$ in (10) cancel the additional thermal factors of the $k$ advance steps. A path ending at $k$ is consequently bounded by

\begin{equation}
\frac{\mathcal Z(H)}{1-U}\,
\delta^{-\ell}\left(\prod_{i=1}^{\ell}m_i\right)
k!k^{\ell-k}.
\tag{12}
\end{equation}

There are $\binom{\ell-1}{k-1}$ paths with that terminal index. Since $k!k^{\ell-k}\leq\ell!$, summation gives the cycle estimate

\begin{equation}
\boxed{
\left\|F_0\prod_{i=1}^{\ell}A_{m_i}\right\|_{H,U}
\leq
\frac{\mathcal Z(H)}{1-U}\,
\delta^{-\ell}\,
2^{\ell-1}\ell!\prod_{i=1}^{\ell}m_i.
}
\tag{13}
\end{equation}

All coefficient norms in this argument are taken after the exact finite expansion (7). The only infinite factor in a path is $F_k$, whose nonnegative coefficients make its norm exactly $F_k(H,U)$. Consequently (10) is a legitimate comparison of already nonnegative coefficient majorants; it does not discard cancellations between different thermal degrees in the original source.

## Character sum

Use the power-sum expansion of the Schur function in (5):

\begin{equation}
s_{\eta'}\!\left[\frac{1-u}{(1-h)^2}\right]
=\sum_{\nu\vdash r}\frac{\chi^{\eta'}(\nu)}{z_\nu}
\prod_{m\in\nu}A_m,
\qquad
z_\nu=\left(\prod_{m\in\nu}m\right)\prod_{j\geq1}n_j(\nu)!.
\tag{14}
\end{equation}

Here $n_j(\nu)$ is the multiplicity of part $j$. The character bound $|\chi^{\eta'}(\nu)|\leq f^{\eta'}=f^\eta$ and (13) cancel the complete factor $\prod_{m\in\nu}m$ against $z_\nu$. For fixed length $\ell$, the remaining multiplicity sum is the number of compositions of $r$ into $\ell$ positive parts:

\begin{equation}
\sum_{\substack{\nu\vdash r\\\ell(\nu)=\ell}}
\frac{\ell!}{\prod_{j\geq1}n_j(\nu)!}
=\binom{r-1}{\ell-1}.
\tag{15}
\end{equation}

Therefore

\begin{equation}
\begin{aligned}
\|\mathcal C_\eta\|_{H,U}
&\leq\frac{f^\eta\mathcal Z(H)}{1-U}
\sum_{\ell=1}^{r}\binom{r-1}{\ell-1}2^{\ell-1}\delta^{-\ell}\\
&=\frac{f^\eta\mathcal Z(H)}{1-U}\,
\delta^{-1}\left(1+\frac{2}{\delta}\right)^{r-1}.
\end{aligned}
\tag{16}
\end{equation}

Since $\delta\leq1$, (16) proves (3). At source degree zero the separate bound is $\|W_1\|_{H,U}\leq\mathcal Z(H)/(1-U)$.

## Complete prefactor and scope

The rank-one summand of the quotient source in the thermal-source note is $(\xi;u)_\infty\xi W_1 K_1$. Thus (3) also gives, for $0\leq\rho<1$,

\begin{equation}
\left\|(\xi;u)_\infty\xi\mathcal C_\eta\right\|_{\rho,H,U}
\leq
\rho(-\rho;U)_\infty
\frac{3^{r-1}f^\eta}{1-U}\,
\delta^{-r}\mathcal Z(H).
\tag{17}
\end{equation}

The entire Ward prefactor is retained in (17), with no source-degree-dependent cost. The bound concerns the single $N=1$ term in the exact rank sum, not its first coefficient after multiplication by that prefactor.

The mechanism distinguishes two uses of the bath. A stay step cancels $1-h^m$ algebraically. An advance step removes one initial bath factor, and comparison with $\mathcal Z(H)$ supplies the corresponding thermal gain. The factorial from this comparison is cancelled by the cycle centralizer after the character sum. This establishes an all-degree result where separate source norms give two thermal poles per cell and factorial losses.

## Zero-parameter endpoint

There is also a uniform all-rank endpoint at $u=0$. For every $N\geq1$ and $\eta\vdash r$,

\begin{equation}
\boxed{
\left\|
\left\langle K_{N,r}(A,B;h,0),s_\eta[AB]\right\rangle
\right\|_H
\leq f^\eta p(r)\delta^{-r}\mathcal Z(H)
\leq f^\eta 2^{r-1}\delta^{-r}\mathcal Z(H),\qquad r\geq1.
}
\tag{18}
\end{equation}

Here $W_N(h,0)=1$. To prove (18), use the exact spectral source from the thermal-source note:

\begin{equation}
K_{N,r}(A,B;h,0)
=(-1)^r\sum_{\substack{\lambda\vdash r\\\ell(\lambda)\leq N}}
D_{N,\lambda}(h,0)Q_\lambda[B;h,0]P_\lambda[\epsilon A;h,0].
\tag{19}
\end{equation}

At $u=0$, $P_\lambda=J_\lambda=\mathcal H_\lambda$ in the thermal-source normalization, so $P_\lambda$ has nonnegative Schur coefficients in $h$ by the same [Macdonald positivity theorem](https://arxiv.org/abs/math/0010246) used there. Also $Q_\lambda=P_\lambda/c'_\lambda$, where $1/c'_\lambda$ is a product of reciprocal factors $1/(1-h^j)$ and has nonnegative coefficients. The finite norm ratio specializes to

\begin{equation}
D_{N,\lambda}(h,0)
=
\begin{cases}
1,&\ell(\lambda)<N,\\
(h;h)_{\lambda_N}^{-1},&\ell(\lambda)=N.
\end{cases}
\tag{20}
\end{equation}

In either case $D_{N,\lambda}\preceq\mathcal Z(h)$ coefficientwise in $h$. After removing the common sign $(-1)^r$, every source Schur coefficient in (19) is nonnegative. Kronecker coefficients are nonnegative as well. Thus one may bound $D_{N,\lambda}$ by $\mathcal Z(h)$, then complete the sum to all $\lambda\vdash r$. Native Macdonald Cauchy contracts the latter sum to the homogeneous part of $\Omega[\epsilon AB/(1-h)]$. Its pairing with $s_\eta[AB]$ is

\begin{equation}
\sum_{\nu\vdash r}\chi^{\eta'}(\nu)
\prod_{m\in\nu}\frac{1}{1-h^m}.
\tag{20a}
\end{equation}

There is no factor $1/z_\nu$ in (20a): the two source Hall pairings supply $z_\nu^2$, cancelling the two factors $1/z_\nu$ from the Cauchy and character expansions. Consequently

\begin{equation}
\left\|
\left\langle K_{N,r},s_\eta[AB]\right\rangle
\right\|_H
\leq f^\eta\mathcal Z(H)
\sum_{\nu\vdash r}\prod_{m\in\nu}\frac{1}{1-H^m}
\leq f^\eta p(r)\delta^{-r}\mathcal Z(H).
\tag{21}
\end{equation}

The last inequality uses $|\chi^{\eta'}(\nu)|\leq f^\eta$ and $\ell(\nu)\leq r$. Since $p(r)\leq2^{r-1}$ for $r\geq1$, this endpoint requires no source-degree factorial estimate and has universal base two. This corrects the earlier endpoint normalization, which incorrectly identified (20a) with a Schur specialization. The rank-one derivation (4)--(16), based on a separated coherent source and the Kronecker identity, is unchanged.

## Remaining finite-rank step

For $N>1$ and general $u$, the corresponding exact contracted insertion is

\begin{equation}
W_N\left\langle K_{N,r},s_\eta[AB]\right\rangle
=W_N\left\langle
s_\eta\!\left[\frac{(u-1)ZZ^{-1}}{(1-h)^2}\right]
\right\rangle_{N;h,u},
\tag{22}
\end{equation}

where the brackets on the right mean the normalized finite Macdonald constant-term expectation. The scalar bath shift (7) has not been extended to that nontrivial Laurent insertion. The two proven regimes are arbitrary source degree at $N=1$, with every strict $u$ radius, and arbitrary finite rank at $u=0$. Neither result proves an all-rank theorem at nonzero $u$ or an all-tail character theorem. Both estimates use the unrestricted partition pressure, so they do not preserve the smaller pressure of the earlier growing-tail bound.
