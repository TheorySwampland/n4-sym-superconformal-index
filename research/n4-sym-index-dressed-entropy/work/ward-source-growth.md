# Quantitative growth of the positive-current source lift

The finite lift in [ward-positive-slope.md](ward-positive-slope.md) can be bounded as the mode size grows. Its coefficient norm is at most exponential in $m^2$, and its analytic radius reserve is only linear in $m$. The large coefficient prefactor does not enter the exponent of the thermal summation variable. These estimates concern the source lift; they do not by themselves give the complete variable-mark Ward bound. The new derivation awaits independent review.

## Statement

Fix positive strict parameter radii

$$
0<Q,U<1,
\qquad |q|=Q,\quad |u|=U,
$$

and put

$$
A=QU,\qquad D=(1-Q)(1-U),\qquad c_0=D(1-A),
$$

$$
K=\frac{16+8^7}{c_0},\qquad
H=\frac{300K^2}{c_0},\qquad
T=\frac{16}{A}.
\tag{1}
$$

Let $\mathscr S_m$ be the polynomial-to-current shuffle map from [ward-positive-slope.md](ward-positive-slope.md), so that the monomial $z_1^{r_1}\cdots z_m^{r_m}$ represents the ordered current word $E_{r_1}\cdots E_{r_m}$. For every $1\leq i\leq m$, there is a homogeneous degree-$i$ polynomial $A_{m,i}$ in nonnegative powers such that

$$
\mathscr S_m(A_{m,i})=P_{m,0}e_i,
\qquad
\boxed{\quad
\|A_{m,i}\|_1\leq B_m
:=D^{-1}m(m!)^{17}H^mT^{m^2}.
\quad}
\tag{2}
$$

All constants and bounds are uniform in both parameter phases. In particular,

$$
B_m\leq\exp\!\left[C_{Q,U}m^2\right].
\tag{3}
$$

The analytic lift $\mathcal L_m:g\mapsto A_g$ can be chosen linear, degree preserving, and with

$$
\mathscr S_m(A_g)=P_{m,0}g,
\qquad A_g(0)=0,
$$

$$
\boxed{\quad
\|A_g\|_{R/(16m)}
\leq\frac{2B_m}{3m}
\sup_{|z_j|\leq R}|g(z)|
\quad}
\tag{4}
$$

for every symmetric analytic $g$ with $g(0)=0$. The coefficient norm is $\|\sum_\alpha a_\alpha z^\alpha\|_r=\sum_\alpha|a_\alpha|r^{|\alpha|}$.

The proof uses the positive PBW support already established in the source note. A detailed alternative account of the pairing step is [ward-finite-lift-size.md](ward-finite-lift-size.md).

## Quadrant recursion

Use Neguț's normalization

$$
\alpha_j=\frac{(q^j-1)(u^j-1)((qu)^{-j}-1)}j.
$$

Uniformly on the chosen torus,

$$
|\alpha_j|\leq\frac{8A^{-j}}j,
\qquad
|\alpha_j|^{-1}\leq\frac{jA^j}{c_0}.
\tag{5}
$$

Let $L_k$ be a bound for the coefficient norm of a representation of every $P_{k,d}$, $d>0$, by exactly $k$ currents $E_r$ with $r\geq0$. The positive-quadrant construction in [ward-positive-slope.md](ward-positive-slope.md) gives the recurrence explicitly. For $g=\gcd(k,d)$, a quasi-empty triangle with positive horizontal edge lengths expresses

$$
P_{k,d}=\frac{\alpha_1}{\alpha_g}
[P_{a,b},P_{k-a,d-b}]
-\frac1{\alpha_g}
\sum_{\substack{\sum j\mu_j=g\\\sum\mu_j\geq2}}
\prod_{j<g}\frac{\alpha_j^{\mu_j}}{\mu_j!}
P_{jk/g,jd/g}^{\mu_j},
\tag{6}
$$

up to the harmless sign of the first term. Both horizontal edge lengths are smaller than $k$. Any edge of vertical degree zero is the single current $E_0$, whose norm is one.

The scalar mass of the commutator term, including its two products, is at most $16g/c_0$. For the ray-polynomial part, (5) cancels the entire factor $A^{-g}$ against the inverse $\alpha_g$, giving

