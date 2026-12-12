# An extensive lower bound on the actual sphere Gibbs trace

## Purpose

At each rank let $D$ be the vacuum-subtracted unit-sphere Hamiltonian, $Z(s)=\operatorname{Tr}e^{-sD}$ the ordinary canonical trace, $s=\beta/R$. A state-count lower bound useful for eliminating time-axis descendants is
$$
 \boxed{\displaystyle \log Z(s)\ge \kappa s^{-3}\qquad(0<s<s_*).}
 \tag{1}
$$
First we prove (1) at each fixed rank for a nontrivial local conformal vacuum theory in four dimensions. We assume standard local algebras with a unique vacuum, positive compact energy, time covariance, spacelike commutativity of observables and conformal covariance of double cones. Use any nontrivial vacuum observable net inside the actual trace Hilbert space. The constructed states need occupy only this subspace. There is no assumed pressure asymptotic, upper bound on $Z$ beyond existence at each positive $s$, or thermal clustering. In particular (1) is stronger in its power of $1/s$ than the elementary protected-current-character bound in [the trace argument](sewing.md).

We also explain why $\kappa,s_*$ may be chosen independent of rank and coupling for the cubic, under the additional standard Wightman field-domain hypotheses below. Only the fixed-rank part is needed in [the reduction to the line](line.md). This is a lower estimate, and does not supply a polynomial upper bound on thermal amplitudes.

## A local binary choice

On the unit cylinder choose a self-adjoint contraction $A$ in a small double cone with $A\Omega$ not proportional to the vacuum. Take a real smooth probability density $g$ of sufficiently short time support. Let $B$ be the time average of $A$ against $g$. The vacuum vector of $B$ still has nonzero positive-energy component, by taking a sufficiently small approximate identity. The orbit is norm smooth by translation of the averaging kernel. Put $\dot B=i[D,B]$, a bounded self-adjoint observable. Both observables are in a slightly enlarged diamond strictly inside a hemisphere. Then
$$
 \langle\Omega,i[\dot B,B]\Omega\rangle
       =2\langle B\Omega,D B\Omega\rangle>0 .
$$
With $U=e^{i\epsilon B}$ for sufficiently small fixed $\epsilon>0$, the expectations of $\dot B$ in $\Omega$ and $U\Omega$ differ by at least a strictly positive constant. The error after the linear term is at most $2\epsilon^2\|\dot B\|$. A two-outcome measurement using the effect $(1+\dot B/\|\dot B\|)/2$ distinguishes the two equally likely choices with mutual information at least $I>0$. For example if the probabilities differ by at least $b$, Pinsker's inequality for the two Bernoulli laws against their average gives $I\ge b^2/2$ in nats. The state $U\Omega$ has finite energy, at most $\epsilon\|\dot B\|$ by differentiating the exponential.

Conjugate the preparation and measurement by a Minkowski dilation of ratio $r<1$ in the flat frame of that hemisphere. This preserves the vacuum. The new diamond is contained in a cap diamond of angular radius $2\arctan r$ at time zero. Its compact energy is at most $C/r$. Indeed $D=(P+C_0)/2$ for positive translation and special conformal energies, and conjugation rescales them by reciprocal factors $r,1/r$. Rotating the cap to different centers has no further cost.

## Packing and entropy

For small $r$ pack $m\ge c r^{-3}$ cap diamonds at pairwise strictly positive spacelike separation on the unit three-sphere. For example use a maximal set with center spacing $6r$, and compare the covering cap volume with the sphere volume. Independently at each cap apply either the identity or the rotated unitary $U_i$ with equal probability. The final pure vector is the product acting on the vacuum. Let $\varrho$ be their average.

The energy of a product is the sum of the individual energies. Here is a form-domain argument. For a finite product the vacuum characteristic function of $D$ in that state is
$$
 \left\langle\Omega,\prod_i V_i(t)\Omega\right\rangle,\qquad
 V_i(t)=U_i^* e^{itD}U_i e^{-itD}
