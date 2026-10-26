# Outer center closure

Date: 2026-10-27. Batch 54, baseline `c04434d`. The exploration entry was reread in full. On the unchanged batch-53 admissible center profile, the actual complete center contribution satisfies

$$
\boxed{
\operatorname{TV}\!\left(\frac45\le r<1\right)
\le C N^6e^{-N^2/32},\qquad N\ge64.
}
\tag{1}
$$

Moreover,

$$
\boxed{
\operatorname{TV}\!\left(\frac{17}{20}\le r<1\right)
\le C' N^6e^{-N^2/8},\qquad N\ge64.
}
\tag{2}
$$

The constants are independent of rank. Three new outward patches cover $[0.8,0.85]$, the six established patches cover $[0.85,0.95]$, and a new real-slope monotonicity theorem extends one finite-radius certificate from $0.95$ to every $r<1$. The actual boundary integral is controlled separately with the explicit width $\delta=2^{-74}$. There is no remaining outer radial gap on this profile.

Every physical source and moment mode, the original trace constraint, and the actual coarea measure are retained. Moment order 24 specifies finite trial vectors, not a truncated physical insertion. This result does not settle the remaining inner center intervals or the full one-nome pressure statement. It awaits separate review.

The calculation is recorded in the [outward circle script](one-nome-positive-moment-circle-taylor-54.py), [exact cover summary](one-nome-positive-moment-cover-summary-54.json), and [summary checker](one-nome-positive-moment-cover-summary-54.py). The main analytic inputs are the established [fixed-height transfer theorem](one-nome-fixed-height-positive-moment-transfer-53.md), the new [monotone terminal theorem](one-nome-monotone-terminal-support-54.md), and the new [complete physical boundary bound](one-nome-complete-pair-boundary-bound-54.md).

## Fixed profile and physical reference

Keep the batch-53 profile unchanged: the previous profile through $r=3/4$, its smooth join on $[3/4,4/5]$, and the constant-height plateau for $r\ge4/5$. Let $c_0=c_{47}(9/10)$ be the original batch-52 base point and set

$$
Y_0=\frac{2\operatorname{Im}c_0}{1-|c_0|^2},\qquad
0.48897846576946197\le Y_0\le0.48897846576946210.
\tag{3}
$$

On the plateau,

$$
\begin{aligned}
c(r)&=r\exp\!\left[i\arcsin\!\frac{Y_0(1-r^2)}{2r}\right],\\
s(r)&=\frac12\operatorname{arcosh}
\frac{1+r^2}{(1-r^2)\sqrt{1+Y_0^2}},\\
b(r)&=\tanh\{s(9/10)-s(r)\},\qquad
M_b(w)=\frac{w+b}{1+bw}.
\end{aligned}
\tag{4}
$$

The function $s(r)$ increases, so $b(r)$ decreases to $-1$ as $r$ increases to one. The purely imaginary reference center $d=i\tan t_0$, with $\tan(2t_0)=Y_0$, stays fixed. The physical operator, source, scalar, and all 37 trial vectors remain at the same base as in [the connected batch-53 cover](one-nome-connected-outer-positive-moment-cover-53.md). The earlier origin and interior profiles are preserved.

For auxiliary vertex $\zeta_j$, let $y_j$ be the unchanged saved trial vector and write the complete fixed-reference rate as

$$
\mathcal R_j(r,w)=
\sigma_{0,\zeta_j}+y_j^*A_0y_j
+2\operatorname{Re}\{h_j(w)-\bar\gamma_jM_{b(r)}(w)\},
\qquad |w|=1,
\tag{5}
$$

where

$$
\begin{aligned}
A_0&=I-H(c_0)+6u_0u_0^*,\\
b_{0,\zeta}&=\tau(c_0)+(\sqrt6\,\zeta-6B_0)u_0,\\
h_j(w)&=h_{b_{0,\zeta_j}-A_0y_j}(w),\\
\sigma_{0,\zeta}&=\operatorname{Re}S(c_0)-|\zeta|^2
+2\sqrt6B_0\operatorname{Re}\zeta-6B_0^2.
\end{aligned}
\tag{6}
$$

Here $u_0=U_{a_0}u$, $B_0=u^*\beta(a_0)$, and $a_0=\tanh s(9/10)$. The first harmonic is present in $h_j$; the implementation restores the normalization removed during batch-52 discovery. Equation (5) is the full physical support bound from the fixed-height transfer theorem. It uses the exact complete stable source $A_dw_j$, with $w_j=\beta(a_0)+U_{a_0}^*y_j$, and discards only an explicitly nonpositive affine-constraint correction.

For each fixed auxiliary vertex, the actual centered integral is bounded by $C_jN^4$ times the exponential of $N^2\max_w\mathcal R_j(r,w)$. The constants are uniform on compact radial intervals inside $r<1$. No uniformity at the boundary is assumed below.

## One terminal point controls every larger radius

Choose each terminal slope to be real and nonpositive:

$$
\gamma_j=-\alpha_j,\qquad \alpha_j\ge0.
\tag{7}
$$

