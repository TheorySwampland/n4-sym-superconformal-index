# Complete height enclosure on the actual center join

Date: 2026-10-27. Batch 54. The exploration entry and the complete batch-53 connected-cover proof were reread. This note retains the actual smooth joining profile on $[3/4,4/5]$. It extends the full stable gap to that join and gives stable parameter enclosures for the complete physical support function. In particular, the finite quadratic is enclosed through the Dirichlet generator instead of an interval expansion of its moment matrix.

The [scalar certificate](one_nome_join_gap_certificate_54.py) and [its outward data](one_nome_join_gap_certificate_54.json) prove the complete operator bound

$$
\boxed{H(d)-6uu^*\le\frac{97}{100}I}
\tag{1}
$$

throughout the reference-height interval $[241/500,49/100]$, which includes the entire actual join. Every physical source and moment is retained. A negative joining-interval bound additionally requires the whole-circle certificate described below; sampled diagnostics alone do not provide it.

## Actual profile and stable gap

Use the [single admissible profile of batch 53](one-nome-fixed-height-positive-moment-transfer-53.md). On $r\in[3/4,4/5]$ it interpolates between the old phase $\psi_{45}(r)$ and the constant image-height phase

$$
\psi_{\rm flat}(r)=\arcsin\frac{Y_0(1-r^2)}{2r},
\qquad Y_0=0.48897846576946202870\ldots.
$$

The interpolation parameter is the fixed smooth step $\chi(r)=\mathfrak s(20(r-3/4))$. The old image height increases with $r$, the new height is $Y_0$, and both phases lie in $(0,\pi/2)$. Hence the actual joining height $Y(r)$ satisfies

$$
Y_{45}(3/4)\le Y(r)\le Y_0,
\qquad
Y_{45}(3/4)>0.48235862304690604>\frac{241}{500}.
\tag{2}
$$

Write $d=it$ with $t=Y/(\sqrt{1+Y^2}+1)$. The saved [batch-51 midpoint certificate](one-nome-chiral-rank-one-certificate-51.md) gives, at $t_*=3/13$,

$$
H_{\rm rem}(it_*)-6uu^*
\le\left(\frac8{25}+\varepsilon_*\right)I,
\qquad \varepsilon_*<0.000015697477.
\tag{3}
$$

Its complete derivative estimate was obtained by evaluating the numerator at the largest height $49/100$ and dividing by $1+t_-^2$, where $t_-$ corresponds to height $97/200$. Removing that denominator therefore gives a valid bound for every $0\le Y\le49/100$:

$$
\left\|\frac{dH_{\rm rem}(it)}{dt}\right\|
\le 58.16430144695724(1+t_-^2)
<61.233296411515<62.
\tag{4}
$$

On the enlarged interval in (1), $|t-t_*|<0.002344134679428$. The complete vector inequality remains $\operatorname{Re}V_p\le I/2$. Combining it with (3)–(4) yields

$$
H(it)-6uu^*
\le0.963554791130848\,I<\frac{97}{100}I.
\tag{5}
$$

The new certificate checks only these scalar deductions and the physical lower height in (2). It reuses the already certified midpoint matrix, positive pivots, and complete source/mode tails. No matrix or spectral calculation is rerun. Real Dirichlet transport takes this complete gap to every actual joining center.

## The same finite trial in a moving height

Let $a_0$ be the real automorphism parameter at the old base center $c_0=c_{47}(9/10)$, and retain the 37 saved finite centered vectors $y_j$, supported on modes $2,\ldots,24$. Define the fixed reference vectors

$$
w_j=\beta(a_0)+U_{a_0}^*y_j,\qquad
\beta_k(a_0)=\frac{a_0^k}{\sqrt{k}}.
\tag{6}
$$

For a joining center $c=M_a(it)$, set

$$
\widehat c(t)=M_{a_0}(it),\qquad
b=\tanh(\operatorname{arctanh}a_0-\operatorname{arctanh}a).
\tag{7}
$$

The [actual fixed-reference comparison](one-nome-fixed-height-positive-moment-transfer-53.md) applies separately at every height, now with the uniform gap (1). Taking the complete source $(I-H(it)+6uu^*)w_j$ and dropping the explicit nonpositive affine penalty bounds the fixed-auxiliary integral by $CN^4$ times the exponential of $N^2$ times the circle maximum of

$$
\begin{aligned}
\mathcal F_j(t,b,w)={}&\sigma_{\widehat c,\zeta_j}
+y_j^*A_{\widehat c}y_j\\
&+2\operatorname{Re}\left\{
h_{b_{\widehat c,\zeta_j}-A_{\widehat c}y_j}(w)
-\bar\gamma_jM_b(w)\right\},\qquad |w|=1.
\end{aligned}
\tag{8}
$$

