# Positive-current lift of an active power-sum mode

This note supplies a finite algebraic and analytic lift of the dressing source of every fixed power-sum mode. It does not prove the complete multimode thermal Ward estimate: the contraction of a primitive lowering mode and the ensuing cutoff reduction must still be supplied. The derivation is new and awaits independent review.

## Statement

Work over the generic parameter field of the shuffle algebra and fix a horizontal degree $m\geq1$. Let $P_{m,0}(z_1,\ldots,z_m)$ be the primitive slope-zero shuffle element representing multiplication by $p_m$. Let

$$
\mathscr S_m(A)
=\operatorname{Sym}\left[A(z_1,\ldots,z_m)
\prod_{i<j}\omega(z_i/z_j)\right]
$$

be the map sending a monomial $z_1^{r_1}\cdots z_m^{r_m}$ to the ordered product $E_{r_1}\cdots E_{r_m}$ of one-cell raising modes. A fixed normalization factor in this map makes no difference to the assertions below.

There are homogeneous ordinary polynomials $A_{m,i}(z_1,\ldots,z_m)$ of degree $i$, for $1\leq i\leq m$, such that

$$
\boxed{\qquad
\mathscr S_m(A_{m,i})=P_{m,0}e_i(z_1,\ldots,z_m).
\qquad}
\tag{1}
$$

Consequently, every symmetric analytic function $g$ with $g(0)=0$ has an analytic lift $A_g$, containing only nonnegative powers of the individual variables and satisfying

$$
\mathscr S_m(A_g)=P_{m,0}g,
\qquad A_g(0)=0.
\tag{2}
$$

For each fixed set of parameters where the finitely many polynomials in (1) are finite, this lift can be chosen with a fixed loss of radius:

$$
\boxed{\qquad
\|A_g\|_{\delta_m R}
\leq C_m\sup_{|z_j|\leq R}|g(z)|,
\qquad 0<R<R_0.
\qquad}
\tag{3}
$$

Here $\|\sum_\alpha a_\alpha z^\alpha\|_r=\sum_\alpha|a_\alpha|r^{|\alpha|}$, and $0<\delta_m<1$ is independent of $R$ and $g$. The constant is locally uniform on any parameter set on which the finitely many coefficients in (1) are uniformly bounded.

For the dressing $r(v)=(1-\xi v)/(1-qu\xi v)$, set

$$
g_n(z)=\prod_{j=1}^m r(z_j)^n-1.
$$

At fixed strict parameter radii, (3) gives an analytic nonnegative-current source

$$
\mathsf R_\xi^n p_m\mathsf R_\xi^{-n}-p_m
=\sum_{r_1,\ldots,r_m\geq0}
a_{n;r_1,\ldots,r_m}E_{r_1}\cdots E_{r_m},
\tag{4}
$$

with

$$
a_{n;0,\ldots,0}=0,
\qquad
\sum_{r_1,\ldots,r_m\geq0}|a_{n;r_1,\ldots,r_m}|
\eta^{r_1+\cdots+r_m}
\leq C_m n\eta\exp(C_m n\eta)
\tag{5}
$$

for sufficiently small $\eta$. The finite parameter denominators in (1) can be chosen from cyclotomic normalization factors; the argument below therefore makes (5) uniform on every fixed positive strict parameter torus.

More generally, let $f$ be analytic near zero, with $f(0)=1$, and let $V_f$ be the diagonal content-product operator

$$
(V_f)_\lambda=\prod_{\square\in\lambda}f(\chi_\square).
$$

Whenever these products and their inverse are defined, or formally in the content variables, every integer $n\geq1$ has a source lift

$$
\operatorname{Ad}(V_f)^n(p_m)-p_m
=\sum_{r_1,\ldots,r_m\geq0}a_{f,n;r_1,\ldots,r_m}
E_{r_1}\cdots E_{r_m},
\tag{5a}
$$

with zero constant coefficient and

$$
\boxed{\quad
\sum_{r_1,\ldots,r_m\geq0}|a_{f,n;r_1,\ldots,r_m}|
(\delta_mR)^{r_1+\cdots+r_m}
\leq C_m\sup_{|z_j|\leq R}
\left|\prod_{j=1}^m f(z_j)^n-1\right|.
\quad}
\tag{5b}
$$

The lift is linear in the active symmetric symbol and preserves each total content degree. In particular it commutes with simultaneous content scaling. It therefore applies uniformly to $f(v)=r(v)\prod_j\zeta(v/z_j)$ on nested content discs where these factors are analytic. If $f-1=O(\varepsilon)$ there, its right-hand side is $O(n\varepsilon e^{Cn\varepsilon})$. The constants implicit in this last estimate must be chosen with the strict margin required by the thermal geometric series; the finite lift only changes them by a fixed factor depending on $m$.

