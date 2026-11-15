# Actual core limit of the wall projection

## Result and correction

The exact reflection-odd wall response has the classical fixed-core limit

\[
\boxed{
\frac{\mathcal G_{\rm odd}(W,W^{1/3}t)}{W^2X(W)}
\longrightarrow
-\frac{\pi^3}{8}\mathfrak R_0(e^{-i\pi/3}t),
\qquad X(W)=e^{-\pi W/\sqrt2},
}
\tag{1}
\]

locally uniformly for real $t\geq0$. The coefficient is half the one proposed in equation (30) of [kk-passive-tail-envelope.md](kk-passive-tail-envelope.md). That proposed comparison was conditional and is false as written: already at $t=0$, the actual limit is $\pi^3/4$, while the proposed right side was $\pi^3/2$.

The result follows by combining the actual positive-source normalization, the oscillatory negative-pencil matching, and the exact single-horizon quotient. It is not obtained by subtracting a formal expansion from an algebraically accurate approximation to the full response. No identification of the exact wall projection with a median or lateral one-bounce decomposition is asserted; such an identification would require an additional comparison.

The result concerns the classical exact radial problem and the specified reflection projection. It does not change the original finite-rank problem, establish a first effective-order matching, or evaluate the exact thermal endpoint.

## Fixed-core source data

Use the boundary convention and exact quotient of [kk-open-horizon-quotient.md](kk-open-horizon-quotient.md). Put

\[
K=tW^{1/3},\qquad
Q=\sqrt{W^2+K^2},\qquad
\theta=\frac{\pi W}{2\sqrt2},\qquad
q_h=e^{-\theta-i\theta},
\]

\[
c_{\rm UV}(Q)=\frac{Q^2}{2}
\left[\log\frac Q2+\gamma_E-\frac12\right].
\tag{2}
\]

Let $D(E)$ be the normalized radial quartic determinant used in [kk-core-decay-sector.md](kk-core-decay-sector.md), with $D(0)=1$, and define

\[
d_-(t)=D(e^{-i\pi/3}t^2),\qquad
d_+(t)=D(e^{i\pi/3}t^2)=\overline{d_-(t)}
\tag{3}
\]

for real $t$. The actual positive normalization proved in [kk-positive-core-normalization.md](kk-positive-core-normalization.md), using [trace-norm convergence](kk-central-core-trace-limit.md), is

\[
a(W,tW^{1/3})
=\frac{\sqrt3}{\pi W}e^\theta
\left[D(-t^2)+o(1)\right].
\tag{4}
\]

The denominator is uniformly separated from zero on every real compact $t$ interval since $D(-t^2)\geq1$.

The actual negative-pencil matching in [kk-negative-core-matching.md](kk-negative-core-matching.md) gives

\[
\begin{aligned}
a_-(W,tW^{1/3})
&=\frac{2\sqrt3}{\pi W}
\left[\operatorname{Im}(e^{i\theta}d_-(t))+o(1)\right],\\
b_-+a_-c_{\rm UV}(Q)
&=-\frac{\sqrt3 W}{2}
\left[\operatorname{Re}(e^{i\theta}d_-(t))+o(1)\right],\\
m_+-c_{\rm UV}(Q)&=O_T(W^{-2}).
\end{aligned}
\tag{5}
\]

All errors in (4)–(5) are uniform for $0\leq t\leq T$. The negative matching keeps its two oscillatory phases; neither is discarded. Its explicit overlap construction gives a vanishing algebraic error in these polynomial-size negative coefficients. The exponential denominator has a separate relative normalization, which is why this error is sufficient for (1).

## Why the quartic determinant occurs in the oscillatory amplitude

The negative core equation is

\[
\phi_{yy}+y^{-1}\phi_y+(y^4+t^2)\phi=0,
\qquad \phi(0)=1\text{ log-free}.
\tag{6}
\]

Rotate $y=e^{i\pi/6}u$. It becomes the radial quartic spectral equation with $E=e^{i\pi/3}t^2$. The growing coefficient of its regular solution is $\sqrt{3/(2\pi)}D(E)$: the canonical recessive Wronskian fixes that coefficient, and at $E=0$ the regular solution is $I_0(u^3/3)$.

Transporting this coefficient to the oscillatory ray and using reality of (6) fixes both Jost amplitudes:

\[
\phi(y;t)
\sim\sqrt{\frac{6}{\pi}}y^{-3/2}
\operatorname{Re}\left[d_-(t)e^{i(y^3/3-\pi/4)}\right].
\tag{7}
\]