Here

$$
\begin{gathered}
u_0=U_{a_0}u,\quad B_0=u^*\beta(a_0),\quad
A_{\widehat c}=I-H(\widehat c)+6u_0u_0^*,\\
b_{\widehat c,\zeta}=\tau(\widehat c)+(\sqrt6\zeta-6B_0)u_0,\\
\sigma_{\widehat c,\zeta}=\operatorname{Re}S(\widehat c)-|\zeta|^2
+2\sqrt6B_0\operatorname{Re}\zeta-6B_0^2.
\end{gathered}
\tag{9}
$$

The finite vectors, $u_0$, and $B_0$ remain fixed. The physical scalar, kernel, and source are evaluated on the short height curve $\widehat c(t)$, while the original centering constraint is exactly $M_b$. The complete source is present in (8). The prefactor is uniform on the compact join because the gap, actual trace-class operators, and analytic coefficient norms are uniform there.

## A coefficient enclosure without interval recurrence

For the nonvector source, define the complete Dirichlet vector

$$
v_m(c)_k=\sqrt{k}[w^k]M_c(w)^m.
$$

The composition law and real unitarity give

$$
v_m(\widehat c(t))=U_{a_0}v_m(it).
$$

Differentiating the analytic generating function proves the exact identity

$$
\boxed{
\frac{d}{dt}v_m(\widehat c(t))
=\frac{im}{1+t^2}
\left(v_{m-1}(\widehat c(t))-v_{m+1}(\widehat c(t))\right).
}
\tag{10}
$$

For a parameter interval $I=[t_-,t_+]$, let $Y_+=2t_+/(1-t_+^2)$, $A_+=\sqrt{1+Y_+^2}$, and $B_+=A_++Y_+$. The exact norm is

$$
\nu_m^2=m^2\sum_{j=0}^{m-1}\binom{m-1}{j}^{\!2}
\frac{Y_+^{2(m-1-j)}A_+^{2j+2}}{j+1},\qquad \nu_0=0.
\tag{11}
$$

Every term increases with $Y_+$. If $t_m$ is the midpoint and $\Delta=\sup_{t\in I}|t-t_m|$, (10) gives, for every output mode $k$,

$$
\boxed{
\left|v_m(\widehat c(t))_k-v_m(\widehat c(t_m))_k\right|
\le \Delta D_m,
\qquad
D_m=\frac{m(\nu_{m-1}+\nu_{m+1})}{1+t_-^2}.
}
\tag{12}
$$

There is no large factor from the real automorphism parameter $a_0$. The code extracts midpoint coefficients at high precision and adds the disk (12). The original recurrence is thus used only at a point, where its arithmetic error is enclosed, rather than on a height interval.

The physical nonvector source coefficients $g_m$ are those of batch 51. The complete operator derivative obeys

$$
\left\|\frac{dK_{\rm rem}}{dt}\right\|
\le\frac2{1+t_-^2}\sum_{m\ge1}|g_m|\nu_m(\nu_{m-1}+\nu_{m+1}).
\tag{13}
$$

The complete support-column derivative is bounded uniformly in its column index by

$$
\frac2{1+t_-^2}\sum_{m\ge1}|g_m|
\left[(B_+^{m-1}+B_+^{m+1})\nu_m
+B_+^m(\nu_{m-1}+\nu_{m+1})\right].
\tag{14}
$$

These sums and their tails are geometric because $|\xi|B_+^2$, $|\xi|^2B_+^2$, and $|q|B_+^2$ are below one. The implementation uses (12) for retained coefficients and the existing complete value tails for omitted physical source orders. It does not require a derivative bound for an omitted angular Taylor term.

## A finite quadratic from two extra modes

Let $K(c)$ denote the complete complex symmetric normalized physical kernel, so $H(c)=\operatorname{Re}K(c)$. Put $q=\operatorname{arctanh}c$. The real Dirichlet group has generator

$$
G_{k-1,k}=\sqrt{k(k-1)},\qquad
G_{k+1,k}=-\sqrt{k(k+1)}.
\tag{15}
$$

Its coefficient identity analytically continues to the complete nested kernel and gives

$$
\frac{dK}{dq}=[G,K],\qquad
\frac{dq(\widehat c(t))}{dt}=\frac{i}{1+t^2}.
\tag{16}
$$

One may verify (16) first for each convergent physical factor and then pass through the locally uniform factor sums. All uses below have finite vectors on both sides; no boundedness of $G$ on the entire Dirichlet space is assumed.

