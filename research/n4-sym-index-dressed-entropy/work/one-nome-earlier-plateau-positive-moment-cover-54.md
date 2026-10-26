# An earlier outer plateau

Date: 2026-10-27. Batch 54, baseline `c04434d`. The exploration entry was reread in full for this focused continuation. A single new whole-parameter certificate proves the constant-height interval $[3/4,4/5]$. On the new admissible profile $\psi_{54}$ defined below, it extends the actual outer result to

$$
\boxed{
\operatorname{TV}_{\psi_{54}}\!\left(\frac34\le r<1\right)
\le C N^6e^{-N^2/64},\qquad N\ge64.
}
\tag{1}
$$

This is the same complete trace-form normalization as in [the outer closure](one-nome-outer-closure-positive-moment-cover-54.md) and [the complete physical boundary bound](one-nome-complete-pair-boundary-bound-54.md). The full physical insertion, its scalar normalization, the original trace constraint, both center directions, the exact center Jacobian, and the centered coarea measure are retained. The constant is independent of rank. The previous stronger outer rates remain valid from $r=4/5$ and $r=17/20$ onward.

The new profile preserves $\psi_{53}$ through $r=0.71$, joins to the same flat-height phase on $[0.71,0.75]$, and is flat in height for $r\ge0.75$. Its joining interval is still unestimated. This is a new profile and a new support result; no historical certificate or old-profile conclusion is changed. The result awaits separate review.

## One admissible profile

Retain the unchanged physical base point $c_0=c_{47}(9/10)$ and height

$$
Y_0=\frac{2\operatorname{Im}c_0}{1-|c_0|^2},\qquad
0.48897846576946197\le Y_0\le0.48897846576946210.
\tag{2}
$$

For $r\ge71/100$, put

$$
\psi_{\rm flat}(r)=\arcsin\!\frac{Y_0(1-r^2)}{2r}.
\tag{3}
$$

Let $\mathfrak s$ be the smooth step from zero to one defined explicitly in [the profile proof](one-nome-earlier-plateau-profile-54.md), and set $\chi(r)=\mathfrak s(25(r-71/100))$. The new profile is

$$
\boxed{
\psi_{54}(r)=
\begin{cases}
\psi_{53}(r),&r\le71/100,\\
(1-\chi(r))\psi_{53}(r)+\chi(r)\psi_{\rm flat}(r),
&71/100<r<3/4,\\
\psi_{\rm flat}(r),&3/4\le r<1.
\end{cases}}
\tag{4}
$$

The step is flat to every order at its endpoints. The profile proof establishes a smooth compactly supported homotopy from $\psi_{53}$ to (4), keeps the image-circle height below $49/100$, and preserves the complete nested physical domain. It bounds the center Jacobian by 261 on the new join and by $6/5<2$ on the plateau. Thus the exact global center transport and the established physical boundary estimate apply to the same original integral.

All previously certified intervals below $0.71$ retain their original profile and integrand. In particular, the origin, the interior shell, the companion connected inner result, and $[0.6999,0.7001]$ are preserved. For $r\ge0.8$, the new profile agrees exactly with $\psi_{53}$, so every completed outer certificate and the exact $r=0.9$ reference point are also preserved.

## One complete support certificate

The complete physical data and all 37 trial vectors remain at $c_0$. Write the full fixed-reference rate at auxiliary vertex $\zeta_j$ as

$$
\mathcal R_j(r,w)=K_j+
2\operatorname{Re}\{h_j(w)-\bar\gamma_jM_{b(r)}(w)\},
\qquad |w|=1,
\tag{5}
$$

where $K_j$ is the full scalar plus quadratic trial value, $h_j$ is the complete analytic residual with its first harmonic restored, and

$$
\begin{aligned}
s(r)&=\frac12\operatorname{arcosh}
\frac{1+r^2}{(1-r^2)\sqrt{1+Y_0^2}},\\
b(r)&=\tanh\{s(9/10)-s(r)\},\qquad
M_b(w)=\frac{w+b}{1+bw}.
\end{aligned}
\tag{6}
$$

These are exactly the full-source quantities in [the fixed-height transfer theorem](one-nome-fixed-height-positive-moment-transfer-53.md) and the outer-closure proof. Only the rational centering parameter changes with radius. The nonpositive affine correction is discarded as before, and the stable centered comparison bounds the actual fixed-auxiliary integral by $C_jN^4\exp(N^2\max_w\mathcal R_j)$ on this compact interval.

No new optimization is needed. The calculation reuses the saved complex slopes proposed at $r=0.75$ in the original [plateau discovery](one-nome-positive-moment-plateau-discovery-54.json). That point was explicitly a hypothetical constant-height diagnostic on $\psi_{53}$; it becomes an actual plateau point on (4). The old diagnostic record is left unchanged.

