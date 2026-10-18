# Arbitrary-time marked contraction

This note extends the first two marked-time contractions of [ward-marked-trace.md](ward-marked-trace.md) to every fixed time. It gives an exact normal-ordered Laurent-diagonal formula, an explicit joint Wiener bound that is subexponential in external degree at each fixed time, and a finite rational denominator in the auxiliary fugacity that is independent of external degree. The resulting constants are not summable in time. An exact third-time vacuum calculation also shows that the axis-only denominator pattern at times one and two fails: the mixed pole $1-aqu$ is generically present. These derivations await independent review.

## Convention

Use the regular marked operator and its kernel from [ward-marked-trace.md](ward-marked-trace.md). Thus

$$
s=qu,\qquad M_m=(1-q^m)(1-u^m),
$$

$$
A(v)=\frac{1-v}{(1-qv)(1-uv)},\qquad
\omega(v)=\frac{(1-v)(1-sv)}{(1-qv)(1-uv)},
$$

$$
Q(v;p)=\exp\left(\sum_{m\ge1}\frac{1-u^m}{m}p_mv^m\right),
$$

$$
Kf(p,y)=\operatorname{CT}_w Q(w^{-1};p)A(y/w)
f\bigl(p_m+(q^m-1)y^m;w\bigr).
\tag{1}
$$

The restriction to total degree $d$, with auxiliary degree one, is $K_d$. For a partition $\nu=(1^{k_1}2^{k_2}\cdots)$ of degree $h$, put

$$
\mathcal T_\nu^{(n)}(a;q,u)
=\sum_{i\ge0}a^i[p_\nu](K_{h+i}^{\,n})_{ii}p_\nu.
$$

At time zero, this is $(1-a)^{-1}$. In the following $n\ge1$, and

$$
L_k(v)=\sum_{j=0}^k\binom kj\frac{(-v)^j}{j!}.
$$

## Exact contraction

For $1\le r\le t\le n$, write $X_{r,t}=x_r\cdots x_t$. Define

$$
\mathcal C_n(x)
=\prod_{r=1}^n A(x_r)
\prod_{1\le r<t\le n}\omega(X_{r,t})
\tag{2}
$$

and the Laurent polynomial

$$
\mathcal S_{n,m}(x)
=(n-1)
+\sum_{1\le r\le t\le n}X_{r,t}^{\,m}
+\sum_{2\le r\le t\le n-1}X_{r,t}^{-m}.
\tag{3}
$$

Empty sums vanish. The exact identity is

$$
\boxed{\quad
\mathcal T_\nu^{(n)}(a;q,u)
=\operatorname{Diag}_{x_1,\ldots,x_n\to a}
\left[
\mathcal C_n(x)
\prod_{m\ge1}L_{k_m}\left(\frac{M_m}{m}\mathcal S_{n,m}(x)\right)
\right].
\quad}
\tag{4}
$$

The complete diagonal means $\sum_{i\ge0}a^i[x_1^i\cdots x_n^i]$. Every denominator in (2) is expanded in nonnegative powers of its interval monomial. The Laguerre product is a finite Laurent polynomial, so (4) has an unambiguous formal meaning. Negative powers occur only in the internal variables $x_2,\ldots,x_{n-1}$; thus no common negative diagonal is discarded.

For $n=1$, (3) gives $\mathcal S_{1,m}=x_1^m$. For $n=2$, it gives $(1+x_1^m)(1+x_2^m)$. At $n=3$, the new term $x_2^{-m}$ appears. It cannot be omitted in an arbitrary-time extension.

### Normal ordering

Introduce auxiliary variables $y_0,\ldots,y_n$ and set $x_r=y_{r-1}/y_r$. Iterating (1) gives

$$
\begin{aligned}
K^nf(p,y_0)
=\operatorname{CT}_{y_1,\ldots,y_n}\;&
\left(\prod_{j=1}^nQ(y_j^{-1};p)\right)\mathcal C_n(x)\\
&\times f\left(p_m+(q^m-1)\sum_{b=0}^{n-1}y_b^m;y_n\right).
\end{aligned}
\tag{5}
$$

