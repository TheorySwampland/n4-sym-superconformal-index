# Hook trace at first grand degree

The coefficient of the first grand fugacity in the complete hook trace has a fixed-source-radius bound with universal subexponential factor $\exp(2\sqrt d)$. The estimate is in the joint coefficient norm of the two Macdonald parameters and retains the complete homogeneous degree, without expanding a tail into $b!$ contributions. It implies tail base one for this first coefficient when $b/d$ stays in a compact subset of $(0,1)$, and more generally when both $b$ and $d-b$ grow faster than $\sqrt d$. The complete grand-fugacity series is not bounded here. These are new deductions awaiting review.

## Exact rank-one expression

Use the notation of [ward-hook-resummation.md](ward-hook-resummation.md), replacing its hook variable $t$ by $z$:

$$
A_m=h^m\bigl(1-(-z)^m\bigr),\qquad
M_m=(1-q^m)(1-u^m),\qquad
Z_A=\prod_{m\ge1}(1-A_m)^{-1}.
\tag{1}
$$

Write

$$
\mathcal H(h,z;\xi,q,u)
=\sum_{d\ge1}\sum_{b=0}^{d-1}h^dz^bX_{d,b}(\xi;q,u),
\qquad
G(\xi;q,u)=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
$$

The all-parameter Haar identity gives

$$
1+(1+z)\mathcal H
=G^{-1}\sum_{N\ge0}\xi^NF_N,
\qquad F_0=Z_A.
\tag{2}
$$

At $N=1$ every squared trace is one. Since

$$
g_1:=[\xi]G
=\exp\left(\sum_{m\ge1}\frac{1-M_m}{m}\right)
=\frac{1-qu}{(1-q)(1-u)},
$$

the exact first term and the normalized first coefficient are

$$
\boxed{
F_1=g_1Z_A\exp\left[-\sum_{m\ge1}
\frac{M_mA_m}{m(1-A_m)}\right],
\qquad
[\xi]\mathcal H=\frac{F_1-g_1Z_A}{1+z}.
}
\tag{3}
$$

The apparent factor $(1-q)^{-1}(1-u)^{-1}$ cancels in the difference in (3); the estimate below may keep it as a fixed prefactor on strict parameter disks.

Put $w=h(1+z)=A_1$. The mode-one part of $F_1/g_1$ is exactly the Laguerre generating function

$$
\boxed{
\frac1{1-w}\exp\left[-\frac{M_1w}{1-w}\right]
=\sum_{k\ge0}L_k(M_1)w^k.
}
\tag{4}
$$

For fixed real $z=T>0$, the modes $m\ge2$ are analytic and nonzero near $h_*=(1+T)^{-1}$. Thus $F_1$ has a genuine essential singularity at $h_*$ when $M_1\ne0$: it is a nonzero analytic factor times $(1-h/h_*)^{-1}\exp[-M_1/(1-h/h_*)]$. The estimate uses the original scalar domain $|h|(1+|z|)<1$.

## Universal mode-one pressure

For $0\le a<1$, the map $w\mapsto w/(1-w)$ sends $|w|\le a$ to the disk with center $a^2/(1-a^2)$ and radius $a/(1-a^2)$. Therefore, for a fixed complex $M$,

$$
\sup_{|w|\le a}\Re\left[-\frac{Mw}{1-w}\right]
=\frac{a(|M|-a\Re M)}{1-a^2}.
\tag{5}
$$

If $M=(1-q)(1-u)$ and $|q|,|u|\le1$, write $\arg(1-q)=\alpha$, $\arg(1-u)=\beta$. These arguments lie in $[-\pi/2,\pi/2]$, and $|1-q|\le2\cos\alpha$, $|1-u|\le2\cos\beta$. Consequently, if $\theta=\alpha+\beta$,

$$
|M|\le4\cos\alpha\cos\beta\le2(1+\cos\theta).
$$

For each $\theta$ the final bound is attained by equal arguments. Maximizing the right side of (5) over $x=\cos\theta\in[-1,1]$ gives

$$
\boxed{
\sup_{\substack{|q|,|u|\le1\\|w|\le a}}
\Re\left[-\frac{M_1w}{1-w}\right]
=
\begin{cases}
4a/(1+a),&0\le a\le1/3,\\[2pt]
(1+a)/(2(1-a)),&1/3\le a<1,
\end{cases}
\ \le\frac1{1-a}.
}
\tag{6}
$$

