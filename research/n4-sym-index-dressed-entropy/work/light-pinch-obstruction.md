# Opposite light-pole pinch at vanishing scalar decay

Date: 2026-10-18. A compact light-core estimate with a constant independent of the first lower mass-strip margin is false, even with two flavors and arbitrarily small flavor fraction. The divergence has an exact rank-reducing residue. This note separates that obstruction from the improved logarithmic bound in [vanishing-light-strip.md](vanishing-light-strip.md), and states what remains necessary to reach a scalar onset at fixed temperature. These deductions await independent review.

## A two-flavor conditional counterexample

Use the conventions of [squashed-geronimus.md](squashed-geronimus.md). Fix a physical ray $\mathcal S=\zeta[-R,R]$, where $\zeta=e^{-i\theta}$ and $0<\theta<\pi/2$. It suffices to take $b=1$. The same calculation holds for nearby periods. Write

$$
V_b(x)=4\sinh(\pi bx)\sinh(\pi x/b),
\qquad
c_b=\exp\left[-\pi i\left(\frac{b^2+b^{-2}}6+\frac12\right)\right].
\tag{1}
$$

Reflection and the two elementary hyperbolic-gamma shifts give the exact identity

$$
\Gamma_h(x)\Gamma_h(-x)=\frac1{V_b(x)},
\qquad
\boxed{\Psi_b(x)\Psi_b(-x)=c_b\frac{e^{\pi ix^2}}{V_b(x)}.}
\tag{2}
$$

The prefactor in (1) follows directly from the definition of $\Psi_b$: its two Gaussian factors multiply to $e^{\pi i(x^2+\omega^2)}$, and $\omega^2=-(b+b^{-1})^2/4$.

Let both mass anchors be $i\delta$, with one positive and one negative flavor, zero tangential displacements, and $\delta>0$. Their common one-body weight is

$$
W_\delta(x)=\Psi_b(i\delta+x)\Psi_b(i\delta-x).
\tag{3}
$$

The period margins and the upper mass-strip margin stay uniformly positive. Only the lower mass-strip margin tends to zero, proportionally to $\delta$.

If $C_b=\operatorname{Res}_{z=0}\Psi_b(z)$, (2) and $V_b(x)=4\pi^2x^2+O(x^4)$ imply

$$
C_b^2=-\frac{c_b}{4\pi^2}.
$$

In a fixed neighborhood of the origin the local singularity is consequently

$$
W_\delta(x)=\frac{c_b}{4\pi^2(x^2+\delta^2)}
\bigl(1+O(|x|+\delta)\bigr).
\tag{4}
$$

The leading coefficient is nonzero. Since the ray lies strictly between the two poles $\pm i\delta$,

$$
\delta W_\delta(x)\,dx
\longrightarrow\frac{c_b}{4\pi}\,\delta_0
\tag{5}
$$

on analytic test functions near the origin. The coefficient uses $\int_{\zeta\mathbb R}(x^2+\delta^2)^{-1}dx=\pi/\delta$; rotation to the real line crosses neither pole.

Now take an even $n=M\ge4$ and the trace-zero compact section. The pair interaction of a particle pinned at zero with a remaining particle at $x$ is exactly $V_b(x)$. Equation (2) cancels this interaction against the remaining light weight:

$$
V_b(x)W_0(x)=c_b e^{\pi ix^2}.
\tag{6}
$$

Thus the residue lowers the remaining Gaussian level from $M$ to $M-1$. With the induced trace measure and the $1/n!$ normalization of the compact theorem,

$$
\boxed{
\lim_{\delta\downarrow0}
\delta J_{n,M,\mathcal S}^{0}[W_\delta]
=\frac{c_b^n}{4\pi}\sqrt{\frac n{n-1}}\,
J_{n-1,M-1,\mathcal S}^{0}[1].
}
\tag{7}
$$

The square-root factor is the ratio of the induced trace coarea factors. There are $n$ choices of the pinned particle, and this cancels the corresponding factorial ratio.

Here is one way to justify retaining precisely this residue. On a fixed product contour each moment has a singular part proportional to evaluation at zero. The singular matrix is rank one, so its determinant can select that part only once. The remaining moments have finite contour continuations after the first pole is separated. In the trace integral the same conclusion follows by localizing the possible collisions with the origin: a cluster of $k$ particles has $k(k-1)$ powers of Vandermonde vanishing against $2k$ powers of one-body pole. For $2\le k<n$, its scale exponent is $k^2-2k\ge0$, whereas a single pinned particle has exponent $-1$. The full trace-constrained cluster has exponent $n^2-2n-1>0$ for $n\ge3$. Finite-part terms from overlapping neighborhoods supply the remaining integral in (7), and no second $\delta^{-1}$ contribution survives. At a fixed trace away from endpoint critical values, the residue density is continuous. Taking even $n$ and symmetric endpoints puts trace zero away from the endpoint critical values of the remaining odd-rank cube. This proves the pointwise form (7).

