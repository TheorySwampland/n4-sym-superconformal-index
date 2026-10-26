# A connected outer center cover

Date: 2026-10-27. Batch 53, baseline `83186bc`. The exploration entry was reread in full. On the admissible constant-height outer profile defined below, the actual complete center integral now has the connected bound

$$
\boxed{
\operatorname{TV}\!\left(\frac{17}{20}\le r\le\frac{19}{20}\right)
\le C N^6e^{-N^2/8},\qquad N\ge3.
}
\tag{1}
$$

The constant is independent of $N$. Six outward patches cover $[0.85,0.95]$ exactly, with global certified auxiliary-cell rate at most $-0.12502705425016788$. Every physical source and moment mode is retained, as are the original trace constraint and coarea measure. The finite moment order 24 specifies trial vectors for the certificate, rather than a truncation of the physical insertion.

The new result uses an explicit deformation of the outer center profile. It preserves the earlier origin and interior certificates and the exact base point at $r=0.9$. The joining region remains part of the unresolved radial gap. A complete radial cover, the full one-nome pressure limit, and a charge-window conclusion are not established here. The result awaits separate review.

The [outward circle script](one-nome-positive-moment-circle-taylor-53.py), [exact cover summary](one-nome-positive-moment-cover-summary-53.json), and [summary checker](one-nome-positive-moment-cover-summary-53.py) record the completed calculation. The analytic justification for moving the certificate is the companion [fixed-height transfer theorem](one-nome-fixed-height-positive-moment-transfer-53.md).

## One admissible outer profile

Let $c_0=c_{47}(9/10)$ be the unchanged batch-52 base point, and define

$$
Y_0=\frac{2\operatorname{Im}c_0}{1-|c_0|^2},\qquad
0.48897846576946197\le Y_0\le0.48897846576946210.
\tag{2}
$$

Retain the previous phase profile for $r\le3/4$. Join smoothly on $[3/4,4/5]$ to

$$
\psi_{\mathrm{flat}}(r)
=\arcsin\!\left(\frac{Y_0(1-r^2)}{2r}\right),\qquad r\ge\frac45.
\tag{3}
$$

The explicit join and global admissibility proof are in the fixed-height transfer note. Its height remains below $0.49$. The complete physical factor product stays in the same nested, zero-free domain, so the exact global center transport applies. The origin interval, the shell near $\sqrt{13}/12$, and $[0.6999,0.7001]$ keep their previous profiles.

On the outer plateau,

$$
c(r)=\tanh(s(r)+it_0),\qquad
\tan(2t_0)=Y_0,
\qquad
s(r)=\frac12\operatorname{arcosh}
\frac{1+r^2}{(1-r^2)\sqrt{1+Y_0^2}}.
\tag{4}
$$

Thus the purely imaginary reference center $d=i\tan t_0$ is fixed. The real automorphism parameter varies through $a(r)=\tanh s(r)$. The physical reference operator, source, and scalar can remain at the single certified height (2).

## One fixed family of trial vectors

Use the full rank-one decomposition from [batch 51](one-nome-chiral-rank-one-certificate-51.md),

$$
Q_d=H(d)-6uu^*,\qquad A_d=I-Q_d\ge\frac1{10}I.
\tag{5}
$$

The rational vector $u$ is supported on modes $1,\ldots,15$. Let $a_0=a(9/10)$, $\beta_k(a)=a^k/\sqrt{k}$, and retain the 37 saved batch-52 trial vectors $y_j$, each supported on original centered modes $2,\ldots,24$. Define the analytic reference vectors

$$
w_j=\beta(a_0)+U_{a_0}^*y_j.
\tag{6}
$$

They stay fixed as $r$ changes. Taking the complete stable source $t=A_dw_j$ in the actual centered Haar comparison gives quadratic rate $w_j^*A_dw_j$, together with an explicit nonpositive affine-constraint correction. Dropping that correction is a valid upper bound and loses no rate at the base point. The exact proof, including the polynomial prefactor for the actual coarea integral, is in equations (5)–(11) of the fixed-height transfer note.

For clarity, write the fixed base data as

