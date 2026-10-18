# Noumi–Sano representation of the Ward ratio

The complete Ward ratio has a finite-rank rational difference representation obtained by reflecting the ordinary Macdonald coupling. At equal physical parameters, the reflected Noumi–Sano series is exactly the inverse of two boundary factors. The resulting coefficients have no pure root-of-unity denominator. On a geometric nested torus they give an operator bound exponential in the rank, uniformly on the parameter circle. Conversion of that norm to the Hall norm remains unresolved.

The general-parameter reflection below also represents the full Ward ratio directly, without multiplying an infinite sequence of inverse boundary factors. These algebraic deductions await independent review.

## Difference convention

Write $a$ for the multiplicative shift parameter and $b$ for the ordinary Macdonald coupling. Let

$$
T_a^\alpha f(x_1,\ldots,x_N)
=f(a^{\alpha_1}x_1,\ldots,a^{\alpha_N}x_N),
\qquad
\Delta(x)=\prod_{i<j}(x_i-x_j).
$$

The standard generating operator is

$$
D_N^{a,b}(w)
=\sum_{I\subseteq\{1,\ldots,N\}}
(-w)^{|I|}b^{\binom{|I|}{2}}
\prod_{i\in I,\ j\notin I}\frac{b x_i-x_j}{x_i-x_j}
T_a^{\mathbf1_I}.
\tag{1}
$$

Its generic Macdonald eigenvalue is $\prod_{i=1}^N(1-wa^{\lambda_i}b^{N-i})$. The Noumi–Sano series is

$$
H_N^{a,b}(w)
=\sum_{\alpha\in\mathbb N^N}w^{|\alpha|}
\frac{\Delta(a^\alpha x)}{\Delta(x)}
\prod_{i,j=1}^N
\frac{(b x_i/x_j;a)_{\alpha_i}}
{(a x_i/x_j;a)_{\alpha_i}}
T_a^\alpha.
\tag{2}
$$

The definitions and the Wronski identity

$$
D_N^{a,b}(w)H_N^{a,b}(w)
=D_N^{a,b}(bw)H_N^{a,b}(aw)
\tag{3}
$$