Indeed, the translation introduced at stage $b$ contracts with every later creation series except its adjacent one. The contraction with the creation at stage $j\ge b+2$ is $\omega(y_b/y_j)=\omega(X_{b+1,j})$. This accounts exactly for all intervals of length at least two in (2); adjacent stages retain their factors $A(x_r)$.

For each power-sum mode, normal ordering and diagonal extraction use

$$
[p^k]e^{Ap}e^{B\partial_p}p^k=L_k(-AB).
$$

In (5), its argument is

$$
\frac{M_m}{m}
\left(\sum_{b=0}^{n-1}y_b^m\right)
\left(\sum_{j=1}^ny_j^{-m}\right).
$$

The $n^2$ ratios $y_b/y_j$ are positive interval monomials when $b<j$, one when $b=j$, and inverse internal interval monomials when $b>j$. This proves (3). On input $p_\nu y_n^i$, extracting the external diagonal and the output coefficient $y_0^i$ forces every interval variable to have exponent $i$, proving (4).

## Bound at each fixed time

The first two times already have the sharper bounds in [ward-marked-trace.md](ward-marked-trace.md). For $n\ge3$, fix $0<\alpha<1$ and set

$$
c=\min\left(1,-\frac12\log\alpha\right),\qquad
D_n=(n-2)(n-1),
$$

$$
B_n(\alpha)
=\frac{2^{n^2}}{(1-\alpha^{1/4})^{4n-2}}
\left(\frac{2(n-2)}c\right)^{D_n}.
$$

Then the joint coefficient norm in $a,q,u$ satisfies

$$
\boxed{\quad
\|\mathcal T_\nu^{(n)}\|_{\alpha,1,1}
\le B_n(\alpha)(h+1)^{D_n}
\exp\left(\frac{4\pi}{\sqrt6}\,n e^{c/2}\sqrt h\right).
\quad}
\tag{6}
$$

The bound is uniform in the independent closed parameter bidisc and over cycle types of external degree $h$. For every fixed $n$ and $\alpha$, its logarithm is $O_{n,\alpha}(\sqrt h+\log(h+1))$, hence sublinear in $h$.

### Radius choice

Put $H=h+1$ and choose Laurent coefficient radii

$$
r_1=r_n=\sqrt\alpha\,e^{c/(2H)},\qquad
r_2=\cdots=r_{n-1}=e^{-c/(H(n-2))}.
\tag{7}
$$

Their product is $\alpha$, so complete diagonal extraction is a contraction from this Laurent coefficient norm to the $a$ norm at radius $\alpha$. Each endpoint radius is at most $\alpha^{1/4}<1$.

Every positive interval has radius at most one. Every inverse internal interval has radius at most $e^{c/H}$. Since an occupied mode obeys $m\le h$, (3) therefore gives

$$
\|\mathcal S_{n,m}\|\le n^2e^{cm/H}\le n^2e^c.
$$

Using $\|M_m\|_{1,1}=4$ and

$$
\|L_k(W)\|\le e^{2\sqrt{k\|W\|}},
$$

the complete Laguerre product is bounded by

$$
\exp\left(4ne^{c/2}\sum_m\sqrt{\frac{k_m}{m}}\right)
\le\exp\left(\frac{4\pi}{\sqrt6}\,ne^{c/2}\sqrt h\right).
\tag{8}
$$

The last step uses Cauchy–Schwarz and $\sum_m m^{-2}=\pi^2/6$.

### Scalar kernel

There are $n(n+1)/2$ positive intervals. The numerator of $\mathcal C_n$ has $n^2$ factors, each of norm at most two. Its denominator has two factors per interval.

Exactly $(n-2)(n-1)/2$ intervals lie entirely in the internal index set $\{2,\ldots,n-1\}$. For an internal interval of length $\ell$,

$$
1-e^{-c\ell/(H(n-2))}
\ge\frac{c\ell}{2H(n-2)}
\ge\frac{c}{2H(n-2)}.
$$

All remaining $2n-1$ intervals touch an endpoint and have radius at most $\alpha^{1/4}$. Consequently

$$
\|\mathcal C_n\|
\le B_n(\alpha)H^{D_n}.
$$

