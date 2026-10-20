# Auxiliary contour variation at the benchmark

Date: 2026-10-20. The exact first-mode Gaussian transform cannot improve the real-gauge total variation if absolute values are taken before the remaining gauge integration. This holds for every admissible scalar contour, including nonlinear contours. For straight rays the best such majorant agrees with the original gauge total variation up to a bounded factor. A direct product-density argument also extends the three-mode witness to the balanced rank-dependent regulator: its rate is at least $1.42657067370515$, exceeding the proposed pressure by more than $0.20983707091306$. The excess persists inside the already isolated compact scalar interval.

This is an obstruction to a specified estimation method, not a lower bound for the signed index. It directs the conditional-kernel investigation toward cancellation inside the gauge integral, or joint phase information beyond total variation.

## Exact scalar identity

Use the full physical benchmark and the signed measure $d\mathsf M_{N,\delta}$ of [finite-beta-stable-remainder.md](finite-beta-stable-remainder.md), with every higher-mode coupling set to its physical value. Put $g=g_1(\delta)$ and $R(U)=|\operatorname{Tr}U|$. The measure is invariant under common rotation of the eigenvalues. Averaging that rotation before integrating gives

$$
\mathcal H_{N,\delta}(w)
=\int I_0(2\sqrt w\,R(U))\,d\mathsf M_{N,\delta}(U).
\tag{1}
$$

Here $I_0(2\sqrt w\,R)=\sum_{k\ge0}w^kR^{2k}/(k!)^2$ is entire in $w$, so its notation has no branch ambiguity. For every real $R\ge0$ and complex $g$,

$$
\int_0^\infty e^{-x}I_0(2\sqrt{gx}\,R)\,dx=e^{gR^2}.
\tag{2}
$$

Absolute convergence follows from $|I_0(2\sqrt{gx}\,R)|\le e^{2\sqrt{|g|x}R}$. Termwise integration proves (2). It remains valid along any contour $\Gamma$ from zero to infinity for which deformation is valid and the absolute integral converges; fixed rays of angle $|\phi|<\pi/2$ are included.

Define the original gauge total variation

$$
Z^{\rm abs}_{N,\delta}
=\int e^{\operatorname{Re}g\,R(U)^2}\,|d\mathsf M_{N,\delta}(U)|
=\int_{U(N)}\exp\left[\sum_{m\ge1}
\frac{\operatorname{Re}f_m(\delta)}m|\operatorname{Tr}U^m|^2\right]dU.
\tag{3}
$$

For any such contour, Tonelli and the triangle inequality applied to (2) give

$$
\boxed{
\int |d\mathsf M_{N,\delta}(U)|
\int_\Gamma |e^{-z}I_0(2\sqrt{gz}\,R(U))|\,|dz|
\ \ge Z^{\rm abs}_{N,\delta}.}
\tag{4}
$$

An infinite left side also satisfies the inequality. The same argument permits a measurable gauge-dependent choice of admissible contour whenever its integrals are well defined. Replacing the Bessel modulus by a larger positive estimate cannot remove (4). The statement does not apply to $\int_\Gamma |e^{-z}\mathcal H(gz)|\,|dz|$, because that expression retains cancellation in (1).

## Optimal straight-ray majorant

The Bessel angular integral gives the more explicit bound

$$
|I_0(2\sqrt{ge^{i\phi}x}\,R)|
\le I_0(2\chi_\phi\sqrt{x}\,R),\qquad
\chi_\phi=|\operatorname{Re}\sqrt{ge^{i\phi}}|.
\tag{5}
$$

After using (5) and taking the gauge variation, the complete ray majorant is exactly

$$
\begin{aligned}
\mathcal V_\phi
&=\int_0^\infty e^{-x\cos\phi}
\int I_0(2\chi_\phi\sqrt{x}\,R)\,|d\mathsf M|\,dx\\
&=\frac1{\cos\phi}\int
e^{c_\phi R^2}\,|d\mathsf M|,\\
c_\phi&=\frac{|g|+\operatorname{Re}(ge^{i\phi})}{2\cos\phi}.
\end{aligned}
\tag{6}
$$

Write $g=a+ib$, with $a>0$, as holds near the physical benchmark. Then

$$
c_\phi-a
=\frac{|g|-a\cos\phi-b\sin\phi}{2\cos\phi}\ge0.
\tag{7}
$$

Equality holds at $\phi_* =\arg g\in(-\pi/2,\pi/2)$. Consequently, at every finite rank,

$$
\boxed{
Z^{\rm abs}_{N,\delta}
\le\inf_{|\phi|<\pi/2}\mathcal V_\phi
\le\mathcal V_{\phi_*}
=\frac{|g|}{\operatorname{Re}g}Z^{\rm abs}_{N,\delta}.}
\tag{8}
$$

The prefactor is bounded as $\delta\downarrow0$. Thus optimization over all rays, even with rank-dependent angles, has exactly the same upper and lower exponential rates as the original gauge variation. The optimal complex rotation recovers the real part of the original coupling, but cannot produce any additional cancellation gain.

## Balanced-regulator lower bound

