# Commutator positivity at the selected complex time

The [monodromy identity](monodromy-bound.md) isolates a continued commutator:

\[
H_N^\gamma(z_b)-H_N(-z_b)
=z_b^6\beta^6\,\mathcal C_N^\gamma(t_b),
\qquad
t_b=\frac\beta2(1+i),
\]

where $\mathcal C_N(t)=\langle[O_N(t),O_N(0)]\rangle_\beta$ on the appropriate real-time boundary and both terms are continued on the specified branches. This note examines whether squared-commutator positivity supplies a polynomial bound for that difference. It derives an exact regulated inequality, its thermal-contour obstruction, and a free-field example showing why continuation cannot be interchanged with removal of a positive ultraviolet regulator. No bound for the exact interacting SYM sequence is established.

## Exact density-split inequality

Begin with a finite-dimensional regulator and $\rho=e^{-\beta\mathcal H}/Z$. Write

\[
C(t)=[O(t),O],\qquad t=a+i\beta\eta,
\qquad X=O(a)=X^\dagger,\quad Y=O=Y^\dagger.
\]

Then $O(t)=\rho^\eta X\rho^{-\eta}$. For every $0\leq s\leq1$, Hilbert–Schmidt Cauchy–Schwarz gives

\[
|\operatorname{Tr}\rho C(t)|^2
\leq Q_s(t):=
\operatorname{Tr}\rho^{1-s}C(t)^\dagger\rho^sC(t).
\tag{1}
\]

Indeed, use the Hilbert–Schmidt vectors $\rho^{1/2}$ and $\rho^{s/2}C(t)\rho^{(1-s)/2}$; the first has norm one and their overlap is $\operatorname{Tr}\rho C(t)$. The inequality has no partition-function prefactor. It retains the exact commutator at the regulator level.

However, thermal splitting outside the commutator does not make all its internal Euclidean intervals positive. Expanding $Q_s=T_1-T_2-T_3+T_4$ gives

\[
\begin{aligned}
T_1&=\operatorname{Tr}\rho^{1-s}Y\rho^{-\eta}X
\rho^{s+2\eta}X\rho^{-\eta}Y,\\
T_2&=\operatorname{Tr}\rho^{1-s-\eta}Y\rho^{-\eta}X
\rho^{s+\eta}Y\rho^\eta X,\\
T_3&=\operatorname{Tr}\rho^{1-s-\eta}X\rho^\eta Y
\rho^{s+\eta}X\rho^{-\eta}Y,\\
T_4&=\operatorname{Tr}\rho^{1-s-2\eta}X\rho^\eta Y
\rho^sY\rho^\eta X.
\end{aligned}
\tag{2}
\]

For every $\eta>0$, the first three terms have an internal factor $\rho^{-\eta}$. No choice of $s$ removes it. The last term has only nonnegative powers when $2\eta\leq1-s$; at the target $\eta=1/2$, even this requires $s=0$ and leaves a zero interval. Formula (2) does not rule out useful cancellations in the complete $Q_s$. It does show that termwise thermal Hölder bounds on this exact expansion do not give the desired estimate.

## A bounded test with no ultraviolet issue

Take $\beta\mathcal H=\operatorname{diag}(0,E)$ and $O=\sigma_x$, with $\|O\|=1$. Direct multiplication gives, up to the sign convention for $\sigma_z$,

\[
C(t)=-2i\sin(Et/\beta)\,\sigma_z.
\]

It commutes with $\rho$, so every split has exactly the same norm:

\[
Q_s(t)=4|\sin(Et/\beta)|^2,
\qquad
|\operatorname{Tr}\rho C(t)|^2
=4\tanh^2(E/2)|\sin(Et/\beta)|^2.
\tag{3}
\]

At $t=t_b$, both expressions grow as $e^E$. Cauchy–Schwarz is asymptotically saturated as $E\to\infty$. Thus commutator cancellation and optimization over $s$ cannot give a spectrum-independent bound even for uniformly bounded operators. This is an obstruction to a general operator inequality, not a conformal or SYM counterexample.

## Holomorphic continuation is not a positive square

For complex time,

\[
C(t)^\dagger=-C(t^*).
\]

Consequently,

\[
Q_s(t)=-\operatorname{Tr}\rho^{1-s}C(t^*)\rho^sC(t)
\]

is positive but depends on both $t$ and $t^*$. The holomorphic continuation of the real-time expression

\[
-\operatorname{Tr}\rho^{1-s}C(t)\rho^sC(t)
\]

is a different quantity at complex $t$ and need not be positive. Analytically continuing a real-time commutator-squared inequality therefore does not continue its positivity. To use (1) in the continuum, one must establish that its positive norm exists and has the required uniform size after the prescribed continuation, rather than substitute the holomorphic four-point continuation for it.

## OTOC contour