For $w=e^{i\theta}$,

$$
\operatorname{Re}M_b(w)
=\frac{(1+b^2)\cos\theta+2b}{1+b^2+2b\cos\theta},
\qquad
\frac{\partial}{\partial b}\operatorname{Re}M_b(w)
=\frac{2(1-b^2)\sin^2\theta}
{(1+b^2+2b\cos\theta)^2}\ge0.
\tag{8}
$$

The moving term in (5) is therefore $2\alpha_j\operatorname{Re}M_b(w)$, which decreases as $r$ increases. All other terms in (5) stay fixed. Hence the exact pointwise implication is

$$
\boxed{
\mathcal R_j(r,w)\le\mathcal R_j(19/20,w),
\qquad 19/20\le r<1,\quad |w|=1.
}
\tag{9}
$$

At $w=1$ and $w=-1$, the values of $M_b$ are exactly $1$ and $-1$ for every $|b|<1$, so (9) includes these endpoints. The undefined limiting expression at $b=-1,w=1$ is never substituted. The monotone terminal note proves the theorem and also derives the limiting support formula that motivates useful real slopes.

The [real-slope discovery](one-nome-positive-moment-real-slope-discovery-54.py) and its [data](one-nome-positive-moment-real-slope-discovery-54.json) propose exact finite slopes from sampled complete residuals. Their imaginary parts are set exactly to zero. The outward calculation checks those fixed proposals directly at $r=19/20$; it does not rely on the sampled maximum being an upper bound. The [terminal certificate](one-nome-positive-moment-circle-taylor-54-r0p95-1.json) proves

$$
\max_j\max_{|w|=1}\mathcal R_j(19/20,w)
\le-0.268243915531079<-\frac14.
\tag{10}
$$

Thus the same complete vertex bound holds on all of $[19/20,1)$. This conclusion uses no near-boundary angular mesh and no new physical matrix extraction.

## Complete outward enclosure

The new script uses the complete analytic generating functions and tail estimates already established in batches 52 and 53. It runs at 192-bit Arb precision, retaining 180 vector-product factors and 80 nonvector source orders. The complete omitted physical tails are added as uniform value errors. Their common operator, scalar, and linear-function bounds remain

$$
\varepsilon_H<1.6405267450\times10^{-5},\qquad
\varepsilon_S<1.0723682086\times10^{-5},\qquad
\varepsilon_L<2.5200843965\times10^{-5}.
\tag{11}
$$

The largest added support-tail cost among the 37 vectors is below $0.000100928430$. The finite vector error enters as $\varepsilon_H\|y_j\|^2$ and the exact complete column tails enter with their corresponding vector coefficients. These costs stay fixed under the plateau transport.

For an angular arc with midpoint $\theta_0$ and half-width $h$, the retained real rate $f(\theta,b)$ is bounded by

$$
f(\theta_0,b)+h|\partial_\theta f(\theta_0,b)|
+\frac{h^2}{2}\sup_{\vartheta\in[\theta_0-h,\theta_0+h]}
|\partial_\theta^2f(\vartheta,b)|.
\tag{12}
$$

The bounds hold uniformly over the whole radial parameter interval. Every derivative is obtained from the exact rational, logarithmic, and polynomial formulas. The uniform omitted value is added after (12), so no omitted-source derivative estimate is required. Exact rational adjacency checks verify the accepted dyadic cover of $[0,\pi]$, and the reflected arcs are checked with the same complex trial coefficients.

The final script improves the midpoint constraint enclosure. For fixed $0<\theta_0<\pi$, the point $M_b(e^{i\theta_0})$ lies on the upper unit semicircle and obeys

$$
\frac{\partial}{\partial b}\arg M_b(e^{i\theta_0})
=-\frac{2\sin\theta_0}{|1+be^{i\theta_0}|^2}<0.
\tag{13}
$$

Its phase therefore lies in the interval between the two endpoint phases. Writing this interval as $\Phi$ gives the direct real enclosure

$$
-2\operatorname{Re}\{\bar\gamma M_b(e^{i\theta_0})\}
\in-2|\gamma|\cos(\Phi-\arg\gamma).
\tag{14}
$$

For the reflected arc, use $-\Phi$. The first and second angular derivatives still use whole-parameter rational enclosures, retaining the exact correction $M_b(w)-w=b(1-w^2)/(1+bw)$. Equation (14) avoids rectangular quotient wrapping in the zeroth-order term.

Two initially broad parameter boxes exhausted angular subdivision with the older rectangular midpoint enclosure. Those failures were failures of the enclosure, not proofs of a positive physical rate. Splitting the first box and using (14) on the second produced the connected cover below. The first left patch and the terminal patch were already accepted with the older valid enclosure; the final reproduction script uses the improved equivalent enclosure, so its accepted arc counts may differ without changing the proved rate.

## Completed cover

The four new successful runs are:

