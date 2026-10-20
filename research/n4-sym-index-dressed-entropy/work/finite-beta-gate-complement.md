# A modulus obstruction for the shared gate

Date: 2026-10-20. The coupled gate is an exact way to include a wide critical arc, but its complement cannot in general be made smaller than the proposed pressure by taking absolute values. At the physical first-mode field $y=3$, one coordinate outside the gate resets the other $N-1$ coordinates to the original circle. An explicit bounded-density configuration of those remaining coordinates has complete physical modulus rate greater than $1.48$, whereas the proposed pressure is less than $1.217$. This obstruction retains all higher modes and survives angular integration; it is not merely a large pointwise value.

This is a limitation of an absolute-value remainder estimate for the specific shared gate, not a lower bound for the signed index. The new result awaits independent review.

## Complement integral

Use the coupled contour in [finite-beta-coupled-gate-cycle.md](finite-beta-coupled-gate-cycle.md), with cutoff support $I=(-A,A)$ and plateau $J=[-B,B]$. Assume

$$
\frac12<B<A<\pi.
\tag{1}
$$

The stronger angular and radial assumptions needed to preserve the complete physical source can be imposed as in [finite-beta-coupled-regular-source.md](finite-beta-coupled-regular-source.md); they do not affect the obstruction below.

Let $\Omega_{N,y}$ be the original physical conditional top form, including its scalar factor and every $g_m$ with $m\ge2$, at

$$
\delta_N=\frac{\beta}{N^2},
\qquad
a=b=N\sqrt{g_1(\delta_N)y}.
\tag{2}
$$

The first-mode square root has positive real part. Define the absolute complement integral, including the radial Laplace weight, by

$$
\mathcal A_N(y)
=\frac{e^{-N^2y}}{N!}
\int_{\mathbb T^N\setminus J^N}
\left|(\boldsymbol z(1,\cdot))^*\Omega_{N,y}\right|.
\tag{3}
$$

A fixed angular interval $E$ can be chosen outside $\overline I$. Whenever $\theta_N\in E$, the shared cutoff is zero, its gradient is zero, and the complete pullback in (3) is exactly the original-circle density with Jacobian one. The other $N-1$ coordinates remain unrestricted.

## Uniform-clump energy

Put

$$
\chi=\operatorname{Re}\sqrt{g_1(0)},\qquad
\mu_a(d\theta)=\frac{\mathbf1_{[-a,a]}(\theta)}{2a}\,d\theta,
\qquad
\widehat\mu_a(m)=\frac{\sin(ma)}{ma}.
\tag{4}
$$

For $0<a<\alpha/2$, the support of $\mu_a$ has no scalar pair pole at the root. Its full conditional modulus energy, including the Laplace weight, is

$$
\mathcal E(y,a)
=2\chi\sqrt y\,\frac{\sin a}{a}-y
+\sum_{m\ge1}\frac{\cos(m\alpha)-1}{m}
\left(\frac{\sin(ma)}{ma}\right)^2
+\sum_{m\ge2}\frac{\operatorname{Re}g_m(0)}m
\left(\frac{\sin(ma)}{ma}\right)^2.
\tag{5}
$$

The scalar sum is absolutely convergent because its summand is $O(m^{-3})$. It is also the energy of the Haar logarithm plus the root scalar pair factor. The regular sum converges exponentially. Its coefficients are the original physical ones,

$$
g_m(0)=(1-\zeta^m)
\left[
1-\frac{(1-(p\zeta^2)^m)^2}{(1-p^m)^2}
\right],
\quad
\zeta=e^{2\pi i/5},
\quad p=e^{-\beta-i\pi/5}.
\tag{6}
$$

Only mode one is replaced by the linear conditional field. In particular, (5) does not take coefficientwise absolute values of the regular source.

For any fixed $a<B$ satisfying $2a<\alpha$,

$$
\boxed{
\liminf_{N\to\infty}\frac1{N^2}\log\mathcal A_N(y)
\ge\mathcal E(y,a).}
\tag{7}
$$

Here is a direct integrated proof. Place $N-1$ coordinates in disjoint intervals of width $N^{-3}$ centered at the equally spaced quantiles of $\mu_a$, and place the last coordinate in $E$. The logarithm of the product volume, including $1/N!$, is $-O(N\log N)$. On this set the shared cutoff and all its first derivatives vanish.

For the bulk coordinates, the logarithmic Vandermonde energy converges to its double integral against $\mu_a$. Explicitly, their separations are comparable to $|i-j|/N$, and the Riemann-sum error for the logarithmic singularity is $O(N\log N)$. The $N^{-3}$ perturbations change that estimate by $o(N^2)$. The scalar denominator is uniformly separated from zero on the bulk pairs because $2a<\alpha$; its pair energy therefore converges continuously as $\delta_N\to0$. The complete regular pair function converges uniformly on the unit circle.

The exterior coordinate is a fixed positive distance from the bulk support. Its Haar numerator is bounded below by a positive constant per pair. Its scalar denominator has modulus at most $2$, so its reciprocal cannot reduce the modulus by more than a fixed factor per pair. Its complete regular interaction and linear field cost at most $\exp[O(N)]$. Potentially small scalar denominators only increase the required lower bound. Diagonal scalar and regular factors contribute $\exp[O(N)]$, while the balanced scalar normalization, if applied, has logarithm $O(N\log N)$. Thus every term omitted from the bulk double-integral energy is $o(N^2)$, proving (7).

## Certified physical witness

Take

$$
y=3,\qquad a=\frac12,\qquad
M=40,\qquad r=e^{-\beta}.
\tag{8}
$$

The scalar tail in (5) obeys

$$
\left|
\sum_{m>M}\frac{\cos(m\alpha)-1}{m}
\left(\frac{\sin(ma)}{ma}\right)^2
\right|
\le\frac1{a^2M^2}.
\tag{9}
$$

For the regular tail, the numerator expansion gives

$$
|g_m(0)|\le\frac{12r^m}{(1-r^m)^2},
$$
$$
\left|
\sum_{m>M}\frac{\operatorname{Re}g_m(0)}m
\left(\frac{\sin(ma)}{ma}\right)^2
\right|
\le
\frac{12r^{M+1}}
{(M+1)(1-r)(1-r^{M+1})^2}.
\tag{10}
$$

The [192-bit Arb certificate](finite_beta_gate_complement.py) evaluates the first $40$ terms and subtracts (9)--(10). It proves

$$
\boxed{
\mathcal E(3,1/2)>1.48,
\qquad
P_*=\frac{3\beta}{2}<1.217,
\qquad
\mathcal E(3,1/2)-P_*>0.263.}
\tag{11}
$$

For orientation, the untruncated energy is approximately $1.4865605150763$; the rigorous result is the finite-sum bound (11). The same lower bound with a slightly smaller strict margin holds for $y$ in a fixed neighborhood of $3$, by continuity of (5). Hence integrating $\mathcal A_N(y)$ over that neighborhood preserves a rate strictly above $P_*$.

Consequently, even one exterior coordinate suffices to obstruct an absolute complement bound below the proposed pressure for this gate. A successful use of (3) must exploit its signed cancellation, modify the global deformation so that an exterior angle does not reset the entire bulk, or use a different decomposition. The exact contour identity and pole-clearance theorem remain valid.

The contact-based construction in [finite-beta-contact-local-cycle.md](finite-beta-contact-local-cycle.md) takes the second approach: isolated coordinates retain their prescribed height, and only resonant contact components require adjustment. The present witness therefore does not transfer automatically to that different cycle.
