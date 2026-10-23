# Real-limit rigidity of the complete stationary equation

Date: 2026-10-23. Every bounded, asymptotically real sequence of configurations with vanishing mean normalized force has a rigid limiting folded law: it is uniform, and its lift-weighted folded law is zero. The complete physical modular source preserves this conclusion, with an explicit contraction margin. No microscopic separation estimate, fixed color pattern, folded-grid hypothesis, or Hessian inverse is needed.

Consequently, a sequence confined asymptotically to the real interval $[-1,1]$ must converge to the triangular law. More generally, every real limiting law covered by the theorem has second moment at least $1/6$, with equality only for the triangle; it dominates the triangle for every convex cost. This is a necessary-limit and selection theorem. It does not construct an exact stationary sequence or prove that one stays in the required bounded, vanishing-height region. The new deduction awaits separate independent review.

The exact force is [the affine pair identity](finite-beta-affine-pair-normal-form.md). The coefficient estimate used below is [the complete-source bound](finite-beta-balanced-fold-linear-step.md), equation (13). The previous [global coefficient map](finite-beta-global-logarithmic-coefficient-map-31.md) retained the logarithmic lifts; here those same lifts enter exact moment equations that cancel every microscopic cotangent denominator.

## Statement

Let $r^{(N)}=(r_1,\ldots,r_N)$ be trace-zero configurations at the original regulator $\delta_N=\beta/N^2$, away from all vector divisors $r_i-r_j\in\mathbb Z$. Write the actual normalized physical force as

$$
f_{N,i}=\frac1N\sum_{j\ne i}F_{\delta_N}(r_i-r_j),
\qquad
F_\delta(s)=2\pi\cot\pi s+2\pi i s+S_\delta(s),
\tag{1}
$$

where $S_\delta=h_\delta+s h_\delta'+v_\delta'$ is the full normally convergent source. Suppose

$$
\sup_{N,i}|r_i|\le R<\infty,
\qquad
\max_i|\operatorname{Im}r_i|\longrightarrow0,
\qquad
\frac1N\sum_i|f_{N,i}|\longrightarrow0.
\tag{2}
$$

It is enough that the bounds hold from some rank onward. Exact critical points satisfy the last condition automatically; the normalized Euclidean remainder also suffices by Cauchy–Schwarz.

The explicit condition on the radius used in the proof is

$$
\theta_R:=\frac{347}{10000}
+\frac{51}{5000}\left(R+\frac23\right)<1.
\tag{3}
$$

In particular, $R=2$ gives $\theta_2=619/10000$. Thus the condition has considerable room around the bounded triangular sector. It holds whenever $R<3195/34$.

For any weak subsequential limit $\mu$ of the empirical laws $N^{-1}\sum_i\delta_{r_i}$, the measure is real, is supported in $[-R,R]$, and has mean zero. Let $\pi:\mathbb R\to\mathbb R/\mathbb Z$ be reduction modulo one. Then

$$
\boxed{
\pi_*\mu=dx,
\qquad
\pi_*(r\,d\mu)=0.
}
\tag{4}
$$

Here $dx$ is normalized Lebesgue measure on the circle; the second equality is an equality of finite signed measures. It says that the conditional mean of the actual additive lift is zero at almost every folded coordinate.

If, in addition, every limiting measure is supported in $[-1,1]$—for example, $\max_i|\operatorname{Re}r_i|\le1+o(1)$—then the whole sequence converges to

$$
\boxed{
d\mu(r)=(1-|r|)_+\,dr.
}
\tag{5}
$$

Alternatively, convergence of the empirical second moment to $1/6$ also forces (5), without the support restriction to $[-1,1]$.

## Exact finite-rank identity

Put

$$
w_i=e^{2\pi i r_i},
\qquad
a_m^{(N)}=\frac1N\sum_iw_i^m,
\qquad
b_m^{(N)}=\frac1N\sum_i r_iw_i^m,
\qquad m\in\mathbb Z.
\tag{6}
$$

Thus $a_0^{(N)}=1$ and $b_0^{(N)}=0$. Suppress the superscript in the finite-rank calculation. Define

$$
\alpha_l=\frac{C_l}{2\pi i}+lV_l,
\qquad
\beta_l=lC_l,
\qquad l\ge1,
\tag{7}
$$

with the original coefficients at $\delta_N$. For every integer $m$, let

$$
\begin{aligned}
E_m=\sum_{l\ge1}\bigl[&
\alpha_l(a_{m+l}a_{-l}-a_{m-l}a_l)\\
&+\beta_l(b_{m+l}a_{-l}-a_{m+l}b_{-l}
+b_{m-l}a_l-a_{m-l}b_l)\bigr].
\end{aligned}
\tag{8}
$$

For all sufficiently large ranks in (2), the pair differences lie in a fixed smaller source strip, so the series is absolutely convergent and is exactly the source contribution. No modes have been discarded. Set

$$
d_m^{(N)}=\frac1{2\pi iN}\sum_i w_i^m f_{N,i}.
\tag{9}
$$

For each positive integer $m$, including $m>N$, the exact identities are

