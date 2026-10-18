# Double scalar pole

Date: 2026-10-18. At fixed remaining physical charges, the exact two-scalar index has separate scalar-root divisors with a shared rank budget. A length-$d$ cycle contributes a pole in either scalar variable; two cycles can contribute one pole in each variable. The largest retained rank in that mixed contribution is $N-2d$. Its coefficient is a new, jointly normalized grand-rank polynomial, not the one-scalar interaction polynomial. The algebra does not force its endpoint to vanish at the double-onset phases, but its macroscopic coefficient pressure still needs an analytic argument. These deductions await independent review.

The inputs are the exact physical Ward identity in [ward-physical-trace.md](ward-physical-trace.md), the finite-degree regularity theorem in [ward-gaussian.md](ward-gaussian.md), the degree estimate in [ward-root-uniform.md](ward-root-uniform.md), and the node vacuum identity in [ward-node-invariant.md](ward-node-invariant.md). This note does not modify the established one-scalar dressed result.

## Physical specialization

Write the two scalar variables as $t=x_1$ and $u=x_2$. Initially keep $z=x_3$ and the two denominator variables $p,h$ independent. The letter is

$$
f_m=1-\frac{(1-t^m)(1-u^m)(1-z^m)}{(1-p^m)(1-h^m)}.
\tag{1}
$$

The physical substitution is $z=w$ and $h=tuw/p$. Put

$$
F(z;p,h)=\frac{(z;z)_\infty}{(p;p)_\infty(h;h)_\infty},
\qquad
c_m=\frac{p^m+h^m-(ph)^m-z^m}{1-z^m}.
$$

With the complete Ward ratio $\mathsf R_\xi(t,u)$, define

$$
\mathcal F(\xi;t,u;z,p,h)
=F(z;p,h)^{-1}
\operatorname{Tr}_{\Lambda}(\Psi_{\mathbf c}\mathsf R_\xi(t,u))
=\sum_{r\ge0}\xi^r\mathcal F_r.
\tag{2}
$$

The exact grand identity is

$$
\sum_{N\ge0}\xi^N I_N^U
=G(\xi;t,u)\mathcal F(\xi),
\qquad
G(\xi;t,u)=\frac1{(\xi;t)_\infty(\xi u;u)_\infty}.
\tag{3}
$$

Here $I_0^U=1$, $\mathcal F_0=1$, and at zero activities $\mathcal F=1$. The rank normalization in (3) is ordinary $\xi^N I_N$, without the factor $t^{N(N-1)/2}$ used in the one-scalar Cauchy determinant.

For every fixed independent activity monomial $z^A p^B h^C$, $[\xi^r]\mathcal F$ is polynomial in both $t,u$. Indeed, the activity coefficient involves finitely many homogeneous Ward spaces; the regularity theorem says that each matrix entry has denominator consisting only of factors $1-\xi t^i u^j$, which disappear after a fixed $\xi$ extraction. The scalar $F^{-1}$ is independent of $t,u$.

Balancing preserves this polynomiality. For $a\ge0$ and $b\ge-a$,

$$
\boxed{
\mathcal F^{\rm phys}_{r;a,b}(t,u)
=\sum_{C=\max(0,-b)}^a
(tu)^C
[z^{a-C}p^{b+C}h^C]\mathcal F_r(t,u;z,p,h).
}
\tag{4}
$$

This is a finite sum, equal to $[w^ap^b]\mathcal F_r(t,u;w,p,tuw/p)$. Outside the displayed cone the coefficient is zero. In particular, the physical balance introduces no mixed divisor in $t,u$ at fixed remaining charges.

The Ward degree bound supplies a quantitative form. An activity coefficient of total degree $A+B+C$ involves homogeneous degree at most $A+B+C$, and its $\xi^r$ coefficient has separate degrees at most $r(A+B+C)$. Thus, with $H=2a+b$,

$$
\boxed{
\deg_t\mathcal F^{\rm phys}_{r;a,b},\quad
\deg_u\mathcal F^{\rm phys}_{r;a,b}
\le rH+a.
}
\tag{5}
$$

In particular these degrees are $O(N^3)$ when $r=O(N)$ and the remaining physical charges are $O(N^2)$.

## Exact joint rational form

The two $q$-binomial expansions of $G$ give

$$
G_m(t,u)
=\sum_{A+B=m}\frac{u^B}{(t;t)_A(u;u)_B}.
$$

Consequently, coefficientwise in the remaining physical variables,

