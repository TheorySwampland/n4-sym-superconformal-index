# Full first-mode reduction with a uniform higher-mode bath

Date: 2026-10-25. At the physical source $\theta=1.3$, the entire higher-mode bath admits a rank-independent bound while retaining its complex phases. Its pushforward to $\operatorname{Tr}U\in\mathbb C$ has uniformly Gaussian moments and tails. The complete index is exactly a two-real-coordinate integral against this complex measure, or equivalently a finite-rank convergent Laplace integral of one entire Bessel transform. The bath costs a constant independent of $N$, rather than the $e^{cN^2}$ envelope of the earlier all-mode Gaussian-contour estimate.

The physical first coefficient has $\operatorname{Re}f_1>1$. The uniform Gaussian bound cannot make any straight Laplace ray absolutely integrable there. Compact convergence of the entire transform and confinement in the stable half-plane are proved below; their continuation to the physical first-mode value remains the precise unresolved global-cycle problem. The entry was reread in full. This is a new analytic estimate, awaiting separate review.

## Exact full-CUE identity

Write $p_m(U)=\operatorname{Tr}U^m$, and use the physical coefficients and Cartan factor

$$
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)},\qquad
\mathcal C=\exp\sum_{m\ge1}\frac{f_m}{m}.
$$

The complete SU index is exactly

$$
\boxed{\mathcal I_N=\mathcal C^{-1}Z_N(f_1),\qquad
Z_N(z)=\mathbb E_{U(N)}\exp\left[z|p_1|^2+\mathcal H_N\right],}
$$

$$
\mathcal H_N=\sum_{m\ge2}\frac{f_m}{m}|p_m|^2.
\tag{1}
$$

The Haar measure has mass one. The $U(N)$ expression is the established difference-dependent representation of the SU integral, including its Cartan factor; no extra decoupled $U(1)$ observable is being introduced.

The [batch-41 certificate](one-nome-clock-hessian-41.md) gives $\operatorname{Re}f_m<0.21$ for every $m\ge2$ at $\theta=1.3$. Put

$$
a_m=\max(\operatorname{Re}f_m,0),\qquad
C_{\mathrm b}=\prod_{m\ge2}(1-a_m)^{-1}.
\tag{2}
$$

The source decays exponentially, so $\sum_ma_m<\infty$ and $1\le C_{\mathrm b}<\infty$. Only the higher modes enter this constant. The actual bath in (1) remains complex.

## Exact CUE moment domination

For a partition $\lambda=1^k\prod_{m\ge2}m^{r_m}$, Frobenius expansion and Schur orthogonality give

$$
\mathbb E_{U(N)}|p_\lambda|^2
=\sum_{\substack{\nu\vdash|\lambda|\\\ell(\nu)\le N}}|\chi^\nu(\lambda)|^2
\le z_\lambda
=k!\prod_{m\ge2}m^{r_m}r_m!.
\tag{3}
$$

The final equality is symmetric-group character orthogonality. Equality holds in (3) whenever the total degree $|\lambda|\le N$. Expanding a nonnegative bath exponential, applying (3), and summing its geometric series proves

$$
\boxed{
\mathbb E\left[|p_1|^{2k}
\exp\left(\sum_{m\ge2}\frac{a_m}{m}|p_m|^2\right)\right]
\le C_{\mathrm b}k!,\qquad k\ge0, N\ge1.
}
\tag{4}
$$

This inequality has no large-$N$ approximation and no $N$-dependent constant. Tonelli's theorem justifies the infinite nonnegative expansion. It requires $a_m<1$ individually and summability, rather than smallness of $\sum_m|f_m|$ or positivity of the physical coefficients.

More generally, rotation invariance and the same expansion give the uniform linear-probe estimate

$$
\boxed{
\mathbb E\exp\left[
2\operatorname{Re}(hp_1)+\sum_{m\ge2}\frac{a_m}{m}|p_m|^2\right]
\le C_{\mathrm b}e^{|h|^2}.
}
\tag{5}
$$

Only equal powers of $p_1$ and $\overline p_1$ survive the common-rotation average. Their $k!$ bound in (4) sums to $e^{|h|^2}$.

## Actual two-coordinate measure

Define a complex measure on the first trace by

$$
\nu_N(B)=\mathbb E\left[e^{\mathcal H_N}
\mathbf1_{\{p_1\in B\}}\right],\qquad B\subset\mathbb C.
\tag{6}
$$

