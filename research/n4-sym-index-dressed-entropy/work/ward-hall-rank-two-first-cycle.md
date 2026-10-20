# Rank-two repeated first-cycle bound

The rank-two source has a uniform all-degree bound for its contribution from the cycle type \(1^a\). The proof resums the finite Macdonald moment before taking coefficient norms. Its denominator contains each factor \(1-uh^j\) only once, and the remaining numerator is a polynomial with nonnegative coefficients. An exact positive recurrence proves this statement in every degree. This result does not yet bound the sum over all cycle types in the Schur source. The deductions await independent review.

## Statement

Use the normalized rank-two expectation and the complete bath from [the finite-moment note](ward-hall-rank-two-moment.md):

\[
\Delta_2(x;h,u)
=\frac{(x;h)_\infty(x^{-1};h)_\infty}
{(ux;h)_\infty(u/x;h)_\infty},
\qquad
\langle F\rangle_{h,u}
=\frac{\operatorname{CT}_x F(x)\Delta_2(x;h,u)}
{\operatorname{CT}_x\Delta_2(x;h,u)},
\]
\[
W_2(h,u)=\frac{1}{(1-u)(1-u^2)(u^2h;h)_\infty}.
\]

Put

\[
T=z+z^{-1},\qquad x=z^2,\qquad
M_a(h,u)=\langle T^{2a}\rangle_{h,u},
\qquad
A_1(h,u)=\frac{1-u}{(1-h)^2}.
\]

Thus \(T^2=2+x+x^{-1}\) is the Laurent insertion for one cycle of length one. For \(0\leq H,U<1\), let

\[
\|F\|_{H,U}=\sum_{b,c\geq0}|[h^bu^c]F|H^bU^c,
\qquad
\delta=1-H,\qquad
\mathcal Z(H)=\frac1{(H;H)_\infty},
\qquad
\mathcal A_2(U)=\frac1{(1-U)(1-U^2)}.
\]

For every integer \(a\geq0\),

\[
\boxed{
\|W_2 A_1^aM_a\|_{H,U}
\leq
\mathcal A_2(U)\mathcal Z(H)\,
2^a\binom{2a}{a}
\left(\prod_{j=1}^a[j]_H\right)\delta^{-a}
\leq
\mathcal A_2(U)\mathcal Z(H)\,
8^a a!\,\delta^{-a}.
}
\tag{1}
\]

Here \([j]_h=1+h+\cdots+h^{j-1}\), and an empty product is one. The exponential base is independent of both strict radii. The norm includes both the thermal and Hall coefficients.

For \(\eta\vdash a\), the term of cycle type \(1^a\) in the completed Schur insertion is

\[
\mathcal C_{2,\eta}^{(1^a)}
=(-1)^a\frac{f^\eta}{a!}W_2 A_1^aM_a,
\]

so (1) gives

\[
\boxed{
\|\mathcal C_{2,\eta}^{(1^a)}\|_{H,U}
\leq
\mathcal A_2(U)\,8^a f^\eta
\delta^{-a}\mathcal Z(H).
}
\tag{2}
\]

This is a bound on one specified cycle contribution, not on the full Schur insertion.

## Parameter shift

The density has the exact shift relation

\[
\Delta_2(x;h,uh)
=(1-ux)(1-u/x)\Delta_2(x;h,u)
=\bigl((1+u)^2-uT^2\bigr)\Delta_2(x;h,u).
\tag{3}
\]

The first moment from the finite-moment formula is

\[
M_1(h,u)=\frac{(1+u)(1-h)}{1-uh}.
\tag{4}
\]

Consequently the ratio of the two constant-term normalizations in (3) is

\[
(1+u)^2-uM_1(h,u)
=\frac{(1+u)(1-u^2h)}{1-uh}.
\tag{5}
\]

Multiplying (3) by \(T^{2a}\), taking constant terms, and using (5) proves

\[
\boxed{
uM_{a+1}(h,u)
=(1+u)^2M_a(h,u)
-\frac{(1+u)(1-u^2h)}{1-uh}M_a(h,uh).
}
\tag{6}
\]

This identity is an exact relation between normalized moments. In particular, no norm of the density has been substituted for the normalized expectation.

## Positive numerator

For every \(a\geq0\), there is a polynomial \(N_a(h,u)\) with nonnegative integer coefficients and degree at most \(a\) in \(u\) such that

\[
\boxed{
M_a(h,u)=\frac{(1-h)^a N_a(h,u)}{(uh;h)_a}.
}
\tag{7}
\]

To prove this in all degrees, start with \(N_0=1\). Substitution of (7) in (6) gives

\[
u(1-h)N_{a+1}(h,u)
=(1+u)\left[
(1+u)(1-uh^{a+1})N_a(h,u)
-(1-u^2h)N_a(h,uh)
\right].
\tag{8}
\]

Write