$$
\begin{aligned}
\frac1{|\alpha_g|}
\sum_{\sum j\mu_j=g}
\prod_j\frac{|\alpha_j|^{\mu_j}}{\mu_j!}
&\leq\frac{g}{c_0}[t^g]
\exp\left(\sum_{j\geq1}\frac{8t^j}{j}\right)\\
&=\frac{g}{c_0}\binom{g+7}{7}
\leq\frac{8^7g^8}{c_0}.
\end{aligned}
\tag{7}
$$

Including the one-part term in this estimate only enlarges the actual remainder. Every recursive product in (6) splits the horizontal size $k$ into at least two positive integers $k_1,\ldots,k_s$. Thus

$$
\prod_{j=1}^s k_j!\leq(k-1)!,
\qquad
\sum_{j=1}^s(k_j-1)\leq k-2.
$$

Equations (6)–(7) therefore close the induction

$$
\boxed{\qquad
L_k\leq K^{k-1}(k!)^8,
\qquad k\geq1,
\qquad}
\tag{8}
$$

starting from $L_1=1$. This bound is uniform in the vertical degree $d>0$. It is stronger than the quadratic-exponential bound ultimately needed.

## Pairing estimate

Let $F=P_{m,0}e_i$, $1\leq i\leq m$. The strict lower-slope argument in the source note expands $F$ in positive PBW paths

$$
F=\sum_C c_C P_C,
\qquad
P_C=P_{k_1,d_1}\cdots P_{k_s,d_s},
\qquad k_j,d_j\geq1,
$$

$$
\sum_jk_j=m,\qquad\sum_jd_j=i.
\tag{9}
$$

