# Two-box estimate and normalized Pieri dressing

This note proves the mode-two operator estimate at every compact $q$ disk and across the entire unit circle of the second ordinary Macdonald parameter. It also proves a normalized comparison between Macdonald and Hall–Littlewood elementary Pieri coefficients, with a cost exponential in strip size. The mode-two argument retains the cancellation between the two one-box orders and the elementary two-box term before summing over separated occupations. These are new deductions awaiting independent review.

## Statement

Use the ordinary Macdonald basis $P_\lambda(X;q,t)$, with squared norm $b_\lambda(q,t)^{-1}$, and define at generic $|t|=1$

$$
\mathsf B_q=\operatorname{diag}(|b_\lambda(q,t)|),
\qquad
T_m(q,t)
=\sqrt{\left|\frac{1-t^m}{1-q^m}\right|}
\mathsf B_q^{-1/2}M_{p_m}\mathsf B_q^{1/2}.
$$

Fix $0\le Q<1$ and put

$$
\mathcal B=\prod_{a\ge1}\frac{1+Q^a}{1-Q^a},
\qquad
R=\frac{1+Q}{1-Q},
\qquad
L=\mathcal B^4(1+Q)R^2,
$$

$$
H=\frac{LR}{\sqrt{1-Q^2}},
\qquad
G=\frac{LR^2}{\sqrt{1-Q^2}},
\qquad
K_2(Q)=14H+(8\sqrt2+4)G\frac{Q}{1-Q}.
$$

Then

$$
\boxed{\quad
\sup_{|q|\le Q,\ |t|=1}
\|T_2(q,t):\Lambda_n\longrightarrow\Lambda_{n+2}\|_{2\to2}
\le K_2(Q)\sqrt{n+2}.
\quad}
$$

The supremum refers to generic $t$ where the weight is defined; the resulting polynomial or regular diagonal bounds pass to every root of unity by continuity. In particular $K_2(0)=14$, consistent with [the Hall–Littlewood mode-two estimate](ward-root-hall.md).

For a legal vertical $r$-strip $\lambda/\mu$, let

$$
E_{\lambda\mu}(q,t)=[P_\lambda]e_rP_\mu,
\qquad
\mathcal E_{\lambda\mu}(q,t)
=|E_{\lambda\mu}(q,t)|\sqrt{|b_\mu(q,t)/b_\lambda(q,t)|}.
$$

A second result, valid for every $r$, is

$$
\boxed{\quad
\mathcal E_{\lambda\mu}(q,t)
\le[\mathcal B^4R\sqrt{1+Q}]^r
\mathcal E_{\lambda\mu}(0,t),
\qquad |q|\le Q,\ |t|=1.
\quad}
$$

## One-box input

For an upper row whose old length exceeds that of a lower row by $\delta$, and whose row distance is $d$, define

$$
F_q(\delta,d)
=\frac{(1-q^\delta t^{d-1})(1-q^{\delta-1}t^{d+1})}
{(1-q^\delta t^d)(1-q^{\delta-1}t^d)}.
$$

The elementary Pieri coefficient is the product of these factors for inactive upper rows and active lower rows. A legal vertical strip chooses a prefix of the rows in each block of equal lengths, so every such inactive-active pair has $\delta\ge1$.

The exact one-box calculation in [ward-macdonald-onebox.md](ward-macdonald-onebox.md) gives the entrywise paired comparison

$$
|T_{1,\lambda\mu}(q,t)|
\le\mathcal B^2|T_{1,\lambda\mu}(0,t)|.
\tag{1}
$$

For a specified path of $r$ legal one-box additions from $\mu$ to $\lambda$, let $\mathcal P_q$ be the absolute product of the multiplication coefficients, multiplied by $\sqrt{|b_\mu(q,t)/b_\lambda(q,t)|}$. Telescoping the diagonal weights in (1) gives

$$
\mathcal P_q
\le\mathcal B^{2r}|1-q|^{r/2}\mathcal P_0.
\tag{2}
$$

This is a comparison of a specified path. The cancellations between different paths will be performed explicitly below.

## Vertical-strip dressing

Add the active rows of a vertical strip from top to bottom. This is always a legal one-box path. If active rows $i<j$ have initial lengths $\mu_i,\mu_j$, the upper row has already been increased when the lower row is added. Comparing the one-box products with the elementary Pieri product gives the exact identity