Combining this estimate with (8) proves (6). The case $\alpha=0$ follows by using any positive auxiliary radius and taking the constant coefficient, though the displayed constants were chosen for $0<\alpha<1$.

The radius choice is necessary for this argument. Equal radii $\alpha^{1/n}$ make inverse internal interval powers grow exponentially in mode size. Moving the internal radii toward one suppresses that source growth, at the cost of the polynomial factor in $h+1$ in (6). Since $\log B_n(\alpha)=O_\alpha(n^2\log n)$, this estimate does not give a summable majorant in time for any fixed positive time radius.

## A finite flow denominator

For each fixed time $n$, every $\mathcal T_\nu^{(n)}$ is a rational function of $a,q,u$. One common denominator, independent of the external cycle type and its degree, is

$$
\boxed{\quad
\mathscr D_n(a;q,u)
=\prod_{k=1}^n\prod_{j=0}^k
(1-aq^ju^{k-j})^{\binom{n-1}{k-1}\binom kj}.
\quad}
\tag{9}
$$

Thus $\mathscr D_n\mathcal T_\nu^{(n)}$ is a polynomial in $a,q,u$. This denominator is deliberately nonminimal; it has total $a$ degree $2\cdot3^{n-1}$ and is not a useful time-growth bound.

To prove the assertion, expand the two denominator factors associated with each interval $X_{r,t}$. Regard them as two colored edges from vertex $r-1$ to vertex $t$ in the complete ordered acyclic graph on $\{0,\ldots,n\}$, of weights $q$ and $u$. A common diagonal exponent is a nonnegative integer flow from vertex zero to vertex $n$; every internal vertex has zero net flow. Every such flow decomposes into colored source-to-sink paths. A path with $k$ edges and $j$ edges of $q$ color has weight $aq^ju^{k-j}$. There are $\binom{n-1}{k-1}\binom kj$ such paths, accounting for (9).

The numerator of (4) is a finite Laurent polynomial. Each of its monomials changes the flow-balance equations by a fixed integer vector. The set of feasible nonnegative edge flows with those balances is a finitely generated module over the homogeneous path-flow semigroup: its componentwise minimal elements are finite by the elementary Dickson lemma, and the difference from a dominated minimal element is a nonnegative homogeneous flow. The multigraded Hilbert-series identity for this finite module gives a polynomial numerator over the product of the path-generator factors (9). The original numerator has polynomial $q,u$ coefficients, and every feasible flow has nonnegative $a,q,u$ degree, so no negative parameter powers are needed. Summing the finitely many numerator monomials proves the claim.

This identifies a genuine cancellation target: interval expansion initially allows all triangular pole monomials $q^ju^{k-j}$ with $k\le n$, while the exact low-time results remove many of them. It does not justify removing every mixed pole.

## A mixed pole at third time

Write $T_3(a)=\mathcal T_\varnothing^{(3)}(a;q,u)$, and expand

$$
A(v)=\sum_{t\ge0}g_tv^t,\qquad
\omega(v)=\sum_{i\ge0}\omega_iv^i.
$$

The vacuum case of (4) gives the exact reduction

$$
T_3(a)
=\omega(a)\sum_{t\ge0}a^tg_t
\left(\sum_{i\ge0}a^i\omega_i g_{t+i}\right)^2.
\tag{10}
$$

Indeed, expand the factors $\omega(x_1x_2)$ and $\omega(x_2x_3)$ with indices $i,j$. After removing the common shift contributed by $\omega(x_1x_2x_3)$, the three diagonal conditions leave the middle $A$ coefficient $g_t$ and the endpoint coefficients $g_{t+i}$ and $g_{t+j}$, with common auxiliary weight $a^{t+i+j}$.

At generic $q\ne u$, put

$$
C=\frac{q-1}{q-u},\qquad D=-\frac{u-1}{q-u},\qquad
W_q=\omega(aq),\qquad W_u=\omega(au).
$$

Since $g_t=Cq^t+Du^t$, the inner sum in (10) is $Cq^tW_q+Du^tW_u$. Four geometric sums therefore give