Use the probability density from [root-entropy.md](root-entropy.md), now written relative to normalized angular measure $dH=d\theta/(2\pi)$:

$$
w(\theta)=\frac25(1+\cos\theta)^3,
\qquad 0\le w\le\frac{16}5.
\tag{9}
$$

Its positive Fourier moments are $\nu_1=3/4$, $\nu_2=3/10$, $\nu_3=1/20$, and $\nu_m=0$ for $m\ge4$. Set

$$
D_\delta=\sum_{m\ge1}\frac{\operatorname{Re}f_m(\delta)}m,
\qquad
E_\delta=\sum_{m=1}^3
\frac{\operatorname{Re}(f_m(\delta)-1)}m|\nu_m|^2.
\tag{10}
$$

At every $\delta>0$, the source series converges absolutely. The expectation under $\nu^{\otimes N}$ is

$$
\mathbb E_\nu|P_m|^2=N+N(N-1)|\nu_m|^2,
\qquad
\mathbb E_\nu\log|\Delta|^2
=-N(N-1)\sum_{m=1}^3\frac{|\nu_m|^2}m.
\tag{11}
$$

The second identity follows from the integrable Fourier series for $\log|1-e^{i\theta}|$; it can equivalently be obtained by an Abel limit. Gibbs' variational inequality on the flat angular product measure, including the exact Weyl factor, now gives the finite-rank bound

$$
\boxed{
\log Z^{\rm abs}_{N,\delta}
\ge N(N-1)E_\delta+ND_\delta
-N\log(16/5)-\log N!.}
\tag{12}
$$

The zero of $w$ and the collision zeros of the Vandermonde have integrable logarithms, so the usual truncation argument justifies Gibbs' inequality. No separation of eigenvalues from approaching scalar poles is required.

On the balanced path $t_\delta=\zeta e^{-\delta}$, $v_\delta=p\zeta^2e^{\delta/2}$, the regular source converges normally and

$$
D_\delta=\operatorname{Re}\left[-\log(1-t_\delta)
+\sum_{m\ge1}\frac{g_m(\delta)}m\right]=O(1).
\tag{13}
$$

Furthermore $E_\delta\to E_*$, with the same certified value as in root-entropy.md,

$$
1.42657067370515<E_*<1.42657067370517,
\qquad E_*-P_*>0.20983707091306,
\quad P_*=\frac{3\pi}{2\sqrt{15}}.
\tag{14}
$$

Equation (12) therefore proves, for every positive sequence $\delta_N\to0$,

$$
\boxed{\liminf_{N\to\infty}N^{-2}\log Z^{\rm abs}_{N,\delta_N}\ge E_*.}
\tag{15}
$$

In particular it covers $\delta_N=\beta_*/N^2$, rather than only the iterated fixed-regulator limit. The three-mode certificate already recorded in root-entropy.md applies because the limiting fugacities are identical; no new numerical assertion is needed.

## Excess in the compact scalar interval

On the original Gaussian ray define the positive joint majorant restricted to the retained interval,

$$
\mathcal V_N^{\rm mid}
=\int_{N^2/4}^{16N^2}e^{-x}
\int I_0(2\chi_{\delta_N}\sqrt{x}\,R(U))
\,|d\mathsf M_{N,\delta_N}(U)|\,dx,
\qquad \chi_\delta=|\operatorname{Re}\sqrt{g_1(\delta)}|.
\tag{16}
$$

The Haar regularization and negative first-mode square used to prove (19) of finite-beta-stable-remainder.md also bound the positive integrand in (16), before gauge integration. Their complementary-region estimates hence give

$$
0\le\mathcal V_0-\mathcal V_N^{\rm mid}
\le\mathcal B_{N,\delta_N}
\left[\frac{N^2}4e^{0.96N^2}+\frac{40}{21}e^{-1.49N^2}\right],
\qquad\log\mathcal B_{N,\delta_N}=O(N\log N).
\tag{17}
$$

For clarity, the bound follows pointwise from $I_0(LR)\le e^{LR}$ and the exponent
$-r^2+\max_{0\le u\le1}\{3.8ru-0.69u^2\}$, with $x=N^2r^2$. This is at most $0.96$ for $r\le1/2$ and at most $-1.49-(21/40)(r^2-16)$ for $r\ge4$.

Since $\mathcal V_0\ge Z^{\rm abs}$ and $E_*>0.96$, (15)--(17) imply

$$
\boxed{\liminf_NN^{-2}\log\mathcal V_N^{\rm mid}\ge E_*.}
\tag{18}
$$

Thus the compact conditional problem still contains an exponential total-variation excess. If its signed integral $\mathfrak J_N$ has limsup rate at most $P_*$, its ratio to the positive joint majorant necessarily obeys

$$
\limsup_NN^{-2}\log
\frac{|\mathfrak J_N|}{\mathcal V_N^{\rm mid}}
\le P_*-E_*<-0.20983707091306.
\tag{19}
$$

The antecedent is unproved. Neither (19) nor the obstruction to contour variation determines the benchmark coefficient rate. A sharp asymptotic of the already integrated conditional function, retaining its complex phase, remains a viable route.