$$
\frac{\text{one-box path coefficient}}{E_{\lambda\mu}(q,t)}
=\prod_{\substack{i<j\\i,j\ \mathrm{active}}}
F_q(\mu_i-\mu_j+1,j-i).
\tag{3}
$$

We bound the quotient of (3) at $q=0$ and at $q$. Write

$$
R_a=\frac{1+Q^a}{1-Q^a},\qquad a\ge1.
$$

Within one block containing $a$ active equal-length rows,

$$
\frac{F_q(1,d)}{F_0(1,d)}
=\frac{1-qt^{d-1}}{1-qt^d}.
$$

There are $a-d$ pairs at distance $d$. Hence the complete product within that block is

$$
\prod_{d=1}^{a-1}
\left(\frac{1-qt^{d-1}}{1-qt^d}\right)^{a-d}
=\frac{(1-q)^{a-1}}{\prod_{d=1}^{a-1}(1-qt^d)}.
$$

Its inverse in absolute value is at most $R^{a-1}$. Multiplying over all equal-length blocks costs at most $R^r$.

Next consider two distinct length blocks, of length difference $\delta\ge1$, containing $a$ and $b$ active rows. The factors in (3) are $F_q(\delta+1,d)$, and their Hall–Littlewood values are $1$. Active rows are consecutive within each block. For a fixed row in one block, multiplying over the consecutive rows of the other block telescopes each of the two fractions in $F_q$. Its inverse costs at most $R_\delta R_{\delta+1}$. We may telescope over either block, so the whole pair of blocks costs at most

$$
(R_\delta R_{\delta+1})^{\min(a,b)}.
$$

If $a_i$ is the number of active rows of old length $i$, including $i=0$ for newly created rows, then $\sum_i a_i=r$ and

$$
\sum_i\min(a_i,a_{i+\delta})\le r.
$$

Thus all distinct-block factors together cost at most

$$
\prod_{\delta\ge1}(R_\delta R_{\delta+1})^r
\le\mathcal B^{2r}.
$$

Combining this with (2), $|1-q|\le1+Q$, and the same-block estimate proves

$$
\mathcal E_{\lambda\mu}(q,t)
\le[\mathcal B^4R\sqrt{1+Q}]^r
\mathcal E_{\lambda\mu}(0,t).
$$

In particular, the comparison exponent is proportional to strip size even when large active blocks of nearby lengths interact. Taking an absolute bound for each active pair separately would lose this telescoping.

## Two-box reduction

The identity $p_2=p_1^2-2e_2$ has three kinds of resulting occupation flow. Here an occupation at level $i$ is a row of length $i$, and level $0$ denotes creation of a new row.

* One row moves from level $i$ to level $i+2$.
* Two equal rows move from level $i$ to level $i+1$.
* Two rows at levels $i<j$ move to $i+1$ and $j+1$, with $j-i\ge2$.

These cases exhaust the nonnegative column flows of total size two. The first two have contiguous column support; the third has a gap.

For two distinct active rows of old length difference $\delta\ge1$ and row distance $d$, both orders of one-box addition are legal. Let $E$ be their elementary two-box Pieri coefficient. The first order contributes $EF_q(\delta,d)$, the second $EF_q(\delta+1,d)$, and therefore

$$
[P_\lambda]p_2P_\mu=E\,K_q(\delta,d),
$$

$$
\begin{aligned}
K_q(\delta,d)
&=F_q(\delta,d)+F_q(\delta+1,d)-2\\
&=\frac{(t-q)(1-t)(1+q)q^{\delta-1}t^{d-1}}
{(1-q^{\delta-1}t^d)(1-q^{\delta+1}t^d)}.
\end{aligned}
\tag{4}
$$

For example, the simplification follows by adding

$$
F_q(\delta,d)-1
=\frac{(t-q)(1-t)q^{\delta-1}t^{d-1}}
{(1-q^\delta t^d)(1-q^{\delta-1}t^d)}.
$$

The common numerator after adding the two neighboring terms contains $(1+q)(1-q^\delta t^d)$, which cancels their shared denominator.

We use a sharper two-box version of the vertical-strip comparison. Choose the order whose product is $EF_q(\delta,d)$. Equation (2) implies

$$
\mathcal E(q,t)
\le\mathcal B^4|1-q|
\left|\frac{F_0(\delta,d)}{F_q(\delta,d)}\right|
\mathcal E(0,t).
$$

