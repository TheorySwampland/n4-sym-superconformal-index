# Complete physical spectator period by signed Fourier contraction

Date: 2026-10-25. The remaining spectator integrations can be completed exactly at ranks three and four as signed spectral contractions of the actual physical pair weight. A certified Fourier construction evaluates both periods at $\theta=1.3$ and $\theta=2$, retaining the complex nome, every gamma mode, and the complete finite-color prescription. At $\theta=1.3$, the full rank-four index is enclosed to absolute error below $8\times10^{-36}$ in each component.

These are complete physical periods, beyond the clock spectator locus. They are not growing-rank asymptotics. The rank-four contraction also identifies a genuine obstruction to a proposed scalar spectral closure: it requires additive relations among Fourier indices that are absent from all spectral moments of the rank-three convolution operator. The entry was reread in full. The new analytic contraction and certificate await separate review.

## Physical Fourier source

Keep

$$
p=\exp\!\left(-\frac\theta{17}-\frac{5\pi i}{102}\right),
\qquad q=p^{50},\qquad \xi=ie^{-\theta},\qquad \xi^3=pq,
\tag{1}
$$

and the complete gamma pair weight $W$ from batch 39. It is even and period one. Write

$$
W(z)=\sum_{k\in\mathbb Z}b_ke^{2\pi ikz},\qquad b_{-k}=b_k.
\tag{2}
$$

The coefficients retain their complex phases. The physical Cartan factor is

$$
\mathcal C=(p;p)_\infty(q;q)_\infty\Gamma_e(\xi;p,q)^3
=\exp\sum_{m\ge1}\frac{f_m}{m},
\qquad
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)}.
\tag{3}
$$

If $J_N$ denotes the unprefactored anchored integral, then

$$
\mathcal I_N=\frac{\mathcal C^{N-1}}{N!}J_N,
\qquad
J_N=\int_{\mathbb T^{N-1}}\prod_{i<j}W(u_i-u_j)\,d^{N-1}u,
\quad u_N=0.
\tag{4}
$$

Equation (2) is compatible with the physical charged trace rather than an alternative color truncation: $b_k=M_1(-k;0)$ in [the all-rank charged insertion](one-nome-all-rank-fiber-trace-39.md). Therefore each $b_k$ can equally be represented by its three charged Bethe roots and all fifty physical nome colors. The Fourier calculation below evaluates that complete quantity from the gamma source, with an explicit bound on its infinite tail.

## Complete rank-three period

Expanding all three pair factors and integrating both spectator coordinates gives

$$
\boxed{
J_3=\int_{\mathbb T^2}W(z_1)W(z_2)W(z_1-z_2)\,dz_1dz_2
=\sum_{k\in\mathbb Z}b_k^3.
}
\tag{5}
$$

Indeed, the two integrations force the three edge Fourier indices to agree up to the orientations of their edges, and $b_{-k}=b_k$. Absolute convergence of the physical Fourier series justifies these interchanges.

Let $T_W$ be convolution by $W(x-y)$ on $L^2(\mathbb T)$. Its Fourier eigenvalues are $b_k$, so (5) is the signed trace $\operatorname{Tr}T_W^3$. It is not $\sum|b_k|^3$.

In particular, the actual degree-two family period and the four midpoint periods in equation (14) of [batch 38](one-nome-rank-three-physical-period-38.md), including their completed regular intersections, obey

$$
\boxed{
\int_{C_1}[\mathcal B_F(z)+\mathcal B_M(z)]\,dz
=\sum_{k\in\mathbb Z}b_k^3.
}
\tag{6}
$$

Thus (5) completes the remaining physical spectator integration of that contour construction. It does not assert that either summand on the left separately equals a scalar spectral moment.

## Complete rank-four period

The six edge indices of the rank-four integral can be solved in terms of three integer cycle variables. The resulting exact contraction is

$$
\boxed{
J_4=\sum_{a,b,c\in\mathbb Z}
b_ab_bb_c\,b_{a-b}b_{a-c}b_{b-c}.
}
\tag{7}
$$

This is proved in [the signed rank-four contraction](one-nome-rank-four-signed-contraction-40.md). On $\ell^2(\mathbb Z)$, let $C_b$ be convolution by the sequence $b$, let $M_b$ multiply by that sequence, and set $A_b=C_bM_b$. Then