$$
\boxed{
I_N^U(t,u)
=\sum_{r+A+B=N}
\frac{u^B\mathcal F_r(t,u)}{(t;t)_A(u;u)_B}.
}
\tag{6}
$$

All symbols $A,B$ in (6) are nonnegative integers. Formula (6) is symmetric after the sum is performed, although this choice of the zero mode puts the factor $u^B$ on the second scalar. An explicitly symmetric alternative follows from

$$
G=(1-\xi)(\xi;t)_\infty^{-1}(\xi;u)_\infty^{-1}.
$$

Thus $(t;t)_N(u;u)_N I_{N;a,b}^U$ is a polynomial in $t,u$. More sharply, every summand has a denominator whose two scalar ranks add to at most $N$. There are no divisors $1-t^iu^j$ with $i,j>0$ in the fixed-charge $U(N)$ function.

Let $t=\zeta_1$ and $u=\zeta_2$ have exact orders $d_1,d_2$. A Laurent monomial with pole orders $j,k\ge0$ can occur only if

$$
\boxed{d_1j+d_2k\le N.}
\tag{7}
$$

For equal order $d$, the total pole order is at most $\lfloor N/d\rfloor$. Multiplying by both maximal one-variable normalizing factors therefore generally gives zero at the joint endpoint. It does not define the retained interaction coefficient in (2).

## Leading joint pole

Take a common primitive root $\zeta$ of order $d>1$, and set

$$
X=1-t^d,\qquad Y=1-u^d,\qquad N=kd+r,\quad 0\le r<d.
$$

The node vacuum logarithm is exactly

$$
\log G
=\sum_{m\ge1}\frac{\xi^m}{m}
\frac{1-(tu)^m}{(1-t^m)(1-u^m)}
=\sum_{m\ge1}\frac{\xi^m}{m}
\left(\frac1{1-t^m}+\frac1{1-u^m}-1\right).
\tag{8}
$$

This identity explains the mixed cancellation precisely. At $m=d$, the factor is $X^{-1}+Y^{-1}-1$, not $X^{-1}Y^{-1}$. One length-$d$ cycle cannot carry both poles. Two distinct length-$d$ cycles produce the nonzero mixed term in the square of this expression.

To obtain total pole order $k$ at rank $N=kd+r$, all $k$ singular factors in the exponential of (8) must come from $m=d$. Every $m=jd$ with $j>1$ consumes more rank for the same simple pole. The remaining rank is $r<d$, so its full index is analytic at the joint root. It follows that the homogeneous Laurent component of total degree $-k$ is

$$
\boxed{
\operatorname{Sing}_{-k}I_N^U
=\frac{I_r^U(\zeta,\zeta)}{d^k}
\sum_{j+\ell=k}\frac{X^{-j}Y^{-\ell}}{j!\ell!}
=\frac{I_r^U(\zeta,\zeta)}{k!d^k}
\left(\frac1X+\frac1Y\right)^k.
}
\tag{9}
$$

Equation (9) is also valid coefficientwise after physical balancing: analytic Taylor terms can only lower the total pole order. Equivalently, put $X=\varepsilon x$, $Y=\varepsilon y$ with $xy\ne0$ and take the coefficient of $\varepsilon^{-k}$. This is a statement about the Laurent expansion, not a path-independent scalar limit at $X=Y=0$.

For example, at rank $2d$ and zero remaining charge, the leading expression is

$$
\frac1{2d^2X^2}+\frac1{d^2XY}+\frac1{2d^2Y^2}.
\tag{10}
$$

The actual mixed pole is nonzero. Sequentially taking the *maximal* first-variable pole instead retains rank $r=N\bmod d<d$, which has no second-variable pole. That operation returns zero upon a second pole extraction and does not test the one-cycle-each contribution.

## Largest retained rank in the mixed contribution

In (6), a term can contribute to the joint principal part only if $A,B\ge d$. The unique term retaining the largest interaction rank is

$$
A=B=d,\qquad r_*=N-2d.
$$

Since $\prod_{j=1}^{d-1}(1-\zeta^j)=d$, its simple mixed coefficient is

$$
\boxed{
\frac{\mathcal F_{N-2d}(\zeta,\zeta)}{d^2XY}.
}
\tag{11}
$$

This is an exact summand of the full joint principal part. Every other summand uses interaction rank strictly below $N-2d$ and may contribute through Laurent jets. It is not a separate positive sector, nor does its algebraic presence exclude cancellation by those lower ranks.

