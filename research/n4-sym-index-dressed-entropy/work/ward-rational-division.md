# Weighted rational differentiation and root division

This note proves sharp division estimates for a function with a prescribed zero at every root of unity. Both the disk supremum norm and the coefficient Wiener norm admit the factor $1/(r!m^r)$ when dividing by $(1-t^m)^r$ and estimating the $r$th Euler derivative. A finite rational-product representation then bounds that derivative through weighted exponents, without introducing the total degree of a common denominator. A half-rate weight controls the second derivative, including the second moment that cannot in general be replaced by the square of the first moment. These elementary derivations await independent review.

## Convention

Write

$$
D=t\partial_t,
\qquad
\|f\|_{Q,1}
=\sum_{a,b\geq0}|[q^at^b]f|Q^a,
\qquad 0<Q<1.
$$

The second subscript is the $t$ radius. The same notation for a polynomial uses its finite coefficient sum. All rational factors below have nonnegative integer $t$ exponent and strictly positive integer $q$ exponent. In particular, their denominators are nonzero on $|q|\leq Q$, $|t|\leq1$.

For the abstract division argument, the coefficients of a $t$ series may instead belong to any complex Banach space. The application uses the Banach algebra of absolutely summable $q$ coefficients at radius $Q$.

## Wiener division

Let $m,r\geq1$, and let

$$
f(t)=\sum_{n\geq0}c_nt^n,
\qquad
\sum_{n\geq0}(1+n^r)\|c_n\|<\infty.
$$

Suppose $f$ and its first $r-1$ derivatives vanish at every $m$th root of unity. Then the quotient $g=f/(1-t^m)^r$ has absolutely summable coefficients, and

$$
\boxed{
\|g\|_1
\leq
\sum_{n\geq0}
\binom{\lfloor n/m\rfloor}{r}\|c_n\|
\leq
\frac{\|D^rf\|_1}{r!m^r}.
}
\tag{1}
$$

Here a binomial coefficient is zero when its nonnegative upper argument is less than $r$.

To prove this, split the series into residue classes:

$$
f(t)=\sum_{s=0}^{m-1}t^sF_s(t^m),
\qquad
F_s(z)=\sum_{j\geq0}c_{s+mj}z^j.
$$

Each $F_s$ has a zero of order at least $r$ at $z=1$. Indeed, if $\zeta$ is a primitive $m$th root, then

$$
t^sF_s(t^m)
=\frac1m\sum_{\ell=0}^{m-1}
\zeta^{-s\ell}f(\zeta^\ell t).
$$

Every summand has the required zero at $t=1$, and $t\mapsto t^m$ is a local analytic coordinate there. Thus the coefficient moments against every polynomial of degree less than $r$ vanish in each residue class.

The coefficient of $z^k$ in $F_s(z)/(1-z)^r$ can consequently be written in either of two ways:

$$
\begin{aligned}
g_{s+mk}
&=\sum_{j=0}^{k}
\binom{k-j+r-1}{r-1}c_{s+mj}\\
&=(-1)^r\sum_{j\geq k+r}
\binom{j-k-1}{r-1}c_{s+mj}.
\end{aligned}
\tag{2}
$$

For the second identity, extend the polynomial $\binom{k-j+r-1}{r-1}$ to all integer $j$, use the vanishing moments, and note that its values at $j=k+1,\ldots,k+r-1$ are zero. The coefficient sum is therefore at most

$$
\begin{aligned}
\sum_{s=0}^{m-1}\sum_{j\geq r}
\|c_{s+mj}\|
\sum_{k=0}^{j-r}\binom{j-k-1}{r-1}
&=\sum_{s=0}^{m-1}\sum_{j\geq r}
\binom{j}{r}\|c_{s+mj}\|\\
&\leq\frac1{r!m^r}
\sum_{n\geq0}n^r\|c_n\|.
\end{aligned}
$$

This proves (1), including existence in the Wiener algebra. Applying it to $q$-Wiener coefficients gives the joint estimate

