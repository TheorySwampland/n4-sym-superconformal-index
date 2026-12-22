# Mixing in the coefficient of frequency squared

A coupling of a probe to other string levels can multiply the **highest time derivative**. For illustration see (4)–(6) in [the earlier stationary model](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/radial-string-stationary.md#bounded-stationary-embedding). This changes the characteristic speeds. It cannot be treated as an ordinary small potential in the energy estimate of [the wave obstruction](wave.md). Here is a way to recover that obstruction for small analytic mixing, without a simultaneous diagonalization condition or a frequency cutoff.

## Result

Keep the boundary prescription and matching of [the wave theorem](wave.md#thermal-and-wave-hypotheses). Replace the equation by
$$
 (I+P_j(x))\partial_t^2\Psi+H_j\Psi=0,\qquad
 H_j=-\partial_x^2+V_j(x).
 \tag{1}
$$
On the real seed take the kinetic matrix real symmetric positive and the ordinary causal problem. We use the unperturbed hypotheses on $V_j$ either from that theorem or from [the heavy-channel estimate](mass.md). For each small **fixed** terminal circle require, on the lifted chord neighborhoods used from the seed to the end of both semicircles,
$$
 \|P_j(x)\|\le d_j,\qquad
 \|P_j(x)e_1\|+\|P_j(x)^t e_1\|
       \le d_j\,C |x|^\eta\quad (x\ \text{near zero}),\qquad
 d_j\longrightarrow0 .
 \tag{2}
$$
The exponent $\eta>0$ and domains can depend on the fixed circle. Include a slightly larger real seed segment so that it contains the causal region at speeds sufficiently close to one. The coefficients must be holomorphic on the indicated regions away from zero. For growing masses use (2) also on the two arcs with the conjugations $P\mapsto e^{\sigma M_j}P e^{-\sigma M_j}$ for the same weights as [there](mass.md#form-of-the-result), and with the transposed input for the receiver. There is **no** allowance of two extra mass powers for $P_j$. In all cases there are finitely many channels for each $j$ in this theorem.

Under these hypotheses the obstruction persists. More precisely, on the two deformations of [the characteristic paths](wave.md#two-characteristics) the separated boundary kernel continues as a holomorphic germ in the total time. Its difference from that with $P_j=0$ tends to zero uniformly on both terminal arcs. The two paths may give different germs at the far end. At a fixed radius no rate of convergence in $j$ is required. As in the earlier theorem these hypotheses have **not** been proved for the exact SYM correlator.

## A family of potential insertions

Use an auxiliary constant $w$ and let $R_j(w,t)$ be the separated causal boundary response of
$$
 \partial_t^2+H_j+wP_j .
$$
Write $R_{j,n}=[w^n]R_j$. We use the usual output normalization of [the separated response](front.md#analyticity-of-a-separated-wave-response). On the relevant complex deformations these functions satisfy on slightly smaller parameter charts
$$
 |R_{j,n}(t)|\le C_j \frac{(C d_j)^n}{(2n)!}.
 \tag{3}
$$
The constant $C$ is independent of $j,n$, with $C_j$ bounded on the terminal arcs. All constants can depend on the chosen fixed circle. The same estimate holds as a local distribution of bounded order prior to the pointwise evaluation. In particular the complex $t$ neighborhoods for the estimate may be taken of fixed positive size independently of $j$.

To see this, take the paths of [the wave theorem](wave.md#two-characteristics), including a small extension of the two affine ends as in [the kernel proof](front.md#analyticity-of-a-separated-wave-response). Such an extension is possible at fixed circle by the strict chord separations and the affine zones. For example take it much shorter than $h=r/1000$ there. In the range $r/4\le 1-u+v\le 2r$ at least one endpoint lies outside the small affine zones and the same signed imaginary separation holds. At the very tips $1-u+v$ can be slightly negative, which still leaves a distance comparable to $r$. Extend the time diamond as well. The transformed additional potential is $w\gamma'(u)\gamma'(v)P_j(\gamma(u)-\gamma(v))$, bounded by $|w| C d_j$. Each lift forcing in [the pairing](wave.md#separated-boundary-pairing) is affine in $w$, with its coefficient of $w$ bounded by $C d_j$ in $L^1_T L^2_X$ times a fixed smooth test norm. Here (2) handles the inverse power in the lift.

At a fixed label the unperturbed transformed problem has positive inverse-square base and bounded remaining potential of some size $B_j$ on the fixed charts. Its retarded $L^2\to L^2$ propagator costs at most
$$
 (T-S)\exp(C(1+B_j)(T-S)).
$$
Indeed the energy estimate bounds the time derivative, which can be integrated from the initial zero displacement. Thus $n$ ordinary potential insertions between source and receiver cost at most
$$
 C_j(C d_j)^n (T-S)^{2n+1}/(2n+1)! .
$$
The exponential factors multiply over disjoint time intervals, so $B_j$ occurs only in the prefactor. At most two insertions can instead come from the lifts. The associated polynomial loss in $n$ is absorbed into $C^n$. This proves the distributional version of (3). For the passage to point values one applies the parameter identities (3) of [the analytic kernel proof](front.md#analyticity-of-a-separated-wave-response) to each $w$ coefficient separately. Only a fixed number of derivatives and slightly larger charts are needed for the pointwise estimate, by the negative Sobolev argument there. On the two terminal arcs the prefactor is already uniform for bounded masses and fixed channel count.

## Keeping the factorial with unbounded masses

For [the growing-channel case](mass.md#a-mass-weighted-energy-estimate) one needs a refinement of the last estimate **on the two arcs only**. Use the positive diagonal base from that proof and its decomposition $W_0+W_1$. Include the small affine extensions of the paths. To make this precise one may take extension length $\ell\ll h$ and flatten the comparison mass $F_+$ for $X>1-h/4$. The extra region has $1-X\ge-2\ell$. The proof of (3) in [the mass estimate](mass.md#diagonal-optical-ray) is unchanged except for the strip $|1-X|=O(r)$, with time length $O(r)$ and the same $O((r\epsilon)^{-2/3})$ bound for the deformed mass and $O(h^{-2/3})$ for the flattened mass. The inverse-square difference near the diagonal has the same bounds using distance to the extended tips. The Hardy bound holds on the enlarged diamond. At a fixed small $r$ these estimates persist on sufficiently small complex parameter neighborhoods, by continuity and the uniform hypothesized coefficient bounds. Choose $r$ small first, then $j$ large, so the integrated loss of mass weight is strictly below $\sigma_0$ with a fixed margin.

In the ordered series separate the $m$ insertions of $W_1$ and the $n$ insertions of $wP_j$ in the interior. For $m\ge1$ spend $\sigma_0/m$ per $W_1$ as in [(5) of the mass proof](mass.md#a-mass-weighted-energy-estimate). Each such insertion requires the energy bound for the solution immediately before it. An insertion of $wP_j$ needs only the solution in $L^2$. Fix the $m$ times of $W_1$. Within any resulting interval of length $l$, $k$ insertions of $wP_j$ from an initial force to a final energy estimate cost, omitting the common energy exponential,
$$
 (C d_j |w|)^k\, l^{2k}/(2k)! .
$$
There are $k$ sine gaps with an extra time factor and the last propagator uses energy. This is the elementary ordered integral on the simplex of gaps. A last output in $L^2$ can use the same bound since total time is bounded. The product of the energy exponentials is controlled by the single $W_0$ bound, independently of $n,m$. By the multinomial expansion, summing over all allocations of $n$ insertions to the intervals costs at most
$$
 (C d_j |w|)^n (T-S)^{2n}/(2n)! .
$$
The remaining ordered integration of the $m$ times gives precisely the convergent majorant
$$
 1+\sum_{m\ge1}\left(\frac{m}{e\sigma_0}\right)^m
                (c^{-1/2}\int b)^m/m!
$$
from the mass proof. The source and receiver coefficients are bounded in the weighted spaces by hypothesis. The same absorption of at most two lift insertions and the same local analytic evaluation now give (3) with a uniform prefactor on the arcs. This separation of the two sorts of insertions matters, since a single geometric bound on their total number would lose the required factorial.

## Recovering a kinetic perturbation

On a fixed slightly smaller complex neighborhood Cauchy's inequality and (3) give normal convergence for $d_j$ small enough of
$$
 \mathcal P_j(t)=\sum_{n\ge0}\partial_t^{2n} R_{j,n}(t).
 \tag{4}
$$
The radius condition on $d_j$ is independent of $C_j$. On the two end arcs the difference of (4) from the term $n=0$ is $O(d_j)$.

There is an identification issue in (4). A formal replacement of $w$ by $\partial_t^2$ need not in general compute a causal solution with changed speeds. We prove the equality at the real seed by testing the exact remainder at order $p$ with **tests depending on $p$**.

On the real interval write $G_0,G$ for the homogeneous-boundary retarded inverses of the unperturbed and perturbed problems. Work in the common causal region, extending the real coefficients outside a slightly larger one if necessary. Finite speed holds with speed at most $(1-d_j)^{-1/2}$ for (1) by the local wave energy inequality, since $I+P_j\ge(1-d_j)I$. The same argument gives the $L^2$ sine bound used above, with an extra bounded factor from the inverse kinetic matrix and a fixed-label growth exponential. One may approximate away from the singular end by imposing the Friedrichs condition as in [the endpoint comparison](front.md#comparison-on-shrinking-diamonds). In particular in an iterated product with only one occurrence of $G$ that bound adds just a prefactor. Time translation invariance gives the finite identity
$$
 G=\sum_{n=0}^{p-1}(-G_0P_j)^n G_0 \partial_t^{2n}
           +(-G_0P_j)^p G\partial_t^{2p}.
 \tag{5}
$$
It follows by iterating $G=G_0-G_0P_j\partial_t^2G$ on smooth compact sources with vanishing past. The two lift forcings also acquire $P_j\partial_t^2 E$ instead of $wP_j E$. Transferring even derivatives between receiver and source in the pairing shows that all terms of total order below $p$, including lift contributions, give exactly the first $p$ terms of (4). Use (5) with $p$ reduced by the number of insertions in the lifts, for $p\ge3$. Lift pair contact terms have disjoint time supports. The integrated remainder in absolute value is bounded by
$$
 C_j\,\frac{(C d_j)^p}{(2p-4)!}\,
       \|g\|_{C^4}\|f\|_{C^{2p+4}}
 \tag{6}
$$
on fixed real seed supports, using the same ordered sine estimate. All extra derivatives can be transferred to the input by time translation. The constants in $C^p$ do not depend on $j$.

Choose each test to be the convolution of any fixed smooth test on a slightly smaller support with $2p+6$ probability boxes, each centered at zero and of width $\ell/(2p+6)$, with small fixed $\ell>0$. The convolution tends to the original test in $C^\infty$, since the total variance tends to zero. It stays in the allowed support. Its derivative of order $k\le 2p+6$ costs at most $[2(2p+6)/\ell]^k$ times the initial sup norm, by differentiating $k$ different boxes as finite signed measures. Take the receiver fixed or use the same approximation there. Hence (6) tends to zero for $d_j$ below a fixed positive threshold, by the factorial lower bound. The exact causal pairing has a distributional limit on these tests, and the partial sum has the limit (4) by normal convergence. This proves equality to the actual kernel on an open real seed interval.

The analytic continuations in (4) therefore agree with the given physical response wherever it extends along the two specified paths. If common thermal holomorphy held, the integral against $(\zeta-a)^2 d\zeta$ at $t=2\zeta$ around the terminal circle would vanish. The convergence of the unperturbed wave on the two arcs follows by [the wave argument](wave.md#the-contradiction) or [the mass bound](mass.md#passage-to-the-boundary-pairing), using (3) of [the kernel argument](front.md#analyticity-of-a-separated-wave-response) to pass from test estimates to points. The limit of the integral is nonzero by the classical pole. This gives the contradiction for (1).

The equation still has only two time derivatives and is local in the optical coordinate. Neither (2) in the growing-mass norm nor reduction to such an exact equation follows from a fixed-order derivative expansion. In particular polynomial spectral weight of a tidal vertex in a Fock basis gives no exponential mass bound of the required kind.
