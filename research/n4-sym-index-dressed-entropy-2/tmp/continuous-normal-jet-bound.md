# Complete normal jet of the continuous density

Date: 2026-10-28. Fifteenth analytic batch, starting from e8f2f40. Status: new quantitative first-jet and endpoint bounds, with an actual product-wheel resolution and complete pair-vector target trace, awaiting independent review. The complete exploration entry and fifteenth coordination were read. No standard determinant proof, old certificate, or numerical scan was repeated. A compatible anchored phase refinement excludes identity triple-vector fibres at the actual regulator; the optional triple-quotient discussion is not used for the main bound. **The original global component assignment is not inferred from these analytic bounds.**

The scalar fibre identity alone does not determine an excess residue. The new argument differentiates the actual gamma numerator and every actual normal block before restricting to the curve. The resulting first jet has fixed endpoint order, independent of rank. Its normal-determinant part is a meromorphic function of fixed pole degree on the ordered fibre; its source part retains an explicit additive period cocycle. The unresolved original chain assignment is not replaced by an arbitrary small circle.

## Input and normalization

Let $N=3m$, and use the common selected supporting regulator, including the compatible fifteenth-batch refinement. Let $H$ be any subgroup of order $m$. Its reduced quotient height obeys the geometric bound

\[
\sqrt3/2\le Y_H\le Cm.
\tag{1}
\]

The transition source and normal bounds are inputs from [the source anchor](nonstandard-isogeny-source.md) and [the normal theorem](nonstandard-isogeny-normal.md). The [complete deep theorem](../work/deep-nonstandard-pressure.md), equations (27a)–(27b) and (30)–(31), supplies the remaining joint source/normal bound and a separate individual-block bound. Together they give uniform subquadratic sequences $a_N,b_N=o(N^2)$ such that the exact scalar coefficient below satisfies $\log^+|\mathcal A_H|\le a_N$, and every individual inverse normal coefficient has logarithmic cost at most $b_N$. The very deep **product** can have a quadratic inverse cost; it is not estimated separately from the source here.

Write the reduced gauge coordinates as $U=(U_1,U_2)$ on the quotient $E_\tau/H=\mathbb C/(\omega\mathbb Z+\omega\sigma\mathbb Z)$, using normalized coordinates so the three orbit centres are $0,\omega U_1,\omega U_2$. All original roots in each orbit are retained. The exact hard-elimination graph is zero at zero hard target: the fixed three-orbit subspace solves every nonzero-character equation identically, and the proved normal inverse gives its local uniqueness on the regular part.

Let $\mathcal Z(U)$ be the full original gamma numerator, including the SU Cartan factor, and let $B_\chi(U)$ be every actual nontrivial-$H$-character normal block. Define the actual hard density before the finite-dimensional coordinate and logarithmic-equation unit by

\[
\mathcal D(U)=\frac{\mathcal Z(U)}{\Delta_\perp(U)},
\qquad
\Delta_\perp(U)=\prod_{\chi\ne1}\det B_\chi(U).
\tag{2}
\]

On the ordered degree-three fibre curve $\mathcal C_H$, the exact identities are

\[
\det B_\chi|_{\mathcal C_H}=d_{H,\chi}\,\mathfrak n(\xi),
\qquad
\mathcal D|_{\mathcal C_H}=\mathcal A_H\,\mathfrak n(\xi),
\qquad
\mathfrak n(\xi)=\frac{(\xi+1)^2}{\xi}.
\tag{3}
\]

The ordered normalization has genus four in the regular case. Degenerate finite fibres are retained by normalization and complete collision packets, rather than deleted. The coefficient $d_{H,\chi}$ is nonzero at the selected physical parameter. The original Weyl factor and fixed Fourier-coordinate factors may be restored at the end; their logarithmic cost is $O(N\log N)$.

At the torsion anchor $\xi=1$, all block entries have a polynomial upper bound. In the transition range the complete product estimate gives an individual bound by adding the polynomial upper costs of the other factors. In the very deep range, the direct per-mode theorem gives the stronger bound $Cm$. Consequently, on the whole family,

\[
\max_{\chi\ne1}\log^+|d_{H,\chi}|^{-1}
\le b_N=o(N^2),
\tag{4}
\]