Indeed, the function to maximize is $2a(1+x)(1-ax)/(1-a^2)$; its unconstrained maximizer is $x=(1-a)/(2a)$. This proves the universal pressure constant one in (6), including as the parameter radii approach one.

## Uniform higher-mode bound

For $t>0$, define

$$
c_m(t)=\frac{1+t^m}{(1+t)^m},\qquad m\ge2.
$$

Each $c_m(t)<1$. On every compact interval $J\subset(0,\infty)$, these numbers decay geometrically in $m$, uniformly in $t\in J$: one may use $c_m(t)\le2\kappa_J^m$, where $\kappa_J=\max_{t\in J}\max(1,t)/(1+t)<1$. Hence

$$
C_J:=\sup_{t\in J}
\prod_{m\ge2}\frac1{1-c_m(t)}
\exp\left[4\sum_{m\ge2}\frac{c_m(t)}{m(1-c_m(t))}\right]
<\infty.
\tag{7}
$$

On $|z|\le t$ and $|h|\le a/(1+t)$, one has $|A_m|\le a^mc_m(t)$ for $m\ge2$. The bound $|M_m|\le4$ therefore makes (7) a uniform bound for every factor of $F_1/g_1$ except mode one. Together with (6),

$$
|F_1|\le |g_1|\frac{C_J}{1-a}\exp\frac1{1-a}.
\tag{8}
$$

The same bound without the exponential applies to $|g_1Z_A|$. All constants in this section are locally bounded as functions of the positive source radius $t$.

## Joint coefficient extraction

For a parameter series, write $\|f\|_{Q,U}=\sum_{i,j\ge0}|[q^iu^j]f|Q^iU^j$. Fix $0\le Q,U<1$ and choose fixed outer radii

$$
Q<Q_1<1,\qquad U<U_1<1.
$$

Cauchy extraction on these circles converts a uniform bound into a joint coefficient bound at $(Q,U)$, at cost

$$
\frac1{(1-Q/Q_1)(1-U/U_1)}.
\tag{9}
$$

Also $|g_1|\le(1+Q_1U_1)/((1-Q_1)(1-U_1))$ there. These costs are independent of $d$ and the source radius.

Fix $T>0$. For $d\ge4$, use the outer source radius and homogeneous radius

$$
T_d=T(1+1/d),\qquad
a_d=1-d^{-1/2},\qquad
H_d=\frac{a_d}{1+T_d}.
\tag{10}
$$

In particular, the relation is $H_d(1+T_d)=a_d$; using $H_d=a_d/(1+T)$ with the larger source circle would be invalid. The radii $T_d$ lie in $[T,5T/4]$. Equations (7)–(9), followed by coefficient extraction in $h$ and $z$, give

$$
\sum_{b\ge0}T^b\bigl\|[h^dz^b]F_1\bigr\|_{Q,U}
\le C_{T,Q,U}(d+1)H_d^{-d}\sqrt d\,e^{\sqrt d}.
$$

Here $d+1=(1-T/T_d)^{-1}$ is the complete coefficient-sum cost in $z$. The elementary estimates

$$
(1+T_d)^d\le e(1+T)^d,
\qquad
a_d^{-d}\le e^{\sqrt d+1}
$$

prove

$$
\boxed{
\sum_{b\ge0}T^b\bigl\|[h^dz^b]F_1\bigr\|_{Q,U}
\le C_{T,Q,U}(d+1)^{3/2}(1+T)^d e^{2\sqrt d}.
}
\tag{11}
$$

The same estimate holds for $F_1-g_1Z_A$. After enlarging the fixed constant it holds for every $d\ge1$. Moreover, $C_{T,Q,U}$ can be chosen locally bounded in $T\in(0,\infty)$, because (7) is uniform on compact intervals and every other displayed radius cost has that property.

For each $d\ge1$, the coefficient $[h^d](F_1-g_1Z_A)$ is a polynomial in $z$ of degree at most $d$ and vanishes at $z=-1$. Division by $1+z$ is consequently polynomial. In any coefficient norm and for every $T>0$,

$$
\left\|\frac{f(z)}{1+z}\right\|_T\le d\|f(z)\|_T
\quad\text{if }\deg f\le d,\ f(-1)=0.
\tag{12}
$$

For $T\le1$, expand the quotient coefficients recursively from the constant term; for $T\ge1$, recurse from the leading term. The respective geometric partial sums are at most $d$. Applying (12) to (3) proves the complete first-grand hook bound

