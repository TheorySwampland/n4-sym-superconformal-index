# Finite-rank triangular quantile configuration

Date: 2026-10-23. The exact triangular boundary-force theorem admits a regulator-preserving finite-rank discretization. Symmetric midpoint quantiles, tilted by \(N^{-1/3}\), have normalized force residual \(O(N^{-1/3}\log N)\) uniformly over all particles. Their complete physical pair action tends to the benchmark action, with every affine and periodic source mode retained.

This is an explicit approximate critical configuration at every sufficiently large integer rank. It is not an exact critical point, an existence theorem for a nearby one, a descending-cycle construction, or a lower bound on the signed index. The distinction is essential because the limiting profile has flat period-transfer directions. The new deductions await independent review.

## Configuration and statement

Keep the actual full pair factor \(W_\delta\), the period \(p=e^{-\beta-i\pi/5}\), \(\beta=\pi/\sqrt{15}\), and \(\delta_N=\beta/N^2\) from [the complex boundary-force theorem](finite-beta-triangular-boundary-force-26.md). Its additive logarithmic force is

\[
F_\delta(s)=\partial_s\log W_\delta(p^s).
\tag{1}
\]

Let \(T(s)=(1-|s|)_+\) and \(Q_T\) be its quantile function:

\[
Q_T(u)=
\begin{cases}
-1+\sqrt{2u},&0\le u\le1/2,\\
1-\sqrt{2(1-u)},&1/2\le u\le1.
\end{cases}
\tag{2}
\]

Define

\[
u_i=\frac{i-1/2}{N},\quad s_i=Q_T(u_i),\quad
r_i=e^{i\eta_N}s_i,\quad z_i=p^{r_i},\quad
\eta_N=N^{-1/3}.
\tag{3}
\]

Then \(s_{N+1-i}=-s_i\), including the central zero for odd rank. Thus \(\sum_i r_i=0\) and \(\prod_i z_i=1\) exactly. Distinct particles remain distinct, every internal vector zero is avoided for \(\eta_N>0\), and the fixed chiral strip of the boundary-force theorem contains every pair difference for large \(N\).

The normalized tilted force satisfies

\[
\boxed{
\max_{1\le i\le N}
\left|\frac1N\sum_{j\ne i}
e^{i\eta_N}F_{\delta_N}\bigl(e^{i\eta_N}(s_i-s_j)\bigr)\right|
\le C N^{-1/3}\log(N+1).
}
\tag{4}
\]

The unit scalar \(e^{i\eta_N}\) merely converts the force to the real quantile parameter; it does not change its absolute size. In independent trace-section coordinates, force differences obey the same estimate with at most twice the constant. Fugacity-only Cartan and Weyl factors have zero derivative in those coordinates.

## Quantile quadrature away from the diagonal

Let \(\mu_N=N^{-1}\sum_i\delta_{s_i}\) and \(d\mu=T(s)ds\). Coupling the midpoint of each quantile interval to that whole interval gives

\[
W_1(\mu_N,\mu)
\le\frac1N\sum_i\left[Q_T(i/N)-Q_T((i-1)/N)\right]
=\frac2N.
\tag{5}
\]

On a fixed complex neighborhood of the difference interval \([-2,2]\), subtract the five integer poles at \(0,\pm1,\pm2\). The remainder is holomorphic with uniform bounds for \(0\le\delta\le\beta/4\), by the actual chiral separation in the boundary-force note. Consequently

\[
e^{i\eta}F_\delta(e^{i\eta}s)=\frac2s+R_{\delta,\eta}(s),
\qquad
\|R_{\delta,\eta}'\|_{L^\infty([-2,2])}\le C\eta^{-2}.
\tag{6}
\]

Indeed the nonzero integer pole at \(k\) becomes \(2/(s-ke^{-i\eta})\), whose distance from the real line is comparable to \(|k|\eta\). The holomorphic remainder stays bounded. Oddness gives \(R_{\delta,\eta}(0)=0\). Equation (5) therefore proves, uniformly in \(i\),

\[
\left|\frac1N\sum_{j\ne i}R_{\delta,\eta}(s_i-s_j)
-\int R_{\delta,\eta}(s_i-y)T(y)\,dy\right|
\le\frac C{N\eta^2}.
\tag{7}
\]

The diagonal coincidence pole requires the separate estimate below. It cannot be included in the Lipschitz norm in (6).

## Uniform diagonal principal value

For \(x=s_i\), put \(a=T(x)>0\) and \(u_*=u_i\). Define the regularized quantile kernel

