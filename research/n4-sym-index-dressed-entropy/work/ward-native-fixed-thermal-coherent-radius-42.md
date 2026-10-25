# Complete thermal Cauchy source bound

Date: 2026-10-25. Batch 42. Differentiated native Cauchy identities give an unconditional rank-independent bound for the complete thermal and coherent-source coefficient norm whenever $Q(1+H)(1+U)<(1-H)(1-U)$. The coherent source product is entire on this thermal domain. At every fixed thermal degree it is entire for all strict $H,U$; at thermal degree two an explicit error of order six remains after all proved positive endpoint families are retained. These analytic bounds do not prove generic coefficient positivity or the original entropy claim. The deductions below are new and await separate review.

## Exact source normalization

Retain the complete packet

$$
\mathcal F_{N,r}(q,h,u)=\frac{\mathcal S_{N,r}(q,h,u)}{(1-h)^{2r}}
$$

and its [full endpoint identity](ward-native-second-thermal-one-source-33.md#complete-endpoint-norm-reduction). Write

$$
B_{N,\lambda}=W_ND_{N,\lambda},\qquad
a=(1-H)(1-U),\qquad
\mathcal B=\frac1{(H;H)_\infty(U;U)_\infty},
\qquad 0<H,U<1.
\tag{1}
$$

The boundary is kept exactly until its established positive bound

$$
B_{N,\lambda}\ge_{\rm coeff}0,
\qquad
\|B_{N,\lambda}\|_{H,U}=B_{N,\lambda}(H,U)\le\mathcal B
\tag{2}
$$

is applied; see [the complete boundary product](ward-native-normalized-packet-conjecture-30.md#conditional-estimate). No initial bath or finite-rank endpoint is deleted from the identities.

For a source-product variable $z$, define

$$
\mathscr G_{N,m}(z;h,u)
=\sum_{r\ge0}\frac{z^r}{(r!)^2}[q^m]\mathcal F_{N,r}.
\tag{3}
$$

This is the paired coherent normalization: $z=xy$ comes from $e^{xp_1+yp_{-1}}$, after the displayed normalization of $\mathcal F$. It is distinct from a quadratic insertion $e^{z p_1p_{-1}}$, whose denominator is $r!$. The joint norm below sums absolute coefficients in $z,h,u$ at radii $R,H,U$.

## Scalar Cauchy mass

Let $n=|\lambda|$ and set

$$
F_\lambda(h,u)=\partial_{p_1}^{\,n}\mathsf H_\lambda
=\sum_{\mu\vdash n}f^\mu\,[s_\mu]\mathsf H_\lambda.
\tag{4}
$$

Here $f^\mu$ is the number of standard tableaux of shape $\mu$. Native Schur positivity makes $F_\lambda$ and all the Schur coefficients in (4) polynomials with nonnegative coefficients. This uses the same native reversal of modified Macdonald positivity as the earlier endpoint arguments; the [HHL normalization](ward-native-hhl-vertical-pair-reduction-37.md) fixes the convention.

The native Cauchy identity is

$$
\sum_\lambda\frac{\mathsf H_\lambda[X]\mathsf H_\lambda[Y]}{c_\lambda c'_\lambda}
=\exp\!\left(\sum_{k\ge1}
\frac{p_k[X]p_k[Y]}{k(1-h^k)(1-u^k)}\right).
\tag{5}
$$

Extract $p_1[X]^np_1[Y]^n$. Each polynomial on the left contributes $F_\lambda/n!$, whereas the right contributes $1/(n![(1-h)(1-u)]^n)$. Consequently

$$
\boxed{\quad
\sum_{\lambda\vdash n}\frac{F_\lambda(H,U)^2}{c_\lambda(H,U)c'_\lambda(H,U)}
=\frac{n!}{a^n}.
\quad}
\tag{6}
$$

All summands in this positive-real identity are nonnegative. It therefore bounds every subset of endpoints, including the finite-rank subset. Summing (6) before estimating the individual $F_\lambda$ is essential: the crude individual bound $F_\lambda\le n!$ would retain an unnecessary second factorial.

## Complete second thermal estimate

Put $n=r+2$ and use the exact degree-two vector

$$
\partial_{p_1}^{\,r}\mathsf H_\lambda=A_\lambda s_2+B_\lambda s_{11},
\qquad F_\lambda=A_\lambda+B_\lambda.
$$

Both $A_\lambda$ and $B_\lambda$ have nonnegative coefficients. The complete endpoint kernel is

$$
\mathcal Q_\lambda
=\frac{(1+hu)(A_\lambda^2+B_\lambda^2)-2(h+u)A_\lambda B_\lambda}
{c_\lambda c'_\lambda/[(1-h)(1-u)]}.
\tag{7}
$$

The reciprocal denominator in (7) is coefficientwise positive: one removable-corner factor $1-h$ and one factor $1-u$ have been canceled from the hook product. At the positive radii,

$$
\begin{aligned}
\|\mathcal Q_\lambda\|_{H,U}
&\le\frac{a}{c_\lambda c'_\lambda}
\bigl[(1+HU)(A_\lambda^2+B_\lambda^2)+2(H+U)A_\lambda B_\lambda\bigr]\\
&\le\frac{a(1+HU)F_\lambda^2}{c_\lambda c'_\lambda},
\end{aligned}
\tag{8}
$$

where all quantities on the right are evaluated at $(H,U)$. The second inequality uses $H+U\le1+HU$. Combining the exact endpoint formula, (2), and (6) proves, for every $N\ge1$ and $r\ge0$,

$$
\boxed{\quad
\|[q^2]\mathcal F_{N,r}\|_{H,U}
\le\mathcal B(1+HU)\frac{(r+2)!}{a^{r+1}}.
\quad}
\tag{9}
$$

The same bound holds for the sum over any endpoint subset. Define $t=R/a$. Since

$$
\sum_{r\ge0}\frac{(r+2)!}{(r!)^2}t^r
=e^t(t^2+4t+2),
$$

equation (9) gives the entire, rank-independent coherent estimate

$$
\boxed{\quad
\|\mathscr G_{N,2}\|_{R,H,U}
\le\frac{\mathcal B(1+HU)}a\,e^t(t^2+4t+2)
\qquad(0\le R<\infty).
\quad}
\tag{10}
$$

The original unnormalized coherent source, with $\mathcal S_{N,r}$ in (3), satisfies the same bound with $R$ replaced by $R(1+H)^2$, because multiplication by $(1-h)^{2r}$ has norm $(1+H)^{2r}$. Thus its paired coherent product is also entire with a rank-independent bound on every compact source disk.

For comparison, the quadratic insertion with coefficient $[q^2]\mathcal F_{N,r}/r!$ is bounded on the explicit rank-independent disk $R<a$ by

$$
\sum_{r\ge0}\frac{R^r}{r!}\|[q^2]\mathcal F_{N,r}\|_{H,U}
\le\frac{2\mathcal B(1+HU)}{a(1-R/a)^3}.
\tag{11}
$$

## Positive sector and unresolved remainder

Let $\mathcal P$ consist of the proved positive endpoint families: all hooks, all partitions with at most two rows or at most two columns, the families $(a,2,1)$ and $(a,3,1)$, and their transposes. The results are recorded in [the hook cone](ward-native-arbitrary-hook-positive-cone-38.md), [the all-two-row cone](ward-native-all-two-row-positive-cone-40.md), [the augmented-hook cone](ward-native-augmented-hook-cone-37.md), and [the three-row augmented-family cone](ward-native-three-row-a31-cone-41.md). Any further established positive family may be added to $\mathcal P$ without changing the argument.

Split (3), at $m=2$, using the exact endpoint summand $B_{N,\lambda}\mathcal Q_\lambda$:

$$
\mathscr G_{N,2}=\mathscr G^{\mathcal P}_{N,2}+\mathscr R_{N,2},
\qquad \mathscr G^{\mathcal P}_{N,2}\ge_{\rm coeff}0.
\tag{12}
$$

The known families exhaust partitions of size at most seven. Therefore $\mathscr R_{N,2}$ has no source coefficient of degree $r\le5$. It is identically zero for $N\le2$. At every other rank, (8) yields the more precise endpoint-subset bound

$$
\begin{aligned}
\|\mathscr R_{N,2}\|_{R,H,U}
\le{}&\mathcal B a(1+HU)
\sum_{r\ge6}\frac{R^r}{(r!)^2}
\sum_{\substack{\lambda\vdash r+2,\ \ell(\lambda)\le N\\\lambda\notin\mathcal P}}
\frac{F_\lambda(H,U)^2}{c_\lambda(H,U)c'_\lambda(H,U)}\\
\le{}&\frac{\mathcal B(1+HU)}a\,\mathcal T_6(t),
\end{aligned}
\tag{13}
$$

where

$$
\mathcal T_6(t)=\sum_{r\ge6}\frac{(r+1)(r+2)}{r!}t^r
=t^2E_4(t)+4tE_5(t)+2E_6(t),
\qquad
E_k(t)=e^t-\sum_{j=0}^{k-1}\frac{t^j}{j!}.
\tag{14}
$$

The inequality $E_k(t)\le t^ke^t/k!$ gives the explicit error

$$
\boxed{\quad
\|\mathscr R_{N,2}\|_{R,H,U}
\le\frac{7\mathcal B(1+HU)}{90a}\,t^6e^t.
\quad}
\tag{15}
$$

There is a smaller bound for the actual negative coefficient mass. For a real-coefficient series $G$, denote its evaluated negative part by $\operatorname{Neg}_{R,H,U}(G)$. In (7), the only subtracted positive series is $2(h+u)A_\lambda B_\lambda/D_\lambda$. Since $A_\lambda B_\lambda\le F_\lambda^2/4$ at the positive radii, its norm is at most

$$
\frac{a(H+U)F_\lambda^2}{2c_\lambda c'_\lambda}.
$$

Positive endpoint contributions cannot increase the negative part of the total. Applying this only to the unresolved endpoint set in (13) gives

$$
\boxed{\quad
\operatorname{Neg}_{R,H,U}(\mathscr G_{N,2})
\le\frac{\mathcal B(H+U)}{2a}\,\mathcal T_6(t)
\le\frac{7\mathcal B(H+U)}{180a}\,t^6e^t.
\quad}
\tag{16}
$$

These estimates retain every unresolved endpoint through its original boundary and hook factors before the positive Cauchy majorant is applied. They quantify proximity to the established positive sector; they do not assert that any negative coefficient exists.

## Every fixed thermal degree

The same Cauchy mass proves an entire-source bound for arbitrary fixed $m$. Put $n=m+r$ and $V_\lambda=\partial_{p_1}^{\,r}\mathsf H_\lambda$, a homogeneous symmetric function of degree $m$. Its Schur dimension mass is exactly $F_\lambda$:

$$
\sum_{\alpha\vdash m}f^\alpha[s_\alpha]V_\lambda
=\partial_{p_1}^{\,m}V_\lambda=F_\lambda.
\tag{17}
$$

Frobenius expansion and $|\chi^\alpha(\rho)|\le f^\alpha$ imply

$$
\bigl\|[p_\rho]V_\lambda\bigr\|_{H,U}
\le\frac{F_\lambda(H,U)}{z_\rho}
\qquad(\rho\vdash m).
\tag{18}
$$

The absolute coefficient norm of the star-pairing factor for a part $k$ is $(1+H^k)(1+U^k)$. Hence

$$
\|\langle V_\lambda,V_\lambda\rangle_*\|_{H,U}
\le F_\lambda(H,U)^2 K_m(H,U),
\tag{19}
$$

where the cycle-index formula gives

$$
\begin{aligned}
K_m(H,U)
&=\sum_{\rho\vdash m}\frac1{z_\rho}
\prod_{k\in\rho}(1+H^k)(1+U^k)\\
&=[v^m]\frac1{(1-v)(1-Hv)(1-Uv)(1-HUv)}
\le\binom{m+3}{3}.
\end{aligned}
\tag{20}
$$

The complete endpoint formula, (2), (6), and (19) now prove

$$
\boxed{\quad
\|[q^m]\mathcal F_{N,r}\|_{H,U}
\le\mathcal B K_m(H,U)\frac{(m+r)!}{a^{m+r}}.
\quad}
\tag{21}
$$

Again, (21) is valid for every endpoint subset, so no cancellation between distinct endpoints is required for this bound. Let

$$
L_m(-t)=\sum_{j=0}^m\binom mj\frac{t^j}{j!}.
$$

The elementary exponential generating identity

$$
\sum_{r\ge0}\frac{(m+r)!}{(r!)^2}t^r=m!e^tL_m(-t)
$$

then gives

$$
\boxed{\quad
\|\mathscr G_{N,m}\|_{R,H,U}
\le\mathcal B K_m(H,U)a^{-m}m!e^{R/a}L_m(-R/a)
\qquad(0\le R<\infty).
\quad}
\tag{22}
$$

Equation (10) is sharper at $m=2$ because it uses the exact degree-two kernel and its canceled corner factors.

## Complete thermal sum

The factorial $m!$ in (22) is avoidable when summing all thermal degrees: retain the Hall norm of $V_\lambda$ instead of replacing its Schur coefficients by their dimension-weighted sum.

Set

$$
D=(1+H)(1+U),\qquad
\gamma_j=\frac1{(1-H^j)(1-U^j)},\qquad
\mathcal P(v)=\prod_{j\ge1}(1-v^j)^{-1}.
\tag{23}
$$

For $\mu,\nu\vdash m$, Frobenius expansion gives

$$
\|\langle s_\mu,s_\nu\rangle_*\|_{H,U}
\le\sum_{\rho\vdash m}\frac{|\chi^\mu(\rho)\chi^\nu(\rho)|}{z_\rho}
\prod_{j\in\rho}(1+H^j)(1+U^j)
\le D^m.
\tag{24}
$$

Indeed, $1+H^j\le(1+H)^j$ and likewise for $U$. Cauchy--Schwarz and symmetric-group character orthogonality give

$$
\sum_{\rho\vdash m}\frac{|\chi^\mu(\rho)\chi^\nu(\rho)|}{z_\rho}\le1.
$$

Write $V_\lambda=\sum_{\mu\vdash m}v_{\lambda\mu}(h,u)s_\mu$. All $v_{\lambda\mu}$ are coefficientwise nonnegative. If $p(m)$ is the number of partitions of $m$, (24) implies

$$
\|\langle V_\lambda,V_\lambda\rangle_*\|_{H,U}
\le D^m\left(\sum_\mu v_{\lambda\mu}(H,U)\right)^2
\le D^m p(m)\sum_\mu v_{\lambda\mu}(H,U)^2.
\tag{25}
$$

The last sum is the ordinary Hall norm squared, not the signed star norm. Define its complete Cauchy sum by

$$
T_{m,r}
=\sum_{\lambda\vdash m+r}
\frac{\sum_{\mu\vdash m}v_{\lambda\mu}(H,U)^2}
{c_\lambda(H,U)c'_\lambda(H,U)}.
\tag{26}
$$

Apply $\partial_{p_1[X]}^r\partial_{p_1[Y]}^r$ to (5) and take the ordinary Hall contraction in residual degree $m$. For a residual power-sum partition $\sigma\vdash m$ with $k=m_1(\sigma)$, the original partition is $\sigma\cup1^r$. Its derivative and Hall factors combine exactly to

$$
\left(\frac{(k+r)!}{k!}\right)^2
\frac{z_\sigma}{z_{\sigma\cup1^r}}
=\frac{(k+r)!}{k!}.
$$

Consequently

$$
T_{m,r}
=\sum_{\substack{k,m_2,m_3,\ldots\ge0\\k+\sum_{j\ge2}jm_j=m}}
\frac{(k+r)!}{k!}\gamma_1^{k+r}\prod_{j\ge2}\gamma_j^{m_j}.
\tag{27}
$$

For $0\le\tau<a$, summing these positive quantities gives

$$
\begin{aligned}
\sum_{m\ge0}T_{m,r}\tau^m
&=\frac{r!\gamma_1^r}{(1-\gamma_1\tau)^{r+1}}
\prod_{j\ge2}(1-\gamma_j\tau^j)^{-1}\\
&=\frac{r!}{(a-\tau)^r}\,\mathcal Z(\tau),
\qquad
\mathcal Z(\tau)=\prod_{j\ge1}(1-\gamma_j\tau^j)^{-1}.
\end{aligned}
\tag{28}
$$

The product converges because $\gamma_j\le a^{-j}$, so

$$
\mathcal Z(\tau)\le\mathcal P(\tau/a)<\infty.
\tag{29}
$$

Now suppose

$$
QD<\tau<a.
\tag{30}
$$

The elementary coefficient bound $p(m)(QD/\tau)^m\le\mathcal P(QD/\tau)$ absorbs the partition count in (25). Combining the full endpoint identity with (2), (25), and (28) proves

$$
\boxed{\quad
\|\mathcal F_{N,r}\|_{Q,H,U}
\le\mathcal B\,\mathcal P(QD/\tau)\,\mathcal Z(\tau)
\frac{r!}{(a-\tau)^r}.
\quad}
\tag{31}
$$

This is an absolute-coefficient bound on the complete thermal packet at every source degree. It uses no positivity claim for the star pairing or for an individual endpoint kernel.

Define the full paired coherent series

$$
\mathscr G_N(q,z;h,u)=\sum_{r\ge0}\frac{z^r}{(r!)^2}\mathcal F_{N,r}(q,h,u).
$$

Then (31) gives

$$
\boxed{\quad
\|\mathscr G_N\|_{Q,R,H,U}
\le\mathcal B\,\mathcal P(QD/\tau)\,\mathcal Z(\tau)
\exp\!\left(\frac{R}{a-\tau}\right)
\qquad(0\le R<\infty).
\quad}
\tag{32}
$$

For an explicit choice, put $\rho=\sqrt{QD/a}<1$ and $\tau=a\rho$. Equations (29)--(32) yield

$$
\boxed{\quad
\|\mathscr G_N\|_{Q,R,H,U}
\le\mathcal B\,\mathcal P(\rho)^2
\exp\!\left(\frac{R}{a(1-\rho)}\right),
\qquad
\rho=\sqrt{\frac{Q(1+H)(1+U)}{(1-H)(1-U)}}<1.
\quad}
\tag{33}
$$

At $Q=0$, the same formula holds with $\rho=0$, directly from (28). For the original packet $\mathcal S_{N,r}$, replace $R$ by $R(1+H)^2$ in (32)--(33). The quadratic source with normalization $z^r/r!$ is bounded instead by

$$
\frac{\mathcal B\mathcal P(QD/\tau)\mathcal Z(\tau)}{1-R/(a-\tau)}
\qquad\text{when }R<a-\tau.
\tag{34}
$$

All passages to infinite sums can be made after imposing finite cutoffs in $m,r$. Equations (24)--(31) first dominate those finite coefficient sums by positive quantities. The convergent product and exponential in (32) then allow the cutoffs to increase. Thus no conditionally convergent signed endpoint or thermal series is rearranged before a majorant is established.

## Scope

The rank dependence is completely absent from (10), (15), (16), (22), and (33). The coherent source is unbounded and the fugacity coefficient norm is untruncated. All constants remain explicit, with the full-packet source scale governed by $[a(1-\rho)]^{-1}$.

The fixed-layer estimate (22) holds for all strict $H,U$; its factorial dependence on $m$ alone cannot be thermally summed. The separate Hall-norm argument proves the full thermal bound only in the explicit sufficient domain $Q<(1-H)(1-U)/[(1+H)(1+U)]$. This domain does not approach $Q=H=U=1$. No optimal-domain claim, generic positivity theorem, physical entropy constant, or coefficient lower bound follows from it. The result is a complete source estimate on a specified thermal domain, together with a stronger fixed-layer statement and a quantified remainder around the known positive second-thermal sector.

The [physical-scope calculation](ward-native-cauchy-physical-scope-42.md) records the actual substitution $(q,h,u)=(t,tuw,u)$, the restored raw source scale $(1+H)^2/[a(1-\rho)]$, and the failure of the sufficient domain at the prescribed corner: its defining ratio is asymptotic to $8\theta^{\kappa+1}/c$. Here $q$ grades bath partition size, not rank, so choosing it arbitrarily small does not give a rank-coefficient extraction at the physical baseline. The polynomial source scale at an altered small bath radius is not a pressure estimate at the required physical radius.
