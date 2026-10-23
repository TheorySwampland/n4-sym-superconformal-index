# A uniformly invertible unequal-density five-site cell

Date: 2026-10-23. The frozen microscopic force at density $x=3/5$ has an explicit regular branch from zero to physical Gaussian coupling. Its two $A$ sites and three $B$ sites start at a uniform pentagon with consecutive color groups. Along the entire branch, every repeated-cell divisor has distance greater than $5\log 3/(2\pi)$, and the centered force Jacobian has inverse Euclidean norm less than $3$.

The branch and its nonsingularity are derived algebraically. A rigorous interval cover of the complete coupling interval supplies the displayed quantitative constants; it performs no stationary search. This extends the [grouped period-four cell](finite-beta-period-four-critical-cell-28.md) to an unequal color density. It does not assemble a varying-density finite-rank configuration or determine a physical integration cycle. The deductions await independent review.

## Equation and branch

Use a repeated five-site cell with two sites of frozen lift $s_A=3/5$ and three sites of frozen lift $s_B=-2/5$. At coupling $0\le\lambda\le1$, its force is

$$
\mathcal F_i(q;\lambda)
=\frac{2\pi}{5}\sum_{j\ne i}
\cot\frac{\pi(q_i-q_j)}5
+2\pi i\lambda s_i.
\tag{1}
$$

The sum in (1) already includes every translate of the five sites, by symmetric principal-value summation of the coincidence-pole kernel. Put $w_i=e^{2\pi iq_i/5}$, let $A$ and $B$ be the monic polynomials of the two colors, and write $P=AB$. As in the period-four construction, the cell equation is equivalent, for simple nonzero disjoint roots, to

$$
E_\lambda(z):=
z(AB)''-(4-3\lambda)A'B-(4+2\lambda)AB'=0.
\tag{2}
$$

Normalize the nonzero linear coefficient of $A$ by common root scaling and set

$$
A_\lambda(z)=z^2-z+u_\lambda,
\qquad
B_\lambda(z)=z^3+c_\lambda z^2+d_\lambda z+e_\lambda.
\tag{3}
$$

For $t=\lambda^2$, define

$$
\begin{aligned}
R(t)&=18t^2-385t+432,\\
Q(t)&=80545t^2-180000t+103680,\\
C(t)&=9t^2-340t+576.
\end{aligned}
\tag{4}
$$

The complete branch is

$$
\boxed{
\begin{aligned}
u_\lambda&=\frac{C(t)}{2[R(t)+\sqrt{Q(t)}]},\\
c_\lambda&=\frac{3\lambda+4}{4-2\lambda},\\
d_\lambda&=\frac{-(\lambda+6)c_\lambda+6(\lambda+1)u_\lambda}{4\lambda-6},\\
e_\lambda&=\frac{(2\lambda+4)u_\lambda d_\lambda}{4-3\lambda}.
\end{aligned}}
\tag{5}
$$

The square root is the positive real one. On $0\le t\le1$, $R(t)\ge65$, $Q(t)\ge4225$, and $C(t)\ge245$. Thus (5) has no singular denominator at either endpoint. The rationalized expression for $u$ is useful at $\lambda=1$, where the alternative quadratic formula has a removable $0/0$.

To derive (5), expand (2). Its coefficients of $z^3,z^2,1$ successively determine $c,d,e$ as displayed. The remaining coefficient is zero precisely when

$$
\mathcal P_t(u):=
144(t-1)(t-4)u^2-4R(t)u+C(t)=0.
\tag{6}
$$

The discriminant of (6) is $16Q(t)$. Equation (5) is its smaller real branch. The [exact calculation](finite_beta_five_site_cell.py) verifies the polynomial substitution before doing any interval arithmetic.

## Regularity without a root search

For every $t\in[0,1]$,

$$
\mathcal P_t(1/4)=180,
\qquad
\mathcal P_t(1)=81t^2+480t-576<0.
\tag{7}
$$

For $t<1$, the leading coefficient of (6) is positive, and the selected root therefore satisfies

$$
\frac14<u_\lambda<1.
\tag{8}
$$

At $t=1$, the same conclusion follows from the remaining linear equation. Thus $A$ has two simple nonzero conjugate roots.

Also $c>0$ and

$$
(\lambda+6)c-6(\lambda+1)
=\frac{5\lambda(3\lambda+2)}{2(2-\lambda)}\ge0.
\tag{9}
$$

Combining (8), (9), and the sign of $4\lambda-6$ gives $d>0$, hence $e>0$. In particular $B$ has no zero root.

The identity (2) itself excludes every remaining collision. If a simple root $r\ne0$ of $A$ were a root of $B$ of order $m\ge1$, the lowest-order term of (2) at $r$ would be the nonzero term

