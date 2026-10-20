# Exact macroscopic rank-difference band at the balanced regulator

Date: 2026-10-20. Finite Newton inversion packages the complete physical root expansion into only $\lfloor N/5\rfloor+1$ signed terms, with no Taylor remainder. The previously established real-contour modulus bound sharply restricts the band that could supply the proposed pressure: its difference order must reach $0.166876\ldots N$, or equivalently involve physical ranks at least $0.834382\ldots N$. This is a conditional localization of the actual signed finite sum, not a lower bound or a phase calculation. Its coefficients still contain high-rank physical indices. The derivation has not received an independent review.

The exact Newton identity and its complex-regulator block estimate are proved in [finite-beta-exponential-regulator.md](finite-beta-exponential-regulator.md). The bound used here instead comes from [finite-beta-modulus-upper.md](finite-beta-modulus-upper.md), which retains every physical Fourier mode at positive regulator and is substantially sharper on the balanced real approach.

## Exact finite sum

Use the complete physical normalized index

$$
\mathcal E_n(\delta)=(t_\delta;t_\delta)_n I_n^U(\delta),
\qquad t_\delta=\zeta e^{-\delta},\qquad
\zeta=e^{2\pi i/5},\qquad \mathcal E_0=1,
\tag{1}
$$

with the benchmark source of [finite-beta-growing-jet.md](finite-beta-growing-jet.md), including its regulator dependence and resonant modes. Set

$$
N=5K+r,\quad 0\le r<5,\qquad
\delta_N=\frac{\beta}{N^2},\qquad
\beta=\frac{\pi}{\sqrt{15}}.
\tag{2}
$$

Define the rank differences and their weighted blocks by

$$
\mathcal D_m^{(r)}(\delta)
=\sum_{s=0}^m(-1)^{m-s}\binom ms
\mathcal E_{5s+r}(\delta),\qquad
\mathcal B_{N,m}=\binom Km\mathcal D_m^{(r)}(\delta_N).
\tag{3}
$$

Then

$$
\boxed{\mathcal E_N(\delta_N)=\sum_{m=0}^K\mathcal B_{N,m}.}
\tag{4}
$$

The complete-source rank-polynomial theorem also gives

$$
\operatorname{ord}_{\delta=0}\mathcal D_m^{(r)}\ge m.
\tag{5}
$$

Each term in (4) retains all of its regulator orders. In particular (4) replaces the Taylor band extending to order $N^2/\log N$ in finite-beta-growing-jet.md by an exact finite difference sum ending at $K$. Identity (5) links these two organizations but does not make their individual terms equal.

## Uniform subrank estimate

Write

$$
U_*=1.74769453472316783296\ldots.
\tag{6}
$$

The real-contour estimate in equation (20) of finite-beta-modulus-upper.md holds at every rank $n\ge1$ and every sufficiently small positive regulator:

$$
|I_n^U(\delta)|\le\frac1{n!}
\exp\!\left\{
n^2[U_*+11\delta+0.096529\delta^2]
-n\log(1-e^{-\delta})+\delta\binom n2
\right\}.
\tag{7}
$$

Apply (7) at the same regulator $\delta_N$ for all subranks $n\le N$. Since $|(t_{\delta_N};t_{\delta_N})_n|\le2^n$, $n^2\delta_N\le\beta$, and $-\log(1-e^{-\delta_N})=2\log N+O(1)$, there is a constant $C$ independent of $n,N,r$ such that

$$
\boxed{
|\mathcal E_n(\delta_N)|
\le\exp[U_*n^2+C N\log(N+1)],\qquad0\le n\le N.}
\tag{8}
$$

No source parameter is changed when varying $n$: the subrank function in (8) is evaluated at $\delta_N$, not at its own regulator $\beta/n^2$.

Consequently, using $\binom Km\le2^K$ and the sum of the absolute finite-difference weights $2^m$,

