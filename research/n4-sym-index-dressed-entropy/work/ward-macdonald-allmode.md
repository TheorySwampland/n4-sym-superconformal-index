# All-mode estimate at the mixed Macdonald boundary

This note proves the paired power-sum operator bound for every mode at fixed $|q|\le Q<1$ and across the entire unit circle $|t|=1$. It combines the fixed-endpoint dual heap estimate of [ward-macdonald-skew.md](ward-macdonald-skew.md), the gap valuation of [ward-macdonald-gap.md](ward-macdonald-gap.md), and the root selection of [ward-macdonald-root.md](ward-macdonald-root.md). The remaining step is proved here by taking the $q$ expansion before dividing at a $t$ root: each coefficient is a polynomial whose degree depends only on occupations in a short interval. This yields a joint Ward-diagonal Wiener bound for every cycle type at every fixed strict pair of complex radii. The exponential base depends on the chosen radii. This is a new derivation awaiting independent review.

## Statement

In the ordinary Macdonald basis $P_\lambda(X;q,t)$, write

$$
b_\lambda(q,t)
=\prod_{s\in\lambda}
\frac{1-q^{a(s)}t^{l(s)+1}}{1-q^{a(s)+1}t^{l(s)}},
\qquad
\mathsf B=\operatorname{diag}(|b_\lambda(q,t)|),
$$

$$
T_m(q,t)
=\sqrt{\left|\frac{1-t^m}{1-q^m}\right|}
\mathsf B^{-1/2}M_{p_m}\mathsf B^{1/2}.
$$

For every $0\le Q<1$ there is a finite $K_Q$, independent of $m,n$, such that

$$
\boxed{\quad
\sup_{|q|\le Q,\ |t|=1}
\|T_m:\Lambda_n\longrightarrow\Lambda_{n+m}\|_{2\to2}
\le K_Q^m\sqrt{n+m}.
\quad}
$$

As usual, the normalized matrix is first defined at generic points of the circle; the resulting regular diagonal estimates extend to every root by continuity.

One explicit choice is obtained by setting

$$
Q_1=\frac{1+Q}{2},
\qquad x=\sqrt{Q/Q_1},
\qquad
K_Q=768\,C_{Q_1}(1-x)^{-5},
$$

where $C_{Q_1}$ is the explicit finite constant from [ward-macdonald-skew.md](ward-macdonald-skew.md). Its particular value is not needed for the argument. In particular, $\log K_Q=O((1-Q)^{-3})$ as $Q\uparrow1$.

## Paired coefficient and available bound

For $\mu\subset\lambda$, $|\mu|=n$, $|\lambda|-|\mu|=m$, put

$$
A_{\lambda\mu}=[P_\lambda]p_mP_\mu,
\qquad
\mathcal F_{\lambda\mu}(q,t)
=\left(\frac{1-t^m}{1-q^m}\right)^2
A_{\lambda\mu}^2\frac{b_\mu}{b_\lambda}.
$$

For $\delta_m=|1-t^m|$, the squared absolute normalized entry is

$$
|T_{m,\lambda\mu}|^2
=\frac{|1-q^m|}{\delta_m}|\mathcal F_{\lambda\mu}(q,t)|.
\tag{1}
$$

Macdonald duality identifies $\mathcal F$ exactly with the product of two power-sum multiplication coefficients, one in the $P$ basis and one in the $Q$ basis at exchanged parameters $(t,q)$, with endpoint $\mu'\to\lambda'$. The fixed-endpoint heap estimate gives

$$
\|\mathcal F_{\lambda\mu}\|_{t:1,q:Q_1}
\le A_m^2,
\qquad
A_m=\frac m2 C_{Q_1}^m.
\tag{2}
$$

This is a joint coefficient norm, independent of the background partition degree.

Let $d_j=\lambda'_j-\mu'_j$, let $S=\{j:d_j>0\}$, and write $s=\min S$, $r=\max S$. If $g$ is the number of zero $d_j$ strictly between $s$ and $r$, the gap theorem gives

$$
\mathcal F_{\lambda\mu}(q,t)=\sum_{a\ge2g}q^a F_a(t).
\tag{3}
$$