$$
(A_b)_{ab}=b_{a-b}b_b,
\qquad
\boxed{J_4=\operatorname{Tr}(A_b^3).}
\tag{8}
$$

The exponential Fourier tail makes this trace absolutely convergent. The finite matrix multiplication in (8) contracts the signed physical weights before any modulus is used.

The extra multiplication operator matters. The companion note gives two strictly positive even weights with the same convolution spectrum,

$$
W_A(z)=c+2t\bigl(\cos2\pi z+\cos4\pi z\bigr),\qquad
W_B(z)=c+2t\bigl(\cos2\pi z+\cos6\pi z\bigr),
\quad c>4t>0,
$$

for which

$$
\boxed{J_4[W_A]-J_4[W_B]=36ct^5.}
\tag{9}
$$

Every moment $\sum_kb_k^m$ and every Schatten norm of $T_W$ agrees for these two weights. Their difference in (9) comes from additive-triple relations among the occupied mode indices. Thus the whole collection of scalar spectral moments is not an invariant source class closed under the next spectator integration. The charged convolution of batch 39 correctly retains the missing arithmetic information.

## Physical strip bound

For $0<s<\theta$, the complete pair weight is holomorphic on $|2\pi\operatorname{Im}z|\le s$. A bound $B_s$ there gives

$$
|b_k|\le B_se^{-s|k|}.
\tag{10}
$$

The following computable bound is much smaller than replacing every vector factor by its modulus separately. Put $P=|p|$, $Q=|q|$, $r=|\xi|$, and $\Phi=(p;p)_\infty$. The exact pure-vector factor has the triple-product expansion

$$
(x;p)_\infty(x^{-1};p)_\infty
=\frac{1-x^{-1}}{\Phi}
\sum_{j\in\mathbb Z}(-1)^jp^{j(j-1)/2}x^j.
\tag{11}
$$

Consequently, on $|x|=e^s$,

$$
V_s=\frac{1+e^{-s}}{|\Phi|}
\sum_{j\in\mathbb Z}P^{j(j-1)/2}e^{sj}
\tag{12}
$$

bounds this factor. Inversion symmetry gives the same bound on the other boundary of the annulus. The actual chiral logarithm converges throughout this larger strip, and is bounded by

$$
C_s=3\sum_{m\ge1}
\frac{|\xi^m-\xi^{2m}|(e^{sm}+e^{-sm})}
{m|1-p^m||1-q^m|}.
\tag{13}
$$

The remaining $q$-vector product is bounded by $\exp[2e^sQ/(1-Q)]$. Thus an explicit choice is

$$
\boxed{B_s=V_s\exp\!\left[\frac{2e^sQ}{1-Q}+C_s\right].}
\tag{14}
$$

The actual complex factors $|1-p^m|$ and $|\Phi|$ remain in this bound. The certificate uses $s=4\theta/5$, and obtains

$$
\log B_s=34.158320297923642\ldots\quad(\theta=1.3),
\qquad
\log B_s=31.977461970183674\ldots\quad(\theta=2).
\tag{15}
$$

These are upper bounds for the pair weight, not estimates of index pressure.

## Fourier and contraction error

The physical unit-circle logarithm is

$$
W(z)=(1-e^{2\pi iz})(1-e^{-2\pi iz})
\exp\sum_{m\ge1}\frac{f_m}{m}
\bigl(e^{2\pi imz}+e^{-2\pi imz}\bigr).
\tag{16}
$$

At a mode cutoff $M$, put $m_0=M+1$. The omitted Cartan logarithm is bounded by

$$
T_M=\frac1{m_0(1-P^{m_0})(1-Q^{m_0})}
\left[
\frac{P^{m_0}}{1-P}+\frac{Q^{m_0}}{1-Q}
+\frac{2(PQ)^{m_0}}{1-PQ}
+\frac{3r^{m_0}}{1-r}+\frac{3r^{2m_0}}{1-r^2}
\right].
\tag{17}
$$

The omitted logarithm in (16) is bounded by $2T_M$. This follows directly from the complete numerator
$3\xi^m-3\xi^{2m}-p^m-q^m+2(pq)^m$ of $f_m$. The certificate propagates these errors through the complex exponential, including the Cartan factor (3).

