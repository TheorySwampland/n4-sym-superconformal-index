# Square staircase bound

Date: 2026-10-20. A radial staircase of square centers gives a regulator-independent bound for the complete inter-square kernel. The product of its radial pair separations costs $O(k^2)$, with no $k^2\log k$ loss. Concrete grouped closed normal cycles on that staircase have the bound $\exp[O(k^2\log(1/\beta))+O(k\log(k/\beta))]$ times the norm of the unchanged holomorphic source. The grouping includes all three neighboring composite walls and applies throughout a small $O(\beta)$ color phase box with a cubic-return margin. The staircase has zero total radial shift and admits the original real core trace. This is a contour estimate and a conditional interface: identifying the inherited global completed current with a controlled sum of these cycles, including every crossed center divisor and boundary connector, remains open. The deduction awaits independent review.

The exact square interaction and its center poles are in [square-center-kernel](double-scalar-square-center-kernel.md). The original-trace convention is in [square-family](double-scalar-square-family.md).

## Radial pair product

Write

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad \mathcal A=\{1,t,u,tu\},
$$

and retain the exact full interaction

$$
\mathcal B(z;t,u)=\prod_{a,b\in\mathcal A}Q(za/b)
=\prod_{A,B=-1}^{2}\left[(1-zt^Au^B)(1-z^{-1}t^Au^B)\right]^{\sigma_A\sigma_B},
\tag{1}
$$

where $\sigma_{-1}=\sigma_0=1$ and $\sigma_1=\sigma_2=-1$. There are sixteen denominator factors in (1), counting the two reciprocal halves.

Choose $0<a\le a_0$, $k\ge2$, and

$$
r_\alpha=\frac{a(2\alpha-k-1)}{2k},\qquad
c_\alpha=c_*e^{r_\alpha+i\theta_\alpha},\qquad
\alpha=1,\ldots,k.
\tag{2}
$$

Assume

$$
|\log|t||,|\log|u||\le\eta,\qquad 8k\eta\le a.
\tag{3}
$$

The common nonzero multiplier $c_*$ cancels from every center ratio; it may be chosen to impose the original total trace. No phase separation between centers or colors is required. For $\alpha<\beta$, let $d=\beta-\alpha$. Every denominator of (1) has logarithmic modulus

$$
\pm(r_\alpha-r_\beta)+A\log|t|+B\log|u|.
$$

Its absolute value is at least $ad/k-4\eta\ge ad/(2k)$. Since all these logarithmic moduli lie in a fixed bounded interval,

$$
|1-(c_\alpha/c_\beta)^{\pm1}t^Au^B|
\ge c\,ad/k.
\tag{4}
$$

All numerator factors have uniformly bounded modulus. Therefore

$$
\prod_{\alpha<\beta}|\mathcal B(c_\alpha/c_\beta;t,u)|
\le C^{k^2}a^{-8k(k-1)}
\prod_{d=1}^{k-1}(k/d)^{16(k-d)}.
\tag{5}
$$

The elementary estimate

$$
\sum_{d=1}^{k-1}(k-d)\log(k/d)
\le k\bigl[(k-1)\log k-\log((k-1)!)\bigr]
\le Ck^2
\tag{6}
$$

then yields

$$
\boxed{\quad
\prod_{\alpha<\beta}|\mathcal B(c_\alpha/c_\beta;t,u)|
\le \exp\!\left[Ck^2\left(1+\log\frac1a\right)\right].
\quad}
\tag{7}
$$

A fixed coordinatewise neighborhood of radius $\epsilon a/k$ in logarithmic physical-slot coordinates has the same estimate, with a larger absolute constant, for the uncollapsed product of all sixteen $Q$ factors per pair of blocks. Indeed, its sixty-four denominator factors obey the same radial separation estimate after decreasing $\epsilon$. Telescoping is not needed on that neighborhood. The exponent changes only by a fixed constant factor.

For $a\asymp\beta$ and $\eta\asymp N^{-2}$, condition (3) holds for $k\le\kappa N$ at fixed positive temperature and all sufficiently large $N$. Equation (7) is within $\exp(Ck^2/\beta^2)$. Its proof does not replace every separation by the smallest gap $a/k$; that replacement would introduce the avoidable $k^2\log k$ term.

## Closed normal cycle at color confluence

Set $t=u=q$ and assume

$$
c_0\beta\le|1-q^3|\le C_0\beta,
\qquad |\log|q||\le\eta,
\tag{8}
$$

