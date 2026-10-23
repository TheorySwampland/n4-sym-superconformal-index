# Exact graph flow and finite-rank index winding

Date: 2026-10-23. The entry was reread in full. This batch obtains certified zero counts of the complete signed index on one fixed scalar disk inside the gravitational zero-pressure wedge:

\[
\boxed{
\mathcal I_2\bigl((2/7)w,(2/7)w,(2/7)w,9/10-i/4\bigr)
\text{ has exactly two zeros in }|w|<99/100,
}
\]

\[
\boxed{
\mathcal I_3\bigl((2/7)w,(2/7)w,(2/7)w,9/10-i/4\bigr)
\text{ has no zeros in }|w|\leq99/100.
}
\tag{1}
\]

Zeros are counted with multiplicity. Both contours are certified nonzero. The computation retains every physical Fourier mode through rigorous tail bounds and evaluates the full gauge integral, including its cancellations. The results await separate review of the new derivation and certificate.

The decrease from two zeros to none rules out monotonicity of these exact disk zero counts with gauge rank. It does not establish any growing-rank zero density or refute the universal entropy-window equality. The result is a concrete finite-rank checkpoint for the zero-count route, not an extrapolation of low-rank data.

## Physical slice

Fix

\[
R=2/7,\qquad p=9/10-i/4,\qquad
x=Rw,\qquad q=x^3/p.
\tag{2}
\]

Here \(|p|^2=349/400<1\). On the closed disk in (1), \(|x|\leq99/350\) and \(|q|<1\). The scalar cost exceeds \(\tau_{\rm spin}=\pi\sqrt{2/\sqrt3-1}\), so this disk is inside the geometric zero-pressure wedge of [the spin bound](spin-pressure-wedge-30.md). The origin is the regular pure-vector specialization.

The second nome always remains \(q=x^3/p\). No commensurability condition such as \(q=p^{50}\) is imposed. The source below therefore follows the actual scalar disk, rather than an auxiliary activity deformation.

Split the exact letter into the pure-vector reference and complete source:

\[
f_m=-\frac{p^m}{1-p^m}+t_m(w),
\qquad
t_m(w)=
\frac{3x^m-3x^{2m}-q^m(1-p^m)}{(1-p^m)(1-q^m)}.
\tag{3}
\]

Define

\[
A(w)=\sum_{m\geq1}\frac{t_m(w)}m,
\qquad P=(p;p)_\infty,
\]

\[
W_p(z)=\frac P2(z;p)_\infty(z^{-1};p)_\infty,
\qquad
K_w(z)=W_p(z)\exp\sum_{m\geq1}\frac{t_m(w)}m(z^m+z^{-m}).
\tag{4}
\]

Jacobi's triple product gives the exact Gaussian Fourier expansion

\[
W_p(z)=\sum_{n\in\mathbb Z}w_n z^n,
\qquad
w_n=\frac{(-1)^n}{2}
\left(p^{n(n-1)/2}+p^{n(n+1)/2}\right).
\tag{5}
\]

In particular \(w_0=1\) and \(w_{-n}=w_n\). Likewise write \(K_w(z)=\sum_n k_n(w)z^n\), with \(k_{-n}=k_n\). The series is absolutely convergent on an annulus containing the unit circle at every fixed physical \(w\).

## All-rank signed graph flow

Let \(E=N(N-1)/2\). The Weyl integral gives the exact identity

\[
\boxed{
g_N(w)=
\frac{2^E e^{(N-1)A(w)}}{N!\,P^{E-N+1}}
\operatorname{CT}_{z_1,\ldots,z_N}
\prod_{i<j}K_w(z_i/z_j).
}
\tag{6}
\]

The common scalar eigenvalue phase drops out, so one variable may be set to one. To check the normalization, the pure-vector factor contributes \(P^{N-1}\), each unordered root pair contributes \((z;p)_\infty(z^{-1};p)_\infty=2W_p(z)/P\), and the source Cartan factor is \(e^{(N-1)A}\). The Weyl divisor is \(N!\).

Expanding each edge factor gives a complete-graph flow sum:

\[
\operatorname{CT}\prod_{i<j}K_w(z_i/z_j)
=\sum_{\substack{\ell_{ij}\in\mathbb Z,\ \ell_{ji}=-\ell_{ij}\\
\sum_j\ell_{ij}=0\ \forall i}}
\prod_{i<j}k_{\ell_{ij}}(w).
\tag{7}
\]

This equality is absolutely convergent at each fixed rank and strict fugacity point. The coefficients remain complex; there is no replacement by positive edge weights. The number of independent flow variables is

\[
E-N+1=(N-1)(N-2)/2.
\]

For \(N=2\), the graph has no cycle, so

\[
\boxed{g_2(w)=e^{A(w)}k_0(w).}
\tag{8}
\]

For \(N=3\), a single circulation runs around the triangle. Evenness of \(k_n\) gives

\[
\boxed{
g_3(w)=\frac4{3P}e^{2A(w)}\sum_{n\in\mathbb Z}k_n(w)^3.
}
\tag{9}
\]

Thus the complete rank-three integral reduces to a one-dimensional Fourier transform and a cubic sum. This is the structural gain that makes the new certificate inexpensive; it does not discard the higher-mode bath.

For reference, the next rank has the exact contraction

\[
g_4(w)=\frac8{3P^3}e^{3A(w)}
\sum_{a,b,d\in\mathbb Z}
k_a k_b k_{a+b}k_d k_{a-d}k_{b+d}.
\tag{10}
\]

If \(v_s(a)=k_a k_{s-a}\), its flow sum is \(\sum_s k_s v_s^T T_kv_s\), where \(T_k\) is convolution by \(k\). A cyclic Fourier truncation can therefore be evaluated in \(O(L^2\log L)\) operations. No rank-four certificate is claimed in this batch. At growing rank, the number of independent cycles becomes quadratic and their signed cancellation remains the central issue.

## Full-integral error bound

The certificates use complex balls from `python-flint` at 128-bit precision. The infinite terms are controlled analytically, rather than inferred from agreement between truncations.

For \(|w|\leq a\), put \(s=Ra\), \(Q=s^3/|p|\). A uniform source bound is

\[
\frac{|t_m(w)|}{m}
\leq b_m(a):=
\frac{3s^m+3s^{2m}}{m|1-p^m|(1-Q^m)}
+\frac{Q^m}{m(1-Q^m)}.
\tag{11}
\]

The script sums this through \(M=160\) and bounds each remaining geometric series explicitly. Write \(B_a\) for the full bound \(\sum_m b_m(a)\), and \(T_a\) for its tail after \(M\). On the unitary gauge contour,

\[
\left|\exp\sum_m\frac{t_m}m\chi_{\rm adj}(U^m)\right|
\leq e^{(N^2-1)B_a}.
\tag{12}
\]

The exact reference norm from [the core-kernel note](global-core-reference-kernel-32.md) then bounds the source-truncation error by

\[
\|\mu_{N,p}\|_2 e^{(N^2-1)B_a}
\bigl(e^{(N^2-1)T_a}-1\bigr).
\tag{13}
\]

The Jacobi weights are retained through \(|n|\leq J=64\). Their full discarded coefficient norm obeys

\[
\sum_{|n|>J}|w_n|
\leq\frac{2|p|^{J(J+1)/2}}{1-|p|^{J+1}}.
\tag{14}
\]

At rank two this multiplies the source supremum. At rank three, a telescoping difference of the three pair factors bounds the product error by three times (14) times the square of a full pair-factor norm, including the exact prefactor in (9).

The finite Fourier quadratures also have certified errors. If a Laurent function is bounded by \(M_*\) on both circles of an annulus with radii \(b,b^{-1}\), its constant-term trapezoid error at \(L\) points is at most \(2M_* /(b^L-1)\). For a two-dimensional constant term, the corresponding factor is

\[
M_*\left[\left(1+\frac2{b^L-1}\right)^2-1\right].
\tag{15}
\]

The rank-two computation uses \(b=2,L=512\). Rank three uses \(b=e^{21/40},L=256\), evaluating the two-dimensional quadrature through the exact cubic Fourier contraction (9). Every maximum entering (15) is bounded by the finite source and Jacobi sums on the appropriate annular circles.