$$
\left\|\frac{f}{(1-t^m)^r}\right\|_{Q,1}
\leq\frac{\|D^rf\|_{Q,1}}{r!m^r}.
\tag{3}
$$

The zero condition must hold for the complete function. It is not required of the individual terms in a representation of that function.

## Supremum division

Suppose $f$ is holomorphic on a neighborhood of the closed unit disk and has a zero of order at least $r$ at every $m$th root. Then

$$
\boxed{
\left\|\frac{f}{(1-t^m)^r}\right\|_\infty
\leq\frac{\|D^rf\|_\infty}{r!m^r}.
}
\tag{4}
$$

Here and below the supremum is over the closed unit disk. The same estimate applies uniformly over additional parameters whenever the hypotheses hold uniformly.

Write $f=(1-t^m)^rg$ and

$$
h=\frac{Df}{(1-t^m)^{r-1}}
=(1-t^m)Dg-rmt^mg.
\tag{5}
$$

If $g$ is nonzero, choose $t_0$ on the unit circle with $|g(t_0)|=\|g\|_\infty$. The number

$$
\alpha=\frac{t_0g'(t_0)}{g(t_0)}
$$

is real because the angular derivative of $|g|$ vanishes there. It is nonnegative because the outward radial derivative of $|g|$ is nonnegative at its maximum. Hence

$$
\frac{|h(t_0)|}{|g(t_0)|}
=|\alpha-(\alpha+rm)t_0^m|
\geq rm.
$$

Thus $\|g\|_\infty\leq\|h\|_\infty/(rm)$. Since $Df$ has zeros of order at least $r-1$ at the same roots, induction proves (4). The case $g=0$ is immediate.

A shortest-arc Taylor argument gives the weaker bound $(\pi/(2m))^r\|D^rf\|_\infty/r!$: on the arc from a nearest root, use $|1-e^{im\theta}|\geq2m|\theta|/\pi$. Equation (4) removes that extra constant through the maximum-modulus argument.

### Sharp constant

The constant $1/(r!m^r)$ in both (1) and (4) cannot be decreased for this class. For $N\geq r$, put

$$
f_N(t)=t^{mN}
-\sum_{j=0}^{r-1}\binom Nj(t^m-1)^j.
$$

Its zero order is at least $r$ at every $m$th root, and

$$
\frac{f_N(t)}{(1-t^m)^r}
=(-1)^r\sum_{k=0}^{N-r}
\binom{N-1-k}{r-1}t^{mk}.
$$

Both the coefficient norm and the disk supremum of the quotient equal $\binom Nr$. On the other hand, for either norm,

$$
\|D^rf_N\|=(mN)^r+O_{m,r}(N^{r-1}).
$$

The quotient of these norms tends to $1/(r!m^r)$.

## Weighted rational derivative

Consider a finite rational product

$$
R(q,t)=\prod_j(1-q^{a_j}t^{b_j})^{\epsilon_j},
\qquad
a_j\geq1,\quad b_j\geq0,\quad\epsilon_j\in\mathbb Z.
$$

Define its product majorant and derivative moments by

$$
M(Q)=
\prod_{\epsilon_j>0}(1+Q^{a_j})^{\epsilon_j}
\prod_{\epsilon_j<0}(1-Q^{a_j})^{\epsilon_j},
\tag{6}
$$

$$
L_k(Q)=\sum_j|\epsilon_j|b_j^k
\sum_{n\geq1}n^{k-1}Q^{a_jn},
\qquad k\geq1.
\tag{7}
$$

In particular,

$$
L_1=\sum_j|\epsilon_j|
\frac{b_jQ^{a_j}}{1-Q^{a_j}},
\qquad
L_2=\sum_j|\epsilon_j|
\frac{b_j^2Q^{a_j}}{(1-Q^{a_j})^2}.
\tag{8}
$$

Let $\mathcal B_r$ be the complete exponential Bell polynomial, normalized by

$$
\exp\!\left(\sum_{k\geq1}x_k\frac{z^k}{k!}\right)
=\sum_{r\geq0}\mathcal B_r(x_1,\ldots,x_r)\frac{z^r}{r!}.
$$

For a polynomial $P(q,t)$ of $t$ degree at most $d$, write $p=\|P\|_{Q,1}$. Then

$$
\boxed{
\|D^r(PR)\|_{Q,1}
\leq Mp\,\mathcal B_r(d+L_1,L_2,\ldots,L_r).
}
\tag{9}
$$

Indeed, $\|R\|_{Q,1}\leq M$, while the logarithmic derivatives obey

$$
D^k\log R
=-\sum_j\epsilon_jb_j^k
\sum_{n\geq1}n^{k-1}q^{a_jn}t^{b_jn},
\qquad
\|D^k\log R\|_{Q,1}\leq L_k.
$$

The formal identity for the derivative of an exponential and the Banach-algebra inequality give $\|D^rR\|\leq M\mathcal B_r(L_1,\ldots,L_r)$. Leibniz's rule and $\|D^jP\|\leq d^jp$ give (9). More generally, one may retain the actual numerator moments:

$$
\|D^r(PR)\|_{Q,1}
\leq M\sum_{j=0}^r\binom rj
\|D^jP\|_{Q,1}
\mathcal B_{r-j}(L_1,\ldots,L_{r-j}).
\tag{10}
$$

Thus the numerator cost can also retain damping in its individual coefficients. Equations (9) and (10) do not use the degree of a common denominator.

### Finite sum

Suppose

$$
f(q,t)=\sum_\alpha P_\alpha(q,t)R_\alpha(q,t)
$$

is a finite sum, and the complete $f$ has the required root zeros of order $r$. Attach $M_\alpha,L_{\alpha,k},d_\alpha,p_\alpha$ to each term as above. Combining (3) and (9) gives

$$
\boxed{
\left\|\frac{f}{(1-t^m)^r}\right\|_{Q,1}
\leq\frac1{r!m^r}
\sum_\alpha M_\alpha p_\alpha
\mathcal B_r(d_\alpha+L_{\alpha,1},L_{\alpha,2},\ldots,L_{\alpha,r}).
}
\tag{11}
$$

The zero condition is imposed before taking absolute values. Individual terms need not vanish at any root. In particular,

$$
\left\|\frac{f}{1-t^m}\right\|_{Q,1}
\leq\frac1m\sum_\alpha
M_\alpha p_\alpha(d_\alpha+L_{\alpha,1}),
\tag{12}
$$

and, when the zeros are double,

$$
\left\|\frac{f}{(1-t^m)^2}\right\|_{Q,1}
\leq\frac1{2m^2}\sum_\alpha
M_\alpha p_\alpha
\left[(d_\alpha+L_{\alpha,1})^2+L_{\alpha,2}\right].
\tag{13}
$$

These bounds also control the joint disk supremum. The separate supremum theorem (4) can be used if one has a better direct estimate on the complete derivative.

## Half-rate weight

For one product define

$$
W(Q)=\sum_j|\epsilon_j|
\frac{b_jQ^{a_j/2}}{1-Q^{a_j}}.
\tag{14}
$$

Then

$$
L_1\leq W,
\qquad
L_2\leq W^2.
\tag{15}
$$

For the second inequality, put $w_j=b_jQ^{a_j/2}/(1-Q^{a_j})$. Since nonzero $|\epsilon_j|$ are positive integers,

$$
L_2=\sum_j|\epsilon_j|w_j^2
\leq\left(\sum_j|\epsilon_j|w_j\right)^2.
$$

Thus the needed second derivative is bounded by

$$
\boxed{
\|D^2(PR)\|_{Q,1}
\leq2Mp(d+W)^2.
}
\tag{16}
$$

For a finite sum with double root zeros, (13) simplifies to

$$
\boxed{
\left\|\frac{f}{(1-t^m)^2}\right\|_{Q,1}
\leq\frac1{m^2}\sum_\alpha
M_\alpha p_\alpha(d_\alpha+W_\alpha)^2.
}
\tag{17}
$$

This uses a weaker geometric decay in $a_j$ to retain both derivatives in one squared additive weight.

### Higher order

For a fixed order $r\geq1$, the same argument uses

$$
W_{(r)}(Q)=\sum_j|\epsilon_j|
\frac{b_jQ^{a_j/r}}{1-Q^{a_j}}.
$$

For $1\leq k\leq r$, the bound

$$
\sum_{n\geq1}n^{k-1}x^n
\leq\frac{(k-1)!x}{(1-x)^k}
$$

implies $L_k\leq(k-1)!W_{(r)}^k$. Comparing the Bell generating series with $(1-(d+W_{(r)})z)^{-1}$ gives

$$
\|D^r(PR)\|_{Q,1}
\leq r!Mp(d+W_{(r)})^r.
\tag{18}
$$

Consequently the finite-sum root quotient is at most

$$
\left\|\frac{f}{(1-t^m)^r}\right\|_{Q,1}
\leq\sum_\alpha M_\alpha p_\alpha
\left(\frac{d_\alpha+W_{\alpha,(r)}}m\right)^r.
\tag{19}
$$

## Unweighted obstruction

A bound on a rational function itself does not bound its root quotient, even when it is a sum of two products with constant numerators and uniformly bounded product majorants.

Let $B=mn$ and set

$$
h_B(q,t)=\frac1{1-qt^B}-\frac1{1-q}
=\sum_{k\geq1}q^k(t^{Bk}-1).
$$

It vanishes at every $m$th root, and

$$
\|h_B\|_{Q,1}=\frac{2Q}{1-Q}.
$$

Nevertheless,

$$
\frac{h_B}{1-t^m}
=-\sum_{k\geq1}q^k
\sum_{j=0}^{nk-1}t^{mj},
\qquad
\left\|\frac{h_B}{1-t^m}\right\|_{Q,1}
=\frac{nQ}{(1-Q)^2}.
\tag{20}
$$

The same quotient value in absolute value occurs at $q=Q,t=1$, so the disk supremum also diverges with $n$. For order $r$, use $h_B^r$. It is a sum of $r+1$ constant-numerator rational products; its norm is at most $(2Q/(1-Q))^r$, while its quotient norm is exactly $(nQ/(1-Q)^2)^r$. Thus neither a generic rational supremum bound nor an unweighted product majorant controls division.

## Second-moment obstruction

The term $L_2$ in (13) cannot in general be replaced by a constant multiple of $L_1^2$. This failure persists for a finite sum with double zeros and constant local numerators.

Let $a\geq1$, put $x=Q^a$, choose $b$ divisible by $m$, and set

$$
F_{a,b}(q,t)
=(1-q^at^{2b})-2(1-q^at^b)+(1-q^a)
=-q^a(1-t^b)^2.
\tag{21}
$$

The complete function has double zeros at every $m$th root. The sum of its three product majorants with numerator coefficient norms is $4(1+x)$; the first derivative weights are respectively $2bx/(1-x)$, $bx/(1-x)$, and zero. Yet its quotient has coefficients of one sign and

$$
\left\|\frac{F_{a,b}}{(1-t^m)^2}\right\|_{Q,1}
=x\left(\frac bm\right)^2.
\tag{22}
$$

Choose $b=m\lceil1/(mx)\rceil$ and let $a\to\infty$. All product majorants, numerator coefficient norms, and first derivative weights stay bounded. The quotient norm grows as $1/(m^2x)$. A bound using only the squared first weighted cost would instead have scale $x^2b^2/m^2$. The second derivative weight correctly detects the missing factor $x^{-1}$. The half-rate weight in (14) also detects it, since $W^2$ is then of order $1/x$.

More generally, the finite difference

$$
\sum_{j=0}^r(-1)^{r-j}\binom rj
(1-q^at^{jb})
=-q^a(t^b-1)^r
$$

has order-$r$ root zeros and quotient norm $x(b/m)^r$. Taking $b$ of order $x^{-1/(r-1)}$ for $r\geq2$ keeps the first $r-1$ derivative moments bounded while the quotient diverges. Higher weighted moments therefore require either their own control or additional structure such as the weakened geometric decay in (18).

## Interval occupation and geometric interaction

The derivative weights have a useful form for the dual Macdonald interaction. This section states the required structural input explicitly; it does not infer it from a bound on the complete rational function.

For integers $\kappa,d\ge1$, put

$$
g_{\kappa,d}(q,t)
=-\frac{(t-q)(1-q)t^{\kappa-1}q^{d-1}}
{(1-q^dt^\kappa)(1-q^dt^{\kappa-1})}.
\tag{23}
$$

Fix $0<Q<R<1$, and define

$$
\sigma=\sqrt{Q/R},\qquad
B_R=\frac{(1+R)^2}{(1-R)^2},\qquad
K_R=\frac{\sqrt6}{1-R}.
$$

Expanding both denominators shows that, for $k=0,1,2$,

$$
\|D^k g_{\kappa,d}\|_{Q,1}
\le B_R Q^{d-1}(K_R\kappa)^k.
\tag{24}
$$

Indeed, before bounding the scalar series, its right side is at most

$$
(1+Q)^2Q^{d-1}\kappa^k
\sum_{\ell\ge0}(\ell+1)^{k+1}Q^{d\ell}.
$$

The three scalar sums are $(1-x)^{-2}$, $(1+x)(1-x)^{-3}$, and $(1+4x+x^2)(1-x)^{-4}$. Taking $x=Q^d\le R$ gives (24).

Let $b_j\ge0$ be occupations indexed by $j\ge1$, and let $S$ be a finite set of active indices. Put

$$
\mathcal A=S\cup(S-1),
\qquad
\mathcal N=m+1+\sum_{j\ge1}\sigma^{\operatorname{dist}(j,\mathcal A)}b_j.
\tag{25}
$$

Consider a product indexed by edges $e=(i_e,j_e)$, with $d_e=|i_e-j_e|\ge1$. Assume every edge touches $S$ and its exponent satisfies

$$
\kappa_e\le m+1+
\sum_{j=\min(i_e,j_e)}^{\max(i_e,j_e)-1}b_j.
\tag{26}
$$

Every occupation in this interval has distance at most $d_e-1$ from $\mathcal A$. Thus

$$
\kappa_e\le\sigma^{-(d_e-1)}\mathcal N.
\tag{27}
$$

Suppose a finite or countable sum has the representation

$$
F(q,t)=\sum_\Gamma c_\Gamma
\prod_{e\in\Gamma}g_{\kappa_e,d_e}(q,t),
$$

where $c_\Gamma$ is independent of $q,t$, and the sum with inflated edge weights satisfies

$$
\mathfrak M_R
=\sum_\Gamma|c_\Gamma|
\prod_{e\in\Gamma}\left(4B_RR^{d_e-1}\right)<\infty.
\tag{28}
$$

Constant wall factors of modulus at most one may also occur; they contribute no derivative. They can be included as distance-one factors in the majorant. Then

$$
\boxed{
\|F\|_{Q,1}\le\mathfrak M_R,
\qquad
\|D^kF\|_{Q,1}
\le(K_R\mathcal N)^k\mathfrak M_R,
\quad k=1,2.
}
\tag{29}
$$

To prove this, use Leibniz's rule and (24). For a product with $E$ edges, the derivative bound before geometric comparison is

$$
B_R^E Q^{\sum_e(d_e-1)}
K_R^k\left(\sum_e\kappa_e\right)^k.
$$

For $k\le2$, expand the last power into ordered lists of $k$ marked edges, allowing repetitions. Equations (27) and $\sigma^2=Q/R$ show that the geometric cost of each marked list is paid by replacing $Q^{\sum_e(d_e-1)}$ with $R^{\sum_e(d_e-1)}$: no edge is marked more than twice. There are $E^k$ lists, and $E^k\le4^E$ for $E\ge1$, $k\le2$. This proves (29). The summable inflated majorant also justifies differentiation of a countable sum in the Wiener algebra.

If the complete $F$ has zeros of order $r\in\{1,2\}$ at all $m$th roots, combining (3) with (29) gives

$$
\boxed{
\left\|\frac{F}{(1-t^m)^r}\right\|_{Q,1}
\le\frac{\mathfrak M_R}{r!}
\left(\frac{K_R\mathcal N}{m}\right)^r.
}
\tag{30}
$$

If additionally $v_q(F)\ge v$ and $0<Q_0<Q$, the right side at radius $Q_0$ acquires the factor $(Q_0/Q)^v$. This follows coefficientwise, since $D$ and division by $1-t^m$ preserve the $q$ valuation. Thus the gap valuation in [ward-macdonald-gap.md](ward-macdonald-gap.md) can be retained simultaneously with root division.

For the dual fixed-endpoint Macdonald heaps, $S$ consists of the original added columns. The intermediate column-height difference in an edge equals an interval occupation plus a change of size at most $m$, giving (26). The stable limit of the dual $Q$ expansion must be taken before applying this edge-only statement: its one-body factors tend to one together with their first two $t$ derivatives. A uniform summable heap majorant justifies that limit. The sum bound (28), including the fixed edge-weight inflation, is a separate combinatorial input; the derivative estimate does not assume it follows from a scalar supremum bound.

## Weighted occupation sum

The envelope in (25) does not introduce a cost proportional to the span of the active indices. Here is the relevant occupation estimate.

Let $A_0$ be a finite subset of the nonnegative integers containing zero, let $k=|A_0|$, and for anchors $i\ge1$ put

$$
Z_i=\sum_{j\ge1}\sigma^{\operatorname{dist}(j,i+A_0)}b_j,
\qquad E=\sum_{j\ge1}jb_j.
$$

Define

$$
C_\sigma=
\frac{1+\sigma}{1-\sigma}
+\frac{2\sigma}{(1-\sigma)^2}.
$$

Then

$$
\boxed{
\sum_{i\ge1}iZ_i\le kC_\sigma E,
\qquad
\sum_{i\ge1}\min(Z_i,L)
\le\sqrt{2kC_\sigma LE}
\quad(L>0).
}
\tag{31}
$$

For the first bound, majorize $\sigma^{\operatorname{dist}(j,i+A_0)}$ by $\sum_{a\in A_0}\sigma^{|j-i-a|}$. For each $a\ge0$,

$$
\sum_{i\ge1}i\sigma^{|j-i-a|}
\le\sum_{h\in\mathbb Z}(j+|h|)\sigma^{|h|}
\le jC_\sigma.
$$

For the second, apply the elementary capped-occupation inequality $\sum_i c_i\le\sqrt{2L\sum_i ic_i}$ to $c_i=\min(Z_i,L)$. This inequality is valid for arbitrary nonnegative real occupations bounded by $L$: filling the lowest indices first minimizes their energy.

The first estimate depends on $|A_0|$ but not on $\max A_0$. In a bulk transition, feasibility gives $b_i\ge1$ at the first source occupation; hence $Z_i\ge1$ and $m+1+Z_i\le(m+2)Z_i$. Thus the additive local contribution in (25) is absorbed without summing a constant over all anchors. The capped sum needed after a double root zero remains proportional to $\sqrt E$, with a constant depending on the geometric decay and the number of active centers, rather than on distant row heights or the total rational degree.

## Scope

The division estimates are unconditional once the complete root-zero statement is known. Their use for a particular Macdonald or transfer coefficient still requires a representation whose product majorants, local numerator moments, and weighted exponent sums are bounded on the relevant transition. These analytic lemmas do not establish that structural input by themselves.
