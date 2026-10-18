# Quantitative size of the finite positive current lift

The finitely many lifts of $P_{m,0}e_i$, $1\leq i\leq m$, can be chosen with coefficient norm at most $\exp(Cm^2)$ on every fixed positive strict parameter torus. The argument uses the orthogonal shuffle pairing to extract each positive PBW coefficient, and the already controlled quadrant current expansion to put that pairing in a genuine nested contour form. It avoids estimating the inverse of a matrix whose dimension grows with $m$. This is a new derivation and awaits independent review.

## Statement and input

Fix

$$
|q|=Q,\qquad |u|=U,\qquad 0<Q,U<1,
\qquad s=qu,\quad S=QU.
$$

Use Neguț's shuffle normalization

$$
\omega(x)=\frac{(x-1)(x-s)}{(x-q)(x-u)},
\qquad
\alpha_j=\frac{(q^j-1)(u^j-1)(s^{-j}-1)}{j},
$$

and let

$$
\mathscr S_m(A)=\operatorname{Sym}\left[
A(z_1,\ldots,z_m)\prod_{a<b}\omega(z_a/z_b)
\right].
$$

Here $\operatorname{Sym}$ is the sum over permutations, so a monomial with exponent vector $(r_1,\ldots,r_m)$ represents the ordered current word $E_{r_1}\cdots E_{r_m}$.

Two algebraic inputs are needed.

* The positive slope argument in [ward-positive-slope.md](ward-positive-slope.md) places $F_{m,i}:=P_{m,0}e_i$ in the span of increasing-slope PBW paths whose roots $(k_a,d_a)$ satisfy $k_a,d_a>0$, $\sum_a k_a=m$, and $\sum_a d_a=i$.
* The quantitative quadrant induction gives a current lift $B_{k,d}$ of every primitive $P_{k,d}$ with $k,d>0$, all its exponents nonnegative, of total degree $d$, and with

$$
\|B_{k,d}\|_1\leq K^{k-1}(k!)^8,
\tag{1}
$$

