# Full angular row and clock pole

Date: 2026-10-23. Every fixed-electric-charge row of the exact SU($N$) index is a rational function of the angular fugacity. Its highest pole has a universal nonzero coefficient, independent of rank. Consequently every fixed row eventually has a definite sign, and every row of total electric degree at least three eventually increases in absolute value. The onset is not uniform in the electric charges. A relative approximation by the highest pole is in fact impossible at the simultaneous $N^2$ electric and angular scale.

These conclusions use the complete signed gauge integral. They extend the face calculation in [the angular recurrence obstruction](angular-recurrence-obstruction-30.md) to every electric row, including three strictly positive electric charges. They do not establish lower-rate transport on an interior window. The [entry](../ENTRY.md) was reread in full for this batch; the [authoritative question](../input/81-n4-sym-index-dressed-entropy.md) was read in full at the start of this task. The new deductions await independent review.

## Statement

Fix $N\ge2$ and an electric multi-index $A=(a_1,a_2,a_3)\in\mathbb Z_{\ge0}^3$. Write

$$
M=a_1+a_2+a_3,\qquad
A!=a_1!a_2!a_3!,\qquad
m_0=\min_i a_i,
$$

and define the exact Laurent row

$$
R_{N,A}(p)
=[x_1^{a_1}x_2^{a_2}x_3^{a_3}]
\mathcal I_N(x_1,x_2,x_3,p)
=\sum_{k\ge-m_0}c_N(A,k)p^k.
$$

Then

$$
\boxed{
p^{m_0}(p;p)_M R_{N,A}(p)\in\mathbb Z[p].
}
\tag{1}
$$

For $M\ge1$, its highest pole is

$$
\boxed{
R_{N,A}(p)
=\frac{(-1)^M}{A!(1-p)^M}
+O_{N,A}((1-p)^{-M+1})
\qquad(p\to1).
}
\tag{2}
$$

For fixed $N,A$ with $M\ge2$,

$$
\boxed{
c_N(A,k)
=\frac{(-1)^M}{A!(M-1)!}k^{M-1}
+O_{N,A}(k^{M-2})
\qquad(k\to+\infty).
}
\tag{3}
$$

Thus the row is eventually nonzero with sign $(-1)^M$. For $M\ge3$, it also satisfies

$$
(-1)^M\bigl(c_N(A,k)-c_N(A,k-1)\bigr)
=\frac{k^{M-2}}{A!(M-2)!}+O_{N,A}(k^{M-3})>0
\tag{4}
$$

for all sufficiently large $k$. This is exact eventual angular monotonicity for each fixed row. Neither the onset in (4) nor the error constants in (3) are controlled at $A=O(N^2)$.

## Finite affine contraction

Set $\chi(U)=\operatorname{Tr}U\operatorname{Tr}U^{-1}-1$, and retain only one vector tower:

$$
V_N(U;p)=\operatorname{PE}\!\left[-\frac{p}{1-p}\chi(U)\right],
\qquad
\mathcal T_{N,p}(F)=\int_{SU(N)}V_N(U;p)F(U)\,dU.
\tag{5}
$$

The complete affine contraction is already established in [the Coxeter heat theorem, equations (5) and (10)](ward-native-coxeter-heat-source-30.md). For every finite Laurent character sum $F$ of zero central charge, $\mathcal T_{N,p}(F)$ is a polynomial in $p$, and

$$
\mathcal T_{N,1}(F)=F(C_N),
\qquad
C_N=e^{-\pi i(N-1)/N}
\operatorname{diag}(1,\zeta,\ldots,\zeta^{N-1}),
\quad\zeta=e^{2\pi i/N}.
\tag{6}
$$

Here the value at $p=1$ means evaluation of the finite polynomial, not an unproved interchange with the infinite product in (5).

For clarity, the character formula behind (6) is

$$
\mathcal T_{N,p}(s_\lambda)
=s_\lambda(C_N)\,
p^{(\|\lambda+\rho\|^2-\|\rho\|^2)/(2N)},
\qquad
s_\lambda(C_N)\in\{0,1,-1\}.
\tag{7}
$$

The term is zero unless the residues of $\lambda_j+N-j$ modulo $N$ are all distinct. Otherwise their permutation determines the sign, and the exponent is a nonnegative integer. This is the same residue test in the affine denominator formula and in the finite Weyl determinant at $C_N$.

In particular,

$$
\operatorname{Tr}C_N=0,\qquad
\chi(C_N)=-1,\qquad
\mathcal T_{N,1}(\chi^M)=(-1)^M.
\tag{8}
$$

The sign in (2) originates from this exact gauge contraction.

## Rationality and highest pole

Write $X=x_1x_2x_3$, $s_1=x_1+x_2+x_3$, and $s_2=x_1x_2+x_1x_3+x_2x_3$. The exact single-letter function splits as

$$
f=-\frac{p}{1-p}+g,\qquad
g=\frac{s_1-s_2}{(1-p)(1-X/p)}
-\frac{X}{p(1-X/p)}.
\tag{9}
$$

Equivalently,