It is rotation invariant and supported on $|w|\le N$. Its total variation is dominated by the positive measure obtained by replacing $\mathcal H_N$ with the exponent in (4). Thus

$$
\boxed{
Z_N(z)=\int_{\mathbb C}e^{z|w|^2}\,\nu_N(dw),
\qquad
\int_{\mathbb C}|w|^{2k}|\nu_N|(dw)\le C_{\mathrm b}k!.
}
\tag{7}
$$

Every higher Fourier mode has been retained in $\nu_N$. Equation (7) isolates the only unstable pair of real coordinates without restricting the original particle configuration.

For $0\le s<1$, (4) implies

$$
\boxed{\int e^{s|w|^2}|\nu_N|(dw)\le\frac{C_{\mathrm b}}{1-s}.}
\tag{8}
$$

Optimizing its Chernoff bound gives, for $R\ge1$,

$$
\boxed{|\nu_N|(\{|w|\ge R\})
\le C_{\mathrm b}R^2e^{1-R^2}.}
\tag{9}
$$

In particular, at $R=\rho N$ this is a rigorous growing-rank Gaussian tail for the full bath-weighted first trace. It is not a pointwise conditional-density bound: the conditional bath near extreme first traces need not be uniformly bounded.

## Entire Bessel transform

Define

$$
\mathscr B_N(u)
=\mathbb E\left[e^{\mathcal H_N}
e^{\sqrt u(p_1+\overline p_1)}\right]
=\int_{\mathbb C}I_0(2\sqrt u\,|w|)\,\nu_N(dw).
\tag{10}
$$

Rotation invariance proves the second equality and removes the square-root branch ambiguity. The transform is entire:

$$
\mathscr B_N(u)=\sum_{k\ge0}\frac{c_{N,k}}{(k!)^2}u^k,
\qquad c_{N,k}=\mathbb E[e^{\mathcal H_N}|p_1|^{2k}],
\qquad |c_{N,k}|\le C_{\mathrm b}k!.
\tag{11}
$$

The linear-probe bound is sharper than the direct coefficient majorant. Put

$$
\alpha(u)=\bigl(\operatorname{Re}\sqrt u\bigr)^2
=\frac{|u|+\operatorname{Re}u}{2}.
$$

Taking the absolute value before the Haar expectation in the first expression (10), then applying (5), gives

$$
\boxed{|\mathscr B_N(u)|\le C_{\mathrm b}e^{\alpha(u)}.}
\tag{12}
$$

The transform is therefore uniformly bounded on the whole negative real axis. The support restriction in (7) gives a complementary finite-rank estimate,

$$
\boxed{|\mathscr B_N(u)|
\le C_{\mathrm b}\exp\left[2N\sqrt{\alpha(u)}\right].}
\tag{13}
$$

Both bounds hold simultaneously. Equation (12) is rank independent; (13) provides subexponential growth in $|u|$ for each fixed rank.

## Exact physical Laplace cycle

For $z\ne0$, choose any ray $u=re^{i\varphi}$ with $\operatorname{Re}(e^{i\varphi}/z)>0$. The finite-rank estimate (13) makes the following integral absolutely convergent:

$$
\boxed{
Z_N(z)=\frac1z\int_{0}^{\infty e^{i\varphi}}
e^{-u/z}\mathscr B_N(u)\,du.
}
\tag{14}
$$

For a direct proof, substitute the compactly supported measure (7) into (10) and use the elementary Laplace identity

$$
\frac1z\int_{0}^{\infty e^{i\varphi}}
e^{-u/z}I_0(2\sqrt u\,r)\,du=e^{zr^2}.
$$

The Bessel series integrates term by term to the exponential, and (13) permits Fubini. Equivalently, (14) is the radial form of a single complex Gaussian Hubbard--Stratonovich integral. No higher-mode Gaussian contour remains to be chosen. In particular, (14) is an exact cycle for the actual physical value $z=f_1$ at every finite $N$.

The uniform envelope (12) gives exponential decay along such a ray precisely if

$$
\operatorname{Re}(e^{i\varphi}/z)>
\frac{1+\cos\varphi}{2}.
\tag{15}
$$

The maximum of the difference between the two sides is

$$
\left|\frac1z-\frac12\right|-\frac12.
$$

It is positive if and only if $\operatorname{Re}z<1$. At the physical first coefficient, $\operatorname{Re}f_1>2.88$, so no ray makes this rank-independent positive envelope integrable. More quantitatively,

$$
\delta(z):=\frac12-\left|\frac1z-\frac12\right|>0
\qquad(\operatorname{Re}z>1),
\tag{16}
$$