The root-selection theorem says that $\mathcal F$ has a double zero at each $m$th root of $t$ when $s\ge2$, and at least a simple zero for every transition. The case $s\ge2$ is called a bulk transition: it preserves the number of rows. The case $s=1$ creates rows and is called a birth transition.

## Local polynomial degree

For a fixed $q$ order $a\ge0$, define the interval of column indices and its occupation by

$$
L_a=\max(1,s-a-1),
\qquad R_a=r+a+1,
\qquad
N_a=\mu'_{L_a}-\mu'_{R_a}
=\sum_{j=L_a}^{R_a-1}m_j(\mu).
$$

Then

$$
\boxed{\qquad
F_a(t)\in\mathbb C[t],
\qquad
\deg_t F_a\le(2m+a)(N_a+m+1).
\qquad}
\tag{4}
$$

If $F_a\ne0$, equation (3) implies $2g\le a$. Since there are at most $m$ occupied added columns,

$$
R_a-L_a
\le m+\frac52a+1
\le3(m+a+1).
\tag{5}
$$

Here is a proof of (4) from the explicit dual heap factors. Each of the two raw dual coefficients goes from $\beta=\mu'$ to $\alpha=\lambda'$ and shifts exactly $m$ row coordinates. Every active coordinate therefore lies in $S$.

For the dual $P$ expansion, a legal interaction with row distance $d\ge1$ and current row-length difference $\Delta\ge1$ has correction

$$
-\frac{(t-q)(1-q)t^{\Delta-1}q^{d-1}}
{(1-t^\Delta q^d)(1-t^{\Delta-1}q^d)}.
\tag{6}
$$

The dual $Q$ expansion reverses the active/inactive orientation. Its legal correction, with $\Delta\ge0$, is

$$
-\frac{(t-q)(1-q)t^\Delta q^{d-1}}
{(1-t^{\Delta+1}q^d)(1-t^\Delta q^d)}.
\tag{7}
$$

The extensions at the adjacent partition walls are constants, so they have $t$ degree zero. The dual $Q$ formula also has the finite-cutoff factor

$$
H_i(v)
=\frac{1-t^{v+1}q^{K-i}}{1-t^v q^{K-i+1}}
$$

at each active row $i$. Choose the padded row cutoff $K\ge\ell(\alpha)$ with $K>r+a+1$. Since $i\in S$, every $H_i-1$ is divisible by a power of $q$ greater than $a$. These factors can thus be replaced by $1$ when extracting $[q^a]$. This is a finite calculation, not a limit in the cutoff.

Every remaining helper row is incident directly to an active row. The factor $q^{d-1}$ in (6) or (7) forces $d\le a+1$ in a contribution of total order $a$. Hard-wall helpers are adjacent. All row indices involved therefore lie in $[L_a,R_a]$.

Every intermediate coordinate lies between its source and target values, so its current positive row gap is at most $N_a+m$. Expand the two denominator factors on an edge geometrically, with multiplicities $u,v\ge0$, and set $w=1+u+v$. Each resulting numerator monomial has $q$ cost

$$
c\ge d-1+d(u+v)
$$

and $t$ degree at most $w(N_a+m+1)$. For $d\ge2$, one has $w\le c$; for $d=1$, $w\le c+1$. There are at most $m$ legal adjacent-edge occurrences, since each active row occurrence has only one possible adjacent neighbor in the relevant orientation. Thus the sum of these weights in a raw coefficient of order $a$ is at most $a+m$.

It follows that each raw dual $[q^a]$ coefficient is a polynomial in $t$ of degree at most $(a+m)(N_a+m+1)$. In the product defining $F_a$, the two orders sum to $a$, and both smaller intervals are contained in $[L_a,R_a]$. Their degree bounds add to $(a+2m)(N_a+m+1)$, proving (4).

In the bulk, $m_{s-1}(\mu)\ge d_s\ge1$, so $N_a\ge1$. Also $N_a$ is unchanged on replacing the source by the target: summing the occupation change over the interval gives $d_{L_a}-d_{R_a}=0$. For a birth, this difference is $d_1\ge0$, so the source occupation is no larger than the target occupation. These observations allow the same estimates for row and column sums.

