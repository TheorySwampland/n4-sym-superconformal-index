# Double scalar sparse block in one direction

Date: 2026-10-18. At the double scalar onset, a physical sparse block whose external roots all have the same orientation admits an exact double Cauchy–Vandermonde expansion. It exposes at most twice the external count in core variables and leaves a signed compact core on its original affine trace section. For scalar exterior regulators of order $N^{-2}$, this gives exponential suppression of that block. The argument below does not estimate a block with mixed external orientations or the complete sparse complement.

The compact finite-matrix input is [squashed-geronimus.md](squashed-geronimus.md), including its affine-trace estimate (8), additional analytic numerator, and quadratic-source estimate (27). The physical modular normalization is [squashed-light-interface.md](squashed-light-interface.md), with the changes to its mass and external-pair arguments made explicitly below. This note uses $B_N=1$.

## Physical domain

Write

$$
s=\sqrt{\sigma\tau}=i|s|e^{i\theta},\qquad
b=\sqrt{\sigma/\tau},\qquad
\zeta=e^{-i\theta},\qquad |s|\asymp\beta,
\tag{1}
$$

where $\theta$ belongs to a fixed compact subset of $(0,\pi/2)$. Fix the small period disk and its source circle as in squashed-light-interface (1), before choosing the geometric widths. The period normals satisfy

$$
\ell_\theta(ib),\ \ell_\theta(i/b)\ge c_0>0,
\qquad \ell_\theta(y)=\operatorname{Im}(e^{i\theta}y),
\tag{2}
$$

throughout that disk. The analytic source width has the spare margin required in Geronimus (6). As in the physical interface, a fixed ratio between the light-selection width and the core width is chosen first.

On this period circle and its disk, hold $s$, $\Delta_t$, and $\Delta_u$ fixed while $b$ varies, and determine $\Delta_3$ by balance; in particular the exterior scalar radial logs in (4) stay fixed.

There are $h$ physical external roots and $n=N-h$ core roots, with $1\le h\le\kappa N$. Condition on the actual core mean $c$, set $u_i=c+\xi_i$, and retain precisely the product interval and trace section supplied by the physical cell:

$$
\sum_{i=1}^{n}\xi_i=0,\qquad
x_i=\frac{i\xi_i}{s}\in\mathcal S
=\zeta[-R_-,R_+],\qquad R_\pm\asymp D/\beta.
\tag{3}
$$

The endpoint ratio is bounded, $D$ is a fixed small fraction of $L$, and $R_{\min}$ exceeds the fixed saddle and FI radii. Occupancy and mean predicates may depend on the external variables and the conditioned mean, but impose no extra condition on the interior of the core cube section. Thus (3), rather than an unspecified recentered domain, is the domain to which the compact theorem is applied.

For the positive orientation, every external displacement $r_j=t_j-c$ is near $+1/3$, and its deviation from a common real reference $d_*$ is at most $L$. The electric phases are near $1/3$ and the two scalar flavors $t,u$ have identical light membership: every one of these $h$ external roots carries both outgoing light factors. All other light walls that can meet the enlarged core box are retained by the fixed physical flavor rule. In particular, a third-flavor transition is retained when necessary. There are at most $f=3h$ retained flavors. The common negative orientation is obtained by reflecting all real coordinates and using inverse alphabets; orientations are not mixed in this statement.

Let the multiplicative scalar fugacities have exterior radial logs

$$
\delta_t=\log|t|,\qquad \delta_u=\log|u|,\qquad
c_1N^{-2}\le\delta_t,\delta_u\le C_1N^{-2}.
\tag{4}
$$

The temperature is fixed before $N$ tends to infinity. With $t=e^{2\pi i\Delta_t}$ and $u=e^{2\pi i\Delta_u}$, the corresponding additive imaginary parts are $-\delta_t/(2\pi)$ and $-\delta_u/(2\pi)$. The balancing relation determines the third flavor. All nonzero nome layers have a fixed positive scaled normal margin. These requirements hold on the full fixed period disk for $N$ sufficiently large.

Put

$$
a_j=\frac{i(r_j-d_*)}{s}\in\zeta\mathbb R,
\qquad \mu_v=\frac{i(\Delta_v-d_*)}{s},
\qquad y_{v,j}(x)=\mu_v+x-a_j.
\tag{5}
$$

