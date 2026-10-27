# Complete middle center cover

Date: 2026-10-27. Batch 55, baseline `ba62baa`. The exploration entry was reread in full. On the unchanged admissible profile $\psi_{54}$, nine adjoining outward certificates prove

$$
\boxed{
\operatorname{TV}_{\psi_{54}}\!\left(\frac35\le r\le\frac34\right)
\le C N^6e^{-N^2/64},\qquad N\ge3.
}
\tag{1}
$$

The constant is independent of rank. The largest certified auxiliary-cell upper rate is $-0.016585918864863766<-1/64$. This includes the entire smooth join $[0.71,0.75]$. Combined with [the actual inner continuation through $0.6$](one-nome-middle-covariance-cover-55.md) and [the earlier outer plateau from $0.75$](one-nome-earlier-plateau-positive-moment-cover-54.md), there is no remaining radial gap on this actual center cycle.

Every physical source factor and moment mode, the original trace constraint, both center directions, the exact center Jacobian, and the original centered coarea measure are retained. The 24 stored entries in each trial vector are finite choices in an infinite-dimensional comparison, rather than a truncation of the physical insertion. The result awaits separate review. The full one-nome integration and its normalization are addressed separately; the universal four-charge coefficient-entropy proposition is not inferred from this bound.

The completed calculation is recorded in the [exact cover summary](one-nome-reference-middle-cover-summary-55.json) and [summary checker](one-nome-reference-middle-cover-summary-55.py). Six patches use [direct height enclosures](one-nome-reference-middle-circle-55.py); the last three use [combined height Taylor enclosures](one-nome-reference-middle-height-taylor-55.py). All nine use the same 37 new finite witnesses.

## Actual measure and fixed profile

Keep the physical point

$$
\vartheta=\frac{13}{10},\qquad
p=e^{-\vartheta/17-5\pi i/102},\qquad
q=p^{50},\qquad \xi=ie^{-\vartheta},\qquad \xi^3=pq.
\tag{2}
$$

The total variation in (1) has the same complete trace-form normalization as the earlier actual center estimates. In particular, the original positive centered coarea measure is

$$
d\sigma_N(w)=(N^2-|P_2(w)|^2)\delta^{(2)}(P_1(w))\,d\mu_N(w).
\tag{3}
$$

If $\Phi_{G_{\rm full}}$ is the exact transported full integrand, the center contribution over a radial set $I$ is bounded in absolute value by

$$
\int_I\!\int_0^{2\pi}
r\,|1+ir\psi_{54}'(r)|
\int\!\left|\Phi_{G_{\rm full}}
\bigl(ce^{i\varphi},ce^{-i\varphi};w\bigr)\right|
\,d\sigma_N(w)\,d\varphi\,dr,
\quad c=re^{i\psi_{54}(r)}.
\tag{4}
$$

The full insertion includes its Cartan factor. Formula (4) contains no additional normalized center-angle measure. Its exact normalization and transport are those of [the actual center application theorem](one-nome-connected-annulus-theorem-54.md). Passing from the trace-form integral to the physical $SU$ index retains the fixed rank-independent scalar factor; it does not alter the suppression exponent in (1).

The [batch-54 profile](one-nome-earlier-plateau-profile-54.md) is unchanged: it agrees with the prior profile through $r=71/100$, uses the explicit smooth phase blend on $[71/100,3/4]$, and has constant image-circle height thereafter. Its old base point $c_0=c_{47}(9/10)$ and height $Y_0=2\operatorname{Im}c_0/(1-|c_0|^2)$ are unchanged. In particular, every earlier inner, shell, $0.7$-band, outer, and boundary certificate retains its actual contour.

For the current center, write

$$
Y(r)=\frac{2r\sin\psi_{54}(r)}{1-r^2},\qquad
 d(r)=it(r),\quad t(r)=\frac{Y(r)}{\sqrt{1+Y(r)^2}+1},
\qquad c(r)=M_{a(r)}(d(r)),
\tag{5}
$$