$$
rA'(r)m(m+1)b_m(z-r)^{m-1},
\tag{10}
$$

where $b_m$ is the leading local coefficient of $B$. The two first-derivative terms in (2) have strictly larger order. Therefore $A,B$ have no common root. Similarly, a multiple root $r\ne0$ of $B$ away from $A$ would leave the nonzero lowest term $rA(r)m(m-1)b_m(z-r)^{m-2}$. Consequently all three roots of $B$ are simple throughout the coupling interval.

This proves a regular finite cell for every $\lambda\in[0,1]$, independently of the interval certificate below.

## Color origin and centering

At zero coupling,

$$
u_0=\frac{3-\sqrt5}{2},\quad
c_0=1,\quad
d_0=\frac{\sqrt5-1}{2},\quad
e_0=\sqrt5-2.
\tag{11}
$$

Equation (2) then reduces to $zP''-4P'=0$, so $P=z^5+u_0e_0$. Its roots form a uniform pentagon. The two $A$ roots have arguments $\pm\pi/5$, and the three $B$ roots have arguments $\pm3\pi/5,\pi$. Centered logarithmic coordinates are therefore the real uniform grid $(-2,-1,0,1,2)$ with cyclic color word $BAABB$.

At physical coupling,

$$
\boxed{
u_1=\frac{49}{52},\qquad
c_1=\frac72,\qquad
d_1=\frac{343}{52},\qquad
e_1=\frac{50421}{1352}.
}
\tag{12}
$$

The path in (5) continues this grouped pentagon to the finite unequal-density cell. All roots remain nonzero and distinct, so their logarithms can be continued continuously. Subtracting their common mean gives

$$
q_i(\lambda)
=\frac5{2\pi i}
\left[\log w_i(\lambda)-\frac15\sum_j\log w_j(\lambda)\right],
\qquad \sum_iq_i=0.
\tag{13}
$$

Only a common translation is removed; the pair forces and Jacobian are unchanged. No reassignment to an alternating nearest-rounding word is made.

## Exact nonsingularity

Let $E_3,E_2,E_1,E_0$ be the coefficients of (2), in descending degree, and differentiate them with respect to $(u,c,d,e)$ while the coefficient of $z$ in $A$ remains fixed at $-1$. On the branch (5), their determinant is

$$
\begin{aligned}
\det\frac{\partial(E_3,E_2,E_1,E_0)}{\partial(u,c,d,e)}
&=4[72(t-1)(t-4)u-R(t)]\\
&=\boxed{-4\sqrt{Q(t)}}.
\end{aligned}
\tag{14}
$$

It has modulus at least $260$ on the complete interval. The exact program verifies (14) by polynomial reduction modulo (6).

For clarity, the coefficient determinant is enough to prove nonsingularity of the actual cell force after translation is removed. At a solution of (2), a variation satisfies

