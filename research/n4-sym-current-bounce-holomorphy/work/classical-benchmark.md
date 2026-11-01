# Exact classical current benchmark

The supplied infinite-coupling spectral response has a normally convergent meromorphic expansion with a third-order pole at the prescribed bounce \(z_b=1/2+i\). With the vacuum normalization in the problem and the Fourier convention below, its principal part is \(i\pi^2/[6(z-z_b)^3]\). The remainder after isolating the first thermal and bounce terms is holomorphic throughout \(|\operatorname{Im}z|<3/2\), which contains every prescribed corridor. These are exact classical results; the final section states an additional spectral hypothesis that would produce a finite-coupling obstruction, without asserting that SYM satisfies it.

## Source and convention

The authoritative observable, current normalization, and domain are fixed in the [problem statement](../input/116-planar-n4-current-bounce-holomorphy.md). The classical spectral formula is [A thermal product formula, section 9.2](../input/arxiv-2304.12339v2/source/submission.tex), equation labelled `rcurrentswightman` (Eq. (111) in the cited version). Its dimensional convention is \(\beta=2\pi\). The exact time-domain representation in [Bouncing off a stringy singularity, section 2.1](../input/arxiv-2511.09616v1/source/draft.tex), equations labelled `cspecial` and `eq:geng12k` (Eqs. (18)–(19)), uses \(\beta=2\sqrt{2}\pi\). The derivation below instead uses the problem's dimensionless variables \(z=t/\beta\) and \(\nu=\beta\omega\), retaining an explicit Fourier normalization:

\[
C_\infty(z)=\int_{\mathbb R}\frac{d\nu}{2\pi}\,e^{-i\nu z}f_\infty(\nu),
\qquad
f_\infty(\nu)=A\frac{\nu^2}{\cosh(\nu/2)-\cos(\nu/2)}.
\]

Initially this integral defines the response on \(S=\{|\operatorname{Im}z|<1/2\}\). The value at \(\nu=0\) is the continuous limit \(4A\). The meromorphic expansion and bounds below are direct derivations from this exact spectral formula, rather than an inference from asymptotic QNM spacing.

## Vacuum normalization

For the normalized spatial current, the vacuum Euclidean spatial integral at positive Euclidean time \(\tau\) is

\[
\begin{aligned}
V(\tau)
&=\int_{\mathbb R^3}d^3x\left[\frac{1}{(r^2+\tau^2)^3}
-\frac{2x_1^2}{(r^2+\tau^2)^4}\right],\\
I_p(\tau)
&:=\int_{\mathbb R^3}\frac{d^3x}{(r^2+\tau^2)^p}
=\pi^{3/2}\frac{\Gamma(p-3/2)}{\Gamma(p)}\tau^{3-2p},\\
I_3(\tau)&=\frac{\pi^2}{4\tau^3},
\qquad I_4(\tau)=\frac{\pi^2}{8\tau^5},\\
V(\tau)
&=I_3-\frac23(I_3-\tau^2I_4)
=\frac{\pi^2}{6\tau^3}.
\end{aligned}
\]

Rotational symmetry gives \(\int x_1^2h(r^2)=\frac13\int r^2h(r^2)\). A spatial current component has no additional factor of \(i\) under Wick rotation. For the problem's shifted Lorentzian argument, the Euclidean time is

\[
\tau=i\bigl(\beta z-i\beta/2\bigr)
=\beta(1/2+iz).
\]

Consequently the vacuum contribution fixes the leading ordinary thermal singularity to

\[
\beta^3V(\tau)=\frac{\pi^2}{6(1/2+iz)^3}
=\frac{i\pi^2}{6(z-i/2)^3}.
\]

Matching this identity-OPE coefficient to the supplied classical response fixes \(A\). Indeed, its positive-frequency leading tail is \(2A\nu^2e^{-\nu/2}\), whose transform contributes

\[
\frac{2A}{\pi(1/2+iz)^3}.
\]

Thus, for the stated current and Fourier normalization,

\[
\boxed{A=\frac{\pi^3}{12}.}
\]

This matching uses the vacuum short-distance normalization of the benchmark; no finite-temperature or frequency-dependent rescaling is made. Separated-point vacuum contact terms do not alter the coefficient.

