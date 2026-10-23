# Exact Macdonald antipodal aggregate

Date: 2026-10-23. Batch 34. On the full Macdonald face, the original finite-rank index has an exact antipodal highest-pole factorization. At depth \(a\) and rank \(N\), its generic pole order is \(\lfloor N/2\rfloor\). Its leading coefficient is a power of one rank-two polynomial, a scalar monomial, and at most one abelian factor. Every bounded joint charge window of this complete leading coefficient has zero \(N^2\)-scale entropy.

This identifies the cancellation of the rotated closed contact in the auxiliary \(U(N)\) convention already in the **same-wall highest aggregate at \(q=0\)**. It also proves that every aggregate Laurent coefficient above order \(\lfloor N/2\rfloor\) vanishes on this face. It does not continue this conclusion to positive second nome, nor determine all lower Laurent coefficients. The new deductions await independent review.

The [entry](../ENTRY.md) and current report opening were read. The exact full-index partition formula is the empty-insertion case of [the Macdonald insertion identity](slab.md#macdonald-insertion), also expressed by [the finite-rank Ward trace](macdonald-ward.md). The companion [Macdonald-axis calculation](double-scalar-macdonald-axis-aggregate-34.md) evaluates the zero-source normalization. No contour component is substituted for the original index below.

## Full-face partition identity

Use \(p\) for the surviving angular nome, \(t,u\) for the two scalar flavors, and set the second angular nome to zero. The single letter is

\[
f_0(t,u;p)=\frac{t+u-tu-p}{1-p}.
\]

The actual \(U(N)\) index has the exact identity

\[
I_N^U(t,u;p)=H_N(t;p)
\sum_{\ell(\lambda)\le N}u^{|\lambda|}R_{N,\lambda}(t;p),
\tag{1}
\]

where

\[
H_N(t;p)=\frac{(p;p)_\infty}
{(t;t)_N(t^Np;p)_\infty},
\qquad
R_{N,\lambda}(t;p)=
\prod_{i=1}^N
\frac{(t^{N-i+1};p)_{\lambda_i}}
{(t^{N-i}p;p)_{\lambda_i}}.
\tag{2}
\]

Missing partition rows are zero. The normalization is important: \(H_N\) is the original index at \(u=0\), not the closed polygon period.

Fix an integer \(a\ge1\), \(0<p<1\), and

\[
t_0=-p^{-a},\qquad h=1-p^{2a}t^2,
\qquad t=t_0(1-h)^{1/2}.
\tag{3}
\]

All statements in the remaining scalar \(u\) are first derived for \(|u|<1\), then continued meromorphically. Additional intersections with abelian or other scalar divisors are excluded when assigning a generic pole order.

## Pole order and legitimate termwise extraction

At \(t=t_0\), a denominator factor in row \(i\) of (2) vanishes exactly when

\[
N-i>0\text{ is even},
\qquad
\lambda_i\ge a(N-i).
\tag{4}
\]

There is at most one such zero in each row. A numerator factor vanishes exactly when

\[
N-i+1\text{ is even},
\qquad
\lambda_i\ge a(N-i+1)+1.
\tag{5}
\]

The prefactor \(H_N\) has one simple pole for even \(N\) and none for odd \(N\). The factors \((t;t)_N\) have no zero at (3). Counting the potential denominator zeros therefore gives

\[
\operatorname{ord}_{t_0} I_N^U\le\lfloor N/2\rfloor.
\tag{6}
\]

Here is the convergence justification for this termwise argument. For each fixed \(N,p,a\), choose a sufficiently small disk in \(h\) containing none of the other zeros of the finitely many row Pochhammer parameters. Remove the single possible resonant factor in each row. The remaining finite Pochhammer products and their inverses are bounded uniformly in the row length: after finitely many initial factors, their tails converge uniformly to nonzero infinite products. Multiplying by \(h^{\lfloor N/2\rfloor}\) consequently bounds every summand of (1) by one constant independent of \(\lambda\). Since

\[
\sum_{\ell(\lambda)\le N}|u|^{|\lambda|}
=\prod_{j=1}^N(1-|u|^j)^{-1}<\infty
\qquad(|u|<1),
\]

the cleared series converges uniformly there. Its value at \(h=0\) can be obtained term by term. The resulting identity then determines the meromorphic continuation in \(u\). This requires no uniform-in-rank convergence assertion.

## Even-rank finite partition set

Let \(N=2m\). To attain the maximal order \(m\), every possible denominator zero must occur and no numerator zero may occur. The surviving partitions obey

\[
\lambda_{2r}\ge a(N-2r),
\qquad
\lambda_{2r-1}\le a(N-2r+2),
\qquad 1\le r\le m,
\tag{7}
\]

where the last lower bound is zero. Set \(s=m-r\). The conditions are exactly

\[
\lambda_{2r-1}=2as+v_r,\qquad
\lambda_{2r}=2as+w_r,\qquad
0\le w_r\le v_r\le2a.
\tag{8}
\]

The partition inequalities between different pairs hold automatically: the lower endpoint of one pair is the upper endpoint of the next. Thus the maximal-pole sum is a product of \(m\) independent triangular sums, each containing \((2a+1)(2a+2)/2\) terms.

In particular its \(u\)-degrees lie in

\[
\frac a2N^2-aN
\ \le |\lambda|\le\
\frac a2N^2+aN.
\tag{9}
\]

This finite support concerns \(U(N)\) at even rank. It must not be transferred literally through an abelian division.

## Rank-two polynomial and block telescope

Define the finite polynomial

\[
F_a(u;p)=
\sum_{0\le w\le v\le2a}
\frac{
(-1)^v p^{v(v-4a-1)/2}(-p^{-a};p)_w
}{
(p;p)_{2a-v}(p;p)_w(-p^{1-a};p)_v
}\,u^{v+w},
\tag{10}
\]

and put

\[
\boxed{
R_a(u;p)=\frac{p^{2a(a+1)}}{1+p^a}F_a(u;p).
}
\tag{11}
\]

This is precisely the actual rank-two highest coefficient
\(\lim_{h\to0}hI_2^U\). It has degree \(4a\), with nonzero constant and leading coefficients. In particular it is not identically zero.

For completeness, the finite block calculation is explicit. Let \(L=2as\), and form the sum of the two row factors in (8), including their \(u\)-weight. At \(s=0\), its value at the wall is

\[
(p;p)_{2a}F_a(u;p).
\tag{12}
\]

For \(s\ge1\), its coefficient after multiplication by \(h\) is

\[
-\frac{u^{4as}p^{-4a(a+1)s}}s
\frac{(p^{2as};p)_{2a+1}(1+p^{2as+a})}{1+p^a}
F_a(u;p).
\tag{13}
\]

To derive this, remove the resonant factor
\(1-t^{2s}p^{2as}=1-(1-h)^s\), whose first coefficient is \(s\), and use finite Pochhammer inversion on the other factors. The only \(v,w\)-dependent part is (10).

The scalar normalization is

\[
\lim_{h\to0}hH_{2m}
=
\frac{(-1)^{m-1}p^{a(a+1)N^2/2}}
{m(p;p)_{aN}(-p^a;-p^a)_{N-1}}.
\tag{14}
\]

Multiplying (12)–(14) telescopes every long Pochhammer factor. The signs cancel, the denominator \(m\prod_{s=1}^{m-1}s\) is \(m!\), and the quadratic powers of \(p\) reduce to \(p^{2a(a+1)m}\). Consequently

\[
\boxed{
\mathcal T_{2m}^U(u;p):=
\lim_{h\to0}h^mI_{2m}^U
=
\frac{u^{2am(m-1)}}{m!}\,R_a(u;p)^m.
}
\tag{15}
\]

This also proves that the bound (6) is attained for generic \(u\).

At depth one the rank-two polynomial simplifies to

\[
\boxed{
R_1(u;p)=
\frac{(p-u)(p+u)(p^2u+2p^2-2u^2-u)}
{2(1-p^2)^2}.
}
\tag{16}
\]

It is nonzero at \(u=iU\) for every \(U>0\) and \(0<p<1\): the first two factors cannot vanish, while the third has imaginary part \(U(p^2-1)\ne0\).

## Odd rank and the abelian tail

For \(N=2m+1\), \(m\ge1\), the maximal-pole partitions instead have

\[
\lambda_1=2am+v_0,\qquad v_0\ge0,
\tag{17}
\]

and \(m\) independent pairs

\[
\lambda_{2r}=2a(m-r)+v_r,\qquad
\lambda_{2r+1}=2a(m-r)+w_r,\qquad
0\le w_r\le v_r\le2a.
\tag{18}
\]

The only infinite sum is the first row. Its cleared row factor is

\[
-\frac{u^{2am}}m p^{-2a(a+1)m}
\frac{(-p;p)_{2am+a}}{(-p;p)_a(p;p)_{2am-1}}
\sum_{v_0\ge0}\frac{(-p^{-a};p)_{v_0}}{(p;p)_{v_0}}u^{v_0}.
\tag{19}
\]

The elementary \(q\)-binomial theorem gives

\[
\sum_{v\ge0}\frac{(-p^{-a};p)_v}{(p;p)_v}u^v
=\frac{(-p^{-a}u;p)_\infty}{(u;p)_\infty}.
\tag{20}
\]

After multiplying by \(H_{2m+1}\) and the same finite blocks (12)–(13), the long products telescope again. With

\[
I_1(t_0,u;p)=
\frac{(-p^{-a}u;p)_\infty(p;p)_\infty}
{(-p^{-a};p)_\infty(u;p)_\infty},
\tag{21}
\]

the result is

\[
\boxed{
\mathcal T_{2m+1}^U(u;p):=
\lim_{h\to0}h^mI_{2m+1}^U
=
I_1(t_0,u;p)\,
\frac{u^{2am^2}}{m!}R_a(u;p)^m.
}
\tag{22}
\]

The \(N=1\) case is (21) itself. Thus (6) is the exact generic pole order at every rank.

## Actual special-unitary aggregate

The physical \(SU(N)\) normalization divides the \(U(N)\) index by \(I_1(t,u;p)\). At generic \(u\), this factor is analytic and nonzero in \(t\) at (3). Therefore

\[
\boxed{
\begin{aligned}
\mathcal T_{2m}^{SU}(u;p)
&=\frac{u^{2am(m-1)}R_a(u;p)^m}
{m!\,I_1(t_0,u;p)},\\
\mathcal T_{2m+1}^{SU}(u;p)
&=\frac{u^{2am^2}}{m!}R_a(u;p)^m.
\end{aligned}
}
\tag{23}
\]

These are the highest coefficients of the complete original index, with its unique meromorphic continuation from the defining chamber.

At fixed \(p,u\ne0\), away from the zeros of \(R_a\) and the abelian divisors, all four parity/group formulas give

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log|\mathcal T_N|
=\frac a2\log|u|.
}
\tag{24}
\]

