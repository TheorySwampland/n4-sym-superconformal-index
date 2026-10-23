# Rational Pieri contraction and geometric deformation

Date: 2026-10-23. The complete rational thermal functional has nonnegative joint coefficients for arbitrary products of elementary and complete symmetric sources on both sides. Its bound is the product of their dimensions at the identity times the same rank-independent partition factor as in the scalar $p_1$ theorem. Signed Newton conversion then controls every geometric $h$-jet and the complete native $p_1$ packet in an explicit $h=O(N^{-2})$ tube, at arbitrary strict independent rational radii. A growing finite $h$-degree prefix has a subquadratic common rank cost. The fixed-radius physical deformation and its unbounded-degree tail remain open. The derivation awaits separate review.

## Finite rational functional

Use the normalization of [the rational scalar packet](ward-native-rational-p1-thermal-resummation-27.md). For symmetric polynomials $F,G$ in $N$ variables, define

$$
\begin{aligned}
\mathcal R_N[F,G](q,u)
&=\int_{U(N)}F(Z)G(Z^{-1})
\exp\left[\sum_{m\ge1}\frac{q^m+u^m-(qu)^m}{m}
p_m(Z)p_m(Z^{-1})\right]dU\\
&=\sum_{\ell(\nu)\le N}
\frac{q^{|\nu|}}{(u;u)_{m_0(\nu)}}
\bigl(M_G^{\dagger_N}M_F\bigr)_{\nu\nu}.
\end{aligned}
\tag{1}
$$

The second identity is the same finite Hall pairing and bath contraction as for $F=G=p_1^r$, applied before specializing the insertion. The finite adjoint uses the bilinear Hall–Littlewood Gram coefficient

$$
g_{N,\nu}(0,u)
=\frac{(u;u)_N}{\prod_{a\ge0}(u;u)_{m_a(\nu)}},
\qquad m_0(\nu)=N-\ell(\nu).
\tag{2}
$$

All partitions are padded to $N$ rows. In particular, the zero-part population is retained in (2). The factor multiplying the diagonal in (1) is the exact product of the finite scalar normalization and the density, not a changed thermal measure.

For $0<Q,U<1$, put

$$
\mathcal Z_{Q,U}=
\frac1{(Q;Q)_\infty(U;U)_\infty}.
\tag{3}
$$

## Elementary strip and its finite reverse

Write ${n\brack k}_u=(u;u)_n/[(u;u)_k(u;u)_{n-k}]$ for the Gaussian binomial, with value zero for an inadmissible lower index. Multiplication by $e_s$ adds a vertical strip. Describe a legal strip $\lambda/\nu$ by integers $k_a$, where $k_a$ rows of initial length $a$ are extended by one box. Then

$$
0\le k_a\le m_a(\nu),\qquad
\sum_{a\ge0}k_a=s,\qquad
m_a(\lambda)=m_a(\nu)-k_a+k_{a-1},\quad k_{-1}=0.
\tag{4}
$$

The Hall–Littlewood vertical Pieri formula gives

$$
(M_{e_s})_{\lambda\nu}
=\prod_{a\ge1}{m_a(\lambda)\brack k_{a-1}}_u.
\tag{5}
$$