For $\delta\ge2$ the fraction has modulus at most $R^2$. For $\delta=1$ it has modulus at most $R$, because its pure-$t$ factors cancel. If the two rows initially have equal lengths, there is one legal order and its internal factor is $F_q(1,1)$; then

$$
|1-q|\left|\frac{F_0(1,1)}{F_q(1,1)}\right|
=|1-qt|\le1+Q.
$$

In every case,

$$
\mathcal E(q,t)\le L\mathcal E(0,t),
\qquad L=\mathcal B^4(1+Q)R^2.
\tag{5}
$$

## Contiguous flow

First consider a row moving from $i$ to $i+2$. If there is at least one row of intermediate length $i+1$, the two active old lengths differ by one, and (4) applies with $\delta=1$. Its Hall–Littlewood value is

$$
K_0(1,d)=\frac{t^d(1-t)}{1-t^d}.
$$

The quotient is

$$
\frac{K_q(1,d)}{K_0(1,d)}
=\frac{(t-q)(1+q)}{t(1-q^2t^d)},
$$

whose modulus is at most $R$. If no intermediate row exists, there is just one legal two-step path and the elementary two-box coefficient is zero. Equation (2) directly compares its normalized coefficient with the Hall–Littlewood coefficient, with factor at most $\mathcal B^4(1+Q)\le LR$.

For two equal rows advancing one level, there is one legal one-box order. Hence the multiplication coefficient is $E(F_q(1,1)-2)$, where

$$
F_q(1,1)-2
=-\frac{(1+q)(1-t)}{1-qt}.
$$

The quotient by the Hall–Littlewood value $t-1$ has modulus at most $R$. These arguments also apply to creation at level $0$.

After inserting the factor $\sqrt{|(1-t^2)/(1-q^2)|}$ in $T_2$, every contiguous entry is therefore at most

$$
H=\frac{LR}{\sqrt{1-Q^2}}
$$

times the corresponding absolute Hall–Littlewood entry. The Hall–Littlewood mode-two matrix has only these contiguous transitions. Its row and column sums are at most $14\sqrt{n+2}$ by [ward-root-hall.md](ward-root-hall.md). Thus the contiguous contribution is bounded by

$$
14H\sqrt{n+2}
\tag{6}
$$

in both row and column sum.

## Separated flow

Let the two old row lengths be $i<j$, with $\delta=j-i\ge2$. Equation (4) gives

$$
|K_q(\delta,d)|
\le R^2Q^{\delta-1}|1-t|.
$$

Put $\delta_1=|1-t|$ and $\delta_2=|1-t^2|$. Combining this inequality with (5) yields the normalized paired bound

$$
|T_{2,\lambda\mu}(q,t)|
\le GQ^{\delta-1}\sqrt{\delta_2}\,\delta_1
\mathcal E_{\lambda\mu}(0,t),
\qquad
G=\frac{LR^2}{\sqrt{1-Q^2}}.
\tag{7}
$$

The Hall–Littlewood pair factor between these separated moves is $1$, so $\mathcal E(0,t)$ is the product of the two normalized one-box multiplication amplitudes. Equation (7) retains the factor $|1-t|$ produced by cancellation; dropping it would prevent the uniform occupation estimate.

Assume $t\ne1$, and define

$$
A=\frac2{\delta_1}\ge1,
\qquad c_a=\min(a,A),\qquad c_0=0.
$$

For source occupations $m_k$, let

$$
u_i=\sqrt{c_{m_i}c_{m_{i+1}+1}},\qquad i\ge1.
$$

An invalid source hop has $m_i=0$ and hence $u_i=0$. The normalized Hall–Littlewood multiplication amplitude for this hop is at most $u_i$, since its exact value is

$$
\frac{\sqrt{|1-t^{m_i}|\,|1-t^{m_{i+1}+1}|}}{\delta_1}.
$$

For two positive source levels, (7) consequently gives

$$
|T_{2,\lambda\mu}(q,t)|
\le GQ^{\delta-1}\sqrt{\delta_2}\,\delta_1 u_i u_{i+\delta}.
\tag{8}
$$

Let $E=\sum_k km_k$ be the occupation energy. The capped occupation estimate is

$$
\sum_kc_{m_k}\le\sqrt{2AE}.
$$

Since $c_{a+1}\le c_a+1\le A+1\le2A$,

$$
\sum_i u_i^2
\le2A\sum_i c_{m_i}
\le2A\sqrt{2AE}.
$$