where $M_a(v)=(v+a)/(1+av)$ and $a(r)$ is real. The transported positive shape measure obeys the exact rational constraint $\int M_{-a(r)}(v)\,d\nu(v)=0$. No polynomial approximation to that constraint is made.

## Full stable reference comparison

The new [whole-height rank-one certificate](one-nome-uniform-middle-rank-one-gap-55.md) proves

$$
H(it)-6uu^*\le0.890015977188574\,I<\frac9{10}I,
\qquad \frac{43}{100}\le Y\le\frac{49}{100}.
\tag{6}
$$

This is a complete operator inequality, including every output mode and physical tail. Its six height panels cover the full range required here. The rational vector $u$, supported through mode 15, is fixed throughout the calculation.

At the pure imaginary reference center, put

$$
A=I-H(d)+6uu^*,\qquad
b_\zeta=\tau(d)+\sqrt6\,\zeta u,\qquad
\sigma_\zeta=\operatorname{Re}S(d)-|\zeta|^2.
\tag{7}
$$

There is no real-translation scalar $B$ in this reference. The [conditioned support theorem](one-nome-conditioned-center-support-interface-55.md) permits any analytic trial vector $y$, including a nonzero first entry. For every complex slope $\gamma$, the actual fixed-auxiliary comparison is bounded by $CN^4$ times the exponential of $N^2$ times

$$
\boxed{
\sigma_\zeta+y^*Ay+
\max_{|v|=1}2\operatorname{Re}
\left\{h_{b_\zeta-Ay}(v)-\bar\gamma M_{-a}(v)\right\}.
}
\tag{8}
$$

Here $h_x(v)=\sum_{k\ge1}\bar x_kv^k/\sqrt{k}$. The exact comparison also has an explicit nonpositive affine-constraint correction; omitting it gives (8). The theorem retains the original centered Haar and coarea measure. Its prefactors are uniform on the compact parameter set in (5), because (6), the complete trace-class norms, and the analytic trial-source norms are uniform there.

When $y$ is supported through mode $J$, the quadratic $y^*Ay$ uses the exact full $J\times J$ compression. There is no omitted-row contribution to that quadratic. The infinite output of $Ay$ is retained in the complete circle function in (8).

## New finite witnesses

The new witness search uses the exact positive reweighting of the rational center constraint. Let $\kappa_0=1$, and impose

$$
\kappa_1=\frac{2a}{1+a^2},\qquad
T_{J+1}(\kappa)\succeq0,
\qquad
\nu_k=\eta_a\{(1+a^2)\kappa_k-a(\kappa_{k-1}+\kappa_{k+1})\},
\quad \eta_a=\frac{1+a^2}{(1-a^2)^2}.
\tag{9}
$$

This is an exact finite projection of the positive rational-center moment body. The finite concave objective is

$$
\sigma_\zeta+2\operatorname{Re}(b_{\zeta,J}^*z)-z^*A_Jz,
\qquad z_k=\nu_k/\sqrt{k},\quad 1\le k\le J.
\tag{10}
$$

The [discovery driver](one-nome-reference-kappa-discovery-55.py) takes $J=24$ and solves (10) at the actual point $r=0.65$ for the same 37 auxiliary vertices used in the outer proof. It then chooses each complex $\gamma$ by a sampled complete-circle linear program. All entries in the resulting [saved witness file](one-nome-reference-kappa-discovery-55-r0p65-j24.json) are subsequently treated as exact finite binary choices. Solver feasibility and optimization tolerances are not used to prove (1).

The first moment is retained in every new trial vector. This materially improves the discovery margin: at $r=0.65$ the new sampled worst vertex rate is approximately $-0.5818633$, whereas reuse of the old outer-reference vectors gave a much smaller cell margin. The new search's sharp triangle-cell indicator is about $-0.5314331$. These numbers only motivate the proposed witnesses. All final rates below are proved by outward whole-circle and whole-parameter bounds.