## Division at a root

By (2),

$$
\|F_a\|_{|t|=1,\infty}
\le A_m^2Q_1^{-a}.
\tag{8}
$$

Every bulk $F_a$ is divisible by $(1-t^m)^2$, and every birth $F_a$ is divisible by $1-t^m$. This follows coefficientwise from the root theorem and the polynomiality just proved.

We use elementary polynomial Bernstein estimates. If a polynomial $f$ of degree $D$ vanishes at every $m$th root, then on the unit circle

$$
\left|\frac{f(t)}{1-t^m}\right|
\le\frac{\pi D}{2m}\|f\|_\infty.
\tag{9}
$$

If all these zeros are double, then

$$
\left|\frac{f(t)}{(1-t^m)^2}\right|
\le\frac{\pi^2D^2}{8m^2}\|f\|_\infty.
\tag{10}
$$

To see this, select a nearest $m$th root in angular distance, at distance $\theta\le\pi/m$. The polynomial Bernstein inequality bounds the first and second angular derivatives by $D\|f\|_\infty$ and $D^2\|f\|_\infty$. Taylor's formula at the root supplies the factors $\theta$ and $\theta^2/2$, while $|1-t^m|\ge2m\theta/\pi$. The sharper division constants in [ward-rational-division.md](ward-rational-division.md) are not needed here.

Let $D_a=(2m+a)(N_a+m+1)$ and $x=\sqrt{Q/Q_1}$. Using $|1-q^m|\le2$ in (1), then taking the square root term by term, gives in the bulk

$$
|T_{m,\lambda\mu}|
\le\sqrt2 A_m
\sum_{a\ge2g}x^a
\min\left(\delta_m^{-1/2},
\frac{\pi}{2\sqrt2}\sqrt{\delta_m}\frac{D_a}{m}\right).
\tag{11}
$$

For a birth, (9) instead gives

$$
|T_{m,\lambda\mu}|
\le\sqrt2 A_m
\sum_{a\ge2g}x^a
\sqrt{\frac{\pi D_a}{2m}}.
\tag{12}
$$

The geometric factor makes these series converge. The next step sums them over every possible endpoint.

## Occupation and pattern sum

For a partition of degree $n$ and any $M>0$, its occupations satisfy

$$
\sum_{j\ge1}\min(m_j,M)\le\sqrt{2Mn}.
\tag{13}
$$

One proof fills the lowest positive levels first, using $\sum j m_j=n$. Equivalently, if $S=\sum c_j$ and $0\le c_j\le M$, then $\sum j c_j\ge S^2/(2M)$.

Fix one added-column pattern, allowing its starting column $s$ to vary. Each interval $[L_a,R_a)$ has length at most $3(m+a+1)$, and each occupation level belongs to at most that many shifted intervals. With $N_{s,a}$ denoting its occupation, (13) yields

$$
\sqrt{\delta_m}\sum_s
\min(N_{s,a},\delta_m^{-1})
\le3(m+a+1)\sqrt{2n}.
\tag{14}
$$

This bound also holds for target occupations, with $n$ replaced by $n+m$.

Put $M_a=m+a+2$. For a bulk transition, $N_a\ge1$ and

$$
\frac{D_a}{m}
\le(a+2)(m+2)N_a
\le M_a^2N_a.
$$

Since $\pi/(2\sqrt2)<2$, the minimum in (11) is bounded by

$$
2M_a^2\sqrt{\delta_m}\min(N_a,\delta_m^{-1}).
$$

Combining with (14) bounds the sum over bulk anchors for one fixed pattern and one order $a$ by

$$
12A_m x^a M_a^3\sqrt{n+m}.
\tag{15}
$$

A birth has only the anchor $s=1$. Since $N_a\le n$ for source occupations,

$$
\frac{D_a}{m}\le2(a+2)(n+m)\le2M_a(n+m).
$$

Equation (12) therefore bounds its contribution for one pattern and order $a$ by