Evaluate (16) on $Q_0$ equispaced points, and use its discrete Fourier transform. For $0\le k<Q_0/2$, Fourier aliasing gives the additional error

$$
\boxed{
|\widehat b_k^{(Q_0)}-b_k|
\le\frac{2B_se^{-s(Q_0-k)}}{1-e^{-sQ_0}}.
}
\tag{18}
$$

The code takes $Q_0=512$ and retains $b_k$ through $|k|\le192$. All Fourier coefficient balls include both (17) and (18).

For rank three, truncating (5) at $|k|\le K$ has error at most

$$
\boxed{\mathcal E_{3,K}
=\frac{2B_s^3e^{-3s(K+1)}}{1-e^{-3s}}.}
\tag{19}
$$

For rank four, use the principal matrix block $(A_b)_{ab}$ with $|a|,|b|\le K$, retaining the actual coefficients $b_{a-b}$ through $|a-b|\le2K$. Its cubed trace is exactly the part of (7) with $|a|,|b|,|c|\le K$.

If $R=\max(|a|,|b|,|c|)$, then

$$
|a|+|b|+|c|+|a-b|+|a-c|+|b-c|\ge3R.
\tag{20}
$$

To prove (20), sort the four real numbers $0,a,b,c$ as $r_1\le r_2\le r_3\le r_4$. Their six pair distances sum to $3(r_4-r_1)+(r_3-r_2)$, and the span is at least $R$. There are exactly $24R^2+2$ integer triples in the shell of radius $R$. Therefore the discarded rank-four tail is bounded by

$$
\boxed{
\mathcal E_{4,K}
=B_s^6\sum_{R=K+1}^\infty(24R^2+2)e^{-3sR}.
}
\tag{21}
$$

This scalar series is summed exactly by the geometric-series formulas for $1,R,R^2$. At $K=96$, the bounds for $\theta=1.3$ are

$$
\mathcal E_{3,96}<2.456\times10^{-87},\qquad
\mathcal E_{4,96}<8.862\times10^{-38}.
\tag{22}
$$

The signed finite contractions are evaluated first. Only their omitted tails are bounded by (19)--(21).

## Certified physical period

The [Arb implementation](one-nome-spectral-period-40.py) and its [saved output](one-nome-spectral-period-40.json) use 256-bit arithmetic. They retain 2,719 physical logarithmic modes at $\theta=1.3$ and 1,767 at $\theta=2$, include their analytic tails, and compute the rank-four contraction by a $193\times193$ complex matrix. Direct nome exponentials avoid interval wrapping in long recursive complex powers. The same calculation includes rank two as a normalization check.

The resulting full physical indices are:

| $\theta$ | Rank | $\mathcal I_N$, rounded |
| --- | --- | --- |
| $1.3$ | $3$ | $0.00226639788183615942-0.00407316611948766318\,i$ |
| $1.3$ | $4$ | $0.00441382249017073236-0.00546770994284507246\,i$ |
| $2$ | $3$ | $0.08680519777764947471-0.11888735263039392082\,i$ |
| $2$ | $4$ | $0.09381817153843743834-0.12077278815072842341\,i$ |

At $\theta=1.3$, the saved real and imaginary radii are below $6\times10^{-67}$ at rank three and below $8\times10^{-36}$ at rank four. At $\theta=2$, they are below $8\times10^{-72}$ and $6\times10^{-70}$, respectively. Every ball excludes zero. These are enclosures of the completed physical integrals, not of selected Bethe summands.

Run the certificate with

```sh
uv run --with python-flint==0.9.0 python research/n4-sym-index-dressed-entropy/work/one-nome-spectral-period-40.py
```

## Higher-rank consequence and limit

The rank-three continuous-family period can now be completed together with its required midpoint contribution and evaluated with the physical gamma source. Rank four admits a further exact signed contraction, giving a second completed spectator integration beyond the clock benchmark. Both preserve the cancellation before numerical or analytic norm bounds are taken.

The source data needed by rank four are richer than the scalar spectrum of $T_W$, as (9) proves. A growing-rank construction must retain additive Fourier correlations or the equivalent charged insertion tensors. The noncommuting pair $(C_b,M_b)$ is a concrete next state, but no norm stable under arbitrarily many spectator additions is established here. In particular, the finite-rank enclosures cannot determine the $N^2$ pressure or the original coefficient-window entropy statement.
