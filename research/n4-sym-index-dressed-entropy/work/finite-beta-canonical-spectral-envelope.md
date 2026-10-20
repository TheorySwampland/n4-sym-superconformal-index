# Signed canonical envelope from the large spectrum

Date: 2026-10-20. The exact spectral reduction at the balanced regulator identifies the quadratic exponential scale of the largest signed canonical coefficient on every exponential fugacity contour. It equals the angular mean of the logarithm of the grand determinant, up to an explicit $O(N)$ error. If that mean has a positive quadratic limit, an actual signed coefficient contributes at a rank bounded above and below by positive multiples of $N$.

This is a rank-band result, not a theorem for the specific coefficient of rank $N$. No positive limiting angular mean or macroscopic eigenvalue density is proved here. A differentiable limiting mean selects a proportional rank, while the [local spectral occupation theorem](finite-beta-local-spectral-occupation.md) supplies a separate sufficient criterion for noncancellation at an exact occupied rank.

The accepted inputs are the actual-regulator eigenvalue count and tail bound in [finite-beta-grand-spectral-reduction.md](finite-beta-grand-spectral-reduction.md). The coefficient estimates below are elementary consequences of the finite polynomial factor and are proved directly. This note has not received an independent review.

## Fixed reference field

Let

$$
A_{N,c}=D_{q_N}T(e^{Nc(z+z^{-1})}),\qquad
q_N=\zeta e^{-\beta/N^2},\qquad
\zeta=e^{2\pi i/5},\qquad
\beta=\frac{\pi}{\sqrt{15}}.
\tag{1}
$$

The parameter $c$ ranges over a fixed compact subset of $\operatorname{Re}c>0$, including the actual physical fields $c_N(y)=\sqrt{y\,g_1(\beta/N^2)}$, $0.6\le y\le6.6$. Define

$$
\Xi_N(s;c)=\det(1+sA_{N,c})
=\sum_{k\ge0}a_{k,N}(c)s^k.
\tag{2}
$$

All coefficients in (2) have the same regulator $q_N$ and the same scalar field $Nc$. In particular, $a_{k,N}$ does not use regulator $q_k$ or field $kc$.

List the nonzero eigenvalues $\lambda_{j,N}$ with algebraic multiplicity. For a fixed $\epsilon>0$, put

$$
D_N=D_N(\epsilon)
=\#\{j:|\lambda_{j,N}|>e^{\epsilon N}\}.
$$

The accepted reduction gives, uniformly in the field set,

$$
D_N\le C_\epsilon N,\qquad
S_N^{\rm low}
=\sum_{|\lambda_{j,N}|\le e^{\epsilon N}}|\lambda_{j,N}|
\le C_\epsilon N^3e^{\epsilon N}.
\tag{3}
$$

Write the exact eigenvalue factorization

$$
\Xi_N(s)=P_N(s)H_N(s),
$$

$$
P_N(s)=\prod_{|\lambda_{j,N}|>e^{\epsilon N}}(1+s\lambda_{j,N}),
\qquad
H_N(s)=\prod_{|\lambda_{j,N}|\le e^{\epsilon N}}(1+s\lambda_{j,N}).
\tag{4}
$$

The polynomial $P_N$ has degree $D_N=O(N)$. The function $H_N$ is nonzero on $|s|<e^{-\epsilon N}$.

## Small spectrum in coefficient norm

For a power series $F(s)=\sum f_ks^k$, define its absolute coefficient norm at radius $r$ by

$$
\|F\|_r=\sum_{k\ge0}|f_k|r^k.
\tag{5}
$$

Fix $\sigma>\epsilon$, let $r=e^{-\sigma N}$, and put

$$
t_N=rS_N^{\rm low}
\le C_\epsilon N^3e^{-(\sigma-\epsilon)N}.
\tag{6}
$$

Direct expansion of the product and its reciprocal gives

$$
\boxed{
\|H_N\|_r\le e^{t_N},\qquad
\|H_N^{-1}\|_r\le e^{2t_N}
}
\tag{7}
$$

for all sufficiently large $N$. Indeed,

$$
\|H_N\|_r
\le\prod_{\rm low}(1+r|\lambda_{j,N}|)
\le e^{rS_N^{\rm low}},
$$

while

$$
\|H_N^{-1}\|_r
\le\prod_{\rm low}(1-r|\lambda_{j,N}|)^{-1}
\le
\exp\left[
\frac{rS_N^{\rm low}}{1-e^{-(\sigma-\epsilon)N}}
\right].
$$

These bounds are stronger than pointwise proximity to one: they control the coefficient convolution and its inverse.

Let $p_{k,N}=[s^k]P_N$ and set

$$
p_N^{\max}(r)=\max_{0\le k\le D_N}|p_{k,N}|r^k,
$$

$$
A_N^{\rm band}(r)=\max_{0\le k\le D_N}|a_{k,N}|r^k,
\qquad
A_N^{\rm all}(r)=\sup_{k\ge0}|a_{k,N}|r^k.
\tag{8}
$$