## Meromorphic expansion

For \(\nu>0\), factor the denominator as

\[
\frac{1}{\cosh(\nu/2)-\cos(\nu/2)}
=\frac{2e^{-\nu/2}}
{(1-e^{-(1-i)\nu/2})(1-e^{-(1+i)\nu/2})}
=2\sum_{m,n\geq0}e^{-a_{mn}\nu},
\]

where

\[
a_{mn}=\frac{m+n+1-i(m-n)}2.
\]

Evenness of the spectral response and \(\int_0^\infty\nu^2e^{-s\nu}d\nu=2s^{-3}\) yield

\[
\boxed{
C_\infty(z)=\frac{2A}{\pi}\sum_{m,n\geq0}
\left[\frac{1}{(a_{mn}+iz)^3}+\frac{1}{(a_{mn}-iz)^3}\right]
=\frac{\pi^2}{6}\sum_{m,n\geq0}
\left[\frac{1}{(a_{mn}+iz)^3}+\frac{1}{(a_{mn}-iz)^3}\right].
}
\]

To justify the exchange on a compact subset of \(S\), choose \(h<1/2\) with \(|\operatorname{Im}z|\leq h\). The absolute integral of each term is bounded by a constant times \(((m+n+1)/2-h)^{-3}\). There are \(N+1\) terms with \(m+n=N\), so the summed bound is \(O(\sum_{N\geq1}N^{-2})\). This establishes absolute convergence of the integrated geometric series.

For continuation, take any compact set avoiding all displayed denominator zeros. For sufficiently large \(N=m+n\),

\[
|a_{mn}\pm iz|\geq\frac{N+1}{2}-|\operatorname{Im}z|.
\]

The same layer bound establishes normal convergence of the tail; the finite remainder is holomorphic away from its poles. The series therefore gives a meromorphic continuation to the full complex plane.

## Pole and prescribed corridor

The upper-half-plane poles are exactly

\[
z_{mn}=ia_{mn}=\frac{m-n}{2}+\frac{i(m+n+1)}2,
\qquad m,n\geq0,
\]

and the lower-half-plane poles are \(-z_{mn}\). The map \((m,n)\mapsto z_{mn}\) is injective; upper and lower lattices are disjoint. Every pole is third order. At an upper pole,

\[
a_{mn}+iz=i(z-z_{mn}),
\qquad
\operatorname{PP}_{z=z_{mn}}C_\infty(z)
=\frac{2iA}{\pi(z-z_{mn})^3}
=\frac{i\pi^2}{6(z-z_{mn})^3}.
\]

There is no second-order or first-order Laurent term: the single summand causing the pole is a pure third-order term, and every other summand is holomorphic nearby. At a lower pole the corresponding coefficient is \(-i\pi^2/6\).

The first upper poles are \(i/2\) and \(\pm1/2+i\). For \(0<\epsilon\leq1/8\), the attached tube has \(3/8<\operatorname{Re}z<5/8\) and \(-1/8<\operatorname{Im}z<9/8\). The physical strip has no pole. The only lattice point in \(\Omega_\epsilon\) is therefore \(z_{10}=1/2+i\). The ordinary singularity at \(i/2\) lies outside the tube.

In particular,

\[
\boxed{
C_\infty(z)=\frac{i\pi^2}{6(z-1/2-i)^3}
+\text{a function holomorphic near }1/2+i.
}
\]

## Finite subtraction and quantitative remainder

An exact finite subtraction is enough to reach the entire prescribed corridor. Define the even remainder on the real frequency axis by

\[
r(\nu)=f_\infty(\nu)
-2A\nu^2e^{-|\nu|/2}
-4A\nu^2e^{-|\nu|}\cos(\nu/2).
\]

These subtractions are precisely the \(m+n=0\) and \(m+n=1\) terms. For \(\nu\geq u>0\), summing the absolute values of the remaining geometric terms gives

\[
\begin{aligned}
|r(\nu)|
&\leq2|A|\nu^2 e^{-\nu/2}
\sum_{N=2}^{\infty}(N+1)e^{-N\nu/2}\\
&=2|A|\nu^2e^{-3\nu/2}
\frac{3-2e^{-\nu/2}}{(1-e^{-\nu/2})^2}\\
&\leq K_u|A|\nu^2e^{-3\nu/2},
\qquad
K_u:=\frac{2(3-2e^{-u/2})}{(1-e^{-u/2})^2}.
\end{aligned}
\]

