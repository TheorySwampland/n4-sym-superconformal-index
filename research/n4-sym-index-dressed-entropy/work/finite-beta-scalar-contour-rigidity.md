# Rigidity of a common scalar contour

Date: 2026-10-20. A common star-shaped contour for the fifth-root scalar integral is pole-free precisely when its logarithmic radius satisfies an explicit nesting inequality. This forces the radius to be within $2\delta$ of a fifth-periodic function. A wide monotone critical arc cannot be embedded in such a contour. Conversely, every critical arc whose angular projection fits strictly inside one fifth-sector admits a fifth-periodic completion and an exact deformation of the original full product cycle.

This separates a locally regular critical curve from a compatible full contour. It does not prove that a compatible saddle dominates its contour, and the obstruction does not apply to coupled multidimensional cycles or to a residue-completed deformation. The new deductions await independent review.

## Scalar divisor and nesting

Set

$$
\alpha=\frac{2\pi}{5},\qquad
\zeta=e^{i\alpha},\qquad
q=\zeta e^{-\delta},\qquad \delta>0.
\tag{1}
$$

The pure scalar integral with linear source can be written

$$
\mathcal H_N^0(N^2c^2;q)
=\frac{q^{-N(N-1)/2}}{N!}
\oint_{\mathbb T^N}
\det\!\left[\frac1{1-qz_i/z_j}\right]_{i,j=1}^N
\prod_i e^{Nc(z_i+z_i^{-1})}\frac{dz_i}{2\pi iz_i}.
\tag{2}
$$

The Cauchy determinant in (2) retains the scalar diagonal factor. Its only pair divisors are $z_j=qz_i$; the symmetric density includes both ordered pairs. Thus a common contour $\Gamma^N$, with $N\ge2$, avoids every scalar pole if and only if

$$
\Gamma\cap q\Gamma=\varnothing.
\tag{3}
$$

Let $\Gamma$ be a simple closed curve enclosing zero and let $\Omega$ be its bounded interior. If (3) holds, the two Jordan curves are nested because their interiors both contain zero. The alternative $\Omega\subset q\Omega$ is impossible: the area of $q\Omega$ is $e^{-2\delta}$ times the area of $\Omega$. Therefore

$$
q\overline\Omega\subset\Omega.
\tag{4}
$$

Iteration gives, at the level of the corresponding open domains,

$$
e^{-4\delta}\Omega\subset\zeta\Omega
\subset e^{\delta}\Omega.
\tag{5}
$$

In particular, a limiting regular domain as $\delta\downarrow0$ must be invariant under $\zeta$. Formula (5) is only a set inclusion; the sharper pointwise statement below uses star-shapedness.

## Exact graph criterion

Write a star-shaped contour as

$$
\Gamma_s=\{e^{s(\theta)+i\theta}:\theta\in\mathbb R/(2\pi\mathbb Z)\},
\tag{6}
$$

where $s$ is continuous and real. At angle $\theta+\alpha$, the logarithmic radii of $q\Gamma_s$ and $\Gamma_s$ are $s(\theta)-\delta$ and $s(\theta+\alpha)$. Consequently (3) is equivalent to

$$
\boxed{s(\theta+\alpha)-s(\theta)>-\delta
\quad\text{for every }\theta.}
\tag{7}
$$

Indeed the difference plus $\delta$ is continuous, has positive mean $\delta$, and cannot change sign without an intersection. This also proves directly that every pole-free star-shaped contour has the nesting orientation (4).

Sum the five increments around an orbit. Their sum is zero. Each increment is larger than $-\delta$, so each is smaller than $4\delta$:

$$
-\delta<s(\theta+\alpha)-s(\theta)<4\delta.
\tag{8}
$$

More generally, for $j=1,\ldots,4$,

$$
-j\delta<s(\theta+j\alpha)-s(\theta)<(5-j)\delta.
\tag{9}
$$

Define the fifth-periodic average

$$
\bar s(\theta)=\frac15\sum_{j=0}^4s(\theta+j\alpha).
$$

Summing (9) proves the uniform rigidity estimate

$$
\boxed{\|s-\bar s\|_\infty<2\delta.}
\tag{10}
$$

This is a necessary condition for a pole-free common radial graph, without any assumption about a preferred saddle or the original homotopy. Conversely, whenever (7) holds, $\Gamma_{ts}$ for $0\le t\le1$ is a pole-free homotopy from the unit circle: the left side of (7), after addition of $\delta$, becomes a convex combination of its positive final value and $\delta$.

At the balanced regulator $\delta_N=\beta/N^2$, the allowed departure from fifth-periodicity is therefore only $O(N^{-2})$.

## Wide-arc obstruction

Suppose a proposed critical arc is a radial graph

$$
z(x)=e^{s_*(x)+ix},\qquad -a\le x\le a,
\tag{11}
$$

with $2a\ge\alpha$. If its two points at $x=-\alpha/2$ and $x=\alpha/2$ satisfy

