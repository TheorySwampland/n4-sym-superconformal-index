# Sharp discrete difference kernel at the folded grid

Date: 2026-10-23. The inverse cotangent Laplacian has a sharp rank-uniform bound after two discrete differences. This improves the logarithmic first-difference estimate of [the balanced-grid linear construction](finite-beta-balanced-fold-linear-step.md) to an exact $N^{-1}$ bound in the adjacent-gap norm. Its optimal constant also identifies a limitation: the bounded discrepancy property alone does not make the first bare imaginary displacement smaller than one mesh interval. The argument concerns the linear operator at the grid and does not prove or obstruct a nonlinear physical critical point. The new deduction awaits separate independent review.

## Operator

On the cyclic lattice $\mathbb Z/N\mathbb Z$, let $(Eu)_j=u_{j+1}$ and $\Delta=E-I$. Let $\mathsf A_N$ be the positive cotangent force Laplacian on the trace-zero section, with eigenvalues

$$
a_m=\frac{4\pi^2m(N-m)}N,\qquad 1\le m\le N-1.
\tag{1}
$$

Extend its inverse by zero on constants. Set

$$
\mathsf B_N=(2I-E-E^{-1})\mathsf A_N^{-1}.
\tag{2}
$$

Because $\Delta^2\mathsf A_N^{-1}=-E\mathsf B_N$, these two operators have the same maximum-row-sum norm. Introduce the continuous periodic function

$$
q(t)=\frac{\sin^2(\pi t)}{\pi^2t(1-t)},\qquad 0<t<1,
\qquad q(0)=q(1)=0.
\tag{3}
$$

The symbol of $\mathsf B_N$ is $q(m/N)/N$, including the zero mode. Denote its circulant kernel by $b_{N,\ell}$, so

$$
b_{N,\ell}=\frac1{N^2}\sum_{m=0}^{N-1}q(m/N)e^{2\pi im\ell/N}.
\tag{4}
$$

## Fourier sign

Write

$$
\widehat q_n=\int_0^1q(t)e^{-2\pi int}\,dt,
\qquad
F(x)=\int_0^1\frac{\cos(2\pi xt)-1}{t}\,dt.
\tag{5}
$$

Symmetry about $t=1/2$ makes every $\widehat q_n$ real and $\widehat q_{-n}=\widehat q_n$. Since

$$
\frac1{t(1-t)}=\frac1t+\frac1{1-t},
$$

reflection of the second term gives

$$
\widehat q_n
=\frac1{\pi^2}\left[F(n)-\frac{F(n+1)+F(n-1)}2\right]
\qquad(n\in\mathbb Z).
\tag{6}
$$

Here $F(0)=0$ and $F(-x)=F(x)$. Differentiating the defining integral gives

$$
F'(x)=\frac{\cos(2\pi x)-1}{x},
$$

with the continuous value zero at the origin. For every integer $n\ge0$,

$$
F(n+1)-F(n)
=\int_0^1\frac{\cos(2\pi u)-1}{n+u}\,du.
\tag{7}
$$

The numerator is nonpositive and not identically zero, and the integral at $n=0$ is finite. Its value increases strictly with $n$. Therefore the sequence $F(n)$ is strictly convex for nonnegative integer $n$. Equation (6) proves

$$
\boxed{\widehat q_n<0\quad(n\ne0).}
\tag{8}
$$

The function $q$ is smooth inside the period, has finite one-sided first derivatives at its endpoints, and has integrable second derivative on the closed interval. Two integrations by parts give $\widehat q_n=O(n^{-2})$, including the first-derivative boundary jump. Thus its Fourier series is absolutely convergent, and finite sampling may be interchanged with that series.

## Exact norm

Aliasing (4) gives

$$
b_{N,\ell}=\frac1N\sum_{k\in\mathbb Z}\widehat q_{\ell+kN}.
\tag{9}
$$

Every summand on the right is negative when $\ell\not\equiv0\pmod N$. Consequently all off-diagonal entries of $\mathsf B_N$ are strictly negative. The zero symbol at $m=0$ gives zero row sum. Hence its diagonal entry is positive and

$$
\|\mathsf B_N\|_{\infty\to\infty}
=2b_{N,0}.
\tag{10}
$$