For a finite real vector $v$, let $q_v(t)=\operatorname{Re}(v^TK(\widehat c(t))v)$. At a point,

$$
q_v'(t)=\operatorname{Re}\left[-\frac{2i}{1+t^2}(Gv)^TK(\widehat c(t))v\right].
\tag{17}
$$

If $\|K(\widehat c(t))\|\le M_K$ on $I$, differentiating again gives

$$
\boxed{
|q_v''(t)|\le\frac{M_K}{(1+t_-^2)^2}
\left[2\bigl(\|G^2v\|\|v\|+\|Gv\|^2\bigr)
+4t_+\|Gv\|\|v\|\right].
}
\tag{18}
$$

This follows by expanding $[G,[G,K]]=G^2K-2GKG+KG^2$ and using $G^T=-G$. For the complex witness $y_j=x_j+iz_j$, the required real quadratic is $q_{x_j}+q_{z_j}$. Both $x_j,z_j$ are supported through mode 24. Their first derivatives require one additional mode; the second-derivative norm requires two. Consequently a midpoint kernel block through mode 26, together with its complete operator tail, suffices for the whole interval quadratic.

If the retained midpoint kernel has complete operator error $\varepsilon_K$, the error in (17) is at most $2\varepsilon_K\|Gv\|\|v\|/(1+t_-^2)$. Taylor's theorem therefore bounds the whole quadratic by its midpoint value, the absolute exact first derivative times $\Delta$, this first-derivative tail times $\Delta$, and half of (18) times $\Delta^2$. The midpoint quadratic tail $\varepsilon_K\|v\|^2$ is added separately. This retains the actual negative quadratic term rather than replacing the stable operator by a scalar majorant inside its resolvent.

## Complete complex kernel norm

The missing norm in (18) also has a simple complete bound. Let $T_p=M_{-it}\circ(p\,\cdot)\circ M_{it}$, and let $\kappa_p$ be its Dirichlet composition norm. A disk automorphism on each side takes its image disk to a concentric disk of radius $\kappa_p$. Composition by those automorphisms is unitary, and composition by the dilation has singular values $\kappa_p^k$. Thus the norm is exactly that radius.

The image-circle formula gives

$$
\boxed{
\kappa_p+\kappa_p^{-1}
=\frac{P+P^{-1}+2Y^2\cos(\arg p)}{1+Y^2},
\qquad P=|p|.
}
\tag{19}
$$

For example, represent the map by coefficients $p+t^2$, $it(p-1)$, $-it(p-1)$, and $1+pt^2$. The ratio of the difference of squared coefficient norms to its determinant modulus equals the left side of (19); substituting $Y=2t/(1-t^2)$ simplifies it to the displayed expression. The nested-circle inequality makes it strictly greater than two. It decreases with $Y$, so $\kappa_p$ increases with $Y$.

The complete vector operator is $V_p=-T_p(I-T_p)^{-1}$ in the Dirichlet representation. Hence

$$
\|V_p\|\le\frac{\kappa_p}{1-\kappa_p}.
\tag{20}
$$

At the height cap $Y=49/100$, the right side is less than 86. The nonvector part contributes the convergent bound $\sum_m|g_m|\nu_m^2/m$. Real unitary transport preserves these norms. The new circle script evaluates (19)–(20) at the upper height of each patch, adds the full nonvector source and its tail, and uses the resulting finite $M_K$ in (18).

## Physical difference before interval evaluation

Keeping the small physical factor explicit is essential when the height is an interval. For a retained vector factor $A=p^n$, write

$$
d_A=\frac{c(1-A)}{1-Ac^2},\qquad
T_A(w)=-d_A+\frac{A(1-c^2)^2w}{(1-Ac^2)^2(1+d_Aw)}.
$$

The coefficient-generating column contains $T_A(w)^k-(-d_A)^k$. It is evaluated as a factored power difference, recursively preserving $T_A(w)+d_A=O(A)$. Similarly,

$$
\log(1+d_Aw)-\log(1+cw)
=\log\left(1-\frac{Ac(M_c(w)-c)}{1-Ac^2}\right).
\tag{21}
$$

Every retained small-$A$ contribution therefore carries its actual factor $A$ before interval arithmetic. The Möbius map itself uses

$$
M_c(w)=w+\frac{c(1-w^2)}{1+cw},
\tag{22}
$$

which keeps its fixed values at $w=\pm1$ exact. The real and imaginary parts of $\widehat c(t)$ are enclosed from their monotone endpoint formulas