$$
\delta\mathcal F_i
=\frac{2\pi i}{5}\frac{\delta E(w_i)}{P'(w_i)}.
\tag{15}
$$

The term from differentiating the evaluation point vanishes because $E$ is the zero polynomial. Evaluation of a polynomial of degree at most three at five distinct roots is injective. The root-to-coefficient map is locally invertible because each color polynomial has simple roots. Finally, fixing the nonzero coefficient $-1$ of $z$ in $A$ removes precisely the common multiplicative root scaling, which is the common translation in $q$. Thus the kernel of the five-site force Jacobian consists exactly of that translation.

This argument proves regularity at the entire continued cell, rather than transferring an inverse bound from the initial grid.

## Determinant transfer

The quantitative estimate below uses an explicit identity that avoids cancellation in the direct evaluation of a four-dimensional cofactor. Let $J$ be the derivative of (1) in the $q$ coordinates, and let $J_0$ be its restriction to the orthogonal trace-zero section. Then

$$
\boxed{
|\det J_0|
=20u e\sqrt{Q(t)}
\left(\frac{2\pi}{5}\right)^8
\frac1{\operatorname{Res}(A,B)}.
}
\tag{16}
$$

Here all factors in the denominator are positive: since $A$ has conjugate roots $w_+,w_-$ and $B$ has real coefficients,

$$
\operatorname{Res}(A,B)=B(w_+)B(w_-)=|B(w_+)|^2>0.
\tag{17}
$$

A direct determinant derivation of (16) retains the relevant coordinate factors. Use $\kappa=2\pi i/5$ and first regard the linear coefficient $a$ in $A=z^2+az+u$ as variable. The determinant of the root-to-coefficient map contributes the two within-color Vandermondes, together with $\kappa^5\prod_iw_i$ in $q$ coordinates. The evaluation map in (15), after omitting one force row, has determinant modulus equal to the inverse modulus of the full five-root Vandermonde. Their ratio is $1/|\operatorname{Res}(A,B)|$. The four force rows contribute $|\kappa|^4$, and the remaining coefficient determinant is (14). Replacing one row of $J$ by the derivative of $a$ gives a determinant of modulus $|\kappa a|\,|\det J_0|/5$, because every principal cofactor of a symmetric zero-row-sum matrix equals $\det J_0/5$. Using $a=-1$ and $|\prod_iw_i|=ue$ yields

$$
|\det J_0|
=5ue|\kappa|^8
\frac{4\sqrt{Q(t)}}{|\operatorname{Res}(A,B)|},
$$

which is (16). The transfer removes no physical source term from the frozen cell.

## Uniform arithmetic certificate

The [program](finite_beta_five_site_cell.py) and [saved certificate](finite_beta_five_site_cell.json) use 160-bit Arb arithmetic and a complete dyadic interval cover of $[0,1]$. Every leaf is an interval, rather than a sampled coupling. There are $732$ accepted leaves and the maximum dyadic depth is $12$; the code checks that their dyadic lengths sum to one after the adaptive subdivision of the original partition.

The root enclosure is explicit. For the cubic, put

$$
p=d-c^2/3,\qquad q=2c^3/27-cd/3+e,
\qquad v=\left(q/2+\sqrt{q^2/4+p^3/27}\right)^{1/3},
$$
$$
\rho=c/3+v-p/(3v),\qquad
b=(\rho-c)/2,
\qquad h^2=e/\rho-b^2.
\tag{18}
$$

Every leaf proves $p,q,\rho,h^2>0$. The three cubic roots are $-\rho,b\pm ih$, and the two quadratic roots are $1/2\pm i\sqrt{u-1/4}$. Thus the calculation encloses the exact roots from (5), with no Newton iteration or unproved branch selection.

For every pair, the certificate evaluates

$$
\left|\sin\frac{\pi(q_i-q_j)}5\right|^2
=\frac{|w_i-w_j|^2}{4|w_iw_j|},
\tag{19}
$$

and proves uniformly

$$
\boxed{\quad
\left|\sin\frac{\pi(q_i-q_j)}5\right|^2>\frac13.
\quad}
\tag{20}
$$

The smallest certified interval lower bound is $0.3333924\ldots$. Since $|\sin z|\le\sinh|z|$, (20) implies the repeated-cell Euclidean clearance

$$
\boxed{\quad
\min_{\substack{1\le i,j\le5,\ m\in\mathbb Z\\(i,m)\ne(j,0)}}
|q_i-q_j-5m|
>\frac5\pi\operatorname{arsinh}\frac1{\sqrt3}
=\frac{5\log3}{2\pi}.
\quad}
\tag{21}
$$

Same-site nonzero translations have distance at least $5$ and also obey this bound.

For the Jacobian, the off-diagonal pair weights are

$$
D_{ij}=\frac{8\pi^2}{25}\frac{w_iw_j}{(w_i-w_j)^2},
\qquad
J_{ij}=-D_{ij}\ (i\ne j),
\qquad J_{ii}=\sum_{j\ne i}D_{ij}.
\tag{22}
$$

The code encloses every entry, an upper bound $M$ for its maximum row-sum norm, and a positive lower bound $D$ for (16), on the same leaf. Symmetry gives $\|J\|_2\le M$. The product of the four nonzero singular values is $|\det J_0|$, so

$$
\|J_0^{-1}\|_2\le \frac{M^3}{D}.
\tag{23}
$$

Each accepted leaf proves $M^3/D<3$. The largest certified upper bound is $2.9948976\ldots$. Hence

$$
\boxed{\quad
\sup_{0\le\lambda\le1}\|J_0(\lambda)^{-1}\|_2<3.
\quad}
\tag{24}
$$

The number in (24) is a convenient proved bound, not the exact maximum inverse norm. In particular, a direct cofactor evaluated with broad interval entries was not treated as evidence of singularity; the exact transfer (16) removes that avoidable cancellation.

## Scope for assembly

This gives a uniformly regular coupled branch at one genuinely unequal density, including its pole clearance and a norm bound for the actual five-site Jacobian. Its reflected reciprocal construction supplies density $2/5$: replace every $w_i$ by $w_i^{-1}$ and interchange the colors. The rational pair ratio changes sign under inversion, so the source and force transform into the required opposite-density equation; pair clearance and Jacobian norms are preserved.

The complementary [quadratic-color classification](finite-beta-quadratic-color-cell-classification-29.md) supplies further rational-density cells by a finite Jacobi problem at physical coupling. Neither fixed-cell theorem controls interactions between a growing number of cells, the dependence of matching errors on cell period, or the full source when the local density changes. The finite-rank trace constraint, outer edge, physical cycle, and signed coefficient asymptotic remain separate tasks.