The constant \(P=(p;p)_\infty\) is evaluated with a finite product and the rigorous logarithmic tail

\[
\left|\sum_{m>M}\log(1-p^m)\right|
\leq\frac{|p|^{M+1}}{(1-|p|)(1-|p|^{M+1})}.
\tag{16}
\]

Independent binary powers are used in this product. Repeated rectangular-ball multiplication of the complex nome would create unnecessary interval wrapping; this numerical issue does not alter the analytic identity.

## Winding certification

After computing full-index ball values on \(|w|=11/10\), a discrete Fourier transform gives an interpolating Taylor polynomial. A larger physical circle supplies a Cauchy bound

\[
|g_N(w)|\leq\|\mu_{N,p}\|_2 e^{(N^2-1)B_a}.
\]

The scripts bound both high Taylor degrees and Fourier aliases explicitly. The evaluation balls already contain the infinite-source, reference, and gauge-quadrature errors above.

On the target circle \(|w|=99/100\), the polynomial is evaluated at 2048 equally spaced points. For a polynomial \(P(w)=\sum_j c_jw^j\), the angular second derivative is bounded by

\[
\sup_\theta\left|\frac{d^2}{d\theta^2}P(re^{i\theta})\right|
\leq\sum_j j^2|c_j|r^j.
\tag{17}
\]

Multiplying (17) by the squared angular step divided by eight bounds the distance from the polynomial curve to its linear polygon. A certified positive distance of every polygon segment from zero, larger than this interpolation error and the analytic tail, gives a zero-free homotopy from the exact index curve to the polygon. The summed ball arguments of successive vertex ratios then isolate one integer winding number. The argument principle yields (1), because the index is holomorphic throughout each disk.

The resulting certificate is:

| Rank | Exact zero count | Polygon distance lower bound | Full curve-to-polygon error upper bound | Winding enclosure |
| --- | ---: | ---: | ---: | --- |
| \(2\) | \(2\) | \(0.00509796329444\) | \(0.00246453900165\) | \(2\pm6.10\times10^{-28}\) |
| \(3\) | \(0\) | \(0.02374531661448\) | \(0.00069507723934\) | \(0\pm4.86\times10^{-21}\) |

The quoted curve errors include the interpolation allowance. The much smaller infinite/analytic errors are recorded separately:

| Rank | Full-index sample analytic error | Taylor/alias analytic error |
| --- | ---: | ---: |
| \(2\) | \(<2.701\times10^{-55}\) | \(<1.398\times10^{-30}\) |
| \(3\) | \(<1.878\times10^{-26}\) | \(<1.771\times10^{-24}\) |

Ball rounding is propagated throughout and is included in the polynomial and polygon enclosures. No machine-precision zero location is used as a proof.

## Reproduction and resource

Run the two certificates:

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/global_rank_two_winding_33.py
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/global_rank_three_winding_33.py
```

The scripts save [rank-two data](global-rank-two-winding-33.json) and [rank-three data](global-rank-three-winding-33.json). The rank-three script imports the common source-bound helpers from the rank-two script. The observed local runtimes were approximately 1.4 seconds and 0.6 seconds, respectively, using one process and only small Fourier arrays. The resource cost comes from the exact low-rank contractions, not a rank-dependent gauge-grid tensor.

The cutoff and sampling choices are recorded in the data files. At rank two the polynomial has degree 512 and uses 1024 outer samples; at rank three it has degree 256 and uses 512 outer samples. Both use the same physical nome, scalar radius, target contour, 160 source modes, and 64 Jacobi modes.

## Meaning for the entropy question

The earlier [zero-density mechanism](global-zero-pressure-31.md) requires an order-\(N^2\) zero count on a fixed compact disk along an unbounded rank subsequence. Two exact zeros at \(N=2\) do not meet that condition, and their disappearance from the disk at \(N=3\) demonstrates why monotone extrapolation is unavailable.

The new all-rank flow representation (6)–(7) supplies a signed object on which a growing-rank analysis could be attempted. At the present checkpoint, only its low-rank contractions have certified winding values. A proof of quadratic zero growth, a subquadratic upper bound in the outer region, or a controlled signed large-rank evaluation of the flow sum remains missing. The original universal coefficient-window proposition is unresolved.