$$
\begin{aligned}
u_0&=U_{a_0}u,\qquad B_0=u^*\beta(a_0),\qquad
A_0=I-H(c_0)+6u_0u_0^*,\\
b_{0,\zeta}&=\tau(c_0)+(\sqrt6\,\zeta-6B_0)u_0,\\
\sigma_{0,\zeta}&=\operatorname{Re}S(c_0)-|\zeta|^2
+2\sqrt6B_0\operatorname{Re}\zeta-6B_0^2.
\end{aligned}
\tag{7}
$$

These formulas include mode one. Since $(y_j)_1=0$, their quadratic values agree with the centered compression. Put

$$
h_\ell(w)=\sum_{k\ge1}\frac{\bar\ell_kw^k}{\sqrt{k}},\qquad
b(r)=\tanh(s(9/10)-s(r)),\qquad
M_b(w)=\frac{w+b}{1+bw}.
\tag{8}
$$

For any fixed complex slope $\gamma_j$, the actual fixed-auxiliary integral at vertex $\zeta_j$ is bounded by $C_jN^4$ times the exponential of $N^2$ times the full-circle maximum of

$$
\boxed{\begin{aligned}
\mathcal F_j(r,\theta)={}&\sigma_{0,\zeta_j}+y_j^*A_0y_j\\
&+2\operatorname{Re}\left\{
h_{b_{0,\zeta_j}-A_0y_j}(e^{i\theta})
-\bar\gamma_jM_{b(r)}(e^{i\theta})\right\}.
\end{aligned}}
\tag{9}
$$

The constant is uniform on every closed radial patch used here. All physical functions in (9) remain at $c_0$; only the rational centering function moves. This preserves the cancellation between the scalar, source, and quadratic terms under the real automorphism.

The first harmonic of the residual in (9) must be present. The implementation restores the arbitrary first-harmonic normalization used by batch 52. If $T,H_\ell,U$ are the fixed binary constants previously removed from the linear function, operator columns, and $h_{u_0}$, respectively, then

$$
\kappa_j=\sqrt6\bar\zeta_j-6B_0-6\overline{u_0^*y_j},\qquad
C_j^{(1)}=T+\sum_{\ell=2}^{24}\overline{(y_j)_\ell}H_\ell+\kappa_jU.
\tag{10}
$$

The normalized residual plus $C_j^{(1)}w$ is the full residual. At the base slope choice, $\gamma_j=\lambda_j+\overline{C_j^{(1)}}$. At the other slope-reference radii, the calculation uses separately selected complex $\gamma_j$. Every slope is merely a finite proposal; its validity is determined by the outward bound for (9).

## Complete circle data

The exact analytic generating functions and complete physical tail estimates are those established in [the batch-52 support certificate](one-nome-actual-outer-positive-moment-band-52.md). In particular, every physical factor column is evaluated through

$$
\sum_{k\ge1}\frac{(D_A)_{k\ell}w^k}{\sqrt{k}}
=\frac{T_A(w)^\ell-T_A(0)^\ell}{\sqrt\ell},\qquad
T_A(w)=-d_A+\frac{t_Aw}{1+d_Aw},
\tag{11}
$$

with $d_A=c_0(1-A)/(1-Ac_0^2)$ and $t_A=A(1-c_0^2)^2/(1-Ac_0^2)^2$. This formula retains all output moment modes. The nonvector source is evaluated by its complete convergent generating function, and $h_{u_0}$ is a rational composition of the fixed degree-15 polynomial $h_u$.

The new outward runs use 192-bit Arb arithmetic, retain 180 $p$ factors and 80 nonvector source orders, and add the complete physical tails. At the fixed base point their common bounds include

$$
\begin{aligned}
\varepsilon_H&<1.6405267450\times10^{-5},\\
\varepsilon_S&<1.0723682086\times10^{-5},\\
\varepsilon_L&<2.5200843965\times10^{-5}.
\end{aligned}
\tag{12}
$$