## Reflected slope criterion

The source input is [Neguț, *The Shuffle Algebra Revisited*](https://arxiv.org/html/1209.3349v3), Remark 2.10, Proposition 3.5, and Theorem 1.1. These identify primitive shuffle elements by their strict proper-cluster asymptotic and identify the slope filtration with the convex-path PBW filtration. The identification of $P_{m,0}$ with multiplication by $p_m$ is also stated in [Neguț, *The m/n Pieri rule*](https://arxiv.org/html/1407.5303v5), equations (3.14)–(3.16).

Call a homogeneous shuffle element $F$ lower-bounded by $\nu$ if

$$
F(tz_1,\ldots,tz_j,z_{j+1},\ldots,z_k)
=O(t^{\nu j})\qquad(t\to0)
\tag{6}
$$

for every $1\leq j\leq k$, with the other variables generic. The inversion $JF(z)=F(z_1^{-1},\ldots,z_k^{-1})$ is a shuffle anti-isomorphism. It reverses the homogeneous degree and changes (6) into Neguț's upper-slope condition with slope $-\nu$. Its action on a primitive element is a nonzero scalar multiple of $P_{k,-d}$: this follows directly from minimality and homogeneity, so no explicit primitive formula is required.

Reflecting the slope-PBW theorem therefore gives

$$
\boxed{\quad
F\text{ satisfies (6)}
\Longleftrightarrow
F\text{ is a linear combination of ordered products of }P_{k_j,d_j}
\text{ with }d_j\geq\nu k_j.
\quad}
\tag{7}
$$

The expression is finite at fixed total horizontal and vertical degrees. At $\nu=0$, this is precisely the nonnegative-vertical cone inside the raising half of the algebra.

For $P_{m,0}$, strict minimality at infinity and total degree zero imply

$$
P_{m,0}(tz_1,\ldots,tz_j,z_{j+1},\ldots,z_m)\longrightarrow0
\qquad(0<j<m).
\tag{8}
$$

Indeed, homogeneity changes this limit into the infinity limit for the complementary cluster. Since the rational function has integer exponents, its vanishing order in $t$ is at least one.

Let $Q_d$ be any ordinary symmetric homogeneous polynomial of degree $d>0$. Multiplication by $Q_d$ preserves every proper-cluster zero in (8), while scaling all variables gives order $d$. Hence

$$
P_{m,0}Q_d\text{ is lower-bounded by }1/m.
\tag{9}
$$

By (7), its PBW expression contains only factors $P_{k_j,d_j}$ with $d_j>0$. This is stronger than merely asserting positive total vertical degree. In particular, the active source cannot hide a negative-content factor compensated by a more positive factor.

For a product of horizontal primitive modes, ordinary analytic dressing still preserves lower bound zero. An active homogeneous coefficient then has nonnegative vertical PBW factors and at least one positive factor. The stronger statement (9) is special to the single primitive source and is what permits the finite lift below.

## Generation in the positive quadrant

Every primitive element $P_{k,d}$ with $k\geq1$ and $d>0$ is a linear combination of words

$$
E_{r_1}\cdots E_{r_k},\qquad r_j\geq0,
\qquad r_1+\cdots+r_k=d.
\tag{10}
$$

Here is an induction on $k$ using the quasi-empty-triangle relation of the elliptic Hall algebra. The case $k=1$ is $P_{1,d}=E_d$. Write

$$
g=\gcd(k,d),\qquad (K,D)=(k/g,d/g).
$$

If $K\geq2$, choose the unique $a$ with $1\leq a<K$ and $Da\equiv1\pmod K$, and put

$$
b=(Da-1)/K.
$$

Then $0\leq b<D$, and

$$
(k,d)=(a,b)+(k-a,d-b).
\tag{11}
$$

Both summands are primitive because their determinants with $(K,D)$ have absolute value one. The triangle with these edge vectors has area $g/2$ and $g+2$ boundary lattice points, so Pick's formula gives no interior lattice points. If $b=0$, then $Da=1$, hence $D=a=1$: the only zero-vertical edge in this construction is the allowed generator $E_0$.

If $K=1$, write $d=kr$ with $r\geq1$ and instead split

$$
(k,d)=(1,r-1)+(k-1,(k-1)r+1).
\tag{12}
$$

Again both edges are primitive, have positive horizontal degree less than $k$, and have nonnegative vertical degree. The triangle has area $k/2$ and $k+2$ boundary points, hence no interior points.

In either case the defining commutator relation produces, up to a fixed nonzero scalar, the element $\theta_{k,d}$. Along the primitive ray $(K,D)$,

$$
\theta_{k,d}
=\alpha_g P_{k,d}
+\text{a polynomial in }P_{jK,jD}\ (1\leq j<g).
\tag{13}
$$

The factors on the right of the remainder, and both factors in the commutator, have smaller horizontal degree. The induction hypothesis therefore solves for $P_{k,d}$ in the algebra generated by $E_r$, $r\geq0$. Every resulting word has exactly $k$ letters by horizontal homogeneity.

Combining (9) and (10) proves that $P_{m,0}Q_d$ has a polynomial preimage under $\mathscr S_m$, homogeneous of total degree $d$. Taking $Q_d=e_i$ proves (1).

The construction of (10) uses only finitely many horizontal recursion patterns for each fixed $k$. Its primitive normalization denominators involve $\alpha_j$ with $j\leq k$. This observation controls the quadrant-generation part; it is not, by itself, a bound on every coefficient of the preceding slope-PBW expansion.

## Analytic lift from finitely many elementary factors

This argument proves (3) without estimating an unbounded family of PBW coefficients. Fix the $m$ polynomials in (1).

Let $g$ be symmetric and holomorphic on a neighborhood of the closed polydisc $|z_j|\leq R$, and put $M=\sup|g|$. There is a holomorphic function $G$ of elementary coordinates such that

$$
g(z)=G(e_1(z),\ldots,e_m(z))
\tag{14}
$$

on a suitable smaller polydisc. For an elementary proof with explicit radii, choose a constant $c_m>0$ such that every polynomial

$$
x^m-s_1x^{m-1}+\cdots+(-1)^m s_m,
\qquad |s_i|\leq c_mR^i,
$$

has all roots in $|x|\leq R/2$. Such a choice follows by comparing the leading term with the other terms on $|x|=R/2$. Each symmetric Taylor truncation of $g$ is a polynomial in the $s_i$. Those polynomials converge uniformly on this weighted polydisc because the corresponding roots stay in $|z_j|\leq R/2$. Their limit is the required holomorphic $G$, with $|G|\leq M$.

Write

$$
G(s)=\sum_{\alpha\in\mathbb N^m}G_\alpha s^\alpha.
$$

Because $g(0)=0$, the coefficient $G_0$ vanishes. Assign each nonzero monomial to the first index $i$ with $\alpha_i>0$ and remove one factor $s_i$. This gives

$$
G(s)=\sum_{i=1}^m s_iG_i(s).
\tag{15}
$$

Cauchy's coefficient estimate on $|s_i|\leq c_mR^i$ and the bound

$$
\|e_i\|_r=\binom mi r^i
$$

show that, for a sufficiently small fixed $\delta_m>0$ and $r=\delta_mR$,

$$
\|G_i(e_1(z),\ldots,e_m(z))\|_r
\leq C_m M R^{-i}.
\tag{16}
$$

For example, choose $\delta_m$ so that $\binom mi\delta_m^i/c_m\leq1/2$ for all $i$; the remaining coefficient sum is bounded by a product of $m$ geometric series. Define

$$
A_g(z)=\sum_{i=1}^m A_{m,i}(z)\,
G_i(e_1(z),\ldots,e_m(z)).
\tag{17}
$$

The shuffle map is a module map over symmetric functions, so (1), (14), and (15) give (2). Each fixed $A_{m,i}$ is homogeneous of degree $i$, hence

$$
\|A_{m,i}\|_r=r^i\|A_{m,i}\|_1.
$$

These factors cancel $R^{-i}$ in (16), proving (3). Every term in (17) has positive total degree and nonnegative individual exponents.

The decomposition by the first nonzero elementary-coordinate exponent is fixed once and for all. If $g$ is homogeneous of total content degree $d$, its expression in elementary coordinates has weighted degree $d$, with $s_i$ assigned weight $i$. The corresponding $G_i$ has weighted degree $d-i$, so every summand in (17) has degree exactly $d$. This proves the degree-preserving and scaling assertions used in (5a)–(5b).

For $g=g_n$, the elementary estimate $r(z)=1+O(z)$ gives

$$
\sup_{|z_j|\leq R}|g_n(z)|
\leq C_m nR\exp(C_m nR).
\tag{18}
$$

Set $R=\eta/\delta_m$ in (3) and absorb the fixed radius loss into $C_m$. This proves (5).

The same argument works for any analytic one-cell dressing $f_n$ for which $f_n(0)=1$ and $\sup_{|z|\leq R}|f_n(z)-1|\leq CnR\exp(CnR)$. Thus it also applies to the additional analytic current-ratio factors that arise when Cartan products are absorbed into the thermal density.

## Parameter issue

An arbitrary rational presentation of a lift could introduce an inconvenient parameter denominator. Instead use the integral PBW basis of [Burban–Schiffmann, Proposition 6.3 and Section 6.3](https://arxiv.org/pdf/math/0505148). Put $\nu=(qu)^{-1/2}$ and $j=\gcd(x)$. Their integral root is $\widetilde t_x=t_x/[j]_\nu$, whereas their rescaled root, agreeing with Neguț's normalization, is $u_x=t_x/c_j$, with

$$
c_j=(q^{j/2}-q^{-j/2})(u^{j/2}-u^{-j/2})[j]_\nu/j.
$$

Consequently

$$
u_x=\frac{j}{(q^{j/2}-q^{-j/2})(u^{j/2}-u^{-j/2})}\widetilde t_x.
\tag{19a}
$$

The integral convex-path basis has Laurent polynomial structure coefficients. Changing to the $u$ normalization therefore requires only monomials and the factors $1-q^j$, $1-u^j$.

More explicitly, Neguț's equation (4.10) identifies multiplication of a shuffle kernel by $\sum_a z_a^r$ with $\operatorname{ad}(u_{0,r})$. The commuting derivations $\operatorname{ad}(u_{0,r})$, substituted into Newton's polynomial for $e_i$, express $P_{m,0}e_i$ as a finite linear combination of iterated commutators of $u_{m,0}$ with $u_{0,r}$, $r\leq i\leq m$. The integral PBW theorem and (19a) place all its PBW coefficients in the corresponding localized Laurent ring. Its PBW support contains only the positive-vertical roots established in (9). Their horizontal sizes and vertical degrees are at most $m$, so only normalization indices $j\leq m$ occur. The quadrant induction then adds divisions by $\alpha_j$, again with $j\leq m$.

Thus the finite lifts in (1) may be chosen with coefficients in

$$
\mathbb C\left[q^{\pm1/2},u^{\pm1/2},
(1-q^j)^{-1},(1-u^j)^{-1},(1-(qu)^j)^{-1}:
1\leq j\leq m\right].
\tag{19b}
$$

Every denominator in (19b) has a uniform positive lower bound on $|q|=Q_*$, $|u|=U_*$ with $0<Q_*,U_*<1$. Square-root choices do not affect an absolute bound. Hence the finite constant in (3), and therefore (5), is uniform in both parameter phases. Bounds at zero target radii can use larger positive strict radii as in the existing Ward estimates. This resolves parameter uniformity for the source lift, while leaving the lowering and thermal issues below unchanged.

## Mixed contraction and thermal scope

There is also a coefficientwise algebraic closure statement. Let $\mathcal U_\uparrow$ be the upper-half-plane algebra generated by lattice roots with vertical degree at least zero, including the horizontal Heisenberg boundary, and let $\mathcal H_+$ be its positive Cartan algebra. Convex PBW straightening preserves this cone. Independently, the standard double-current relation $[E_i,F_j]=\text{Cartan}$ lowers total raising-plus-lowering current count by two. Combining the two compatible PBW filtrations gives

$$
[\mathcal U^+_{a,\uparrow},\mathcal U^-_{c,\uparrow}]
\subseteq\sum_{r=1}^{\min(a,c)}
\mathcal U^+_{a-r,\uparrow}\,\mathcal H_+\,
\mathcal U^-_{c-r,\uparrow}.
\tag{19}
$$

At fixed total vertical degree every expression is finite. The cone part follows from the convex-path straightening in Burban–Schiffmann, Section 5 and Lemma 5.6; the current-count part follows from the double shuffle relation together with generation by one-cell currents. It does not require the stronger, unnecessary claim that every correction path lies strictly inside its lattice triangle.

For a closed word whose initial positive horizontal mass is $B$, (19) permits at most $B$ mixed contraction stages. A Cartan polynomial must either be included in the diagonal density through auxiliary current variables, or handled by a secondary induction: simply commuting it through a horizontal block need not reduce horizontal mass. The complete block inverse is formal in the positive vertical completion because

$$
(1-h^a\operatorname{Ad}_{\mathsf R})^{-1}
=\sum_{j\geq0}
\frac{h^{aj}}{(1-h^a)^{j+1}}
(\operatorname{Ad}_{\mathsf R}-1)^j,
\tag{20}
$$

At each fixed positive vertical degree the series is finite.

An active homogeneous input has positive total vertical degree, so a completed Cartan output has no scalar graded component. In the Fock representation one must use the Cartan normalization whose positive modes are the coefficients of $\log(P_\lambda(t)/qu)$; these are the modes tending to zero above a large Durfee square. This is different from an unqualified statement about vacuum subtraction.

The remaining lowering issue is substantive. Although the active raising source now has the analytic nonnegative-current form (4), the original $p_m^\perp$ is a primitive horizontal mode and is not itself a word in nonnegative one-cell lowering modes for $m>1$. Formula (19) guarantees cone membership and smaller horizontal mass after contracting it with a raising current, but does not alone exclude horizontal primitive factors among the residual lowering factors. Proper-cluster vanishing of the contracted primitive shuffle kernel is a promising stronger input. Its detailed double-shuffle formula and analytic lift are not established in this note.