$$
\begin{aligned}
T_3(a)=\omega(a)\Bigg[&
\frac{C^3W_q^2}{1-aq^3}
+\frac{D^3W_u^2}{1-au^3}\\
&+\frac{C^2D(W_q^2+2W_qW_u)}{1-aq^2u}
+\frac{CD^2(W_u^2+2W_qW_u)}{1-aqu^2}
\Bigg].
\end{aligned}
\tag{11}
$$

After cancellation, this becomes

$$
\boxed{\quad
T_3(a)=\frac{(1-a)P_5(a;q+u,qu)}
{(1-aqu)\prod_{j=1}^3(1-aq^j)(1-au^j)}.
\quad}
\tag{12}
$$

For an explicit polynomial certificate, write $r=q+u$, $s=qu$, and $P_5=\sum_{j=0}^5p_ja^j$, where

$$
\begin{aligned}
p_0={}&1,\\
p_1={}&-2r^2+rs-r+2s+1,\\
p_2={}&3r^3-r^2-rs^2-5rs-2r+s^2+4s+1,\\
p_3={}&-s(3r^3-r^2s-2rs^2-5rs-r+s^3+4s^2+s),\\
p_4={}&s^2(2r^2+rs-r-s^2-2s),\\
p_5={}&-s^4.
\end{aligned}
\tag{13}
$$

Substitution into (11) verifies (12) by rational algebra. In particular, the potential poles $1-aq^2u$ and $1-aqu^2$ cancel, whereas

$$
\boxed{\quad
\lim_{a\to1/(qu)}(1-aqu)T_3(a)
=-\frac{(q-1)(u-1)(qu-1)^2}
{(q-u)^2(q-u^2)(q^2-u)}.
\quad}
\tag{14}
$$

This is generically nonzero. It rules out an all-time vacuum denominator containing only axis powers $q^j$ and $u^j$. The seven factors in (12) coincide with the distinct addable-corner weights in total degree three; no time-degree reciprocity theorem is assumed here.

Expanding the numerator $(1-a)P_5$ in the independent variables $q,u$, its coefficient norms at auxiliary degrees zero through six are

$$
1,\ 10,\ 23,\ 44,\ 23,\ 10,\ 1.
$$

Consequently the third-time vacuum obeys the explicit bounds

$$
\|T_3\|_{\alpha,1,1}
\le\frac{1+10\alpha+23\alpha^2+44\alpha^3+23\alpha^4+10\alpha^5+\alpha^6}
{(1-\alpha)^7}
\le\frac{112}{(1-\alpha)^7},
$$

$$
\|[a^d]T_3\|_{1,1}\le112\binom{d+6}{6}.
\tag{15}
$$

## Remaining time estimate

The contraction (4) and the flow denominator (9) are valid at arbitrary marked time, and (6) proves subexponential growth in external degree at each fixed time. Their current bounds still lose too much as time grows. The third-time calculation demonstrates both substantial cancellation of the flow denominator and the survival of a mixed corner pole.

There is also an independent obstruction to bounding the scalar kernel first and then replacing the source by its $n^2$ term count. For $\nu=(1^h)$, that procedure produces the nonnegative Laguerre majorant $L_h(-4n^2)$. Even if the scalar part had a perfect geometric time bound, for every $0<\rho<1$ one would still have

$$
\sum_{n\ge0}\rho^nL_h(-4n^2)
\ge\frac{4^h}{h!}\sum_{n\ge0}\rho^nn^{2h}
\ge\frac{\rho\,4^h(2h)!}
{h!(-\log\rho)^{2h+1}}.
\tag{16}
$$

The first inequality retains the top Laguerre coefficient. For the second, put $t=-\log\rho$ and integrate $e^{-tx}x^{2h}$ over the intervals $[n-1,n]$, using $e^{-tn}n^{2h}\ge e^{-t}e^{-tx}x^{2h}$ there. The $h$th root of the displayed lower bound diverges as $h\to\infty$. Thus improving only the scalar time prefactor cannot make this separate absolute-source majorant exponential in external degree.

An all-time estimate must preserve cancellation between the scalar kernel and the Laguerre insertion, as well as the cancellation in the paired contracted resolvent product defining the Ward ratio. None of the fixed-time estimates here supplies that summation. Equation (16) is an obstruction to this majorant, not a lower bound on the actual Ward diagonal.