Using $\Xi_N=P_NH_N$ and $P_N=\Xi_NH_N^{-1}$ coefficientwise yields

$$
\boxed{
e^{-2t_N}p_N^{\max}(r)
\le A_N^{\rm band}(r)
\le A_N^{\rm all}(r)
\le e^{t_N}p_N^{\max}(r).
}
\tag{9}
$$

For the left inequality, extracting $[s^k]P_N$ with $k\le D_N$ only uses coefficients $a_{j,N}$ with $j\le D_N$. Thus the lower bound really occurs in the indicated finite band.

## Angular mean and signed envelope

Define

$$
\mathcal J_N(\sigma;c)
=\frac1{2\pi N^2}
\int_{-\pi}^{\pi}
\log|\Xi_N(e^{-N\sigma+i\theta};c)|\,d\theta.
\tag{10}
$$

The logarithmic singularity at a zero on the integration circle is integrable. The low-spectrum factor has an analytic logarithm inside the circle and value one at zero, so its mean logarithm vanishes. The elementary mean of each polynomial factor therefore gives

$$
e^{N^2\mathcal J_N(\sigma;c)}
=\prod_{j=1}^{D_N}\max(1,r|\lambda_{j,N}|).
\tag{11}
$$

Denote the right side by $\mathfrak M_N(r)$. Two elementary polynomial coefficient inequalities suffice:

$$
\frac{\mathfrak M_N(r)}{D_N+1}
\le p_N^{\max}(r)
\le2^{D_N}\mathfrak M_N(r).
\tag{12}
$$

For the first, the mean logarithm is at most the logarithm of the supremum modulus, and

$$
\sup_{|z|=1}|P_N(rz)|
\le\sum_{k=0}^{D_N}|p_{k,N}|r^k
\le(D_N+1)p_N^{\max}(r).
$$

For the second, each term in the elementary symmetric coefficient is bounded by $\prod_j\max(1,r|\lambda_{j,N}|)$. There are $\binom{D_N}{k}\le2^{D_N}$ such terms at degree $k$. This proves (12) with no restriction on their phases.

Combining (9) and (12) gives the explicit signed envelope bound

$$
\boxed{
\frac{e^{N^2\mathcal J_N(\sigma;c)-2t_N}}{D_N+1}
\le
\max_{0\le k\le D_N}|a_{k,N}(c)|e^{-N\sigma k}
\le
\sup_{k\ge0}|a_{k,N}(c)|e^{-N\sigma k}
\le
2^{D_N}e^{N^2\mathcal J_N(\sigma;c)+t_N}.
}
\tag{13}
$$

In particular,

$$
\boxed{
\frac1{N^2}
\max_{0\le k\le D_N}
\left[\log|a_{k,N}(c)|-N\sigma k\right]
=\mathcal J_N(\sigma;c)+O_\epsilon(N^{-1}),
}
\tag{14}
$$

uniformly when $\sigma$ stays in a compact subset of $(\epsilon,\infty)$. The same equality holds with the supremum over all $k\ge0$. As usual $\log0=-\infty$, and $a_{0,N}=1$ makes the maximum finite and nonnegative.

The lower bound in (13) is a statement about an actual signed canonical coefficient. It does not replace that coefficient by the sum of the absolute values of its spectral terms. A polynomial can have severe cancellation at many individual degrees, but cannot have it at every degree beyond the loss in (12).

The vacuum-normalized determinant $B_N=\Xi_N/(-s;q_N)_\infty$ has the same mean (10). Its vacuum factor and inverse have coefficient norms $1+O(N^2e^{-\sigma N})$ on this radius. Consequently (13)–(14) also hold for its coefficients, with this additional negligible norm error.

## Proportional rank band

A positive mean in (10) forces a macroscopic selected rank, rather than merely providing an upper bound on that rank.

For the scalar field, put $\mu(c)=2\operatorname{Re}c$. The accepted singular-value bound gives

$$
\sum_j|\lambda_{j,N}|
\le\sum_j s_j(A_{N,c})
\le\frac{e^{N\mu(c)}}{1-|q_N|}
\le C N^2e^{N\mu(c)}.
\tag{15}
$$

Thus, for every $k\ge0$,