The right side is nonzero for a sufficiently large fixed $R$. Indeed its compact pure integral converges to the nonzero completed pure $SU(M-1)$ Gaussian integral as $R\to\infty$. This convergence is absolute along the fixed decay ray. Fix such an $R$ once and for all.

The two-flavor fraction $2/M$ can be made arbitrarily small by choosing a sufficiently large fixed even $M$. All subsequent limits vary only $\delta$. The normalized compact integral therefore diverges as a nonzero constant divided by $\delta$, while the proposed mass allowance $CM\sum_e(1+a_e^2)=2CM$ remains fixed. No choice of constants independent of the lower mass-strip margin can make Geronimus (8) hold in this family.

## What fixed pole clearing does preserve

This obstruction does not force the analytic saddle box or the number of cleared gamma layers to grow. Separate the two kinds of lower margin:

$$
\ell_\theta(ib),\ell_\theta(i/b)\ge c_{\rm per}>0,
\qquad
\eta\le\ell_\theta(m_e^0)
\le2\ell_\theta(\omega)-c_{\rm top},
\tag{8}
$$

with $c_{\rm per},c_{\rm top}$ fixed and $\eta\downarrow0$. The normal coordinate of a pole in a fixed saddle box bounds its lattice indices by $C_{\rm box}/c_{\rm per}$. Hence one fixed $L_0$ clears that box and a fixed contour tube, uniformly down to $\eta=0$. The resulting analytic numerator $H$ has the same mass allowance $B=C\sum_e(1+a_e^2)$.

The exact triangular identity is available at every FI value:

$$
T_-T_+\mathsf X=\mathsf Y+\mathsf E,
\qquad
\det\mathsf X=\det(\mathsf Y+\mathsf E),
\qquad
\operatorname{rank}\mathsf E\le d=L_0f.
\tag{9}
$$

Only the $d$ boundary rows retain the unshifted weight. Its crude bound loses at most $\eta^{-f}$ per such row. The resulting cost is $\exp[Cf^2\log(1/\eta)]$, rather than a cost on every one of the $n$ rows. In the large-FI range, at least $n-d$ pole-cleared rows still admit a fixed-height contour shift. Their shifted pieces and endpoint curtains give FI integrability with constants independent of $\eta$. The complete proof, including source dependence, is recorded in vanishing-light-strip.md.

For a bounded number of flavors this is a useful uniform continuation estimate: any $\eta_N$ with $\log(1/\eta_N)=o(N^2)$ makes this additional loss subexponential at the rank-squared scale. More generally its precise condition is

$$
f_N^2\log(1/\eta_N)=o(N^2).
\tag{10}
$$

This statement concerns the additional pole loss; it does not by itself establish the full canonical pressure.

## Why this does not yet close the physical cover

The actual sparse cover has $f\le3h$ with $h$ as large as a fixed positive fraction of $N$. The original coercive estimate contains

$$
-cNhD^2/\beta^2,
$$

whereas (9) adds at most $Ch^2\log(1/\eta)$. Uniform absorption by that particular estimate requires

$$
\frac hN\lesssim\frac{D^2}{\beta^2\log(1/\eta)}.
\tag{11}
$$

Thus this argument forces the allowed sparse fraction to shrink as $\eta\downarrow0$. The existing diffuse estimate simultaneously requires $\beta\lesssim\kappa D^2$. At fixed positive $\beta$, those two requirements cannot hold for all sufficiently small $\eta$. Merely choosing a very slow rank-dependent decay $\eta_N\to0$ does not remove this conflict: its logarithm eventually exceeds every fixed threshold.

The conditional counterexample explains why the next step must use some structure discarded by a uniform norm over fixed external coordinates. Opposite first-flavor poles can pinch at a chosen external configuration even when the complete scalar fugacity is not a root of unity. The full scalar singularity, after the external variables are integrated, is governed instead by closed scalar chains.

In particular, [scalar-cycle.md](scalar-cycle.md) gives exact connected-cycle contractions with the residual rank $N-d$ retained, and [scalar-module.md](scalar-module.md) bounds the full scalar denominator by $\prod_{k=2}^N(1-t^k)$. Its radial pole order is only $O(N)$. These identities suggest grouping the original scalar Cauchy cycles before taking the external norm. Such a grouping must also control their analytic off-orbit remainders. Taking only the maximal scalar pole leaves too little residual rank and cannot provide a canonical lower bound.

A possible sufficient next estimate would replace the conditional $f^2\log(1/\eta)$ loss, after this grouping and external integration, by $CN\log(1/\eta)$ while preserving the coercive term and the analytic-source allowance. For polynomially small $\eta_N$, that loss would be $O(N\log N)$. The available scalar-cycle identities do not yet prove this norm estimate, and no fixed-temperature onset rate follows from the present note.