The terms \(R_a^m\), \(m!\), and the fixed abelian factor have subquadratic logarithms. In particular the full rotated highest aggregate has half the leading \(a\log U\) baseline of the isolated closed component, before accounting for that component's additional theta pressure.

The inverse abelian factor has poles at \(u=-p^{a-k}\), \(k\ge0\). Its initial \(u\)-Taylor series has radius \(p^a\), so an absolute Taylor-coefficient norm at \(U>1\) would be invalid. The next argument keeps the joint \(u,p\) chamber and does not make that substitution.

## Zero joint coefficient entropy

Let

\[
\mathcal T_N^{SU}(u;p)=\sum_{b,d}\tau_N(b,d)u^bp^d
\tag{25}
\]

in the Laurent expansion inherited from (1) and the abelian division. Negative \(p\)-powers are allowed after substituting \(t=t_0\). For every fixed \(M<\infty\),

\[
\boxed{
\sum_{\substack{|b|\le MN^2\\|d|\le MN^2}}
|\tau_N(b,d)|
\le \exp[O_{a,M}(N\log(N+1))].
}
\tag{26}
\]

The same bound holds for \(U(N)\), at both parities.

To prove it, set \(v=up^{-a}\), so \(u=vp^a\). The inverse abelian factor becomes

\[
I_1(t_0,vp^a;p)^{-1}
=
2p^{-a(a+1)/2}(-p;p)_a
\frac{(-p;p)_\infty}{(p;p)_\infty}
\frac{(vp^a;p)_\infty}{(-v;p)_\infty}.
\tag{27}
\]

