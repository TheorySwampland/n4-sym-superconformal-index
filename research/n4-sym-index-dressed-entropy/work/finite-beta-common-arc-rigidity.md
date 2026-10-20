# Local arc rigidity on a common scalar contour

Date: 2026-10-20. A wide radial arc on a common pole-free Jordan contour satisfies a stronger restriction than convergence of its filled interior: its logarithmic-radius increment under a fifth rotation has oscillation less than $5\delta$. Consequently a limiting arc with a nonconstant fifth-shift increment cannot occur even if the rest of the boundary develops arbitrarily narrow fjords, becomes arbitrarily long, or escapes every fixed disk. Only convergence of the retained arc is needed.

For the numerical physical critical curves at $y=1,2,4$, the saved data exhibit a nonconstant increment. This numerical application is not an interval certificate. The geometric theorem itself is exact and independent of a saddle approximation. The coupled construction in [finite-beta-coupled-gate-cycle.md](finite-beta-coupled-gate-cycle.md) avoids its common-contour hypothesis.

## Orbit exclusion

Let

$$
q=\zeta e^{-\delta},\qquad \zeta=e^{i\alpha},\qquad
\alpha=\frac{2\pi}{5},\qquad \delta>0.
\tag{1}
$$

Let $\Gamma$ be a Jordan curve surrounding zero, with bounded interior $\Omega$ and $K=\overline\Omega$. Assume the scalar product contour is pole-free:

$$
\Gamma\cap q\Gamma=\varnothing.
\tag{2}
$$

The nesting argument in [finite-beta-common-contour-limit.md](finite-beta-common-contour-limit.md) gives $qK\subset\Omega$. Iteration and inversion imply

$$
q^n\Gamma\subset\Omega,\qquad
q^{-n}\Gamma\cap\Omega=\varnothing,
\qquad n\ge1.
\tag{3}
$$

For the inverse statement, if $q^{-n}z\in\Omega$ with $z\in\Gamma$, then $z\in q^n\Omega\subset\Omega$, a contradiction. In particular,

$$
\Gamma\cap q^n\Gamma=\varnothing
\qquad(n\in\mathbb Z\setminus\{0\}).
\tag{4}
$$

No uniform bound on the radius or length of $\Gamma$ is used.

## Increment quantization

Suppose $\Gamma$ contains a continuous radial arc

$$
z(\theta)=e^{h(\theta)+i\theta},\qquad \theta\in I,
\tag{5}
$$

where $I$ is an interval in an angular lift. Let $J$ be any connected interval such that $\theta,\theta+\alpha\in I$ for every $\theta\in J$. Define

$$
\Delta(\theta)=h(\theta+\alpha)-h(\theta).
\tag{6}
$$

Then

$$
\boxed{\Delta(\theta)\notin\delta(5\mathbb Z-1).}
\tag{7}
$$

Indeed, if $\Delta=(5k-1)\delta$ with $k\ge1$, then

$$
q^{5k-1}z(\theta+\alpha)=z(\theta),
$$

contradicting (4). If $k\le0$, then

$$
q^{1-5k}z(\theta)=z(\theta+\alpha),
$$

which gives the same contradiction. Continuity of $\Delta$ on connected $J$ therefore places its entire image between two consecutive forbidden values. In particular, on every compact such interval,

$$
\boxed{
\operatorname{osc}_J\Delta
=\max_J\Delta-\min_J\Delta<5\delta.
}
\tag{8}
$$

The integer labeling that gap can depend on $\Gamma$ and on $\delta$. Equation (8) bounds the variation of the increment, not its absolute size. This is why it is stronger locally but different in form from the full radial-graph estimate.

More generally, for a shift by $j\alpha$, $1\le j\le4$, the forbidden lattice is $\delta(5\mathbb Z-j)$, and the same $5\delta$ oscillation bound holds on connected overlap intervals.

Now let $\delta_N\to0$, and let $h_N$ be retained arc profiles on a fixed interval $I$ that converge pointwise to $h_*$. Applying (8) to any two points in a compact connected overlap interval gives

$$
\boxed{
h_*(\theta+\alpha)-h_*(\theta)
\text{ is constant on each connected overlap interval.}
}
\tag{9}
$$

Thus a nonconstant limiting increment rules out the entire proposed family of common Jordan contours. The rest of the boundaries need not converge, and no domain compactness or regular limiting boundary is assumed. Uniform convergence of the retained profiles is more than sufficient.

## Cost of a constant nonzero increment

The exceptional possibility of an approximately constant nonzero increment still forces growing geometric complexity. Suppose on a fixed interval $J$,

$$
\Delta(\theta)\ge d>0,
\qquad e^{h(\theta)}\ge r_*>0,
\qquad \delta\le\frac d{20}.
\tag{10}
$$

At a fixed angle $\theta$, the points

$$
q^{4+5k}z(\theta+\alpha),\qquad k\ge0,
\tag{11}
$$

are interior points on that ray. Their logarithmic radii relative to $e^{h(\theta)}$ are $\Delta-(4+5k)\delta$. The points

$$
q^{-5l}z(\theta),\qquad l\ge0,
\tag{12}
$$

are noninterior points on the same ray, at relative logarithmic radii $5l\delta$. Put

$$
T=\frac{\Delta-4\delta}{5\delta},\qquad m=\lfloor T\rfloor.
$$

Equation (7) says $T$ is not an integer. Consequently the $m+1$ interior points from (11) above the lower arc interlace the noninterior lattice (12). Between each consecutive pair of these interior points lies a noninterior point and hence at least one boundary point. There are at least $m$ distinct boundary intersections between the two original radial heights. Since

$$
m\ge\frac d{5\delta}-\frac95\ge\frac d{10\delta},
\tag{13}
$$

every ray in $J$ has at least $d/(10\delta)$ such intersections.

If $\Gamma$ is rectifiable, angular coarea and $|d\theta/ds|\le1/r_*$ on these intersections give

$$
\boxed{
\operatorname{length}(\Gamma)
\ge\frac{r_*|J|d}{10\delta}.
}
\tag{14}
$$

A nonrectifiable curve already has infinite length. At $\delta=\beta/N^2$, (14) forces length at least a fixed multiple of $N^2$. This is a necessary complexity bound, not a proof that the exceptional contours exist or that their integrals are negligible. In particular, a polynomial contour-length factor alone has no decisive $N^2$ pressure cost.

## Numerical physical application

The saved 321-point curves in [finite_beta_scalar_critical_curve.json](finite_beta_scalar_critical_curve.json) determine angular coordinates $x=\operatorname{Re}\theta$ and radial heights $h=-\operatorname{Im}\theta$. Piecewise-linear interpolation of those stored points, followed by evaluation of $h(x+\alpha)-h(x)$ on 501 uniformly spaced points of the overlap, gives:

| $y$ | Minimum increment | Maximum increment | Observed oscillation |
| --- | --- | --- | --- |
| $1$ | $0.42583281$ | $0.42787712$ | $0.00204432$ |
| $2$ | $0.35815339$ | $0.36031063$ | $0.00215724$ |
| $4$ | $0.29041972$ | $0.29215690$ | $0.00173718$ |
| $8$ | $0.22258732$ | $0.22289321$ | $0.00030590$ |

No new critical-equation solve was performed for this extraction. The first three rows lie in the retained physical band. These data suggest that the nonconstant-increment obstruction (9), rather than merely the length bound (14), applies to the physical wide arcs. Turning that suggestion into an unconditional application requires a certified critical curve and a certified nonzero difference between two shift increments. The exact theorem does not supply either certification and makes no claim about the full index pressure.