$$
3A_m x^a M_a^3\sqrt{n+m}.
\tag{16}
$$

The same bound holds for a fixed target by the occupation comparison after (4).

It remains to count patterns. If a pattern has $k$ positive columns, their positive heights form a composition of $m$, giving $\binom{m-1}{k-1}$ choices. Distributing at most $G=\lfloor a/2\rfloor$ empty columns among the $k-1$ internal gaps gives $\binom{G+k-1}{k-1}$ possibilities. Consequently the total number is at most

$$
\sum_{k=1}^m
\binom{m-1}{k-1}\binom{G+k-1}{k-1}
\le2^m\binom{m+a}{m}.
\tag{17}
$$

Combining (15)–(17), every row and column sum of $|T_m|$ is at most

$$
16A_m2^m\sqrt{n+m}
\sum_{a\ge0}x^a\binom{m+a}{m}(m+a+2)^3.
$$

The remaining scalar sum obeys

$$
\sum_{a\ge0}x^a\binom{m+a}{m}(m+a+2)^3
\le
2(m+1)(m+2)(m+3)(1-x)^{-m-4}.
$$

This follows by comparing $(m+a+2)^3$ with twice the product of its three consecutive neighbors and applying the binomial generating function. Using $A_m=mC_{Q_1}^m/2$, the row and column sums are thus bounded by

$$
16m(m+1)(m+2)(m+3)
(2C_{Q_1})^m(1-x)^{-m-4}\sqrt{n+m}.
$$

For $m\ge1$, one has $16m(m+1)(m+2)(m+3)\le384^m$ and $(1-x)^{-m-4}\le(1-x)^{-5m}$. The Schur test proves the stated theorem with $K_Q=768C_{Q_1}(1-x)^{-5}$.

## Every-cycle Ward bound

Return to modified parameters $(q,u)$ with $t=u^{-1}$. Scalar normalization and the plethystic change between ordinary and modified Macdonald bases leave power-sum diagonal projectors unchanged. For a cycle partition $\nu=(m_1,\ldots,m_k)$ of total degree $h$, the exact absolute projector mass is

$$
\sum_{\lambda\vdash h}|\Pi_{\lambda,\nu}|
=\frac{\|T_{m_k}\cdots T_{m_1}e_\varnothing\|_2^2}{z_\nu}.
$$

Order the parts increasingly and let $h_j=m_1+\cdots+m_j\le jm_j$. The theorem gives

$$
\sum_\lambda|\Pi_{\lambda,\nu}|
\le K_Q^{2h}\frac{\prod_j h_j}{z_\nu}
\le K_Q^{2h}\frac{k!}{\prod_m a_m(\nu)!}
\le(2K_Q^2)^h.
$$

The last multinomial counts ordered compositions with the given multiset of parts and is at most $2^{h-1}$ for $h\ge1$.

Each cell factor of the Ward eigenvalue has $\xi$ Wiener norm at radius $r<1$ bounded by $(1+r)/(1-rQ)$. Therefore, writing $d_\nu=[p_\nu]\mathsf R_\xi p_\nu$,

$$
\boxed{\quad
\sup_{|q|\le Q,\ |u|=1}\|d_\nu(\xi;q,u)\|_r
\le
\left[2K_Q^2\frac{1+r}{1-rQ}\right]^{|\nu|}.
\quad}
$$

Regularity extends this estimate to the whole closed $u$ disk. Finally, Parseval and Cauchy–Schwarz on the boundary torus give, for $0\le\rho<r<1$, $0\le Q_0<Q<1$, and $0\le U<1$,

$$
\boxed{\quad
\|d_\nu\|_{\rho,Q_0,U}
\le
\frac{\left[2K_Q^2(1+r)/(1-rQ)\right]^{|\nu|}}
{\sqrt{(1-\rho^2/r^2)(1-Q_0^2/Q^2)(1-U^2)}}.
\quad}
$$

Thus every fixed strict pair $Q_0,U<1$ has a joint coefficient estimate exponential in the total cycle degree, uniformly over its cycle type. Parameter exchange gives the symmetric version. No bound with an exponential base independent of $Q_0,U$ is asserted.