Both (27) and its inverse have finite joint absolute coefficient norm at
\(|v|=|p|=e^{-\beta}\), and the theta-product majorants give

\[
\log\|I_1^{\pm1}\|_\beta=O_a(\beta^{-1})
\qquad(0<\beta\le1).
\tag{28}
\]

For example every nonconstant product factor is bounded by a fixed number of products \(\prod_{n\ge1}(1+e^{-\beta n})/(1-e^{-\beta n})\). Their logarithms are \(O(\beta^{-1})\); the finitely many shifted factors and monomial contribute less.

The rank-two factor \(R_a(vp^a;p)\) is a finite Laurent rational function, polynomial in \(v\), whose denominators after clearing negative powers are finite products of \(1\pm p^j\), with \(j\) bounded in terms of \(a\). Hence, for some constants depending only on \(a\),

\[
\|R_a(vp^a;p)\|_\beta\le C_a\beta^{-J_a}.
\tag{29}
\]

The large scalar monomial in (23) becomes \(v^Lp^{aL}\), with \(L\ge0\), and has norm at most one. Equations (23), (28), (29) therefore give

\[
\log\|\mathcal T_N^{SU}(vp^a;p)\|_\beta
\le O_a(\beta^{-1}+N\log(1/\beta)+N).
\tag{30}
\]

