# A time-domain obstruction with several channels

The [optical contour theorem](optical.md) uses a scalar reciprocal and a boundary monodromy relation. Here is a different obstruction using retarded waves directly. It permits coupled channels, noninteger indicial powers and a potential continued on a cover. The essential geometric quantities are **all forward differences on a complex path**. The proof uses the wave domain of dependence and smooth source and receiver functions, so a pointwise bound at a characteristic front is unnecessary.

This is an exact implication for local wave descriptions with the assumptions below. The hypothesized wave dynamics and the uniform estimates for the finite-coupling gauge theory remain unproved.

## Thermal and wave hypotheses

Use $t$ in units of $\beta$ and put $a=(1+i)/4$. Thus $t_*=2a$ is the retarded time of the target $z_b=t_*+i/2$. Along a sequence of finite couplings going to infinity, suppose the positive-time separated kernel
$$
 \mathcal R_j(t)=-i[C_j(t+i/2)-C_j(t-i/2)]
 \tag{1}
$$
is given by the boundary response of the following causal problem, up to a fixed nonzero multiplier. The brackets in (1) use the physical boundary values. It suffices to have the identification in distributions for $t$ close to $1/2$. We use the zero-spatial-momentum response **after** the limits of [#116](../input/problem.md). If the postulated extensions exist with one positive width, the right side of (1) is holomorphic in a common neighborhood of $[1/2,2a]$. Near the lower endpoint the lower strip edge is obtained by conjugating the continuation at the upper edge, using the real time symmetry. Farther up, the second term is already in the physical strip. The classical kernel has principal part $\pi^2/[6(t-2a)^3]$ and is regular along the rest of the segment, by [the fixed-normalization benchmark](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/classical-benchmark.md).

Assume the response is the first channel of
$$
 (\partial_t^2-\partial_x^2+V_j(x))\Psi=0,\qquad
 V_j(x)=C_j^{\rm rad}/x^2+B_j(x),\qquad x>0,
 \tag{2}
$$
with vanishing past data. Here $C_j^{\rm rad}$ is a real diagonal matrix with first entry $3/4$ and other entries at least $3/4$. The symbol $C_j$ without the superscript still denotes the two-sided correlation. Prescribe the $x^{-1/2}$ coefficient of the first component as source, take the regular (Friedrichs) condition in the other channels, and read the $x^{3/2}$ coefficient in the first at later separated times. Equivalently one can use the Green pairing below. Real contact terms play no role.

We start with a fixed finite number of channels, $C_j^{\rm rad}$ converging, and $B_j$ converging holomorphically on the compact lifted spatial regions specified next. At zero assume $B_j$ uniformly bounded, with its first row and column $O(|x|^\eta)$ for some $\eta>0$ on the required sectors. These convenient conditions simplify the source lifts. In the limit the first channel is decoupled and is the classical current wave. The later [mass estimate](mass.md) permits an unbounded set of masses under different uniform hypotheses.

## The optical coordinate and the spatial region

For the classical channel in (2), with the horizon and AdS radii set to one before scaling time by $\beta=\pi$, the inverse-radius coordinate $q$ satisfies
$$
 x=\pi^{-1}\int_0^q\frac{du}{1-u^4},\qquad
 V_*(x)=\pi^2\left(\frac3{4q^2}+\frac{q^2}{2}-\frac{5q^6}4\right).
 \tag{3}
$$
This is [the classical current potential](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/current-string-scale.md#classical-current-equation) in the indicated units. Near zero $V_*=3/(4x^2)+O(x^2)$. At $x=a\xi$ put $q=e^{i\pi/4}v$. Then
$$
 \frac{dv}{d\xi}=\frac{\pi}{2\sqrt2}(1+v^4),\qquad v(0)=0 .
$$
The real solution blows up at $\xi=1$ since $\int_0^\infty(1+v^4)^{-1}dv=\pi/(2\sqrt2)$. The inverse has nonnegative Taylor coefficients by the differential equation. Its radius is exactly one: any smaller finite radius would have a positive-real singularity by the nonnegative series theorem. Also $q$ has no other zero in this disc. An integral of $du/[\pi(1-u^4)]$ around a closed path is in $(\mathbb Z+i\mathbb Z)/2$ by residues, and the solution cannot meet an equilibrium $u^4=1$ at finite $x$. A nontrivial return to zero is therefore at least $1/2$ away in $x$. At $\xi=1$ the inverse has a convergent Puiseux expansion from the integral at $v=\infty$, with $v$ of order $(1-\xi)^{-1/3}$.

It suffices that $B_j(a\xi)$ converge on the needed compact subsets of the lifted domain consisting of $0<|\xi|<1$ and a small punctured neighborhood of $\xi=1$ glued on the incoming branch. Only a sector about the radial path from the positive real $x$ axis to $x=a$ and the two nearby determinations at $\xi=1$ will be used. More precisely, for every sufficiently small **fixed** end circle we only need neighborhoods of the compact path differences defined below, with the stated uniform estimate as $x\to0$. Thus the coefficient domains may omit shrinking neighborhoods of the singular point. No hypothesis on transport around the AdS boundary or a far horizon is required.

## Two characteristics

Set $s=(t+x)/2$, $r'=(t-x)/2$ and on real variables $0\le v\le u\le1$ change
$$
 s=\gamma(u),\quad r'=\gamma(v),\qquad T=u+v,\quad X=u-v .
$$
Here $\gamma$ denotes a path, unrelated to the parameter of [the fixed-temperature model](scale.md). When real and increasing this is an ordinary change of variables. For complex paths it will define a holomorphic deformation. Write $H_0=-\partial_X^2+C_j^{\rm rad}/X^2$ on the half-line. The transformed operator on the characteristic diamond is
$$
 \begin{aligned}
 \mathcal L_\gamma &= \partial_T^2+H_0+W_\gamma(T,X),\\
 W_\gamma &=
 \gamma'(u)\gamma'(v) B_j(\gamma(u)-\gamma(v))\\
 &\quad+C_j^{\rm rad}\left[
 \frac{\gamma'(u)\gamma'(v)}{(\gamma(u)-\gamma(v))^2}
                      -\frac1{(u-v)^2}\right].
 \end{aligned}
 \tag{4}
$$
This follows by transforming $\partial_s\partial_{r'}$. The apparent singularity in brackets is removable on the diagonal by Taylor expansion at the midpoint, provided the path is smooth and the divided differences are bounded away from zero. In particular the inverse-square coefficient is unchanged. This is useful for the Maxwell index and for noninteger masses.

Choose $0<r\ll1$ and let $h=r/1000$. Use a real smooth function $g$ vanishing on $[0,2h]$ and $[1-2h,1]$, equal to $-u$ on $[4h,1/5]$ and $1-u$ on $[4/5,1-4h]$, with the same weak signs near the ends. Smoothly join in the middle. One may take
$$
 |g'|\le C,\qquad |g''|\le C/h
$$
with the second derivative uniformly bounded outside the two short transition zones. Put
$$
 \gamma(u)=\zeta u+\eta_0 g(u),\qquad \zeta=a\xi .
$$
Start with $\eta_0=0$ and $\zeta$ real near $1/4$. Follow the allowed segment in $\zeta$ toward $a$ and move to $\xi=1-r$ inside the open unit disc. The small terminal adjustment is inside the assumed common neighborhood for $r$ small enough. At $\xi=1-r$ turn on $\eta_0=\pm i a\epsilon$ continuously from zero, with $\epsilon=r^{1/4}$. Traverse the upper semicircle of $|\xi-1|=r$ with the plus sign and the lower with the minus sign. These are two continuations from the same initial data.

Every forward difference $x=\gamma(u)-\gamma(v)$ stays in the asserted coefficient region and avoids the first singularity for $u>v$. Here are quantitative details. The divided difference is $\zeta+O(\epsilon)$, uniformly nonzero. Put $D=1-(u-v)$. On the upper semicircle,
$$
 x/a=\xi(1-D)+i\epsilon(g(u)-g(v)).
$$
If $D\ge 2r$ the real part alone gives distance at least $D/2$ to one. If $D\le r/4$, either $|\Re(\xi-1)|\ge r/2$ and the real part suffices, or the imaginary part has size at least $c r$ since $g(u)-g(v)\ge0$. For $r/4\le D\le2r$ at least one of $1-u,v$ is at least $r/8$, and $g(u)-g(v)\ge D/2$. The imaginary part gives distance at least $\epsilon D/2$. Reflection gives the same estimates on the lower path. At $\xi=1-r$ the real part handles the whole homotopy turning on the bend. For points with $D$ bounded away from zero the differences stay strictly inside the unit disc in $\xi$ for all sufficiently small $r$. Those near one use the local punctured neighborhood if necessary. The straight incoming path has $|\xi|<1$. These facts also give analytic lifts along the deformation and on small parameter neighborhoods. In particular, although at the real point beyond one opposite branches can occur, no forward difference is forced through the singularity. Uniform estimates for (4) at this stage can depend arbitrarily on the fixed $r$.

## Separated boundary pairing

Let $f$ and $b$ be real smooth nonnegative functions with integral one supported, respectively, in $(h,2h)$ and $(2-2h,2-h)$. Use a spatial cutoff $\chi$ equal to one near zero and supported in $X<h/4$. Define
$$
 E_f=\chi(X)\left[X^{-1/2}f(T)
              +\tfrac12 X^{3/2}\log X\, f''(T)\right]e_1,\qquad
 F_f=\mathcal L_\gamma E_f ,
$$
and define $E_b,F_b$ in the same way using the transposed operator for $b$. The first-component inverse-square operator sends $X^{3/2}\log X$ to $-2 X^{-1/2}$. On the two supports $\gamma$ is affine on both characteristics, so the bracket in (4) vanishes and the potential acting on the first component after the inverse-square subtraction is $O(X^\eta)$. Thus both $F_f,F_b$ are in $L^1_T L^2_X$ with holomorphic parameter dependence and uniform bounds on the fixed path neighborhoods. Finite powers of logarithms with an arbitrarily small reduction of $\eta$ would also be harmless.

Let $\mathcal G_\gamma$ be the retarded wave inverse with homogeneous Friedrichs boundary. The relevant pairing is
$$
 \mathcal J_j(\zeta,\eta_0)=
 \frac12\int F_b^t\,\mathcal G_\gamma F_f\,dT\,dX .
 \tag{5}
$$
Use a bilinear transpose for analytic parameters. To check the formula for a real path write $U=E_f-\mathcal G_\gamma F_f$. It solves the driven boundary problem. In $\int(\mathcal L_\gamma^t E_b)^t U$ the boundary form is $-2\int b\, U_{\rm resp}$, from the two powers $-1/2,3/2$ at zero. The lifts have disjoint time supports, giving (5) for the response. This can also serve as the weak definition of the boundary output. Since both ends of $\gamma$ agree with $\zeta u$, the physical solution is pulled back with factor $\zeta^{1/2}$ for the input $f(t/\zeta)$. The resulting output scales by $\zeta^2$. Thus up to the stipulated fixed multiplier,
$$
 \mathcal J_j(\zeta,\eta_0)
      =\zeta^3\int b(T)f(S)\mathcal R_j(\zeta(T-S))\,dS\,dT .
 \tag{6}
$$
The formula is first for real $\zeta$ near $1/4$ and sufficiently small real $\eta_0$. The parts of the time axis away from the two supports carry zero source and no test. The local logarithmic contact convention hence disappears.

For bounded (4), construct $\mathcal G_\gamma$ by the Volterra series around $\sin((T-S)\sqrt{H_0})/\sqrt{H_0}$. The free operator has norm at most $T-S$ on $L^2$ for $0\le S\le T$. Bounded potentials cost their $L^1_T L^\infty_X$ norm with the ordered integrals giving factorial denominators. Coefficients outside the diamond $0\le X\le\min(T,2-T)$ can be extended by zero for this perturbation argument. Finite propagation speed makes the pairing insensitive to that extension. For the Friedrichs operator this follows, for instance, by form approximation with bounded nonnegative truncations of the diagonal inverse-square potential and strong convergence of the wave propagators. The same support property holds with bounded time-dependent terms by the ordered expansion. The input and output lie strictly inside the diamond. At fixed finite channel count and converging positive coefficients of the inverse-square term, the free forms have the same domain by Hardy's inequality and the propagators converge strongly. The pairing therefore converges locally uniformly in parameter neighborhoods along each of the two deformations.

If the assumed common thermal continuation exists, the right side of (6) is holomorphic on the required connected parameter neighborhoods and all the way across the small end disc. Indeed $T-S=2+O(h)$ and $\zeta$ follows half the prescribed retarded segment up to the small adjustment and circle. The identity theorem from the real initial set gives (6) for each member along the deformations. This use of holomorphy is individual in $j$ and does not require bounds on the postulated thermal extension.

## The contradiction

Integrate (6) against $(\zeta-a)^2 d\zeta/(2\pi i)$ on the circle $|\zeta-a|=|a|r$, using the two paths above. If there is one common thermal width along a subsequence, the integral is zero by the right side of (6). For fixed small $r$, convergence of the wave pairing on the two arcs gives the corresponding integral of the classical limit. Its continued expression on each arc is determined by the known classical answer. In particular every shifted pole $\zeta=2a/(T-S)$ is strictly inside the circle, and none is on the incoming continuation paths. All other classical singularities stay away.

The classical integral is nonzero for all sufficiently small $r$. For fixed $T,S$ the pole contribution is a nonzero constant times
$$
 \frac1{2(T-S)^3}
 \left.\frac{d^2}{d\zeta^2}\big[(\zeta-a)^2\zeta^3\big]
        \right|_{\zeta=2a/(T-S)} .
$$
This converges uniformly to $a^3/8$ as $h\to0$; the normalized test averages preserve this nonzero limit. The regular part contributes zero. The contradiction proves that no common width exists for these wave descriptions.

The argument needs convergence of the boundary pairing near the circle. It does not require a bound for the wave in the omitted neighborhood of $x=a$. In particular a fixed number of channels of bounded mass and with holomorphically converging coefficients on the indicated regions cannot remove the obstruction. It is a separate issue whether the complete string theory admits these reductions or estimates.
