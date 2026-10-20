# A rank-uniform vacuum cusp

Date: 2026-10-20. The character formula gives a zero-free region for the exact index, uniformly in rank and in all fugacity phases. It also gives exponential convergence in rank to the stable product on a larger cusp. This supplies a direct matrix-integral bound relevant to the Stokes discussion recorded in [literature.md](literature.md); no bulk contour prescription is assumed. The cusp is remote from the two-scalar boundary needed by the proposed counterexample, and does not settle an interior coefficient rate.

## Exact statement

Use the original independent fugacities and impose

$$
|x_1|=|x_2|=|x_3|=r^2,\qquad
|p|=|q|=r^3,\qquad pq=x_1x_2x_3.
\tag{1}
$$

All phases compatible with the last identity are allowed. Let $\mathcal I_N$ denote the specified $SU(N)$ index and let

$$
\mathcal I_\infty
=\exp\left[-\sum_{m\ge1}\frac{f_m}{m}\right]
\prod_{m\ge1}(1-f_m)^{-1},
\qquad
f_m=f(x_1^m,x_2^m,x_3^m,y^m).
\tag{2}
$$

For every $N\ge2$,

$$
\boxed{
0<r\le\frac18
\quad\Longrightarrow\quad
|\mathcal I_N-1|\le16r^4\le\frac1{256}.}
\tag{3}
$$

In particular, the exact index has no zero in this region, and

$$
\lim_{N\to\infty}N^{-2}\log|\mathcal I_N|=0
\tag{4}
$$

uniformly on the indicated set. On the larger open cusp,

$$
\boxed{
0<r<\frac14
\quad\Longrightarrow\quad
|\mathcal I_N-\mathcal I_\infty|
\le2(4r)^{2N+2}.}
\tag{5}
$$

These are bounds on the complete index, with the singlet factor included.

## Character comparison

For a partition $\lambda$, write $z_\lambda=\prod_m m^{k_m}k_m!$, $f_\lambda=\prod_m f_m^{k_m}$, and

$$
B_N(\lambda)
=\sum_{\substack{\mu\vdash|\lambda|\\\ell(\mu)\le N}}
\chi^\mu(\lambda)^2.
\tag{6}
$$

The exact character expansion in [coefficient.md](coefficient.md) gives

$$
D_N=\mathcal I_N\exp\left[\sum_m f_m/m\right]
=\sum_\lambda\frac{B_N(\lambda)}{z_\lambda}f_\lambda.
\tag{7}
$$

The trivial symmetric-group character is included for every $\lambda$, while column orthogonality supplies the upper bound. Thus

$$
1\le B_N(\lambda)\le z_\lambda,
\qquad
B_N(\lambda)=z_\lambda\quad\text{if }|\lambda|\le N.
\tag{8}
$$

Put $b_m=|f_m|$, $A=\sum_m b_m/m$, and

$$
Q=\prod_m(1-b_m)^{-1}.
\tag{9}
$$

The following arguments apply whenever $b_m<1$ and the displayed series converge. Since $\exp(\sum_m f_m/m)=\sum_\lambda f_\lambda/z_\lambda$, equations (7)--(8) imply

$$
\begin{aligned}
|\mathcal I_N-1|
&\le e^A\sum_\lambda
\frac{B_N(\lambda)-1}{z_\lambda}b_\lambda\\
&\le e^A(Q-e^A).
\end{aligned}
\tag{10}
$$

The subtraction in (10) retains the exact first-letter Haar cancellation. Replacing its right side by $e^AQ-1$ would lose that cancellation.

For convergence to the stable product, (8) gives

$$
|\mathcal I_N-\mathcal I_\infty|
\le e^A\sum_{|\lambda|>N}b_\lambda.
\tag{11}
$$

All comparisons follow from nonnegative character squares before the final complex parameters are substituted. They do not assume positivity of the physical coefficients.

## Explicit cusp estimate

The original letter has the phase-independent bound

$$
b_m\le g(r^m),\qquad
g(s)=\frac{3s^2+2s^3+3s^4+2s^6}{(1-s^3)^2}.
\tag{12}
$$

For $0\le s\le1/4$,

$$
g(s)\le4s^2.
\tag{13}
$$

Indeed the ratio $g(s)/s^2$ increases there, and its endpoint value is $15136/3969<4$. Put $t=r^2$. Then

$$
A\le-4\log(1-t)\le\frac{4t}{1-t}.
\tag{14}
$$

Write $Q=e^{A+D}$. Expanding the logarithm shows

$$
\begin{aligned}
0\le D
&=\sum_m\left[-\log(1-b_m)-\frac{b_m}{m}\right]\\
&\le\sum_{m\ge2}b_m
+\sum_m\frac{b_m^2}{2(1-b_m)}\\
&\le
\frac{4t^2}{1-t}
+\frac{8t^2}{(1-4t)(1-t^2)}.
\end{aligned}
\tag{15}
$$

For $t\le1/64$, the last expression is less than $13t^2$. Moreover,

$$
2A+D\le\frac8{63}+\frac{13}{4096}<\frac17.
\tag{16}
$$

Using $e^D-1\le De^D$ and $e^{1/7}<7/6$ in (10) gives

$$
|\mathcal I_N-1|
\le e^{2A+D}D
<\frac76\,13t^2<16t^2,
\tag{17}
$$

which proves (3). The two-sided bound $1-16r^4\le|\mathcal I_N|\le1+16r^4$ proves (4).

## Uniform stable approximation

Set $R=1/4$ and $v=(R/r)^2>1$. Every monomial of the positive series $g(s)$ has degree at least two. Consequently

$$
b_mv^m
\le g(r^m)(R/r)^{2m}
\le g(R^m)
\le4R^{2m}.
\tag{18}
$$

Weighting partitions by $v^{|\lambda|}$ in (11) yields

$$
|\mathcal I_N-\mathcal I_\infty|
\le
e^A v^{-N-1}
\prod_{m\ge1}(1-4R^{2m})^{-1}.
\tag{19}
$$

The prefactor has logarithm at most

$$
\frac{4R^2}{1-R^2}
+\frac{4R^2}{(1-4R^2)(1-R^2)}
=\frac4{15}+\frac{16}{45}
=\frac{28}{45}<\log2.
\tag{20}
$$

This proves (5), including uniformity in the allowed phases and in rank.

## Scope for saddle selection

On the symmetric potential slice with $|x_i|=e^{-4\pi\,\operatorname{Im}\tau/3}$ and $|p|=|q|=e^{-2\pi\,\operatorname{Im}\tau}$, set $r=e^{-2\pi\,\operatorname{Im}\tau/3}$. Equation (3) then gives

$$
|\mathcal I_N-1|
\le16e^{-8\pi\,\operatorname{Im}\tau/3}
\quad\text{when}\quad
\operatorname{Im}\tau\ge\frac{3\log8}{2\pi},
\tag{21}
$$

simultaneously for every rank. Thus the low-fugacity vacuum behavior can be established without interchanging a fixed-rank expansion and a large-rank limit.

The bound constrains the **sum** of any proposed saddle decomposition. A term with a positive quadratic rate cannot dominate that sum in this cusp. The estimate alone does not determine whether its contour coefficient vanishes or whether another term cancels it.

The conjecture concerns local absolute signed coefficients at fixed intensive charge. Evaluation on this cusp does not isolate those coefficients. In particular, (3) does not provide the near-unit scalar radii required in [corner-threshold.md](corner-threshold.md), and (5) only controls a fixed low-fugacity region. Neither statement proves or refutes the universal entropy formula.
