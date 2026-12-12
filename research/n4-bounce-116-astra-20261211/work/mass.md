# Allowing arbitrarily heavy channels in the wave argument

A bound for every **fixed** finite-dimensional system in [the time-domain theorem](wave.md) would not control even one extra field whose AdS mass diverges with the coupling. Here a positive real comparison potential on the diagonal optical ray allows the loss of exponential mass weight to be made **arbitrarily small**. Consequently the obstruction persists for some families with infinitely many channels in the limit. The required estimates of mixing in the actual string problem are open.

## Form of the result

Keep (1)–(3) of [the wave argument](wave.md#thermal-and-wave-hypotheses), including the matching on a real time interval and the nonzero fixed normalization. Start with any finite number of channels at each label, with no uniform upper bound on that number. Let $M_j$ be diagonal with entries at least one, first entry one and no upper bound on the largest. Write
$$
 \begin{aligned}
 F(x)&=\pi^2\frac{1-q(x)^4}{q(x)^2},\qquad
 B_*(x)=V_*(x)+1/(4x^2)-F(x),\\
 V_j(x)&=-\frac{1}{4x^2}\mathbf 1+M_j^2 F(x)
               +B_*(x)e_1e_1^t+D_j(x).
 \end{aligned}
 \tag{1}
$$
The $q,V_*$ here are the classical functions in [the optical coordinate](wave.md#the-optical-coordinate-and-the-spatial-region). This is the mass coefficient of a classical minimally coupled AdS field in the stated optical units. We use it as a reference term in (1). Deviations, including changes to the diagonal masses away from the boundary, may enter $D_j$. At the boundary $F=1/x^2+O(x^2)$ and $B_*=O(x^2)$.

Assume for each individual system the ordinary boundedness and holomorphic continuation requirements of the wave argument for its regular part along the fixed path differences, eventually in $j$ for each fixed end circle. We require **uniform** estimates only for the circle paths. For some $\sigma_0>0$ assume there
$$
 \sup_{0\le\sigma\le\sigma_0}
 \|e^{\sigma M_j}D_j(x)e^{-\sigma M_j}M_j^{-2}\|
            \ \longrightarrow\ 0 ,
 \tag{2}
$$
uniformly at each fixed small circle, in the operator norm on the channel Hilbert space. Use the same condition for the transpose, or at least require its first column to converge in the weighted norm. Near zero require the first columns of $D_j,D_j^t$ in this weighted norm to be $O(|x|^\eta)$ uniformly for some $\eta>0$. The limits may be arbitrarily slow as functions of $j$ for a fixed circle. No rate as a function of the radius is required. These are sufficient conditions. A positive mass gap alone does not imply (2).

Then no common positive width is possible for this sequence. In (2) **any fixed positive** $\sigma_0$ suffices. The isolated classical mass term can be changed by a perturbation tending to zero in the same weighted sense. The proof also permits an extra block acting only among the other channels when it is uniformly bounded in the conjugated norms without the $M_j^{-2}$ factor.

## Diagonal optical ray

Use the real diamond and circle paths of [the two-characteristic construction](wave.md#two-characteristics), with $a=(1+i)/4$, bend size $\epsilon=r^{1/4}$ and affine zones of width at least $2h$, $h=r/1000$. The special property of the classical mass is
$$
 F_+(X)=a^2 F(aX)=\frac{\pi^2}{8}\frac{1+v(X)^4}{v(X)^2}>0
 \qquad(0<X<1).
$$
Here $q(aX)=e^{i\pi/4}v(X)$, with $v$ real positive as in that construction. Thus $F_+\ge c X^{-2}$ for some $c>0$ and $F_+-X^{-2}$ is bounded near zero. At one its growth is $O((1-X)^{-2/3})$.

With $u=(T+X)/2$, $v=(T-X)/2$ now denoting the two characteristics, $d(T)=\min(T,2-T)$ and $0<X\le d(T)$, define
$$
 \Delta_\gamma(T,X)=\gamma'(u)\gamma'(v)F(\gamma(u)-\gamma(v))-F_+(X).
$$
We claim, uniformly on the two arcs,
$$
 \lim_{r\downarrow0}\int_0^2 \sup_{0<X<d(T)}
              X|\Delta_\gamma(T,X)|\,dT=0 .
 \tag{3}
$$
Split off the inverse-square term. Its change is
$$
 S_\gamma=\frac{\gamma'(u)\gamma'(v)}{(\gamma(u)-\gamma(v))^2}-\frac1{X^2}.
$$
The divided differences of $\gamma$ stay away from zero. If $d(T)<2h$ the change vanishes. For $X\ge d(T)/2$ one has $X|S_\gamma|\le C\epsilon/d(T)$ by the uniform first derivative bound on $g$. For $X<d(T)/2$, comparing both endpoint derivatives with the divided difference gives $X|S_\gamma|\le C\sup_{[v,u]}|\gamma''|$. If $d(T)>16h$ this costs $C\epsilon$, and otherwise $C\epsilon/h$. These estimates integrate to $O(\epsilon(1+|\log h|))$.

For the remaining part of $F$, the convergence to the straight diagonal path is uniform away from $X=1$, including at zero. Write $D=1-X\ge |1-T|$. For $D\ge2r$ sufficiently small the bound is $C D^{-2/3}$. For $D\le 2r$ the deformed term is bounded by $C(r\epsilon)^{-2/3}$ by the chord separation estimate. This last range costs at most $C r(r\epsilon)^{-2/3}=O(r^{1/6})$ after integration in $T$. The straight term costs $O(r^{1/3})$ on the same interval. The integrable majorant $C|1-T|^{-2/3}$ elsewhere and compact convergence prove (3).

## A mass-weighted energy estimate

Use as the positive base wave operator on the half-line
$$
 H=-\partial_X^2-\frac{1}{4X^2}+M_j^2 F_+(X)
$$
with Friedrichs boundary. Extend $F_+$ positively past the portion of the diamond used, keeping the lower bound $c X^{-2}$. For example flatten the peak near one beyond $1-h/4$ and continue by a bounded positive multiple of $X^{-2}$ beyond two. The supports of the two lifts in [the Green pairing](wave.md#separated-boundary-pairing) have $T\in(h,2h)$ or $T\in(2-2h,2-h)$, $X<h/4$. Propagation from the first to the second never needs $X>1-3h/4$. One may either restrict the perturbation to that subdiamond or use the flattened function in (3), at an extra cost $O(h^{1/3})$. The half-line Hardy inequality gives
$$
 \|X^{-1}M_j U\|_2\le c^{-1/2}\|H^{1/2}U\|_2.
 \tag{4}
$$
The base has no growing complex phase from the diagonal mass.

For the transformed operator write the perturbation as $W_0+W_1$, with
$$
 \begin{aligned}
 W_0&=-S_\gamma\mathbf 1/4+
        \gamma'(u)\gamma'(v) B_*(\gamma(u)-\gamma(v))e_1e_1^t,\\
 W_1&=M_j^2\Delta_\gamma+
        \gamma'(u)\gamma'(v) D_j(\gamma(u)-\gamma(v)).
 \end{aligned}
$$
Use the same harmless cutoffs outside the required region as in the wave argument. At fixed $r$ the conjugated $W_0$ is uniformly bounded, with an $L^1_T L^\infty_X$ bound denoted $B_r$. This constant may be large. By (2)–(3), the integral of
$$
 b(T)=\sup_{X,\ 0\le\sigma\le\sigma_0}
      \|e^{\sigma M_j} X W_1 e^{-\sigma M_j}M_j^{-2}\|
$$
can be made arbitrarily small by taking the circle small first, then $j$ large. This is the only place we need smallness of a perturbation multiplying two powers of mass.

Use the energy norm with components $\partial_T U,H^{1/2}U,U$ in $L^2_X$, with channel weight $e^{\sigma M_j}$. For $0<\delta\le\sigma_0-\sigma$,
$$
 \|e^{\sigma M_j}W_1 U\|_2
 \le \frac{c^{-1/2} b(T)}{e\delta}
        \|e^{(\sigma+\delta)M_j}H^{1/2}U\|_2 .
 \tag{5}
$$
This follows by (4), commutation with $M_j$ and $\sup_{x\ge0}xe^{-\delta x}=1/(e\delta)$. Propagation with $H$ and $W_0$ between two times has energy bound $\exp(C\int(1+\|W_0\|_\sigma))$ on the intervening interval by the energy inequality. The bound holds for inhomogeneous forcing integrated in $L^1_T L^2_X$. In particular the products of these bounds for successive disjoint intervals cost just $\exp(C(2+B_r))$.

Insert $W_1$ by the ordered retarded series. For the term with $n$ insertions use $\delta=\sigma_0/n$ at each, spending the allotted exponent from right to left. The resulting norm for the propagation from input weight $\sigma_0$ to zero weight is bounded, up to the preceding common exponential, by
$$
 1+\sum_{n\ge1}
 \left(\frac{n}{e\sigma_0}\right)^n
 \frac{(c^{-1/2}\int_0^2 b(T)dT)^n}{n!} .
$$
This converges uniformly as soon as $c^{-1/2}\int b<\sigma_0$ with a strict common margin. This explains why it was important in (3) to make the loss tend to zero, and to keep $B_r$ outside the geometric series.

## Passage to the boundary pairing

Compare the forced solution with its decoupled first-channel counterpart on the same deformed diamond. The first-component base is the classical current, independent of $j$. The difference has source equal to the difference of the two lifted forcings minus the transformed $D_j$ acting on that first-channel solution. Its $L^1_T L^2_X$ norm at weight $\sigma_0$ tends to zero by (2), the first-column bound at zero, and (4) in the first channel. In the lifted forcing the only singular multiplier is $X^{-1/2}$ with an extra logarithmic term of higher power, so $O(X^\eta)$ is sufficient. The transposed lift is controlled in the same way. Therefore (5) of [the wave argument](wave.md#separated-boundary-pairing) converges uniformly along the two arcs to the classical pairing. At each finite label holomorphic identification along the incoming path is individual and needs no cross-label bound. The [circle contradiction](wave.md#the-contradiction) now applies.

An actual countably infinite system at a fixed label requires an additional construction along the incoming path. For example it suffices that finite-channel Green pairings there converge locally uniformly, represent the physical pairing near the real seed, and extend to the two arcs consistently. Condition (2) on the arcs alone is not such a construction. In the finite but growing case just proved, no assumption on a common rate of convergence along the incoming path was needed. The theorem is silent when the equation is nonlocal, the mixing lacks the stated mass weights, or the source prescription changes.
