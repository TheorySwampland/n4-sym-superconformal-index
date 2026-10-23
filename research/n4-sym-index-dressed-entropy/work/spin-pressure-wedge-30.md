# A sharp spin pressure wedge

Date: 2026-10-23. This independent extreme-spin route gives a sharp global scalar-cost bound on the prescribed gravitational entropy and a fixed-radius falsification criterion for the actual coefficient window. It also supplies an explicit obstruction to proving the resulting confinement requirement by taking the modulus inside the gauge integral. The criterion has not been verified for the signed index, so the original proposition remains unresolved by this route.

The [entry](../ENTRY.md) and [authoritative input](../input/81-n4-sym-index-dressed-entropy.md) were read in full. The companion [spin-dressing calculation](spin-dressing-chiral-bound-30.md) gives an exact angular-dressing plateau and the improved chiral coefficient majorant. The deductions below do not assume a black-hole saddle or interchange the rank limit with a charge or fugacity limit.

## Sharp scalar cost

Put

\[
\tau_{\rm spin}=\pi\sqrt{\frac2{\sqrt3}-1}
=1.2356508869574592\ldots.
\]

For every \(\alpha=(a_1,a_2,a_3,v)\) in the closed support cone, with \(U=a_1+a_2+a_3\), the exact gravitational comparison obeys

\[
\boxed{\widehat s_{\rm dress}(\alpha)
\le\tau_{\rm spin}\min(U,U+3v).}\tag{1}
\]

The constant is optimal. Sharpness requires a multiscale family in which the large spin difference is of order the square of the scalar charges; it is not seen by the existing fixed-interior-ray high-density asymptotic.

To prove (1), consider a positive-entropy feasible core and put

\[
u_i=q_i+j_2>0,\qquad U_b=\sum_i u_i,\qquad z=j_2.
\]

The sheet equation gives the exact identity

\[
A=\frac{u_1u_2u_3}{U_b+1/2-2z}-z^2.\tag{2}
\]

The electric pair inequalities imply \(2z\le u_i+u_j\), and hence \(z\le U_b/3\). Thus both denominators below are positive. Arithmetic-geometric mean and removal of the positive \(1/2\) give

\[
\frac A{U_b^2}
<\frac1{27(1-2t)}-t^2,
\qquad t=\frac z{U_b}\le\frac13.\tag{3}
\]

The right side reaches its global maximum on \(( -\infty,1/3]\) at

\[
t_* =\frac{2-\sqrt3}{6},\qquad
\max\left\{\frac1{27(1-2t)}-t^2\right\}
=\frac{2\sqrt3-3}{12}.\tag{4}
\]

For example, differentiating gives the equation \(27t(1-2t)^2=1\), whose roots are \((2-\sqrt3)/6,1/3,(2+\sqrt3)/6\); the function tends to minus infinity at the left endpoint and vanishes at \(t=1/3\). Equations (3) and (4) imply \(s_{\rm BH}<\tau_{\rm spin}U_b\). Feasibility gives \(U_b\le U\). Interchanging the two spins gives the second bound with \(U+3v\). Closure and the zero-entropy case follow by continuity.

For sharpness, take equal projected electric charges \(a_i=a\), and the exact angular-plateau core of the companion note. Its smaller spin \(z_a\) is the smallest positive root of

\[
z_a(3a+1/2-2z_a)^2=a^3.
\]

As \(a\to\infty\),

\[
\frac{z_a}{a}\longrightarrow1-\frac{\sqrt3}{2},\qquad
\frac{A_a}{9a^2}\longrightarrow\frac{2\sqrt3-3}{12}.
\]

Choose \(v\) at or above the explicit angular-dressing threshold of that core. Then \(\widehat s_{\rm dress}(a,a,a,v)/(3a)\to\tau_{\rm spin}\), proving optimality.

## Consequence for the exact coefficient problem

Fix scalar and angular decay parameters

\[
\theta\ge\tau_{\rm spin},\qquad 0<\omega<3\theta,
\qquad \beta=(\theta,\theta,\theta,\omega).\tag{5}
\]

These are admissible fixed radii, with \(|x_i|=e^{-\theta}\), \(|p|=e^{-\omega}\), and \(|q|=e^{-3\theta+\omega}\). Equation (1) gives

\[
\widehat s_{\rm dress}(\alpha)-\beta\cdot\alpha\le0
\quad(\alpha\in C).\tag{6}
\]

For \(v\ge0\), use the first term in (1), then add the nonnegative cost \(\omega v\). For \(v\le0\), write

\[
\beta\cdot\alpha
=\theta(U+3v)+(3\theta-\omega)(-v),
\]

and use the second term in (1). Hence the gravitational canonical pressure is exactly zero throughout (5), the vacuum giving the matching lower value.

Define the actual signed-coefficient norm

\[
Z_N(\beta)=\sum_a|c_N(a)|e^{-\beta\cdot a}.
\]

The existing [Macdonald cycle estimate](macdonald-cycle.md) supplies zero local absolute-coefficient rate on every support facet, with the rank limit taken first. Subject to that previously established boundary theorem, the universal equality in the input would imply

