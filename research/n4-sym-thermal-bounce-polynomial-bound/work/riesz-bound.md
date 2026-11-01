# A cancellation-sensitive sufficient bound

This note derives a sufficient condition for Physics Atlas #117 that is weaker than controlling sharp dimension cutoffs. The derivation is complete under the finite-rank dimension-ordered OPE assumed in the [problem](../input/117-finite-n-thermal-bounce-polynomial-bound.md). Its required rank-uniform estimate is **not established for N=4 SYM**. This is a research result pending separate review, not a resolution of the proposition.

## Definition

Write $r_b=2^{-1/2}$, $\theta_b=3\pi/4$, and fix $r_b<r_0<1$. Suppress the rank index temporarily and set

\[
b_\delta=a_\delta r_0^\delta,
\qquad
w=\epsilon-i\theta_b,
\qquad
\epsilon=\log(r_0/r_b)>0.
\]

Equal dimensions are grouped exactly as in the problem. For an integer $k\geq0$ and $L>0$, define the Riesz mean

\[
R_k(L;r_0)=\sum_{0<\delta\leq L}b_\delta
\left(1-\frac{\delta}{L}\right)^k,
\qquad
\mathcal M_k(r_0)=\sup_{L>0}|R_k(L;r_0)|.
\]

For $k=0$, the weight is defined to be one, including at $\delta=L$, so $\mathcal M_0$ is the sharp partial-sum norm $M(r_0)$ in the problem. For $k\geq1$, the cutoff weight vanishes continuously as a dimension enters the sum. These means do not merge distinct eigenvalues or change the exact OPE.

## Bound

For every fixed nonnegative integer $k$,

\[
H^\gamma(z_b)-1
=\frac{w^{k+1}}{k!}\int_0^\infty
L^kR_k(L;r_0)e^{-wL}\,dL,
\tag{1}
\]

and consequently

\[
|H^\gamma(z_b)-1|
\leq\mathcal M_k(r_0)
\left(\frac{|w|}{\epsilon}\right)^{k+1}
=\mathcal M_k(r_0)
\left(1+\frac{\theta_b^2}{\epsilon^2}\right)^{(k+1)/2}.
\tag{2}
\]

The case $k=0$ is the supplied Abel bound from [Komargodski, section 3, equations labelled `eq:abel` and `eq:boundedpartials`](../input/arxiv-2609.31309v2/source/Mainv2.tex). The extension follows by integrating the partial sum before applying its Laplace transform.

### Proof

Let $A(L)=\sum_{0<\delta\leq L}b_\delta$. The assumed real OPE convergence gives $|A(L)|\leq\mathcal M_0<\infty$. For $k\geq1$, the finite sum identity

\[
\frac{L^k}{k!}R_k(L;r_0)
=\frac1{(k-1)!}\int_0^L(L-x)^{k-1}A(x)\,dx
\tag{3}
\]

follows by integrating each step function $\mathbf1_{x\geq\delta}$. It implies $\mathcal M_k\leq\mathcal M_0$ and bounds the right side of (3) by $\mathcal M_0L^k/k!$. Exponential damping therefore makes all subsequent integrals absolutely convergent. The Laplace transform of (3), justified by this bound, is

\[
\int_0^\infty\frac{L^k}{k!}R_k(L;r_0)e^{-wL}\,dL
=w^{-k}\int_0^\infty A(x)e^{-wx}\,dx.
\]

Multiplication by $w^{k+1}$ and the baseline Abel identity prove (1). Finally,

\[
\int_0^\infty L^ke^{-\epsilon L}\,dL=k!\epsilon^{-k-1}
\]

proves (2). No absolute convergence of the original dimension series is assumed.

## Consequence for the fixed sequence

Take $r_{0,N}=r_be^{1/N}$, valid for every $N\geq3$. If there are a **fixed** integer $k\geq0$ and constants $A,q$ independent of $N$ such that

\[
\mathcal M_{k,N}(r_{0,N})\leq A c_N^q,
\tag{4}
\]

then (2), $\epsilon=1/N$, and $N^2=4c_N+1$ imply

\[
|H_N^\gamma(z_b)|=O\!\left(c_N^{q+(k+1)/2}\right).
\tag{5}
\]

Thus the existential polynomial proposition can tolerate any fixed finite order of smoothing. Allowing $k$ itself to grow with $N$ would require new control and does not give (5).

More generally, for any admissible radius with $\epsilon_N^{-1}=O(c_N^\alpha)$, a bound $\mathcal M_{k,N}=O(c_N^q)$ yields exponent $q+\alpha(k+1)$. At a fixed radius, the angular factor is constant, but establishing the norm estimate there may be much stronger than establishing it at a moving radius.

## A close-dimension pair

Sharp cutoffs can lose arbitrarily large cancellations even when one Riesz mean stays bounded. At a chosen $r_0$, consider the two weighted coefficients

\[
b_d=\eta^{-1},\qquad b_{d+\eta}=-\eta^{-1},
\qquad d>0,\quad\eta>0.
\]

Then

\[
\mathcal M_0=\eta^{-1},
\qquad
R_1(L)=
\begin{cases}
0,&L<d,\\
(L-d)/(\eta L),&d\leq L<d+\eta,\\
1/L,&L\geq d+\eta,
\end{cases}
\qquad
\mathcal M_1=\frac1{d+\eta}\leq\frac1d.
\]

The endpoint contribution is

\[
\frac{e^{-wd}-e^{-w(d+\eta)}}{\eta}
=w\int_0^1e^{-w(d+t\eta)}\,dt,
\]

whose modulus is at most $|w|e^{-\epsilon d}$ independently of $\eta$. For example, taking $\eta_N=e^{-N}$ makes the sharp norm exponential while the first Riesz norm remains bounded. This is an exact algebraic example, not a proposed SYM spectrum.

In terms of the original variable, this pair contributes

\[
\eta^{-1}(z/r_0)^d\bigl[1-(z/r_0)^\eta\bigr]
\longrightarrow-(z/r_0)^d\log(z/r_0)
\]

as $\eta\to0$, on the specified logarithm branch. It explains why a bound stable under dimension collisions is relevant when the classical integer-dimension calculation develops resonant logarithms. For the chosen external dimension, the planar stress dimensions $4n$ coincide with the double-trace dimensions $6+2j$ at $j=2n-3$ for $n\geq2$. It does **not** establish that the exact finite-rank SYM OPE organizes into the two-term model above or that its total Riesz norm is polynomial. Higher logarithmic orders or more complicated clusters may require a higher smoothing order; proving that one fixed $k$ suffices at all relevant dimensions is part of the missing dynamical estimate.

## Remaining task

The missing dynamical statement is (4) for at least one fixed $k$, or any equally effective direct bound. A useful route would control the thermal overlap with a smooth function of the dilatation operator, preserving cancellations inside nearly degenerate groups. Positivity of the ordinary Hamiltonian spectral density does not directly control this quantity: that spectral density and the signed dimension-ordered thermal OPE are different expansions. The [spectral obstruction](spectral-obstruction.md) demonstrates the quantitative gap.