where $K\geq1$ depends only on $Q,U$. An explicit proof is given in [ward-source-growth.md, Quadrant recursion](ward-source-growth.md#quadrant-recursion), equations (5)–(8), with

$$
K=\frac{16+8^7}{(1-Q)(1-U)(1-QU)}.
$$

That proof bounds the commutator scalar mass by $16g/c_0$ and the ray-polynomial scalar mass by $8^7g^8/c_0$, where $g=\gcd(k,d)$ and $c_0=(1-Q)(1-U)(1-QU)$. Every recursive term splits $k$ into at least two positive horizontal sizes, so the factorial-product bound $\prod_j k_j!\leq(k-1)!$ closes (1). For the conclusion below, the weaker estimate $\|B_{k,d}\|_1\leq\exp(Ck^2)$ is already sufficient.

Under these inputs, there are homogeneous ordinary polynomials $A_{m,i}$ of degree $i$ with

$$
\boxed{\qquad
\mathscr S_m(A_{m,i})=P_{m,0}e_i,
\qquad
\sup_{|q|=Q,\,|u|=U}\|A_{m,i}\|_1
\leq \exp(C_{Q,U}m^2),
\qquad 1\leq i\leq m.
\qquad}
\tag{2}
$$

The construction uses rational functions of the parameters already present in the primitive lifts and the PBW pairing. The estimate is simultaneous in both parameter phases.

## Pairing with a controlled current word

The pairing and its nested contour prescription are [Neguț, The Shuffle Algebra Revisited, equations (4.6)–(4.7)](https://arxiv.org/html/1209.3349v3#S4.SS3). In the notation here, for $\sum_jr_j=i$,

$$
\left(E_{r_1}\cdots E_{r_m},F\right)
=\alpha_1^{-m}\int_{|v_1|\ll\cdots\ll|v_m|}
\frac{v_1^{r_1}\cdots v_m^{r_m}
F(v_1^{-1},\ldots,v_m^{-1})}
{\prod_{a>b}\omega(v_a/v_b)}
\prod_{j=1}^m\frac{dv_j}{2\pi\mathrm i v_j}.
\tag{3}
$$

Only the first slot needs a current lift to use this formula. In particular, taking the controlled PBW path in the first slot and the explicit rational function $F_{m,i}$ in the second does not assume the desired lift of $F_{m,i}$.

Set

$$
R=\frac4S,
\qquad |v_j|=R^j,
\qquad z_j=v_j^{-1}.
\tag{4}
$$

These contours lie in the prescribed nested chamber uniformly in the parameter phases. Every ratio of distinct $v$ variables, or distinct $z$ variables, has modulus either at most $R^{-1}$ or at least $R$. On either region,

$$
|\omega(x)|\leq3,
\qquad |\omega(x)^{-1}|\leq3.
\tag{5}
$$

Indeed, if $|x|\geq R$, divide all four linear factors by $x$ and use $R\geq4$. If $|x|\leq R^{-1}=S/4$, use $|x|\leq Q/4,U/4,S/4$. Each quotient is then bounded by $(5/4)^2/(3/4)^2=25/9<3$. This also shows directly that no pole meets a contour.

If every $r_j\geq0$, then

$$
\left|\prod_jv_j^{r_j}\right|
=R^{\sum_jjr_j}
\leq R^{mi}
\leq R^{m^2}.
\tag{6}
$$

Consequently, any uniform bound for $F_{m,i}(z)$ on (4) gives a coefficient bound for the pairing with every relevant current word.

## Explicit primitive bound

The explicit primitive formula in [Neguț, Theorem 1.1](https://arxiv.org/html/1209.3349v3#Thmtheorem1.1), specialized to vertical degree zero, is

$$
P_{m,0}(z)
=c_m\operatorname{Sym}\left[
\frac{\displaystyle\sum_{j=1}^m s^{m-j}\frac{z_m}{z_j}}
{\displaystyle\prod_{j=1}^{m-1}(1-sz_{j+1}/z_j)}
\prod_{a<b}\omega(z_a/z_b)
\right],
\qquad
c_m=\frac{(q-1)^m(1-u)^m}{(q^m-1)(1-u^m)}.
\tag{7}
$$

The telescoping quotients in the general formula produce the numerator displayed here. Put $H=(1-Q)(1-U)>0$. On (4), every permuted summand satisfies

$$
|c_m|\leq\frac{4^m}{H},
\qquad
\left|\sum_{j=1}^m s^{m-j}\frac{z_m}{z_j}\right|
\leq mR^{m-1},
\qquad
|1-sz_{j+1}/z_j|^{-1}\leq\frac43.
\tag{8}
$$

For the last estimate, the modulus of $sz_{j+1}/z_j$ is either at most $1/4$ or at least $4$. There are $m!$ permutation summands, and $|e_i(z)|\leq\binom miR^{-i}\leq2^m$. Thus

$$
\sup_{(4)}|F_{m,i}(z)|
\leq
\frac{8^m}{H}\,m!\,mR^{m-1}
\left(\frac43\right)^{m-1}
3^{m(m-1)/2}.
\tag{9}
$$

Let

$$
a=(1-Q)(1-U)(1-S)>0.
$$

Since $|\alpha_1|\geq a/S$, equations (3), (5), (6), and (9) imply the common word bound

$$
\left|\left(E_{r_1}\cdots E_{r_m},F_{m,i}\right)\right|
\leq J_m,
\tag{10}
$$

where one may take

$$
J_m=
\frac1H\left(\frac{8S}{a}\right)^m
m!\,mR^{m^2+m-1}
\left(\frac43\right)^{m-1}
3^{m(m-1)}.
\tag{11}
$$

In particular,

$$
\log J_m\leq C_{Q,U}m^2+C\,m\log(m+1).
\tag{12}
$$

## PBW coefficient bound

Write the positive PBW expansion as

$$
F_{m,i}=\sum_{\mathcal C}c_{\mathcal C}P_{\mathcal C},
\qquad
P_{\mathcal C}=P_{k_1,d_1}\cdots P_{k_\ell,d_\ell}.
\tag{13}
$$

Concatenating the primitive lifts in (1) gives a polynomial lift $B_{\mathcal C}$ with

$$
\|B_{\mathcal C}\|_1
\leq K^{m-\ell}\prod_{a=1}^\ell(k_a!)^8
\leq K^m(m!)^8=:W_m.
\tag{14}
$$

All its monomials have nonnegative exponents summing to $i$. Equation (10) therefore gives

$$
|(P_{\mathcal C},F_{m,i})|\leq W_mJ_m.
\tag{15}
$$

The slope PBW basis is orthogonal for this pairing; see [Neguț, Proposition 5.7](https://arxiv.org/html/1209.3349v3#S5.SS3). For ordinary powers of a repeated primitive root, the bialgebra pairing gives the usual multiplicity factorial: if the root $v$ occurs $b_v$ times and $g_v$ is the gcd of its coordinates, then

$$
(P_{\mathcal C},P_{\mathcal C})
=\prod_v b_v!\,\alpha_{g_v}^{-b_v}.
\tag{16}
$$

Equivalently, one may use divided-power PBW factors and adjust the same factorials between the coefficient and the basis. For the ordinary-product convention, the factorials improve the inverse-norm upper bound. Since

$$
|\alpha_g|\leq8S^{-g}/g\leq8S^{-g},
\qquad \sum_vb_vg_v\leq m,
$$

orthogonality yields

$$
|c_{\mathcal C}|
=\left|\frac{(P_{\mathcal C},F_{m,i})}
{(P_{\mathcal C},P_{\mathcal C})}\right|
\leq\left(\frac8S\right)^mW_mJ_m.
\tag{17}
$$

This is where the contour argument replaces quantitative PBW straightening.

## Assembly of the finite lift

The number of eligible sorted PBW paths is bounded by the number of all ordered pairs of positive compositions of $m$ and $i$ of the same length. Thus

$$
\#\{\mathcal C\}
\leq\sum_{\ell=1}^{\min(m,i)}
\binom{m-1}{\ell-1}\binom{i-1}{\ell-1}
=\binom{m+i-2}{m-1}
\leq4^m.
\tag{18}
$$

Define

$$
A_{m,i}=\sum_{\mathcal C}c_{\mathcal C}B_{\mathcal C}.
\tag{19}
$$

Its shuffle image is $F_{m,i}$, and it is an ordinary homogeneous polynomial of degree $i$. Combining (14), (17), and (18),

$$
\boxed{\qquad
\|A_{m,i}\|_1
\leq 4^m\left(\frac8S\right)^m
K^{2m}(m!)^{16}J_m
\leq\exp\!\left(C_{Q,U}m^2+C\,m\log(m+1)\right).
\qquad}
\tag{20}
$$

Absorbing $m\log(m+1)$ into a constant times $m^2$ proves (2).

Both uses of the quadrant lift are essential but noncircular: the first turns a known positive primitive PBW path into the current-word first slot of (3); the second reconstructs the requested source from its now bounded PBW coefficients. No unknown source lift is used in the estimate. The remaining analytic radius loss and the thermal contraction problem are separate from this finite coefficient bound.

## Universal quadratic base

The explicit contour estimate in [ward-source-growth.md](ward-source-growth.md), equations (19) and (2), gives the following convenient upper bound for the same finite lifts:

$$
\|A_{m,i}\|_1\leq
D^{-1}m(m!)^{17}H^m\left(\frac{16}{QU}\right)^{m^2},
\qquad
D=(1-Q)(1-U),
\qquad
H=\frac{300K^2}{D(1-QU)}.
\tag{21}
$$

Choose auxiliary radii $Q,U\geq1/2$, which is compatible with extraction at any smaller strict target radii. Then $16/(QU)\leq64$. The inequalities

$$
m\log H\leq m^2+(\log H)^2/4,
\qquad \log(m!)\leq m^2,
\qquad\log m\leq m^2
$$

turn (21) into

$$
\boxed{\qquad
\|A_{m,i}\|_1\leq C(Q,U)e^{25m^2},
\qquad
C(Q,U)=D^{-1}\exp[(\log H)^2/4].
\qquad}
\tag{22}
$$

The coefficient $25$ is universal as the auxiliary radii approach one; their dependence is confined to the common prefactor $C(Q,U)$. This is a quadratic-exponential estimate, not a linear-exponential estimate in $m$. The same quantitative source note supplies the explicit analytic reserve $\delta_m=1/(16m)$ and keeps the coefficient prefactor separate from the thermal summation exponent.