$$
\boxed{
|\mathcal B_{N,m}|
\le\exp[U_*(5m+r)^2+C' N\log(N+1)],
\qquad0\le m\le K.}
\tag{9}
$$

The cost of either binomial factor is $O(N)$ in the logarithm, and is absorbed into $C'$. This estimate concerns the complete physical block at the balanced regulator. It does not bound only its leading root coefficient.

For $0\le M\le K$, let

$$
\mathcal L_{N,M}=\sum_{m=0}^M\mathcal B_{N,m}.
\tag{10}
$$

If $M_N/N\to\rho\in[0,1/5]$, equation (9) gives

$$
\boxed{
\limsup_{N\to\infty}\frac1{N^2}\log|\mathcal L_{N,M_N}|
\le25U_*\rho^2.}
\tag{11}
$$

In particular every $o(N)$ initial block segment has nonpositive quadratic upper rate. Compared with the earlier complex-contour constant $D_\beta(h)$, the constant $U_*$ in (11) gives a useful quantitative restriction at proportional order.

## Conditional pressure localization

Suppose along a rank sequence the complete index has quadratic upper rate

$$
\limsup\frac1{N^2}\log|\mathcal E_N(\delta_N)|=P>0.
\tag{12}
$$

For any fixed

$$
0<\rho<\min\left\{\frac15,\sqrt{\frac{P}{25U_*}}\right\},
\qquad M_N=\lfloor\rho N\rfloor,
\tag{13}
$$

the exact complementary signed band

$$
\mathcal H_{N,\rho}
=\sum_{m=M_N+1}^{K}\mathcal B_{N,m}
=\mathcal E_N(\delta_N)-\mathcal L_{N,M_N}
\tag{14}
$$

satisfies

$$
\boxed{
\limsup\frac1{N^2}\log|\mathcal H_{N,\rho}|=P.}
\tag{15}
$$

Indeed (11) bounds the subtracted term strictly below $P$, so it cannot cancel the subsequence realizing the upper rate in (12). The upper bound follows from the triangle inequality applied to (14). If (12) is an actual limit, (15) is an actual limit as well.

At the proposed pressure $P_*=3\beta/2$, the threshold is

$$
\rho_*:=\sqrt{\frac{P_*}{25U_*}}
=0.1668764232440194\ldots,
\qquad
5\rho_*=0.8343821162200968\ldots.
\tag{16}
$$

Thus every fixed $\rho<\rho_*$ gives the exact pressure-carrying candidate band

$$
\boxed{\lfloor\rho N\rfloor<m\le\lfloor N/5\rfloor.}
\tag{17}
$$

Equivalently, the differences in this necessary band reach ranks $5m+r$ above $(5\rho+o(1))N$. Only $O(N)$ terms remain. If (12) holds, the triangle inequality also supplies, along a subsequence realizing its upper rate, an individual block in this band whose upper rate is at least $P$. It need not be the final block, and different blocks can have larger rates that cancel.

The finite scalar product has logarithmic modulus $O(N\log N)$ on the balanced approach, and the abelian factor is bounded above and below near the root. Hence replacing $\mathcal E_N$ by $I_N^U$ or $I_N^{SU}$ in the pressure premise preserves $P$. The same normalization applies to both partial sums in (14).

## Signed weight and remaining information

The signed weights of the retained low-rank sum can also be displayed without nested differences. For $M<K$, the alternating binomial identity gives

$$
\boxed{
\mathcal L_{N,M}
=\sum_{s=0}^M(-1)^{M-s}\binom Ks
\binom{K-s-1}{M-s}\,
\mathcal E_{5s+r}(\delta_N).}
\tag{18}
$$

To verify it, substitute (3) into (10), use $\binom Km\binom ms=\binom Ks\binom{K-s}{m-s}$, and sum

$$
\sum_{j=0}^{M-s}(-1)^j\binom{K-s}{j}
=(-1)^{M-s}\binom{K-s-1}{M-s}.
\tag{19}
$$

Thus the Newton decomposition preserves an explicit alternating dependence on the lower-rank physical functions. These functions are complex and have their own phases. Formula (18) does not create a positive cluster activity or give a lower bound.

The final block already contains $\mathcal E_N$ in its defining difference. Accordingly (4) and (17) reorganize the unknown signed sum and identify a necessary scale; they do not reduce the physical problem to independently known low-rank data. The exact finite signed-moment representation in [finite-beta-newton-moment.md](finite-beta-newton-moment.md) makes this obstruction explicit: the balanced normalized index is a compact Laplace tilt of a complex measure with bounded total mass, while its total variation retains the quadratic growth of the length coefficients. A proof of pressure still requires control of the relative phases or a signed asymptotic for the macroscopic blocks. Freezing only their leading root coefficient requires a separate uniform error estimate and cannot be inferred from (5).