$$
\boxed{
\sum_{b=0}^{d-1}T^b
\bigl\|[\xi]X_{d,b}\bigr\|_{Q,U}
\le C_{T,Q,U}(d+1)^{5/2}(1+T)^d e^{2\sqrt d}.
}
\tag{13}
$$

## Bulk hook corollary

Fix $0<\eta<1/2$ and restrict $\eta\le b/d\le1-\eta$. Choose

$$
T=\frac b{d-b}.
$$

These radii lie in a compact subset of $(0,\infty)$, so the constant in (13) is uniform over the stated hooks. Uniform Stirling bounds give

$$
(1+T)^dT^{-b}
\le C_\eta\sqrt d\binom{d-1}{b}.
\tag{14}
$$

Combining (13)–(14) yields

$$
\bigl\|[\xi]X_{d,b}\bigr\|_{Q,U}
\le C_{\eta,Q,U}(d+1)^3e^{2\sqrt d}\binom{d-1}{b}.
\tag{15}
$$

Put $\gamma_*=2\sqrt{\pi^2/6}-2>0$. The Hardy–Ramanujan asymptotic for $p(d)$ now implies that for every fixed $0<\gamma<\gamma_*$, after enlarging the prefactor to cover finitely many degrees,

$$
\boxed{
\bigl\|[\xi]X_{d,b}\bigr\|_{Q,U}
\le C_{\eta,Q,U,\gamma}\,p(d)\binom{d-1}{b}e^{-\gamma\sqrt d},
\qquad \eta\le b/d\le1-\eta.
}
\tag{16}
$$

Thus the first grand coefficient has tail base one in the bulk hook range, in the joint $(q,u)$ Wiener norm. The exponential gap and the tail base are independent of the strict parameter radii; the fixed prefactor may diverge as those radii close.

## Explicit source radius cost

The source-radius dependence can also be bounded directly. For $m\ge2$, monotonicity of the $\ell^p$ norm of $(1,t)$ gives

$$
c_m(t)\le r_t^m,
\qquad r_t=\frac{\sqrt{1+t^2}}{1+t}=r_{1/t}<1.
\tag{17}
$$

Let $A_0=\pi^2/6$. The two sums in the logarithm of (7) are bounded by the same partition logarithm, because

$$
\sum_{m\ge1}\frac{r^m}{m(1-r^m)}
=\log\mathcal Z(r),
\qquad
\log\mathcal Z(e^{-\varepsilon})\le\frac{A_0}{\varepsilon}.
$$

Thus the pointwise higher-mode bound has logarithm at most $5A_0/(-\log r_t)$. On $0<t\le1$, the function $\log(1+t)-\frac12\log(1+t^2)$ is concave, vanishes at zero, and equals $\frac12\log2$ at one. Hence

$$
-\log r_t\ge\tfrac12(\log2)\min(t,t^{-1}).
\tag{18}
$$

Since $T_d\in[T,5T/4]$, the constant in (13) can therefore be chosen to satisfy

$$
C_{T,Q,U}\le C_{Q,U}\exp\left[C_0\max(T,T^{-1})\right],
\qquad
C_0=\frac{25A_0}{2\log2}.
\tag{19}
$$

The numerical value of $C_0$ is only a convenient upper bound. No parameter radius enters it. All remaining extraction constants in (9)–(13) are independent of $T$.

For $1\le b\le d-1$, choose $T=b/(d-b)$ again. The uniform Stirling inequality

$$
(1+T)^dT^{-b}\le C d\binom{d-1}{b}
$$

and $\max(T,T^{-1})\le d/\min(b,d-b)$ then give

$$
\boxed{
\bigl\|[\xi]X_{d,b}\bigr\|_{Q,U}
\le C_{Q,U}(d+1)^{7/2}\binom{d-1}{b}
\exp\left[2\sqrt d+\frac{C_0d}{\min(b,d-b)}\right].
}
\tag{20}
$$

Consequently the conclusion of (16), with any $\gamma<\gamma_*$ and an appropriate onset, holds along every hook range satisfying $\min(b,d-b)/\sqrt d\to\infty$. More quantitatively, a sufficiently large fixed multiple of $\sqrt d$ in this minimum leaves a positive exponent gap. The cost in (20) does not settle the complementary small minimum range. Nothing in the argument bounds the terms of arbitrary grand rank or their complete $\xi$ sum.
