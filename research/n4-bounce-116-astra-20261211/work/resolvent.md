# A sufficient resolvent bound allowing unbounded orders of cancellation

The [signed Schwartz test](signed.md) requires a common finite order of distributional control. In [the fixed-energy argument](cluster.md) that order can grow with the energy cutoff. Here we use only analytic tests of the dimension, with contours allowed to move a distance **proportional to the dimension** away from the spectrum. There is no uniform bound on the number of close levels or on the order of their cancellations. This is another conditional implication for [#116](../input/problem.md). The required rank estimate on the thermal resolvents remains open.

## The test

Keep the local assumptions and coefficients of [the signed theorem](signed.md#statement). Either of the following choices of weights works, with fixed parameters on the coupling tail:
$$
 w_m(x)=R^{x-|m|}L^{|m|},\qquad
 \begin{cases}
 R=L=5/6,\\
 1/\sqrt2<R\le L=0.96.
 \end{cases}
 \tag{1}
$$
The second choice trades extra control at high angular weight for a smaller required radius at low angular weight. See [the geometry below](#geometry-for-unequal-weights). Fix a smooth cutoff $\chi(x)$ equal to one for $x\le12/5$ and zero for $x\ge14/5$. Omit the identity. For $b=0,1$ use $\chi_0=\chi,\ \chi_1=1-\chi$ and set
$$
 A_{b,N,m}(\zeta)=
 \sum_{\Delta>0}
 \frac{\chi_b(\Delta) w_m(\Delta)\sin(\pi\Delta/2)c_N(\Delta,m)}
      {\Delta-\zeta}.
 \tag{2}
$$
At fixed rank this is absolutely convergent off the indicated real spectrum by the strict radial margin $L<1$ and $|m|\le\Delta+4$.

For every sufficiently large fixed finite coupling assume a sequence of ranks tending to infinity on which both bounds below hold.

* For $A_0$ require a uniform bound on the boundary of the rectangle $[1/2,3]+i[-1,1]$. Only finitely many $m$ occur.
* For $A_1$ put $a_m=\max(9/4,|m|-5)$. For each sufficiently small $\eta>0$ in a sequence decreasing to zero, use the contour consisting of the vertical segment $a_m+i[-1,1]$ and the rays
  $$
     \zeta=x\pm i[1+\eta(x-a_m)],\qquad x\ge a_m .
  $$
  Require for every $\sigma>0$ the bound
  $$
   |A_{1,N,m}(\zeta)|\le C_{\eta,\sigma}\, e^{\sigma\Re\zeta}
   \tag{3}
  $$
  uniformly in $N,m$ on these contours. The constants may depend on the coupling. The same argument allows just the two horizontal rays $\eta=0$ in place of the family of slopes.

These two bounds suffice. The low spectral split is smooth and there is no gap condition. The lower bound $a_m$ stays strictly to the left of the support of the high part even at large $|m|$. All spectral sums are taken at fixed rank before testing the rank dependence.

## Control of the turn

For a test $h$ holomorphic to the right of the contour inside the wedge and exponentially decreasing there, integrate $-h A_{1,N,m}/(2\pi i)$ on the positively oriented boundary. This gives the pairing with the numerator measure of (2). To justify the open contour, first use the Cauchy formula on each individual atom, then interchange. The distance of the contour from the support is bounded below by a positive constant and the measure has finite total variation at fixed rank. The compact low contour uses the same elementary identity.

Put $\rho^2=ZW$, $\varphi=(\log Z-\log W)/(2i)$ with consistent logarithms. A turn of either variable in the local expansion multiplies each term by $e^{i\pi\Delta}$, since $m$ is even. The test for the resulting difference, apart from $2i\rho^{-8}$, is
$$
 h(\zeta)= e^{i\pi\zeta/2}\rho^\zeta e^{im\varphi}/w_m(\zeta).
$$
Consider the open logarithmic region
$$
 0<|Z|,|W|<L,\qquad |ZW|<R^2 .
 \tag{4}
$$
On every compact, $|\rho|/R$ and $|\rho|e^{|\Im\varphi|}/L$ are bounded by some $q<1$. Since $|m|\le x+5$ for $x=\Re\zeta$ on and inside the high wedge, the absolute test is bounded by
$$
 C q^x e^{C'|\Im\zeta|}.
$$
Indeed the bound for $0\le|m|\le x$ is the geometric interpolation of the two radius ratios, and the five extra powers cost a compact constant. Take a sufficiently small slope and then a sufficiently small $\sigma$ in (3). The sum of absolute integrals converges uniformly, since $a_m\ge |m|-5$. These estimates also apply to fixed derivatives and any fixed finite lifts. Thus the turn differences are locally bounded on (4).

## Removing the regular powers without interpolation at high energy

At low energy only scalars can contribute to the thermal one-point function. The angular factor is
$$
 g(x,\varphi)=1+(x-8)\sin^2\varphi/3,\qquad g(2,\varphi)=\cos(2\varphi),
$$
by [the conserved scalar tensor](signed.md#the-special-angular-shape-at-dimension-two). Its overall coefficient at a given dimension is $\sum_m c_N(\Delta,m)$. Retain the rounded term $A_N\rho^{-6}\cos(2\varphi)$ in the low part, with $A_N=\sum_{\Delta>0,m}\chi(\Delta)c_N(\Delta,m)$. The test of the remainder, after the prefactor $\rho^{-8}$, is
$$
 \frac{\rho^\zeta g(\zeta,\varphi)-\rho^2 g(2,\varphi)}
      {w_m(\zeta)\sin(\pi\zeta/2)} .
$$
Its pole at two is removable, and there is no other pole in the low rectangle. The low contour bound gives uniform polynomial control of the remainder and its first radial derivative near zero for real angles and $|\arg\rho|\le\pi$. The known identity coefficient is handled separately.

For the high part $K_N^1$ use a slit disc in $z=\rho^2$ and fix a real angle $\varphi$. Define
$$
 J_N(t,\varphi)=\sum_{\Delta,m}
 \chi_1(\Delta)c_N(\Delta,m)\sin(\pi\Delta/2)\,
 t^{(\Delta-8)/2}e^{im\varphi}.
$$
It is the jump of $K_N^1(\sqrt z,\varphi)$ at $z=-t$ divided by $2i$. For $0<|t|\le b$ sufficiently small and $|\arg t|\le\pi/4$, the contour bound gives
$$
 |J_N(t,\varphi)|\le C |t|^{(9/4-8)/2}.
 \tag{5}
$$
To see the exact power, use $t^{(\zeta-8)/2}e^{im\varphi}/w_m(\zeta)$ and factor $|t|^{(9/4-8)/2}$ first. The remaining $(\sqrt b)^{x-9/4}$ makes the integrals and the sum in $m$ converge with any one fixed permitted slope, choosing $b$ small. The factor $(R/L)^{|m|}$ is harmless.

At fixed rank $z^2 K_N^1(\sqrt z,\varphi)=O_N(|z|^{-4/5})$ at the puncture in the slit disc, by the lower spectral endpoint $12/5$. Thus its inner Cauchy circle vanishes. The jump representation gives, for $|z|<b$ off the slit,
$$
 K_N^1(\sqrt z,\varphi)
 = z^{-2} H_N(z,\varphi)
   -\frac{1}{\pi z^2}\int_0^b
           \frac{t^2 J_N(t,\varphi)}{t+z}\,dt ,
 \tag{6}
$$
where $H_N$ is the outer circle integral, analytic on the whole disc. No bound is assumed for $H_N$. By (5) the numerator in the integral is $O(|t|^{-7/8})$, integrable. The integral term after its prefactor and its first $\rho$ derivative have at most a fixed polynomial growth uniformly on the closed sides of the slit for $0<|z|\le b/2$. Indeed turn the $t$ segment to angle $\pi/4$ for $\arg z\ge0$ and to $-\pi/4$ for $\arg z\le0$, returning to $b$ by the circular arc. The pole is avoided, the arc stays a fixed distance from $-z$, and along the new ray $|t+z|\ge\sin(\pi/8)(|t|+|z|)$. This proves the assertion including boundary limits. It uses no estimate for an analytic test divided by a sine at infinitely many points.

Consequently the local expansion is of the form
$$
 K_N(\rho,\varphi)=
 A_N\rho^{-6}\cos(2\varphi)+\rho^{-4}H_N(\rho^2,\varphi)
        +D_N(\rho,\varphi).
 \tag{7}
$$
The remainder and its derivative have uniform polynomial bounds on a small right half-disc in $\rho$, including the two sides, and the coefficients of $H_N$ need not be controlled. On any fixed small radial circle the right half-circle suffices to bound $H_N$ by the maximum principle, since $z=\rho^2$ then covers the whole circle. Formula (7) is the precise input for the [normalized pole exclusion](signed.md#a-normalized-limit-removes-the-last-pole). In particular the only potentially unbounded powers on the spatial transfer axis are $r^{-6},r^{-4},r^{-2}$, with the first one's angular dependence fixed. That argument gives uniform physical and transfer bounds and local boundedness on each smaller lifted square of radius $R$. It applies also at $R<5/6$ because the pole exclusion itself uses only an arbitrarily small square. The physical strip limit is used unchanged.

## Geometry for unequal weights

For $R=L=5/6$ the [earlier contour](rank.md#one-real-radius-and-averaged-dimension-cutoffs) completes the proof. Suppose $L=0.96$ and $R>1/\sqrt2$. The [two-direction branch theorem](branch.md) gives local boundedness on (4). Indeed exhaust this region by rectangles of radii $a,b\le L$ with $ab\le R^2$ (take the union of their interiors). Scale the two coordinates separately to unit radius for each rectangle. Both physical products and both transfer products still have the required bounds. The proof of the branch theorem uses the transpose implications by applying the construction to the transformed family. If needed take the union of the two rescaled families with radii $(a,b)$ and $(b,a)$ so that exchange symmetry holds for this family as a set. The local arguments away from the axes use arbitrary compact subsets and bounded turn differences, which are available by (4).

Here is the spatial continuation geometry with those radii. This improvement uses the separate contour calculation of the exploration team. Write $2\tau=q e^{i\alpha}$ as in [the integration proof](cross.md#geometry-of-the-corridor). On the central segment $q\le\sqrt2$ and $\pi/4\le\alpha\le3\pi/4$. Along
$$
 W=s e^{i\alpha},\qquad Z=(q-s)e^{i\alpha},\qquad 0<s\le q/2
$$
we have $|ZW|\le q^2/4\le1/2<R^2$. As long as $|Z|<L$ this belongs to (4). For $a=|Z|\ge L$ use the rectangle $|Z|<L$, $|W|<l=1/(2L)$ and its cross extension with the full transfer arm. Now $s\le\sqrt2-L<l$. The rescaled [cross inequality](cross.md#a-two-variable-continuation) is
$$
 \log(l/s)>\frac{a/L-L/a}{2b_\alpha},\qquad b_\alpha=\sin\alpha/\alpha .
$$
The tangent at $a/L=4/3$ suffices if
$$
 q<0.96 L+x(1+\log(l/x)),\qquad x=32 b_\alpha L/25 .
$$
For this check always replace $b_\alpha$ by its lower bound $0.30$ in the preceding inequality, before using the tangent. Then $x=0.36864$, $l/x>1.41>e^{0.34}$, and $0.96 L+1.34 x>1.415>\sqrt2$. The same bounds include the connecting seed of [the integration proof](cross.md#transport-and-identification). By strictness and compactness the construction works in a common positive neighborhood. The small arc and infinite ray in that proof use the rescaled rectangle and the unchanged transfer arm. This completes the continuation of the prescribed strip limit.

The same unequal weights can be used directly in the Schwartz test in place of $(5/6)^\Delta$, with the same proof of turn bounds and small-radius rounding. The additional factor relative to $R^\Delta$ only helps with the small-radius step.

## Difference from a finite distributional order

As a comparison of test spaces, take a single angular label and packets
$$
 \mu_j=\epsilon_j^{-j}\sum_{i=0}^j(-1)^i\binom ji
 \delta_{d_j+i\epsilon_j},\qquad d_j=2j^2+21,\quad \epsilon_j=e^{-j^2}.
$$
They are already weighted measures, with no claim of a physical realization. On the rays of any fixed slope $\eta>0$ and the left vertical segment, the absolute Cauchy transforms are at most $j!/(c_\eta d_j)^{j+1}$ for large $j$, by the finite difference integral of the $j$-th derivative and the distance from the contour. This is bounded. There is no common Schwartz distribution bound. Given any fixed finite list of seminorms through order $p$, take a smooth bump supported within $\epsilon_j/3$ of $d_j$, with value $\epsilon_j^p(1+d_j)^{-p}$ there, increasing $p$ to dominate all polynomial weights. Its seminorms in the list are uniformly bounded but its pairing grows without bound. This also explains why a proof for each fixed spectral interval may need a different estimate to treat all dimensions.
