# A Dirichlet heat margin does not control the collar correction

The actual boundary correction in the massive harmonic collar problem has an analytic kernel on the inner interval and rapidly decaying singular values. Nevertheless, it cannot be bounded by a compressed positive-time heat kernel of the global Dirichlet Hamiltonian. This rules out a tempting replacement of the local modular mixing margin by the global thermal occupation margin. It does not prove divergence of the local Rényi comparison.

## The actual boundary profile

Let $D=(-L,L)$, $I=(-R,R)$ with $0<R<L$, and

\[
h_D=\sqrt{-\partial_x^2\big|_{D,\mathrm{Dir}}+m^2},
\qquad m>0.
\tag{1}
\]

Write $P_I:L^2(D)\to L^2(I)$ for restriction. For $\kappa>0$, the difference between the infinite-line and Dirichlet resolvent kernels restricted to $I$ is

\[
D_\kappa(x,y)
=\frac{\cosh(\kappa x)\cosh(\kappa y)}
{\kappa(e^{2\kappa L}+1)}
+\frac{\sinh(\kappa x)\sinh(\kappa y)}
{\kappa(e^{2\kappa L}-1)}.
\tag{2}
\]

This is a positive rank-two operator. The exact derivation, lattice counterpart and relative trace estimates are in [harmonic-boundary-resolvent.md](harmonic-boundary-resolvent.md). For inverse temperature $\beta$, the position-covariance correction is

\[
\Delta X=\frac1\beta\sum_{n\in\mathbb Z}D_{\kappa_n},
\qquad
\kappa_n=\sqrt{m^2+(2\pi n/\beta)^2}.
\tag{3}
\]

In particular,

\[
\Delta X\geq
\frac1{\beta m(e^{2mL}+1)}
|\cosh(mx)\rangle\langle\cosh(mx)|
\quad\text{on }L^2(I).
\tag{4}
\]

## Failure of every positive heat scale

For $s>0$ define the compressed Dirichlet heat covariance

\[
K_s=P_I e^{-2s h_D}P_I^*.
\tag{5}
\]

**Proposition.** For every $s>0$ and every $\kappa>0$, there is no finite $C$ such that

\[
|\cosh(\kappa x)\rangle\langle\cosh(\kappa x)|
\leq C K_s.
\tag{6}
\]

Consequently there is no finite $C$ with $\Delta X\leq C K_s$ for any $s>0$.

**Proof.** Set $B_s=P_Ie^{-s h_D}$, so $K_s=B_sB_s^*$. The rank-one form of Douglas factorization states that $|f\rangle\langle f|\leq C B_sB_s^*$ for some finite $C$ if and only if $f\in\operatorname{Ran}B_s$. Indeed, the inequality is equivalent to boundedness of the functional $B_s^*v\mapsto\langle f,v\rangle$ on its range; extending it and applying Riesz representation gives $f=B_su$.

Suppose (6) held. There would be a vector $u\in L^2(D)$ for which

\[
g=e^{-s h_D}u,\qquad
g(x)=\cosh(\kappa x)\quad(x\in I).
\tag{7}
\]

The Dirichlet eigenfunctions and frequencies are

\[
\phi_j(x)=L^{-1/2}\sin\frac{j\pi(x+L)}{2L},
\qquad
\omega_j=\sqrt{m^2+\frac{j^2\pi^2}{4L^2}}.
\]

Thus $g=\sum_j e^{-s\omega_j}u_j\phi_j$ extends holomorphically to every strip $|\operatorname{Im}x|<s'<s$, by Cauchy–Schwarz and exponential convergence of the sine series. It is continuous on $[-L,L]$ and obeys $g(\pm L)=0$. Analytic uniqueness from the open interval $I$ forces $g(x)=\cosh(\kappa x)$ throughout $D$. Continuity at $L$ then gives $0=\cosh(\kappa L)$, a contradiction. The last assertion follows from (4). $\square$

The same argument applies to the nonzero odd profile $\sinh(\kappa x)$. The issue is its global Dirichlet heat range, not its smoothness on the smaller interval.

## Consequence for a cutoff-uniform argument

At every finite lattice cutoff, the compressed heat matrix is strictly positive, so a finite comparison constant exists. Those constants cannot remain uniform as the lattice approaches this continuum geometry. If they did, their form inequalities on discretizations of smooth test functions would pass to (6). The required convergence follows directly from the discrete sine eigenfunctions and frequencies; for the positive-time heat matrix the eigenvalue sums are exponentially dominated, while the boundary correction converges through the explicit resolvent formula.

This is a failure of a specific sufficient domination, not a failure of the desired state comparison. The reference restricted to $I$ retains vacuum entanglement with $D\setminus I$. Its small symplectic mixing margins therefore contain information absent from the global thermal occupation $e^{-\beta h_D}$. Compressing that global heat kernel does not restore this information in the strong operator-range sense required by (6).

The full-region Gaussian criterion must instead control the signed boundary correction relative to the **local** powered covariance or purity margin, with trace-class normalization retained. The trace and singular-value estimates in [harmonic-boundary-resolvent.md](harmonic-boundary-resolvent.md) establish unweighted smoothing but do not by themselves establish this alignment. A form comparison to a positive fractional power of the local quantum mixing gap is a possible remaining route; no such comparison is proved here.

The proposition is a direct derivation for the actual massive Dirichlet collar covariance, and remains subject to independent mathematical review. It is not a counterexample to the thermal-bounce proposition or to the full-region finite-order Gaussian comparison.
