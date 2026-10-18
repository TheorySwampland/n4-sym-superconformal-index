# Physical scalar-regulator lower bound in measure

Date: 2026-10-18. At each fixed sufficiently large even-$s$ onset, the full-pressure lower bound from [physical-root-interval.md](physical-root-interval.md) holds outside a set of scaled inward regulators whose measure tends to zero. Consequently almost every fixed regulator constant has the full lower pressure along infinitely many ranks. Along any fixed geometric rank subsequence, the lower bound holds eventually at every rank of that subsequence, up to an arbitrarily small pressure loss. The transverse coefficient is fixed at its onset label; no transverse phase or scalar coefficient window is selected.

## Polynomial estimate on a measurable set

Let $I$ be an interval of length $\ell>0$, let $E\subset I$ have Lebesgue measure $m>0$, and let $P$ be a complex polynomial of degree at most $L\ge1$. Then

$$
\boxed{\displaystyle
\sup_I|P|\le\left({4e\ell\over m}\right)^L
\sup_E|P|.}
\tag{1}
$$

A short proof is enough here. Choose $L+1$ measure-quantile points $x_0<\cdots<x_L$ in the closure of $E$, at cumulative measures $(i+1/2)m/(L+1)$. The cumulative measure is continuous and increases at most at unit speed, so the points can be chosen with

$$
x_j-x_i\ge{(j-i)m\over L+1}\qquad(j>i).
$$

Continuity of $P$ bounds its values at these closure points by $\sup_E|P|$. Lagrange interpolation on $I$ therefore gives

$$
\sup_I|P|
\le\sup_E|P|\left({\ell(L+1)\over m}\right)^L
\sum_{i=0}^L{1\over i!(L-i)!}
=\sup_E|P|\left({\ell(L+1)\over m}\right)^L{2^L\over L!}.
$$

Using $L!\ge(L/e)^L$ and $L+1\le2L$ proves (1). The argument applies directly to complex polynomials and makes no sign assumption.

## Analytic bad-set estimate

Suppose $A_N$ satisfies the analytic disk bound

$$
\sup_{|x|\le c/N}|A_N(x)|\le e^{CN^2},
\tag{2}
$$

and a Taylor coefficient of order $j_N=O(N)$ obeys

$$
\log|[x^{j_N}]A_N(x)|\ge PN^2-o(N^2),
\qquad P>0.
\tag{3}
$$

Fix $I=[a,b]\subset(0,\infty)$. The truncation argument in physical-root-interval gives a polynomial

$$
P_N(y)=\sum_{k=0}^{L_N}[x^k]A_N\,{y^k\over N^{2k}},
\qquad
L_N=\left\lceil{(C+2)N^2\over\log N}\right\rceil,
\tag{4}
$$

with

$$
\sup_I|A_N(y/N^2)-P_N(y)|\le e^{-N^2},
\qquad
\log\sup_I|P_N|\ge PN^2-o(N^2).
\tag{5}
$$

For $0<\varepsilon<P$, set

$$
E_N(\varepsilon)=
\{y\in I:\ |A_N(y/N^2)|<e^{(P-\varepsilon)N^2}\}.
$$

On this set, (5) gives $\sup_{E_N(\varepsilon)}|P_N|\le2e^{(P-\varepsilon)N^2}$ for large $N$. If its measure is positive, (1) and (5) imply

$$
L_N\log{4e|I|\over|E_N(\varepsilon)|}
\ge\varepsilon N^2-o(N^2).
$$

Thus, for every fixed $\varepsilon>0$ as above and all sufficiently large $N$,

$$
\boxed{\displaystyle
{|E_N(\varepsilon)|\over|I|}
\le4e\,N^{-\varepsilon/[2(C+2)]}.}
\tag{6}
$$

The threshold on $N$ may depend on $\varepsilon$ and $I$. A zero-measure bad set already satisfies this estimate.

This proves more than an interval supremum. Since $|E_N(\varepsilon)|\to0$, the set $\liminf_N E_N(\varepsilon)$ has measure zero. Taking a countable sequence $\varepsilon\downarrow0$ proves

$$
\limsup_{N\to\infty}{1\over N^2}\log|A_N(y/N^2)|\ge P
\quad\text{for almost every }y\in I.
\tag{7}
$$

If a fixed rank subsequence satisfies $N_k\ge c_0\lambda^k$ for some $\lambda>1$, the right side of (6) is summable along that subsequence. The elementary Borel--Cantelli lemma, followed by the same countable intersection, gives

$$
\boxed{\displaystyle
\liminf_{k\to\infty}{1\over N_k^2}
\log|A_{N_k}(y/N_k^2)|\ge P
\quad\text{for almost every }y\in I.}
\tag{8}
$$

The exceptional null set can depend on the chosen subsequence. No simultaneous assertion over all subsequences is intended.

## Exact physical regulator

