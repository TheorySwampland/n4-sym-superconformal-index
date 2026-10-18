# Uniform scalar-root jet estimate

Date: 2026-10-18. The ordered scalar contour gives an explicit analytic disk of radius proportional to inverse retained rank. Combining its norm bound with the exact rank-difference identity gives a growing-jet estimate with factorial and quadratic-in-order costs. At the physical regulator of order $N^{-2}$, a logarithmic number of Newton terms has a bounded sum. This does not bound the omitted terms. An explicit positive second-root model has root value one and strictly positive quadratic pressure at that regulator, showing why additional physical phase information is necessary.

## Analytic disk

Use the physical fifth-root path from [finite-beta-oriented-contour.md](finite-beta-oriented-contour.md):

$$
\beta={\pi\over\sqrt{15}},\qquad p=e^{-\beta-i\pi/5},\qquad
\zeta=e^{2\pi i/5},\qquad t=\zeta e^s,\qquad
v=p\zeta^2e^{-s/2},
$$
$$
h_m(s)=1-{(1-v^m)^2\over(1-p^m)^2},\qquad
F_n(t)=(t;t)_n I_n^U(t).
\tag{1}
$$

Set $F_0=1$. The local branch in (1) is independent of rank. In particular, every derivative below differentiates the entire substituted function $F_n(t,h(t))$, including all derivatives of the physical source.

Put $b=\beta/2$. At retained rank $n\ge1$, use the ordered circles

$$
|z_i|=\exp\!\left[-{b\over n}{n+1-2i\over2}\right].
$$

The exact oriented formula is

$$
F_n(t)=\oint
\prod_{i<j}{1-z_i/z_j\over1-tz_i/z_j}
\exp\!\left[\sum_{m\ge1}{(1-t^m)h_m(s)\over m}
p_m(z)p_{-m}(z)\right]
\prod_i{dz_i\over2\pi iz_i}.
\tag{2}
$$

For $|s|\le b/(2n)$ and $d=j-i\ge1$,

$$
\left|{1-z_i/z_j\over1-tz_i/z_j}\right|
\le {2\over1-e^{-b(d-1/2)/n}}
\le {4e^b\over b}{n\over d}.
\tag{3}
$$

The decreasing-function integral bound

$$
\sum_{d=1}^{n-1}(n-d)\log{n\over d}
\le n^2\int_0^1(1-u)\log{1\over u}\,du
={3n^2\over4}
$$

therefore bounds the scalar product by $\exp(C_A n^2)$, where

$$
C_A={1\over2}\log{4e^b\over b}+{3\over4}.
$$

There is also a rank-independent source margin on these narrower circles. Indeed,

$$
|p_m(z)p_{-m}(z)|\le n^2e^{b(1-1/n)m},\qquad
|v|\le e^{-\beta+\beta/(8n)},\qquad
|1-t^m|\le2e^{\beta m/(4n)}.
$$

Expanding the numerator of $h_m$ gives the normally convergent bound

$$
\left|\sum_{m\ge1}{(1-t^m)h_m(s)\over m}p_m p_{-m}\right|
\le C_R n^2,
\qquad
C_R=\sum_{m\ge1}{8e^{-\beta m/2}+4e^{-3\beta m/2}
\over m(1-e^{-\beta m})^2}<\infty.
\tag{4}
$$

Let $C=C_A+C_R$, set $x=1-t^5$, and choose

$$
c=\min\{1/4,5b/8\}.
$$

The branch $s=\frac15\log(1-x)$ maps $|x|\le c/n$ strictly into the preceding $s$ disk. Equations (2)–(4) prove

$$
\boxed{F_n(x)\text{ is holomorphic on a neighborhood of }|x|\le c/n,
\qquad \sup_{|x|\le c/n}|F_n(x)|\le e^{Cn^2}.}
\tag{5}
$$

The adjacent ordered scalar denominator meets the contour when $\operatorname{Re}s=b/n$, with suitable gauge angles. Thus the direct fixed-contour integrand has an inverse-rank analytic scale. This is not a claim that the integrated $F_n$ must be singular there: integration can cancel the apparent obstruction.

The inward real-contour estimate in [finite-beta-modulus-upper.md](finite-beta-modulus-upper.md) does not bound the full two-sided circle in (5). Its smaller constant cannot replace $C$ in this Cauchy argument without a further continuation estimate.

## Growing rank difference

Write $N=5M+r$, $0\le r<5$, and use

$$
\Delta_5^kF_r=\sum_{i=0}^k(-1)^{k-i}\binom kiF_{r+5i}.
$$

The exact identity from [hl-root.md, equation (8)](hl-root.md) gives $x^k\mid\Delta_5^kF_r$. This remains an analytic identity after the source substitution (1). One way to justify this passage is to truncate the source to finitely many modes: the ordered integral is entire in those source coefficients, so the coefficientwise identity extends to all their values. Normal convergence in (4) then passes both the identity and each derivative to the full source. No bound such as $|h_1|<1$ is needed.

Set $n_k=r+5k$. On the common disk $|x|\le c/n_k$, (5) gives

$$
\sup|\Delta_5^kF_r|\le2^k e^{Cn_k^2}.
$$

Applying the maximum principle to $x^{-k}\Delta_5^kF_r$ yields

$$
\left|\binom Mk\Delta_5^kF_r(x)\right|
\le\binom Mk2^ke^{Cn_k^2}
\left({n_k|x|\over c}\right)^k
\le e^{Bk^2}(A M|x|)^k,
\tag{6}
$$

for $1\le k\le M$ and $|x|\le c/n_k$, where the explicit nonoptimal constants