$$
\boxed{
\begin{aligned}
d_m^{(N)}
&=b_m+\left(1-\frac mN\right)a_m
+\sum_{k=1}^{m-1}a_k a_{m-k}+E_m,\\
d_{-m}^{(N)}
&=b_{-m}-\left(1-\frac mN\right)a_{-m}
-\sum_{k=1}^{m-1}a_{-k}a_{-(m-k)}+E_{-m}.
\end{aligned}}
\tag{10}
$$

To derive the cotangent contribution, write

$$
T_i=\sum_{j\ne i}\frac{w_i+w_j}{w_i-w_j}.
$$

Pairing $i,j$ gives

$$
\begin{aligned}
\sum_iw_i^mT_i
&=\sum_{i<j}(w_i^m-w_j^m)\frac{w_i+w_j}{w_i-w_j}\\
&=(N-m)P_m+\sum_{k=1}^{m-1}P_kP_{m-k},
\qquad P_m=Na_m.
\end{aligned}
\tag{11}
$$

The second equality follows by expanding
$(x^m-y^m)/(x-y)=\sum_{k=0}^{m-1}x^{m-1-k}y^k$. The negative-index identity follows by replacing every $w_i$ by $w_i^{-1}$, which reverses $T_i$. In particular, there is no lower bound on $|w_i-w_j|$ in (10): the divided differences have canceled it exactly. Distinctness is needed only to start from the actual meromorphic force.

The Gaussian contribution is $b_m$ because the trace is zero. Expanding the complete source gives (8). The diagonal terms in its double sum vanish, so adding them does not change the identity.

The [arithmetic program](finite-beta-real-limit-moment-rigidity-32.py) checks (10) at one fixed seven-particle configuration for moments $\pm1,\pm2,\pm6,\pm7,\pm9$, using the same twelve physical source modes on both sides. The largest discrepancy is $1.10\times10^{-15}$; the physical force tail at that check configuration is below $5.45\times10^{-31}$. Its [saved result](finite-beta-real-limit-moment-rigidity-32.json) also verifies the rational constants in (3). This is a finite-source algebra check, including moments beyond the rank, rather than a stationary solve or the justification for exchanging the infinite series.

## Passage to a real measure

Choose any convergent empirical subsequence. Compactness in (2) and vanishing imaginary height give a probability measure $\mu$ on $[-R,R]$. For every integer $m$,

$$
a_m=\int e^{2\pi imr}\,d\mu(r),
\qquad
b_m=\int r e^{2\pi imr}\,d\mu(r),
\tag{12}
$$

and now

$$
a_{-m}=\overline{a_m},
\qquad
b_{-m}=\overline{b_m},
\qquad
|a_m|\le1,
\quad |b_m|\le R.
\tag{13}
$$

For fixed $m$, (2) bounds $|d_m^{(N)}|$ by
$e^{2\pi |m|\max_i|\operatorname{Im}r_i|}(2\pi N)^{-1}\sum_i|f_{N,i}|$, which tends to zero. The $m/N$ correction also vanishes.

The complete-source series passes to the limit by dominated convergence. Indeed, the physical coefficients decay geometrically, while at sufficiently large ranks the factors in (8) grow at most like a fixed, strictly smaller inverse geometric rate. Also $\delta_N\to0$, so the limiting $E_m$ uses the exact zero-regulator coefficients. This is a consequence of the original regulated equation, not an a priori replacement of that equation.

Consequently, for $m\ge1$,

$$
\begin{aligned}
b_m+a_m+\sum_{k=1}^{m-1}a_ka_{m-k}+E_m&=0,\\
b_m-a_m-\sum_{k=1}^{m-1}a_ka_{m-k}+\overline{E_{-m}}&=0.
\end{aligned}
\tag{14}
$$

The second line is the complex conjugate of the negative-index equation. The limiting source need not be real: its two appearances in (14) remain distinct.

## Complete-source contraction

Use the coefficient bounds valid uniformly on $0\le\delta\le\beta/4$,

$$
|C_l|\le\frac{51}{50}\frac{\varepsilon^l}{l},
\qquad
|V_l|\le\frac{33}{10}\frac{\varepsilon^l}{l},
\qquad
\varepsilon=e^{-\pi\sqrt{15}/2}<\frac1{400}.
\tag{15}
$$

They include every original regulator with $N\ge2$. Since $\pi>3$, (7) implies the deliberately rounded rational bounds

$$
|\alpha_l|\le\frac{347}{100}\left(\frac1{400}\right)^l,
\qquad
|\beta_l|\le\frac{51}{50}\left(\frac1{400}\right)^l.
\tag{16}
$$

Take $t=1/4$ and define

$$
A=\sum_{m\ge1}|a_m|t^m,
\qquad
B=\sum_{m\ge1}|b_m|t^m,
\qquad
u=\frac{347}{10000},
\quad v=\frac{51}{5000}.
\tag{17}
$$

Then $A\le1/3$, $B\le R/3$, and

$$
\sup_{l\ge1}|\alpha_l|t^{-l}\le u,
\qquad
\sup_{l\ge1}|\beta_l|t^{-l}\le v.
\tag{18}
$$