The common light-membership condition gives $|\operatorname{Re}\Delta_t-d_*|+|\operatorname{Re}\Delta_u-d_*|\le CL$, with the fixed light-selection ratios absorbed in $C$. The physical mass decomposition of squashed-light-interface (9) therefore gives real tangential displacements of size at most $C(1+L/\beta)$ and bounded normal centers. In particular, $|a_j|+|\mu_t|+|\mu_u|\le C(1+L/\beta)$, which also bounds the logarithmic sizes of the marks in (10). More particularly,

$$
\ell_\theta(y_{t,j}(x))=-\frac{\delta_t}{2\pi|s|},\qquad
\ell_\theta(y_{u,j}(x))=-\frac{\delta_u}{2\pi|s|}
\quad (x\in\mathcal S).
\tag{6}
$$

After shifting the first family by $ib$ and the second by $i/b$, both have a fixed positive pole margin and the strict upper margin in Geronimus (3). The third family has a fixed positive pole margin but may lie above its first zero line: balance gives

$$
\ell_\theta(y_{3,j}(x))
=2\ell_\theta(\omega)
+\frac{\delta_t+\delta_u}{2\pi|s|},\qquad
\omega=\frac i2(b+b^{-1}).
\tag{7}
$$

Zeros are allowed. The extension of the compact input needed for (7) is justified below; the strict two-sided strip in the original statement is not asserted for this flavor.

## Exact determinant identity

Use the modular light factor

$$
\Psi_b(y)=e^{\pi i(b^2+b^{-2})/24}
e^{\pi i(y-\omega)^2/2}\Gamma_h(y;ib,i/b).
\tag{8}
$$

The difference equation in squashed-boundary-light (12) is

$$
(1-e^{2\pi by})\Psi_b(y)
=-e^{2\pi by}\Psi_b(y+ib).
\tag{9}
$$

Define the two alphabets and their marks by

$$
z_i=e^{2\pi bx_i},\quad w_i=e^{2\pi x_i/b},\qquad
B_j=e^{2\pi b(a_j-\mu_t)},\quad
C_j=e^{2\pi(a_j-\mu_u)/b}.
\tag{10}
$$

Within each family the marks have a single common multiplier:
$B_j=\lambda e^{2\pi ba_j}$ and $C_j=\eta e^{2\pi a_j/b}$, with $\lambda=e^{-2\pi b\mu_t}$ and $\eta=e^{-2\pi\mu_u/b}$. Consequently,

$$
\Psi_b(y_{t,j}(x_i))
=\frac{z_i}{z_i-B_j}\Psi_b(y_{t,j}(x_i)+ib),\qquad
\Psi_b(y_{u,j}(x_i))
=\frac{w_i}{w_i-C_j}\Psi_b(y_{u,j}(x_i)+i/b).
\tag{11}
$$

No bare-gamma contact or additional phase is appended to (11).

Let $\Delta_n(z)=\prod_{i<i'}(z_{i'}-z_i)$ and $H=h(h-1)/2$. Form the $n\times n$ matrix

$$
\mathsf M_z=
\left[\frac1{z_i-B_j}\ \middle|\ 1,z_i,\ldots,z_i^{n-h-1}\right]_{i=1}^{n},
\tag{12}
$$

with $h$ Cauchy columns and $n-h$ polynomial columns. Then

$$
\det\mathsf M_z
=(-1)^H\frac{\Delta_n(z)\Delta_h(B)}
{\prod_{i,j}(z_i-B_j)}.
\tag{13}
$$

To prove (13), multiply row $i$ by $P(z_i)=\prod_j(z_i-B_j)$. The first $h$ resulting column polynomials are $P(z)/(z-B_j)$, whose coefficient determinant is $(-1)^H\Delta_h(B)$. The remaining columns are $P(z)z^q$, with successive monic degrees $h,\ldots,n-1$. Their triangular leading coefficient block has determinant one. This proves the identity without dividing by an external Vandermonde. The same formula holds in the $w,C$ alphabet and extends through coincident marks.

Fix the physical vector convention

$$
V_b(x)=\prod_{i<i'}2\sinh\!\bigl(\pi b(x_{i'}-x_i)\bigr)
=\Delta_n(z)\prod_i z_i^{-(n-1)/2}.
\tag{14}
$$