The omitted operator contributes $\varepsilon_H\|y_j\|^2$ to the finite quadratic. Every omitted analytic column is bounded on the whole circle and multiplied by $|(y_j)_\ell|$; the complete linear-function tail is added as well. The largest support-tail cost among the saved vectors is less than $0.000100928430$. These are uniform value bounds for the complete residual, so they remain valid when its centering function changes.

No bound on numerical feasibility or on the magnitude of a trial moment is used. The initial Toeplitz optimization supplied useful vectors, and the new [plateau discovery](one-nome-positive-moment-plateau-discovery-53.json) selected slopes at four radii. The final certificate uses the saved numbers as exact finite choices and verifies their inequalities directly.

## A whole-arc Taylor enclosure

For a radial patch $I=[r_-,r_+]$, monotonicity of (4) gives the exact interval enclosure

$$
b(r)\in
\left[\tanh(s_0-s(r_+)),\ \tanh(s_0-s(r_-))\right],
\qquad s_0=s(9/10).
\tag{13}
$$

Only this real interval enters the moving constraint. No interval expansion of the physical moment matrix is needed.

Let an angular arc have midpoint $\theta_0$ and half-width $h$. The retained analytic part of (9), denoted $f_j(\theta,b)$, obeys

$$
\boxed{
f_j(\theta,b)\le
f_j(\theta_0,b)
+h|\partial_\theta f_j(\theta_0,b)|
+\frac{h^2}{2}\sup_{\vartheta\in[\theta_0-h,\theta_0+h]}
|\partial_\theta^2f_j(\vartheta,b)|.
}
\tag{14}
$$

Arb encloses all three terms uniformly for the whole interval (13). The complete physical value tails in (12) are then added. Derivative bounds for omitted physical factors are unnecessary in this step: Taylor's theorem is applied to the retained analytic function, and the uniformly bounded omitted value is included separately.

The angular jets are obtained by exact differentiation of the rational maps, logarithms, and powers in the generating functions. For example, with $w'=iw$ and $w''=-w$, a map $R(w)=\alpha+\beta w/(1+dw)$ satisfies