The same 37 vectors and slopes are used on all nine radial panels. The [fixed-witness probes at $0.6$](one-nome-reference-reuse-discovery-55-r0p6-from0p65-j24.json) and [$0.75$](one-nome-reference-reuse-discovery-55-r0p75-from0p65-j24.json) also remain discovery records. No endpoint probe replaces a radial interval proof.

## Complete analytic enclosure

The [physical-data implementation](one_nome_reference_physical_data_55.py) supplies the full complex kernel, scalar, and source and their complete remainder bounds. At $d=it$, the source coefficient recurrence has no subtraction:

$$
P_{m,k}=tP_{m,k-1}+P_{m-1,k-1}+tP_{m-1,k},\qquad
\sqrt{k}[v^k]M_{it}(v)^m=\sqrt{k}\,i^{m-k}P_{m,k}.
\tag{11}
$$

This permits direct whole-height coefficient enclosures. The scalar and linear source use the full $f_m$ series, which is absolutely convergent in this frame. The quadratic vector family uses its exact nested factor maps; the remaining source uses the complete nonvector coefficients. The [data note](one-nome-imaginary-reference-data-55.md) and [circle-jet note](one-nome-imaginary-reference-circle-jet-55.md) give the formulas and their complete tails.

Every successful run uses 256-bit Arb arithmetic, 220 retained vector-product factors, and 100 retained nonvector source orders. These are computational cutoffs with complete remainders. If $\varepsilon_S,\varepsilon_H,E_\tau,E_V,E_R$ are the uniform scalar, operator, linear-function, vector-column, and nonvector-column bounds, the added full rate error is

$$
\varepsilon_S+\varepsilon_H\|y\|^2
+2\left\{E_\tau+
\sum_{k=1}^{24}|y_k|(E_V)_k+\|y\|E_R\right\}.
\tag{12}
$$

The operator tail is below $7.71\times10^{-7}$ on the successful panels, and the largest added support-function tail is below $1.815\times10^{-6}$. All output modes of every retained analytic column are evaluated by their generating functions.

Repeated complex interval powers can inflate a fixed height width. The final implementation evaluates the nonvector powers by binary integer exponentiation. For a vector factor, write $T(v)=q+\epsilon v/(1+\delta v)$, where $q=-\delta$ and $\epsilon$ retains its explicit factor $p^n$. The exact difference is evaluated as

$$
T^k-q^k=(T-q)R_k,\qquad
R_1=1,\quad R_{2m}=R_m(T^m+q^m),\quad
R_{2m+1}=TR_{2m}+q^{2m}.
\tag{13}
$$

The angular derivatives use the closed binary-power formulas. This preserves the small physical factor while avoiding a long chain of rectangular interval products.

For each angular arc, the code evaluates the retained real rate at its midpoint and its first two angular derivatives, giving the upper enclosure

$$
f(\theta_0)+h|f'(\theta_0)|
+\frac{h^2}{2}\sup_{|\theta-\theta_0|\le h}|f''(\theta)|.
\tag{14}
$$

The derivatives are actual derivatives, so the factor $1/2$ is present. At a fixed angular midpoint, $M_b(e^{i\theta_0})$ traces the unit-circle arc between the two endpoint phases of the real parameter interval. The centering term is enclosed directly on that arc. Reflected angles are checked with the same complex witness coefficients. Exact rational adjacency verifies the accepted cover of $[0,\pi]$, so the full circle is covered.

## Actual profile boxes and combined height variation

On the unblended part, the old height is the increasing function

$$
Y_{\rm old}(r)=
\frac{49/100}{\sqrt{1+
\{(49/100)(r^{-1}-r)/(2\sin\psi_0)\}^2}}.
\tag{15}
$$

Its endpoint hull encloses each panel below $0.71$. On the join, let $K(r)=2r/(1-r^2)$ and let $\chi$ be the specified smooth step. Concavity of sine gives

$$
Y(r)\ge(1-\chi(r))Y_{\rm old}(r)+\chi(r)Y_0.
\tag{16}
$$

