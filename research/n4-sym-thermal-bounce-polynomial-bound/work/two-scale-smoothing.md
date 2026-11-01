# Displacement and quantum smoothing

A polynomial smoothing width and a polynomial amplitude at the center do not, by themselves, imply the point bound in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). If finite coupling moves the center by more than the quantum width, the original classical point can lie in an exponentially amplified sector. This note makes that statement exact in a Gaussian integral. It is not a model identified with the full SYM correlator and does not refute the proposition.

## Gaussian family

For a positive parameter $g$ define

\[
I_g(w)=\int_0^\infty E^3
\exp\!\left[-\frac g2E^2-iwE\right]dE.
\tag{1}
\]

The integral is entire in $w$ for every $g>0$: on compact complex $w$ sets, Gaussian damping dominates every derivative of the integrand. The power $E^3$ is chosen to give a quartic classical pole. On compact subsets of $\operatorname{Im}w<0$, dominated convergence gives

\[
I_g(w)\longrightarrow\frac6{w^4}\qquad(g\downarrow0).
\tag{2}
\]

Indeed, $\operatorname{Re}(iw)>0$ there and $\int_0^\infty E^3e^{-iwE}dE=6/(iw)^4$. The center value and its natural width are

\[
I_g(0)=\frac2{g^2},\qquad w=O(\sqrt g).
\tag{3}
\]

Thus $g_N=N^{-2}$ gives a polynomial center value $2N^4$ and width $N^{-1}$. These are exact facts about (1), with no saddle approximation.

## Evaluation at a displaced point

Let a hypothetical string correction move the center below the original point, so that the old point has displacement $w=i\delta$ with $\delta>0$. Completing the square gives

\[
I_g(i\delta)=e^{\delta^2/(2g)}
\int_0^\infty E^3
\exp\!\left[-\frac g2\left(E-\frac\delta g\right)^2\right]dE.
\tag{4}
\]

When $\delta/\sqrt g\to\infty$, elementary Gaussian integration about $E=\delta/g$ yields

\[
I_g(i\delta)
=\sqrt{2\pi}\,\delta^3g^{-7/2}
e^{\delta^2/(2g)}
\left[1+\frac{3g}{\delta^2}+o\!\left(\frac g{\delta^2}\right)\right].
\tag{5}
\]

One can obtain this directly by setting $E=\delta/g+v/\sqrt g$ and extending the lower limit $v=-\delta/\sqrt g$ to $-\infty$. The omitted Gaussian tail is exponentially small relative to the displayed answer. No unknown saddle coefficient occurs in this example.

For $g_N=N^{-2}$ and $\delta_N=N^{-\alpha}$ with $0<\alpha<1$,

\[
\log I_{g_N}(i\delta_N)
=\frac12N^{2-2\alpha}+(7-3\alpha)\log N+O(1).
\tag{6}
\]

The growth exponent relative to $\log c_N\sim2\log N$ is therefore infinite. This happens although both scales are powers of rank and the exact value at the shifted center is only $O(c_N^2)$. For instance, the illustrative choices $\alpha=3/4$ and $\alpha=3/16$ produce exponential factors $e^{\sqrt N/2}$ and $e^{N^{13/8}/2}$, respectively. Neither displacement law has been established for the actual SYM bounce.

Direction is essential. At the opposite point $w=-i\delta$,

\[
0<I_g(-i\delta)
\leq\min\!\left\{\frac2{g^2},\frac6{\delta^4}\right\},
\tag{7}
\]

and for $\delta\gg\sqrt g$ it approaches $6/\delta^4$ with relative corrections $O(g/\delta^2)$. The same center shift magnitude can therefore yield either ordinary pole-like polynomial behavior or exponential amplification, depending on its complex direction and the chosen continuation.

## What an estimate would have to control

Within this Gaussian model, a sufficient condition to avoid the exponential factor on the amplifying axis is

\[
\frac{\delta_N^2}{g_N}=O(\log c_N),
\tag{8}
\]

together with polynomial bounds on the elementary prefactors. Alternatively, placing the evaluation point in the damped sector gives (7). A bound on the width alone gives neither condition.

The known calculations for problem 117 suggest a string-curvature onset at frequency $N^{3/16}$ and a gravitational fluctuation scale of order $N$. Those onset estimates do not prove a displacement of a singularity, a Gaussian response, or a Stokes-sector assignment. The point of (6) is that combining polynomial scales without those additional data is logically insufficient. A fixed-point estimate must control the response at the specified original point, not just at a rank-dependent peak center.

The same example explains why a perturbative expansion around the classical pole can miss the issue. Equation (2) fixes the limiting function on one open region. Its algebraic continuation is $6/w^4$, but analytic continuation of the exact family into the other region retains the exponential term in (5). Continuing the asymptotic expansion alone does not recover that term.

## Relation to recent self-force work

[Batra, arXiv:2610.22478v1](https://arxiv.org/html/2610.22478v1#S3) derives a Gaussian energy correction from the self-force of non-prompt real null rays and discusses its Stokes growth. That paper treats bulk-cone propagation at fixed momentum. Its section 5 expressly excludes the higher-dimensional singularity-reaching bounce from the controlled analysis because of high curvature. It therefore supplies motivation for studying the joint scales, not an amplitude bound for this task. In particular, replacing its fixed-momentum integral by the local quartic model (1) requires a separate momentum and continuation calculation.

The arXiv abstract for [the finite-rank baseline](https://arxiv.org/abs/2609.31309) was also checked on 2026-11-01: it still lists v2, revised 20 October. This limited literature check located no new version closing the rank-growth gap.

The useful missing information is now explicit: the actual center/displacement, the relevant Stokes multiplier or an integral bound on the exact selected cycle, and a remainder estimate uniform in the joint rank/coupling limit. The Gaussian example establishes the need for that information; it is not evidence that the actual SYM sequence lies in the amplifying sector.