| Radial set | Slope choice | Largest vertex upper bound | Largest cell upper bound | Accepted half-circle arcs |
| --- | --- | ---: | ---: | ---: |
| $[0.8,0.8125]$ | Complex slope proposed at $0.8$ | $-0.156899007324418$ | $-0.03189900732441799$ | 551 |
| $[0.8125,0.8375]$ | Complex slope proposed at $0.825$ | $-0.1567947375923435$ | $-0.03179473759234349$ | 493 |
| $[0.8375,0.85]$ | Existing complex slope at $0.85$ | $-0.16213081649690425$ | $-0.037130816496904244$ | 436 |
| $[0.95,1)$ | Real nonpositive slope; endpoint plus (9) | $-0.268243915531079$ | $-0.14324391553107899$ | 381 |

The first two slope families come from the new [plateau discovery](one-nome-positive-moment-plateau-discovery-54.json). Its sample at $r=0.75$ is only a hypothetical constant-height diagnostic; the actual profile varies in the joining region. No result for that join is inferred here.

The three left intervals cover exactly $[4/5,17/20]$. Together with the six preserved batch-53 intervals and the terminal interval, they cover exactly $[4/5,1)$. The [summary checker](one-nome-positive-moment-cover-summary-54.py) reads every endpoint as an exact rational number, verifies the open terminal endpoint and monotonicity flag, and checks the same 37 auxiliary vertices, 25 cells, moment order, localization padding, and stated strict rate inequalities. Its [saved summary](one-nome-positive-moment-cover-summary-54.json) names every individual certificate.

The new successful runs use 1,861 accepted half-circle arcs and 3,594 interval evaluations, with total recorded time about 250 seconds on one computation thread. No earlier physical or circle certificate was rerun. All 37 original trial vectors are unchanged, and no new quadratic or semidefinite optimization was performed.

## Actual auxiliary and radial integration

The retained positive Hubbard–Stratonovich domain is the same for every plateau radius:

$$
\Omega=
\left\{\left|\zeta-\frac{121}{100}\right|\le\frac{167}{100}\right\}
\cap\{|\zeta|\le3\}.
\tag{15}
$$

The global conditional-mean clearance is greater than $0.2439750630790701>6/25$. Restriction to $\Omega$ therefore loses at most the relative fraction

$$
e^{-36N^2/625}+e^{-N^2/8}.
\tag{16}
$$

The resulting denominator is positive for $N\ge3$. This bound holds before integrating each shape's positive physical weight and is uniform for all real automorphism parameters $0\le a<1$.

The actual Hölder cell theorem adds at most $1/8$ to the largest vertex bound in each retained half-unit square. Reflection supplies the lower half of $\Omega$. Consequently the complete auxiliary-cell rates obey

$$
\begin{aligned}
\mathcal R&\le-0.03179473759234349<-1/32,
&&4/5\le r\le17/20,\\
\mathcal R&<-1/8,
&&17/20\le r<1.
\end{aligned}
\tag{17}
$$

Choose the fixed explicit cutoff $\delta=2^{-74}$. On the compact interval $[4/5,1-\delta]$, the stable centered comparison has a uniform finite constant, the fixed-auxiliary factor contributes $N^4$, and auxiliary integration contributes $N^2$. The localization denominator and all center Jacobian and normalization factors are uniformly bounded there. Thus (17) gives

$$
\operatorname{TV}(4/5\le r\le1-\delta)
\le C_\delta N^6e^{-N^2/32},
\tag{18}
$$

and the corresponding exponent is $1/8$ when the left endpoint is $17/20$. The constant $C_\delta$ may depend on this fixed cutoff. No claim is made that the compact Gaussian prefactor remains uniform as $r\to1$.

The new complete physical boundary theorem proves on the same contour that

$$
\operatorname{TV}(1-2^{-74}\le r<1)
\le e^{-N^2/8},\qquad N\ge64.
\tag{19}
$$

Its hypotheses hold because the plateau has height below $49/100$ and outer Jacobian below two. That theorem includes the complete physical pair product, Cartan factor, original trace normalization, and coarea measure. Adding (18) and (19) proves (1) and (2).

## Remaining scope

This note closes the outer interval from $4/5$ to the boundary. The earlier origin interval through $0.05$, the shell around $r_*=\sqrt{13}/12$ of half-width $10^{-6}$, and $[0.6999,0.7001]$ retain their established certificates. The two inner gaps around the shell and the interval from $0.7001$ to $0.8$ require their own analysis; the varying-height join is handled by separate batch-54 work. These remaining intervals prevent a full one-nome pressure conclusion from the present result alone.

## Reproduction

For a finite left patch, run

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-positive-moment-circle-taylor-54.py --rlo <lower-radius> --rhi <upper-radius> --reference <slope-reference-radius> --vertex-target -0.15625
```

Use the three finite rows of the table. For the terminal certificate, run

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-positive-moment-circle-taylor-54.py --rlo 0.95 --rhi 1 --reference 0.95 --real-boundary
```

The terminal command verifies every slope is real and nonpositive, certifies the complete circle only at $r=0.95$, and records the exact monotonic transfer to the open endpoint. Finally, run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/one-nome-positive-moment-cover-summary-54.py
```

The summary command only aggregates existing successful outputs; it performs no physical or circle recomputation.