For a panel $[r_-,r_+]$, write $K_-=K(r_-)$, $K_+=K(r_+)$ and

$$
\Delta\psi=
\frac{Y_0-Y_{\rm old}(r_-)}
{K_-\sqrt{1-(Y_0/K_-)^2}}.
\tag{17}
$$

The interpolation remainder for sine gives the upper bound

$$
Y(r)\le
(1-\chi(r_+))Y_{\rm old}(r_+)+\chi(r_+)Y_0
+\frac{K_+\Delta\psi^2}{8},
\tag{18}
$$

which may also be bounded by $Y_0$. Equations (16)–(18) enclose the actual joining profile without assuming its height is monotone. The independent real-automorphism box follows from

$$
a(r,Y)=\tanh\!\left[
\frac12\operatorname{arcosh}
\frac{1+r^2}{(1-r^2)\sqrt{1+Y^2}}\right],
\tag{19}
$$

which increases with $r$ and decreases with $Y$.

The last three panels use the [combined height Taylor theorem](one-nome-combined-height-taylor-55.md). At the midpoint $t_0$ of the imaginary-center box, apply (14). Add

$$
\Delta t\sup_{t,\theta}
\left|C_t+2\operatorname{Re}
\left\{(h_\tau)_t+\sum_k\bar y_k(H_k)_t\right\}\right|,
\tag{20}
$$

where $C$ is the retained scalar plus quadratic and $H_k$ is the complete retained output-column function. The supremum is enclosed over the whole height box and angular arc. The derivative of the combined physical expression is taken before its absolute value, retaining cancellations lost by separate height boxes. The rational centering parameter is held independent within its already enclosed box.

The retained kernel derivative is exactly

$$
K_t=\frac{i}{1+t^2}[G,K],\qquad
G_{k-1,k}=\sqrt{k(k-1)},\quad
G_{k+1,k}=-\sqrt{k(k+1)}.
\tag{21}
$$

A single extra retained row and column supplies all boundary terms for the finite quadratic. The same generator identity gives the infinite-output column derivative; the scalar and linear-source derivatives follow by differentiating their convergent full-$f_m$ sums. Formula (20) differentiates only the retained physical functions. The uniform complete value error (12) is added once afterward. No derivative bound for an omitted physical tail is assumed.

## Completed radial cover

The nine successful panels are:

| Radial panel | Height enclosure | Largest vertex upper bound | Largest cell upper bound | Accepted half-circle arcs |
| --- | --- | ---: | ---: | ---: |
| $[0.6,0.6125]$ | Direct | $-0.14215086735054164$ | $-0.017150867350541634$ | 129 |
| $[0.6125,0.625]$ | Direct | $-0.14158591886486377$ | $-0.016585918864863766$ | 116 |
| $[0.625,0.6375]$ | Direct | $-0.1443489434683034$ | $-0.0193489434683034$ | 110 |
| $[0.6375,0.65]$ | Direct | $-0.15582265119982816$ | $-0.030822651199828157$ | 106 |
| $[0.65,0.6625]$ | Direct | $-0.1802729990240122$ | $-0.05527299902401219$ | 106 |
| $[0.6625,0.675]$ | Direct | $-0.15779380793287787$ | $-0.03279380793287786$ | 105 |
| $[0.675,0.71]$ | Combined first $t$ derivative | $-0.18695393419268222$ | $-0.06195393419268221$ | 105 |
| $[0.71,0.73]$ | Combined first $t$ derivative | $-0.14874079061795958$ | $-0.02374079061795958$ | 125 |
| $[0.73,0.75]$ | Combined first $t$ derivative | $-0.15510338269728263$ | $-0.03010338269728263$ | 106 |

The [summary checker](one-nome-reference-middle-cover-summary-55.py) reads decimal endpoints as exact rational numbers and verifies that their union is exactly $[3/5,3/4]$. It checks the common profile, moment order, height and automorphism domains, auxiliary vertices and cells, localization padding, and strict rate bounds. The [saved summary](one-nome-reference-middle-cover-summary-55.json) names every certificate and the corresponding driver. The successful runs use 1,008 accepted half-circle arcs, 1,728 interval evaluations, and about 205 seconds on one computation thread.