$$
|a_{k,N}|e^{-N\sigma k}
\le\frac{\bigl(CN^2e^{N(\mu(c)-\sigma)}\bigr)^k}{k!}
\le
\exp\left\{
k\left[N(\mu(c)-\sigma)+2\log N+C'\right]
\right\}.
\tag{16}
$$

Let $k_N\le D_N$ realize the maximum in (13). If $\mathcal J_N(\sigma;c)>0$, then necessarily $\mu(c)>\sigma$, since every eigenvalue has modulus at most $e^{N\mu(c)}$. Equations (13) and (16) imply

$$
\boxed{
\frac{k_N}{N}\ge
\frac{\displaystyle
\mathcal J_N(\sigma;c)
-\frac{\log(D_N+1)+2t_N}{N^2}}
{\displaystyle
\mu(c)-\sigma+\frac{2\log N+C'}N}.
}
\tag{17}
$$

Together with $k_N\le C_\epsilon N$, this has a direct consequence. Whenever $\liminf\mathcal J_N(\sigma;c)>0$, the signed contribution in (13) occurs in a fixed proportional band

$$
0<c_1\le\frac{k_N}{N}\le c_2<\infty.
\tag{18}
$$

For a convergent positive mean $\mathcal J_N\to\mathcal J>0$ and a convergent field, (17) gives $\liminf k_N/N\ge\mathcal J/(\mu-\sigma)$. The statement remains conditional on positivity of the actual mean; the known single leading eigenvalue contributes only $O(N^{-1})$ to $\mathcal J_N$ and does not establish that premise.

## Rank selection from a limiting mean

The spectral expression for the mean is

$$
\mathcal J_N(\sigma;c)
=\frac1N\sum_j
\left(\frac1N\log|\lambda_{j,N}|-\sigma\right)_+.
\tag{19}
$$

It is convex and decreasing in $\sigma$. Fix an interval $I\Subset(\epsilon,\infty)$, and define the finite signed coefficient envelope

$$
\mathcal A_N(\sigma)
=\max_{0\le k\le D_N}
\left[\frac1{N^2}\log|a_{k,N}|-\sigma\frac{k}{N}\right].
\tag{20}
$$

This is also convex, and (13) gives $\mathcal A_N-\mathcal J_N=O(N^{-1})$ uniformly on $I$. Suppose that $\mathcal J_N$ converges locally uniformly on $I$ to a function $\mathcal J$, and that $\mathcal J$ is differentiable at an interior point $\sigma$. Every maximizing rank in (20) then satisfies

$$
\boxed{
\frac{k_N}{N}\longrightarrow-\mathcal J'(\sigma).
}
\tag{21}
$$

Here is a direct proof. For any small fixed $h>0$, the maximizing affine function at $\sigma$ gives

$$
\frac{\mathcal A_N(\sigma)-\mathcal A_N(\sigma+h)}h
\le\frac{k_N}{N}
\le
\frac{\mathcal A_N(\sigma-h)-\mathcal A_N(\sigma)}h.
$$

Pass to the limit and then let $h$ decrease to zero. The resulting rank has the signed coefficient action

$$
\frac1{N^2}\log|a_{k_N,N}|
\longrightarrow
\mathcal J(\sigma)-\sigma\mathcal J'(\sigma).
\tag{22}
$$

For example, $\mathcal J'(\sigma)=-1$ would select $k_N/N\to1$. It would still not force $k_N=N$ at each $N$, or exclude an exceptional cancellation at that exact degree. This is where a local occupied-edge theorem, such as the geometric-ratio result in [finite-beta-local-spectral-occupation.md](finite-beta-local-spectral-occupation.md), supplies information that the convex envelope does not contain.

## Physical normalization and full field

For the scalar conditional integral at the fixed reference field,

$$
a_{k,N}
=q_N^{k(k-1)/2}\mathcal H_k^0(N^2c^2;q_N),
\qquad
F_{k,N}=(q_N;q_N)_k\mathcal H_k^0(N^2c^2;q_N).
\tag{23}
$$

Uniformly for $k\le C_\epsilon N$,

$$
\left|
\log\left|(q_N;q_N)_kq_N^{-k(k-1)/2}\right|
\right|
=O_\epsilon(N\log N).
\tag{24}
$$

To see this, nonresonant factors $1-q_N^j$ are bounded above and away from zero. For $5\mid j$ and $j\le C_\epsilon N$, one has $1-q_N^j=1-e^{-\beta j/N^2}\asymp j/N^2$. There are $O(N)$ such factors, so their logarithmic product costs $O(N\log N)$. The modulus of the displayed power of $q_N$ has logarithm $O(1)$ in this rank range.

Consequently the normalized physical scalar coefficient $F_{k,N}$ has the same quadratic signed envelope as (14), with error $O_\epsilon(\log N/N)$. The rank field and regulator remain those in (23), not the diagonal family $F_k(k^2c^2;q_k)$.

Finally, the proof only needs an $O(N)$ count above $e^{\epsilon N}$, a low-spectrum sum $O(N^3e^{\epsilon N})$, and a norm bound $\|A_N\|\le e^{CN}$ for the proportional-rank conclusion. All are available for the complete physical analytic field on the bounded weighted profile sets in the accepted spectral-reduction note. The signed envelope and proportional-band conclusions therefore extend to that deterministic full-source setting. They do not pass a modulus through the subsequent Gaussian expectation.

The remaining spectral question is concrete: prove a positive limiting mean and locate its slope, or establish the occupied product and local complex ratios at rank $N$ directly. The present theorem proves that a positive macroscopic grand mean cannot be lost through cancellation at every proportional canonical rank. It leaves cancellation at a prescribed rank and in the final physical field average unresolved.