\[
\boxed{\lim_{N\to\infty}\frac1{N^2}\log Z_N(\beta)=0
\quad\text{for every fixed }\beta\text{ in (5)}.}\tag{7}
\]

Here the passage from local windows to the full norm is justified, rather than presumed. On each compact subset of \(C\), cover by finitely many sufficiently small windows. The claimed interior upper rate, the boundary theorem, and (6) bound the weighted mass of each window by \(\exp(o(N^2))\). A fixed finite cover preserves this upper rate. For the tail use the rank-uniform Fock majorant from [the envelope note](envelope.md). There is \(\kappa_\beta>0\) such that \(\beta\cdot a\ge\kappa_\beta h(a)\) on the support cone, where \(h=2\sum_i a_i+3a_4\). Therefore

\[
\sum_{h(a)>RN^2}|c_N(a)|e^{-\beta\cdot a}
\le\exp\left\{N^2\left[H(\beta/2)-\frac{\kappa_\beta R}{2}\right]\right\}.\tag{8}
\]

Choose \(R\) large before taking the rank limit. The vacuum coefficient is one, so the lower rate in (7) is zero as well.

Consequently a sufficient falsification target is

\[
\boxed{\limsup_NN^{-2}\log|\mathcal I_N(z_*)|>0}
\tag{9}
\]

at any one fixed point \(z_*\) of a torus (5). Indeed \(|\mathcal I_N(z_*)|\le Z_N(\beta)\), so (9) contradicts (7). This would force a failure of the original equality at some fixed interior \(\alpha\): exponential tail tightness gives a compact charge subsequence, and the boundary-zero estimate excludes a boundary limit. No limit \(\alpha=\alpha_N\) is substituted for the required fixed-charge statement. A direct lower bound on \(Z_N\), or on its squared-coefficient version, would work equally well.

Equation (9) is a condition on the full signed integral or already-signed coefficients. A positive real part of one formal saddle, or a positive modulus upper-bound energy, is not sufficient.

## Explicit obstruction to a modulus proof

Even deep inside the scalar-cost wedge, the positive eigenvalue model obtained by taking the modulus of the integrand develops arbitrarily large pressure near the angular boundary. Thus that model cannot prove (7).

Take the fixed scalar decay \(\theta_0=5/4>\tau_{\rm spin}\), put \(r=e^{-5/4}\), and choose

\[
x_1=x_2=x_3=ir,\qquad
p_\varepsilon=e^{-\varepsilon(1+i k)},\qquad
q_\varepsilon=-ir^3e^{\varepsilon(1+i k)}.\tag{10}
\]

Balancing holds exactly. For any sufficiently small fixed \(\varepsilon>0\), all five moduli are strictly below one, and the decay tuple is \((5/4,5/4,5/4,\varepsilon)\) in (5). Write

\[
\frac{(1-ir)^3}{1+ir^3}=A_0-iB_0,
\]

where

\[
A_0=\frac{1-3r^2-3r^4+r^6}{1+r^6}>0,
\qquad
B_0=\frac{3r(1-r^4)}{1+r^6}>0.
\]

Choose \(k=2A_0/B_0\). Expanding only in the additional parameter \(\varepsilon\), after the fixed-rank family of torus points has been defined, gives

\[
\Re(f_1-1)
=\frac{A_0}{(1+k^2)\varepsilon}+O(1)>0.\tag{11}
\]

Numerically \(A_0\approx0.73367846\), \(B_0\approx0.85325111\), \(k\approx1.71972460\), and \(A_0/(1+k^2)\approx0.18539159\). The nonnegative gauge density

\[
d\rho(\phi)=\frac{1+\cos\phi}{2\pi}\,d\phi
\]

has only one nonzero Fourier mode, \(\rho_1=1/2\). Its energy in the Haar-retaining modulus model of [canonical-bound.md](canonical-bound.md) is therefore

\[
\mathcal E(\rho)=\frac{\Re(f_1-1)}4
=\frac{A_0}{4(1+k^2)\varepsilon}+O(1).\tag{12}
\]

This is positive and unbounded as the angular decay tends to zero, while the gravitational pressure remains zero. It proves that the familiar pointwise-integrand comparison is insufficient in this specific new regime. It gives no lower bound on the actual signed index.

## Status of the independent route

The exact angular plateau and the improved chiral coefficient theorem in the companion note provide an actual comparison target and a strictly stronger rigorous coefficient bound. The sharp global threshold (1) and the fixed-torus criterion (9) identify a different potential counterexample route from the two-scalar corner: demonstrate positive signed rank pressure while all three electric radii are small and one angular radius is close to one.

The missing step is full-index control at one fixed member of (10), or another point in (5). The explicit modulus instability (12) does not supply it. No counterexample or new coefficient-equality phase has been established.

The [commensurate one-nome follow-up](one-nome-bethe-cancellation-30.md) constructs an off-wall positive action at a fixed point of this wedge and certifies its maximum within the displayed Bethe action family. It also proves that the full signed index has zero pressure at a nearby control point where that action remains positive. Thus this additional calculation makes the cancellation issue concrete without closing the target lower bound.