Equations (4), (9), and (10) prove the exact all-rank identity

$$
\boxed{
N\|\Delta^2\mathsf A_N^{-1}\|_{\infty\to\infty}
=\frac2N\sum_{m=1}^{N-1}
\frac{\sin^2(\pi m/N)}{\pi^2(m/N)(1-m/N)}
<\mathfrak c,
}
\tag{11}
$$

where

$$
\begin{aligned}
\mathfrak c
&=2\widehat q_0
=\frac2{\pi^2}\int_0^1\frac{1-\cos(2\pi t)}t\,dt\\
&=\frac2{\pi^2}\bigl[\gamma+\log(2\pi)-\operatorname{Ci}(2\pi)\bigr]
=0.49397185\ldots <\frac12.
\end{aligned}
\tag{12}
$$

The strict inequality in (11) follows from the negative nonzero aliases in (9), rather than from a pointwise upper bound for $q$. Riemann-sum convergence shows that the left side tends to $\mathfrak c$. Therefore $\mathfrak c$ is the optimal constant uniform over all ranks. This proof does not require a finite-rank numerical sweep.

For reference, an elementary fully convergent form of the integral is

$$
\int_0^1\frac{1-\cos(2\pi t)}t\,dt
=\sum_{k\ge1}\frac{(-1)^{k+1}(2\pi)^{2k}}{(2k)(2k)!}.
\tag{13}
$$

Its terms decrease from $k=2$ onward, so a truncation there or later has the usual next-term alternating remainder. The companion [arithmetic program](finite-beta-discrete-difference-kernel-28.py) evaluates (12) by this formula with outward-rounded arithmetic; [its data](finite-beta-discrete-difference-kernel-28.json) retain the enclosure.

## Discrepancy consequence

For a cyclic discrepancy vector $R$, the leading bare correction to the force $f=2\pi i\Delta R$ is

$$
u^{\mathrm{lead}}=2\pi i\mathsf A_N^{-1}\Delta R.
\tag{14}
$$

Let $\operatorname{osc}R=\max_jR_j-\min_jR_j$ for real $R$. Constants are annihilated, so centering $R$ at the midpoint of its range and applying (11) gives

$$
\boxed{
N\|\Delta u^{\mathrm{lead}}\|_\infty
\le\pi\mathfrak c\operatorname{osc}R
=1.5518583\ldots\operatorname{osc}R.
}
\tag{15}
$$

In particular, this bound is rank-uniform when the discrepancy has bounded oscillation. Summing adjacent differences also controls any folded gap $d(j,\ell)/N$, where $d$ is the shortest cyclic lattice distance:

$$
\frac{|u^{\mathrm{lead}}_j-u^{\mathrm{lead}}_\ell|}{d(j,\ell)/N}
\le N\|\Delta u^{\mathrm{lead}}\|_\infty.
\tag{16}
$$

This removes the extraneous logarithm from the gap-scaled linear estimate. It does not give a bound below one for discrepancy oscillation one.

The latter limitation is sharp for general bounded discrepancy. Fix a row $j_0$ and set $R_{j_0}=1/2$ and $R_j=-1/2$ at all other sites. The sign pattern (8)–(9) gives

$$
|(\mathsf B_NR)_{j_0}|
=b_{N,0}
=\frac12\|\mathsf B_N\|_{\infty\to\infty}.
\tag{17}
$$

Thus (15) approaches equality along increasing ranks for this family. Adding a constant changes neither its force nor its correction; the discrepancy can equivalently be represented by one entry equal to one and all others zero. Therefore no estimate using only $\operatorname{osc}R\le1$ can replace the coefficient in (15) by a constant below one.

This is not a counterexample for the specified rounding sequence in the balanced-grid note. That sequence has extra arithmetic structure, and the full Newton correction includes the $\,2\pi i I$ term and the complete physical modular source in its Jacobian. Moreover, the leading correction (14) is purely imaginary for real discrepancy, so a gap-scaled modulus larger than one does not itself imply a crossed vector divisor. A nonlinear argument can still use the complex direction, a sharper property of the actual rounding sequence, or a microscopic resummation. The theorem isolates precisely what bounded discrepancy alone supplies before such additional input.