At low frequency, the nonnegative power series of \(\cosh x-\cos x\) gives \(\cosh(\nu/2)-\cos(\nu/2)\geq\nu^2/4\). Hence \(|r(\nu)|\leq10|A|\) for \(0\leq\nu\leq1\). These bounds show, for every nonnegative integer \(k\) and every \(h<3/2\),

\[
\int_{\mathbb R}d\nu\,|\nu|^k|r(\nu)|e^{h|\nu|}<\infty.
\]

Consequently \(R(z)=\int_{\mathbb R}(d\nu/2\pi)e^{-i\nu z}r(\nu)\) is holomorphic on \(|\operatorname{Im}z|<3/2\). The exact decomposition there, away from the explicitly displayed poles, is

\[
C_\infty(z)=\frac{2A}{\pi}
\sum_{(m,n)\in\{(0,0),(1,0),(0,1)\}}
\left[\frac{1}{(a_{mn}+iz)^3}+\frac{1}{(a_{mn}-iz)^3}\right]+R(z).
\]

This construction proves the required classical continuation directly with an integrable error bound, without relying on a formal asymptotic Fourier transform.

## Conditional finite coupling obstruction

The same construction gives a sufficient criterion for a genuine displaced pole. It requires more than a real-frequency asymptotic expansion with an uncontrolled little-o remainder.

Fix a finite coupling and suppose its exact even spectral response has, for \(\nu\geq u>0\), a decomposition

\[
f_\lambda(\nu)=q_\lambda(\nu)
+b_\lambda\nu^2e^{-\alpha_\lambda\nu}
+r_\lambda(\nu),
\qquad
\alpha_\lambda=a_\lambda-ic_\lambda,
\quad a_\lambda>1/2,
\quad b_\lambda\ne0,
\]

with the following additional hypotheses:

* The low-frequency contribution is integrable on \([-u,u]\), so its Fourier transform is entire.
* The even extension of \(q_\lambda\mathbf 1_{[u,\infty)}\) has a Fourier transform on \(S\) that continues holomorphically along the prescribed corridor and through a neighborhood of \(z_\lambda=c_\lambda+ia_\lambda\).
* For some \(M_\lambda,p_\lambda,\eta_\lambda>0\), \(|r_\lambda(\nu)|\leq M_\lambda(1+\nu)^{p_\lambda}e^{-(a_\lambda+\eta_\lambda)\nu}\). The continuation path and a neighborhood of \(z_\lambda\) lie in \(|\operatorname{Im}z|<a_\lambda+\eta_\lambda\).

The explicit exponential term contributes

\[
\frac{b_\lambda}{\pi}
\left[\frac1{(\alpha_\lambda+iz)^3}
+\frac1{(\alpha_\lambda-iz)^3}\right]
\]

up to an entire function arising from replacing the lower integration limit \(u\) by zero. The other terms are holomorphic near \(z_\lambda\), so

\[
\operatorname{PP}_{z=z_\lambda}C_\lambda(z)
=\frac{i b_\lambda}{\pi(z-z_\lambda)^3}.
\]

For a real spectral response, a conjugate exponential can be included in \(q_\lambda\) when its reflected poles lie outside the corridor; for \(c_\lambda\) near \(1/2\) and \(a_\lambda\) near \(1\), they do. The background hypothesis explicitly prohibits a compensating pole at \(z_\lambda\).

If these hypotheses hold along a sequence \(\lambda_n\to\infty\) with \(\alpha_{\lambda_n}\to1-i/2\), then \(z_{\lambda_n}\to z_b\), and the common-neighborhood proposition is false. No uniform lower bound on \(|b_{\lambda_n}|\) is needed: every nonzero isolated pole obstructs holomorphic extension. The derivation does not establish this spectral decomposition for finite-coupling SYM. In particular, a finite higher-derivative truncation or a real-axis little-o remainder cannot substitute for the stated analytic background and exponentially integrable remainder.
