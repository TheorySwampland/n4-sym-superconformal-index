# Recovering the limit from fixed energy data under a rank remainder estimate

This note identifies a mechanism that rules out a change escaping all fixed energy windows, such as [the flat deformation](escape.md). It uses a **uniform factorial bound on the Euclidean rank remainder** and a coarse absolute sum at shrinking radius. It does not use bounds on analytically continued thermal correlation functions at nonzero fixed separation. The assumptions are substantial and have not been derived for finite-coupling SYM.

## Setup

Use $s=-\log\rho$ and the real-angle expansion of [the curl trace](signed.md#statement), including the identity,
$$
 G_N(s,\varphi)=\rho^8 K_N(\rho,\varphi)
  =\sum_{\Delta,m}c_N(\Delta,m)e^{-s\Delta+im\varphi}.
$$
Assume the fixed-rank local hypotheses of [the finite-window theorem](cutoff.md). At each fixed coupling make the following two additional assumptions for all sufficiently large integer ranks.

* For some $\alpha>3$, constants $C,s_0$ and $s\ge s_0$,
  $$
   \log^+\sum_{\Delta,m}|c_N(\Delta,m)|e^{-s\Delta}
       \le C(1+\log N+N^2e^{-\alpha s}).
   \tag{A}
  $$
* For **real** $s\ge s_0$ and $\varphi$, uniformly for $k\ge1$,
  $$
   \left|G_N(s,\varphi)-\sum_{j=0}^{k-1} N^{-2j}g_j(s,\varphi)\right|
       \le C A^{2k}(2k)!\,N^{-2k}.
   \tag{B}
  $$
  Only the values up to $k\le cN$ for a fixed $c>0$ are needed. Boundedness of $g_0$ follows by using one sufficiently large fixed rank and (A), (B).

These assumptions can be relaxed by changing exponents. In particular $\alpha=8$ is sufficient for (A). Power asymptotics in $N$ to every fixed order without the dependence on $k$ in (B) would be a different condition.

For a real $U\ge1$ define
$$
 \Phi_U(E)=\frac1{\sqrt{4\pi U}}\int_{-\infty}^U
                    e^{-(x-E)^2/(4U)}\,dx,\qquad
 G_{N,U}=\sum_{\Delta,m}\Phi_U(\Delta)c_N(\Delta,m)e^{-s\Delta+im\varphi}.
 \tag{1}
$$
The Gaussian cutoff gives an entire function of $s,\varphi$ at each rank. Under (A) and (B) the limit $G_U=\lim_{N\to\infty}G_{N,U}$ exists at every fixed $U$, including all angular modes. Moreover it is determined by the limits on **fixed bounded energy intervals** in the precise test sense below.

Here is the continuation consequence. Use one of the pairs of [fixed weights $R,L$](resolvent.md#the-test). Suppose, for a sequence $U\to\infty$ at each sufficiently large finite coupling, the family $G_U$ is locally bounded where
$$
 |\rho|<R,\qquad |\rho| e^{|\Im\varphi|}<L
 \tag{2}
$$
on the logarithmic cover, and is bounded on
$$
 \Re s\ge s_1,\qquad |\Im s|\le4,\qquad |\Im\varphi|\le1
 \tag{3}
$$
for some sufficiently large $s_1$. Then [#116](../input/problem.md) follows. In particular these tests hold if the limiting fixed-energy coefficients form an ordinary signed distribution with the real exponential weights of [the finite window](cutoff.md#the-two-tests) bounded in the Schwartz dual, with the identity separated and the same spectral support. The positive resolution furnished by this theorem is conditional on (A), (B) **and** a bound on the limiting coefficients. It is not asserted that these hold.

## Interpolation on integer ranks

Choose $B$ a sufficiently large fixed number. For order $k$ put $M=B k^2$ and let $N_j$ be the nearest integer to $M/j$, $1\le j\le k$. The nodes are distinct for $B$ large. Denote by $P_k(w;s,\varphi)$ the interpolating polynomial in $w=1/N^2$ of degree $k-1$, using the data $G_{N_j}(s,\varphi)$ at $w_j=N_j^{-2}$. Write $P_{k,U}$ for the same operation on (1).

For $|w|\le c_1 k^{-4}$ the sum of the absolute interpolation weights is $O(k^C)$, for any fixed $c_1$. Indeed in the scaled variable $M^2 w$ the nodes are $x_j^2$ where $x_j=M/N_j=j+O(j^2/M)$. For exact squares the absolute weight at zero is
$$
   \prod_{i\ne j}\frac{i^2}{|i^2-j^2|}
       =\frac{2(k!)^2}{(k-j)!(k+j)!}\le2 .
$$
Replacing $j$ by $x_j$ costs at most a polynomial. The perturbations in the difference factors have relative sizes at most $C/[B|i-j|]$, those in the sum factors at most $C/[B(i+j)]$, and in $i^2$ at most $C/(Bi)$. Take $B$ large enough that all are below $1/2$ and sum logarithms. Allowing $w\ne0$ costs at most $\prod_i(1+C_{B,c_1}/i^2)$.

All ranks used lie between $Bk-O(1)$ and $Bk^2+O(1)$. Interpolating (B) exactly through the first $k$ powers proves
$$
 P_k(w;s,\varphi)=\sum_{j<k}g_j(s,\varphi) w^j +O(e^{-a k})
 \tag{4}
$$
for real $s,\varphi$ in (B) and $|w|\le c_1 k^{-4}$ with $a>0$. This follows from $(2k)!\le(2k)^{2k}$, increasing $B$ to absorb the exponential constant. Comparing the bounds (B) at two consecutive orders and taking $N\to\infty$ at fixed order gives $|g_j|\le C A^{2j}(2j)!$ for $j\ge1$.

Consequently both differences
$$
 P_{k+1}(w)-P_k(w),\qquad
 G_N-P_k(N^{-2})\quad (k=\lfloor\sqrt N\rfloor)
 \tag{5}
$$
are $O(e^{-a' k})$ on the real ray. For the first use any fixed $c_1$ on $|w|\le c_1 k^{-4}$, increasing the preceding fixed constant to cover the next polynomial too. Each difference has an underlying radial measure of polynomially bounded variation after damping at
$$
 S_k=s_0+C_0+\frac4\alpha\log k,
 \tag{6}
$$
by (A) and the interpolation weights. Here $C_0$ can be any sufficiently large constant. In particular for real angle or any one real-angle Fourier mode the difference is $O(k^C)$ for all $\Re s\ge S_k$.

## Transferring the cancellation to energy tests

For a mode $m$ write a difference from (5) as $H(s)=\int e^{-sE}d\mu(E)$. In either quadrant based at $S_k$ with positive real direction, the real ray has harmonic measure $(2/\pi)\arctan(x/|t|)$ at $s=S_k+x+it$, $x>0$. This follows from the angular harmonic function in the quadrant. Applying the two-constants theorem with (5)–(6) gives, for $x\ge1$,
$$
 |H(S_k+x+it)|\le C k^C e^{-a'' k/(1+|t|)} .
 \tag{7}
$$
This applies uniformly in $m$. The use of the whole real ray in (B) is important.

Fix a range $\Re s\ge -C_2$, $|\Im s|,|\Im\varphi|\le C_2$, with any fixed $C_2$. For $0<\rho_*<1$ and $1\le U\le k^{\rho_*}$ we claim the corresponding differences after applying (1) are bounded by
$$
 C \exp[-c(\log k)^2] .
 \tag{8}
$$
The claim includes $s$ tending arbitrarily far to the right.

To verify it, the cutoff has inverse Laplace integral
$$
 \Phi_U(E)=\frac1{2\pi i}\int_{a-i\infty}^{a+i\infty}
                e^{v(U-E)+U v^2}\frac{dv}{v},\qquad a>0 .
$$
This follows by differentiating the upper endpoint while holding the variance fixed, using the Fourier transform of a Gaussian, and matching at minus infinity. Take $a=S_k+C_2+2$ so $\Re(s+v)\ge S_k+1$. For $|m|\le U(\log k)^2$ use (7) in the integral with $H(s+v)$. The exponential cost from the real part of the kernel and the angular multiplier is at most $\exp(C U(\log k)^2)$ per mode. For $|\Im v|\le(\log k)^3$, (7) saves $\exp[-c k/(\log k)^3]$, dominating that cost. Outside, $e^{-U(\Im v)^2}$ suffices even with the crude polynomial bound on $H$. All interchanges here follow from the damped variation bound in (6) and Gaussian decay.

For the remaining angular weights one has $E\ge |m|-4$. Sum directly using the **joint** damped variation at $S_k$ and the Gaussian upper tail $\Phi_U(E)\le\exp[-(E-U)^2/(4U)]$ for $E>U$. For $E>U(\log k)^2-4$ this beats $\exp[(S_k+C_2)E+C_2|m|]$ with a saving at least $\exp[-cU(\log k)^4]$ for large $k$. This proves (8).

For $w=0$ the first differences in (5) now telescope, giving a limit $G_U$ of $P_{k,U}(0)$ and an error smaller than every inverse power of $k$, uniformly through $U\le k^{\rho_*}$. For fixed $U$ this is also the ordinary rank limit of $G_{N,U}$. In fact for $N$ with $k=\lfloor\sqrt N\rfloor$ use the second difference in (5). To replace $N^{-2}$ by zero in $P_{k,U}$, telescope its derivative in $w$. The derivative of each difference at order $j\le k$ on $|w|\le k^{-4}$ costs at most $C j^4$ times its bound on $|w|\le 3j^{-4}$ by Cauchy's estimate. For fixed $U$ this is summable by (8), with the finitely many earlier polynomials treated directly. The replacement thus costs $O_U(N^{-2})$. This establishes ordinary convergence on the indicated complex ranges. No claim of such a rate for the individual $G_{N,U}$ at a moving $U$ is needed.

## What fixed energy data determine

For clarity one can take test functions compactly supported in energy and of Gevrey class two, meaning that their derivatives obey $\|\partial^n\phi\|_\infty\le A_0 A_1^n(n!)^2$. The ordinary limit of $\sum_\Delta c_N(\Delta,m)\phi(\Delta)$ exists at each fixed such test. Moreover for support in $[j-1,j+1]$, $j\ge1$, the prelimit and limit bounds can be taken as
$$
  A_0 \exp[C_{A_1}(1+j)\log(2+j)] .
 \tag{9}
$$
The finitely many intervals needed at the identity are included by enlarging constants.

To prove this, transfer a difference in (5) using Fourier inversion of $\phi(E)e^{(S_k+1)E}$. Its Fourier transform is bounded by
$$
 C A_0\exp[(j+1)(S_k+1)-c_{A_1}\sqrt{|t|}] .
$$
Indeed in integration by parts put derivatives only on $\phi$, using the full exponential $e^{(S_k+1-it)E}$ as the factor to integrate. Optimizing the number of derivatives gives the stated decay. Use (7) for $|t|\le k^{1/2}$ and the damped variation for larger $|t|$. The resulting bound is
$$
 C A_0\exp[C(1+j)\log(2+k)-c_{A_1} k^{1/4}].
$$
Beyond $k_0=C_{A_1}'(1+j)^6$ this is summable even after multiplying by $k^4$. At $k_0$ the crude variation at $S_{k_0}$ gives (9). For $k<k_0$ the same crude bound applies. The telescoping and derivative argument following (8), or telescoping directly at $w=N^{-2}$ up to $k=\lfloor\sqrt N\rfloor$, proves the claims.

Take a fixed translated partition of unity of this class. For example use translates of the difference of two unit-spaced smooth steps, made by integrating a normalized bump proportional to $e^{-1/(x(1-x))}$ on $(0,1)$. Its derivative bounds follow from Cauchy circles of radius a small multiple of $\min(x,1-x)$ and optimization of the resulting exponential bound. For fixed $U,s,\varphi$ multiply each piece by the test in (1). On the $j$-th window the analytic multiplier costs at most
$$
 C_{U,s,\varphi} \exp[-c j^2/U+C_{U,s,\varphi}j]
$$
in $A_0$ for large $j$, with a common $A_1$. This uses Cauchy estimates on a fixed small complex neighborhood of the window, and $|m|\le j+5$. The number of contributing modes is $O(1+j)$. By (9) this bound is summable, uniformly in rank. Thus $G_U$ is determined by the ordinary limits on fixed finite intervals. For instance if all those limits agree with the free current, $G_U$ is exactly the free Gaussian-filtered answer. The limiting functional need only be defined on the indicated compact tests in this argument.

If the limiting functional is instead known to be a weighted Schwartz distribution as in the statement, its action on (1) is precisely the one just constructed, by the same partition. The compact tests for the lifted region cost bounded seminorms with a strict exponential margin; derivatives of the Gaussian multiplier are uniformly bounded for $U\ge1$. This last estimate follows by differentiating a rescaled Gaussian distribution function. The identity can be separated and the remaining spectrum cut off smoothly below $1/2$, so the estimates include (3).

## Matching and continuation

Choose constants
$$
 \frac4{1+\alpha}<\rho_*<1,\qquad
 \frac{4-\rho_*}{\alpha}<\gamma<\rho_* .
$$
For each $U$ of the bounded sequence take $k=\lceil U^{1/\rho_*}\rceil$ and $d=k^{-\gamma}$. Write $P_k(0)$ and $P_{k,U}(0)$ with the arguments suppressed. We use the first as a signed combination of actual physical functions and the second as a local analytic approximation.

The difference between $P_{k,U}(0)$ and $G_U$ tends to zero on all the compact ranges above, including (3), by (8). At radii $|\rho|\le 2d$ with bounded angular distortion, the difference between $P_k(0)$ and $P_{k,U}(0)$ is exponentially small in $U$. More precisely, on $|\tau|\le |r|/4$, $\Re r>0$, $0<|r|\le d$, the radial terms are bounded up to a constant by $(5|r|/4)^\Delta$. The joint absolute sum damped at $2d$ costs at most
$$
 C k^C\exp(C k^4 d^\alpha)=\exp(o(U))
$$
by (A) and the rank weights. Above $\Delta=U/2$ gain $(5/8)^{U/2}$ from the radius margin, and below that threshold $1-\Phi_U(\Delta)\le e^{-U/16}$. After restoring the prefactor $\rho^{-8}$ and using a smaller Cauchy circle for time derivatives, this gives (4) of [the finite-window theorem](cutoff.md#the-two-tests) with exponent $c U$. Condition (3) supplies its bound for the approximant.

There is one difference in applying [the tangent circles](cutoff.md#tangent-circles): the rank weights defining $P_k(0)$ need not be positive. But (B) at order one gives $F_N(r)=-K_N(0,r)\le C r^{-8}$ on a fixed short real interval uniformly in rank. The spatial transfer bound for the signed combination and its derivatives therefore costs only $C_j k^C(\Re r)^{-8-j}$. The circle argument applies directly, giving for each fixed sufficiently small real $r>0$ and derivative order $j$ a difference bounded by
$$
 C_{j,r} k^C e^{-c U d/r}\ \longrightarrow\ 0 .
$$
The polynomial cost is harmless since $Ud$ grows as a strictly positive power of $k$.

For completeness the actual transfer functions have a normal limit at positive spatial separation. The common short-distance estimate just obtained for $F_N$ and the positive transfer representation bound the whole arm. Every subsequential limit agrees with $\rho^{-8}g_0$ on a small open set of **real** Euclidean configurations by (B); uniqueness identifies it. For fixed small real $r$, the signed combination $\rho^{-8}P_k(0)$ has the same limiting time derivatives at zero. Its error on a short real time interval is $O_r(e^{-a k})$ by (4), and the bound on a fixed complex neighborhood from transfer is polynomial in $k$. The two-constants theorem on the two half-discs with that real diameter, then Cauchy's formula on a smaller disc, give convergence of all those derivatives.

It follows that a normal subsequential limit of $\rho^{-8}G_U$ on (2) agrees on the transfer arm by equality of these derivatives. [The identification and spatial integration](cutoff.md#identification-of-the-planar-germ) now apply to the actual family and the limiting functions, yielding the stated common tube. The signed extrapolation never redefines the strip observable.

The conditions (A), (B) are about the true unexpanded coefficients and ordinary small real Euclidean correlators. Neither follows from the given integrated strip limit or from fixed-order rank counting. The theorem separates a possible loss through dimensions moving to infinity from the separate question of whether the fixed-energy planar data themselves give the required analytic bounds.

## Refinement to every exponent above one

One can reduce the requirement in (A) to **$\alpha>1$**. The limiting weighted Schwartz condition on fixed-energy data still suffices. If using the normality tests (2)–(3) directly, use the cutoff below in place of the Gaussian. The ordinary fixed-window convergence and bound (9) hold with any $\alpha>0$, since their proof through (7) with the original nodes did not use $\alpha>3$.

Choose
$$
 1<\gamma_0<\min(2,(1+\alpha)/2),\qquad
 \max\{2-\gamma_0,\,2\gamma_0/(1+\alpha)\}<\rho_*<1,\qquad
 2-\gamma_0<\omega<\rho_* .
$$
Use $U\asymp k^{\rho_*}$ and choose a large fixed integer $p$ so there is $\nu$ with $\rho_*/(2p)<\nu<1-\rho_*$. Replace (1) by the same spectral filter with
$$
 \Phi_U^{[p]}(E)=\frac1{2\pi i}\int_{a-i\infty}^{a+i\infty}
       \exp[v(U-E)+(-1)^{p+1}v^{2p}]\frac{dv}{v},\qquad a>0.
 \tag{10}
$$
This cutoff need not be positive. All its fixed derivatives are bounded uniformly by Fourier transformation of $e^{-t^{2p}}$ and integration once. There are positive constants such that
$$
 \left|\Phi_U^{[p]}(E)-\mathbf1_{E<U}\right|
      \le C e^{-c|E-U|^{2p/(2p-1)}} .
$$
Indeed $\Re[(-1)^{p+1}(a+it)^{2p}]\le C_p|a|^{2p}-t^{2p}/2$ for real $a,t$. Shift the real part to a sufficiently small fixed multiple of $\operatorname{sgn}(E-U)|E-U|^{1/(2p-1)}$, accounting for the pole. On a fixed complex neighborhood of the real axis the same tail estimate holds with changed constants away from $E=U$. Thus (9) and the partition-of-unity proof identify its ordinary fixed-$U$ limit from the fixed-energy tests as before.

### Shorter range of ranks

Instead of $1,\ldots,k$ use the $k$ indices
$$
 J+1,\ldots,J+k,\qquad J=\lceil k^{2-\gamma_0}\rceil ,
$$
still taking ranks nearest $Bk^2/j$. Denote the extrapolation at zero by $Y_k$. The ranks are now between $c Bk$ and $B k^{\gamma_0}$. The sum of absolute weights is at most $\exp(C k^\omega)$. To see this use the original product estimate for the full list through $J+k\le2k$, taking $B$ sufficiently large for all rounding estimates. Removing the first $J$ nodes multiplies each remaining weight by at most $(C k^2)^J$. Thus (B) still gives $\sup|Y_k-g_0|\le C e^{-ak}$ on the real domain. At the right-hand line (6) the damped variation can now cost $\exp(C k^\omega)$.

Compare $Y_k$ with the **original** $P_k(0)$. Their real difference and damped variation imply (7) with prefactor $\exp(Ck^\omega)$ instead of $C k^C$. Transfer to (10) with $1\le U\le k^{\rho_*}$. For $|m|\le 4k^{\rho_*}$ use $|\Im v|\le k^\nu$ on the inner part. In the exponent the saving $c k^{1-\nu}$ dominates
$$
 C\left(k^\omega+k^{\rho_*}\log k+(\log k)^{2p}\right).
$$
On the outer part the saving is at least $c k^{2p\nu}$, again sufficient. For larger angular weights, $E\ge|m|-4$ forces $E>2U$ for large $k$, and the tail of (10) beats $C k^\omega+C E\log k$ in the exponent. Hence the filtered difference tends to zero on all the complex ranges used for (8), faster than every inverse power of $k$. Exactly the same argument applies to consecutive original polynomials at $w=0$, so telescoping identifies the filtered $Y_k$ with the fixed-$U$ limit up to such a small error uniformly through the moving cutoff. The fixed-$U$ identification can also be read off directly from (9) applied to the original stable extrapolations. No assumption of positivity for extrapolated data has been made.

### Real-angle sector for the matching

Choose
$$
 (2\gamma_0-\rho_*)/\alpha<\gamma<\rho_*,\qquad
 1<\kappa<\rho_*/\gamma,\qquad d=k^{-\gamma}.
$$
Restoring $K_N$ is unnecessary until the matching is complete. For real $\varphi$ sufficiently close to $\pi/2$, the entire sector $|\arg\rho|\le\theta'$ is strictly within the transfer arm for a fixed $\pi/(2\kappa)<\theta'<\pi/2$. Indeed the two positive imaginary distances are $|\rho|\cos(\arg\rho\pm(\varphi-\pi/2))$. Each $G_N$ is uniformly bounded here for all sufficiently small $|\rho|$ by the real spatial bound from (B) at order one and positivity. The actual family has a holomorphic limit on this sector by normality and agreement on the real ray. Its real values are $g_0$.

The extrapolation $Y_k$ differs from that limit by $O(e^{-ak})$ on the real ray and is bounded by $\exp(C k^\omega)$ in the sector. In either half-sector the harmonic measure of the real ray stays bounded below at smaller radii and $|\arg\rho|\le\pi/(2\kappa)$. This follows by mapping a half-sector by the power $\pi/\theta'$ to a half-disc and using its harmonic measure near the vertex. Hence $Y_k$ is uniformly bounded and converges in the smaller sector despite the growing interpolation weights.

Compare with the filtered $Y_k$ on the annular sector $d<|\rho|<b$, $|\arg\rho|<\pi/(2\kappa)$, for small fixed $b$. The filtered function is bounded by its comparison with the fixed-$U$ limit and the assumed (3) for (10). On the inner arc their difference is $O(e^{-cU})$ when $k=\lceil U^{1/\rho_*}\rceil$. Indeed the absolute sum at $2d$ costs at most
$$
 \exp[C(k^\omega+\log k+k^{2\gamma_0}d^\alpha)]=\exp(o(U)).
$$
For $E\le U/2$ use (10); for $E>U/2$ use the radius margin. The harmonic measure of the inner arc at each fixed real $r\in(0,b)$ is at least $c_{r,b} d^\kappa$. A harmonic minorant is
$$
 \frac{(|\rho|/b)^{-\kappa}-(|\rho|/b)^\kappa}
      {(d/b)^{-\kappa}-(d/b)^\kappa}\cos(\kappa\arg\rho).
$$
Thus the difference tends to zero there since $U d^\kappa\to\infty$. This proves equality of the actual transfer limit and a local lifted limit on an open **real** angular and radial set. Holomorphic uniqueness and the same spatial integration complete the proof.

This refinement uses the strong remainder estimate to control a signed combination on a fixed sector before approaching the imaginary edge. Bounding that combination by the sum of its absolute weights throughout would lose the improvement.
