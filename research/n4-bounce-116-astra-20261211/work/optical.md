# A negative theorem for local radial completions

**Scope.** The classical Maxwell problem has a long complex radial path on which the optical parameter is real. This gives a stability result for a class of **exact all-frequency** deformations. A common bounce neighborhood is impossible in this class, even without knowing the deformed connection inside a shrinking neighborhood of the classical singularity. The argument uses neither an expansion uniform in frequency nor a prescribed condition at the future singularity. It does require an all-frequency transport hypothesis. No such reduction of the finite-tension SYM current is asserted.

The distinction from a leading large-frequency calculation is important. The conclusion concerns actual obstructions to continuation from the specified strip for the families covered by the theorem. The last section explains the gap to [#116](../input/problem.md).

## A transport criterion

Take a sequence indexed by $j$ (for the application, couplings tending to infinity), and $w=\nu/(2\pi)$. Suppose on a positive real frequency ray the even two-sided spectrum, with measure $f_j(\nu)d\nu/(2\pi)$, is
$$
 f_j(\nu)=\frac{A\nu^2}{\cosh(\nu/2)-T_j(w)/2},
 \qquad A=\pi^3/12 .
 \tag{1}
$$
It suffices to have (1) modulo a tail with exponential moment at a fixed height strictly greater than one. Thresholds and constants may depend on $j$. Use the physical strip assumptions of the problem. Assume the $T_j$ are entire, converge locally uniformly to $2\cos\pi w$, and have the following representation for every sufficiently small fixed $\delta>0$ and all sufficiently large $j$:
$$
 w^m T_j(w)=
   \sum_{\mu} C_{j,\mu}(w)
   \left[D_{j,\mu}^+e^{iLw}+ D_{j,\mu}^-e^{-iLw}
         +\int_{-L}^{L} e^{itw} K_{j,\mu}(t)\,dt\right],
 \qquad L=\pi-2\delta .
 \tag{2}
$$
Here $m\ge0$ is a fixed integer. We may clear a finite pole in an auxiliary basis this way. The sum has a fixed finite number of terms for each $\delta$. The precise requirements are as follows.

* The factors $C_{j,\mu}$ are entire, with $|C_{j,\mu}(w)|\le M_\delta e^{\eta_\delta|w|}$ and $\eta_\delta\downarrow0$. The two endpoint coefficients and the norms of $K_{j,\mu}$ on $[-L,L]$ are bounded in $j$ at each fixed $\delta$.
* The kernels are holomorphic also in the tapered region $|\Re t|<L$, $|\Im t|<\kappa(L-|\Re t|)$, with local bounds uniform in $j$. Here $\kappa>0$ is fixed independently of $\delta$.

Under these hypotheses **there is no common positive width for this sequence**. More precisely for every allowed fixed width, at most finitely many members can have the required continuation. The proof will also show that the obstruction approaches $z_b$ from the point of view of analytic continuation of its neighborhood. It need not be a pole at the old point.

## What a common domain would imply

Define $B_j(s)=\int_0^\infty e^{-sw}T_j(w)\,dw$ initially far to the right. For each fixed small $\delta$, (2) gives convergence for $\Re s>\eta_\delta$ for all large $j$. The right half-plane here refers to the $s$ variable. For large positive real frequencies (1) gives
$$
 f_j(\nu)=2A\nu^2 e^{-\nu/2}
      +2A\nu^2 T_j(\nu/(2\pi)) e^{-\nu}
      +O_j\big((1+\nu)^2 e^{-(3/2-\eta_\delta/\pi)\nu}\big).
 \tag{3}
$$
The last term has an absolute margin past height one for sufficiently small $\delta$. The first gives an ordinary imaginary-axis pole well outside the corridor. Finite positive frequency intervals and the negative-frequency contribution are regular near the upper corridor. The middle term after Fourier transformation is a nonzero constant times
$$
 B_j''(s),\qquad s=2\pi(1+iz),
$$
up to an entire term. The path in the question becomes the horizontal interval from $2\pi+i\pi$ to $i\pi$. Consequently a common positive width on an infinite subsequence would give holomorphic extensions from the right of $B_j''$ through a disc $|s-i\pi|<r_0$ of fixed positive radius. Take $r_0$ small enough for the remainder margin in (3). Integrating twice with matching data on the right extends $B_j$ there. Thus for
$$
 B_{j,m}(s)=(-\partial_s)^m B_j(s)
$$
the same disc is available. No size estimate on those extensions has been used.

## The contour contradiction

For $C=C_{j,\mu}$ its Laplace transform has the outside Laurent series
$$
 \mathscr B C(s)=\sum_{k\ge0} C^{(k)}(0)s^{-k-1}
                  \qquad (|s|>\eta_\delta).
$$
It is bounded uniformly in $j$ on closed sets a positive distance outside the indicated disc. Indeed Cauchy's inequality with radius $k/\eta_\delta$ and Stirling give a coefficient bound $O_\delta(\sqrt{1+k}\,\eta_\delta^k)$, and the series agrees with the integral on the right. Enlarge $\eta_\delta$ slightly if it is zero. Substituting (2) gives
$$
 \sum_\mu\left[
  D_{j,\mu}^+\mathscr B C_{j,\mu}(s-iL)
 +D_{j,\mu}^-\mathscr B C_{j,\mu}(s+iL)
 +\int_{-L}^{L}\mathscr B C_{j,\mu}(s-it)K_{j,\mu}(t)\,dt
 \right].
 \tag{4}
$$
This is a common continuation of $B_{j,m}$ to the exterior of the closed $\eta_\delta$-neighborhood of $i[-L,L]$. It has normal bounds there at fixed $\delta$. Its limit there is
$$
 B_{*,m}(s)=(-\partial_s)^m\left[\frac1{s-i\pi}+\frac1{s+i\pi}\right]
 \tag{5}
$$
where defined by continuation. To see this take $\eta_\delta\ge 2\delta$ without loss. On the right use (2) for dominated Laplace convergence and the assumed compact convergence. Then use normality and uniqueness on the exterior. The two points in (5) lie in the excluded neighborhood.

Fix a circle $|s-i\pi|=r$ with $0<r<\min(r_0/2,1/4)$. Choose $\delta$ so small that $\eta_\delta$ and $2\delta$ are much smaller than both $r$ and $\kappa r$. At fixed $\delta$ the only part of this circle requiring any new estimate is near its bottom point $i(\pi-r)$. The kernel in (4) has an analytic neighborhood in $t$ there of transverse width at least a fixed multiple of $\kappa r$. For the right-hand continuation, deform a subinterval about $t=\pi-r$ a small **positive** distance into the upper $t$ half-plane, keeping its ends real. More explicitly one may take a horizontal segment above $|t-(\pi-r)|\le r/8$ at height $h<\min(r/16,\kappa r/16)$ and connect back by line segments within $|\Re t-(\pi-r)|<r/4$. Choose $\eta_\delta<h/8$. The deformation is valid first for $\Re s>\eta_\delta$ because $\Re(s-it)=\Re s+\Im t$. It then gives uniform holomorphic bounds near the bottom point also across the imaginary axis. For the left-hand continuation use the lower $t$ half-plane. These deformed expressions converge to (5) in that neighborhood by their normal bounds and agreement with the respective exterior limits. Together with the undeformed exterior they cover the circle. In particular they control the contour integral when a disc extension exists. No estimate of the amplitudes for extensions inside the narrow neighborhood of the endpoint was assumed.

If a member has the disc extension, it agrees with (4) on **both** sides of the excluded segment inside the disc, since they communicate above the top and the extension agrees on the right. It therefore also agrees with the deformed expressions on the bottom arc by uniqueness. On such a subsequence one would obtain
$$
 0=\frac{1}{2\pi i}\oint_{|s-i\pi|=r}(s-i\pi)^m B_{j,m}(s)\,ds
     \ \longrightarrow\
 \frac{1}{2\pi i}\oint_{|s-i\pi|=r}(s-i\pi)^m B_{*,m}(s)\,ds=m! .
$$
This is impossible. The proof makes room for moving singularities and nonuniform growth inside the circle.

## A class of local radial equations

Here is a sufficient all-frequency setting for (2). In the classical inverse radial coordinate $y=1/u$, consider the equation
$$
 B''+p_j(y) B'+[w^2 Q_j(y)+V_j(y)]B=0,
 \tag{6}
$$
with $p_j,Q_j,V_j$ independent of $w$, converging holomorphically on compact subsets away from $0,1,-1,\infty$ to
$$
 p_*=-\frac{2y}{1-y^2},\qquad Q_*=\frac{y}{(1-y^2)^2},\qquad V_*=0 .
 \tag{7}
$$
The meaning of convergence here allows the domains to vary. Each required compact with a small neighborhood is eventually in a single-valued coefficient domain. Assume that $T_j$ in (1) is the trace of transfer around a loop separating $\{0,-1\}$ from $\{1,\infty\}$ in the classical homotopy class, with the loop deformation valid at fixed small distance from those four points for all large $j$. One can take this trace representation directly as the hypothesis, so no global assumption inside the excluded neighborhoods is necessary.

For example (1) with that trace follows if the boundary and physical horizon monodromies obey the normalization and trace relation in [the first variation](reciprocal.md#trace-normalization) **exactly** at real $w$ and the product has determinant one. The complementary pair has the inverse trace, equal to the trace for a determinant-one matrix. This requires the stated single-channel matching of the source, absorptive part and monodromy. It is a real restriction on a putative completion.

Ordinary parameter-dependent linear ODE theory gives entire even $T_j$ converging locally uniformly to the trace of (7), which is $2\cos\pi w$ since zero is ordinary and the other horizon has exponents $\pm w/2$. It remains to construct the path and verify (2). The coefficients need not be analytic in the coupling parameter.

## A real optical path

For $y=-x^2$ use the primitive
$$
 S=-i\,F(x),\qquad F(x)=\operatorname{arctanh}x-\arctan x .
$$
Indeed $dS=\sqrt{Q_*}\,dy$ with $\sqrt{Q_*}=ix/(1-x^4)$. In the first quadrant $x=X+iY$ the equation $\Re F=0$ has a simple path from zero to a point $x_*>1$ on the real line. To see this, $F'(x)=2/(x^{-2}-x^2)$ has positive imaginary part for $X,Y>0$, so $\Re F$ decreases strictly with $Y$. Its real-boundary value is positive for $0<X<1$ and equals $\operatorname{arccoth}X-\arctan X$ for $X>1$, with a single zero $x_*>1$. At $Y\to\infty$ the real part tends to $-\pi/2$. Hence the path is a graph on $0<X<x_*$. At $X\downarrow0$ its height tends to zero since at each fixed $0<Y<1$ the real part for sufficiently small $X>0$ is negative by the derivative at $iY$. The expansion $F(x)=2x^3/3+O(x^7)$ fixes the initial direction $\arg x=\pi/6$. Strict monotonicity of $\Im F$ along the oriented graph follows by the Cauchy–Riemann equations. At its real endpoint $F=i\pi/2$ on the upper bank.

Return by reflection in the lower quadrant with the continued value $F=\overline{F(\bar x)}+i\pi$ using the first-quadrant determination on the right. The path runs clockwise around $x=1$ with $S$ strictly increasing from $0$ to $\pi$. Squaring with the indicated minus sign gives a path in $y$ encircling $-1$ and touching zero at its two ends. Remove the end pieces $S<\delta$ and $S>\pi-\delta$. The new endpoints have equal modulus $r_\delta\asymp\delta^{2/3}$. Connect them on the small circle around zero on the side of the positive real ray to enclose also $y=0$. The result represents precisely the required separating loop. In particular there is no extra turn about the physical horizon at $y=1$.

For later use the inverse $y_*(S)$ of the long arc is analytic on
$$
 0<\Re S<\pi,\qquad |\Im S|<\kappa_0\min(\Re S,\pi-\Re S)
 \tag{8}
$$
for some $\kappa_0>0$. On every closed interior interval ordinary local inversion on its compact path supplies a fixed neighborhood. Near each end the displayed cubic and its reflected counterpart give a convergent Puiseux expansion in the indicated sector. Shrinking $\kappa_0$ combines the neighborhoods.

## Perturbing the path and bounding the short connector

For fixed $\delta$, restrict $S$ to $[\delta,\pi-\delta]$ with a closed tapered neighborhood as in (8) with half the angle, still inside (8). The perturbed optical equation
$$
 \frac{dy_j}{dS}=\frac{1}{\sqrt{Q_j(y_j)}},\qquad y_j(\delta)=y_*(\delta)
$$
has an analytic solution on a neighborhood there, converging with its derivatives on a slightly smaller region. Indeed along the compact inverse path the unperturbed derivative is nonzero. Apply analytic inversion to the nearby primitives in finitely many overlapping charts and match the branch by continuation. Equivalently use continuous dependence of the analytic initial-value problem on this compact simply connected region. Shrink the fixed angle once more if needed. This preserves a tapered angle independent of $\delta$, with the threshold in $j$ allowed to depend on $\delta$. The final endpoint moves by $o_{j\to\infty}(1)$ at fixed $\delta$. Append a short segment to the old endpoint before the small circular connector. All these paths are homotopic in the eventual coefficient domain.

On the circular connector and the small added segment the length is $O(r_\delta)$, $|Q_j|\le C r_\delta$, with an absolute $C$ for all sufficiently large $j$ at each fixed $\delta$. The lower-order coefficients are bounded there, with constants allowed to depend on $\delta$. For $|w|\ge1$ use the coordinates $(B,B'/(i w\sqrt{r_\delta}))$. The integral of the matrix norm is bounded by
$$
 C r_\delta^{3/2}|w|+C_\delta .
$$
This follows by inserting (6), with both off-diagonal leading entries of order $\sqrt{r_\delta}|w|$. Therefore the short transfer grows at most as $C_\delta e^{C'\delta |w|}$, up to fixed powers for basis changes. We need no bound on the solution inside the contour. For bounded $w$ the ordinary initial data matrix is uniformly bounded at fixed $\delta$.

## Propagation on the long interval

On the long arc set $s=S-\delta\in[0,L]$. In these variables (6) becomes
$$
 B_{ss}+a_j(s) B_s+[w^2+b_j(s)]B=0
$$
with $a_j,b_j$ analytic and uniformly bounded for fixed $\delta$ on a neighborhood of a closed tapered region of fixed smaller angle. Here $b_j$ tends to zero. The zero-frequency solution with data $(1,0)$ at $s=0$ tends to one there. Divide by it, which is allowed for all sufficiently large $j$, and call the quotient $Z$. Its equation is $Z_{ss}+\widetilde a_j(s)Z_s+w^2 Z=0$. In the variables $(Z,Z_s/(iw))$ and a constant diagonalizing basis the equation has the form
$$
 Y'=(iw\,\operatorname{diag}(1,-1)+W_j(s))Y,
 \tag{9}
$$
where $W_j$ has the same analytic bounds and is independent of frequency. The changes of basis at the two ends contribute at most finite powers of $w$ and $1/w$ to the short-transfer coefficients in the trace. A fixed power $w^m$ clears the poles at zero; $m=1$ suffices for this two-component reduction. Absorb positive powers into a slightly enlarged $\eta_\delta=O(\delta)$ using a $\delta$-dependent constant.

For completeness the ordered integral series for (9) gives the exact form inside the brackets of (2). At order $k$ the durations between successive insertions are $d_0,\ldots,d_k\ge0$, $\sum d_i=L$. A sequence of signs $\sigma_i=\pm1$ contributes $e^{iw\sum\sigma_i d_i}$ times a product of $k$ entries of $W_j$ at the successive partial sums. The all-equal signs give endpoint terms bounded in total by a constant times $e^{C_\delta L}$. For $p$ positive durations and $q$ negative durations, $p,q\ge1$ and $p+q=k+1$, set $A=(L+t)/2$, $B=(L-t)/2$. The positive and negative groups have respective totals $A,B$. Rescale them separately to unit simplices. The density in $t$ has the Jacobian $A^{p-1}B^{q-1}/2$ and the two simplex volumes $1/(p-1)!$ and $1/(q-1)!$.

For complex $t$, each partial sum has the form $s=aA+bB$ with $0\le a,b\le1$. In particular
$$
 |\Im s|\le\frac{|\Im t|}{L-|\Re t|}\min(\Re s,L-\Re s)
$$
by applying $|a-b|\le a+b$ and the same estimate to the complementary fractions. Thus a single tapered angle for $t$ works for all orders and all small $\delta$. The factorial volumes dominate both the bounded products and the exponential number of sign sequences at fixed $\delta$. The series of densities converges normally there and is uniformly bounded on the real interval. This proves (2), finishing the negative theorem for (6).

## What remains for SYM

An exact local second-order equation with frequency-independent coefficients, the specified trace normalization and the compact complex convergence would force a negative answer. Merely agreeing with such an equation to every fixed order in a low-energy expansion does not imply (2). The proof uses the high-frequency action on a fixed long complex path and a small **exponential type** for everything else. A nonlocal kinetic term, an unbounded tower of other channels with frequency-dependent matching, or nontrivial continuation of the background around the relevant points could invalidate these conditions. Even a finite-channel bulk description does not automatically give (1) for one projected component. The [first-order string calculation](reciprocal.md) is consistent with the mechanism but does not justify the full transport. The exact finite-coupling proposition is therefore still open in this work.
