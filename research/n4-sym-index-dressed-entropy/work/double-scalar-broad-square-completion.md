# Broad square completion

Date: 2026-10-20. A closed completion of the maximal forward-capture square family has scalar-regulator-independent clearance in a fixed angular phase box. Its complete \(4k\)-slot exceptional kernel has norm at most \(\exp[O(k^2\log(1/\beta))+O(k)]\) on that cycle. The cycle groups the same-color composite, mixed composite, and outgoing wall locations, including collisions between different labeled squares. It retains the actual source and has an exact realization on the original real-core-trace manifold. When unmarked core slots remain, a common-translation chart leaves their integration variables on a real affine section and has coarea factor \(\sqrt{(n-2k)/n}\).

This is a bound for a specified completed maximal-capture cycle and an exact interface to the signed remaining core. It does not identify the full mean-residue current with that cycle, bound the signed core functional on its boundary, or discard the bulk and partial-capture currents. The deduction has not undergone a separate review.

The local square family is [growing square family](double-scalar-square-family.md), its complete inter-square interaction is [square center kernel](double-scalar-square-center-kernel.md), and the actual local capture signs are fixed in [closed square current](double-scalar-closed-square-current.md). The full one-core five-wall continuation in [closed five-wall scalar current](double-scalar-closed-five-wall.md) is a different current: unlike the maximal double-capture component below, it retains its bulk and single-capture terms.

## Contour domain

Write
\[
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},\qquad
d\mu(z)=\frac{dz}{2\pi iz},\qquad
\omega=e^{2\pi i/3}.
\tag{1}
\]
There are \(k\) anchor slots \(V=(v_1,\ldots,v_k)\), \(q=2k\) captured-core slots \(U=(x_1,\ldots,x_q)\), and \(k\) opposite external slots \(W=(w_1,\ldots,w_k)\). Thus the complete exceptional alphabet has \(4k\) physical slots. Let
\[
K_{4k}(V,U,W)=\prod_{\{e,f\}\subset V\sqcup U\sqcup W}Q(e/f).
\tag{2}
\]
Every pair factor in (2) is retained, with physical multiplicity.

Take \(0<\beta\le\beta_0\), exterior scalar radial shifts
\[
0<\log|t|,\log|u|\le\epsilon,\qquad \epsilon\le c_0\beta,
\tag{3}
\]
and scalar phases in a fixed small neighborhood of \(\omega\). Let the anchors lie on a fixed small unit-circle arc about \(1\). Their angular width and the scalar angular width may be independent of \(\beta\).

Choose simply connected annular-sector Jordan domains \(D_x,D_w\), respectively about phases \(\omega,\omega^2\), with
\[
tV\cup uV\Subset D_x,\qquad
t\overline{D_x}\cup u\overline{D_x}\cup V/t\cup V/u\Subset D_w.
\tag{4}
\]
Here \(tV=\{tv_\alpha\}\). All inclusions have distance at least \(c\beta\) in a fixed logarithmic chart. Their positive boundaries are
\[
\Gamma_x=\partial D_x,\qquad \Gamma_w=\partial D_w.
\tag{5}
\]
The three phase neighborhoods containing \(V,D_x,D_w\) are chosen sufficiently small and disjoint that same-phase ratios stay a fixed distance from \(t^{\pm1},u^{\pm1}\).

One explicit construction takes the logarithmic radial half-widths of \(D_x,D_w\) to be \(a\beta,b\beta\), with \(b>a+c_0+c\). If the anchor angular half-width is \(L\), the scalar angular half-width is \(L_s\), and \(0<\theta_1<\theta_2\) are fixed margins, take angular half-widths
\[
L+L_s+\theta_1,\qquad L+2L_s+\theta_2.
\tag{6}
\]
Choose \(\theta_2-\theta_1\) larger than the required angular clearance. All these fixed angular constants can be small enough to separate the three phases. Corners may be rounded within half the strict margins. The normalized logarithmic lengths of both boundaries are bounded by a constant independent of \(k,\epsilon,\beta\).