The monomial \(u^bp^d\) becomes \(v^bp^{d+ab}\), whose total radial exponent is \(d+(a+1)b\). In the box of (26), this is at most \(M(a+2)N^2\). Choose \(\beta=1/N\) in (30). Removing the weights costs only \(e^{O_{a,M}(N)}\), proving (26). This argument retains the exact coefficient chamber even when a fixed exterior value \(u=iU\) lies beyond the initial Taylor radius.

Thus every bounded joint charge-window logarithmic rate of the complete highest aggregate, with a one added inside the logarithm, is zero. This is stronger than a statement about its value at one fugacity.

## Location of the closed-component cancellation

At \(q=0\), the rotated closed antipodal component in the auxiliary \(U(N)\) convention of [the corrected projection theorem](scalar-rotated-contact-projection-33.md) still has its exact positive two-variable powered kernel. Its two-variable pressure is

\[
s_0=a\log U+\frac12\sum_{j=1}^a
\log\frac{1+p^{2j}/U^2}{1-p^{2j}},
\]

and its coefficient entropy at its gradient is the positive number in that note's small-nome limit,

\[
\mathfrak h_0=
(a-B_0)\log U+
\frac12\sum_{j=1}^a\log\frac{1+p^{2j}/U^2}{1-p^{2j}}
-D_0\log p>0.
\tag{31}
\]

The same positive-coefficient concentration proof works directly in the two remaining variables; its Hessian is positive definite from the factors \(p^2\) and \(p^2/U^2\). The flavor-dependent theta activity is absorbed into that positive core, as in [the abelian chamber correction](scalar-abelian-chamber-34.md); the remaining rank-linear multiplier depends only on the nome and has subquadratic coefficient cost. No exterior-annulus division is used to claim an original \(SU(N)\) closed-component lower bound.

The complete \(U(N)\) coefficient at that same Laurent order is (15), whose joint coefficient mass is subquadratic by (26). Consequently the other same-wall contributions cancel the closed component's positive-rate charge coefficients. At a sequence of coefficient labels where the closed component realizes rate \(\mathfrak h_0\), their sum is its negative up to relative error \(e^{-\mathfrak h_0N^2+o(N^2)}\). No assumption about the gravitational conjecture or the later exterior-contour remainder is used. Formula (23) separately gives the actual \(SU(N)\) aggregate and its zero-entropy upper bound in its inherited chamber.

Likewise, the exact pole ceiling (6) forces every aggregate Laurent coefficient above order \(\lfloor N/2\rfloor\) to vanish. Any higher-order captured-stratum terms that survive restriction to this face must cancel among the complete physical contributions; their generic positive-nome pole orders cannot simply be assigned to the full Macdonald aggregate.

The parity formulas identify the result of the full aggregation; they do not identify each radial-colored contour term separately. For positive second nome, the additional insertion operators can introduce new resonant factors, so neither the pole ceiling nor the narrow finite partition block may be extrapolated without their exact accounting. The result here is the complete \(q=0\) aggregate and its explicit entropy cancellation.
