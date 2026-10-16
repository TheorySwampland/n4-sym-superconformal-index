# Complex instanton layer

This record continues [the full-kernel investigation](instanton.md). It does not establish a contributing large-rank saddle or an index counterexample. Its main new result is a scalar complex-gap equation with an explicit kernel, together with a precise obstruction to obtaining its solution by an ordinary limit of the standard truncated moment series.

## Scalar reduction

Put \(\xi=-e^{-\beta}\), initially with real \(\beta>0\), and use the Fourier convention \(\widehat f(k)=\int_{\mathbb R}e^{-iks}f(s)\,ds\). Write the two matched local profiles as

\[
\rho(\beta s)=\frac1\pi+\beta v_0(s)+o(\beta),
\qquad
\rho(\pi+\beta s)=\beta v_\pi(s)+o(\beta),
\]

with \(v_0(s)\sim-|s|/\pi^2\) and \(v_\pi(s)\sim|s|/\pi^2\) along the outer matching rays. Existence of these expansions for an actual saddle, their complex continuation, and the limiting support remain assumptions. The full kernel, without a mode cutoff, determines the following necessary leading equations under these assumptions.

Let

\[
b_e(k)=\frac{2\sinh^3 k}{\sinh^2(3k/2)},\qquad
b_o(k)=\frac{2\sinh^3 k}{\cosh^2(3k/2)}
\quad(k>0).
\]

The two-by-two convolution symbol is

\[
\frac\pi{|k|}
\begin{pmatrix}b_e+b_o&b_e-b_o\\b_e-b_o&b_e+b_o\end{pmatrix}.
\]

The center is occupied, so its stationarity equation can be solved exactly:

\[
v_0=-P*v_\pi,
\qquad
P(s)=\frac16\operatorname{sech}\frac{\pi s}{6},
\qquad
\widehat P(k)=\operatorname{sech}(3k).
\]

Consequently the endpoint profile must satisfy the single equation

\[
K_{\rm eff}*v_\pi=0
\quad\text{on the occupied endpoint rays},
\qquad
\boxed{\widehat K_{\rm eff}(k)=
\frac{8\pi\sinh^3 k}{k\cosh3k}.}
\]

The quotient is even, equals \(8\pi k^2+O(k^4)\) at zero, and is asymptotic to \(2\pi/|k|\) at infinity. The reduction retains the short-distance logarithmic repulsion. It cannot be replaced uniformly by its low-frequency differential approximation. For real \(s>0\), an explicit inverse transform is

\[
K_{\rm eff}(s)=-2\log\tanh\frac{\pi s}{12}
+3\log\frac{\cosh(\pi s/6)-1/2}{\cosh(\pi s/6)+1/2},
\]

with even extension and meromorphic continuation of its derivative. The additive constant is fixed by decay at real infinity.

An equivalent formulation uses the gap potential \(w=K_{\rm eff}*v_\pi\), which vanishes on the occupied rays. The inverse kernel, interpreted as a finite-part distribution, is

\[
G(s)=\frac{s^2-8}{64}\operatorname{csch}^2\frac{\pi s}{2}
-\frac{s}{16\pi}\coth\frac{\pi s}{2}.
\]

For a specified complex empty gap \(\Gamma\), the remaining problem is

\[
\operatorname{FP}\int_\Gamma G(s-t)w(t)\,dt=-B\quad(s\in\Gamma),
\qquad
\int_\Gamma w(t)\,dt=-\frac{16}{\pi}.
\]

Here \(v_\pi=G*w+B\). The double zero of the symbol at zero permits affine homogeneous terms; reflection removes the odd term but leaves the constant \(B\). The first equation enforces zero density in the gap; the second matches its \(|s|/\pi^2\) slope, since \(G(s)\sim-|s|/(16\pi)\). The value of \(B\) depends on the outer correction of order \(\beta\), which convergence to the leading triangle does not determine. The support and integration path must likewise be fixed consistently with the outer density. This is a concrete complex free-boundary problem, not a solved saddle. The derivation, the precise distributional convention, and a factorization of the symbol are in [complex-layer-symbol.md](complex-layer-symbol.md).

## Complex branch

The formal black-hole thermodynamic function \(F_{\rm BH}(\beta)=4\beta^3/(3\beta-i\pi)^2\) has an exact real-charge parametrization

\[
\kappa=3z^2(z-1),\qquad
\beta_{\rm BH}=\frac{\pi}{3z-2}
\left[\sqrt{\frac{z-1}{3z+1}}+i(z-1)\right],\qquad z>1.
\]