Unlike small Euclidean disks of radius \(O(\beta)\), these sectors cover a phase box of fixed angular width. Their radial widths, and hence the physical source-annulus budget, remain \(O(\beta)\). The constants \(a,b,c_0\) must fit inside the original source's available ratio-annulus width.

On \(\Gamma_x^q\times\Gamma_w^k\), every exceptional denominator has clearance at least \(c\beta\), independently of the distance between anchors and independently of \(t-u\). For example, (4) separates \(x\in\Gamma_x\) from \(tv_\alpha,uv_\alpha\), and separates \(w\in\Gamma_w\) from \(tx,ux\). Since \(tD_x,uD_x\) lie strictly inside \(D_w\), the opposing core nodes \(w/t,w/u\) lie outside \(\overline{D_x}\). Same-phase interactions have fixed clearance.

## Closed maximal-capture current

For a source \(G(V,U,W)\) holomorphic on a neighborhood of the indicated product of closed domains and symmetric in the \(q\) captured-core slots, define the actual closed period
\[
\boxed{
\mathfrak C_k[G](V)
=\frac1{q!}
\oint_{\Gamma_w^k}\oint_{\Gamma_x^q}
K_{4k}(V,U,W)G(V,U,W)\,d\mu^q(U)d\mu^k(W).
}
\tag{7}
\]
The source can be the original \(F=e^{R_N}B_N\), with its actual rank, balancing parameters, and filter. No rank-reduced source is used.

For fixed \(W\in\Gamma_w^k\), the only poles of a captured-core variable inside \(D_x\) are
\[
x=tv_\alpha,\quad x=uv_\alpha,\qquad 1\le\alpha\le k.
\tag{8}
\]
Core-core divisors are absent in this same-phase domain. At generic parameters the \(q\) sites in (8) are distinct. Repeated occupation of one site gives zero because of the double diagonal zero of \(Q\). Hence all \(q\) sites must be occupied. The \(q!\) assignments of captured-core labels cancel (7)'s \(q!\).

Put
\[
R_s=\operatorname*{Res}_{z=s}Q(z)\frac{dz}{z},\qquad
\mathcal A_3=\{1,t,u\}.
\]
The resulting exact identity is
\[
\begin{aligned}
\mathfrak C_k[G](V)
={}&[R_tR_uQ(t/u)]^k
\prod_{\alpha<\beta}\prod_{a,b\in\mathcal A_3}
Q(v_\alpha a/(v_\beta b))\\
&\times\oint_{\Gamma_w^k}
\prod_{\alpha<\beta}Q(w_\alpha/w_\beta)
\prod_{\alpha,\beta}\prod_{a\in\mathcal A_3}
Q(w_\alpha/(v_\beta a))\\
&\hspace{15mm}\times
G(V,tV,uV,W)\,d\mu^k(W).
\end{aligned}
\tag{9}
\]
Equation (7), rather than separated factors in (9), defines the grouped continuation through colliding colors or anchors. Its boundary remains clear at such collisions.

For each anchor, \(\Gamma_w\) encloses all five candidate sites
\[
v_\alpha/t,\quad v_\alpha/u,\quad
t^2v_\alpha,\quad tuv_\alpha,\quad u^2v_\alpha.
\tag{10}
\]
It also groups the alternative assignments of labeled opposite corners to different anchors. No small disjoint-circle choice is made for each square separately. At a separated configuration, the joint local residue assigning \(w_\alpha=tuv_\alpha\) is precisely the full \(k\)-square period with the inter-square kernel of the square-family note. Thus (7) contains that local square class as one of its enclosed components.

The two outgoing sites in (10) are removable in the maximally captured expression (9): for each fork the exact factor
\[
Q(z)Q(z/t)Q(z/u)
\tag{11}
\]
has no pole at \(z=t^{-1},u^{-1}\). The zero in one child factor cancels the outgoing pole of \(Q(z)\). This remains true with an arbitrary permitted holomorphic source. It does **not** say that the outgoing currents of the full core functional vanish. Bulk and partial-capture pieces have different fused kernels and retain their outgoing periods.

