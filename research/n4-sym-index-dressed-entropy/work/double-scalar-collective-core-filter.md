# Collective filter on a signed compact core

Date: 2026-10-20. The analytic one-body numerator theorem implies a norm estimate for holomorphic functions of finitely many normalized collective moments. Applied to the central binomial filter, it removes that filter from every admissible compact signed core with a sufficiently sparse external block, with error exponentially small in the filter degree. The estimate does not use the total variation of the core measure. It retains the external coordinates, the original quadratic source, and the affine trace. It does not construct the missing global two-scalar contour deformation.

The required core theorem is [squashed-geronimus.md, Additional analytic numerator](squashed-geronimus.md#additional-analytic-numerator), including its original quadratic-source integration, or its extension to either fixed-gap mass normal in [double-scalar-fixed-gap-core.md](double-scalar-fixed-gap-core.md). The filter and its constants are those of [double-scalar-analytic-localization.md](double-scalar-analytic-localization.md). The deduction below awaits independent review.

## Collective insertion theorem

Let $\mathcal L$ be a normalized signed core functional in $n$ variables. Keep all of its prescribed light weights, quadratic source, analytic heavy multiplier, induced measure, affine trace, and pure reference in its definition. Suppose its established numerator theorem has the following consequence: for every function $V$ holomorphic on the required enlarged saddle domain and contour rectangles, with $|V|\le e^B$ there and on the actual interval,

$$
\left|\mathcal L\!\left[\prod_{i=1}^{n}V(x_i)\right]\right|
\le M_{\rm core}e^{nB},\qquad B\ge0.
\tag{1}
$$

The number $M_{\rm core}>0$ is an explicit upper allowance, not the possibly vanishing signed value $\mathcal L[1]$. For example, it is the exponential of the right side of fixed-gap-core (4), with the already present numerator included. Constants in (1) are independent of the additional $V$.

Fix a positive integer $s$ and holomorphic functions $\phi_1,\ldots,\phi_s$ on this same domain. Let $q_j$ bound $|\phi_j|$ on every domain required in (1). For a fixed integer $N\ge n$ and fixed complex constants $b_j$, put

$$
A_j=b_j+\frac1N\sum_{i=1}^{n}\phi_j(x_i),
\qquad d_j=|b_j|+\frac nNq_j.
\tag{2}
$$

Then, for every multi-index $\mathbf k\in\mathbb Z_{\ge0}^s$,

$$
\boxed{
\left|\mathcal L\!\left[\prod_{j=1}^{s}A_j^{k_j}\right]\right|
\le 3^s M_{\rm core}
\prod_{j=1}^{s}\sqrt{k_j+1}\,d_j^{k_j}.
}
\tag{3}
$$

When $d_j=0$, its collective coordinate is identically zero and its positive moments vanish. If $F$ is holomorphic on a neighborhood of the closed polydisk $|a_j|\le r_j$, where $r_j>d_j$, (3) gives

$$
\boxed{
|\mathcal L[F(A_1,\ldots,A_s)]|
\le 3^sM_{\rm core}\|F\|_{\mathbf r}
\prod_{j=1}^{s}\left(1-\frac{d_j}{r_j}\right)^{-2}.
}
\tag{4}
$$

In particular, the norm constant is independent of $N$, the degree of a polynomial insertion, and the external coordinates whenever $s$ is fixed and $d_j/r_j\le1/2$.

To prove (3), form the entire moment generating function

$$
H(\lambda)=\mathcal L\!\left[e^{\sum_j\lambda_j A_j}\right].
$$

Its variable part is the product of the admissible one-body numerator

$$
V_\lambda(x)=\exp\left(\frac1N\sum_j\lambda_j\phi_j(x)\right).
$$

Equation (1), including the scalar $e^{\sum_j\lambda_jb_j}$, therefore gives

$$
|H(\lambda)|\le M_{\rm core}
\exp\left(\sum_jd_j|\lambda_j|\right).
\tag{5}
$$

For $k_j\ge1$, take a Cauchy circle of radius $k_j/d_j$ in $\lambda_j$. The resulting factor is

$$
k_j!\,e^{k_j}\left(\frac{d_j}{k_j}\right)^{k_j}
\le3\sqrt{k_j+1}\,d_j^{k_j},
$$

by the usual elementary Stirling upper bound. Coordinates with $k_j=0$ are set to zero before differentiating. This proves (3). Cauchy estimates for the Taylor coefficients of $F$, followed by

$$
\sum_{k\ge0}\sqrt{k+1}\,t^k
\le\sum_{k\ge0}(k+1)t^k=(1-t)^{-2},
\qquad 0\le t<1,
$$

prove (4). On the actual compact contour, $|A_j|\le d_j<r_j$, so the Taylor expansion may be integrated term by term. At each fixed set of admissible mass parameters the compact density is integrable; the uniform estimate comes from (1), rather than from its absolute integral.

The statement is not a sup-norm theorem for arbitrary symmetric functions of all $n$ variables. The fixed number of collective coordinates, their normalization by $N$, and the additive one-body form in (2) are essential.

## Physical collective coordinate

Keep $n$ retained physical slots and $h=N-n$ exceptional physical slots. Remove only their common nonzero center $z_*$, and write

$$
\frac{z_i}{z_*}=e^{\xi(x_i)}\quad(1\le i\le n),
\qquad \frac{z_{n+a}}{z_*}=X_a\quad(1\le a\le h).
\tag{6}
$$

For the physical scaled core, $\xi(x)=2\pi s x$, where $s=\sqrt{\sigma\tau}$ in the transported convention. Define

$$
\begin{aligned}
\phi_\pm(x)&=e^{\pm\xi(x)}-1,\\
b_\pm&=\frac1N\sum_{a=1}^{h}(X_a^{\pm1}-1),\\
A_\pm&=b_\pm+\frac1N\sum_{i=1}^{n}\phi_\pm(x_i).
\end{aligned}
\tag{7}
$$

The complete, original statistic is exactly

$$
\boxed{
Q_N=1-\frac{p_1(z)p_{-1}(z)}{N^2}
=1-(1+A_+)(1+A_-)
=-A_+-A_--A_+A_-.
}
\tag{8}
$$

No external coordinate is omitted and no new rank is used in the denominator $N^2$. The common center cancels, including when it is complex.

Assume that $|\xi(x)|\le\rho$ on all domains needed for the numerator theorem, and that the exceptional variables satisfy $e^{-a}\le|X_a|\le e^a$. Then

$$
d_\pm\le e^\rho-1+\frac hN(1+e^a).
\tag{9}
$$

There is no angular restriction on the exceptional variables in this inequality. Their interaction kernel remains outside $\mathcal L$ and is not estimated by (9).

In a compact physical core, the fixed enlarged saddle box has $\rho=O(\beta)$, and the actual interval and its narrow endpoint rectangles have $\rho=O(\Gamma+\beta)$ when their physical arc width is $\Gamma$. Thus $d_\pm\le C(\Gamma+\beta+h/N)$ for a bounded external annulus. Choose the core width and the external fraction first, then sufficiently small temperature, to make this quantity smaller than a prescribed fixed positive number. The affine trace may still depend on the external real raw coordinates exactly as in the original chart. The theorem does not place complex auxiliary coordinates in that trace.

## Filter removal

Use the exact filter parameters $0<q_0<\tau<q_1<1$ and

$$
D_K(q)=\sum_{j=\lceil K\tau\rceil}^{K}
\binom Kj q^j(1-q)^{K-j},\qquad C_K=1-D_K.
\tag{10}
$$

Put

$$
c_0=d(\tau\Vert q_0)>0,
\qquad A_0=\frac{\tau}{q_0}+\frac{1-\tau}{1-q_0}.
$$

The complex plateau estimate of analytic-localization (9), using the comparison point $q=0$, is

$$
|D_K(w)|\le\exp[-c_0K+A_0|w|K].
\tag{11}
$$

Choose a fixed $r>0$ so small that

$$
2r+r^2\le\frac{c_0}{2A_0},
\qquad d_+,d_-\le\frac r2.
\tag{12}
$$

On the polydisk $|a_+|,|a_-|\le r$, equation (8) has modulus at most $2r+r^2$. Hence the polynomial

$$
F_K(a_+,a_-)=D_K(1-(1+a_+)(1+a_-))
$$

has norm at most $e^{-c_0K/2}$ there. Apply (4) with $s=2$. The two factors $(1-d_\pm/r)^{-2}$ are each at most four, giving the explicit bound

$$
\boxed{
|\mathcal L[D_K(Q_N)]|
\le144M_{\rm core}e^{-c_0K/2},
\qquad
|\mathcal L[C_K(Q_N)]-\mathcal L[1]|
\le144M_{\rm core}e^{-c_0K/2}.
}
\tag{13}
$$

This estimate is uniform in the filter degree. For $K=\lceil\Lambda N^2/\beta^2\rceil$, the new logarithmic error is $-c_0\Lambda N^2/(2\beta^2)+O(1)$ relative to the established core allowance. It contains neither a total-variation factor nor a coefficient $\ell^1$ norm of the degree-$K$ polynomial.

The original Gaussian decoupling and its diagonal scalar are part of $\mathcal L$. The auxiliary variables $\lambda_\pm$ in (5) are used only for Cauchy estimates of this already controlled functional; they do not replace or re-center its quadratic source. No determinant or complex partition function is divided out. The same mass-clearance uniformity as (1) is inherited by (13).

## Consequence and remaining interface

For a compact core without an external block, (13) supplies signed filter removal directly, strengthening the conditional total-variation allowance in analytic-localization (26). If an independent nonzero local asymptotic is available, it transfers to the filtered local integral whenever $M_{\rm core}e^{-c_0K/2}$ is negligible relative to that normalization.

For a sparse free block satisfying the fixed-gap core theorem, (13) gives the same core upper estimate with $C_K(Q_N)$ inserted, up to an exponentially small relative addition to its upper allowance. This is applicable even with both light orientations after an admissible common auxiliary translation. It also preserves every external scalar numerator zero because the complete external kernel has not entered the proof.

For clarity, suppose a separately justified external current has coefficient or norm allowance $B_{N,h}$. Then the corresponding filter-removal error is bounded by $144B_{N,h}M_{\rm core}e^{-c_0K/2}$. If

$$
\log B_{N,h}+\log M_{\rm core}
\le C_\beta Nh+C_\beta h^2+O(h\log N),\qquad h\le\kappa N,
\tag{14}
$$

the fixed degree coefficient $\Lambda$ can be chosen to absorb this error on that family. Equation (14) is an external input, not a conclusion of the collective insertion theorem.

The complete central filtered integral has not thereby been placed on such compact cores. In particular, its root-capture current, endpoint and angular side pieces, and the complete detuned external-current norm remain to be controlled. A bare full-kernel bound with a quadratic-rank $\log N$ loss is not absorbed by (13) uniformly in $h\asymp N$ at fixed temperature. The result removes the high-degree-filter issue once a suitable signed core and external current have been constructed; it does not establish that construction or a two-scalar entropy formula.
