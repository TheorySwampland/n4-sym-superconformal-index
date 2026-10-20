# Scalar root derivative and uniform field window

Date: 2026-10-20. The scalar conditional function admits a uniform root-collapse estimate on a growing logarithmic field window. Its regulator derivatives have an exact polynomial dependence on the rank and a nonzero large-field asymptotic. These results locate a specific obstruction to a root expansion: every fixed Taylor truncation has zero quadratic pressure on the balanced scale, although its highest retained term grows exponentially in $N$. A quadratic pressure, if present, must involve regulator orders growing with $N$ or the Taylor remainder.

The estimates in this note concern the scalar one-mode slice. They do not control the full higher-mode average in [finite-beta-conditional-gap.md](finite-beta-conditional-gap.md), nor do they evaluate the scalar function itself at a macroscopic field $w\asymp N^2$. The new derivations have not received an independent review.

## Convention

Write the normalized scalar conditional function as

$$
F_N(w;q):=(q;q)_N\int_{U(N)}
\exp\!\left[
\sum_{m\ge1}\frac{q^m}{m}|P_m|^2+aP_1+bP_{-1}
\right]dH_N,
\qquad w=ab,
\tag{1}
$$

where $|q|<1$ initially. Set $F_0=1$. Its field expansion is

$$
F_N(w;q)=\sum_{k\ge0}\frac{w^k}{(k!)^2}M_{N,k}(q),
\qquad
M_{N,k}(q)=(q;q)_N\int |P_1|^{2k}
e^{\sum_{m\ge1}q^m|P_m|^2/m}\,dH_N.
\tag{2}
$$

For the fifth-root benchmark,

$$
\zeta=e^{2\pi i/5},\qquad q=\zeta e^{-\delta},
\qquad \delta_N=\frac\beta{N^2},\qquad
\beta=\frac\pi{\sqrt{15}}.
\tag{3}
$$

The rank-polynomial statement below also holds for any primitive root $\zeta$ of order $d>1$. In that statement $N=dK$. All root derivatives are taken at fixed $N,w$ before their large-$N$ behavior is considered.

## Positive falling-factorial expansion

Use $[r]_q=(1-q^r)/(1-q)$, $[r]_q!=\prod_{s=1}^r[s]_q$, and the finite Hall--Littlewood norm from [gaussian-fredholm.md](gaussian-fredholm.md). Expand

$$
p_1^k=\sum_{\lambda\vdash k}A_\lambda(q)P_\lambda.
\tag{4}
$$

The one-box Pieri rule in this normalization is

$$
p_1P_\lambda
=\sum_{\mu:\,\mu/\lambda\text{ is one box}}
[m_r(\mu)]_q P_\mu,
\tag{5}
$$