## Exceptional bound

For pairs in different phase groups, at most two denominator factors of \(Q\) can be small, and each has modulus at least \(c\beta\). Consequently
\[
|Q(e/f)|\le C\beta^{-2}
\tag{12}
\]
for such a pair, while same-phase pairs obey \(|Q(e/f)|\le C\). There are
\[
k(2k)+k^2+(2k)k=5k^2
\]
cross-phase pairs. Therefore
\[
\sup_{\Gamma_x^q\times\Gamma_w^k}
|K_{4k}|
\le C^{k^2}\beta^{-10k^2}.
\tag{13}
\]
The exponent \(10\) is a convenient conservative value, not an optimized one. The bounded logarithmic lengths of the \(3k\) circles now give
\[
\boxed{
|\mathfrak C_k[G](V)|
\le\frac{C^{k^2+k}}{(2k)!}\,
\beta^{-10k^2}\,\|G\|_{\mathcal A}.
}
\tag{14}
\]
Here \(\mathcal A\) is the actual product neighborhood inside the source ratio annulus. In particular the exceptional cost is
\[
\exp\!\left[O(k^2\log(1/\beta))+O(k)\right],
\tag{15}
\]
uniformly as \(\epsilon\to0\) and \(t-u\to0\) within the phase box. If \(\epsilon=N^{-2}\), no \(k^2\log N\) is introduced by this estimate. One may weaken (15) to \(\exp[O(k^2/\beta^2)+O(k)]\) for small \(\beta\).

The estimate pairs the complete source with the complete signed closed period before resolving residues. It does not bound the total variation of the separate terms obtained from (9).

## Original trace and real spectator

Use additive logarithmic coordinates on the three phase sectors, and let the original core have \(n=q+m\) slots. For \(m>0\), choose preprojection spectator coordinates
\[
Y=(y_1,\ldots,y_m),\qquad \sum_{j=1}^m y_j=S,
\tag{16}
\]
on the original real affine section, with \(S\) fixed and real. Let \(U\) denote the \(q\) additive captured-core coordinates, and retain all \(2k\) additive external coordinates \(V,W\), including the common external mean.

Define
\[
a=\frac{T-S-\sum_{i=1}^q U_i}{n}
\tag{17}
\]
and translate **every physical slot** by \(a\):
\[
U_i'=U_i+a,\qquad Y_j'=Y_j+a,\qquad
V_\alpha'=V_\alpha+a,\qquad W_\alpha'=W_\alpha+a.
\tag{18}
\]
Then
\[
\sum_iU_i'+\sum_jY_j'=T
\tag{19}
\]
exactly, including at nonzero scalar regulator. The image of the product normal cycle is an actual closed cycle in the complexification of the original core-trace manifold. No complex value replaces the prescribed real trace \(T\).