with $q$ in a sufficiently small fixed neighborhood of a primitive cubic root. Choose $a=c_1\beta$, with a sufficiently small fixed $c_1$, and

$$
\rho=\epsilon a/k.
\tag{9}
$$

For each block, take the positive closed logarithmic circles

$$
|h_\alpha|=\rho,\qquad
|s_{\alpha1}|=\rho/10,\qquad
|s_{\alpha2}|=\rho/20.
\tag{10}
$$

The physical slots are

$$
\begin{aligned}
v_\alpha&=c_\alpha e^{-(s_{\alpha1}+s_{\alpha2})/2},\\
w_\alpha&=v_\alpha q^2e^{h_\alpha},\\
x_{\alpha1}&=v_\alpha q e^{s_{\alpha1}},\\
x_{\alpha2}&=v_\alpha q e^{s_{\alpha2}}.
\end{aligned}
\tag{11}
$$

This parametrization preserves $x_{\alpha1}x_{\alpha2}=c_\alpha^2q^2$ identically. The half-exponentials are single-valued functions of the logarithmic circle coordinates; no multiplicative branch ambiguity is introduced. The untraced logarithmic coordinate change has determinant of modulus one. Thus the same original-trace coarea factor as in square-family applies after the midpoint constraint is imposed.

The six within-block pair factors are invariant under the common multiplier in (11). Uniformly on (10), their bounds are

$$
\begin{aligned}
|Q(q^2e^{h})|&\le C\rho\beta^{-2},\\
|Q(qe^{s_j})|&\le C\beta\rho^{-2},\\
|Q(q^{-1}e^{s_j-h})|&\le C\beta\rho^{-2},\\
|Q(e^{s_1-s_2})|&\le C\rho^2.
\end{aligned}
\tag{12}
$$

The first line uses the simple mixed numerator zero at $w=q^2$ and the return denominator $1-q^3$. The next two lines use the double color pole; their mixed numerator is of size $O(\beta)$ because $\rho\ll\beta$. The last line retains the quadratic Haar zero. Opposing poles are excluded by $|s_j|<|h|$. All other within-block divisors are at distance at least $c\beta$ or a fixed constant, by (8).

The absolute product of (12) is at most $C\beta^2\rho^{-5}$. The three normalized logarithmic contour measures contribute $O(\rho^3)$, so one block costs at most

$$
C\beta^2\rho^{-2}.
\tag{13}
$$

Let $F$ be the original holomorphic source on the full $4k$ physical alphabet and any fixed spectator parameters, and let $M(F)$ be its supremum on a neighborhood containing (11) and the original source deformation domain. Retain the entire scalar kernel among those $4k$ slots. The inter-block estimate following (7), applied throughout (10), proves for the labeled product normal period $\mathcal P_k(F;c)$

$$
\boxed{\quad
|\mathcal P_k(F;c)|
\le M(F)
\exp\!\left[Ck^2\left(1+\log\frac1a\right)\right]
(C\beta^2\rho^{-2})^k.
\quad}
\tag{14}
$$

Consequently

$$
\log\frac{|\mathcal P_k(F;c)|}{M(F)}
\le Ck^2\left(1+\log\frac1\beta\right)+Ck\log(k+1)
\le\frac{Ck^2}{\beta^2}+Ck\log N
\tag{15}
$$

when $k\le N$ and $0<\beta\le\beta_0$. The stated trace coarea factor and conventional finite Weyl normalizations fit the same allowance. Spectator interaction kernels are not silently included in $F$ unless their holomorphy and norm on this domain have separately been established.

The cycle (10) is a concrete confluent grouped cycle. It persists for sufficiently small color splitting compared with $\rho$, enclosing both nearby capture sites and the neighboring external composite walls. The next construction supplies a grouped cycle for the full small color phase box, with a less sharp but still sufficient power of $\rho$.

## Grouped normal cycle for separated colors

Choose local logarithms $\ell_t,\ell_u$ near a common primitive cubic phase, set $d=\ell_u-\ell_t$, and assume

$$
|d|\le C_0\beta,\qquad
\min_{\substack{A,B\ge0\\ A+B=3}}|1-t^Au^B|\ge c_0\beta,\qquad
|\operatorname{Re}\ell_t|,|\operatorname{Re}\ell_u|\le\eta.
\tag{17}
$$