$$
B=81C,\qquad A={18e\over c}
$$

use $n_k\le9k$ and $\binom Mk\le(eM/k)^k$.

There is a corresponding derivative bound. For $1\le j\le M/2$, the exact jet interpolation and Cauchy's estimate on the common disk $c/n_j$ give

$$
\begin{aligned}
|\partial_x^jF_N(0)|
&\le j!e^{Cn_j^2}(n_j/c)^j
\sum_{k=0}^j2^k\binom Mk\\
&\le\boxed{2j!e^{Bj^2}(A M)^j}.
\end{aligned}
\tag{7}
$$

Here $\sum_{k=0}^j2^k\binom Mk\le2^{j+1}\binom Mj$ because the binomial coefficients increase up to $j$. Thus (7) is uniform in a growing jet order; its cost is explicit rather than absorbed in a fixed-order constant.

## Logarithmic partial sum

Take the physical sequence

$$
\delta_N={\beta\over N^2},\qquad
x_N=1-e^{-5\delta_N},\qquad Mx_N\le{\beta\over N}.
$$

For large $N$, $x_N\le c/N$, so (6) applies to every $k\le M$. Fix any $0<a<1/B$ and put $K_N=\lfloor a\log N\rfloor$. Then

$$
\boxed{\sum_{k=0}^{K_N}\binom Mk\Delta_5^kF_r(x_N)
=F_r(0)+O(N^{-1}).}
\tag{8}
$$

To see this, the $k$th nonconstant term is at most

$$
\exp\{Bk^2-k\log N+k\log(A\beta)\}.
$$

For $1\le k\le K_N$, its logarithm minus the corresponding $k=1$ logarithm is at most $-\varepsilon(k-1)\log N$ for all sufficiently large $N$, with any fixed $0<\varepsilon<1-Ba$. Summation gives $O(N^{-1})$. The remaining $k=0$ term is $F_r(x_N)=F_r(0)+O(N^{-2})$ because $r$ ranges over a fixed finite set.

Newton's exact identity is

$$
F_N(x_N)=\sum_{k=0}^{M}\binom Mk\Delta_5^kF_r(x_N).
\tag{9}
$$

Equation (8) controls only its displayed partial sum. The bound (6) grows exponentially in $k^2$ for large $k$ and gives no small estimate for the remainder of (9).

## Positive second-root counterexample

The failure to control the remainder is substantive even when the exact root value is trivial. Consider a regular source with $h_1=2$ and $h_m=0$ for $m\ge2$, and define the same scalar-normalized $U(N)$ functional $F_N(t)=(t;t)_N I_N^U(t)$. The second-root identity gives

$$
F_{2M}(-1)=1
\tag{10}
$$

for every $M$. Its extension to this numerical source follows from the entire finite-mode argument above; there is no small-source restriction.

For $t=-r$, $0<r<1$, the exact integral is positive:

$$
F_N(-r)={(-r;-r)_N\over N!(1+r)^N}
\int\prod_{i<j}S_{-r}(e^{i(\theta_i-\theta_j)})
\exp\!\left[2(1+r)\left|\sum_i e^{i\theta_i}\right|^2\right]
\prod_i{d\theta_i\over2\pi},
\tag{11}
$$

where $S_t(x)=(1-x)(1-x^{-1})/[(1-tx)(1-t/x)]$. Set $a=\pi/6$. Restrict each $\theta_j$ to the interval of half-width $a/(2N^2)$ centered at $-a+2a(j-1/2)/N$. All angles lie in $[-a,a]$, and for $d=j-i$,

$$
|\theta_j-\theta_i|\ge {2ad\over N}\left(1-{1\over2N}\right).
$$

For $|\theta|\le2a=\pi/3$, the denominator $1+2r\cos\theta+r^2$ increases with $r$. Hence

$$
S_{-r}(e^{i\theta})\ge S_{-1}(e^{i\theta})
=\tan^2(\theta/2)\ge{\theta^2\over4}.
$$

It follows uniformly on these boxes that

$$
\liminf_{N\to\infty}{1\over N^2}
\log\prod_{i<j}S_{-r}(e^{i(\theta_i-\theta_j)})
\ge\log a+2\int_0^1(1-u)\log u\,du
=\log a-{3\over2}.
\tag{12}
$$

Also $|\sum_i e^{i\theta_i}|\ge N\cos a$. With any fixed $c_0>0$ and $r_N=e^{-c_0/N^2}$, the source contribution in (11), divided by $N^2$, is at least

$$
2(1+r_N)\cos^2a\longrightarrow3.
$$

The box volume, $N!$, and $(1+r_N)^N$ have logarithmic costs $O(N\log N)$. So does the scalar product: for $N=2M$ and sufficiently large $N$,

$$
(c_0/N^2)^M M!\le(-r_N;-r_N)_N\le2^N,
$$

using $1-e^{-2kc_0/N^2}\ge kc_0/N^2$ for its even factors. Thus (11)–(12) prove the explicit positive bound

$$
\boxed{\displaystyle
\liminf_{M\to\infty}{1\over(2M)^2}
\log F_{2M}(-e^{-c_0/(2M)^2})
\ge {3\over2}+\log{\pi\over6}
>0.8529.}
\tag{13}
$$

Equations (10) and (13) coexist with exact root divisibility and an entire regular source. Consequently those structural facts and shrinking-disk analyticity alone cannot imply subquadratic pressure at a regulator of order $N^{-2}$. The growing low-jet bounds (6)–(8) are valid, but a full fifth-root estimate must additionally exploit properties of its physical source and phases.