The parametrization is injective when \(m>0\): the projected spectator sum recovers
\[
a=\frac{\sum_jY_j'-S}{m},
\]
after which subtracting \(a\) recovers every preprojection slot. In particular the spectator integration variables \(Y\) in (16) remain real. Equations (17)–(18) define the contour itself; they are not a proposed deformation of \(Y'+a\) back to a different real contour.

All pair ratios are unchanged. For the actual gauge-invariant source and central filter,
\[
F(Z+a)=F(Z),
\tag{20}
\]
so the **complete** kernel, source, and filter pull back exactly to their unprojected values. The source ratio-annulus width is therefore unchanged, with no accumulation proportional to \(k\).

The measure also has an exact pullback. Let \(\Omega\) be the full holomorphic coordinate-volume form and \(E\) the common-translation vector field of all physical slots. On a hyperplane fixing the sum of \(r\) designated core coordinates, the restriction of \(\iota_E\Omega\) is \(\sqrt r\) times its induced Hausdorff form times the remaining coordinate forms, up to the fixed common orientation. Applying this first to the \(m\)-spectator section and then to the original \(n\)-core section gives
\[
\boxed{
P^*\!\left[
dH_{n-1}(U',Y')\,d^{2k}(V',W')
\right]
=\sqrt{\frac mn}\,
dH_{m-1}(Y)\,d^qU\,d^{2k}(V,W).
}
\tag{21}
\]
This proves the coarea factor independently of gauge invariance. Normalized logarithmic measures insert the same fixed powers of \(2\pi i\) on both sides.

For comparison, when one fixes one external anchor instead of the real spectator sum, the same projection has coarea \(1/\sqrt n\); it is useful also when \(m=0\). If only the \(q\) captured-core slots and the external slots are translated, leaving spectators fixed pointwise, the factor becomes \(\sqrt n/q\). That partial translation preserves the full exceptional kernel but generally changes spectator-exceptional ratios and can meet additional spectator poles. The globally translated chart (16)–(21) avoids that issue while keeping the preprojection spectator section real.

The transverse displacement obeys
\[
|\operatorname{Im}a|
\le C(q/n)\beta
\tag{22}
\]
after the fixed reference core phase is removed. In a fixed angular sector the real part can instead be \(O((q/n)L)\). A claim about the full complex modulus \(O((q/n)\beta)\) requires an additional angular localization or a common real recentering; it does not follow from radial width alone. No such stronger claim is needed for the exact ratio-invariant pullback.

## Signed core interface

The real-spectator chart allows the remaining signed core to be kept explicitly. Define, with every original physical slot retained,
\[
\begin{aligned}
\mathcal B_m(V,U,W)
={}&\frac1{m!}
\int_{\sum Y_j=S}
\prod_{i<j}Q(Y_i/Y_j)
\prod_{j,e\in V\sqcup U\sqcup W}Q(Y_j/e)\\
&\hspace{20mm}\times
F(Y,V,U,W)\,dH_{m-1}(Y).
\end{aligned}
\tag{23}
\]
Multiplicative notation is used in the factors \(Q\), while the affine section in (23) uses the additive coordinates of (16). All original chart restrictions are retained on their real base, and the integral is signed.

For a choice of \(q\) captured labels among the original \(n\) core labels, summing those choices against the original \(1/n!\) normalization gives \(1/(q!m!)\). Thus the corresponding completed normal current, with the external anchor base still to be integrated, is exactly
\[
\boxed{
\sqrt{\frac mn}\,\frac1{q!}
\oint_{\Gamma_w^k}\oint_{\Gamma_x^q}
K_{4k}(V,U,W)\,
\mathcal B_m(V,U,W)\,d\mu^q(U)d\mu^k(W).
}
\tag{24}
\]
There is no external \(k!\) because the original external pairs are labeled. Any external symmetrization retains its original normalization.

Equation (24) is the useful interface. If the actual signed core functional obeys
\[
\sup_{\Gamma_x^q\times\Gamma_w^k}
|\mathcal B_m(V,U,W)|\le M_m
\tag{25}
\]
on this specific contour, then (13) and contour length give
\[
|\text{(24)}|
\le
\sqrt{\frac mn}\,
\frac{C^{k^2+k}\beta^{-10k^2}}{(2k)!}\,M_m.
\tag{26}
\]
No separate holomorphy assumption for \(\mathcal B_m\) throughout the interiors is needed for this boundary estimate. Its own polar strata inside those domains must not be discarded when interpreting the completed current. In particular, one cannot replace (25) by the norm of the original regular source \(F\): the spectator-exceptional pair factors remain part of the signed core functional.

When the source-annulus and fixed angular margins allow it, choose \(D_x\) to contain the entire remaining-core compact chart and the \(c\beta\) neighborhood required by its signed-core theorem. Then (4) automatically places \(tY,uY\) strictly inside \(D_w\). Equivalently,
\[
w/t,\ w/u\notin\overline{D_x},\qquad w\in\Gamma_w,
\tag{27}
\]
with \(c\beta\) clearance. The opposite external family therefore has no light pole in the remaining-core domain. The captured-core variables \(U\in\Gamma_x^q\) are in the same phase as \(Y\), so their pair factors also have no scalar pole there.

After retaining the original anchor factors \(\prod_{j,\alpha}Q(Y_j/v_\alpha)\), the remaining multiplier
\[
\prod_{j,i}Q(Y_j/x_i)\prod_{j,\alpha}Q(Y_j/w_\alpha)
F(Y,V,U,W)
\tag{28}
\]
is holomorphic in the spectator variables on that fixed-width domain. Its explicit pair-factor part has the conservative bound
\[
\sup\left|\prod_{j,i}Q(Y_j/x_i)
\prod_{j,\alpha}Q(Y_j/w_\alpha)\right|
\le C^{3km}\beta^{-2km},
\tag{29}
\]
independent of the scalar regulator. Thus the boundary geometry reduces the remaining light poles to the single anchor orientation; the opposing family has become an analytic weight. Whether the available signed-core theorem permits the multiplier (28), its actual physical source norm, and the selected phase-box margins remains a separate check. Equation (29) is not substituted for the signed estimate (25).

At this full-ratio level no continued FI integral, complex FI parameter substitution, or endpoint removal is required. If one later splits the full source into non-invariant Gaussian and light factors, their individual translation formulas must still be retained; equation (20) applies to the complete physical source.

## One-square check

For \(k=1\), \(v_1=1\), and \(G=1\), the captured external function is
\[
D(w)=R_tR_uQ(t/u)\,Q(w)Q(t/w)Q(u/w).
\tag{30}
\]
Its outgoing residues at \(w=t^{-1},u^{-1}\) are zero. The \(\Gamma_w\) period is therefore the sum of its three composite residues. Their grouped color-confluent limit is
\[
\boxed{
\lim_{u\to t=q}
\oint_{\Gamma_w}D(w)\,d\mu(w)
 =
-\frac{2(q-1)^3(q^2+1)(q^2+q+1)^3}
{q^3(q+1)^5}.
}
\tag{31}
\]
This follows by summing the residues at \(t^2,tu,u^2\) before taking the color limit. As a direct algebra check, the generic sum equals \(-414766/46875\) at \(t=2,u=3\), and (31) vanishes cubically as \(q\to\omega\). The numeric substitution checks the rational identity, not the phase-domain hypothesis.

The calculation used exact rational simplification with SymPy through `uv run --with sympy python`. It is consistent with (14): separate color-pole coefficients can be singular while their completed pairing is uniformly bounded. It also shows why the isolated square activity cannot be used as a lower bound for the completed-current norm.

## Remaining identification

The contour in (7) is a concrete completion of the **maximal forward-capture component**. It includes all \(4k\) physical exceptional slots, all mutual pair factors, and all wall positions relevant to its opposite external corners. Its normal radius budget and its bound are independent of \(k\) and the scalar regulator, apart from the explicitly displayed exceptional cost.

The complete continued core functional also contains bulk and partial-capture components. Their outgoing currents need not vanish, and the global closed-mean restoration may assign additional intersection numbers or orientations to this completed class. Equations (7) and (24) do not determine those coefficients. The two remaining tasks are therefore an actual decomposition of the completed mean current into controlled classes, and the signed-core estimate (25) on the corresponding broad normal contour. A bound for the exceptional completed cycle alone does not prove the proposed entropy estimate.

## Conditional physical allowance

The following supplies one concrete conditional version of (25), using the physical input of [one-direction core](double-scalar-one-direction.md), [mixed core source](double-scalar-mixed-core-source.md), and [collective core filter](double-scalar-collective-core-filter.md). It is confined to the actual physical source and the closed block just constructed.

Set
\[
N=n+2k,\qquad m=n-2k=N-4k,\qquad
\delta_N=N^{-2},
\tag{32}
\]
and take \(k\le\kappa N\), with \(\kappa\) small enough for the retained-rank hypotheses below. Assume that the physical mass and period guards, endpoint rectangles, and saddle box of the quoted signed-core inputs hold throughout the broad normal boundary. In particular:

* The \(k\) anchors \(V\) give the negative light orientation, with the required denominator guards at least \(c\delta_N\).
* The \(k\) opposite external slots \(W\) have the positive orientation and the \(c\beta\) gap of (27), on the entire signed-core domain.
* The \(2k\) captured-core slots \(U\) enter the remaining core through an analytic numerator on that domain.
* The original physical source is treated by its Hubbard–Stratonovich representation before captures or determinant exposures. The resulting mixed-core-source estimates apply to the original \(N\)-dependent source and filter, uniformly in the filter cutoff \(K\).
* The phase-box width \(L\), mass margins, and branch choices give the heavy-slot suppression and the boundary perturbation estimates used by those physical inputs. The normal period is exactly (24), with its stated orientation and inherited coefficient.

Under these assumptions, extract only the \(k\) \(V\)-columns from each determinant. This exposes at most \(2k\) raw spectator coordinates, so the signed retained core has rank at least
\[
m-2k\ge N-6k.
\tag{33}
\]
The two exposed column families contribute at most \(\delta_N^{-2k}\). The modular \(VV\) vector cancels the corresponding node-vector denominators, leaving their analytic quotient; that vector factor must not be used again as an independent gain from \(K_{4k}\). The other external physical pair factors contribute at most \(\exp[Ck^2/\beta^2]\). The \(W\) light factors are analytic fixed-gap weights on the core domain, so the fixed-gap input applies to either orientation without extracting additional \(W\)-columns.

The source exposure contains at most \(6k\) exceptional field values: the \(4k\) original exceptional slots and the at most \(2k\) exposed spectators. The original-rank Hubbard–Stratonovich and mixed-source estimates therefore have an \(O(k)\) source cost in their stated field-count sense. Their physical exponential allowance is included below; no source at rank \(N-6k\) is substituted for the original source.

Let \(a_{\mathcal C}\) be the inherited coefficient of this completed class, and let \(\mathcal E_{\mathrm{ref}}>0\) denote the reference envelope in the quoted coherent signed-core estimate. Then the resulting conditional physical bound is
\[
\boxed{
\begin{aligned}
|\mathfrak B_k|
\le |a_{\mathcal C}|\,\mathcal E_{\mathrm{ref}}
\exp\Bigg[
&-\frac{cNk}{\beta^2}
+\frac{CNkL^2}{\beta^2}
+\frac{CNk}{\beta}
+CNk\\
&+\frac{Ck^2}{\beta^2}
+Ck\log(N/\beta)
\Bigg].
\end{aligned}}
\tag{34}
\]
The \(2k\) heavy far slots \(V,W\) supply the first term; the finite phase box supplies the \(L^2\) correction. The \(O(\beta)\) radial displacement of the normal boundary gives the \(CNk/\beta\) allowance. The physical source and remaining bounded per-slot factors are included in \(CNk\). The external pair cost gives \(Ck^2/\beta^2\), while the two column families, label choices, and normal-measure factors are absorbed by \(Ck\log(N/\beta)\). In particular \(\delta_N^{-2k}\) contributes only \(O(k\log N)\), rather than \(O(k^2\log N)\).

For the original-\(N\) filter difference controlled by the collective-core-filter input, the same bound holds with the additional factor
\[
144e^{-c_0K/2}.
\tag{35}
\]
The uniformity in \(K\) is the physical mixed-source statement assumed above; it is not inferred from a generic holomorphic norm.

Equation (34) is consequently a conditional allowance for one specified physical completed block. It is not a bound for arbitrary \(G\) in (7), and it does not establish that the global mean current is homologous to a sum of these blocks with controlled coefficients. The full-current decomposition and the verification of the listed physical guards for its actual saddle box remain separate requirements. This note is frozen after this append, with no further review performed.