For any integer shift $l$, the elementary bounds (13) give

$$
\sum_{m\ge1}t^m|a_{m\pm l}|\le\frac13,
\qquad
\sum_{m\ge1}t^m|b_{m\pm l}|\le\frac R3.
\tag{19}
$$

These bounds include the possible zero index. Applying them to each of the six terms in (8), and using (18) for the unshifted moment, gives both estimates

$$
\boxed{
\sum_{m\ge1}t^m|E_m|\le D,
\qquad
\sum_{m\ge1}t^m|\overline{E_{-m}}|\le D,
\qquad
D=\frac23\bigl[(u+Rv)A+vB\bigr].
}
\tag{20}
$$

For example, the two $\alpha_l$ terms contribute at most $(2u/3)A$. The two terms containing a shifted $b$ contribute at most $(2Rv/3)A$, and the other two $\beta_l$ terms contribute at most $(2v/3)B$.

Adding the two equations in (14) yields $B\le D$. Subtracting them yields

$$
\sum_{m\ge1}t^m
\left|a_m+\sum_{k=1}^{m-1}a_ka_{m-k}\right|\le D.
\tag{21}
$$

The weighted convolution norm is at most $A^2$, so the left side is at least $A-A^2\ge2A/3$. Therefore

$$
A\le\frac32D,
\qquad B\le D,
\qquad
D\le\left[u+v\left(R+\frac23\right)\right]D
=\theta_RD.
\tag{22}
$$

Condition (3) forces $D=A=B=0$. All nonzero Fourier coefficients of the folded probability measure and of the folded signed first-moment measure vanish. Their zero modes are respectively $1$ and $0$. Uniqueness of Fourier coefficients for finite measures proves (4).

The contraction is global within the class of real probability measures under the radius bound. It does not assume that the measure or its moments are initially close to the triangle. The small source controls the source moment map, while positivity and reality of the limiting probability measure supply the fixed bound $A\le1/3$.

## Lift selection

Disintegrate $\mu$ over its uniform folded coordinate $x\in(0,1)$. On the fiber $x+\mathbb Z$, let $p_k(x)$ be the conditional probability of $r=x+k$. Equation (4) says

$$
\sum_{k\in\mathbb Z}p_k(x)=1,
\qquad
\sum_{k\in\mathbb Z}(x+k)p_k(x)=0
\quad\text{for almost every }x.
\tag{23}
$$

Under support in $[-1,1]$, only $k=0,-1$ occur. The equations give

$$
p_0(x)=1-x,
\qquad
p_{-1}(x)=x.
\tag{24}
$$

This is exactly the triangle in (5). The uniform folded law has no atoms, so the integer endpoints require no separate masses.

For a general bounded lift law satisfying (23), write $r=x+k$. Then

$$
(r-x)(r-x+1)=k(k+1)\ge0.
\tag{25}
$$

Taking conditional expectation and using the zero conditional mean gives

$$
\mathbb E[r^2\mid x]\ge x(1-x).
$$

Integrating over the uniform $x$ proves

$$
\boxed{
\int r^2\,d\mu(r)\ge\frac16.
}
\tag{26}
$$

Equality in (25) requires $k=0,-1$ almost surely, so equality in (26) holds precisely for the triangle. Under the compact bound (2), moment convergence is automatic along weakly convergent subsequences; this proves the alternative second-moment selection statement.

More generally, let $\varphi$ be convex on $[-R,R]$, which necessarily contains $[-1,1]$ whenever (23) is possible. The line through $(x-1,\varphi(x-1))$ and $(x,\varphi(x))$ lies below $\varphi$ at every other point of $x+\mathbb Z$. Its conditional expectation at mean zero is

$$
(1-x)\varphi(x)+x\varphi(x-1).
$$

Hence

$$
\boxed{
\int\varphi(r)\,d\mu(r)
\ge\int_{-1}^{1}\varphi(r)(1-|r|)\,dr.
}
\tag{27}
$$

This establishes the convex-order statement directly. For a strictly convex cost, equality requires the triangular lift law. Also, any closed interval containing the support of $\mu$ must have lower endpoint at most $-1$ and upper endpoint at least $1$: for almost every folded $x$, (23) requires both a negative and a positive lift, and their closest possible values are $x-1$ and $x$.

## Consequence for the nonlinear problem

The [variable-density microscopic construction](finite-beta-microscopic-triangular-matching-30.md) already provides a vanishing Euclidean force remainder with triangular limit. The result here is different: it proves that the triangular law is forced for every bounded, vanishing-height exact or approximate stationary sequence in the minimal support interval, without using that construction or a cell decomposition.

A global existence argument can therefore aim first to obtain exact critical points in a bounded region with imaginary height tending to zero, together with either minimal support or the minimal second moment. It need not separately solve the macroscopic density-selection problem. The remaining compactness, existence, and microscopic correction are substantive obligations: equations (10) constrain stationary sequences but do not produce one, and small moment residuals do not imply small individual forces. No physical-cycle incidence, integrated contribution, or signed coefficient-window entropy follows from this theorem.