The cubic-return condition keeps the outgoing walls separate from the three composite walls. It holds in a sufficiently small neighborhood of the common physical return displacement with a fixed positive scaled margin. This is stronger than an unrestricted mixed-phase hypothesis: the present bound does not include a collision of a cubic outgoing wall with the grouped square walls. All nonzero nome layers remain part of the original holomorphic source and require its usual fixed annular margin.

Write the captured midpoint multiplier as

$$
p_\alpha=e^{r_\alpha+i\theta_\alpha}p_{\rm tr},
\qquad
r_\alpha=\frac{a(2\alpha-k-1)}{2k},
\qquad
\epsilon=\frac{\epsilon_0a}{k},
\qquad a=c_1\beta,
\tag{18}
$$

where $\epsilon_0,c_1$ are sufficiently small fixed constants. Use the full four-slot parametrization

$$
\begin{aligned}
v_\alpha&=p_\alpha(tu)^{-1/2}
             e^{-(s_{\alpha1}+s_{\alpha2})/2},\\
w_\alpha&=tu\,v_\alpha e^{h_\alpha},\\
x_{\alpha1}&=t\,v_\alpha e^{s_{\alpha1}},\\
x_{\alpha2}&=u\,v_\alpha e^{s_{\alpha2}}.
\end{aligned}
\tag{19}
$$

The square root means the fixed local logarithm $(\ell_t+\ell_u)/2$. In particular,

$$
x_{\alpha1}x_{\alpha2}=p_\alpha^2
\tag{20}
$$

identically on every normal cycle. The lower capture sites for $s_{\alpha1}$ are $0,d$, and those for $s_{\alpha2}$ are $0,-d$. Their opposing sites are respectively $h_\alpha,h_\alpha+d$ and $h_\alpha,h_\alpha-d$. The three composite external sites are $h_\alpha=0,d,-d$.

Define an actual closed three-dimensional normal chain $\Omega_d$ as follows, with positive circle orientations.

* If $|d|\le2\epsilon$, take $|s_1|=|s_2|=4\epsilon$ and $|h|=32\epsilon$.
* If $|d|>2\epsilon$, let the $s_1$ chain be the sum of circles of radius $\epsilon/100$ around $0,d$, and the $s_2$ chain the sum of circles of that radius around $0,-d$. Let the $h$ chain be the sum of circles of radius $\epsilon/4$ around $0,d,-d$.

Take the product of these one-variable chains and include the usual factor $1/2!$ for the two symmetric captured core slots. The lower circles exclude their opposing sites throughout the $h$ chain. For example, in the merged case every opposing site has modulus at least $30\epsilon$, while the lower circles have radius $4\epsilon$; in the separated case an approaching opposing site stays at distance at least $\epsilon/4-\epsilon/100$ from the lower circle. The remaining within-block divisors have a fixed phase separation or the margin in (17). Thus $\Omega_d$ is a closed pole-free chain for the full uncollapsed four-slot form.

For generic colors its iterated residue is precisely the double lower-node capture followed by the sum of the three composite external periods. Repeated capture at the same lower node vanishes by the quadratic core diagonal zero, and, for the actual symmetric source, the two assignments of the distinct nodes cancel $2!$. This defines the grouped continuation at $d=0$ without estimating individual coefficients with inverse powers of $t-u$. The near and far constructions have the same iterated residue prescription where their admissible deformations overlap. It is the grouped double-capture current, not a claim that bulk or single-capture terms of a larger physical current vanish at every one of the three walls.

All six within-block factors are bounded on $\Omega_d$ by a fixed power of $\epsilon^{-1}$. A deliberately coarse explicit estimate uses their twenty-four denominator factors:

$$
\sup_{\Omega_d}\left|\prod_{1\le i<j\le4}Q(Z_i/Z_j)\right|
\le C\epsilon^{-24}.
\tag{21}
$$

Every denominator is bounded below by $c\epsilon$, and all numerators are bounded above, under (17) and the preceding clearance checks. The total normalized logarithmic measure of $\Omega_d$ is at most $C\epsilon^3$, independently of $d$ and of its radial regulator. Keeping the quadratic diagonal zero sharp recovers the better confluent power in (13), but is unnecessary for the following estimate.

Every physical slot in block $\alpha$ has logarithmic modulus $r_\alpha+O(\eta+\epsilon)$ relative to $p_{\rm tr}$. This remains true in the separated construction: the centers $0,\pm d$ contribute only $O(\eta)$ to the real parts of logarithms. Therefore, after decreasing $\epsilon_0$ and assuming $k\eta\le c a$, every denominator in the complete sixteen-$Q$ interaction of blocks $\alpha,\beta$ is bounded below by