where the added box changes a part of size $r-1$ into a part of size $r$; a newly created part has $r=1$. This is the ordinary Hall--Littlewood Pieri rule, with $p_1=P_{(1)}$; see [Macdonald, Chapter III, §5](https://math.berkeley.edu/~corteel/MATH249/macdonald.pdf).

There is a useful positive factorization stronger than positivity of $A_\lambda$ alone:

$$
A_\lambda(q)=\left(\prod_{r\ge1}[m_r(\lambda)]_q!\right)B_\lambda(q),
\qquad B_\lambda(q)\in\mathbb N[q].
\tag{6}
$$

Here $B_\varnothing=1$. To prove (6), let $\mu\downarrow r$ mean the partition obtained by reducing one part of size $r$ by one, deleting that part if $r=1$. Applying (5) and dividing out the indicated multiplicity factorial gives the recursion

$$
B_\mu(q)=
\mathbf1_{m_1(\mu)>0}B_{\mu\downarrow1}(q)
+\sum_{\substack{r\ge2\\m_r(\mu)>0}}
[m_{r-1}(\mu)+1]_q B_{\mu\downarrow r}(q).
\tag{7}
$$

For $r\ge2$, the factorial ratio cancels $[m_r(\mu)]_q$ from the Pieri coefficient and leaves $[m_{r-1}(\mu)+1]_q$. For $r=1$, it cancels completely. Every coefficient in (7) is a polynomial with nonnegative integer coefficients, proving the factorization inductively.

The normalized finite Hall--Littlewood norm is

$$
\langle P_\lambda,P_\mu\rangle_{N,q}
=\delta_{\lambda\mu}
\frac{[N]_q!}{[N-\ell(\lambda)]_q!
\prod_{r\ge1}[m_r(\lambda)]_q!}.
\tag{8}
$$

It holds first for real $0<q<1$, and the resulting moment identities continue holomorphically. Combining (4), (6), and (8) gives the exact finite expansion

$$
\boxed{
M_{N,k}(q)=\sum_{\ell=0}^{\min(k,N)}
[N]_q^{\underline\ell}\,C_{k,\ell}(q),
\qquad
C_{k,\ell}(q)=
\sum_{\substack{\lambda\vdash k\\\ell(\lambda)=\ell}}
B_\lambda(q)^2\prod_{r\ge1}[m_r(\lambda)]_q!
\in\mathbb N[q],}
\tag{9}
$$

where $[N]_q^{\underline\ell}=\prod_{s=0}^{\ell-1}[N-s]_q$ and $C_{0,0}=1$. In particular $M_{N,k}\in\mathbb N[q]$, and for $k>0$ it is divisible by $[N]_q$ with a quotient in $\mathbb N[q]$.

Define the entire field coefficient

$$
c_\ell(w;q)=\sum_{k\ge\ell}
C_{k,\ell}(q)\frac{w^k}{(k!)^2},
\qquad c_0=1.
\tag{10}
$$

At $q=1$, the normalized scalar moment is the moment of a sum of $N$ independent uniform circle variables. This also follows directly from (8): $P_\lambda(\cdot;1)=m_\lambda$ and the norm is the number of distinct permutations of the exponent multiset. Consequently

$$
F_N(w;1)=I_0(2\sqrt w)^N.
\tag{11}
$$

Expanding the right side in the ordinary falling-factorial basis and comparing (9), coefficientwise in $w$, proves

$$
c_\ell(w;1)=\frac{(I_0(2\sqrt w)-1)^\ell}{\ell!}.
\tag{12}
$$

The expression $I_0(2\sqrt w)=\sum_{k\ge0}w^k/(k!)^2$ is entire and independent of the square-root branch. Positivity in (9) therefore supplies normal convergence of (10), for $|q|\le1$ and compact $w$, and the bound

$$
\boxed{
|c_\ell(w;q)|\le
\frac{(I_0(2\sqrt{|w|})-1)^\ell}{\ell!},
\qquad
F_N(w;q)=\sum_{\ell=0}^N
[N]_q^{\underline\ell}c_\ell(w;q).}
\tag{13}
$$

Thus the boundary values used here are entire field functions, rather than merely coefficientwise formal values. The expansion also gives $|M_{N,k}(q)|\le M_{N,k}(1)\le N^{2k}$ on $|q|\le1$.

## Uniform logarithmic field window

Assume $5\mid N$, $q=\zeta e^{-\delta}$, and $0<N\delta\le2$. In a falling product of length $\ell$, precisely $\lceil\ell/5\rceil$ of the integers $N,N-1,\ldots,N-\ell+1$ are multiples of five. At each such integer $n$,

$$
|1-q^n|=1-e^{-n\delta}\le N\delta.
$$

For every other factor, $|1-q^n|\le2$. Hence, with $\varepsilon=N\delta/2\le1$,

$$
\left|[N]_q^{\underline\ell}\right|
\le\left(\frac2{|1-q|}\right)^\ell
\varepsilon^{\lceil\ell/5\rceil}
\le\left[\frac2{|1-q|}\varepsilon^{1/5}\right]^\ell.
\tag{14}
$$

Substitution into (13) proves the uniform finite-rank bound

$$
\boxed{
|F_N(w;\zeta e^{-\delta})-1|
\le
\exp\!\left[
\frac2{|1-\zeta e^{-\delta}|}
\left(\frac{N\delta}{2}\right)^{1/5}
\bigl(I_0(2\sqrt{|w|})-1\bigr)
\right]-1.}
\tag{15}
$$

No Taylor truncation in $w$ or $\delta$ occurs in this estimate. Keeping the first bound in (14) instead gives the slightly sharper finite sum with $\varepsilon^{\lceil\ell/5\rceil}$.

On the balanced approach, for every fixed $0<\epsilon<1/10$,

$$
\boxed{
\sup_{\sqrt{|w|}\le(1/10-\epsilon)\log N}
|F_N(w;\zeta e^{-\beta/N^2})-1|
=O_\epsilon(N^{-2\epsilon}),
\qquad N\longrightarrow\infty,\quad5\mid N.}
\tag{16}
$$

Indeed, $I_0(2s)\le e^{2s}$ for $s\ge0$, while $|1-q|$ stays bounded below. The exponent on the right of (15) is at most a constant times $N^{-1/5}N^{1/5-2\epsilon}$. This proves a simultaneous root-collapse regime with a field growing with rank. It does not cover the macroscopic field in the retained Gaussian annulus, where $\sqrt{|w|}$ is of order $N$.

## Exact rank polynomial for every fixed derivative

Let $\zeta$ now be primitive of order $d>1$ and define

$$
J_j(K,w):=
\left.\partial_\delta^jF_{dK}(w;\zeta e^{-\delta})\right|_{\delta=0},
\qquad j\ge1.
\tag{17}
$$

Then $J_j(K,w)$ is a polynomial in $K$ of degree at most $j$, with entire coefficients in $w$, and $J_j(0,w)=0$.

To prove this, use the Hall--Littlewood Cauchy specialization from equation (30) of [finite-beta-conditional-gap.md](finite-beta-conditional-gap.md). All rank dependence in a term of length $\ell$ is carried by

$$
A_{dK,\ell}(\delta)
=\prod_{s=0}^{\ell-1}
\left(1-\zeta^{-s}e^{-\delta(dK-s)}\right).
\tag{18}
$$

If $\ell>dj$, this has at least $j+1$ zero factors at $\delta=0$, so that term contributes nothing to $J_j$. For $\ell\le dj$, every coefficient of $\delta^r$ in (18) is polynomial in $K$ of degree at most $r$. The other Hall--Littlewood factors, including their regulator derivatives, are independent of $K$.

One may use this same length cutoff $dj$ for all integer $K\ge0$: an artificially included term with $\ell>dK$ contains $1-q^0$ and vanishes identically. Thus the polynomial conclusion holds also at $K<j$. The argument is finite at each field degree; the fixed-rank ordered contour in [finite-beta-oriented-contour.md](finite-beta-oriented-contour.md) supplies the holomorphic root extension and promotes it to an entire identity in $w$.

Newton interpolation consequently gives the exact formula

$$
\boxed{
J_j(K,w)=
\sum_{r=1}^j\binom Kr
\sum_{s=0}^r(-1)^{r-s}\binom rsJ_j(s,w).}
\tag{19}
$$

In particular,

$$
\boxed{J_1(K,w)=KJ_1(1,w).}
\tag{20}
$$

For $K\ge j$, another useful form is

$$
J_j(K,w)=\binom Kj
\left[
J_j(j,w)+
\sum_{s=1}^{j-1}(-1)^{j-s}\binom js
\frac{K-j}{K-s}J_j(s,w)
\right].
\tag{21}
$$

The coefficients inside the bracket are bounded uniformly over $K\ge j$. A fixed regulator derivative at arbitrarily large rank is therefore determined by finitely many ranks no larger than $dj$.

## Root boundary as a distribution

The singular scalar-root locus must be controlled to extract a large-field asymptotic for these derivatives. The oriented formula supplies this control without estimating an absolute value of the unregularized symmetric density.

At rank $n$, use

$$
\mathcal A_q(u)=\prod_{i<k}
\frac{1-u_i/u_k}{1-qu_i/u_k},
\qquad
F_n(z^2;q)=\int_{\mathbb T^n}
\mathcal A_q(u)
e^{z\sum_i(u_i+u_i^{-1})}\prod_i\frac{du_i}{2\pi i u_i}
\quad(|q|<1).
\tag{22}
$$

The one-edge expansion is

$$
\frac{1-x}{1-qx}=1+(q-1)\sum_{m\ge1}q^{m-1}x^m.
\tag{23}
$$

Assign its nonnegative integer exponent $m_{ik}$ to the edge $i\to k$, $i<k$. Let $b_i$ be the resulting exponent at vertex $i$, and let $T=\sum_{i<k}m_{ik}$. Acyclicity gives

$$
T\le\sum_{i<k}(k-i)m_{ik}
=-\sum_i i b_i
\le\frac{n-1}{2}\sum_i|b_i|,
\qquad \sum_i b_i=0.
\tag{24}
$$

For a prescribed $\mathbf b$, there are at most polynomially many such flows, since every edge variable is bounded by the right side of (24). A fixed radial derivative of the coefficient in (23) adds only a polynomial in $T$. Therefore every fixed radial derivative of $\mathcal A_{\zeta e^{-\delta}}$ has Fourier coefficients bounded by a polynomial in $\sum_i|b_i|$, uniformly as $\delta\downarrow0$.

It follows that these derivatives converge to distributions of finite order on the torus. Pairing with the smooth source in (22) agrees with the root derivatives defined by the ordered contour. Their only possible singularities occur on the scalar-pole hyperplanes. In a neighborhood of the identity $u_1=\cdots=u_n=1$, every denominator is nonzero because $\zeta\ne1$.

This distribution statement is also a global field bound. At fixed $n$ and derivative order, testing against the source costs at most a polynomial in $|z|$ times $e^{2n|\operatorname{Re}z|}$. If the test function is supported away from a fixed identity neighborhood and $\operatorname{Re}z>0$, then $\sum_i\cos\theta_i\le n-c$ there, for some $c>0$. Its contribution is bounded by

$$
C(1+|z|)^M e^{2(n-c)\operatorname{Re}z}.
\tag{25}
$$

Thus the singular locus outside the identity neighborhood is exponentially smaller in any closed subsector of the right half-plane. This is a statement about the oriented boundary distribution; it does not assert absolute integrability of the symmetric scalar-root density.

## Sharp large-field derivative

Define

$$
C_n:=\frac{\prod_{r=1}^{n-1}r!}
{2^{n^2/2}(2\pi)^{n/2}}.
\tag{26}
$$

For each fixed $j\ge1$, as $z=\sqrt w\to\infty$ in any closed subsector $|\arg z|\le\pi/2-\epsilon$, one has, uniformly over integers $K\ge j$,

$$
\boxed{
J_j(K,z^2)=
\binom Kj d^{2j}(j!)^2C_{dj}
(1-\zeta)^{-(dj)^2}
e^{2djz}z^{-(dj)^2/2}
\left(1+O_{j,\epsilon}(z^{-1})\right).}
\tag{27}
$$

The branch of the fractional power of $z$ is the one analytic in the right half-plane.

Here is the derivation. At rank $n=dj$,

$$
(q;q)_{dj}=d^{2j}j!\,\delta^j+O(\delta^{j+1}).
\tag{28}
$$

The resonant factors contribute $\prod_{r=1}^j(dr\delta)=d^j j!\delta^j$, and the nonresonant factors contribute $\bigl(\prod_{r=1}^{d-1}(1-\zeta^r)\bigr)^j=d^j$. Symmetrization of (22), in the smooth identity neighborhood, gives the ordinary scalar density

$$
\frac{(q;q)_n}{n!(1-q)^n}
\prod_{i<k}
\frac{(1-u_i/u_k)(1-u_k/u_i)}
{(1-qu_i/u_k)(1-qu_k/u_i)}.
\tag{29}
$$

All derivatives of $(q;q)_n$ below order $j$ vanish at the root. Its $j$-th derivative is $d^{2j}(j!)^2$. Writing $u_i=e^{i\theta_i}$, the leading local density is therefore

$$
\frac{d^{2j}(j!)^2}{n!(1-\zeta)^{n^2}}
\prod_{i<k}(\theta_i-\theta_k)^2.
\tag{30}
$$

The source has expansion

$$
2z\sum_i\cos\theta_i
=2nz-z\sum_i\theta_i^2+O\!\left(z\sum_i\theta_i^4\right).
\tag{31}
$$

The Gaussian Vandermonde integral, including the normalized angular measure and $1/n!$, is

$$
\frac1{n!(2\pi)^n}
\int_{\mathbb R^n}
e^{-z\sum_i\theta_i^2}
\prod_{i<k}(\theta_i-\theta_k)^2\,d^n\theta
=C_nz^{-n^2/2}.
\tag{32}
$$

The even analytic local expansion gives relative error $O(z^{-1})$, uniformly in the indicated sector. Equation (25) controls the complementary region. This proves (27) at $K=j$.

For general $K\ge j$, use (21). At every lower rank $ds<dj$, the finite-order distribution bound has exponential type at most $2ds$. Such terms are exponentially smaller than the rank-$dj$ contribution, and their coefficients divided by $\binom Kj$ are uniformly bounded. This proves the stated uniformity in $K$.

At the fifth root, $C_5=9/(1024\pi^{5/2})$. Equations (20) and (27) give the explicit first derivative

$$
\boxed{
\left.\partial_\delta F_N(w;\zeta e^{-\delta})\right|_{\delta=0}
=\frac{45N}{1024\pi^{5/2}}
(1-\zeta)^{-25}
e^{10\sqrt w}w^{-25/4}
\left(1+O(w^{-1/2})\right),
\qquad5\mid N,}
\tag{33}
$$

with the sector and branch convention above. The equality of this derivative to $N/5$ times the rank-five derivative is exact; only the displayed field asymptotic is approximate. For positive real $w$, the leading coefficient has phase $-i$ and is nonzero. Thus this growing response is already a signed response, with no positivity conclusion attached to it.

## Balanced truncation and remaining scale

Let $N=5K$, fix an integer $J\ge0$, and truncate the exact root Taylor expansion at that order:

$$
T_{N,J}(w):=
1+\sum_{j=1}^J\frac{(\beta/N^2)^j}{j!}J_j(K,w).
\tag{34}
$$

Take $w=N^2A^2$, with $A$ in a compact subset of the open right half-plane. For $J\ge1$, equation (27) shows that the highest retained term dominates all lower terms and

$$
\boxed{
\log|T_{N,J}(N^2A^2)|
=10JN\operatorname{Re}A+O_J(\log N),
\qquad
\frac1{N^2}\log|T_{N,J}(N^2A^2)|\longrightarrow0.}
\tag{35}
$$

For $J=0$ the same quadratic-rate conclusion follows from $T_{N,0}=1$. The convergence is uniform on such compact sets of $A$. In particular it applies to the benchmark direction $A=\sqrt{g_1(0)y}$ with $y$ in a compact positive interval and the square root chosen with positive real part. The scalar prefactor $(q;q)_N^{-1}$ changes the logarithm by only $O(N\log N)$ on the balanced approach, so it does not alter this conclusion for the corresponding approximation to the unnormalized scalar function.

The first retained term already becomes large much earlier than $\sqrt{|w|}\asymp N$. For positive real $z=\sqrt w$, its balanced magnitude, up to a nonzero constant, is

$$
\frac1N e^{10z}z^{-25/2}.
\tag{36}
$$

Its order-one scale is

$$
z=\frac1{10}\log N+\frac54\log\log N+O(1).
\tag{37}
$$

Equation (37) describes the first Taylor term, not a proved crossover of the complete scalar function. It is consistent with the rigorous smaller window (16), while displaying explicitly why compact-field root collapse cannot be extrapolated to fields of order $N$.

No bound here controls the Taylor remainder uniformly at $w\asymp N^2$, or the derivatives with $j$ growing with $N$. The sharp fixed-order asymptotic proves that a nonzero quadratic scalar pressure cannot come from any finite root expansion. The missing problem is the collective contribution of growing regulator orders and its complex phase; the physical model additionally requires the complete higher-mode average.