Cauchy–Schwarz and $\delta_2\le2\delta_1$ now give, for each fixed gap $\delta\ge2$,

$$
\begin{aligned}
\sum_{i\ge1}|T_{2,\lambda(i,\delta),\mu}(q,t)|
&\le GQ^{\delta-1}\sqrt{\delta_2}\,\delta_1
\sum_i u_i u_{i+\delta}\\
&\le8\sqrt2\,GQ^{\delta-1}\sqrt E.
\end{aligned}
\tag{9}
$$

For a row sum, use target occupations $m_k$ and the reversed hop sequence

$$
v_i=\sqrt{c_{m_i+1}c_{m_{i+1}}}.
$$

Its squared sum has the same bound $2A\sqrt{2AE}$, so (9) holds unchanged. In a degree-$n$ to degree-$n+2$ block, both endpoint energies are at most $n+2$.

## Boundary creation

A separated flow involving a new row has lower level $i=0$ and upper level $j=\delta\ge2$. There is only one possible lower level for each gap. The normalized Hall–Littlewood creation amplitude is

$$
\frac{\sqrt{|1-t^{m_1+1}|}}{\delta_1}
\le\delta_1^{-1/2}\sqrt{c_{m_1+1}}.
$$

Thus (7), $\delta_2\le2\delta_1$, and $u_j\le\sqrt2 A$ imply

$$
\begin{aligned}
|T_{2,\lambda\mu}(q,t)|
&\le\sqrt2\,GQ^{\delta-1}\delta_1
\sqrt{c_{m_1+1}}\,u_j\\
&\le4GQ^{\delta-1}\sqrt{n+2}.
\end{aligned}
\tag{10}
$$

The reverse row sum uses $c_{m_1}$ at the target and $v_j$ in place of $u_j$, and has the same bound. Summing (9) and (10) over $\delta\ge2$ gives

$$
(8\sqrt2+4)G\frac{Q}{1-Q}\sqrt{n+2}
\tag{11}
$$

for the separated contribution in either row or column sum. Together, (6) and (11) prove the stated $K_2(Q)$ bound by the Schur test. The calculation is uniform as $t\to1$; it does not divide by $1-t^2$ at $t=-1$.

## Cycle consequence

Define

$$
C(Q)=\max\left(4\mathcal B^2,\sqrt{K_2(Q)}\right).
$$

The one-box theorem and the present result give

$$
\|T_m:\Lambda_n\to\Lambda_{n+m}\|_2
\le C(Q)^m\sqrt{n+m},\qquad m\in\{1,2\}.
$$

For every $\rho=(1^a2^b)$ of size $h$, the sorted-mode argument of [ward-hall-allmode.md](ward-hall-allmode.md) therefore gives total absolute spectral weight at most $[2C(Q)^2]^h$. In the modified Macdonald convention $t=u^{-1}$, each cell of the Ward eigenvalue contributes at most $(1+r)/(1-rQ)$ to its $\xi$-Wiener norm on $|q|\le Q$, $|u|=1$. Consequently

$$
\boxed{\quad
\sup_{|q|\le Q,\ |u|=1}
\sum_{k\ge0}|[\xi^k]d_{(1^a2^b)}(\xi;q,u)|r^k
\le
\left[2C(Q)^2\frac{1+r}{1-rQ}\right]^h,
\qquad 0\le r<1.
\quad}
$$

If $0\le\rho_0<r<1$, $0\le Q_0<Q<1$, and $0\le U<1$, regularity and Parseval give the joint coefficient estimate

$$
\|d_{(1^a2^b)}\|_{\rho_0,Q_0,U}
\le
\frac{[2C(Q)^2(1+r)/(1-rQ)]^h}
{\sqrt{(1-\rho_0^2/r^2)(1-Q_0^2/Q^2)(1-U^2)}}.
$$

The exchange symmetry gives the corresponding statement with $q,u$ interchanged.

## All-mode extension

The vertical-strip comparison applies to every strip size, and the mode-two proof shows how geometric gap decay and a surviving $|1-t|$ factor can be combined with occupation sums. The general mixed-boundary estimate is now proved separately in [ward-macdonald-allmode.md](ward-macdonald-allmode.md), using dual fixed-endpoint heaps and coefficientwise root division. Applying the strip comparison separately to every Newton path would still lose the cancellation; it is not the argument used for that extension.