where $T=144Q=O(\log^2N)$. No sum of the deep inverse costs is substituted for this maximum. Every first-jet formula below contains a sum of matrix derivatives, so (4), rather than a subquadratic deep product, is the required input. No lower bound for an unanchored finite-rank derivative is being assumed.

## Anchored avoidance of the identity triple fibre

This refinement uses the same original phase interval as the deep and transition selections. Write its length scale as $r_N$, with

\[
\log(1/r_N)=O(m/\log^4m).
\tag{4a}
\]

For each subgroup define the physical untwisted self-kernel

\[
K_{H,0}(\alpha)=\sum_{h\in H}\mathcal K_\alpha(h)
=\frac1{2\pi i\omega}
\frac{\wp''(\alpha/\omega;\sigma)}{\wp'(\alpha/\omega;\sigma)}.
\tag{4b}
\]

As a function of the physical $\alpha$ on the original fixed base torus, this is elliptic. It has $4m$ simple possible poles, at $[2]^{-1}H$. At each point of $H$ the residue is exactly $-3/(2\pi i)$; at each of the other three half-period cosets it is $1/(2\pi i)$. Thus it has an actual nonzero pole anchor independent of the subgroup shape. Distinct poles have separation at least $c/m$.

The fixed-base Green divisor argument consequently gives

\[
\operatorname{dist}(\alpha,\operatorname{Zero}K_{H,0})\ge\eta
\quad\Longrightarrow\quad
\log|K_{H,0}(\alpha)|
\ge-Cm\{\log(m+e)+\log(1/\eta)\}.
\tag{4c}
\]

The analytic prefactor is fixed by the displayed residue, not by qualitative nonvanishing. There are at most $m(1+\log m)$ subgroups, so the total zero degree is at most $4m^2(1+\log m)$. For any prescribed fixed $\varepsilon_0>0$, deleting real intersections of zero disks of radius

\[
\eta_N=\frac{\varepsilon_0r_N}
{100[1+4m^2(1+\log m)]}
\tag{4d}
\]

removes less than $\varepsilon_0r_N/10$ from the existing interval. The other exclusions already have arbitrarily small fixed total fraction, so their common complement remains nonempty. At one phase selected from it, simultaneously for every subgroup,

\[
\boxed{
\log^+|K_{H,0}|^{-1}
\le R_N:=Cm\{\log(m+e)+\log(1/r_N)\}
=O(m^2/\log^4m+m\log m)=o(N^2).}
\tag{4e}
\]

No quotient-height assumption occurs in this proof. The phase, radii, balance, limiting supporting point, and all previous standard/deep/normal bounds remain common to every label. For ranks not divisible by three this additional family is empty and the existing all-rank choice is unchanged.

The identity fibre therefore has nonzero first derivative at the actual selected parameter. Every actual vector collision is a pair collision. Close approaches to an identity triple fibre are quantitatively retained by (4e); no infinite loss is hidden in a coordinate conversion. Its geometric cost enters the joint density and its fixed jet only a fixed number of times, not once per normal block after separating the source.

## Differentiate the actual density

For either ambient quotient coordinate $U_j$, differentiation of (2) gives

\[
\partial_j\mathcal D
=\mathcal D\left[\partial_j\log\mathcal Z
-\sum_{\chi\ne1}\operatorname{tr}
(B_\chi^{-1}\partial_jB_\chi)\right].
\tag{5}
\]

Restriction to the curve and substitution of (3) must occur **after** this differentiation. It yields the particularly useful exact formula

\[
\boxed{
\left.\partial_j\mathcal D\right|_{\mathcal C_H}
=\mathcal A_H\left[
\mathfrak n(\xi)\left.\partial_j\log\mathcal Z\right|_{\mathcal C_H}
-\sum_{\chi\ne1}\frac{
\left.\partial_j\det B_\chi\right|_{\mathcal C_H}}
{d_{H,\chi}}
\right].}
\tag{6}
\]

The potentially singular factor $\mathfrak n^{-1}$ has canceled before the estimate. This is the actual transverse jet, including every determinant derivative. Differentiating only the restricted function $\mathcal A_H\mathfrak n$ would not give (6).

The conversion from logarithmic equations to the original denominators retains the exact holomorphic unit

\[
\mathcal U_{\log}=\prod_{i<N}
\frac{\log A_i}{1-A_i},\qquad
\mathcal U_{\log}|_{A_i=1}=(-1)^{N-1},\qquad
\left.\partial_j\log\mathcal U_{\log}\right|_{A_i=1}
=-\frac12\sum_{i<N}\partial_j\log A_i.
\tag{6a}
\]

At generic targets replace $\log A_i$ by its target difference. Fixed linear SU and Fourier coordinate changes supply their calibrated rank powers. These factors and their first jets remain in the residual density. Their derivatives are finite sums of the same complete kernels, so they have the fixed endpoint orders and subquadratic coefficient bounds proved below.

## Direct product bound on a regular chart

Let $z=\alpha/\omega$ be the quotient flavour. For a point on the curve put

\[
\rho=\min_{a\ne b}\operatorname{dist}_{E_\sigma}
\bigl(U_a-U_b,\{0,\pm z,\pm2z\}\bigr),
\qquad U_0=0.
\tag{7}
\]

The origin is included for the source's vector divisor. The theta derivative kernel itself has only the four electric divisors.

The original nome stays in a fixed compact subset of $0<|p|<1$. In a fixed physical period, each gamma logarithmic derivative is bounded by a constant times one plus the inverse distance from its actual zero or pole. Only finitely many factors need to be shifted before the remaining infinite products converge normally. Since a cross-orbit distance is at least $|\omega|\rho$, differentiation in a normalized quotient coordinate gives

\[
\left|\partial_j\log\mathcal Z\right|
\le Cm^2(1+\rho^{-1}).
\tag{8}
\]

This is a bound on the full original product, not a Cauchy estimate based on an unknown source amplitude. The intra-orbit factors and the Cartan factor are constant in $U$.

Likewise the complete theta kernels, including the intra-orbit terms, give

\[
\|B_\chi\|\le Cm^2(T+\rho^{-1}),
\qquad
\|\partial_jB_\chi\|\le Cm^2\rho^{-2}.
\tag{9}
\]

Here $|\omega|^{-1}\le Cm$ is sufficient. The intra-orbit flavour clearance is $c/(mT)$; no phase coincidence is discarded. Taking a three-by-three cofactor gives

\[
|\partial_j\det B_\chi|
\le Cm^6(T+\rho^{-1})^2\rho^{-2}.
\tag{10}
\]

Combining (4), (6), and (8)–(10) proves a uniform bound of the form

\[
\boxed{
\left|\partial_j\mathcal D|_{\mathcal C_H}\right|
\le e^{c_N}
\left\{|\mathfrak n(\xi)|(1+\rho^{-1})
+(1+\rho^{-1})^4\right\},
\qquad c_N=o(N^2).}
\tag{11}
\]

All polynomial powers of $m,T$ have been included in $c_N$. Fixed higher derivatives admit analogous direct product bounds, with fixed higher pole powers; they are available when a finite coordinate conversion requires them.

The same estimates give an actual neighborhood bound. At a regular curve point, use the explicit inverse cofactor bound and choose a normal radius small enough that $\|B_\chi^{-1}\delta B_\chi\|\le c/m$ for every block and $|\delta\log\mathcal Z|\le c$. Integrating these logarithmic derivatives gives a density bound on that neighborhood relative to its **known** curve value. On any chart with geometric distances at least $e^{-o(N^2)}$, both the neighborhood radius and the admissible hard-target radius are $e^{-o(N^2)}$. No unknown-amplitude Cauchy estimate is required.

## Fixed order at every intrinsic end

The fibre ends must be estimated after using (6).

At an electric end, $\xi=0$ or $\xi=\infty$, the degree-three map has one double and one simple electric inverse point. The $Q$-primary flavour clearance prevents these two divisor points from merging. On each branch of the ordered normalization one may use $t$ with $\xi=t^2$ or $\xi^{-1}=t^2$. The electric edge distances vanish to order at most two. Thus

\[
B_\chi=O(t^{-2}),\qquad
\partial_jB_\chi=O(t^{-4}),\qquad
\partial_j\det B_\chi=O(t^{-8}),
\]
\[
\mathfrak n\,\partial_j\log\mathcal Z=O(t^{-4}).
\tag{12}
\]

The coefficients have the subquadratic bound already described, together with the explicit quotient geometry factors $e^{O(Y+\log(mT))}$. Consequently the actual first ambient jet has pole order at most eight at each electric end, independently of $m$.

At the vector fibre $\xi=-1$, the theta derivative kernel and its ambient derivatives have **no** vector pole. Each $\partial_j\det B_\chi$ is regular there. The source logarithmic derivative has at most a simple pole in an actual vanishing root difference, while $\mathfrak n$ has a double zero at a generic vector collision and a sixth-order zero at a triple vector collision. Equation (6) therefore proves

\[
\boxed{\left.\partial_j\mathcal D\right|_{\mathcal C_H}
\text{ extends regularly across the entire vector fibre}.}
\tag{13}
\]

This includes the possible identity triple fibre $R_H'(0)=0$. One must not bound it by an inverse $R_H'(0)$ alone.

The determinant-jet term in (6) is an honest meromorphic function on the ordered normalization. Its possible poles are the electric ends, with order at most eight. There are at most three branches above each of zero and infinity, so its pole degree is at most $48$. Summation over $m-1$ characters changes the coefficients but not this pole degree. This gives a fixed-degree global descent of the normal-determinant contribution to the first jet.

## Source cocycle and proper-graph correction

The source derivative is not made globally elliptic merely by restricting it to the curve. An orbit period changes the full hard density by an integer power of the effective multiplier. Differentiating that exact identity gives its additive first-jet cocycle. On the physical curve the multiplier is one, and the increment is an integer multiple of

\[
\mathcal A_H\mathfrak n(\xi)\,\partial_j\log A_{{\rm eff},a}.
\tag{14}
\]

The integer is at most $m$ for a collective orbit shift. The effective kernel in (14) has at most second order in the electric-end parameter, so the cocycle has pole order at most four. A completion by period heights must retain the corresponding swept two-chain and puncture caps. Its coefficient norm has the same subquadratic bound; the cocycle is not set to zero.

For the proper-graph numerator used in the original-current route,

\[
\mathcal G=\mathcal W
\prod_{i<N}\frac{\theta_p(z_iA_i)}{\theta_p(z_i)},
\tag{15}
\]

one has $\mathcal G=\mathcal W$ on the physical Bethe fibre, but its first derivative has the additional exact term

\[
\boxed{
\left.\partial_j\mathcal G\right|_{A_i=1}
=\left.\partial_j\mathcal W\right|_{A_i=1}
+\mathcal W\sum_{i<N}\mathcal L_p(z_i)\,\partial_jA_i,
\qquad \mathcal L_p(z)=z\theta_p'(z)/\theta_p(z).}
\tag{16}
\]

The numerator and denominator derivatives in the coordinate $z_i$ cancel at $A_i=1$; the displayed multiplier derivative remains. On this component, a moving zero of $\theta_p(z_i)$ is a root collision with the reference orbit, hence belongs to the same vector fibre. The physical source vector zero cancels its simple pole in the **ambient** first jet. At the electric ends, (16) adds at most the fixed order already allowed in (12). It therefore changes neither the rank-independent ambient endpoint order nor the subquadratic coefficient scale.

At a vector collision this fixed-anchor source must be grouped before saturation. Locally its compensator can have the form $1+h/d$, so that $\mathcal G=d^2+hd+\cdots$; dividing by the row and coordinate factors $d^2$ before grouping would create a false $h/d$ normal-jet pole. Use the complete Weyl packet and its normalized Reynolds average instead. Every fixed-anchor proper source is holomorphic and vanishes to at least first order on every collision hyperplane. Its invariant average is even in the corresponding reflection coordinate, hence divisible by its square. This holds simultaneously for all local collision hyperplanes, so the averaged proper source is divisible by the full Vandermonde square. Its saturated density and first jet are holomorphic.

The physical fibre value of every averaged summand is the same original $\mathcal W$, so the source anchor and joint coefficient are unchanged. The target and gauge-frame transforms must be averaged with the source; a source-only average is not substituted for the assigned current. The finite packet size costs at most $O(N\log N)$ logarithmically. Equation (16) is retained inside this grouping and supplies its direct jet bound.

## Vector quotient and completed target trace

Regularity of (13) alone is not a completion theorem for all roots that coalesce at a Weyl-fixed point. The following local quotient uses the full Weyl packet and the averaged proper source just described. It does not saturate a single fixed-anchor compensator.

For two coinciding roots write their difference as $d$ and their invariant coordinate as $q=d^2$. Weyl equivariance makes the difference equation exactly $F_-=dG(q,\ldots)$. The vector source has a factor $d^2$, and the coordinate differential supplies $dd=dq/(2d)$. Thus the row factor and coordinate ramification cancel the vector zero in the complete physical carrier. No branch is selected in this cancellation.

For a generic difference target $\eta$, the sum over the two local lifts has the exact pushforward factor

\[
\boxed{
\frac{qG}{qG^2-\eta^2}.}
\tag{17}
\]

If the remaining holomorphic unit has an odd part, its exact trace adds the corresponding term $q\eta a_{\rm odd}/(qG^2-\eta^2)$; it is retained until the centered target average or physical limit is taken. For the even part, averaging $\eta$ over a centered complex disk of radius $\epsilon$ gives

\[
\frac1G\quad (|\sqrt q\,G|\ge\epsilon),\qquad
\frac{|q|\overline G}{\epsilon^2}\quad (|\sqrt q\,G|<\epsilon).
\tag{18}
\]

Its modulus is bounded by $1/|G|$ everywhere. The odd target term averages to zero; holomorphic target-dependent units are handled termwise with an additional $O(\epsilon)$ dominated error. Consequently the complete averaged trace converges locally as a current to $1/G$, including the branch locus $q=0$. There is no extra distribution supported only on that branch locus. Independent pair quotients give the same result by Fubini, with every lift and side cap retained.

For completeness, an optional extension to an exact triple collision uses the elementary symmetric coordinates of the three roots relative to their centre. Such collisions are excluded at the actual regulator by (4e), so the following carrier algebra is not needed for the main target-completed estimate. An equivariant analytic row map has an exact interpolation form

\[
F_i=A+Bz_i+Cz_i^2.
\tag{19}
\]

Its coefficients are analytic symmetric functions: the divided-difference numerators are alternating and therefore divisible by the Vandermonde. The row transformation from $(B,C)$ to two relative equations has determinant proportional to the Vandermonde $V$, and the invariant-coordinate Jacobian has the same factor. The full vector source has $V^2$, so both factors cancel in the physical carrier. This proves the analytic saturated quotient carrier and its normal Jacobian interface, rather than only a removable value on one branch.

On the curve, its nonzero-character determinant is the original one divided by the two Vandermonde factors. The ratio $\mathfrak n/V^2$ extends as a nonzero geometric unit. Its logarithmic size is $O(Y+\log(mT))$. One way to control the apparent identity triple limit is the Weierstrass projection representation

\[
R_H=-\frac{f_v-\lambda}{f_v+\lambda},\qquad
f_v=\frac{y}{x-v},\qquad
\lambda=\frac{M(X)}{Y_\alpha},\qquad
v=X-\frac{Y_\alpha^2}{M(X)}.
\tag{20}
\]

When $M(X)$ is small, the other vector-fibre points have $\wp(z_0)=v$ and the compensating combination is $\lambda v\to-Y_\alpha$, rather than $\lambda$ alone. When $M(X)$ is not small, torsion clearance gives the same bound directly. The zero of $Y_\alpha=\wp'(\bar\alpha)$ would be a two-torsion contact and is excluded. This prevents multiplying an uncontrolled inverse $R_H'(0)$ over $m-1$ normal characters.

Thus the saturated quotient normal Jacobian extends invertibly at the vector end. Its individual inverse blocks cost at most $b_N+O(Y+\log(mT))=o(N^2)$. In the transition range its complete inverse product is also subquadratic. In a very deep cusp that latter assertion is not needed: the density on the curve is calibrated by the already bounded joint coefficient $\mathcal A_H$ and one geometric unit $\mathfrak n/V^2$. Direct logarithmic derivatives and the individual inverse bound control its variation and first jet on a neighborhood of radius $e^{-o(N^2)}$.

For an exact triple collision, passage from generic original targets to this saturated quotient would still require the **complete** finite Weyl trace or the proper-graph residue transformation, together with its transported boundary. The analytic carrier cancellation (19) is not, by itself, that theorem. Formula (17)–(18) proves the actual pair case used here, and (4e) keeps the optional triple trace outside the main argument without omitting any fibre of the selected physical regulator.

## Electric product resolution

There is an analogous actual off-curve mechanism at a wheel. Label the $m$ physical triples near $(2\alpha,\alpha,0)$ by $h\in H$, and use local relative coordinates $u_h,w_h$ and centre coordinates $c_h$. The singular within-triple factors have the exact form

\[
A_{A,h}=a_h(u,w,c)\frac{(u_h-w_h)^2}{u_h},\qquad
A_{B,h}=b_h(u,w,c)\frac{w_h^2}{(u_h-w_h)^2},\qquad
A_{C,h}=c_h^{\rm unit}(u,w,c)\frac{u_h}{w_h^2}.
\tag{21}
\]

All other interactions are analytic units in this chart, by the prime flavour clearance. The appropriate coordinates resolve each physical wheel separately:

\[
\boxed{v_h=w_h,\qquad \sigma_h=u_h/w_h^2,\qquad
u_h=\sigma_hv_h^2.}
\tag{22}
\]

The exact operators (21) then become

\[
\boxed{
\begin{aligned}
A_{A,h}&=a_h(\sigma v^2,v,c)
\frac{(1-\sigma_hv_h)^2}{\sigma_h},\\
A_{B,h}&=b_h(\sigma v^2,v,c)
\frac1{(1-\sigma_hv_h)^2},\\
A_{C,h}&=c_h^{\rm unit}(\sigma v^2,v,c)\sigma_h.
\end{aligned}}
\tag{23}
\]

They are holomorphic at $v=0$, with $\sigma_h$ near its finite nonzero physical value. Their logarithms are also holomorphic near target one. Ordinary independent original targets remain ordinary targets in (23); no division by a target-dependent vanishing factor has been made.

At $v=0$, the finite nonzero target conditions give $c=H$ locally and $\sigma_h=a_h(H)$. Conversely, every proper-graph approach with centres tending to $H$ and targets tending to one must have $u_h/w_h^2$ bounded above and away from zero: (21), with its nonzero analytic units, forces precisely this ratio. Thus no additional $\sigma_h=0$ or $\sigma_h=\infty$ chart is incident to this physical graph point.

The source has the exact local form

\[
\mathcal Z(u,w,c)=\left(\prod_hu_h^{-1}\right)
\mathcal U(u,w,c),
\]

where $\mathcal U$ is holomorphic and nonzero on the chosen wheel chart. The product coordinate Jacobian is $\prod_hv_h^2$. Hence

\[
\boxed{\mathcal Z\,\prod_hv_h^2
=\mathcal U(\sigma v^2,v,c)\prod_h\sigma_h^{-1}}
\tag{24}
\]

is a holomorphic carrier at $v=0$. The full gamma source, not just its restriction to the continuous curve, is used in this cancellation.

On the physical curve take $v_h=t$ and $\sigma_h=\sigma(t)$. In each nonzero character the column change from the old $(u,w,c)$ coordinates to $(\sigma,v,c)$ has determinant $t^2$. Let

\[
R_H(\alpha+t)=c_{a,H}t^2+O(t^3),\qquad c_{a,H}\ne0.
\]

Since $\xi=R_H(\alpha+t)$, equation (3) gives the actual resolved normal determinant

\[
\boxed{
\det B_{H,\chi}^{\rm res}(0)
=\lim_{t\to0}t^2\det B_\chi(t)
=d_{H,\chi}/c_{a,H},}
\tag{25}
\]

up to the fixed nonzero coordinate normalization already used for the normal blocks. The map in (23) is analytic off the curve as well, so this nonzero determinant proves a genuine holomorphic implicit-function theorem at the endpoint. It controls all nearby normal roots for the original independent targets, rather than one chosen root branch.

The normalized degree-three theta product and low-torsion clearance give

\[
|\log|c_{a,H}||\le C\{Y+\log(mT+e)\}.
\tag{26}
\]

The source and nonzero-normal quotient in the new two-variable density therefore have the finite endpoint value

\[
\boxed{
\mathcal D^{\rm res}|_{\mathcal C_H}
=t^2\mathcal D|_{\mathcal C_H}
=\mathcal A_Ht^2\mathfrak n(\xi)
\longrightarrow\mathcal A_H/c_{a,H}.}
\tag{27}
\]

Every individual resolved inverse block has logarithmic cost at most $b_N+O(Y+\log(mT))=o(N^2)$. The endpoint density (27) has the known joint coefficient $\mathcal A_H$ and only one geometric factor $c_{a,H}^{-1}$. Direct derivatives of the analytic units in (23)–(24), with the cofactor estimate for each resolved hard block, bound the logarithmic variation of the joint density. Choosing a neighborhood of radius $e^{-o(N^2)}$ keeps that variation bounded. This yields a subquadratic bound for the full first jet and for the original-target normal trace throughout the chart. The proper-graph source correction (16) remains a holomorphic unit here and is retained. A quadratic deep inverse **product** is never separated from its cancelling source in this step.

## Why a common-opening blowup was insufficient

It is instructive to set $v_h=tr_h$ after (22), with the mean of $r_h$ equal to one. At $t=0$ the old weighted equations then have the form

\[
A_{A,h}=a_h(c)r_h^2/s_h,\qquad
A_{B,h}=b_h(c),\qquad
A_{C,h}=c_h^{\rm unit}(c)s_h/r_h^2.
\tag{28}
\]

The exceptional zero set contains the free $r_h$-directions, with $c=H$ and $s_h=a_h(H)r_h^2$. In each nontrivial character, the column scaling from $(u,w,c)$ to $(s,r,c)$ contributes $t^3$, while (3) contributes $t^{-2}$. Hence its analytic weighted Jacobian has determinant

\[
t\,d_{H,\chi}\times(\text{nonzero geometric unit})+O(t^2).
\tag{29}
\]

Since $d_{H,\chi}\ne0$, this weighted leading matrix has rank exactly two. Eliminate two hard directions per character. The remaining hard equations vanish **identically** at $t=0$ on the free-$r$ exceptional manifold (28), not merely to first order at one point. They therefore have an exact factor $t$ off the curve. Dividing those equations by $t$ produces an analytic resolved hard map with nonzero normal Jacobian.

The complete coordinate Jacobian in this *additional* common-opening blowup is $t^{3m-1}$, while the actual gamma source has order $t^{-2m}$. Their product is $t^{m-1}$. It cancels the $m-1$ residual row factors. These observations alone would not suffice to discard the free-$r$ exceptional current.

The product resolution (22)–(25) supplies the missing off-curve justification. The common-opening exceptional $\mathbb P^{m-1}$ is the blowup of the regular affine opening coordinate $v=0$. Its remote $r_h=0$ or $r_h=\infty$ directions are all approaches to that same product-resolution graph point. The original target map has an invertible nonzero-character normal Jacobian there, and the carrier (24) is holomorphic. Thus those directions do not constitute an additional independent normal fibre of this attached component. The full pushforward through the extra common-opening blowup must still retain its boundary; after blowdown it is the ordinary holomorphic normal trace in the product chart.

This conclusion concerns approaches whose centres tend to the specified regular subgroup $H$. Other centre configurations and other physical-contact strata belong to the global complement and have not been identified with this chart. They are not discarded. The point is that the previously unbounded common-$r$ directions at this particular endpoint are covered by one actual analytic product chart, with the original targets unchanged.

For independent targets in the locally resolved rows, the residual equations take the form $tR_j-\eta_j$. Their source/coordinate factor is $t^{m-1}$. On a complete outer $t$-boundary within that bounded $R$-chart, the exact normal change of coordinates gives the carrier

\[
a(t,R,\eta)\prod_j\frac{t\,dR_j}{tR_j-\eta_j}.
\tag{30}
\]

Centered independent target averaging has the scalar estimate

\[
\left|\operatorname*{Av}_{|\eta|<\epsilon}
\frac{t}{tR-\eta}\right|\le\frac1{|R|}.
\tag{31}
\]

It equals $1/R$ outside $|tR|<\epsilon$ and $|t|^2\overline R/\epsilon^2$ inside. Holomorphic target-dependent units add a dominated error tending to zero. Products are locally integrable in the complex $R$ variables, so this local averaged carrier converges to the resolved carrier, including $t=0$.

This averaging identity is useful for the extra common-opening coordinates, but it is not needed to replace the original targets: those are already regular in (23). If this auxiliary row regularization is used, its target Jacobian, averaging domain, and transported faces remain part of the exact pushforward. Source vanishing alone would not justify the replacement; the analytic product chart and its nonzero actual normal determinant do.

## Zero-mode conversion and actual boundary

The companion zero-mode calculation uses $h=F_2$, $F_1=hL(h,t)$ and retains the exact first-jet residue

\[
\eta_H=\left.\partial_h(\mathcal D/L)\right|_{h=0}\,dt.
\tag{32}
\]

The moving-level correction is an exact derivative and is retained on every seam and end cap. Equations (6), (11)–(16) supply the actual numerator and normal-jet inputs for (32). The quotient and weighted resolutions above keep their endpoint orders fixed. Any coordinate factor used to pass from $U$ to $(h,t)$ must be included; a zero-mode inverse is not absorbed into the already controlled hard determinant.

Nonvector triple critical fibres correspond to nonidentity order-three subgroup extensions of $H$. Their relevant derivatives are actual standard rank-$3m$ spectral values. The completed standard determinant bound and polynomial entry upper bounds therefore give quantitative $e^{-o(N^2)}$ clearance for these conversions. The identity triple vector fibre is treated as its complete cubic/Weyl cluster, using the first/third-jet alternative, rather than by an inverse first derivative.

The [zero-mode geometry companion](continuous-zero-mode-geometry.md) proves the exact conversion (32), the moving-level differential, and a fixed-degree geometric clearance using actual standard order-three spectral values. Its dynamically elliptic correction is the full proper source (15), with the exact first-jet identity (16), after the required Weyl grouping. Thus the resulting normal residue is a meromorphic one-form on the normalized ordered fibre. Its pole degree is bounded independently of $m$: the determinant contribution has degree at most $48$, the source contribution has the fixed orders proved above, and the rank-three equation/coordinate factors have fixed elliptic degree. Averaging the gauge frames does not create new pole locations on the quotient fibre.

The coefficient normalization of this one-form is controlled by the direct estimates (6)–(16), not inferred from its degree. The selected bound (4e), the actual standard order-three clearance, and the elliptic discriminant cost $e^{O(Y)}$ give a fixed-degree chart system with norms and inverse geometric constants $e^{o(N^2)}$. Complete Laurent circles in that system therefore bound every retained pole group by $e^{o(N^2)}$. The endpoint orders are fixed, so no hidden factor proportional to $m$ multiplies a geometric logarithmic loss.

In particular, choose the whole canonical lemniscate of $L_0$ with radius in $[5/4,7/4]$ as in that companion, avoiding its finitely many critical-value moduli. Its degree is at most $16$, so its complete inverse-branch and winding complexity is bounded independently of rank. The full intrinsic raw level, with the actual first jet, obeys

\[
\boxed{
\left|\int_{\gamma_r}\eta_G\right|
\le e^{o(N^2)}
}
\tag{33}
\]

uniformly for every subgroup $H$ on the common selected physical regulator. Its canonical completed end/seam packet uses the exact Stokes or meromorphic-residue completion from the geometry note. The product-wheel trace (23)–(27) and pair-vector trace (17)–(18) justify the attached local endpoint transformations with all nearby normal branches retained. One may choose a common auxiliary target radius $e^{-C N^2}$ inside the proved $e^{-o(N^2)}$ hard neighborhoods before taking the physical target limit at each fixed rank.

An arbitrary winding class or an untracked original transport cap is not assigned (33). The canonical filling is still distinct from the global original side-chain assignment. In particular, the separately evaluated basic transport cap has rate $P_0$ and is not contradicted by these complete intrinsic-component estimates.

The new analytic input is the anchored identity-triple avoidance (4e), the actual first-jet formula (6), its fixed electric order and vector regularity, the controlled additive/graph corrections, the complete pair-vector target trace, and the actual product-wheel hard resolution with original targets. The optional exact triple-vector trace is not used at this regulator. The global original incidence and other physical/base components remain part of the full coherent-current assembly. The product-wheel chart closes the normal analytic obstruction at the specified component end; it does not assign the entire original index to this component.

## Final integration scope

The final parent [continuous-zero-mode-pressure.md](../work/continuous-zero-mode-pressure.md) now supplies the primitive proper-trace assignment and regular isolation needed to combine these analytic bounds into the complete coherent three-coset packet. With the common anchored $K_{H,0}$ refinement, the actual pair-vector projector, and the all-opening product-wheel end, that current-supported packet has zero upper quadratic pressure for every subgroup shape. The bounds in this companion alone did not assign the older original transport cap; the completed parent theorem does not identify that old side cap individually with the canonical filling. Other parts of the full original index remain outside this packet theorem.
