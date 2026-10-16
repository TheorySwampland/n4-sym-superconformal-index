# Global Cardy limit of the canonical upper model

This note evaluates the leading high-temperature limit of the positive canonical upper model \(\mathcal C\) defined in [canonical-bound.md](canonical-bound.md). The maximization includes all four fugacity phases and every eigenvalue probability measure. The result closes the leading gap left by the unrestricted boson/fermion majorant. It does not evaluate the original complex index or provide a coefficient lower bound.

Cubic Bernoulli potentials and competing eigenvalue configurations also occur in the Cardy-index analyses of [Arabi Ardehali](https://arxiv.org/abs/1902.06619) and [Arabi Ardehali, Hong, and Liu](https://arxiv.org/abs/1912.04169). The bound used here is proved directly in [cardy-phase.md](cardy-phase.md), including the probability-measure constraint; no saddle-dominance statement from those papers is assumed.

## Statement

For positive electric potentials \(\beta_1,\beta_2,\beta_3\), write

\[
\omega_1=\beta_4>0,
\qquad
\omega_2=\beta_1+\beta_2+\beta_3-\beta_4>0,
\qquad w=\omega_1\omega_2.
\]

Let

\[
B_0(\beta)
=-\sum_i\log(1-e^{-\beta_i})
-\sum_{i<j}\log(1-e^{-\beta_i-\beta_j}).
\tag{1}
\]

As \(\omega_1,\omega_2\to0\), suppose

\[
wB_0(\beta)\longrightarrow0.
\tag{2}
\]

This condition holds for fixed positive ratios of the electric potentials to the angular potentials, and also when some electric potentials are polynomially smaller. No bounded ratio between \(\omega_1\) and \(\omega_2\) is required. Then

\[
\boxed{
\omega_1\omega_2\,\mathcal C(\beta)
\longrightarrow C_0:=\frac{\pi^3}{6\sqrt3}.
}
\tag{3}
\]

In particular, for equal angular potentials \(\omega_1=\omega_2=s\), this is \(\mathcal C\sim C_0/s^2\). The electric potentials may be unequal.

Even without condition (2), the following one-sided statement remains valid whenever both angular potentials tend to zero:

\[
\liminf\omega_1\omega_2\,\mathcal C(\beta)\ge C_0.
\tag{4}
\]

## Uniform tail estimate

For the exact single-letter function, the coefficientwise absolute-letter estimate in [entropy-bound-scan.md](entropy-bound-scan.md) gives

\[
|f_m|\le
\frac{U_m}{(1-e^{-m\omega_1})(1-e^{-m\omega_2})}
+\frac{e^{-m\omega_1}}{1-e^{-m\omega_1}}
+\frac{e^{-m\omega_2}}{1-e^{-m\omega_2}},
\]

where

\[
U_m=\sum_i e^{-m\beta_i}
+\sum_{i<j}e^{-m(\beta_i+\beta_j)}\le6.
\]

Using \((1-e^{-x})^{-1}\le1+x^{-1}\) and \((e^x-1)^{-1}\le x^{-1}\),

\[
\frac{w|f_m|}{m}
\le\frac{wU_m}{m}
+\frac{7(\omega_1+\omega_2)}{m^2}
+\frac6{m^3}.
\tag{5}
\]

The terms contributing positively to the canonical energy obey \((\operatorname{Re}f_m-1)_+\le|f_m|\). Thus, uniformly over all phases and probability measures,

\[
w\sum_{m>M}\frac{(\operatorname{Re}f_m-1)_+}{m}|\rho_m|^2
\le wB_0(\beta)
+7(\omega_1+\omega_2)\sum_{m>M}\frac1{m^2}
+6\sum_{m>M}\frac1{m^3}.
\tag{6}
\]

Under (2), the upper limit of the right side can be made arbitrarily small by sending \(M\to\infty\). This is the uniform estimate needed before maximizing phases. It also handles electric potentials approaching the fugacity boundary faster than the angular potentials, provided (2) holds.

## Complete phase classification

Take any sequence of nearly maximizing phases and eigenvalue measures as the potentials tend to zero. Compactness allows subsequences on which the unit phases of \(p,q,x_i\) converge and \(\rho\) converges weakly.

For a fixed Fourier mode \(m\), a nonzero limit of \(w(f_m-1)\) is possible only when both limiting angular phases satisfy \(p_0^m=q_0^m=1\). If there is no such positive integer, every fixed-mode limit vanishes, and (6) bounds the normalized energy above by zero.

Otherwise let \(k\) be the joint order of the limiting angular phases. Only multiples \(m=kn\) can contribute. Write the angular phase displacements from these limiting roots as \(\varphi_p,\varphi_q\). If either \(|\varphi_p|/\omega_1\) or \(|\varphi_q|/\omega_2\) is unbounded along a subsequence, all its fixed-mode normalized contributions again vanish. This follows from

\[
|1-e^{-m\omega+i m\varphi}|
\asymp m\sqrt{\omega^2+\varphi^2}
\]

near a fixed resonant mode, while the numerator stays bounded.

It remains to consider finite limits

\[
u=\lim\varphi_p/\omega_1,
\qquad v=\lim\varphi_q/\omega_2.
\]

Let \(\delta_i\) denote the limiting phase of \(x_i^k\), divided by \(2\pi\). Balancing implies \(\sum_i\delta_i=0\) modulo one. At a resonant mode,

\[
\prod_i(1-e^{2\pi i n\delta_i})
=-2i\sum_i\sin(2\pi n\delta_i),
\]

and hence

\[
\lim w\,\operatorname{Re}(f_{kn}-1)
=-\frac{2(u+v)}{(1+u^2)(1+v^2)}
\frac{\sum_i\sin(2\pi n\delta_i)}{k^2n^2}.
\tag{7}
\]

Push the limiting eigenvalue measure forward under multiplication by \(k\); its \(n\)-th Fourier moment is \(\rho_{kn}\). After including the energy factor \(1/(kn)\), every possible nonzero subsequential leading energy is therefore bounded by

\[
\frac1{k^3}
\left[-\frac{2(u+v)}{(1+u^2)(1+v^2)}\right]
\mathcal F(\delta,\widetilde\rho),
\tag{8}
\]

where

\[
\mathcal F(\delta,\rho)
=\sum_{i=1}^3\sum_{n\ge1}
\frac{\sin(2\pi n\delta_i)}{n^3}|\rho_n|^2.
\]

The tail estimate (6) justifies taking the full sum after this finite-mode limit. This classification also covers irrational limiting angular phases, roots whose orders grow without bound, and displacements from roots on scales different from the angular radii.

## Sharp eigenvalue and phase bound

The elementary kernel proof in [cardy-phase.md](cardy-phase.md) establishes

\[
|\mathcal F(\delta,\rho)|\le\frac{2\pi^3}{27}
\tag{9}
\]

for every probability measure and every balanced phase triple. The favorable phase chamber is bounded by its clumped value. In the opposite chamber the difference-measure constraint gives a strictly smaller bound: its normalized cubic integral is at most \(3/32\), compared with \(1/9\) in the favorable chamber. A pointwise pair-kernel estimate would miss this distinction and is insufficient for the sharp constant.

The remaining angular factor satisfies

\[
\sup_{u,v\in\mathbb R}
\frac{2|u+v|}{(1+u^2)(1+v^2)}
=\frac{3\sqrt3}{4},
\tag{10}
\]

with equality at \(u=v=\pm1/\sqrt3\). Equations (8)–(10) bound every subsequential upper limit by

\[
\frac1{k^3}\frac{3\sqrt3}{4}\frac{2\pi^3}{27}
\le\frac{\pi^3}{6\sqrt3}.
\]

Thus no other angular root sector or eigenvalue distribution can increase the leading constant.

## Matching smooth measure

Choose

\[
p=e^{-\omega_1-i\omega_1/\sqrt3},
\qquad
q=e^{-\omega_2-i\omega_2/\sqrt3},
\]

and

\[
x_i=e^{-\beta_i}
\exp\!\left[i\left(\frac{2\pi}{3}
-\frac{\omega_1+\omega_2}{3\sqrt3}\right)\right].
\tag{11}
\]

These satisfy the exact balancing relation. A point eigenvalue measure has infinite negative Haar energy at fixed potentials, so it is not used directly. Instead fix \(0<r<1\) and take the Poisson-kernel probability measure, with \(\rho_m=r^{|m|}\). Its energy is finite. For this fixed measure, the exponential moment decay and (5) justify the normalized limit even without (2). The bare electric contribution is bounded by \(6w\sum r^{2m}/m\to0\), and the normalized Haar term also tends to zero. One obtains

\[
\lim w\mathcal E_{\beta,\theta}(\rho)
=\frac{3\sqrt3}{4}
\sum_{m\ge1}\frac{3\sin(2\pi m/3)}{m^3}r^{2m}.
\]

Letting \(r\uparrow1\) gives \(C_0\). This proves the unconditional lower statement (4). Together with the global upper argument under (2), it proves (3). Haar repulsion has therefore been retained throughout; the singular clump is only a limit taken after the normalized high-temperature estimate.

## Optimized large-charge upper bound

Define the canonical coefficient upper function

\[
U_{\mathcal C}(\alpha)
=\inf_{\beta}\bigl[\mathcal C(\beta)+\beta\cdot\alpha\bigr].
\tag{12}
\]

Fix \(u=(u_1,u_2,u_3,v)\in\mathscr D\), and set

\[
m=\min_i u_i>0,
\qquad M=m(m+v)>0.
\]

Then

\[
\boxed{
U_{\mathcal C}(Tu)
=3(C_0M)^{1/3}T^{2/3}+o(T^{2/3})
=\pi\sqrt3\left(\frac M2\right)^{1/3}T^{2/3}
+o(T^{2/3}).
}
\tag{13}
\]

For the upper bound, minimize

\[
\frac{C_0}{\omega_1\omega_2}
+T[(m+v)\omega_1+m\omega_2].
\]

Its positive minimizing angular potentials are of order \(T^{-1/3}\). Assign electric potential \(T^{-1}\) to two coordinates, and assign the remaining amount \(\omega_1+\omega_2-2T^{-1}\) to a coordinate attaining \(m\). Condition (2) holds, and the additional cost from the two other coordinates is \(O(1)\). Equation (3) and the elementary two-variable minimization give the upper side of (13).

For the lower bound, any near-minimizing sequence can be restricted to objective \(O(T^{2/3})\), by the construction just given. Since \(\mathcal C\ge0\), the exact cost identity

\[
\beta\cdot Tu
=T\left[(m+v)\omega_1+m\omega_2
+\sum_i\beta_i(u_i-m)\right]
\tag{14}
\]

forces \(\omega_1,\omega_2=O(T^{-1/3})\). The unconditional lower statement (4) then applies, whether or not some electric potential is extraordinarily small. Thus the objective is bounded below by

\[
\frac{C_0-o(1)}{\omega_1\omega_2}
+T[(m+v)\omega_1+m\omega_2]
\ge3[(C_0-o(1))M]^{1/3}T^{2/3},
\]

which completes (13).

The geometric large-charge theorem in [entropy-bound-scaling.md](entropy-bound-scaling.md) has exactly the same leading coefficient. Consequently this sharper canonical model replaces the unrestricted Fock-majorant ratio \(1.283656615\ldots\) by one on every fixed interior ray:

\[
\frac{U_{\mathcal C}(Tu)}{\widehat s_{\mathrm{dress}}(Tu)}\longrightarrow1.
\tag{15}
\]

In particular, for the exact index's upper local rate \(s_+\), the already established coefficient inequality \(s_+\le U_{\mathcal C}\) gives the one-sided result

\[
\limsup_{T\to\infty}
\frac{s_+(Tu)}{\widehat s_{\mathrm{dress}}(Tu)}\le1.
\tag{16}
\]

## Scope of the result

The asymptotic pressure above is the positive model obtained after taking the modulus of the gauge integrand and retaining Haar repulsion. It is not a proof that the original complex index attains this pressure. Equation (16) is a matching leading upper bound in an additional large-intensive-charge limit; it supplies neither a lower bound nor equality at any fixed \(\alpha\).

The order of limits is preserved: \(s_+(\alpha)\) is the question's already-defined large-rank local rate, and only then is its argument scaled by \(T\). No interchange of rank and charge limits is asserted. A fixed-point counterexample using (12) would require controlled finite-potential corrections that lower the upper certificate strictly below the geometric entropy. The leading Cardy constant alone cannot decide that comparison.