$$
R'=\frac{\beta w'}{(1+dw)^2},\qquad
R''=\beta\left\{\frac{w''}{(1+dw)^2}
-\frac{2d(w')^2}{(1+dw)^3}\right\}.
\tag{15}
$$

Products use the ordinary second-derivative rule. The moving constraint admits the cancellation-preserving form

$$
M_b(w)-w=\frac{b(1-w^2)}{1+bw}.
\tag{16}
$$

This retains its exact zeros at $w=\pm1$ when $b$ is an interval. The final reproduction script evaluates the constraint correction in this form; the equivalent direct quotient is also a valid enclosure. Retaining (16) makes wider parameter boxes practical.

The script subdivides closed arcs until the full upper bound for every vertex is below $-1/4$. The accepted dyadic arcs cover $[0,\pi]$; an exact rational adjacency check verifies that no interval is missing. For each complex trial vector the code also checks the reflected arc, using conjugation of the real-coefficient analytic basis and the appropriate sign for the first angular derivative. Thus the whole shape circle is covered for every $r\in I$.

## The completed radial cover

The six successful outward patches are:

| Radial patch | Slope-reference radius | Largest vertex upper bound | Largest cell upper bound | Accepted half-circle arcs |
| --- | ---: | ---: | ---: | ---: |
| $[0.85,0.8625]$ | $0.85$ | $-0.2500270542501679$ | $-0.12502705425016788$ | 545 |
| $[0.8625,0.875]$ | $0.875$ | $-0.2542190452014301$ | $-0.1292190452014301$ | 455 |
| $[0.875,0.8875]$ | $0.875$ | $-0.2517075808669903$ | $-0.12670758086699027$ | 433 |
| $[0.8875,0.9125]$ | $0.9$ | $-0.25021040554550084$ | $-0.1252104055455008$ | 473 |
| $[0.9125,0.925]$ | $0.925$ | $-0.2520962112702279$ | $-0.12709621127022788$ | 407 |
| $[0.925,0.95]$ | $0.95$ | $-0.25203361943901065$ | $-0.12703361943901062$ | 399 |

The [summary checker](one-nome-positive-moment-cover-summary-53.py) reads the decimal endpoints as exact rational numbers and proves that their union is precisely $[17/20,19/20]$. It also checks the common 37-vertex, 25-cell auxiliary geometry, moment order, localization padding, and all rate inequalities. The six JSON certificate files are individually linked by name in [the saved summary](one-nome-positive-moment-cover-summary-53.json).

There are 2,712 accepted half-circle arcs and 5,232 interval evaluations in the successful runs. Their combined recorded time is about 349 seconds, with one computation thread. Two initially wider parameter boxes were split when their interval enclosures were too weak; no positive physical value was inferred from those failed enclosures. The final six patches cover both joining points exactly.

## Actual auxiliary and center integration

The same retained auxiliary domain works throughout the outer plateau:

$$
\Omega=\left\{\left|\zeta-\frac{121}{100}\right|\le\frac{167}{100}\right\}
\cap\{|\zeta|\le3\}.
\tag{17}
$$

The fixed-height transfer note proves the global conditional-mean clearance

$$
\frac{288}{100}-\sqrt6\sum_{k\ge1}\frac{|u_k|}{\sqrt{k}}
>0.2439750630790701>\frac6{25}.
\tag{18}
$$

The positive Hubbard–Stratonovich identity therefore loses at most the relative fraction

$$
e^{-36N^2/625}+e^{-N^2/8}
\tag{19}
$$

when restricted to (17). This is a bound for every empirical shape before integrating its positive physical weight. The denominator obtained from (19) is positive for $N\ge3$.

The 25 upper-half-plane auxiliary squares have side length $1/2$ and 37 vertices. Their selection is checked by exact rational disk distances. Shape reflection preserves the original centered coarea measure and conjugates the real physical coefficient data, so reflected vertices cover the lower half-plane. The [actual Hölder cell theorem](one-nome-auxiliary-convex-cover-52.md) adds at most $1/8$ to the largest vertex upper bound on each square. Consequently every retained auxiliary point, every radial point in the six patches, and every actual centered shape integral obey the common rate

$$
\mathcal R\le-0.12502705425016788<-\frac18.
\tag{20}
$$

The fixed-auxiliary comparison contributes $N^4$ and a uniform finite constant. Uniformity follows from the complete stable gap, the actual trace-class operator, and the analytic trial sources transported over a closed subinterval of $a<1$. The auxiliary integral contributes $N^2$ and bounded area. The localization denominator, physical normalization, center Jacobian, and radial interval length are all bounded independently of rank. This proves (1) for the actual absolute center contribution, and hence for its signed contribution as well.

## Remaining radial gap

Write $r_*=\sqrt{13}/12$ and $\varepsilon=10^{-6}$. The completed pieces on this admissible profile are the actual origin contribution through $r=0.05$, the shell $[r_*-\varepsilon,r_*+\varepsilon]$, the band $[0.6999,0.7001]$, the new connected interval $[0.85,0.95]$, and a sufficiently thin boundary annulus supplied by [the complete Haar center-tail estimate](one-nome-conformal-center-haar-tail-53.md).

The compact radial gaps still requiring control are

$$
\begin{gathered}
(0.05,r_*-\varepsilon),\qquad
(r_*+\varepsilon,0.6999),\\
(0.7001,0.85),\qquad
(0.95,1-\delta_\eta),
\end{gathered}
\tag{21}
$$

where $\delta_\eta>0$ is the rank-independent width chosen in the boundary estimate. The third gap includes the new smooth profile join. No joining region has been discarded from the physical integral.

To reproduce a radial patch, use the lower endpoint, upper endpoint, and slope-reference radius from its table row:

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-positive-moment-circle-taylor-53.py --rlo <lower> --rhi <upper> --reference <slope-reference>
uv run python research/n4-sym-index-dressed-entropy/work/one-nome-positive-moment-cover-summary-53.py
```

The summary command only aggregates existing successful certificates; it writes no completed-cover JSON when a radial gap remains. The new connected cover is complete. The global radial argument remains open precisely because intervals such as (21) are still retained without a full bound.