and the exponent left by the bound (12) is at least $\delta(z)|u|$ in every direction. The exact finite-rank cycle still converges by (13); the obstruction concerns uniform domination as $N$ grows. This is the same first-mode geometric obstruction seen in [batch 35](one-nome-gaussian-contour-35.md), now with the complete stable bath absorbed into the rank-independent constant $C_{\mathrm b}$.

## Uniform removal of the infinite bath tail

Let $\mathscr B_N^{[L]}$ retain only modes $2\le m\le L$, and choose $L$ large enough that $|f_m|<1$ for $m>L$. Define

$$
C_{\le L}=\prod_{2\le m\le L}(1-a_m)^{-1},\qquad
Q_{>L}=\prod_{m>L}(1-|f_m|)^{-1}.
$$

Expand the positive majorant with at least one tail-mode factor. The same Schur bound as in (4), including the linear probe, gives

$$
\boxed{
|\mathscr B_N(u)-\mathscr B_N^{[L]}(u)|
\le e^{\alpha(u)}C_{\le L}(Q_{>L}-1).
}
\tag{17}
$$

This error tends to zero uniformly in $N$ on compact $u$ sets, and indeed in the weighted entire-function norm obtained by multiplying by $e^{-\alpha(u)}$. Exponential decay of $f_m$ makes it geometrically small in $L$. There is no factor $e^{cN^2}$ in (17).

## Compact limit and stable half-plane

For finitely many trace modes, their mixed CUE moments equal the independent circular-Gaussian moments once $N$ exceeds the weighted degree, by (3) and its polarized version. Gaussian moment determinacy therefore gives convergence in distribution

$$
(p_1,p_2,\ldots,p_L)
\Longrightarrow(Z_1,\sqrt2Z_2,\ldots,\sqrt L Z_L),
$$

where the $Z_m$ are independent standard circular complex Gaussians. Uniform integrability of the complex bath insertion follows from (5): choose $\eta>1$ with $\eta\sup_{m\ge2}a_m<1$. Its $L^\eta$ norm is bounded by the same product with coefficients $\eta a_m$ and the correspondingly scaled linear probe. The certified $0.21$ bound permits, for example, $\eta=2$.

For a finite bath this proves the Gaussian limit of (10). Equation (17) then removes its tail uniformly. Set

$$
C_\infty^{\mathrm b}=\prod_{m\ge2}(1-f_m)^{-1}\ne0.
$$

The full conclusion is

$$
\boxed{\mathscr B_N(u)\longrightarrow C_\infty^{\mathrm b}e^u}
\tag{18}
$$

locally uniformly on the entire $u$ plane. Equivalently, the complex first-trace measures converge weakly to

$$
\nu_\infty(dw)=C_\infty^{\mathrm b}\,\pi^{-1}e^{-|w|^2}\,d^2w.
$$

The Gaussian weighted-variation bound (8) makes the exponential insertion uniformly integrable on every compact subset of $\operatorname{Re}z<1$. Hence

$$
\boxed{Z_N(z)\longrightarrow\frac{C_\infty^{\mathrm b}}{1-z}
\quad\text{locally uniformly for }\operatorname{Re}z<1.}
\tag{19}
$$

These convergence statements do not supply a quantitative window $|u|\to\infty$ with $N$, nor justify substituting (18) into the physical Laplace cycle when $\operatorname{Re}z>1$.

## Remaining nonlinear estimate

The complete higher-mode bath is now controlled in the actual full integral by (4), (8), (12), and (17). It has rank-uniform total variation, all first-trace Gaussian moments, Gaussian large-deviation upper tails, and a uniform analytic mode cutoff. No first-mode instability was removed by restricting the particle configuration, and no complex bath phase was discarded from the exact transforms.

The companion [Ward-current estimate](one-nome-first-mode-ward-tail-42.md) controls a logarithmically growing part of the physical Laplace cycle and retains its remaining signed tail explicitly. A separate [nonlinear first-trace bound](one-nome-first-trace-nonlinear-tail-42.md) proves that the original full-integral region $|p_1|\ge0.99N$ is exponentially negligible at the physical source. What remains is a signed estimate on the unbounded auxiliary-field tail and the intermediate macroscopic first-trace sector. Compact convergence (18), stable higher-mode real coefficients, and fixed-rank convergence of (14) do not themselves supply that estimate. The result isolates the full nonlinear obstruction in two real coordinates without claiming that the physical large-rank pressure has been determined.