The phase is fixed by the canonical WKB primitive with no additive constant. This is a Wronskian statement, so no independently chosen phase is available at the oscillatory boundary. Matching (7) to the actual outer oscillatory equation and then the order-one boundary Bessel pair gives (5), including the boundary logarithmic normalization.

## Exact quotient cancellation

The exact remainder relative to the real central response is

\[
m_{\rm in}-m_+
=\frac{q_h\left[i(b_-+a_-m_+)+\frac{\pi Q^2}{4}a_-\right]}
{a-iq_ha_-}.
\tag{8}
\]

Equations (5) imply

\[
i(b_-+a_-m_+)+\frac{\pi Q^2}{4}a_-
=-\frac{i\sqrt3 W}{2}
\left[e^{i\theta}d_-(t)+o(1)\right].
\tag{9}
\]

The opposite oscillatory amplitude cancels in this boundary-normalized combination. The phase in (9) cancels the factor $e^{-i\theta}$ in $q_h$. Also $q_ha_-/a=O_T(X)$, so the exact denominator differs from $a$ by a vanishing relative amount. Thus

\[
\boxed{
\frac{m_{\rm in}-m_+}{W^2X}
\longrightarrow
-\frac{i\pi}{2}\frac{d_-(t)}{D(-t^2)}.
}
\tag{10}
\]

This is the complex analytic open remainder on the wall. Its real central comparison has already been separated exactly.

The unit-normalized response obeys
$\mathcal G_{\rm odd}=-(\pi^2/2)\operatorname{Im}(m_{\rm in}-m_+)$. Consequently

\[
\frac{\mathcal G_{\rm odd}}{W^2X}
\longrightarrow
\frac{\pi^3}{4}\frac{\operatorname{Re}d_-(t)}{D(-t^2)}.
\tag{11}
\]

The exact core determinant relation is

\[
\mathfrak R_0(e^{-i\pi/3}t)
=-\frac{d_-(t)+d_+(t)}{D(-t^2)}.
\tag{12}
\]

Substitution proves (1). The two phases do not create an unremoved fast oscillation in the normalized limit. The factor of two arises from comparing this exact real projection with the full sum in (12).

## Consequence for the already controlled momentum integral

The exact tail and compact domination in [kk-passive-tail-envelope.md](kk-passive-tail-envelope.md) are unaffected by the normalization correction. Dominated convergence, now using (1), gives

\[
\boxed{
\int_0^\infty t^2
\frac{\mathcal G_{\rm odd}(W,W^{1/3}t)}{W^2X}dt
\longrightarrow\frac{\pi^3}{8}M_0,
\qquad
M_0=-\int_0^\infty t^2\mathfrak R_0(e^{-i\pi/3}t)dt.
}
\tag{13}
\]

With the established canonical spatial Jacobian, the corresponding exact wall projection has leading spatial integral

\[
\frac1{2\pi^2}\int_0^{e^{-i\pi/4}\infty}
k^2\mathcal G_{\rm odd}(\Omega,k)dk
\sim\frac{i\pi}{16}\Omega^3XM_0.
\tag{14}
\]

Equations (13)–(14) replace the earlier conditional factors $\pi^3/4$ and $i\pi/8$ for this exact projection. They do not by themselves revise a differently defined lateral future-bounce contribution or prove its frequency-to-time continuation. The first-order moment $M_1$ and its formal definition are unchanged; its actual full-radial transfer has not been obtained by differentiating this classical result.

## Actual-equation diagnostic

[kk-open-core-diagnostic.py](kk-open-core-diagnostic.py) independently evaluates the actual positive and negative central equations and uses (8) to obtain the exponentially small remainder. It never computes that remainder by subtracting two large retarded responses. Convergent origin and resonant boundary series are used at finite matching radii, with adaptive DOP853 integration between them.

The [initial record](kk-open-core-diagnostic.json) and [refined record](kk-open-core-diagnostic-refined.json) vary the ODE tolerance, boundary radius and series order. At $t=0$, the refined normalized values are

| $W$ | $\mathcal G_{\rm odd}/(W^2X)$ |
| ---: | ---: |
| $32$ | $7.76674864699$ |
| $64$ | $7.75765035772$ |
| $96$ | $7.75511991284$ |
| $128$ | $7.75399148310$ |

They approach $\pi^3/4=7.75156917007\ldots$, rather than the former proposed $\pi^3/2$. The two numerical settings agree at their shared frequencies to about $10^{-9}$ or better. Records at $t=1,2$ show the corresponding determinant-dependent limit. These numerical observations are diagnostic; the proof is the matched source calculation and exact quotient above, not a fitted extrapolation.

Both numerical processes completed before the requested pause. No additional computation was started after that request. The positive and negative matching derivations are new exploration results pending separate review.