Because each mark family has a common multiplier,
$V_b(a)=\Delta_h(B)\prod_jB_j^{-(h-1)/2}$ exactly, and similarly for $1/b,C$. All half-powers here mean the displayed exponentials in (10), with no independent logarithm branches. Combining (11)–(14), the product of the core and external vectors and both outgoing light families equals

$$
\begin{aligned}
&V_b(x)V_{1/b}(x)V_b(a)V_{1/b}(a)
\prod_{i,j}\Psi_b(y_{t,j}(x_i))\Psi_b(y_{u,j}(x_i))\\
&\quad=\det\mathsf M_z\det\mathsf M_w\,
\prod_i(z_iw_i)^{h-(n-1)/2}
\prod_j(B_jC_j)^{-(h-1)/2}\\
&\qquad\quad\times
\prod_{i,j}\Psi_b(y_{t,j}(x_i)+ib)
\Psi_b(y_{u,j}(x_i)+i/b).
\end{aligned}
\tag{15}
$$

The two signs in (13) cancel. Reversing the pair convention in both physical vector factors also leaves their product unchanged.

## Overlap expansion and affine measure

Expand both determinants in (15) along their first $h$ columns. Let $I,J\subset\{1,\ldots,n\}$ be the chosen row sets and write

$$
\ell=|I\cap J|,\qquad d=h-\ell,\qquad
k=2h-\ell,\qquad m=n-k=n-2h+\ell.
\tag{16}
$$

Order the rows canonically as $C=I\cap J$, $A=I\setminus J$, $B=J\setminus I$, $K=(I\cup J)^c$, with respective sizes $\ell,d,d,m$. In this paragraph $B$ denotes a row set; $B_j$ remains a mark. Keep the raw $h\times h$ Cauchy determinants intact:

$$
\mathsf C_z(C\cup A)=\left[(z_i-B_j)^{-1}\right]_{i\in C\cup A,\ 1\le j\le h},\qquad
\mathsf C_w(C\cup B)=\left[(w_i-C_j)^{-1}\right]_{i\in C\cup B,\ 1\le j\le h}.
\tag{17}
$$

The canonical term of the double Laplace expansion is exactly

$$
\begin{aligned}
(-1)^d\,&\det\mathsf C_z(C\cup A)\det\mathsf C_w(C\cup B)
\Delta_z(B)\Delta_w(A)\Delta_z(K)\Delta_w(K)\\
&\times\prod_{i\in K}
\left[\prod_{j\in B}(z_i-z_j)\prod_{j\in A}(w_i-w_j)\right].
\end{aligned}
\tag{18}
$$

Indeed the first Laplace sign is positive in this ordering and the second is $(-1)^{d^2}=(-1)^d$. The complement Vandermondes split by multiplying their within-set Vandermondes and cross differences, producing (18).

For a symmetric core integrand on its symmetric trace section, simultaneous row relabeling makes every term with a fixed $\ell$ identical after canonical ordering. The number of ordered pairs $(I,J)$ is $n!/[\ell!d!^2m!]$. Including the original core Weyl factor and the external label factor gives the exact coefficient

$$
\frac{(-1)^d}{h!\,\ell!\,d!^2\,m!},
\qquad \max(0,2h-n)\le\ell\le h.
\tag{19}
$$

Relative to the natural remaining $1/m!$, the absolute coefficient is at most $3^k/(h!k!)$. In particular, the overlap expansion introduces no factor $n^{2h}$. Estimating the raw determinants later by their Leibniz sums costs at most $(h!)^2$, whose logarithm is $O(h\log N)$.

For clarity, state the measure conversion before estimating. Let $dH_{n-1}$ be induced Euclidean Hausdorff measure in real parameters on the physical affine trace $\sum_i x_i=T\in\zeta\mathbb R$, transported along $\zeta$. Fix the $k$ raw coordinates $x_C,x_A,x_B$ in their original interval. With

$$
T'=T-\sum_{i\in C\cup A\cup B}x_i,
\tag{20}
$$

the exact coarea identity is