The new [bounded discovery](one-nome-earlier-plateau-discovery-54.py) and its [data](one-nome-earlier-plateau-discovery-54.json) first maximize the centering term over the whole parameter interval at each sampled circle point. With the same $r=0.75$ slopes, the sampled maximum over $[0.75,0.8]$ equals the endpoint maximum, giving a cell indicator about $-0.02540764$. This only proposes the certificate. The complete inequality comes from the separate outward calculation.

The [outward script](one-nome-earlier-plateau-circle-taylor-54.py) uses 192-bit Arb arithmetic, the existing order-24 trial vectors, 180 retained vector-product factors, and 80 retained nonvector source orders. Every omitted physical factor, source order, and output moment mode is included through the established complete value-tail bounds. The largest support-tail cost remains below $0.000100928430$.

The whole parameter interval is enclosed as

$$
0.3581621149451405\le b(r)\le0.4632502294507743,
\qquad \frac34\le r\le\frac45.
\tag{7}
$$

For each fixed angular midpoint, $M_b(e^{i\theta})$ traces the unit-circle arc between its endpoint phases. The script encloses the real centering term on that entire arc, and applies the complete angular Taylor enclosure with whole-parameter derivative bounds. The exact dyadic partition of $[0,\pi]$ and reflected arcs cover the full circle. This is one interval theorem, not interpolation between sampled radii.

The [saved certificate](one-nome-earlier-plateau-circle-taylor-54-r0p75-0p8.json) proves

$$
\boxed{
\max_j\sup_{3/4\le r\le4/5}\sup_{|w|=1}\mathcal R_j(r,w)
\le-0.14079355370244637<-\frac9{64}.
}
\tag{8}
$$

The successful run uses 675 accepted half-circle arcs and 1,318 interval evaluations, with maximum subdivision depth six and recorded time 87.70 seconds on one computation thread. No radial subdivision, new slope proposal, quadratic program, semidefinite program, or rerun of a passed interval was required.

## Actual integral and outer overlap

The same auxiliary domain

$$
\Omega=
\left\{\left|\zeta-\frac{121}{100}\right|\le\frac{167}{100}\right\}
\cap\{|\zeta|\le3\}
\tag{9}
$$

is valid uniformly for every real automorphism parameter $0\le a<1$. Its conditional-mean clearance is greater than $0.2439750630790701>6/25$, so the positive auxiliary localization loses at most the relative fraction $e^{-36N^2/625}+e^{-N^2/8}$. The denominator remains positive for $N\ge3$.

The retained 25 half-unit auxiliary squares have 37 vertices. The actual Hölder cell theorem adds at most $1/8=8/64$ to the largest vertex bound. Equation (8) therefore gives the complete auxiliary-cell rate

$$
\mathcal R\le-0.015793553702446363<-\frac1{64}
\qquad\left(\frac34\le r\le\frac45\right).
\tag{10}
$$

The fixed-auxiliary comparison contributes $N^4$, auxiliary integration contributes $N^2$, and every remaining comparison, localization, center Jacobian, and normalization factor is uniformly bounded on this compact interval. Hence

$$
\operatorname{TV}_{\psi_{54}}\!\left(\frac34\le r\le\frac45\right)
\le C_0N^6e^{-N^2/64},\qquad N\ge3.
\tag{11}
$$

The already completed outer theorem applies unchanged on $[4/5,1)$ because the profiles are identical there. Its actual total variation is at most $C_1N^6e^{-N^2/32}$ for $N\ge64$; it also retains rate $1/8$ from $17/20$ onward. That theorem integrates the compact fixed-reference estimate only through $1-2^{-74}$ and uses the separate complete Haar boundary bound beyond that point. Thus no uniform-to-boundary Gaussian prefactor is assumed. The endpoints of (11) and the existing outer interval match exactly at $4/5$, proving (1).

## Remaining interval and historical scope

Together with the companion inner extension through $r=0.45$, the still unresolved compact region is $(0.45,0.75)$, apart from the preserved band $[0.6999,0.7001]$. The new join $[0.71,0.75]$ lies in that unresolved region. Its smooth admissibility and bounded Jacobian do not supply a suppression estimate.

The separate [varying-height attempt](one-nome-actual-join-height-enclosure-54.md) concerns the old $\psi_{53}$ join on $[0.75,0.8]$. It remains a record about that distinct old profile, including its enclosure failure. The present proof changes the admissible profile so that this interval has the fixed reference height and then certifies its complete physical support directly. It does not transfer an old varying-height estimate to the new join.

Consequently the new outer theorem narrows the missing region but does not establish the full one-nome pressure limit or the four-charge proposition.

## Reproduction

Run the one new whole-interval certificate:

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-earlier-plateau-circle-taylor-54.py --rlo 0.75 --rhi 0.8 --reference 0.75 --vertex-target -0.140625
```

The command verifies the complete source and quadratic tails, every angular arc and its reflection, every auxiliary vertex and cell, and exact angular coverage before writing the successful output. Its radius strings are the exact rationals $3/4$ and $4/5$.