A primary reference for (5) is [Warnaar, equations (1.1a)–(1.2)](https://people.smp.uq.edu.au/OleWarnaar/pubs/Pieri.pdf). The finite adjoint is obtained by multiplying (5) by $g_{N,\lambda}/g_{N,\nu}$. Substituting (2) and (4) cancels the occupation factorials and yields

$$
\boxed{
(M_{e_s}^{\dagger_N})_{\nu\lambda}
=\prod_{a\ge0}{m_a(\nu)\brack k_a}_u.
}
\tag{6}
$$

Both matrices therefore have entries in $\mathbb Z_{\ge0}[u]$. The $a=0$ factor in (6) is essential; omitting the finite zero-part norm would spoil the reverse-strip formula. At $s=1$, (5)–(6) reduce to the destination-population $u$-integers in the scalar hopping theorem.

## Complete symmetric strip and its finite reverse

To distinguish a complete symmetric function from the geometric parameter, denote it by $h_s^{\rm sym}$. For any $\lambda\supseteq\nu$ of size difference $s$, set

$$
d_i=\lambda'_i-\nu'_i\ge0,\qquad
\kappa(\lambda/\nu)=\sum_{i\ge1}\binom{d_i}{2}.
\tag{7}
$$

The complete-symmetric Hall Pieri rule, [Warnaar, equations (1.4)–(1.5)](https://people.smp.uq.edu.au/OleWarnaar/pubs/Pieri.pdf), is

$$
(M_{h_s^{\rm sym}})_{\lambda\nu}
=u^{\kappa(\lambda/\nu)}
\prod_{i\ge1}{m_i(\nu)+d_i\brack d_i}_u.
\tag{8}
$$

Here $m_i(\lambda)=m_i(\nu)+d_i-d_{i+1}$ for $i\ge1$, and $m_0(\lambda)=m_0(\nu)-d_1$. Multiplication by the complete finite Gram ratio consequently gives

$$
\boxed{
(M_{h_s^{\rm sym}}^{\dagger_N})_{\nu\lambda}
=u^{\kappa(\lambda/\nu)}
\prod_{i\ge0}{m_i(\lambda)+d_{i+1}\brack d_{i+1}}_u.
}
\tag{9}
$$

Indeed, the numerator occupation factorial in the $i$th factor of (8) is $(u;u)_{m_i(\lambda)+d_{i+1}}$. After the Gram cancellation, the denominator factors $(u;u)_{d_i}$ telescope by an index shift, with the missing $d_1$ supplied by the $i=0$ factor in (9). Both (8) and (9) are again polynomials with nonnegative coefficients.

## Complete positive source contraction

Let $F$ and $G$ each be a product of any finite collection of $e_a$ and $h_b^{\rm sym}$. Products of their forward matrices and reversed adjoint matrices have nonnegative entries. Since $(u;u)_{m_0}^{-1}$ also has nonnegative coefficients, (1) proves

$$
[q^a u^b]\mathcal R_N[F,G]\ge0.
\tag{10}
$$

At every fixed $q$ degree, the sum over bath partitions is finite; each source word has finite degree. Thus this is a formal coefficient assertion before a convergence bound is used. If $F$ and $G$ have unequal total degrees, the trace is zero.

At real $Q,U\in(0,1)$ the finite Hall pairing is positive, and multiplication by a polynomial has norm at most its supremum on the unitary torus. For the specified products, their nonnegative monomial coefficients give

$$
\|M_F\|\le F(1^N),\qquad
\|M_G\|\le G(1^N),
\tag{11}
$$

where

$$
e_a(1^N)=\binom Na,\qquad
h_b^{\rm sym}(1^N)=\binom{N+b-1}{b}.
$$

Apply (11) to each normalized diagonal matrix element in (1). The rational vacuum bound gives $\mathcal R_N[1,1](Q,U)\le\mathcal Z_{Q,U}$. Together with coefficient positivity, this proves the complete joint estimate

$$
\boxed{
\|\mathcal R_N[F,G]\|_{Q,U}
\le\mathcal Z_{Q,U}F(1^N)G(1^N).
}
\tag{12}
$$

The same statement holds for nonnegative finite linear combinations of such products, by linearity. It retains every bath partition, every endpoint, and the exact finite Gram pairing. It holds on every strict independent $(q,u)$ bidisk, including nonaccretive complex points; it is not a bound on the absolute rational Haar density.

## Signed power-sum conversion

General power-sum insertions need not inherit (10). They can nevertheless be bounded by using the complete positive contraction only after their finite Newton expansion. The exact formula is

$$
p_m=\sum_{k=1}^m(-1)^{m-k}\frac mk
\sum_{\substack{a_1+\cdots+a_k=m\\a_i\ge1}}
e_{a_1}\cdots e_{a_k}.
\tag{13}
$$

Define the finite elementary majorant at rank $N$ by

$$
\begin{aligned}
B_m(N)
&=\sum_{k=1}^m\frac mk
\sum_{a_1+\cdots+a_k=m}
\prod_{i=1}^k\binom N{a_i}\\
&=m[t^m]\log\frac1{2-(1+t)^N}.
\end{aligned}
\tag{14}
$$

In particular $B_1(N)=N$ and $B_2(N)=N(2N-1)$. Using $\binom Na\le N^a$ and $\sum_k(m/k)\binom{m-1}{k-1}=2^m-1$ gives

$$
B_m(N)\le(2^m-1)N^m\le(2N)^m.
\tag{15}
$$

For a cycle partition $\gamma=(m_1,\ldots,m_\ell)$, expand each power sum in (13), then apply (12) to the complete mixed elementary functional. This proves

$$
\boxed{
\left\|\mathcal R_N[p_1^r p_\gamma,p_1^r p_\gamma]\right\|_{Q,U}
\le\mathcal Z_{Q,U}N^{2r}\prod_{j=1}^\ell B_{m_j}(N)^2.
}
\tag{16}
$$

The estimate is deliberately weaker than an optimal all-mode source theorem. Its rank factor charges the total cycle degree, not merely the number of cycles. It suffices for a finite geometric jet because that total degree is bounded by the jet order. The negative rational power-sum example is recorded in [the cycle witness](ward-native-rational-cycle-witness-28.md); thus replacing the signed conversion by a general power-sum positivity assertion is unavailable.

## Exact geometric expansion

Return to the full native packet $\mathcal S_{N,r}(q,h,u)$, with the original thermal variable $q$. Let $X_m=p_m(Z)p_m(Z^{-1})$ and $M_m=(1-q^m)(1-u^m)$. The contracted Haar formula gives the exact identity

$$
\mathcal S_{N,r}(q,h,u)
=\frac1{(h;h)_\infty}
\mathcal R_N\!\left[
X_1^r\exp\left(-\sum_{m\ge1}\sum_{k\ge1}
\frac{M_m}{m}h^{mk}X_m\right)\right].
\tag{17}
$$

The one-argument notation in (17) means the same rational Haar functional applied to the displayed Laurent insertion. Equation (17) retains the complete signed geometric activity; it follows from

$$
1-\frac{M_m}{1-h^m}
=(q^m+u^m-(qu)^m)-M_m\frac{h^m}{1-h^m}.
$$

For a fixed coefficient $[h^d]$, only finitely many multiplicities $n_{m,k}$ occur. Their power-sum insertion has cycle degree $\sum_{m,k}m n_{m,k}\le d$. Apply (16) to each already contracted rational moment, and use $\|M_m\|_{Q,U}\le(1+Q^m)(1+U^m)$. This yields the scalar generating majorant

$$
\boxed{
\sum_{d\ge0}H^d
\bigl\|[h^d]\mathcal S_{N,r}\bigr\|_{Q,U}
\le\mathcal Z_{Q,U}N^{2r}\mathcal B_N(H;Q,U),
}
\tag{18}
$$

where

$$
\mathcal B_N(H;Q,U)
=\frac1{(H;H)_\infty}
\exp\left[
\sum_{m\ge1}
\frac{(1+Q^m)(1+U^m)B_m(N)^2}{m}
\frac{H^m}{1-H^m}
\right].
\tag{19}
$$

The expansion factorials are retained: they are precisely what exponentiates the multiplicities $n_{m,k}$ into (19). This proof does not estimate either the signed geometric factor or the rational Haar density separately in modulus.

More generally, replace $X_1^r$ in (17) by $F(Z)G(Z^{-1})$, where $F,G$ are products covered by (12). The same argument replaces $N^{2r}$ by $F(1^N)G(1^N)$ in (18) and in every bound below. The signed geometric expansion does not require the two original source products to coincide.

## An all-order tube and growing prefix

Fix $0<\tau<1$ and set

$$
H_N=\frac{\tau}{4N^2},\qquad
C_\tau=
\frac{(1-\tau)^{-4/(1-\tau/4)}}{(\tau/4;\tau/4)_\infty}.
\tag{20}
$$

The crude bound (15), together with $(1+Q^m)(1+U^m)\le4$, proves

$$
\begin{aligned}
\log\mathcal B_N(H_N;Q,U)
&\le-\log(H_N;H_N)_\infty
 +\frac4{1-H_N}\sum_{m\ge1}\frac{\tau^m}{m}\\
&\le\log C_\tau.
\end{aligned}
$$

Therefore the full packet, at all source degrees and all ranks, satisfies

$$
\boxed{
\|\mathcal S_{N,r}\|_{Q,H_N,U}
\le C_\tau\mathcal Z_{Q,U}N^{2r}.
}
\tag{21}
$$

This is a joint coefficient estimate in all three native parameters, on a rank-dependent tube adjoining the full rational bidisk. No accretive restriction on $Q,U$ is imposed. In particular the $r$-dependence has no extra factorial or radius-dependent exponential base.

Since the majorant in (18) is nonnegative, it also gives the degreewise bound

$$
\boxed{
\bigl\|[h^d]\mathcal S_{N,r}\bigr\|_{Q,U}
\le C_\tau\mathcal Z_{Q,U}N^{2r}
\left(\frac{4N^2}{\tau}\right)^d.
}
\tag{22}
$$

For any fixed strict $H$ and integer cutoff $D_N\ge0$, define the finite prefix $\mathcal S^{\le D_N}_{N,r}=\sum_{d=0}^{D_N}h^d[h^d]\mathcal S_{N,r}$. Then

$$
\|\mathcal S^{\le D_N}_{N,r}\|_{Q,H,U}
\le C_\tau\mathcal Z_{Q,U}N^{2r}(D_N+1)
\max\left(1,\frac{4HN^2}{\tau}\right)^{D_N}.
\tag{23}
$$

Thus $D_N\log(N+1)=o(N^2)$ gives a subquadratic common logarithmic prefactor at every fixed strict tuple. This controls the complete bath and source contraction at each retained deformation degree, rather than selecting a bounded set of bath partitions.

Under the physical substitution $h=quw$, different $h$ degrees become different $w$ degrees, and

$$
\left\|[w^d]\mathcal S_{N,r}(q,quw,u)\right\|_{Q,U}
=(QU)^d\left\|[h^d]\mathcal S_{N,r}(q,h,u)\right\|_{Q,U}.
\tag{24}
$$

Consequently (23) controls the complete physical $w$-degree prefix with $H=QUW$. It does not bound the remaining $w$-degree tail at the fixed corner radii. The all-order tube (21) shrinks with rank and cannot be substituted for that fixed-radius obligation. The negative first geometric coefficient in [the companion note](ward-native-first-deformation-28.md) also excludes extending the rational argument by coefficient positivity of the deformed packet itself.