$$
\operatorname{Re}\widehat c(t)=\frac{a_0(1+t^2)}{1+a_0^2t^2},\qquad
\operatorname{Im}\widehat c(t)=\frac{t(1-a_0^2)}{1+a_0^2t^2}.
\tag{23}
$$

These identities preserve physical cancellations that a direct rectangular evaluation loses. Failed preliminary enclosures do not imply a positive physical support value.

## Whole-interval certificate

The [new circle script](one_nome_join_circle_certificate_54.py) combines (8), (12), and (17)–(23) with the complete batch-52 physical tails. It retains 180 vector factors and 80 nonvector source orders, each with a complete omitted tail. The angular Taylor enclosure and reflected-circle check are inherited from the successful batch-53 method. For the moving centering function, it uses the exact unit-circle phase arc between the two $b$ endpoints, as in [the batch-54 outer closure](one-nome-outer-closure-positive-moment-cover-54.md).

The radial height enclosure is explicit. On a patch $[r_-,r_+]$, monotonicity bounds the old heights and smooth-step values by their endpoints. Since sine is concave on the relevant phase interval,

$$
(1-\chi)Y_{45}+\chi Y_0\le Y(r)
\le(1-\chi)Y_{45}+\chi Y_0+\frac{Y_0}{8}(\Delta\psi)^2,
\tag{24}
$$

where a uniform phase difference is

$$
\Delta\psi\le
\frac{Y_0-Y_{45}(r_-)}{A(r_-)\sqrt{1-(Y_0/A(r_-))^2}},\qquad
A(r)=\frac{2r}{1-r^2}.
$$

Intersect the upper bound with $Y_0$. This encloses the actual smooth join, including both endpoints. The exact relation

$$
s(r,Y)=\frac12\operatorname{arcosh}
\frac{1+r^2}{(1-r^2)\sqrt{1+Y^2}}
$$

increases with $r$ and decreases with $Y$, so the same box encloses $b=\tanh(s_0-s(r,Y))$ without assuming that the shape or physical source is constant on the patch.

The auxiliary domain remains the fixed intersection of the disk centered at $121/100$ of radius $167/100$ with $|\zeta|\le3$. The uniform conditional-mean clearance exceeds $6/25$ for every real automorphism parameter, independently of the reference height. The localization loss is therefore still $e^{-36N^2/625}+e^{-N^2/8}$. Its 25 half-unit cells are evaluated using the sharp bilinear Hölder envelope, retaining the separate vertex upper bounds. Corners, edge stationary points, and any interior stationary point are evaluated with exact rational arithmetic. This loses less than the universal $1/8$ cell estimate when the vertex values differ.

The [small actual-join diagnostic](one_nome_join_height_diagnostic_54.py) and [its data](one_nome_join_height_diagnostic_54.json) only select finite slope proposals and target bounds. At $r=0.75,0.775,0.8$, their sampled sharp cell values are approximately $-0.06414,-0.09474,-0.13545$. These values are not upper certificates. The outward whole-circle run must verify every proposal over the complete radial patch before any negative total-variation claim follows.

## Completed scope and unresolved support enclosure

The whole-circle attempts in this batch did not complete a negative joining patch. The [attempt record](one_nome_join_height_attempt_54.json) preserves the final state. The narrowest attempted interval was $[0.75,0.7505]$. Its complete finite-kernel midpoint enclosure had entry radius below $1.8\times10^{-47}$, complete quadratic height error below $0.000036025$, and scalar-plus-quadratic interval radius below $0.000127967$. Thus the large interval-matrix instability was removed.

The remaining support function was still too wide at auxiliary vertex $\zeta=1/2+i$ near $\theta\approx0.962\pi$. The run accepted 63 half-circle arcs before exhausting its angular subdivision depth on that parameter box. Angular subdivision cannot eliminate variation already present in the height interval. Missing the proposed vertex target is not a positive physical value, a lower bound, or a proof that a negative joining interval does not exist.

The completed mathematical results are (1), (10)–(12), and (16)–(20), together with their actual coarea use through (8). They apply to the entire actual join and preserve all previously proved parts of the contour. The completed scalar certificate is reproducible by

```sh
uv run research/n4-sym-index-dressed-entropy/work/one_nome_join_gap_certificate_54.py
```

The new support initialization can be inspected without running its angular search:

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one_nome_join_circle_certificate_54.py --rlo 0.75 --rhi 0.7505 --inspect
```

The next useful improvement is a height Taylor enclosure of the complete scalar-plus-support expression before taking interval bounds, or a sharper finite positive-moment witness. Increasing angular depth does not address the underlying height enclosure loss. The actual joining contribution on the profile analyzed here remains unresolved, so this note does not extend that profile's completed outer interval $[0.8,1)$ inward.