The standard regularized correlator in [Maldacena, Shenker and Stanford, equations (2)–(5)](https://arxiv.org/pdf/1503.01409) is

\[
F(t)=\operatorname{Tr}\rho^{1/4}Y\rho^{1/4}X(t)
\rho^{1/4}Y\rho^{1/4}X(t).
\]

When $\operatorname{Im}t=\beta\eta$, its four Euclidean intervals, in units of $\beta$, are

\[
\frac14-\eta,\quad\frac14+\eta,
\quad\frac14-\eta,\quad\frac14+\eta.
\]

The usual positivity and analyticity strip is therefore $|\eta|\leq1/4$. Its relation to a regularized commutator square concerns the two boundaries $t\pm i\beta/4$ at real central time. It is not a positive bound for the commutator at $\eta=1/2$.

Unequal contour weights should not be excluded by that observation. More generally,

\[
F_{\boldsymbol\alpha}(t)=\operatorname{Tr}
\rho^{\alpha_1}Y\rho^{\alpha_2}X(t)
\rho^{\alpha_3}Y\rho^{\alpha_4}X(t),
\qquad \alpha_j\geq0,\quad\sum_j\alpha_j=1,
\]

has intervals

\[
\alpha_1-\eta,\quad\alpha_2+\eta,
\quad\alpha_3-\eta,\quad\alpha_4+\eta.
\]

For the one-sided endpoint $\eta=1/2$, nonnegative intervals are possible only when

\[
\alpha_1=\alpha_3=\frac12,\qquad
\alpha_2=\alpha_4=0.
\]

There is then no open Euclidean margin. The zero intervals join different real-time insertions and do not by themselves prove a short-distance divergence when $a\ne0$. More fundamentally, this correlator contains two copies of $X(t)$; it is not the positive complex-time norm (1), whose adjoint contains $X(t^*)$. Obtaining a bound on the latter from this boundary OTOC would require an additional argument. Neither unequal weights nor the chaos derivative bound supply that argument here.

## Adjoint geometry and ultraviolet limit

For a single local field, the favorable adjoint ordering already shows the contact scale. At a regulator,

\[
\|O(a+ib)\rho^{1/2}\|_2^2=G_E(2b),
\qquad
\|O(a+ib)^\dagger\rho^{1/2}\|_2^2=G_E(-2b),
\tag{4}
\]

where $G_E$ denotes the raw thermal trace when it exists. The first expression has a positive thermal spectral representation for $0<2b<\beta$. At $b\uparrow\beta/2$, the two adjoint insertions have equal real time and Euclidean separation approaching $\beta$, so they coincide after thermal identification. Vacuum normalization and KMS give

\[
G_E(2b)\sim(\beta-2b)^{-6}
\]

for the dimension-three probe. The second expression is already an inverse-density moment. Taking norms of separate factors or bounding the expanded commutator termwise therefore encounters either a contact singularity or a wrong-sign heat evolution.

One must not infer that the complete continued commutator necessarily retains this contact divergence. In free four-dimensional massless theory, Huygens support makes the commutator of local polynomial fields vanish at nonzero timelike separation. For the free cubic probe in [the benchmark calculation](sym-control.md), the exact continuum two-point function is

\[
G_E^{\rm free}(\beta z)=\frac{\pi^6}{\beta^6\sin^6(\pi z)}.
\]

It is even and meromorphic. Thus its selected continued commutator is identically zero away from its singular support. The cancellation is exact in this benchmark; it is not a consequence of a termwise positive norm estimate and is not known to persist in the interacting sequence.

A positive ultraviolet regulator makes the order-of-limits issue explicit for the same free cubic. Cut off every elementary spatial momentum at $|\mathbf k|\leq\Lambda$. The thermal scalar contraction at zero spatial separation is

\[
D_\Lambda(t)=\frac1{4\pi^2}\int_0^\Lambda
k\left[(1+n_\beta(k))e^{-ikt}+n_\beta(k)e^{ikt}\right]dk,
\qquad n_\beta(k)=\frac1{e^{\beta k}-1}.
\]

Color Wick contraction and the continuum vacuum normalization of the cubic give

\[
\langle O_\Lambda(t)O_\Lambda(0)\rangle_\beta
=(4\pi^2D_\Lambda(t))^3.
\]

For $t=a+ib$ with $0<b<\beta$, set $q=b-ia$. Then

\[
D_\Lambda(t)
\sim\frac{\Lambda e^{q\Lambda}}{4\pi^2q},
\]

while $D_\Lambda(-t)$ converges as $\Lambda\to\infty$, because both its frequency weights decay exponentially. Consequently,

\[
\langle[O_\Lambda(t),O_\Lambda(0)]\rangle_\beta
\sim\frac{\Lambda^3e^{3q\Lambda}}{q^3}.
\tag{5}
\]

The color normalization cancels rank dependence in this free calculation. Formula (5) diverges exponentially in the ultraviolet cutoff for every fixed $b>0$, although removing the cutoff first inside the physical strip gives the meromorphic continuum correlator and zero continued commutator. A sharp cutoff need only converge distributionally on real-time boundaries; it converges ordinarily on closed physical substrips, which is sufficient to exhibit the failure of uniform off-strip continuation. This is not an ambiguity in the problem's definition: the problem fixes the continuum physical germ before continuing. It is a demonstration that positive regulated inequalities cannot be carried to that definition without a separate uniform-continuation theorem.

## Outcome

The commutator formulation usefully isolates the monodromy, but ordinary squared-commutator positivity does not yet control it. The exact bound (1) needs a rank-uniform and regulator-uniform estimate for a positive norm containing opposite complex times. Standard MSS contours control a different analytic function, and a holomorphic four-point continuation loses positivity. Free-field cancellation shows why a divergent separate norm is not itself evidence for a divergent target. The next useful input would have to preserve the commutator cancellation while proving a controlled continuum norm or a dispersive bound on its selected continuation; no such input has been established here.