$$
c\,a|\alpha-\beta|/k.
\tag{22}
$$

The estimate includes all sixty-four uncollapsed denominator factors per block pair. Applying (6), and then (21), gives the actual grouped normal operator bound

$$
\boxed{\quad
\left|
\int_{\Omega_d^k}
\prod_{i<j\le4k}Q(Z_i/Z_j)\,F(Z)\,d\mu_{\rm normal}
\right|
\le
M(F)\,
\exp\!\left[Ck^2\left(1+\log\frac1a\right)\right]
\left(\frac{Ck}{a}\right)^{Ck}.
\quad}
\tag{23}
$$

The measure in (23) is the transported product of the three normalized logarithmic normal measures in (19), including the stated symmetric normalization. The original core coarea remains the one in square-family. Factors of fixed modulus in the logarithmic coordinate transformation only change $C$. The original source may be $F=e^{R_N}B_N$ with the actual central filter; it is never replaced by a smaller-rank source. Its supremum $M(F)$ is taken on the complete physical-slot domain traced by (19). The scalar diagonal normalization $c^{4k}$, if included, costs $e^{Ck}$ in this phase neighborhood.

For fixed sufficiently small $\beta$, $\eta\asymp N^{-2}$, and $k\le\kappa N$, (23) is bounded by

$$
M(F)\exp\!\left[\frac{Ck^2}{\beta^2}
+Ck\log(N/\beta)\right].
\tag{24}
$$

Neither (23) nor (24) contains $k^2\log N$. They are norms of specified closed normal cycles with the full exceptional kernel, rather than bounds on separate colored square activities. No uniform bound on the physical filter is inferred from the symbol $M(F)$; its existing collective signed-core calculus would still be needed when applying this estimate inside the physical integral.

## Trace and missing identification

The staircase satisfies $\sum_\alpha r_\alpha=0$. At confluence one may take $c_*=q^{-1}c_{\rm tr}$, with the common phase and the constraint on $\sum_\alpha\theta_\alpha$ chosen so that the captured-pair trace plus the spectator trace is the original real value. This removes the common scalar radial shift before imposing that trace. Hence shifting the square midpoints from equal radial moduli to (2) preserves their total core trace. Equation (11) additionally preserves each captured pair trace throughout its normal cycle. The maximum displacement of any physical slot is $O(a)$, independently of $k$, so the original source annulus of width $c\beta$ remains available when its spare-width constant exceeds the chosen staircase constant.

The general-color parametrization (19) incorporates this normalization directly. If $\mu_\alpha^0$ are the original real captured midpoints, set $p_\alpha=\exp(2\pi i\mu_\alpha^0+r_\alpha)$. Their continued midpoints are $\mu_\alpha^0+r_\alpha/(2\pi i)$; the sum of their imaginary shifts vanishes. By (20), the original core trace

$$
2\sum_\alpha\mu_\alpha^0+\sum_{\rm spectator}\xi_j=T
$$

holds identically on the entire normal cycle, with the same real $T$ and the same untouched real spectator coordinates. This is a trace-tangent complex contour, not a substitution of a complex value for the physical trace parameter.

For a closed center torus with fixed total phase, the normalized center measure has bounded mass and the pointwise bounds (14) and (23) also bound its center integral. Any signed sum of such staircase cycles with total coefficient modulus at most $\exp(Ck\log N)$ retains (24), with a changed constant. These are conditional sufficient criteria.

They do not identify the actual global current. Moving the original equal-radius center base to (2) can cross the genuine center divisors $c_\alpha/c_\beta=t/u,u/t$ and their continuation relatives. A finite base interval also acquires connecting boundary chains. Every such residue and connector must be retained before claiming an equality of currents. The isolated normal period at its original fixed center value cannot be bounded by evaluating it at the shifted center value.

The reason is visible already at $t=u=q$. The exact diagonal coefficient is

$$
\lim_{z\to1}(z-1)^2\mathcal B(z;q,q)
=-\frac{(1-q^3)^4(1-q^4)^2}{q^8(1-q)^4}\ne0.
\tag{25}
$$

Thus normal grouping within each separated square does not erase the meromorphic center dependence. Additional grouping or signed center integration is necessary to transfer the staircase estimate to the inherited completed current. No conclusion about noncancellation of the physical index or the signed remaining core follows from this contour bound.
