# A finite window in dimension suffices

The [high-dimensional example](escape.md) shows why control at each fixed cutoff can fail. We now give a **moving finite cutoff** theorem. Beyond the cutoff the only input is a coarse bound at a radius tending to zero. The precision scale in the matching argument is the product of that radius and the cutoff. Positivity removes a potential logarithmic loss.

The application to SYM is conditional. In particular the small-radius bound with power eight used below as an example has not been proved. The statement is about identifying the continuation of the strip limit. It does not require boundedness of the actual continued finite-rank functions near the bounce.

## The two tests

Use the notation of [the curl theorem](curl.md) and [the real angular expansion](signed.md#statement). Fix the coupling and take ranks tending to infinity. Use $R=L=5/6$ or the [unequal weights](resolvent.md#geometry-for-unequal-weights) with the same $R,L$ on the coupling tail. Let $U_N\to\infty$ be a dimension cutoff, including the identity below it. Consider the following two conditions.

1. The **ordinary**, possibly signed, low-energy distributions
   $$
    \sum_{\Delta<U_N,m}
     R^{\Delta-|m|}L^{|m|}c_N(\Delta,m)\delta_{(\Delta,m)}
    \tag{1}
   $$
   are bounded in the Schwartz dual. This includes the even coefficients. Only the portion below $U_N$ is tested. Equivalently for the proof one can supply the holomorphic bounds on the truncated sum described below, or use a smooth cutoff equal to one through $U_N$ and zero after $2U_N$.
2. For some $d_N\downarrow0$, and a fixed $0<\theta<\log 2$,
   $$
     \boxed{\quad d_N U_N\longrightarrow\infty,\qquad
      \sum_{\Delta\ge U_N,m}(2d_N)^\Delta |c_N(\Delta,m)|
                                      \le \exp(\theta U_N).\quad}
     \tag{2}
   $$

If both hold at each sufficiently large finite coupling, with the fixed-rank local assumptions of the curl theorem, the proposition follows. The ranks, $d_N,U_N$ and the estimates may depend on the coupling. One can bound the full unsigned sum in (2) instead. No one-point functional at the large radius $R$ on dimensions above the cutoff is needed.

For the proof let $P_N$ be the expansion of $K_N$ truncated as in (1), with the factor $\rho^{-8}$ included. Write $Z=\tau+ir$, $W=\tau-ir$. We use precisely the following consequences:

* $P_N$ is locally bounded on the lifted region $0<|Z|,|W|<L$, $|ZW|<R^2$.
* On the spatial axis, for each fixed $j\ge0$ and some fixed small $b>0$,
  $$
    |\partial_\tau^j P_N(0,r)|\le C_j |r|^{-8-j}
    \qquad(0<|r|<3b,\ \Re r>0).
    \tag{3}
  $$
* For $H_N=K_N-P_N$ and some $h_N$ with $d_N h_N\to\infty$,
  $$
    |\partial_\tau^j H_N(0,r)|\le C_j |r|^{-8-j}e^{-h_N}
    \qquad(0<|r|\le d_N,\ \Re r>0).
    \tag{4}
  $$

The first follows from the same smooth tests as [the signed theorem](signed.md#what-3-controls), now with no division by a sine. For (3) separate the identity and use a smooth cutoff to $\Delta>1/2$ on the nonidentity terms. For $|\tau|\le |r|/4$ the two moduli are between $3|r|/4$ and $5|r|/4$ and the arguments in the chosen lift are bounded. The powers of $\log|r|$ in the finitely many required seminorms are absorbed by the positive dimension margin. Now use Cauchy's formula. For (4) on that circle apply (2) and $|m|\le\Delta+4$. Apart from $C |r|^{-8}$ the bound for the tail is
$$
 (5/8)^{U_N} e^{\theta U_N}.
$$
If $\theta$ is not below $\log(8/5)$, use instead a circle of radius $\xi|r|$ with fixed $0<\xi<1$ so that $\log(2/(1+\xi))>\theta$. This gives (4) with $h_N$ a positive constant times $U_N$.

A version of (1) allowing increasing orders of cancellation uses [the resolvent contours](resolvent.md#the-test) on the truncated coefficients, **without** the sine. Keep the identity separate. One can simply use the high wedge with left edge $\max(1/2,|m|-5)$ for every nonidentity term. The same proof of compact boundedness applies, and (3) follows by the small-radius argument with positive lower bound $1/2$ on the contour. No slit-disc subtraction is needed in this version.

## Tangent circles

Put $F_N(r)=-K_N(0,r)$ for real $r>0$. By [spatial transfer](curl.md#the-transfer-spectrum-of-the-curl) it is nonnegative and nonincreasing, and
$$
 |K_N(0,r)|\le F_N(\Re r),\qquad
 |\partial_\tau^j K_N(0,r)|\le C_j(\Re r)^{-j}F_N(\Re r/2)
 \qquad(\Re r>0).
 \tag{5}
$$
These follow by $|\omega_n|\le M$ and the $1/r$ factor. Define the finite number
$$
 M_N=\max\left(1,\ \sup_{0<s\le b}s^8 F_N(s)\right).
$$
Finiteness at each rank follows already from (3)–(4) and separation away from zero. We will bound $M_N$ by itself times a small factor plus a constant.

For $0<s\le b$ take the circle $r=s(1+(1-\varepsilon)e^{i\gamma})$ with $0<\varepsilon<1/2$ so small that $\varepsilon s\le d_N/4$. The whole circle is in the right half-plane. On it (3), (5) and monotonicity give
$$
 s^8|H_N(0,r)|\le C M_N\min(1,\Re r/s)^{-8}.
$$
For $\Re r>s$ use $F_N(\Re r)\le F_N(s)$. On the arc $|\gamma-\pi|\le\min(1/4,d_N/(4s))$ one has $|r|\le d_N$ so the bound gains the factor $e^{-h_N}$ by (4). The mean of $-\log\min(1,\Re r/s)$ is bounded by an absolute constant, since $\Re r/s\ge(1+\cos\gamma)/2$ and the zero at $\pi$ is quadratic. The submean inequality for the logarithm at the center yields
$$
 s^8 |H_N(0,s)|\le C M_N\exp[-c h_N \min(1,d_N/s)] .
 \tag{6}
$$
Taking the supremum, the coefficient of $M_N$ tends to zero because $d_N h_N\to\infty$. Using (3) again gives $M_N\le C'+M_N/2$ at all large ranks. Bounding the original family by a power of $d_N^{-1}$ on the whole circle would have introduced a spurious extra logarithm in this step.

In particular $F_N(s)\le C s^{-8}$ on $(0,b]$. With this bound the same calculation for the $j$-th time derivative gives
$$
 s^{8+j}|\partial_\tau^j H_N(0,s)|
 \le C_j\exp[-c h_N\min(1,d_N/s)]\qquad(0<s\le b).
 \tag{7}
$$
The constants do not need to be uniform in $j$. All derivatives at each fixed $s$ in this interval tend to zero.

## Identification of the planar germ

Take a simultaneous subsequential holomorphic limit of $P_N$ on its lifted region and of $K_N$ on the transfer arm $\Im Z>0,\Im W<0$. The former is normal by the first bound and the latter by (5), or directly by $F_N(\min(\Im Z,-\Im W))$ and the positive transfer measure. Equation (7) identifies every $\tau$-derivative at $\tau=0$, $0<r<b$. Thus the limits agree in a neighborhood there and by uniqueness on their connected overlap with the upper and lower arguments used for transfer. No uniform estimate for $H_N$ on the second sheet was used.

This gluing also identifies the spatial integral. For real $\tau$ in a small interval about $1/8$, the finite-rank correlators and their first two time derivatives are uniformly bounded near real $r=0$. Indeed on a small fixed circle $|r|=r_0$ inside the local disc, the two transfer representations from positive and negative real $r$ give a uniform inverse power of $|\Re r|$ by $F_N(s)\le C s^{-8}$ and (5) with the time phases retained. At each rank the interior is regular by local sewing at separated Euclidean times. Multiplying by $(1+r^2/r_0^2)^l$ for a sufficiently large fixed $l$ gives the bound on $|r|\le r_0/2$ by the maximum principle. For real $r>0$ the limit is the transfer one. At infinity the second derivative kills the static mode and has the uniform exponential tail from $|\omega_n|\ge2\pi$ for $n\ne0$. The [curl integration identity](curl.md#local-setting) therefore passes to the limit and recovers the given strip derivative.

Now apply [the cross and contour argument](cross.md) to the **limiting** analytic functions, with the radius from (1) as in [the earlier geometry](rank.md#one-real-radius-and-averaged-dimension-cutoffs) or [the unequal-radius geometry](resolvent.md#geometry-for-unequal-weights). The integral uses $r^4\partial_\tau^2 K$ and its fixed factor as in [the curl argument](curl.md#back-to-the-physical-strip). By uniqueness on the overlap and integration twice this extends the full prescribed strip limit. This proves the theorem.

## Scale of the cutoff

Suppose, as an additional input, that for all sufficiently small $r>0$
$$
 \log^+\sum_{\Delta,m}r^\Delta|c_N(\Delta,m)|
   \le C_\lambda\big(1+\log(2+N)+N^2 r^\alpha\big),\qquad \alpha>0 .
 \tag{8}
$$
Then (2) holds as soon as $U_N/N^{2/(1+\alpha)}\to\infty$. For example replace $U_N$ if needed in choosing $d_N$ by $V_N=\min(U_N,N^2)$ and take
$$
 d_N=\kappa_\lambda(V_N/N^2)^{1/\alpha}
$$
for small fixed $\kappa_\lambda$, additionally reducing it to at most $V_N^{-1/2}$ to make it tend to zero. The product $U_N d_N$ still tends to infinity and (8) gives the bound in (2).

The same conclusion follows from a bound of type (8) for the **logarithm of the radial exterior norm** at radius $r$, and polynomial rank growth of the ordinary vacuum curl pair norm at any one fixed interior radius. Indeed the vacuum pair at separation $2r_*$ has coefficients $(2r_*)^\Delta F_{a,N,m}$. The exterior bra at radius $b'$ has components $(b')^\Delta B_{a,N}^{\rm th}$. Cauchy–Schwarz with $r<2r_* b'$ and a fixed ratio margin absorbs the angular multiplicity $O(1+\Delta)$, using Parseval on the vacuum pair. One may take $b'$ proportional to $r$.

If a uniform bound of this sort with $\alpha=8$ were available, cutoffs just above $N^{2/9}$ in the sense of a diverging ratio would suffice. The motivation for eight is the square of a dimension-four one-point contribution. A fixed-order light OPE statement or identification of the lowest thermal primary with the stress tensor gives **no proof** of (8) through all trace orders. Both the coarse small-scale estimate and the precise finite window need justification for the actual plasma.