With \(b=\pi\sqrt{\kappa/12}\), this gives \(\beta_{\rm BH}=b+4ib^2/\pi+O(b^3)\). This identifies the formal complex branch and its conjugate. The untruncated leading result \(F=-4\beta^3/\pi^2+o(\beta^3)\) does not determine the displayed imaginary correction by itself.

There is also an analytic extension of the finite-cutoff instability beyond the first three cutoffs. Put \(M=\lceil p/2\rceil\), \(S=\sum_{n\le p,\ n\text{ odd}}n^{-2}\), and \(b=\sqrt{2S\kappa/3}\). For every fixed \(p\), the standard algebraic small-charge branch has

\[
\operatorname{Re}\mathcal A_\pi
\sim-\frac{4\,2^{1/4}M^{1/4}}{3S}\,b^{9/4}<0.
\]

This follows from the next free-energy term, the real-charge condition, and the local square-root spectral curve. The coefficient grows as \(p^{1/4}\); matching \(p\sim b^{-1}\) changes the scale to \(b^2\). It is consequently a fixed-cutoff theorem, not a uniform sign for the full model. The full derivation and an exact \(p=1\) calculation are in [complex-endpoint.md](complex-endpoint.md).

## Endpoint obstruction

The following obstruction is independent of solving the layer equation. Let a regular reflection-symmetric one-cut solution have endpoints \(\pm\theta_0\), with \(\theta_0=a+ih\), \(h>0\), and a nonzero square-root density coefficient at each endpoint. Assume the upper endpoint controls the exponential growth of the cosine moments. Standard endpoint integration then gives

\[
\rho_n\sim Cn^{-3/2}e^{-in\theta_0},\qquad C\ne0.
\]

Likewise, the large-degree Legendre asymptotic gives

\[
P_{n-1}(\cos\theta_0)-P_n(\cos\theta_0)
\sim C'n^{-1/2}e^{-in\theta_0},\qquad C'\ne0.
\]

For the exact equal-fugacity letter sequence,

\[
f_n=3e^{-2n\beta}+O(e^{-3n\operatorname{Re}\beta}),
\]

where the remainder statement concerns absolute magnitude at fixed \(\operatorname{Re}\beta>0\). Thus the terms of the usual endpoint normalization series have the asymptotic form

\[
f_n\bigl(P_{n-1}(\cos\theta_0)-P_n(\cos\theta_0)\bigr)\rho_n
\sim C''n^{-2}e^{-2n(\beta+i\theta_0)}.
\]

In particular, if \(h>\operatorname{Re}\beta\), its terms do not tend to zero. The ordinary infinite moment series cannot represent that regular one-cut solution. This is a convergence obstruction, not a proof that meromorphic continuation or a different contour is impossible.

The condition has a direct interpretation in the exact interaction. Its elliptic-gamma pair factor has a cubic matter pole when the angular difference is \(2i\beta\), and the reflected pole at \(-2i\beta\). The endpoint pair reaches this first pole at

\[
\theta_0=\pi+i\beta,
\qquad
\delta:=\pi-\theta_0=-i\beta,
\qquad
t_*:=\sin^2\frac{\theta_0}{2}=\cosh^2\frac\beta2.
\]

At this point the displayed normalization tail is proportional to \(\sum n^{-2}\); its derivative with respect to the endpoint has a logarithmic singularity. Therefore even convergence of the normalization itself at the boundary would not provide the analytic neighborhood needed for a routine implicit-function argument.

The reduced kernel makes the changed local behavior explicit. At a hypothetical touching pair \(s=\pm i\), assume inversion-related outgoing rays and equal leading density amplitudes \(v_\pi(i+u)\sim c u^\alpha\), \(v_\pi(-i-u)\sim c u^\alpha\). The kernel force has coefficient \(-2/(s-t)\) on the same ray and \(+3/(s-t-2i)\) across the pair. Its nonanalytic leading force is therefore

\[
-2\operatorname{PV}\int_0^\infty\frac{u^\alpha}{z-u}\,du
+3\operatorname{FP}\int_0^\infty\frac{u^\alpha}{z+u}\,du
=-\pi\frac{2\cos(\pi\alpha)+3}{\sin(\pi\alpha)}z^\alpha.
\]

Cancellation requires \(\cos(\pi\alpha)=-3/2\). In particular, a generic square-root endpoint cannot survive this collision. The simplest vanishing exponents are

