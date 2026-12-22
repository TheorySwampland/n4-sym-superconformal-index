# Quantitative localization for the fixed-temperature Maxwell deformation

For the **specific local model** defined by retaining the first correction in [the earlier exterior calculation](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/exterior-resolvent-bound.md#a-fixed-temperature-operator-family), the admissible corridor width is at most $C|\gamma|^{1/4}$ for small real nonzero $\gamma$. The path up to within $C|\gamma|^{1/4}$ of the classical point is regular. This gives a scale of localization for an actual continuation obstruction **in that model**, beyond the [power-counting argument](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/current-string-scale.md). It gives no lower bound on a displacement. It does not identify this completed model with the exact finite-tension response of [Atlas #116](../input/problem.md).

## Equation and claim

With $w=\nu/(2\pi)$ and $u=1/y$, the model in Lorentzian frequency is
$$
 B''+p_\gamma(y)B'+w^2 Q_\gamma(y) B=0,\qquad
 p_\gamma=-\frac{2y}{1-y^2}+\frac{5\gamma}{72y^3}
                  (2340-19450 y^{-2}+8493 y^{-4}),
$$
$$
 Q_\gamma=\frac{y}{(1-y^2)^2}[1+\gamma c(1/y)],\qquad
 c(u)=\frac{265}8+\frac{u^2}{16}(2600-9081u^2+5951u^4).
 \tag{1}
$$
In particular $c(\pm1)=0$. The normalizations of the fixed-temperature source and of the boundary response use the factor $1+265\gamma/8$. These choices give the trace formula [in the optical theorem](optical.md#the-transport-criterion) exactly for this equation. In detail, the coefficient of $u\log u$ for source one is $-w^2(1+265\gamma/8)$ and the same factor multiplies the $u$ coefficient of the response basis. The ingoing and outgoing eigenvalues are $e^{\pm\pi w}$. The monodromy product has determinant one, since the residues of the derivative coefficient at the two regular horizons are one and there is no residue at the boundary in $u$. Taking the trace as in [the reciprocal calculation](reciprocal.md#trace-normalization) therefore yields
$$
 f_\gamma(2\pi w)=\frac{A(2\pi w)^2}{\cosh\pi w-T_\gamma(w)/2},
 \qquad A=\frac{\pi^3}{12},
 \tag{2}
$$
where $T_\gamma$ is the trace around $y=0,-1$. This particular equation has no other singular points besides $0,\pm1,\infty$. The real-frequency response uses the ordinary ingoing prescription, with real contact terms immaterial. The positive exterior form at small real $\gamma$ and the normalizable solution are given in [the earlier model analysis](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/exterior-resolvent-bound.md#a-positive-spectral-representation-for-the-model). At $w>0$ nonzero horizon flux excludes a zero of the incoming boundary source. Near zero the constant zero-frequency solution gives a nonzero source and the absorptive part is $O(w)$ by flux and regular horizon perturbation. Hence the finite interval of real frequencies causes no issue here.

Set $s=2\pi(1+iz)$ and $\mathcal B_\gamma(s)=\int_0^\infty T_\gamma(w)e^{-sw}dw$ on a right half-plane. We will show, for sufficiently small $r>0$, that
$$
 |\gamma|\le c_* r^4
 \quad\Longrightarrow\quad
 \mathcal B_\gamma\text{ cannot extend from the right through } |s-i\pi|<2r .
 \tag{3}
$$
Here $c_*>0$ is constant. The proof sharpens the arc estimates in [the optical theorem](optical.md) so that they persist on shrinking circles. In the estimates $\gamma$ is allowed to be complex. The final application of (2) concerns the real model.

## A uniform optical coordinate

Use the real path $y_*(S)$ from [the optical calculation](optical.md#a-real-optical-path), $0<S<\pi$. Write $h=\min(\Re S,\pi-\Re S)$ on a fixed sufficiently narrow tapered neighborhood as in Eq. (8) there. The inverse has size comparable to $h^{2/3}$ near either end and its derivative has size $O(h^{-1/3})$. In this coordinate (1) is
$$
 B_{SS}+[a_0(S)+\gamma a_1(S)]B_S+
                w^2[1+\gamma k(S)]B=0 .
$$
The Puiseux expansion at each end gives
$$
 \begin{aligned}
 a_0(S)&=\frac1{3S}-\frac1{3(\pi-S)}+O(1),\\
 |a_1(S)|&\le C h^{-5},\quad |k(S)|\le C h^{-4},
                 \quad |k'(S)|\le C h^{-5}.
 \end{aligned}
 \tag{4}
$$
Indeed $a_0=p_* y_*'+\partial_S\log\sqrt{Q_*(y_*)}$, $a_1$ is the derivative-coefficient perturbation times $y_*'$, and $k=c(1/y_*)$. The next relative Puiseux correction of $y_*$ at an end of optical distance $h$ is $O(h^{4/3})$.

Remove the end pieces of length $\delta$ and put $L=\pi-2\delta$. For $|\gamma|\le c_0\delta^4$ define
$$
 x=\int_\delta^S\sqrt{1+\gamma k(v)}\,dv .
$$
For small absolute $c_0$ this is invertible over $0\le\Re x\le L$ in a fixed smaller tapered region, independent of $\delta$. More precisely the map differs from $S-\delta$ by $O(|\gamma|\delta^{-3})$ and its derivative differs from one by $O(|\gamma|\delta^{-4})$ on a slightly enlarged tapered region with $h\ge\delta/2$. Integrate along the real line and a vertical segment to obtain the former estimate. Every point of the desired $x$ domain translated by $\delta$ has a disc of radius $c\delta$ in that larger region for a fixed $c>0$. Rouché's theorem there and the derivative bound give the near-identity inverse, holomorphic also in $\gamma$.

The transformed equation reads $B_{xx}+2g(x)B_x+w^2 B=0$. From (4),
$$
 g(x)=\frac1{6(x+\delta)}
       -\frac1{6(L+\delta-x)}
       +e(x),\qquad
 |e(x)|\le C\left(1+\delta H^{-2}+\delta^4 H^{-5}\right),\quad
 H=\delta+\min(\Re x,L-\Re x).
 \tag{5}
$$
Here $2g=(a_0+\gamma a_1)/\sqrt{1+\gamma k}
+\gamma k'/[2(1+\gamma k)^{3/2}]$ at the inverse point. In particular $|g|\le C/H$, and $\left|\int_0^L g\right|\le C$ by cancellation of the two explicit terms. For $0<l\le L/2$,
$$
 \int_{[0,l]\cup[L-l,L]} |g(x)|\,dx
       \le C+\tfrac13\log(1+l/\delta).
 \tag{6}
$$
The coefficient strictly below one in this estimate matters.

In the traveling basis obtained by diagonalizing $(B,B_x/(iw))$, remove the scalar factor $\exp(-\int g)$ once on the long path. The system then has diagonal entries $iw,-iw$ and both off-diagonal entries $g(x)$. The removed overall factor is uniformly bounded. The endpoint adjustment in $y$ and the small circular connector have length $O(\delta^{2/3})$, with $|Q_\gamma|\le C\delta^{2/3}$ and $|p_\gamma|\le C\delta^{-2/3}$ there. The endpoint adjustment stays on a region of comparable modulus by the small choice of $c_0$. Using the derivative coordinate $B_y/(iw\delta^{1/3})$ on that connector bounds its transfer by $C e^{C\delta |w|}$, **with a uniform prefactor**. The basis changes at both endpoints are bounded since $|dy/dx|\asymp\delta^{-1/3}$. There is no pole in the short transfer at $w=0$: its scaled first-order equation has coefficients polynomial in $w$ because the zeroth-order potential in (1) vanishes. Consequently (2) of [the optical theorem](optical.md#the-transport-criterion) holds with $m=0$, uniform endpoint coefficients and
$$
 |C_{\gamma,\mu}(w)|\le C e^{C_1\delta|w|},\qquad
 |\mathscr B C_{\gamma,\mu}(\zeta)|\le C'/|\zeta|
                  \quad (|\zeta|\ge 2 C_1\delta).
 \tag{7}
$$
The latter estimate uses the outside Laurent series and Cauchy's inequality. All the expressions are holomorphic in the parameter on the indicated disc. The short path may be chosen analytically by adding a straight segment at the moving endpoint.

## Two bounds for the propagation density

Write $K(t)$ for any one of the long-arc densities in [the ordered integral representation](optical.md#propagation-on-the-long-interval), with the scalar factor already accounted for. The following estimates are uniform on $|\gamma|\le c_0\delta^4$:
$$
 \int_{-L}^L\frac{|K(t)|}{\delta+L-t}\,dt\le\frac C\delta,\qquad
 |K(t)|\le\frac C\delta\exp(C|L-t|/\delta)
 \quad\text{in the tapered region.}
 \tag{8}
$$

For the integral, weight each trajectory by $\exp[-v(L-t)/2]$ with $v>0$. Its negative-state durations sum to $(L-t)/2$. Taking absolute values in the series is bounded by the positive two-state flow with real matrix
$$
 \begin{pmatrix}0&|g|\\ |g|&-v\end{pmatrix}.
$$
Indeed its off-diagonal jumps alternate and its diagonal evolutions give precisely this duration weight. Its operator norm is at most $\exp\int_0^L\min(|g|,|g|^2/v)\,dx$ by the largest eigenvalue bound. On the two end intervals of length $\min(L/2,1/v)$ use (6), and on the remainder integrate $C/(vH^2)$, giving a bounded cost. Thus the weighted mass is at most $C(1+1/(v\delta))^{1/3}$. Integrating against $e^{-v\delta/2}dv/2$ proves the first estimate of (8).

For the pointwise estimate fix $m_-\ge1$ negative intervals and at least one positive interval. The signs alternate. Rescale negative durations to sum to $B=(L-t)/2$ and positive durations to sum to $A=(L+t)/2$. Fix the negative fractions first. The cumulative positive durations are ordered on the segment $[0,A]$. Each internal negative interval has an independent such integration variable at its start, and the two changes of sign give two factors of $g$ at points differing by the prescribed negative duration. Enlarge the ordered domain to independent intervals for these variables in the absolute estimate. For each pair the integral of the product is bounded by $C/\delta$: parametrize by the real part, use $|A|/\Re A\le C$ and apply Cauchy–Schwarz with $\int_0^L C H^{-2}dx\le C'/\delta$ on each translated segment. All evaluation points remain in the tapered region by the partial-sum inequality of [the long-arc argument](optical.md#propagation-on-the-long-interval). A negative interval at the start or end has just one factor bounded by $C/\delta$ and no such integration variable. This exhausts the positive simplex variables. The remaining negative simplex gives $|B|^{m_--1}/(m_--1)!$. There are at most four sign patterns at each $m_-$. Summation proves the second bound.

## Uniform contour integral

Take $\delta=\epsilon r$ with a sufficiently small fixed $\epsilon>0$, and $|\gamma|\le c_0\epsilon^4 r^4$. Use the circle $|s-i\pi|=r$ and formula (4) of [the optical theorem](optical.md#the-contour-contradiction). Use its right-hand continuation on the right semicircle and its left-hand continuation on the left semicircle. At the top the two agree. At the bottom allow two different limiting values. Their path integral divided by $2\pi i$ will be denoted by $J_\gamma(r)$, with positive orientation.

The two continued expressions on their semicircles are bounded by $C_\epsilon/r$ uniformly in $\gamma$. Indeed the shifted endpoints in (7) stay at distance comparable to $r$ or larger from the circle. For the density integral split at $L-t=4r$. On the part farther from the endpoint the Cauchy factor in (7) is bounded by $C/(L-t)$, and the first bound in (8) applies. On the near portion use the second bound of (8), including on a deformation at the bottom as in [the optical theorem](optical.md#the-contour-contradiction). The length is $O(r)$, $|L-t|\le Cr$ and the Cauchy factors are bounded by $C/r$ if $\epsilon$ is small enough for (7). This proves the claimed bound since $r/\delta=1/\epsilon$ is fixed. For a small arc about the bottom take the height of the deformation to be a fixed small multiple of $r$ within the taper, independent of $\gamma$. Outside that arc use either the real part of $s$ or its vertical distance above the endpoint. All constants may depend on $\epsilon$.

Thus $J_\gamma(r)$ is holomorphic in $\gamma$, bounded by $C_\epsilon$ on $|\gamma|\le c_0\epsilon^4 r^4$, and $J_0(r)=1$ by $T_0(w)=2\cos\pi w$. Cauchy's estimate yields $|J_\gamma(r)-1|\le1/2$ on $|\gamma|\le c_* r^4$ for a fixed $c_*>0$. Any holomorphic continuation through $|s-i\pi|<2r$ makes $J_\gamma(r)=0$ by the two-sided identification around the top in the optical theorem. This proves (3).

Finally fix a sufficiently small real $\gamma\ne0$ and take $r=(|\gamma|/c_*)^{1/4}$. On the real frequency ray (7)–(8) give $|T_\gamma(w)|\le C_\delta e^{C_1\delta w}$ for $w\ge0$. Formula (3) of [the optical theorem](optical.md#what-a-common-domain-would-imply) therefore gives continuation outside the ordinary imaginary-axis pole up to $\Im z<1-C_1\delta/(2\pi)$, and the remainder after the displayed first two terms there has a larger fixed margin. In particular the required vertical path is regular up to that height. If a tube of width greater than $r/\pi$ were available, (3) of that theorem and two integrations would give the forbidden $s$ disc. This proves the upper bound on the admissible width. It also localizes an obstruction to the disc of radius $O(|\gamma|^{1/4})$ at $z_b$ for the germ approaching it from below. It does not classify its nature.

With $\gamma=\zeta(3)/(8\lambda^{3/2})$, this is the scale $\lambda^{-3/8}$. The result relies on treating (1) as an exact equation, which is one choice of extension of the order-$\gamma$ equations beyond their controlled perturbative content. The proof gives a falsifiable conclusion for that class of descriptions and no control of the omitted string terms of SYM.
