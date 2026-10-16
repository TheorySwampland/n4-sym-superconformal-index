# Chemical potential at the dressed plateau

The exact geometric plateau in [geometry.md](geometry.md) has an explicit family of complex chemical potentials. At the rational benchmark, the scalar potential selects a fifth root of unity, directly connecting the gravitational optimization to the exact cycle decomposition in [scalar-boundary.md](scalar-boundary.md). This is an algebraic connection between two available descriptions, not a proof that a particular saddle contributes to the exact index.

## Entropy function and branch

Use the black-hole contribution \(\Phi=\Delta_1\Delta_2\Delta_3/(2\omega_1\omega_2)\), with \(\sum_i\Delta_i-\sum_k\omega_k=2\pi i\). Its normalization is that of [2501.17217v2, equation (40)](https://arxiv.org/html/2501.17217v2#S2.SS11), after dividing by \(N^2\). Consider the formal entropy function

\[
\mathcal E=\Phi+\sum_i\Delta_iq_i+\sum_k\omega_kj_k
+\Lambda\left(2\pi i-\sum_i\Delta_i+\sum_k\omega_k\right).
\]

Writing \(T=-\Phi\), its stationary equations give

\[
\Delta_i=\frac{T}{q_i-\Lambda},\qquad
\omega_k=-\frac{T}{j_k+\Lambda},\qquad
T=\frac{2\pi i}{\sum_i(q_i-\Lambda)^{-1}+\sum_k(j_k+\Lambda)^{-1}}.
\tag{1}
\]

Let \(H=q_1+q_2+q_3+1/2\). The consistency equation for \(\Phi\) factors on the prescribed black-hole sheet:

\[
\prod_i(q_i-\Lambda)+\frac12\prod_k(j_k+\Lambda)
=P-A\Lambda+H\Lambda^2-\Lambda^3
=(H-\Lambda)(A+\Lambda^2).
\]

Choose \(\Lambda=-i\sqrt A\), which gives the positive entropy \(\mathcal E=2\pi i\Lambda=2\pi\sqrt A\). Equation (1) then fixes a representative of the complex potentials. Periodic shifts can produce other black-hole action branches; no global dominance claim is made for this representative.

## Explicit plateau potential

For the plateau parameter \(s>1\), set

\[
q=\frac{s^2-1}{4},\quad B=2qs,\quad a_*=\frac{s^3}{2},
\qquad b_*=(q+s/2,q,q,q(2s-1),q(2s-1)).
\]

Substitution into (1), using \(A=q(3q+1-s)\), yields

\[
\begin{aligned}
\Delta_1&=\frac{2\pi i(s-1)}{3s-1},\\
\Delta_2=\Delta_3&=\beta+\frac{\pi i(2s-1)}{3s-1},\\
\omega_1=\omega_2&=\beta-\frac{\pi i}{3s-1},\\
\beta&=\frac{\pi}{\sqrt{(s+1)(3s-1)}}.
\end{aligned}\tag{2}
\]

For example, the ratio \(\Delta_2/\Delta_1=(q+s/2+i\sqrt A)/(q+i\sqrt A)\), together with \(q^2+A=qs(s-1)\), fixes its real part and imaginary ratio. The constraint then fixes \(\operatorname{Im}\Delta_1=2\pi(s-1)/(3s-1)\); the other components follow. Thus the vanishing real scalar potential has a nonzero phase for every \(s>1\).

At \(s=2\), define \(r=e^{-\pi/\sqrt{15}}\) and \(\zeta=e^{-2\pi i/5}\). The corresponding fugacities are

\[
x_1=\zeta,\qquad x_2=x_3=r e^{-3\pi i/5},\qquad
p=q=r e^{\pi i/5}.
\tag{3}
\]

They obey \(x_1x_2x_3=pq\), as required by the quotient index. The core is \((7/4,3/4,3/4,9/4,9/4)\), and the plateau starts at \((4,3,3,0)\). The real part of the formal canonical action is

\[
\operatorname{Re}\Phi
=\frac{\pi\sqrt{15}}2-6\frac{\pi}{\sqrt{15}}
=\frac{3\pi}{2\sqrt{15}}>0.
\]

This value is a prediction of the black-hole action, not an evaluation of the exact boundary index. The latter is meromorphic and has a pole at this scalar root at sufficiently large finite rank.

## Consequence for the coefficient route

The real scalar boundary \(x_1\to1\) is not the relevant phase for this benchmark. The exact residue identity at \(\zeta^5=1\) instead has residual rank \(N\bmod5\) in its highest pole. Lower pole sectors can involve a single five-cycle and leave rank \(N-5\), as developed through the conditional cycle integration. Such a sector could carry scalar charge of order \(N^2\) while changing the core rank by only a fixed amount. This is a mechanism worth analyzing because a fixed rank loss does not change the leading normalization \((N-5)^2/N^2\to1\).

Three obligations remain. The rank-\(N-5\) core contribution needs its own controlled asymptotic; the analytic and lower-pole remainders must be bounded at the same charge scale; and cancellation within the exact signed coefficient must be controlled before claiming a lower rate. The leading root-of-unity residue alone addresses none of these uniformly in rank. In particular, the displayed formal action and the existence of a scalar pole do not prove the plateau equality.