For precision, use local coordinates $x=1-t/\zeta$, $y=1-u/\zeta$. Write $A=jd+a_0$, $B=\ell d+b_0$, with $0\le a_0,b_0<d$, and define

$$
V_a=\prod_{i=1}^a(1-\zeta^i),\quad V_0=1,
\qquad
U_A(x)=\frac{x^j}{(\zeta(1-x);\zeta(1-x))_A}.
$$

Then $U_A$ is analytic and

$$
U_A(0)=\frac1{d^{2j}j!V_{a_0}}.
\tag{12}
$$

For any fixed extracted remaining charge, the contribution of the $(r,A,B)$ term to the complete double-root scalar coefficient at $(L_1,L_2)$ is exactly

$$
\zeta^{-L_1-L_2}
[x^{j-1}y^{\ell-1}]
\frac{\zeta^B(1-y)^B
U_A(x)U_B(y)\mathcal F_r(\zeta(1-x),\zeta(1-y))}
{(1-x)^{L_1+1}(1-y)^{L_2+1}}.
\tag{13}
$$

Here $j,\ell\ge1$; terms missing one pole are omitted. Equation (13) is the iterated double residue with both scalar Cauchy kernels, and the two residue signs cancel. For $(A,B)=(d,d)$ it reduces to

$$
\boxed{
\zeta^{-L_1-L_2}\frac{\mathcal F_{N-2d}(\zeta,\zeta)}{d^4}.
}
\tag{14}
$$

The difference between $d^{-2}$ in (11) and $d^{-4}$ in (14) is the conversion from $X,Y$ to the local linear coordinates used for scalar coefficient extraction.

A rank-loss envelope would make (14) dominant by the same mechanism as in the one-scalar residue estimate. In fact the jet order in (13) is $j+\ell-2\le(A+B-2d)/d$. Thus a polynomial jet cost per order is absorbed by a bound $\exp[-\gamma N(A+B-2d)]$, provided the endpoint in (14) has a matching lower bound. Neither that endpoint lower bound nor the required double-boundary pressure envelope is proved by (6).

## Abelian factor and exceptional root

The abelian index is

$$
I_1^U(t,u)
=\frac{1-tu}{(1-t)(1-u)}
\exp\left[\sum_{m\ge1}\frac{(1-t^m)(1-u^m)a_m}{m}\right],
\quad
a_m=1-\frac{1-z^m}{(1-p^m)(1-h^m)}.
\tag{15}
$$

Near a common root with $\zeta\ne1$ and $\zeta^2\ne1$, this is analytic and nonzero in a strict remaining-fugacity chamber. Set $\overline{\mathcal F}_r=(I_1^U)^{-1}\mathcal F_r$, with this multiplication made before remaining-charge extraction. Then (6), (11), (13), and (14) apply to $SU(N)$ with $\mathcal F$ replaced by $\overline{\mathcal F}$. The leading coefficient in (9) is $I_r^U/I_1^U$, equal to $I_{SU(r)}$ for $r\ge1$ and to $(I_1^U)^{-1}$ for $r=0$.

The joint $U(N)$ polynomiality should not be restated as polynomiality of $\overline{\mathcal F}$: the displayed inverse has a factor $(1-tu)^{-1}$. Locally this is harmless at the roots just specified. At fixed remaining charge, $(1-tu)\overline{\mathcal F}_r$ is a polynomial of degree $O(rH+H+a+1)$ in each variable, since the remaining exponential in (15) has polynomial coefficients of degree $O(H)$. This is sufficient for a local polynomial endpoint transfer.

At $tu=1$, the complete Ward ratio is the identity by its regular specialization. Hence $T=F$, $\mathcal F=1$, and

$$
\mathcal F_r(t,t^{-1};z,p,h)=0\qquad(r>0).
\tag{16}
$$

Thus the common order-two point is genuinely exceptional; the retained interaction endpoint vanishes there, and the abelian factor also vanishes. The stated double-onset family has $0<\Delta_1=\Delta_2<1/3$, so a finite root in that family has order at least four. Equation (16) does not apply there.

There is no universal vanishing at the other common roots. For the coefficient linear in the independent activity $p$ with $z=h=0$, (2) gives

$$
[p]\mathcal F(\xi)
=\frac{\xi(tu-1)}{1-tu\xi},\qquad
[p]\mathcal F_r=(tu-1)(tu)^{r-1},\quad r\ge1.
\tag{17}
$$