$$
dH_{n-1}=\sqrt{\frac nm}\,d^kx_{\rm raw}\,dH_{m-1}
\quad\text{on}\quad
\mathcal S^m\cap\left\{\sum_{i\in K}x_i=T'\right\}.
\tag{21}
$$

Here the one-dimensional raw measures use the same transported convention. One proof writes the initial measure as $\sqrt n\,\delta(\sum_i u_i-t)\prod_i du_i$ and the remaining measure as $\sqrt m\,\delta(\sum_Ku_i-t')\prod_Kdu_i$. If the section is empty its integral is zero. The interval $\mathcal S$ does not change, and every $T'$ in (20) stays on the physical line. No recentering, endpoint translation, or conditional domain lemma is needed.

After extracting the rank-$m$ physical vector from $\Delta_z(K)\Delta_w(K)$, the remaining factor on $K$ is

$$
\prod_{i\in K}(z_iw_i)^{\ell/2}
P_{A,B}(z_i,w_i),\qquad
P_{A,B}(z,w)=\prod_{j\in B}(z-z_j)\prod_{j\in A}(w-w_j).
\tag{22}
$$

The polynomial has degree $d\le h$ in each alphabet and introduces no inverse Vandermonde or divided-difference denominator. The first factor is a half-monomial, not a Laurent polynomial. On the actual trace it is the exact scalar

$$
\prod_{i\in K}(z_iw_i)^{\ell/2}
=e^{\pi\ell(b+b^{-1})T'}.
\tag{23}
$$

For the physical initial trace $T=0$, $|T'|\le kR_{\max}$, so its logarithmic modulus is at most $Ch^2(1+L/\beta)$. Equivalently, combining (23) with the raw monomial in (15) gives $e^{-\pi(b+b^{-1})(m-1)\sum_{\rm raw}x_i}$; both forms retain the exact same scalar.

## Pole gap on the period circle

The raw denominators in (17) are estimated only after the algebra above. For $y=y_{t,j}(x)$ on the physical interval, (6) gives $\ell_\theta(y)=-\varepsilon_t$, where $\varepsilon_t=\delta_t/(2\pi|s|)$. The zeros of $e^{2\pi by}-1$ are $y=i q/b$, $q\in\mathbb Z$. Their normal spacing is $\ell_\theta(i/b)\ge c_0$, uniformly on the full fixed period disk. For $0<\varepsilon_t<c_0/2$, the distance from $y$ to this zero lattice is at least $\varepsilon_t$. Using the elementary global estimate $|e^v-1|\ge c\min\{1,\operatorname{dist}(v,2\pi i\mathbb Z)\}$ gives

$$
\frac1{|z_i-B_j|}
\le C|B_j|^{-1}\frac\beta{\delta_t},\qquad
\frac1{|w_i-C_j|}
\le C|C_j|^{-1}\frac\beta{\delta_u}.
\tag{24}
$$

The second estimate exchanges the two periods. Since $|\log|B_j||+|\log|C_j||\le C(1+L/\beta)$, (24) is uniform for all marks in the physical block. In additive elliptic coordinates this is precisely the separation of $\xi+\Delta_t-r_j$ from $q\tau$ and of $\xi+\Delta_u-r_j$ from $q\sigma$: $q=0$ supplies the scalar gap and $q\ne0$ supplies a positive period-normal margin. Thus the source-circle construction does not destroy the gap.

Each Leibniz product of the two raw determinants contains exactly $2h$ denominators. Equations (4) and (24), together with $(h!)^2$, therefore cost at most

$$
C h\log(N/\beta)+Ch(1+L/\beta).
\tag{25}
$$

The forbidden cost $nh\log(1/\delta)$ never occurs. The bound is also uniform when the two scalar colors coincide, since the algebra has no denominator $t-u$.

## Pole-only compact extension

The third flavor in (7) requires the following small extension of Geronimus (3): replace its upper zero-margin inequality by $\ell_\theta(m_e^0)\le C_0$, while preserving a positive lower pole margin $\ell_\theta(m_e^0)\ge c_0$. The constants depend on this fixed compact normal range.

The proof of the compact theorem is unchanged under this replacement. On the enlarged saddle box, the pole equation is still $\mu_e+\varepsilon_ex=-i(rb+s/b)$ with $r,s\ge0$; (2) and the bounded normal range bound $r+s$ by a fixed integer. Its finite clearing polynomial therefore removes every pole, with multiplicity, exactly as in Geronimus (10)–(11). The resulting $H$ is holomorphic on that box. The original $W$ and the cleared $H$ obey the same quadratic upper bounds on the physical segment and its narrow endpoint rectangles, and $H$ obeys the same upper bound on the fixed box, by the shift equation and uniform hyperbolic gamma asymptotics over the compact normal range. All contour moves involving the unshifted weight stay in its pole-free physical tube. No zero is inverted in the triangular identity, the analytic symbol bound, or the high-FI curtain argument. Zeros on or beyond the upper boundary therefore do not affect those estimates.

This establishes the pole-only version of Geronimus (8) used here. It does not assert that the third unshifted factor is holomorphic on the enlarged saddle box before finite pole clearing. The shifted first and second families already satisfy the original strict strip.

## Signed core and source bound

Decouple the original rank-$n$ core quadratic modular source before exposing any rows. On the fixed source circle its weighted Gaussian coefficient norm is $\epsilon_\beta\le C\beta^{-P}e^{-cD/\beta}$. Let $F,G$ be the two arbitrary-field norms in Geronimus (5), and $X=F+G$. After (16), the original linear field splits exactly into its $k$ raw values and its remaining $m$ values. The raw values cost $kX$. The signed rank-$m$ theorem, applied on the unchanged interval and the actual trace (20), costs

$$
C(1+F^2+G^2)+CfX.
\tag{26}
$$

Hence the coefficient of the surviving linear source term is $C(f+k)=O(h)$, not $N$. The Gaussian expectation from Geronimus yields $C(1+h^2\epsilon_\beta)$. This ordering retains the original source correlations and diagonal constants; reconstructing a fresh rank-$m$ source after exposure would not be the same identity.

The Gaussian level remains the physical $M=N-v$ from squashed-light-interface (25), where $v\le3h$ is the number of heavy crossed branches. Shifting $\Psi_b$ in (11) introduces no second gamma contact and does not change $M$. For sufficiently small $\kappa$,

$$
m\ge N-3h,\qquad m\asymp M,\qquad
q=|M-m|\le Ch,
\tag{27}
$$

so the deficit and pure-reference terms are $O(Nh)$. The compact theorem permits every physical affine $T'$ and either sign of $M-m$.

The shifted and third light weights have tangential displacements bounded by $C(1+L/\beta)$. Their retained-core cost is consequently $CNh(1+L^2/\beta^2)$. The polynomial in (22), on the fixed saddle box, the unchanged physical interval, and its endpoint rectangles, has logarithmic upper bound $Ch(1+R_{\max}+\max_j|a_j|)\le Ch(1+L/\beta)$. The additional analytic numerator theorem charges this at most $CNh/\beta$. The original core–external vector and modular numerators have the same $CNh/\beta$ allowance as squashed-light-interface (22); all light divisors have already been retained and shifted or finitely cleared.

Only $k\le2h$ core coordinates and $h$ physical external coordinates now receive absolute-value estimates. On the physical line the raw Gaussian has modulus at most one. The raw monomial from (15) costs $CNh(1+L/\beta)$; the raw shifted light factors cost $Ch^2(1+L^2/\beta^2)$; the raw Vandermondes, mark monomials, and (23) cost at most $Ch^2(1+L/\beta)$. The volume of the raw intervals and their physical scale conversion cost $Ch\log(N/\beta)$, with fixed geometric widths. These estimates leave the rank-$m$ integral signed throughout.

The exact coefficients (19), the bounded coarea factor (21), and the sum over at most $h+1$ overlaps fit the same allowance. Combining these facts gives, for the determinant block relative to $Z_{SU,M,b}^{\infty}$,

$$
\frac{CNhL^2}{\beta^2}+\frac{CNh}{\beta}+CNh
+\frac{Ch^2}{\beta^2}+Ch\log(N/\beta)
\tag{28}
$$

as an upper bound for its logarithmic modulus, including the raw and external vector extraction costs described next.

## Physical scalar and external factor

Use the common full-rank Cardy reference

$$
\mathcal M_N=e^{(N^2-1)\mathcal F},\qquad
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau}.
\tag{29}
$$

Before determinant expansion, the actual physical density is exactly the density (32) of squashed-light-interface, analytically continued to the exterior scalar regulators with its explicit outgoing light factors retained:

$$
\rho_h=\frac{(i/s)^h}{h!}\sqrt{\frac Nn}\,
e^{E_{\rm mix}}R_{\rm ext}E_{\rm diag}
\frac{J_{\rm core}}{Z_{SU,N,b}^{\infty}}.
\tag{30}
$$

The overall orientation phase depends only on the fixed transported-measure convention and has unit modulus. The coefficient (19) already combines the outside $1/h!$ displayed in (30) with the original $1/n!$ inside $J_{\rm core}$; no second $1/h!$ is inserted after the overlap expansion. Equations (19) and (21) account for all its Weyl and induced-measure changes. The pure-reference ratio is exactly squashed-light-interface (33), of logarithmic modulus $O(Nh)$. The modular light contact and its affine factor cancel as in that note's (26); neither is added again after (11).

Since all external displacements have the same orientation and are near $1/3$, $Q=\sum_jr_j^2\ge h/16$ after choosing the phase neighborhood and $L$ small. The exact heavy polynomial and the quadratic inequality used in squashed-light-interface (28)–(29) remain valid as the two scalar normal margins tend to zero. They imply

$$
\operatorname{Re}E_{\rm mix}
\le-\frac{cNh}{\beta^2}+\frac{CNh}{\beta}.
\tag{31}
$$

Here omitted crossed corrections assigned to retained light factors can only improve the leading coercivity. The radial changes of size $O(N^{-2})$ alter the mixed polynomial by $O(Nh\delta/\beta^2)$, which is absorbed at fixed temperature. The regular-source remainder has weighted coefficient sum at most $C/\beta$ at the double onset, as in double-scalar-retained-mean (19)–(20). Applying this only to the mixed and external terms gives $CNh/\beta+Ch^2/\beta$. The signed core source is handled by (26), so no $N^2/\beta$ remainder is taken.

For the external pair factor, use its exact modular vector factorization

$$
R_{\rm ext}=V_b(a)V_{1/b}(a)\,A_{\rm ext}.
\tag{32}
$$

The vector is the one already used in (15). The quotient in (32) is defined by the analytic modular identity, including at coincident external coordinates, where the vector zeros cancel exactly; no estimate divides by those zeros. All within-group differences satisfy $|r_j-r_{j'}|\le2L$. Thus their chiral arguments remain in fixed heavy sectors near $1/3$ on the fixed period circle, even though the two scalar decay rates are negative. The heavy modular polynomial has logarithmic modulus $O(\beta^{-2})$ per pair and its grouped residual is bounded on that sector; the exact vector residual is holomorphic and bounded after extracting the displayed hyperbolic vector. Consequently

$$
|A_{\rm ext}|\le e^{Ch^2/\beta^2}.
\tag{33}
$$

This proof uses heavy modular factors on the small within-group difference interval. It does not use the positive-decay elliptic logarithm annulus invoked for (31) of the earlier physical interface, since that annulus is unavailable for the exterior $t,u$ regulators. Mixed external orientations would allow pair differences near scalar walls and are outside this argument.

## Sparse suppression

Let $I_h^+$ denote the physical contribution of a cell satisfying (1)–(7), with $h$ positive-orientation external roots, its original affine core section, physical scale and Weyl factors, any external-only occupancy indicator of modulus at most one, and $B_N=1$. Its external phase domain has bounded volume. Combining (25)–(33) gives constants independent of $N,h$ and of the regulators in (4) such that

$$
\boxed{
\log\left|\frac{I_h^+}{\mathcal M_N}\right|
\le-\frac{cNh}{\beta^2}
+\frac{CNhL^2}{\beta^2}
+\frac{CNh}{\beta}+CNh
+\frac{Ch^2}{\beta^2}
+Ch\log(N/\beta).
}
\tag{34}
$$

Choose the fixed geometric ratios and period circle first, then $L$ small enough to absorb the $L^2$ term, then $\kappa$ small enough for the compact flavor threshold and the $h^2$ term, then a sufficiently small fixed $\beta$, and finally $N$ large. Uniformly for $1\le h\le\kappa N$,

$$
\left|I_h^+/\mathcal M_N\right|
\le e^{-c'Nh/\beta^2}.
\tag{35}
$$

The same assertion holds for a block in which every external orientation is negative, by the reflected construction. The period-circle estimates transfer to its disk by holomorphy of the complete physical integral at the fixed positive regulators: the original contour has the gaps (6), and the shifted representation is an exact identity. This does not assert a regulator-uniform zero-regulator limit at fixed rank. It proves the stated polynomial-regulator, fixed-temperature sparse estimate for one orientation. A decomposition and estimate of mixed-orientation blocks, and the assembly of the full complement, remain separate tasks.