\[
R_x(u)=\frac1{x-Q_T(u)}+\frac a{u-u_*}.
\tag{8}
\]

At its removable singularity choose any bounded limiting value; for \(x=0\) its two one-sided values differ, and either value or zero can be used. We claim

\[
\|R_x\|_\infty+\operatorname{Var}(R_x)\le\frac C a.
\tag{9}
\]

For the supremum bound, let \(y=Q_T(u)\) and let \(\bar T\) be the mean of \(T\) on the segment between \(x,y\). Then \(u-u_*=(y-x)\bar T\), while the concavity and unit Lipschitz constant of the triangle give \(\bar T\ge T(x)/2=a/2\) and \(|\bar T-a|\le|y-x|/2\). Substitution into (8) gives \(|R_x|\le1/a\).

The variation estimate is elementary but useful near the outermost particles. By reflection suppose \(x=a-1\le0\). On the left half, put \(b=1+y\); then

\[
R_x=-\frac1{a+b},\qquad 0\le b\le1.
\tag{10}
\]

This is monotone with variation at most \(1/a\). On the right half, put \(b=1-y\); then

\[
R_x=-\frac1{2-a-b}+\frac{2a}{2-a^2-b^2}.
\tag{11}
\]

For \(a<1\), the denominators are nonzero on that half. Its derivative has numerator

\[
4ab(2-a-b)^2-(2-a^2-b^2)^2,
\]

a polynomial of degree at most four in \(b\). There are therefore at most five monotonicity intervals. The already established supremum bound proves variation at most \(10/a\) there. At \(a=1\), the two rational pieces have finite limits and a jump of size one at the center; the same bound follows directly. This proves (9), including the center and the outermost quantiles.

Midpoint quadrature for a bounded-variation function has error at most its variation divided by \(N\). Omitting its value at \(u_*=u_i\) adds at most \(C/(Na)\). The singular part in (8) can be summed exactly. With harmonic numbers \(H_m\), its discrete-minus-continuum difference is

\[
a\left[H_{i-1}-H_{N-i}
-\log\frac{i-1/2}{N-i+1/2}\right].
\tag{12}
\]

The elementary harmonic-integral estimate bounds its absolute value by \(Ca(i^{-1}+(N-i+1)^{-1})\). The triangle quantiles satisfy

\[
N^{-1/2}\le a\le
\sqrt{\frac{2\min(i,N-i+1)}N}.
\tag{13}
\]

Combining (9), (12), and (13) gives the uniform principal-value estimate

\[
\boxed{
\max_i\left|
\frac1N\sum_{j\ne i}\frac1{s_i-s_j}
-\operatorname{PV}\int\frac{T(y)}{s_i-y}\,dy
\right|\le C N^{-1/2}.
}
\tag{14}
\]

No minimum-density hypothesis independent of rank was used. The vanishing density at the two outer edges is exactly why the uniform bound here is weaker than an interior quadrature estimate.

## Force convergence at the original regulator

The continuum boundary theorem proves

\[
\sup_{|s|\le1}\left|
\operatorname{PV}\int T(y)e^{i\eta}
F_{\delta_N}(e^{i\eta}(s-y))\,dy
\right|\le C\eta\log(1/\eta).
\tag{15}
\]

Together (7), (14), and (15) give the more general estimate

\[
\boxed{
\max_i\left|\frac1N\sum_{j\ne i}
e^{i\eta}F_{\delta_N}(e^{i\eta}(s_i-s_j))\right|
\le C\left[\eta\log(1/\eta)+N^{-1/2}+\frac1{N\eta^2}\right].
}
\tag{16}
\]

Any \(\eta_N\downarrow0\) with \(N\eta_N^2\to\infty\) supplies a vanishing normalized residual. The choice (3) balances the two tilt-dependent powers and proves (4). This explicitly retains the regulator \(\delta_N\), rather than taking a zero-regulator continuum limit first.

## Exact boundary action

Use the coherent even logarithmic boundary value \(K_{\delta,+}\) of the boundary-force note, normalized by the exact pair identity in [the affine pair form](finite-beta-affine-pair-normal-form.md). In that notation,

\[
\begin{split}
K_{\delta,+}(s)={}&2S_\delta-\frac{i\pi}{6}+i\pi s^2
+s h_\delta(e^{2\pi is})+v_\delta(e^{2\pi is})\\
&+2\log|2\sin\pi s|-2\pi i\lfloor|s|\rfloor,
\qquad
S_\delta=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\tau^2}.
\end{split}
\tag{17}
\]

All logarithmic singularities are integrable against \(T*T\). The integer Fourier transform of the triangle and its first derivative vanish:

\[
\int T(s)e^{2\pi ims}\,ds=0,\qquad
\int sT(s)e^{2\pi ims}\,ds=0\qquad(m\in\mathbb Z\setminus\{0\}).
\tag{18}
\]

Normal convergence of the complete modular source allows termwise integration. Equation (18) makes both the periodic and affine source averages in (17) vanish. The triangle folded modulo one is uniform, so the sine-logarithm average is zero. Also

\[
\iint(s-y)^2T(s)T(y)\,ds\,dy=\frac13,
\qquad
\iint\lfloor|s-y|\rfloor T(s)T(y)\,ds\,dy=\frac1{12}.
\tag{19}
\]

The scalar, Gaussian, and seam terms therefore combine exactly to

\[
\boxed{
\frac12\iint K_{\delta,+}(s-y)T(s)T(y)\,ds\,dy=S_\delta.
}
\tag{20}
\]

This is the complete regulated boundary action, not the action of a source truncation. Its real part at \(\delta=0\) is \(\pi\sqrt{15}/10=3\beta/2\), the proposed finite-benchmark canonical pressure.

## Discrete action convergence

Let \(K_{\delta,\eta}\) be the even tilted logarithm, continued from small positive differences along the positive tilt and normalized by the same affine scalar as (17). It has boundary value \(K_{\delta,+}\). Define its diagonal-removed empirical action by

\[
\mathcal A_{N,\eta}=\frac1{N^2}\sum_{i<j}
K_{\delta_N,\eta}(s_i-s_j).
\tag{21}
\]

Subtract \(2\log|s|\) from the kernel. Its derivative on the real difference interval is bounded by \(C/\eta\), and its removable value at zero is uniformly bounded. Equation (5) gives quadrature error \(O((N\eta)^{-1}+N^{-1})\) for this remainder.

For the diagonal logarithm, truncate at distance \(a_N=N^{-1/2}\). The truncated kernel has Lipschitz constant \(a_N^{-1}\), so its quadrature error is \(O((Na_N)^{-1})\). The continuum truncation error is \(O(a_N)\), since \(T\le1\). For the empirical error use the exact spacing bound \(|s_i-s_j|\ge|i-j|/N\), which follows from \(T\le1\). Summing \(\log(Na_N/|i-j|)\) over the pairs with \(|i-j|\le Na_N\) gives \(O(a_N+N^{-1}\log N)\), including the removed diagonal. Thus the diagonal logarithm contributes only \(O(N^{-1/2}+N^{-1}\log N)\).

Finally, the difference between the continuum tilted logarithm and its boundary value has integrated size \(O(\eta\log(1/\eta))\), uniformly in the regulator. This follows by separating the finitely many logarithmic integer factors, integrating their elementary one-sided logarithm differences, and using the uniform holomorphic remainder. Hence

\[
\boxed{
|\mathcal A_{N,\eta}-S_{\delta_N}|
\le C\left[
\eta\log(1/\eta)+N^{-1/2}+\frac{\log(N+1)}N+\frac1{N\eta}
\right].
}
\tag{22}
\]

In particular \(\mathcal A_{N,\eta_N}\to S_0\) with the choice (3). The original Cartan factors, fixed-coordinate trace Jacobian, Weyl factor, and single abelian normalization contribute \(O(N\log N)\) to the logarithm at these fugacities and do not change this quadratic-scale pointwise limit. This assertion concerns the density at the displayed configurations; no volume or integrated lower bound is inferred.

## Remaining connection

The configuration provides the full physical action and a vanishing normalized finite-rank force under one explicit hierarchy of tilt and rank. It still does not yield a true nearby stationary point: the limiting linearized problem has period-transfer directions, and no uniformly invertible finite-rank Newton operator has been proved. Nor does the configuration identify the deformation of the original compact gauge cycle through it. Contour incidence, local integrated normalization, competing configurations, and signed cancellation remain the next obligations before any pressure or coefficient-window conclusion.

The [quantile calculation](finite_beta_triangular_quantile.py) and [retained data](finite_beta_triangular_quantile.json) evaluate these explicit configurations at ranks 64, 128, 256, and 512, without solving a stationary equation. The maximum normalized force decreases from approximately \(1.055\) to \(0.624\), while the complex action error decreases from \(0.0610\) to \(0.01125\). These are floating-point diagnostics of a slowly converging analytic construction, not interval certificates. The program retains 24 modular modes and records geometric upper bounds for the omitted mode tails using the explicit coefficients of the affine pair form; the analytic theorem above retains the entire source.