are [Noumi–Sano, equations (5.3)–(5.4) and (5.18)](https://arxiv.org/html/2012.03135v3#S5). Their proof compares coefficients of individual shifts in equations (2.5)–(2.6), so (3) is an identity of rational difference operators, not only an identity on symmetric eigenfunctions. For generic $a$, the coefficient recursion determines $H(0)=I$ uniquely: the coefficient of its unknown degree-$r$ term is $1-a^r$.

Every series here is first interpreted formally in $w$. Thus only finitely many compositions occur in each coefficient. Rational continuation is applied after identities are established at generic parameters.

## Coupling reflection

Put

$$
c=a/b.
$$

There is a gauge with shift ratios

$$
\frac{g(ax,y)}{g(x,y)}=\frac{cx-y}{bx-y},
\qquad
\frac{g(x,ay)}{g(x,y)}=\frac{cy-x}{by-x},
\qquad
\frac{g(ax,ay)}{g(x,y)}=\frac cb.
\tag{4}
$$

For $|a|<1$, one possible expression on a logarithmic cover is

$$
g(x,y)=y^\kappa\frac{(bx/y;a)_\infty}{(cx/y;a)_\infty},
\qquad a^\kappa=c/b.
\tag{5}
$$

Only the rational shift ratios (4) are needed. The second follows from the first and $bc=a$; the three formulas are compatible. Set $G_N(x)=\prod_{i<j}g(x_i,x_j)$. A subset shift gives

$$
\frac{G_N(a^{\mathbf1_I}x)}{G_N(x)}
=\left(\frac cb\right)^{\binom{|I|}{2}}
\prod_{i\in I,\ j\notin I}\frac{c x_i-x_j}{b x_i-x_j}.
$$

Multiplying this ratio into each coefficient of (1) proves the full generating identity

$$
\boxed{\quad
G_N^{-1}D_N^{a,b}(w)G_N=D_N^{a,c}(w).
\quad}
\tag{6}
$$

This derivation does not assert that $G_N$ preserves symmetric polynomials or a positive Hilbert space. It is an identity in the rational difference algebra, specified by its shift cocycle. In particular, an actual branch of (5) is unnecessary: its rational ratios $\gamma_\alpha(x)=G_N(a^\alpha x)/G_N(x)$ satisfy $\gamma_{\alpha+\beta}(x)=\gamma_\alpha(x)\gamma_\beta(a^\alpha x)$. Therefore multiplication of each shift coefficient by $\gamma_\alpha$ defines an algebra automorphism directly.

Define

$$
\mathcal F_N(w)=G_NH_N^{a,c}(w)G_N^{-1}.
$$

Conjugating (3) gives

$$
D_N^{a,b}(w)\mathcal F_N(w)
=D_N^{a,b}(cw)\mathcal F_N(aw),
\qquad\mathcal F_N(0)=I.
\tag{7}
$$

At generic parameters this also proves that every coefficient of $\mathcal F_N$ is a polynomial in the commuting coefficients of $D_N^{a,b}$ with scalar rational coefficients. Consequently it preserves symmetric polynomials, even though the gauge separately need not do so.

## General Ward representation

Return to physical parameters $q,u$ and choose

$$
a=q,\qquad b=u^{-1},\qquad c=qu,\qquad w=\xi u^{N-1}.
$$

Simultaneous inversion identifies the generic ordinary bases $P_\lambda(q^{-1},u)=P_\lambda(q,u^{-1})$. In degree $h$, choose $N\ge\max(1,h)$, so specialization to $N$ variables is injective. The normalized finite operator is exactly the stable boundary operator:

$$
E_\xi=\frac{D_N^{q,u^{-1}}(\xi u^{N-1})}{(\xi;u)_N}.
\tag{8}
$$

Define the scalar vacuum factor

$$
F_{0,N}(\xi;q,u)
=\prod_{i=0}^{N-1}
\frac{(qu\xi u^i;q)_\infty}{(\xi u^i;q)_\infty}.
\tag{9}
$$

Its formal coefficients are rational in the parameters. When $|q|<1$, (9) is also the usual convergent product for sufficiently small $|\xi|$. The complete ordinary Ward operator is

$$
\boxed{\quad
\widehat{\mathsf R}_\xi\big|_{\Lambda_h}
=F_{0,N}(\xi;q,u)^{-1}
\mathcal F_N(\xi u^{N-1})\big|_{\Lambda_h}.
\quad}
\tag{10}
$$

Indeed, (7) and the scalar vacuum equation yield

$$
E_\xi\widehat{\mathsf R}_\xi
=E_{qu\xi}\widehat{\mathsf R}_{q\xi},
\qquad\widehat{\mathsf R}_0=I.
$$

For generic $q$, this equation has a unique formal solution, as its order-$r$ recursion has leading scalar $1-q^r$. It is the Baxter product in [ward-baxter-finite.md](ward-baxter-finite.md). Equivalently, its generic eigenvalue is

$$
\prod_{i=1}^N
\frac{(\xi u^{i-1};q)_{\lambda_i}}
{(qu\xi u^{i-1};q)_{\lambda_i}},
$$

the required product over cells.

Formula (10) has an explicit finite composition sum in each fugacity coefficient. For an integer $r<0$, use $(v;a)_r=1/(va^r;a)_{-r}$. The gauge ratio in a general shift is

$$
\frac{G_N(x)}{G_N(a^\alpha x)}
=\prod_{i<j}
\left(\frac bc\right)^{\alpha_j}
\frac{(b x_i/x_j;a)_{\alpha_i-\alpha_j}}
{(c x_i/x_j;a)_{\alpha_i-\alpha_j}}.
\tag{11}
$$

Thus, writing $\mathcal F_N(w)=\sum_\alpha w^{|\alpha|}\mathcal C_\alpha T_a^\alpha$, its coefficient is

$$
\boxed{\quad
\mathcal C_\alpha(x;a,b)
=\frac{\Delta(a^\alpha x)}{\Delta(x)}
\prod_{i,j}
\frac{(c x_i/x_j;a)_{\alpha_i}}
{(a x_i/x_j;a)_{\alpha_i}}
\prod_{i<j}
\left(\frac bc\right)^{\alpha_j}
\frac{(b x_i/x_j;a)_{\alpha_i-\alpha_j}}
{(c x_i/x_j;a)_{\alpha_i-\alpha_j}}.
\quad}
\tag{12}
$$

The infinite products and fractional powers in (5) have disappeared. A further pairwise simplification gives a more convenient formula containing only nonnegative Pochhammer lengths. Define

$$
W_\alpha(x;q,u)
=\prod_i\frac{(qu;q)_{\alpha_i}}{(q;q)_{\alpha_i}}
\prod_{i\ne j}
\frac{(qu\,q^{\alpha_i-\alpha_j}x_i/x_j;q)_{\alpha_j}}
{(q^{1+\alpha_i-\alpha_j}x_i/x_j;q)_{\alpha_j}}.
\tag{12a}
$$

Then the full Ward representation is

$$
\boxed{\quad
\widehat{\mathsf R}_\xi\big|_{\Lambda_h}
=F_{0,N}(\xi;q,u)^{-1}
\sum_{\alpha\in\mathbb N^N}\xi^{|\alpha|}
W_\alpha(x;q,u)T_q^\alpha\big|_{\Lambda_h},
\qquad N\ge\max(1,h).
\quad}
\tag{12b}
$$

Here is a pairwise derivation. Set $m=\alpha_i$, $n=\alpha_j$, $k=m-n$, and $r=x_i/x_j$. The unordered-pair factor in (12), divided by $b^{m+n}$, reduces to

$$
b^{-k}\frac{(br;a)_k}{(r;a)_k}
\frac{(ca^kr;a)_n}{(a^{k+1}r;a)_n}
\frac{(c/r;a)_n}{(a/r;a)_n}.
$$

The inversion identity

$$
b^{-k}\frac{(br;a)_k}{(r;a)_k}
=\frac{(ca^{-k}/r;a)_k}{(a^{1-k}/r;a)_k}
$$

holds for every integer $k$. Concatenating it with the last length-$n$ quotient produces a quotient of length $m$. The two resulting factors are precisely the ordered pair $(i,j)$ and $(j,i)$ in (12a). Across all pairs, the extracted power is $b^{(N-1)|\alpha|}$, which cancels $w^{|\alpha|}=(\xi b^{-(N-1)})^{|\alpha|}$. The diagonal factors $i=j$ produce $(c;a)_{\alpha_i}/(a;a)_{\alpha_i}$.

This simplification was also checked in exact rational arithmetic for all $\alpha_i\in\{0,1,2\}$ at $N=2,3$ and one generic rational parameter pair. The algebraic pairwise derivation supplies the identity for arbitrary occupations.

At a root or mixed resonance, the complete operator is continued from generic parameters; no termwise root limit of the general formula is asserted. Its complete power-sum diagonals agree with the regular modified realization described in [ward-gaussian.md](ward-gaussian.md).

## Equal-parameter inverse pair

Set $q=u=t$. Then $a=t$, $b=t^{-1}$, and $c=t^2$. Up to an irrelevant constant, the gauge becomes the polynomial

$$
G_N(x)=\prod_{i<j}(x_i-tx_j)(x_i-x_j)(x_i-t^{-1}x_j).
\tag{13}
$$

It is alternating and has degree $3\binom N2$. Hence its conjugation crosses symmetry sectors and cannot be treated as a degree-preserving isometry.

At reflected coupling $t^2$, equation (3) and uniqueness give

$$
H_N^{t,t^2}(w)
=\left(D_N^{t,t^2}(w)D_N^{t,t^2}(tw)\right)^{-1}.
\tag{14}
$$

The right side satisfies (3) directly, using commutativity. This proves (14) as a rational difference identity without a specialized Macdonald eigenbasis. Combining it with (6) and (8) yields

$$
(E_\xi E_{t\xi})^{-1}
=(\xi;t)_N(t\xi;t)_N
G_NH_N^{t,t^2}(\xi t^{N-1})G_N^{-1}.
\tag{15}
$$

The same expression is the Ward operator by (10), since $F_{0,N}=((\xi;t)_N(t\xi;t)_N)^{-1}$. This supplies a full matrix continuation on the mixed-resonance curve $u=q$; it does not merely restrict scalar spectral values.

At $c=t^2$, the Pochhammer ratio in (2) telescopes. Cancelling the gauge gives

$$
\mathcal C_\alpha(x;t,t^{-1})
=\prod_i[\alpha_i+1]_t
\prod_{i\ne j}
\frac{x_i-t^{\alpha_j+1}x_j}
{t^{\alpha_i}x_i-t^{\alpha_j+1}x_j},
\qquad [r]_t=1+t+\cdots+t^{r-1}.
\tag{16}
$$

One useful way to perform this cancellation is

$$
G_N(x)=(-t^{-1})^{\binom N2}\Delta(x)
\left(\prod_i x_i^{N-1}\right)
\prod_{i\ne j}(1-tx_i/x_j).
$$

Absorbing the rank phase from $w=\xi t^{N-1}$ gives the explicit inverse-pair normal form

$$
\boxed{
\begin{aligned}
(E_\xi E_{t\xi})^{-1}
={}&(\xi;t)_N(t\xi;t)_N
\sum_{\alpha\in\mathbb N^N}\xi^{|\alpha|}
\prod_i[\alpha_i+1]_t\\
&\times\prod_{i\ne j}
\frac{1-t^{\alpha_i+1}x_i/x_j}
{1-t^{\alpha_i-\alpha_j+1}x_i/x_j}
T_t^\alpha.
\end{aligned}}
\tag{17}
$$

For every fixed fugacity coefficient, (17) is a finite sum of rational difference terms. Its action on symmetric polynomials is polynomial after the complete sum. In contrast with unspecialized Pochhammer quotients, (16)–(17) have no denominator depending only on $t$; $[r]_t$ is already polynomial. At a root of unity, specialize the complete coefficient identity, with the auxiliary $x$ variables generic. This retains the nilpotent part of the resonant operator.

## One-variable check

For $N=1$, both gauges are empty. Formula (17) reduces to

$$
(1-\xi)(1-t\xi)
\sum_{r\ge0}[r+1]_t\xi^rT_t^r
=\frac{(1-\xi)(1-t\xi)}{(1-\xi T_t)(1-t\xi T_t)}.
$$

On $x^h$ this is

$$
\frac{(1-\xi)(1-t\xi)}{(1-\xi t^h)(1-\xi t^{h+1})}
=\prod_{j=0}^{h-1}\frac{1-\xi t^j}{1-\xi t^{j+2}},
$$

which is exactly the one-row Ward eigenvalue. This checks the rank shift, vacuum normalization, and orientation of the gauge.

For general parameters, the same check is the scalar $q$-binomial identity

$$
\sum_{r\ge0}\frac{(qu;q)_r}{(q;q)_r}(\xi T_q)^r
=\frac{(qu\xi T_q;q)_\infty}{(\xi T_q;q)_\infty}.
$$

Dividing by its value on the vacuum gives $(\xi;q)_h/(qu\xi;q)_h$ on $x^h$, as required.

## Geometric-torus estimate

Fix $0<\eta<1$ and use the nested torus $|x_i|=\eta^i$. Put

$$
B_j=\frac{1+\eta^j}{1-\eta^j},
\qquad
C_\eta=\prod_{j\ge1}B_j^2<\infty.
$$

For $|t|=1$, every ordered factor in (16) has modulus at most $B_{|i-j|}$. If $\alpha_i=0$, the entire ordered factor with first index $i$ is exactly one. Therefore, with $s(\alpha)=|\{i:\alpha_i>0\}|$,

$$
|\mathcal C_\alpha(x;t,t^{-1})|
\le C_\eta^{s(\alpha)}\prod_i(\alpha_i+1).
\tag{18}
$$

The shifts $T_t^\alpha$ preserve this torus. Consequently, if $\|\cdot\|_{\eta,\infty}$ is its supremum norm and $0\le\rho<1$, the induced operator Wiener norm obeys

$$
\boxed{\quad
\left\|(E_\xi E_{t\xi})^{-1}\right\|_{\rho,\eta,\infty}
\le
(1+\rho)^{2N}
\left[1+C_\eta\left((1-\rho)^{-2}-1\right)\right]^N.
\quad}
\tag{19}
$$

Indeed, each active coordinate contributes
$\sum_{r\ge1}(r+1)\rho^r=(1-\rho)^{-2}-1$, and the two scalar normalizing polynomials have Wiener norm at most $(1+\rho)^{2N}$. This is exponential in $N$ and independent of $t$ and its root order. Taking $N=h$ therefore gives a degree-exponential estimate in this particular norm.

## Remaining norm conversion

The nested-torus norm is not diagonal in power sums. Its degree dependence relative to the Hall norm is substantial: with $N=h$,

$$
\|e_h\|_{\mathrm{Hall}}=1,
\qquad
\|e_h(x_1,\ldots,x_h)\|_{\eta,\infty}
=\eta^{h(h+1)/2}.
$$

Thus a direct norm-conversion argument can lose $\exp(C h^2)$, overwhelming (19). The estimate does not prove the desired uniform degree-exponential bound for complete power-sum diagonals.

On equal-radius contours, individual coefficients of (17) have auxiliary poles at $x_i/x_j=t^{1+\alpha_j-\alpha_i}$. Taking their absolute values there is invalid. A Hall-norm argument must keep the cancellations in the complete composition sum, obtain a compatible constant-term representation, or find a diagonal power-sum metric with controlled cost. The general formula (12) has the same auxiliary-pole issue and, away from the equal line, additional scalar Pochhammer factors whose complete normalization must also be retained.