Keep the fixed sufficiently large even-$s$ parameters of physical-root-interval, and put

$$
d=3s-1,\qquad
B={s^3-s\over2},\qquad
P_0={\beta\over2}(s-1)^2(s+1),\qquad
\mathbf q_N=((N^2-1)B,(N^2-1)B,0).
$$

Use the scalar-normalized special-unitary function

$$
E_N(t,z,w,p)=\prod_{r=2}^N(1-t^r)I_{SU(N)}(t,z,w,p)
$$

and its weighted transverse coefficient

$$
A_N(x)=e^{-2\beta B(N^2-1)}
[z^{(N^2-1)B}w^{(N^2-1)B}p^0]
E_N\bigl(\zeta(1-x)^{1/d},z,w,p\bigr).
\tag{9}
$$

The full-source analytic disk and the all-rank root-jet estimate in physical-root-interval give (2)--(3) for every sufficiently large $N$, with $P=P_0$ and jet order $\lfloor N/d\rfloor$. The special-unitary normalization is performed before transverse extraction.

One can use the exact radial regulator $t=\zeta e^{-u}$, rather than the equivalent variable $x=1-t^d$. Define

$$
B_N(u)=A_N(1-e^{-du}).
\tag{10}
$$

It is holomorphic on $|u|\le c' /N$, with $c'>0$ fixed sufficiently small, and retains the bound $e^{CN^2}$. A large Taylor coefficient of order $O(N)$ also survives this substitution, although its order need not be the same. Indeed,

$$
A_N(x)=B_N\!\left(-{1\over d}\log(1-x)\right).
$$

On $|x|\le1/2$, the inner function has modulus at most $K_d=(\log2)/d$. Cauchy's estimate gives

$$
\left|[x^j]\left(-{1\over d}\log(1-x)\right)^k\right|
\le2^jK_d^k.
$$

Since the inner function vanishes at zero, only $k\le j$ contributes to the coefficient of $x^j$. Consequently

$$
|[x^j]A_N|
\le(j+1)\bigl(2\max\{1,K_d\}\bigr)^j
\max_{0\le k\le j}|[u^k]B_N|.
\tag{11}
$$

For $j=O(N)$ this costs only $e^{O(N)}$. Therefore $B_N$ satisfies (3) for some order $k_N=O(N)$, with the same pressure $P_0$. Applying (6)--(8) to $B_N$ treats the exact physical sequence $u=c_*/N^2$ with a fixed constant $c_*>0$.

Finally, on that inward sequence,

$$
\left|\prod_{r=2}^N(1-t^r)\right|\le2^{N-1}.
$$

Dividing the coefficient in (9) by this scalar factor loses at most $O(N)$ in its logarithmic lower bound. Thus, for every compact interval $I\subset(0,\infty)$ and $0<\varepsilon<P_0$, the bad physical regulator constants satisfy

$$
\begin{aligned}
{1\over|I|}\Big|\Big\{c_*\in I:\;&
e^{-2\beta B(N^2-1)}
\left|[z^{(N^2-1)B}w^{(N^2-1)B}p^0]
I_{SU(N)}(\zeta e^{-c_*/N^2},z,w,p)\right|\\
&<e^{(P_0-\varepsilon)N^2}
\Big\}\Big|
\le4e\,N^{-\varepsilon/[4(C+2)]}
\end{aligned}
\tag{12}
$$

for all sufficiently large $N$. Here $C$ is any fixed analytic-disk constant valid for (9)--(10), enlarged if necessary.

In particular, almost every fixed $c_*>0$ has the lower rate $P_0$ in the full-rank limsup. Along any one fixed geometric rank subsequence, almost every fixed $c_*>0$ has the lower rate $P_0$ in the subsequence liminf. Countably many compact intervals cover $(0,\infty)$, so these are global almost-everywhere statements about the regulator constant.

Taking the transverse phase supremum gives the same canonical lower bound. If $\Omega_N(L,\mathbf q_N)$ denotes the scalar coefficient at the already fixed transverse label, the triangle inequality also gives

$$
\sum_L|\Omega_N(L,\mathbf q_N)|e^{-c_*L/N^2}
\ge\left|[z^{(N^2-1)B}w^{(N^2-1)B}p^0]
I_{SU(N)}(\zeta e^{-c_*/N^2})\right|.
$$

Consequently this scalar-coefficient mass has lower rate at least $S_0=P_0+2\beta B$ in the stated almost-everywhere limits. This observation does not confine the scalar charges $L$ to an $O(N^2)$ window.

The result still does not prescribe one particular regulator constant such as $c_*=\beta$, establish an all-rank liminf at a fixed constant, choose a transverse phase, or prove a local scalar-charge lower bound. Its physical input is the sufficiently small-temperature onset theorem, so it makes no assertion at the finite $s=2$ fifth-root benchmark.