$$
s_*(\alpha/2)-s_*(-\alpha/2)>4\delta,
\tag{12}
$$

then no pole-free common star-shaped contour can contain the entire arc. The analogous negative jump below $-\delta$ also excludes it. More generally one can use any two points of (11) whose angular difference is $\alpha$.

The obstruction can occur even when every pair of points on the local arc has a fixed distance from the scalar divisor. Equation (8) involves all five orbit increments of the eventual closed contour. A positive increment on the critical arc forces compensating increments elsewhere. The attempted completion, rather than the local arc itself, must then violate the nesting condition.

For the numerically continued physical scalar branch, $\theta(x)=x+i\operatorname{Im}\theta(x)$ has increasing real part and decreasing imaginary part along the positive-mass curve. Its radial graph is $s_*(x)=-\operatorname{Im}\theta(x)$, hence increases. The [exploratory critical-curve computation](finite-beta-scalar-critical-curve.md) finds the angular-fit threshold

$$
y\approx9.94284153475,\qquad
\operatorname{Re}b=\alpha/2,\qquad
b\approx0.628318530718-0.101215331172i.
\tag{13}
$$

For $y=0.25,1,4,8$, the computed jumps in (12) are approximately $0.56337,0.42583,0.29042,0.22258$. These fixed positive values are incompatible with (12) at sufficiently large rank if the tracked critical curves have the reported graph property. The numerical branch and threshold are evidence, not a uniform existence or interval certificate for that entire range. The exact theorem is the conditional implication (12).

## Narrow-arc completion

Suppose instead that $2a<\alpha$ and the graph (11) is smooth. Extend $s_*$ smoothly across the unused part of one interval of length $\alpha$, then extend periodically. This gives a real function $s$ satisfying

$$
s(\theta+\alpha)=s(\theta),\qquad
s|_{[-a,a]}=s_*.
\tag{14}
$$

The gap $\alpha-2a>0$ permits the interpolation of the endpoint values and derivatives. The resulting contour is star-shaped and contains the critical arc and its four rotated copies. For the whole homotopy $\Gamma_{ts}$,

$$
\zeta\Gamma_{ts}=\Gamma_{ts},\qquad
q\Gamma_{ts}=e^{-\delta}\Gamma_{ts}
\subset\operatorname{int}\Gamma_{ts}.
\tag{15}
$$

Thus (2) can be deformed exactly from $\mathbb T^N$ to $\Gamma_s^N$. There are no endpoint connector terms because these are closed cycles. The other copies and the interpolating portions remain part of the integral; no suppression of them follows from (15).

The physical point $y=16$ is treated by the local construction in [finite-beta-complex-cut.md](finite-beta-complex-cut.md). Its critical arc lies strictly inside one sector, so it supplies an actual example for (14)--(15). A local critical measure and this compatible cycle still do not give a signed partition-function asymptotic.

## Pole cost on the completed contour

For a fifth-periodic Lipschitz graph, let $L_0=\max(1,\operatorname{Lip}s)$. For $0<\delta\le1$ and any two points of $\Gamma_s$,

$$
\boxed{|1-qz_i/z_j|\ge\frac{\delta}{4L_0}.}
\tag{16}
$$

To prove it, reduce $u=\theta_i-\theta_j+\alpha$ to $[-\pi,\pi]$. Periodicity and the Lipschitz bound give $|s(\theta_i)-s(\theta_j)|\le L_0|u|$. If $|u|\le\delta/(2L_0)$, the modulus of $qz_i/z_j$ is at most $e^{-\delta/2}$, so the denominator in (16) is at least $1-e^{-\delta/2}\ge\delta/4$. Otherwise, minimizing $|1-Re^{iu}|$ over $R\ge0$ gives $|\sin u|$ for $|u|\le\pi/2$ and $1$ for the remaining angles. The bound $|\sin u|\ge2|u|/\pi$ proves (16).

In particular, each Cauchy entry is at most $4L_0/\delta$. Hadamard's determinant inequality and $|dz/z|\le\sqrt{1+L_0^2}\,d\theta$ show that, for a fixed such contour, all determinant, measure, and scalar normalization costs in (2), apart from the explicit first-mode source, are $\exp[O_s(N\log N)]$ at $\delta=\beta/N^2$. This does not control cancellation or show that its source maximum is attained at the critical arc.

## Relation to the physical pressure

The complete-source estimate in [finite-beta-conditional-concentration.md](finite-beta-conditional-concentration.md) proves that the contribution from every $y\ge6.6$ has upper rate strictly below the proposed pressure. It therefore includes the locally certified $y=16$ example and the numerically compatible interval above (13). On the tracked branch, the numerically relevant critical arcs for $0.6<y<6.6$ fall in the wide-arc regime.

This changes the next contour question. The issue is not merely whether a local complex saddle exists or avoids its translated cuts. For the retained physical interval, one needs either a cycle outside the common star-shaped class, a deformation with its scalar residues retained, or a different contribution. The rigidity theorem neither rules out such cycles nor assigns their signed coefficients.