\[
\alpha=1\pm\frac{i}{\pi}\operatorname{arcosh}\frac32.
\]

This is a conditional local indicial calculation, not an existence result for a touching saddle. It does identify the endpoint problem that a continued full-kernel solution would have to address; analytic force terms and the contour still require global matching.

This obstruction applies directly to the standard fixed-cutoff small-charge branch. With cutoff \(p\), \(M=\lceil p/2\rceil\), that branch has

\[
t-1\sim i\sqrt{\frac2M}\,\beta^{3/2},
\qquad
\delta\sim2\left(\frac2M\right)^{1/4}e^{-i\pi/4}\beta^{3/4}.
\]

In the regime \(p\beta\ll1\) where the fixed-cutoff expansion is uniform, \(-\operatorname{Im}\delta/\beta\) is of order \((p\beta)^{-1/4}\gg1\). Its endpoints therefore lie outside the ordinary full-kernel Fourier convergence strip. Matching \(p\asymp\beta^{-1}\) suggests \(\delta=O(\beta)\), but does not determine the limiting constant or justify exchanging the limits. The exact cutoff formula comes from [Choi, Jeong, and Kim, §5.1](https://arxiv.org/html/2103.01401v3#S5.SS1); the convergence argument above is a separate calculation.

## Computation

[complex_saddle.py](complex_saddle.py) follows the standard algebraic endpoint root through a specified sequence of integer cutoffs, using the exact letter coefficients and the finite-cutoff Legendre moment matrix. It does not assume that this root has a physical density contour. It also does not certify the truncation error, since the convergence obstruction applies to the observed roots.

The retained [result](complex_saddle_result.json) includes the root residual and the condition number of the normalized moment matrix. Representative values are

| \(\beta\) | Cutoff \(p\) | \(\delta/\beta\) | Equation residual |
| --- | ---: | --- | ---: |
| \(0.2\) | 8 | \(1.11938-1.67909i\) | \(7.8\times10^{-14}\) |
| \(0.2\) | 32 | \(0.33886-1.22776i\) | \(4.5\times10^{-13}\) |
| \(0.2\) | 64 | \(0.17163-1.11721i\) | \(3.8\times10^{-11}\) |
| \(0.2+0.05i\) | 8 | \(0.97651-1.85958i\) | \(1.5\times10^{-15}\) |
| \(0.2+0.05i\) | 32 | \(0.26878-1.29483i\) | \(1.3\times10^{-13}\) |
| \(0.2+0.05i\) | 64 | \(0.13427-1.15084i\) | \(2.6\times10^{-11}\) |

These sequences suggest approach to \(\delta/\beta=-i\), precisely the first matter-pole boundary. They do not prove that limit. At cutoff 64 the normalized matrix condition number is about \(3\times10^9\) for the two displayed fugacities. Small equation residuals therefore cannot certify accurate infinite-cutoff endpoints. The positive real ray remains canonically confined, as proved in the preceding record; the complex data are nearby algebraic branches, not an assertion that a black-hole saddle contributes on that real ray.

From the research-unit directory, the retained run parameters are reproduced by

```sh
uv run --with numpy --with scipy work/complex_saddle.py --beta 0.2 --steps 1,2,4,8,16,24,32,40,48,56,64
uv run --with numpy --with scipy work/complex_saddle.py --beta 0.2+0.05j --steps 1,2,4,8,16,24,32,40,48,56,64
uv run --with numpy --with scipy work/complex_saddle.py --beta 0.1+0.0125j --steps 1,2,4,8,16,24,32,40,48,56,64
```

Each command prints the individual rows and then its complete run object. The retained JSON collects those three objects under its `run` field. Numerical residuals and last digits can vary with the linear-algebra library.

## Consequence

The two-profile ambiguity has been reduced to a scalar complex-gap problem. The calculation also identifies a more specific obstruction than an uncontrolled high-mode tail: the familiar standard truncation branch lies outside the full moment-series convergence domain and appears to accumulate at an actual matter singularity. A successful next calculation should solve the finite-gap equation with its meromorphic kernel and determine the allowed contour and endpoint behavior there. Merely increasing the Fourier cutoff, retaining a square-root endpoint ansatz, and comparing a few low moments would not supply that control.

The connection to the requested entropy still requires a contributing full saddle, independent four-charge stationarity, and local signed-coefficient estimates. None is supplied by the reduction or the numerical trend.