$$
at sufficiently small real $t$, by commutativity across different caps and stationarity of the vacuum. For each factor both $\|(V_i(t)-1)\Omega\|$ and $\|(V_i(t)^*-1)\Omega\|$ are $o(\sqrt{|t|})$ by the finite mean energy and the spectral theorem, using $|e^{itE}-1|^2/|t|\le C E$. In the product expansion every term with two or more differences is $o(|t|)$ by the endpoint vector bounds. Thus the derivative of the characteristic function is $i$ times the sum of the individual means. Positivity of $D$ ensures the product has that finite mean. For instance average its imaginary part for $0<t<T$ as in [the entropy proof](entropy.md#passing-to-an-energy-estimate) and apply Fatou to the nonnegative kernel $2(1-\cos TE)/(T^2 E)$ before differentiating by dominated convergence.

Now measure the commuting effects in all caps. Regardless of correlations in the vacuum, each individual conditional outcome law depends only on the choice in its own cap. If $X_i$ are the independent input bits and $Y_i$ the measured outputs, classical conditioning gives
$$
 I(X:Y)\ge\sum_i I(X_i:Y_i)\ge m I .
$$
Indeed $H(X)=\sum H(X_i)$ and $H(X|Y)\le\sum H(X_i|Y_i)$. By monotonicity of relative entropy from the classical-quantum ensemble to the measured one, $S(\varrho)\ge I(X:Y)$ since the constituent states are pure. The Gibbs variational principle gives
$$
 \log Z(s)\ge S(\varrho)-s\operatorname{Tr}\varrho D
              \ge m (I-s C/r).
$$
Choose $r=L s$ for a fixed sufficiently large $L$. This proves (1). The construction needs no independence or split property of the vacuum on the caps.

## Uniformity for the specified cubic

Here is one way of getting uniform initial constants using [the rank-uniform vacuum estimate](vacuum.md). Assume the usual time-axis Wightman restriction of the Hermitian scalar, with its products on the vacuum field domain obtained by ordered Euclidean boundary values. Assume a real compact time smear is closed or closable and affiliated after closure to any slightly larger diamond, with the vacuum in the domain of $X^*X$ for this smear and the moments given by those products. These are operator-domain inputs beyond the single thermal OPE in [#117](../input/problem.md). Alternatively an explicit bounded approximation with the same two vacuum moments would suffice.

Take a fixed real smooth time-axis smear $X$ supported close to the cylinder origin in a cap, normalized so $\|X\Omega\|=1$. The expectation is zero by the R charge. Its two-point spectrum and normalization are independent of the rank. In particular there is a fixed finite $J$ such that
$$
 \|\mathbf1_{[3,3+J]}(D)X\Omega\|\ge 3/4 .
$$
Only descendants in the dimension-three conformal family are created on the vacuum.

We claim $\|X^*X\Omega\|\le C$ uniformly. By the local time-axis Cayley map the smear can first be taken in the Minkowski picture, using its fixed Jacobian and primary factors. For four collinear points with successive complex Euclidean differences $a,b,c$ of positive real part, the diagonal cross ratio is
$$
 x=\frac{ac}{(a+b)(b+c)} .
$$
It avoids $[1,\infty)$. Indeed if $1/x=(1+b/a)(1+b/c)$ is real positive, the two arguments in that product must be opposite. When nonzero, take $\arg a>\arg b>\arg c$ by interchange, and write $A=\arg a-\arg b,\ C'=\arg b-\arg c$. The two factors have angle magnitudes $\phi\in(0,\min(A,C'))$, so their modulus product is
$$
 \frac{\sin A\sin C'}{\sin(A-\phi)\sin(C'-\phi)}>1 .
$$
The difference of numerator and denominator is $\sin\phi\sin(A+C'-\phi)>0$. For zero arguments each factor is greater than one. This proves the avoidance.

The radial variable $y=(1-\sqrt{1-x})/(1+\sqrt{1-x})$ is holomorphic from the product of three right half-planes to the unit disk. For bounded differences with real parts at least $\delta$, $0<\delta<1$, Harnack's inequality in each half-plane gives $1-|y|\ge c\delta^3$, by applying it to $1-\Re(e^{i\theta}y)$ for every $\theta$ and using the value at $a=b=c=1$. The radial series has a continuous log on this domain since $x\ne0$ and it starts on positive real differences. The absolute bound (1) of [the vacuum argument](vacuum.md) thus gives $O(\delta^{-36})$ for the stripped function and $O(\delta^{-48})$ including the two external factors. This does not use a pointwise estimate at Lorentzian coincidence.

After time smearing the four-point function is uniformly bounded through the boundary limit. In detail displace the four Euclidean times by distinct ordered real multiples of $\delta$ and let $I_f(\delta)$ be the smeared correlation. A derivative in $\delta$ can be transferred to the fixed smooth tests by holomorphy and integration by parts, so $|I_f^{(j)}(\delta)|\le C_j\delta^{-48}$ with the **same** power for every fixed $j$. Taylor expansion from any fixed interior displacement to $\delta$ through order 49 has bounded integral remainder, by integrability of $t^{49}t^{-48}$ at zero. This proves the asserted vacuum moment bound.

In the polar decomposition of the closed $X$, truncate its modulus at a fixed level $K$. The bounded operator $A_0$ obtained lies in the same local algebra, and $\|(X-A_0)\Omega\|\le C/K$ by the fourth moment. One can take $K$ fixed with this error at most $1/4$. Some self-adjoint real or imaginary part of $A_0/K$ then has norm at most one and carries at least $1/(4K)$ in the interval $[3,3+J]$ on the vacuum. Use that part as $A$ in the local binary choice and fix $g$ with Fourier modulus at least $1/2$ on this interval. Then $\|\dot B\|\le\|g'\|_1$ and the lower bound on $\langle B\Omega,D B\Omega\rangle$ is strictly positive and uniform. This makes every constant in (1) uniform. No limiting equation of state has been invoked.

## A useful consequence independent of a thermal upper bound

Write $f(s)=\log Z(s)$. At each fixed rank convexity, (1) and finiteness at any fixed $s_0>0$ imply
$$
 \boxed{\displaystyle
 \lim_{s\downarrow0} s^2[f(s)-f(2s)]=+\infty .}
 \tag{2}
$$
Indeed $f(s)-f(2s)\ge -s f'(2s)\ge s(f(2s)-f(s_0))/(s_0-2s)$. After multiplication by $s^2$ the limit inferior is at least $\kappa/(8s_0)$ for **every** $s_0>0$. This is taken at each rank before comparison. If an extensive pressure asymptotic $s^3 f(s)\to2\pi^2\mathfrak p_N$ is used separately, the uniform version yields $\mathfrak p_N\ge\kappa/(2\pi^2)$. It gives no upper bound.
