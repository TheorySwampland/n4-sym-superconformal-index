# Deficit-filtered Hilbert–Schmidt obstruction

Date: 2026-10-20. Restricting the Hall zero mode to transitions of endpoint deficit at most $b$ does not permit a squared Hilbert–Schmidt bound $A(u)B^b p(d)$ with one finite base $B$ independent of $0<u<1$. An exact generating function for each deficit proves this already in the sector where exactly $b$ rows each lose one box. The radius-dependent prefactor $A(u)$ may be arbitrary and finite; it cannot remove the obstruction. The generating identity and product asymptotic have been independently checked. The result does not disprove a normalized trace-norm or contracted-character estimate.

## Transition coordinate

Let $T_u=D_u-A_u$ be the off-diagonal Hall zero mode from [the width reduction](ward-hall-width.md). For a nonzero transition $\alpha\to\beta$, let $q\geq1$ be its exact positive-loss prefix:

$$
\alpha_i>\beta_i\quad(1\leq i\leq q),
\qquad
\alpha_i\leq\beta_i\quad(i>q).
$$

The [two-term transition identity](ward-hall-tableau-normalization.md#two-term-transition) is

$$
[s_\beta]T_us_\alpha
=(-1)^q u^a(1-u^h),
\qquad
a=\beta_{q+1}-q\geq0,
\qquad
h=\beta_q-\beta_{q+1}+1\geq1.
\tag{1}
$$

Write the endpoint deficit as

$$
\delta=d-|\alpha\cap\beta|
=\sum_{i=1}^q(\alpha_i-\beta_i),
\qquad 1\leq q\leq\delta,
\tag{2}
$$

and put $s=\beta_{q+1}=q+a$. For the losses and gains use

$$
l_i=\alpha_i-\beta_i\geq1\quad(i\leq q),
\qquad
g_j=\beta_{q+j}-\alpha_{q+j}\geq0\quad(j\geq1).
\tag{3}
$$

Both sums in (3) equal $\delta$. The minimal-exponent Bernstein insertion lies in row $q+1$. Its horizontal-strip remainder is

$$
\nu_i=\beta_i+1\quad(i\leq q),
\qquad
\nu_i=\beta_{i+1}\quad(i\geq q+1).
\tag{4}
$$

Let

$$
d_i=\beta_i-\beta_{i+1}\quad(1\leq i<q),
\qquad
d_q=\beta_q-s,
\qquad
c_j=\beta_{q+j}-\beta_{q+j+1}\quad(j\geq1).
$$

Horizontal-strip interlacing is equivalent to

$$
d_i\geq l_{i+1}-1\quad(1\leq i<q),
\qquad
d_q\geq0,
\qquad
0\leq g_j\leq c_j\quad(j\geq1).
\tag{5}
$$

These conditions also ensure that the reconstructed source $\alpha$ is a partition. Since $\sum_j c_j=s$ and $\sum_j g_j=\delta$, they imply

$$
s\geq\delta,
\qquad a\geq\delta-q.
\tag{6}
$$

Thus a one-step transition has a stronger lower-gain constraint than an arbitrary pair of nearby partitions: its lower gains form a horizontal $\delta$-strip in the target lower tail.

## Exact generating function

For $0<Q<1$ and real $0\leq u<1$, define

$$
\begin{aligned}
H_\delta(Q,u)
&=\sum_{d\geq0}Q^d
\sum_{\substack{\alpha,\beta\vdash d\\d-|\alpha\cap\beta|=\delta}}
\left|[s_\beta]T_us_\alpha\right|^2,\\
C_q(Q,u)
&=\sum_{h\geq1}Q^{q(h-1)}(1-u^h)^2\\
&=\frac1{1-Q^q}
-\frac{2u}{1-uQ^q}
+\frac{u^2}{1-u^2Q^q}.
\end{aligned}
\tag{7}
$$

Let $(Q;Q)_n=\prod_{i=1}^n(1-Q^i)$, with $(Q;Q)_0=1$, and use the Gaussian binomial coefficient

$$
\begin{bmatrix}n\\k\end{bmatrix}_Q
=\frac{(Q;Q)_n}{(Q;Q)_k(Q;Q)_{n-k}}.
$$

Then the exact deficit generating function is

$$
\boxed{
H_\delta(Q,u)
=\frac1{(Q;Q)_\delta}
\sum_{q=1}^{\delta}
\begin{bmatrix}\delta-1\\q-1\end{bmatrix}_Q
\frac{u^{2(\delta-q)}Q^{(q+1)\delta}C_q(Q,u)}
{(Q;Q)_{q-1}(u^2Q^{q+1};Q)_\infty}.
}
\tag{8}
$$

Every summand on the right corresponds to the actual positive-loss prefix length $q$ and has nonnegative Taylor coefficients in $Q$.

To derive (8), fix $\delta,q,s$. Splitting each lower gap as $c_j=g_j+(c_j-g_j)$, with total selected width $\delta$ and unselected width $s-\delta$, gives the lower-tail size generating function

$$
\sum Q^{\sum_j jc_j}
=\frac{Q^\delta}{(Q;Q)_\delta}
\frac{Q^{s-\delta}}{(Q;Q)_{s-\delta}}
=\frac{Q^s}{(Q;Q)_\delta(Q;Q)_{s-\delta}}.
\tag{9}
$$

For the upper losses, write $e_i=l_i-1\geq0$, with $\sum_i e_i=\delta-q$. The mandatory upper-gap weight in (5) is $\sum_{i=2}^q(i-1)e_i$. Its sum is

$$
\sum_{\substack{e_i\geq0\\\sum_i e_i=\delta-q}}
Q^{\sum_{i=2}^q(i-1)e_i}
=\begin{bmatrix}\delta-1\\q-1\end{bmatrix}_Q.
\tag{10}
$$

The free gaps $d_i-(l_{i+1}-1)$ for $i<q$ contribute $1/(Q;Q)_{q-1}$. The gap $d_q=h-1$ contributes $C_q(Q,u)$, and the baseline of $q$ upper rows of length $s$ contributes $Q^{qs}$. Therefore the fixed-$s$ expression is

$$
\begin{bmatrix}\delta-1\\q-1\end{bmatrix}_Q
\frac{u^{2(s-q)}Q^{(q+1)s}C_q(Q,u)}
{(Q;Q)_{q-1}(Q;Q)_\delta(Q;Q)_{s-\delta}}.
\tag{11}
$$

Sum over $s=\delta+k$, $k\geq0$, and use

$$
\sum_{k\geq0}\frac{(u^2Q^{q+1})^k}{(Q;Q)_k}
=\frac1{(u^2Q^{q+1};Q)_\infty}
$$

to obtain (8).

At $u=0$, only $q=\delta$ remains, and (8) reduces to

$$
\boxed{
H_\delta(Q,0)
=\frac{Q^{\delta(\delta+1)}}{(Q;Q)_\delta^2}.
}
\tag{12}
$$

This agrees with the deterministic $B_0$ description: its nonzero deficit-$\delta$ transitions have Durfee size $\delta$ and source diagrams containing a $\delta\times(\delta+1)$ rectangle, with the two ordinary partition boundaries counted by the denominator in (12).

## Growing-deficit thermal lower bound

Keep only the $q=\delta=b$ summand in (8). Denote this positive contribution by $K_b(Q,u)$. It is exactly

$$
K_b(Q,u)
=\frac{Q^{b(b+1)}C_b(Q,u)}
{(Q;Q)_b(Q;Q)_{b-1}(u^2Q^{b+1};Q)_\infty}.
\tag{13}
$$

Let

$$
\mathcal P(Q)=\sum_{d\geq0}p(d)Q^d
=\frac1{(Q;Q)_\infty},
\qquad
A_0=\frac{\pi^2}{6},
$$

and define

$$
J(t)=\int_0^t\log(1-e^{-x})\,dx
=\operatorname{Li}_2(e^{-t})-A_0.
\tag{14}
$$

Fix $0<u<1$ and $t>0$. Take $Q=e^{-\varepsilon}$ and $b=\lfloor t/\varepsilon\rfloor$. Riemann sums for the logarithms of the products in (13) give

$$
\boxed{
\lim_{\varepsilon\downarrow0}
\varepsilon\log\frac{K_{\lfloor t/\varepsilon\rfloor}(e^{-\varepsilon},u)}
{\mathcal P(e^{-\varepsilon})}
=g_u(t),
}
\tag{15}
$$

where

$$
\boxed{
g_u(t)
=-t^2-2J(t)
+\operatorname{Li}_2(u^2e^{-t})-A_0.
}
\tag{16}
$$

In detail, the rectangle factor contributes $-t^2$, the two finite products contribute $-2J(t)$, the last reciprocal product contributes $\operatorname{Li}_2(u^2e^{-t})$, and division by $\mathcal P$ contributes $-A_0$. The remaining factor has a strictly positive finite limit,

$$
C_{\lfloor t/\varepsilon\rfloor}(e^{-\varepsilon},u)
\longrightarrow
\sum_{h\geq1}e^{-t(h-1)}(1-u^h)^2\in(0,\infty),
$$

so it contributes zero to (15). The logarithmic singularity of the integrand defining $J$ is integrable, which justifies the finite-product Riemann limits.

## No universal base

Suppose there were a finite constant $B$ independent of $u,d,b$, and for every $0<u<1$ a finite prefactor $A(u)$, such that

$$
\sum_{\substack{\alpha,\beta\vdash d\\d-|\alpha\cap\beta|\leq b}}
\left|[s_\beta]T_us_\alpha\right|^2
\leq A(u)B^b p(d)
\quad\text{for all }d,b.
\tag{17}
$$

The $q=\delta=b$ contribution is a subset of the left side. Summing in degree with weight $Q^d$ gives

$$
K_b(Q,u)\leq A(u)B^b\mathcal P(Q).
$$

Apply (15) with $b=\lfloor t/\varepsilon\rfloor$. Since $u$ is fixed while $\varepsilon\downarrow0$, the arbitrary finite prefactor satisfies $\varepsilon\log A(u)\to0$. Consequently (17) would require

$$
g_u(t)\leq t\log B
\qquad(0<u<1,\ t>0).
\tag{18}
$$

Now take $u\uparrow1$ at a fixed positive $t$. Continuity of the dilogarithm in (16) gives

$$
\lim_{u\uparrow1}\frac{g_u(t)}t
=\frac{A_0-\operatorname{Li}_2(e^{-t})-t^2}{t}
=1-\log t+o(1)
\quad(t\downarrow0).
\tag{19}
$$

The last quantity is unbounded. Thus no finite $B$ can satisfy (18), proving that (17) is false.

The order of limits matters: first $\varepsilon\downarrow0$ at fixed $u<1,t>0$, then $u\uparrow1$ at fixed $t$, and finally $t\downarrow0$. No estimate at $u=1$ is asserted; $T_1=0$ exactly. No uniform control of $A(u)$ as $u\uparrow1$ was assumed or used.

Equivalently, define

$$
M_b(u)=\sup_{d\geq0}\frac1{p(d)}
\sum_{\substack{\alpha,\beta\vdash d\\d-|\alpha\cap\beta|\leq b}}
\left|[s_\beta]T_us_\alpha\right|^2.
$$

Positivity and thermal averaging show, by choosing $Q=e^{-t/b}$ in (13), that

$$
\liminf_{b\to\infty}\frac{\log M_b(u)}b
\geq\frac{g_u(t)}t
\qquad(t>0).
\tag{20}
$$

Thus any exponential base valid at a fixed $u$ must be at least $\exp(\sup_{t>0}g_u(t)/t)$, and these necessary bases are unbounded as $u\uparrow1$. This statement permits $M_b(u)=\infty$; no separate finiteness claim is required for the obstruction.

## Scope

The negative result concerns a positive sum of squared individual transition entries, normalized only by $p(d)$ and restricted by endpoint deficit. It rules out this proposed Hilbert–Schmidt majorant even before taking powers or summing a Schur path.

It does not include Kronecker coefficients or division by a character dimension. The selected transitions can be harmless after those factors are retained. It also does not compare the first and second singular-value moments, so it supplies no obstruction to a normalized trace-norm estimate for $D_u$ or the complete grand operator $\mathcal R_\xi$.

The unrestricted thermal squared norm has a different exact representation in [the thermal Hilbert–Schmidt note](ward-hall-thermal-hilbert-schmidt.md). The present proof uses the deficit-marked positive contribution (13) and the order of limits above; it does not infer a filtered obstruction from the unrestricted one.