$$
g=\sum_{r\ge0}\frac{(s_1-s_2)X^r p^{-r}}{1-p}
-\sum_{r\ge1}X^r p^{-r}.
\tag{10}
$$

Every term has strictly positive total electric degree. Therefore the coefficient of electric degree $M$ in

$$
\operatorname{PE}[g\chi]
=\exp\left[\sum_{m\ge1}
\frac{g(x_1^m,x_2^m,x_3^m,p^m)}m\chi(U^m)\right]
\tag{11}
$$

is a finite sum of Laurent powers of $p$ times finite virtual characters. Its only denominators have the form

$$
B(p)=\prod_{m\ge1}(1-p^m)^{k_m},
\qquad \sum_m m k_m\le M.
\tag{12}
$$

For every cyclotomic polynomial $\Phi_d$, its multiplicity in $B$ is at most

$$
\sum_{d\mid m}k_m\le\left\lfloor\frac Md\right\rfloor,
$$

which is exactly its multiplicity in $(p;p)_M$. Hence $B$ divides $(p;p)_M$ in $\mathbb Z[p]$. Applying the polynomial functional (7) introduces no new denominator. This proves that $(p;p)_M R_{N,A}$ is a Laurent polynomial. The exact cone support bounds its lowest exponent by $-m_0$, and integrality of the exact index coefficients then proves (1).

A summand in (11) has pole order at $p=1$ at most the number of factors carrying a denominator in (12). This number is at most its total electric degree. Equality with $M$ occurs only when every chosen term is an $m=1$, $r=0$, degree-one scalar term $s_1\chi/(1-p)$ from (10). Terms involving a pair $x_ix_j$, $m\ge2$, $r\ge1$, or the final sum in (10) have a strict deficit in pole order.

The unique maximal-pole contribution is consequently

$$
\frac{\mathcal T_{N,p}(\chi^M)}
{a_1!a_2!a_3!(1-p)^M}.
\tag{13}
$$

Equation (8) evaluates its numerator at $p=1$ and proves (2). In particular, no other term can cancel this highest pole.

## Eventual sign and monotonicity

By (1), all poles other than the possible Laurent pole at zero lie at roots of unity. A primitive root of order $d\ge2$ has pole order at most $\lfloor M/d\rfloor\le\lfloor M/2\rfloor$. The Laurent part at zero affects only finitely many coefficients.

The pole at one has order $M$ and coefficient (2). Its coefficient contribution has leading term in (3); its remaining principal parts contribute $O_{N,A}(k^{M-2})$. Every other root contributes at most $O_{N,A}(k^{\lfloor M/2\rfloor-1})$. This proves (3).

For (4), apply the same argument to $(1-p)R_{N,A}$. At one its highest pole has order $M-1$; the orders at other roots are unchanged. If $M\ge3$, then $\lfloor M/2\rfloor-1\le M-3$, so the leading coefficient of the first difference has the stated positive sign. This proves eventual strict growth of the absolute row.

For $M=1$, each row is exactly $-p/(1-p)$, so its nonzero coefficients have constant absolute value one.

## Why the highest pole cannot control the target scaling

The coefficient contributed by the highest principal part alone is

$$
T_{N,A}(k)
=\frac{(-1)^M}{A!}
\binom{k+M-1}{M-1},
\qquad k\ge0.
\tag{14}
$$

Let $n=N^2$, take integer electric charges with $a_i/n\to\alpha_i\ge0$, put $m=\sum_i\alpha_i>0$, and assume $k/n\to v\ge0$. Stirling's formula gives

$$
\log |T_{N,A}(k)|
=-mn\log n+O(n)+o(n\log n).
\tag{15}
$$

In particular, $0<|T_{N,A}(k)|\to0$. A relative approximation

$$
c_N(A,k)=T_{N,A}(k)(1+o(1))
\tag{16}
$$

is impossible for any such sequence: its right-hand side is nonzero and tends to zero, whereas its left-hand side is an integer. If the exact coefficient vanishes, the relative error equals one; if it does not vanish, its magnitude is at least one.

This is a concrete failure of uniformity in the complete signed index. It remains true when all three limiting electric charges are strictly positive. Thus the fixed-row sign and monotonicity theorem cannot be upgraded by simply making the highest angular pole dominant in an $N^2$ window. A proof of transport at that scale must resum the lower principal parts and competing cyclotomic poles, or identify a different mechanism. The argument does not exclude an early onset of the final sign arising from that complete resummation.

## Small exact check

An exact SU(2) computation expanded (11) through total electric degree four and applied the affine selector

$$
\mathcal T_{2,p}(s_j)=(-1)^j p^{j(j+1)/2}
$$

on spin-$j$ characters. All 34 nonzero electric multi-indices through that degree obeyed (2). One genuinely three-electric row is

$$
R_{2,(1,1,1)}(p)
=\frac{p^6-3p^4+2p^3+1}{(p-1)^3},
$$

whose highest-pole coefficient is $-1$, as predicted. The calculation used exact SymPy rational functions with uv; the proof above does not rely on these finite checks.