Seven unsuccessful broad or stronger-target enclosures are preserved in [the attempt record](one-nome-reference-middle-enclosure-attempt-55.json). They record interval overestimation and exhausted angular subdivision; none asserts a positive physical rate. The final construction uses stabilized powers, a sufficient clean target, adjoining panels, and the combined height bound. No closed inner or outer certificate was rerun.

## Actual auxiliary and radial integration

The fixed auxiliary domain is

$$
\Omega=
\left\{\left|\zeta-\frac{121}{100}\right|\le\frac{167}{100}\right\}
\cap\{|\zeta|\le3\}.
\tag{22}
$$

For every real automorphism parameter $0\le a<1$, the conditional-mean clearance is greater than $0.2439750630790701>6/25$. The positive Hubbard–Stratonovich localization therefore loses at most the relative fraction

$$
e^{-36N^2/625}+e^{-N^2/8}.
\tag{23}
$$

The resulting denominator is positive for $N\ge3$. This estimate holds for each empirical shape before integrating its positive physical weight.

The 25 retained upper-half-plane squares have side length $1/2$ and 37 vertices. Their exact geometric cover and actual Hölder interpolation are unchanged from the established auxiliary theorem. Reflection covers the lower half-plane. Each square costs at most $1/8$ above its largest vertex bound. Every panel has vertex rate strictly below $-9/64$, and therefore every retained auxiliary point has rate strictly below $-1/64$.

The actual fixed-auxiliary comparison in (8) contributes $N^4$, and the positive auxiliary integral contributes $N^2$. The complete comparison constants, localization denominator, center Jacobian, and radial and center-angle integrals are uniformly bounded on the compact interval $[3/5,3/4]$. This proves (1) for the actual absolute center contribution.

The sharper [two-triangle cell theorem](one-nome-sharp-auxiliary-cell-certificate-55.md) was useful in diagnosing the old witnesses. The final nine-panel proof already succeeds with the simpler $1/8$ cell rule. No sharp-cell indicator is substituted for an outward vertex certificate.

## Local uniformity and scope

Keep the profile, rational direction $u$, finite trial vectors, slopes, auxiliary cover, and radial panels fixed at the base point. The full operator and analytic-circle source functions depend continuously on the balanced physical fugacities in the relevant operator and uniform-function norms. The nested-circle condition and every geometric source-tail ratio have strict margins on this compact middle interval. The stable gap (6) and the final cell inequalities are also strict.

Consequently a sufficiently small fixed neighborhood in the full balanced fugacity space preserves these comparisons and gives, for example, the uniform weaker rate $1/128$ with a common $CN^6$ prefactor. The neighborhood does not shrink with $N$. This note asserts existence of such a neighborhood, not an explicit numerical radius. It does not replace the separate origin and boundary arguments needed for local uniformity of the complete one-nome integral.

Together with the companion inner and outer results, (1) supplies the previously missing actual middle estimate. The full-cycle limiting constant and physical normalization are recorded in [the complete integration theorem](one-nome-full-cycle-limit-55.md). Neither a pointwise one-nome limit nor this local uniformity, by itself, proves the required universal four-charge coefficient-window entropy.

## Reproduction

For the first six rows of the table, run

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-reference-middle-circle-55.py --rlo <lower-radius> --rhi <upper-radius> --vertex-target -0.140625
```

For the last three rows, run

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-reference-middle-height-taylor-55.py --rlo <lower-radius> --rhi <upper-radius> --vertex-target -0.140625
```

Both commands use the saved $r=0.65$, $J=24$ witnesses by default. Finally, run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/one-nome-reference-middle-cover-summary-55.py
```

The summary command only aggregates saved successful outputs; it performs no physical or circle recomputation.