This also equals the physical coefficient $[w^0p]\mathcal F_r$. It is nonzero at $t=u=\zeta$ whenever $\zeta^2\ne1$. It establishes algebraic nonvanishing in a small charge sector only; it says nothing about entropy at remaining charges of order $N^2$.

## Endpoint relation and analytic gap

The precise relation to the physical rank-$N$ index is the inverse of (3):

$$
\boxed{
\mathcal F_N
=\sum_{A+B\le N}
\frac{(-1)^{A+B}t^{A(A-1)/2}u^{B(B+1)/2}}
{(t;t)_A(u;u)_B}
I_{N-A-B}^U.
}
\tag{18}
$$

The rank-$N$ term has coefficient one. This is not the previously defined weighted scalar $Q_N$ or its abelian quotient. Individual terms of (18) are singular at the roots; their complete sum is the polynomial (4).

On $|t|=|u|=1-\delta$, with $N\delta=o(1)$, the total norm of the inverse coefficients at $A+B=k$ is bounded by

$$
\sum_{A+B=k}
\frac1{|(t;t)_A(u;u)_B|}
\le\frac{(4/\delta)^k}{k!}.
\tag{19}
$$

Thus $\delta=e^{-\varepsilon N}$ allows an inward comparison with the physical rank-$N$ source if the actual double-boundary index obeys sharp rank-pressure bounds whose lost-rank exponent exceeds $\varepsilon Nk$. After remaining-charge extraction the same argument must retain its Cauchy weight. Multiplication by $(I_1^U)^{-1}$ precedes that extraction in the interacting case.

If those bounds hold throughout a rectangle

$$
e^{-\varepsilon N}\le\delta_1,\delta_2\le N^{-K},
$$

and the rank-$N$ extracted physical source is nonzero at its inward corner with only a polynomial loss relative to its sharp pressure, the degree bound (5) permits the two-variable endpoint transfer. Apply the one-variable endpoint/Markov estimate successively on the two real radial intervals. Its relative absolute error is at most a polynomial in $N$ times $e^{-\varepsilon N}$; both degrees are $O(N^3)$ at the target charges. The same statement uses $(1-tu)\overline{\mathcal F}_N$ for $SU(N)$.

This gives an exact route to the needed endpoint amplitude, but the hypotheses are additional analytic statements. In particular, the one-scalar pressure theorem had a strict gap in the second scalar radius. Its constants cannot simply be reused when that gap also closes. At present the unresolved input is the nonzero compact saddle coefficient and sharp upper envelope at the double boundary, followed by control of the complete lower-rank joint residue and analytic remainder.

## Mixed chain and surviving fork

The zero-activity ordered pair factor is

$$
W(x)=\frac{(1-x)(1-tu x)}{(1-tx)(1-ux)}.
\tag{20}
$$

The full index multiplies the product of these factors by an analytic nonzero regular source on a suitable gauge annulus. A proposed continuation by independent pure-color strings must therefore first work for (20).

For three eigenvalues $(1,x,y)$, put $\mathcal W=\prod_{i\ne j}W(v_i/v_j)$. Removing the two pole factors of a mixed chain and substituting its orbit gives

$$
\left[(1-t/x)(1-ux/y)\mathcal W\right]_{x=t,\,y=tu}=0.
\tag{21}
$$

The factor $1-tu/y$ between the endpoints kills that mixed chain. A fork is different:

$$
\boxed{
\left[(1-t/x)(1-u/y)\mathcal W\right]_{x=t,\,y=u}
=-\frac{(t-1)^2(u-1)^2(tu^2-1)(t^2u-1)}
{(t-u^2)(t^2-u)(tu-1)^2}.
}
\tag{22}
$$

This is generically nonzero. Its regular limit at $t=u=\zeta$ is nonzero for root order at least four. Both identities follow by cancellation in the explicit six-factor product, before the parameter specialization. The removable collision at $t=u$ is handled by that rational limit. An analytic full-index source does not remove the fork locally.

Thus the mixed numerator kills consecutive unlike edges but does not kill all branching configurations. Pure-axis fugacity divisors of the final rank coefficient do not imply a pure-string contour expansion. A global recombination may simplify these residues; it has not been constructed here. A useful next algebraic problem is to identify the actual grouped residue support and multiplicities, including coalescence at $t=u$, before importing a forced-angle or deficit estimate. No independent two-color continuation formula follows from (21).