The pairing and primitive formula used here are [Neguț, *The Shuffle Algebra Revisited*](https://arxiv.org/html/1209.3349v3), equations (4.7), (5.8), and Theorem 1.1. Put the PBW path in the first argument of the pairing. By (8), it has a nonnegative-current polynomial lift $A_C$ with

$$
\|A_C\|_1\leq\prod_jL_{k_j}\leq L_m.
\tag{10}
$$

Neguț's definition of the pairing then gives directly

$$
(P_C,F)
=\frac1{\alpha_1^m}
\int_{|w_1|\ll\cdots\ll|w_m|}
\frac{A_C(w)F(w_1^{-1},\ldots,w_m^{-1})}
{\prod_{a>b}\omega(w_a/w_b)}
\prod_{j=1}^m\frac{dw_j}{2\pi i w_j}.
\tag{11}
$$

This is the defining integral for each current word, extended linearly. It does not replace the general normal-ordered rational pairing by an unproved contour deformation.

Choose

$$
S=8/A,
\qquad |w_j|=S^{j-m},
\qquad z_j=w_j^{-1}.
\tag{12}
$$

Every ratio of two distinct variables has modulus at most $S^{-1}$ or at least $S$. In either range,

$$
|\omega(x)|,\ |\omega(x)^{-1}|
\leq81/49<2,
\qquad
\omega(x)=\frac{(x-1)(x-qu)}{(x-q)(x-u)}.
\tag{13}
$$

For small $x$, write the expression as $(1-x)(1-x/(qu))/[(1-x/q)(1-x/u)]$; each nonconstant argument has modulus at most $1/8$. For large $x$, divide all four factors by $x$ and use the same estimate. Also every chain denominator in the primitive formula obeys

$$
|1-qu\,z_{\sigma(j+1)}/z_{\sigma(j)}|^{-1}
\leq8/7.
\tag{14}
$$

At vertical degree zero the numerator of that primitive formula telescopes to

$$
\sum_{a=0}^{m-1}(qu)^a\frac{z_m}{z_{m-a}},
$$

whose modulus is at most $mS^{m-1}$ for every permutation of the variables. The primitive prefactor has modulus at most $4^m/D$. Including the $m!$ summands of an unnormalized symmetrization therefore gives

$$
|P_{m,0}(w^{-1})|
\leq\frac{m\,m!}{D}
4^m(8/7)^{m-1}S^{m-1}
2^{m(m-1)/2}.
\tag{15}
$$

The same bound is valid if a normalized symmetrization is used. Moreover,

$$
|e_i(w^{-1})|\leq2^mS^{(m-1)i},
\qquad |A_C(w)|\leq\|A_C\|_1,
$$

because every $|w_j|\leq1$ and the current exponents are nonnegative. Combining (5), (10)–(15) yields

$$
\begin{aligned}
|(P_C,F)|\leq{}&
L_m\frac{m\,m!}{D}\,
8^m(8/7)^{m-1}(A/c_0)^m\\
&\times S^{(m-1)(i+1)}2^{m(m-1)}.
\end{aligned}
\tag{16}
$$

The orthogonal PBW norm has reciprocal bounded by

$$
|(P_C,P_C)|^{-1}
\leq\prod_j|\alpha_{\gcd(k_j,d_j)}|
\leq(8/A)^m.
\tag{17}
$$

The usual repeated-root factorials in the norm only improve this reciprocal bound. Thus orthogonal coefficient extraction cancels the factor $A^m$ in (16).

The number of eligible paths in (9) is at most the number of ordered positive compositions of both totals with a common number of parts:

$$
\#C\leq\sum_s\binom{m-1}{s-1}\binom{i-1}{s-1}
=\binom{m+i-2}{m-1}\leq4^{m-1}.
\tag{18}
$$

Finally lift each $P_C$ a second time using (10). Equations (16)–(18) give the explicit bound

$$
\begin{aligned}
\|A_{m,i}\|_1\leq{}&
\frac{m(m!)^{17}}D K^{2m-2}4^{m-1}64^m
(8/7)^{m-1}c_0^{-m}\\
&\times S^{m^2-1}2^{m(m-1)}.
\end{aligned}
\tag{19}
$$

The simpler $B_m$ in (2) dominates (19), since $4\cdot64\cdot8/7<300$ and $2S=T$. This proves (2)–(3).

## Explicit analytic reserve

Use elementary coordinates $s_i=e_i(z)$ and their weighted radii

$$
|s_i|\leq(R/4)^i.
\tag{20}
$$

On $|x|=R/2$, the sum of the moduli of the lower terms of $x^m-s_1x^{m-1}+\cdots+(-1)^m s_m$, divided by $|x|^m$, is at most $\sum_{i=1}^m2^{-i}<1$. Hence every root lies in $|x|<R/2$. The elementary-coordinate descent $g(z)=G(e_1(z),\ldots,e_m(z))$ is therefore holomorphic on (20), with $|G|\leq M:=\sup_{|z_j|\leq R}|g(z)|$.

As in the source note, assign each nonconstant monomial of $G$ to its first nonzero elementary-coordinate exponent, obtaining $G=\sum_i s_iG_i$. Cauchy's estimate and

$$
r=R/(16m),\qquad
x_i:=\frac{\|e_i\|_r}{(R/4)^i}
=\binom mi(4r/R)^i\leq4^{-i}
$$

give

$$
\|G_i(e(z))\|_r
\leq M(4/R)^i\prod_{j=1}^m(1-x_j)^{-1}
\leq2M(4/R)^i.
\tag{21}
$$

Indeed, the logarithm of the infinite product majorant is at most $\sum_j4^{-j}/(1-4^{-j})\leq4/9<\log2$. The lift $A_g=\sum_iA_{m,i}G_i(e(z))$ thus obeys

$$
\|A_g\|_r
\leq2MB_m\sum_{i=1}^m(4m)^{-i}
\leq\frac{2B_m}{3m}M,
$$

proving (4). No parameter-dependent reserve or exponentially shrinking reserve is needed in this step.

## Thermal source scale

For the original ratio

$$
r(v)=\frac{1-\xi v}{1-qu\xi v},\qquad |\xi|\leq1,
$$

one has $|r(v)-1|\leq4|v|$ on $|v|\leq1/8$. Hence $|\log r(v)|\leq8|v|$ there. With

$$
g_n(z)=\prod_{j=1}^m r(z_j)^n-1,
\qquad R=16m\eta\leq1/8,
$$

the elementary exponential estimate and (4) give

$$
\boxed{\quad
\|\mathcal L_m(g_n)\|_\eta
\leq128B_m\,m n\eta\,
\exp(128m^2n\eta).
\quad}
\tag{22}
$$

The numerical constants are deliberately enlarged. In particular, the factor $B_m$ stays outside the exponential in $n$.

For $|h|=e^{-\varepsilon}$, $0<\varepsilon\leq1$, the complete $m$-cell thermal inverse carries $|h|^{mn}=e^{-m\varepsilon n}$. Choosing

$$
\eta\leq\frac{\varepsilon}{256m}
\tag{23}
$$

leaves a decay factor $e^{-m\varepsilon n/2}$ after (22). The identity $\sum_{n\geq1}ne^{-xn}=1/(4\sinh^2(x/2))\leq x^{-2}$ then gives

$$
\sum_{n\geq1}|h|^{mn}\|\mathcal L_m(g_n)\|_\eta
\leq\frac{512B_m\eta}{m\varepsilon^2}.
\tag{24}
$$

At equality in (23), the right-hand side is $2B_m/(m^2\varepsilon)$.

For a general analytic cell ratio $f$ with $f(0)=1$ and $|f(v)-1|\leq L|v|$, the same proof replaces the numerical rate $128m^2$ by a constant times $Lm^2$, on a disc where $L|v|\leq1/2$. This is the form needed for $f(v)=r(v)\prod_j\zeta(v/z_j)$ after absorbing Cartan factors into the thermal density. The dependence of $L$ on the number and radii of those current insertions is a separate part of the complete Ward estimate.

## Uniform quadratic base

The source construction may be made on auxiliary parameter radii with $Q,U\geq1/2$, as allowed by subsequent extraction at smaller target radii. Then $T\leq64$. Write $\ell_H=\log H$. Since

$$
m\ell_H\leq m^2+\ell_H^2/4,
\qquad \log(m!)\leq m\log m\leq m^2,
\qquad \log m\leq m^2,
$$

equation (2) implies

$$
\boxed{\quad
B_m\leq C(Q,U)e^{25m^2},
\qquad
C(Q,U)=D^{-1}\exp\left[(\log H)^2/4\right].
\quad}
\tag{25}
$$

Thus the coefficient $25$ is independent of how the auxiliary radii approach one. The prefactor may diverge arbitrarily there. Equation (25) is a universal quadratic-exponential base; it does not claim the stronger linear-exponential form $C(Q,U)C_*^m$.

## Growing-tail consequence and remaining input

For a list of source modes $m_1,\ldots,m_s$ with $\sum_jm_j\leq b$, the explicit formula (2) gives a product cost at most $\exp[C_{Q,U}b^2+O(b\log(b+2))]$. The radii lost by these source lifts alone contribute a product of at most $(16b)^s$. If a complete contraction argument instead reuses a mode of size comparable with $b$ at each of $O(b)$ stages, the available bound is the larger $\exp[O_{Q,U}(b^3)]$. Which budget applies must be tracked in that argument; the source theorem does not decide it.

A coarse moment-constant form of the representation reduction in [ward-variable-tail.md](ward-variable-tail.md) is

$$
\frac{\|X_{(d-b,\tau)}\|}{p(d)\,f^{(d-b,\tau)}}
\leq4M_b\,b!\,d^{-b/2}\exp[O(b^2/d+b/d)],
\tag{26}
$$

where $M_b$ is a normalized complete moment constant. If the other parts of the Ward proof give $M_b\leq\exp(Cb^2)$ with compatible validity thresholds, (26) allows $b=o(\log d)$. A cubic bound $M_b\leq\exp(Cb^3)$ instead allows $b=o(\sqrt{\log d})$. These are conditional consequences of the coarse constant estimate, not upper limits on the useful range of the source theorem. The more precise interface in the linked note estimates the difference from the scalar trace directly, retains its stretched-exponential suppression, and can support larger ranges when combined with the complete thermal error estimate.

To turn this source result into an unconditional growing-tail theorem, one must still quantify the lowering-current construction, the number of uses of each source lift, the nested Cartan radii, the low-Durfee finite-word estimate, and the degree threshold needed for every high-Durfee contour condition. None of these costs should be hidden inside the coefficient $B_m$ proved here.