\[
N_a(h,u)=\sum_{k=0}^a n_{a,k}(h)u^k,
\qquad
n_{a,k}=0\quad\text{when }k<0\text{ or }k>a.
\]

The coefficient of \(u^j\) inside the square brackets in (8) is

\[
(1-h^j)n_{a,j}
+(1-h^{a+1})n_{a,j-1}
+(h^{j-1}-h^{a+1})n_{a,j-2}.
\tag{9}
\]

It vanishes at \(j=0\) and \(j=a+2\). For \(1\leq j\leq a+1\), division by \(1-h\) yields a polynomial with nonnegative coefficients. Thus the exact recurrence is

\[
\boxed{
N_{a+1}(h,u)
=(1+u)\sum_{j=1}^{a+1}u^{j-1}
\left(
[j]_h n_{a,j}(h)
+[a+1]_h n_{a,j-1}(h)
+h^{j-1}[a+2-j]_h n_{a,j-2}(h)
\right).
}
\tag{10}
\]

All three terms in each summand are nonnegative polynomials. Induction proves both the polynomial assertion and its positivity, as well as the degree bound in \(u\). Equation (8), hence (6), identifies these polynomials with the normalized moments, including the removable zero-parameter limits.

For example,

\[
N_1=1+u,
\qquad
N_2=(1+u)\bigl(2+h+u(1+2h)\bigr).
\]

There are two useful exact endpoint evaluations:

\[
\boxed{
N_a(h,1)=\binom{2a}{a}\prod_{j=1}^a[j]_h,
\qquad
N_a(1,u)=(2a-1)!!(1+u)^a.
}
\tag{11}
\]

For the first, setting \(u=1\) cancels the numerator and denominator of the defining density. Its normalized even moment is then \(\operatorname{CT}_z T^{2a}=\binom{2a}{a}\); substitution in (7) gives the stated polynomial identity. This is also the radial limit from the strict bidisk. For the second, evaluating (10) at \(h=1\) gives

\[
N_{a+1}(1,u)
=(1+u)\left((1-u^2)\partial_uN_a(1,u)
+(a+1+au)N_a(1,u)\right),
\]

from which the formula follows by induction. In particular,

\[
N_a(1,1)=\frac{(2a)!}{a!}.
\tag{12}
\]

## Joint coefficient estimate

For \(j\geq1\), define

\[
G_j(h,u)=\frac{1-u}{(1-h)(1-uh^j)}.
\]

An exact cancellation before taking norms gives

\[
G_j(h,u)
=\frac1{1-h}-\frac{u[j]_h}{1-uh^j}.
\tag{13}
\]

The first term has Hall degree zero and the second has strictly positive Hall degree. Both displayed majorants have nonnegative coefficients. Therefore

\[
\begin{aligned}
\|G_j\|_{H,U}
&=\delta^{-1}+\frac{U[j]_H}{1-UH^j}\\
&\leq\delta^{-1}+\frac{[j]_H}{1-H^j}
=2\delta^{-1}.
\end{aligned}
\tag{14}
\]

The normalized repeated-cycle insertion factors exactly as

\[
A_1^aM_a=N_a(h,u)\prod_{j=1}^aG_j(h,u).
\tag{15}
\]

Positivity and (11) imply

\[
\|N_a\|_{H,U}=N_a(H,U)
\leq N_a(H,1)
=\binom{2a}{a}\prod_{j=1}^a[j]_H.
\tag{16}
\]

Applying the joint Wiener product inequality to (15), then using (14), proves the non-bath part of (1). Finally, the bath has nonnegative coefficients and

\[
\|W_2\|_{H,U}=W_2(H,U)
=\frac{\mathcal A_2(U)}{(U^2H;H)_\infty}
\leq\mathcal A_2(U)\mathcal Z(H).
\tag{17}
\]

The estimates \(\binom{2a}{a}\leq4^a\) and \(\prod_{j=1}^a[j]_H\leq a!\) complete the proof of (1).

## Scope

The source cycle centralizer for \(1^a\) is \(z_{1^a}=a!\), exactly the factorial appearing in (1). This gives (2) with the desired one-thermal-pole-per-cell scaling for every source degree and every strict Hall radius.

The complete Ward prefactor can also be retained. For \(0\leq\rho<1\),

\[
\|(\xi;u)_\infty\xi^2
\mathcal C_{2,\eta}^{(1^a)}\|_{\rho,H,U}
\leq
\rho^2(-\rho;U)_\infty
\mathcal A_2(U)\,8^a f^\eta
\delta^{-a}\mathcal Z(H).
\tag{18}
\]

Cycles of length \(m>1\) introduce \(1-h^m\) and \(1-u^m\). Expanding their Laurent insertions into powers of \(T\) does not automatically extend (15): higher moments then have unmatched factors \(1-uh^j\), and their thermal zeros \(1-h\) do not cancel poles at the other \(m\)th roots of unity. A joint coefficient estimate for those mixed insertions remains necessary for the full rank-two Schur theorem.
