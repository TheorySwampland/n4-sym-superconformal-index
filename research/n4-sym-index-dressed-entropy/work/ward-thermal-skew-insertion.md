# Thermal Macdonald skew insertion

A finite paired source of degree $r$ in the native Macdonald pairing at parameters $(h,u)$ has a normalized insertion cost polynomial in the bath degree $n$. The bound below keeps the complete weight $q^nW_ND_{N,\rho}$ intact and never estimates an integral form of degree $n$. It is a deduction from the joint coefficient bound for raw power-sum multiplication in [ward-macdonald-skew.md, equation (6)](ward-macdonald-skew.md#endpoint-restriction), and inherits that result's awaiting-review status. No estimate of the remaining bath or grand-rank sum is asserted here.

## Native pairing and source

All Macdonald functions in this note have the ordinary parameters $(h,u)$. Put

$$
\Pi_{h,u}(Z,X)=\operatorname{Exp}\!\left[\frac{1-u}{1-h}ZX\right],
\qquad
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty}.
\tag{1}
$$

Use the normalized finite Macdonald pairing from [ward-hall-thermal-source.md](ward-hall-thermal-source.md). Its exact norm is

$$
\langle P_\lambda,Q_\kappa\rangle_{N;h,u}
=\delta_{\lambda\kappa}D_{N,\lambda},
\qquad
D_{N,\lambda}
=\prod_{i=1}^{\ell(\lambda)}
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}},
\quad \ell(\lambda)\le N.
\tag{2}
$$

The bath and the asymmetric source are exactly

$$
\operatorname{Exp}\!\left[\frac{q(1-u)}{1-h}ZZ^{-1}\right]
=\sum_\rho q^{|\rho|}P_\rho(Z)Q_\rho(Z^{-1}),
\tag{3}
$$

$$
\operatorname{Exp}\!\left[\frac{AZ}{1-h}\right]
\operatorname{Exp}\!\left[-\frac{(1-q)(1-u)}{1-h}BZ^{-1}\right]
=\Pi_{h,u}\!\left(Z,\frac A{1-u}\right)
\Pi_{h,u}\bigl(Z^{-1},-(1-q)B\bigr).
\tag{4}
$$

Every alphabet operation in these formulas is plethystic. In particular, the second source in (4) has mode multiplier $-(1-q^m)(1-u^m)/(1-h^m)$, not the ordinary scalar power of its mode-one multiplier. Applying the sign involution to either source alphabet does not change any dimension-weighted norm below, so the conventions with an additional sign alphabet are covered as well.

The skew Cauchy multiplication formulas are

$$
P_\rho(Z)\Pi_{h,u}(Z,X)
=\sum_{\lambda\supseteq\rho}P_\lambda(Z)Q_{\lambda/\rho}(X),
\qquad
Q_\rho(Z)\Pi_{h,u}(Z,Y)
=\sum_{\lambda\supseteq\rho}Q_\lambda(Z)P_{\lambda/\rho}(Y).
\tag{5}
$$

Consequently the source component of bidegree $(r,r)$ in the normalized pairing of (3)–(4) is

$$
\boxed{
K_{N,r}(A,B)
=\sum_{\substack{\rho\subseteq\lambda,\ |\lambda/\rho|=r\\\ell(\lambda)\le N}}
q^{|\rho|}D_{N,\lambda}
Q_{\lambda/\rho}\!\left[\frac A{1-u}\right]
P_{\lambda/\rho}[-(1-q)B].
}
\tag{6}
$$

There is one finite norm factor and no remaining stable norm quotient. Unequal source degrees vanish. For $r=0$, formula (6) is the original bath sum $\sum_{\ell(\rho)\le N}q^{|\rho|}D_{N,\rho}$.

## Raw endpoint estimate

Fix $0\le U<1$ and let $C_U$ be the explicit constant from [ward-macdonald-skew.md, equation (6)](ward-macdonald-skew.md#endpoint-restriction). That result is a joint Wiener estimate in ordinary parameters $(a,s)$ at radii $(1,U)$, for each of the two raw bases separately. Substituting

$$
(a,s)=(h,u)
$$

therefore gives, for $|\gamma/\beta|=m\ge1$,

$$
\left\|[P_\gamma]p_mP_\beta\right\|_{H,U},\quad
\left\|[Q_\gamma]p_mQ_\beta\right\|_{H,U}
\le\frac m2C_U^m,
\qquad 0\le H\le1.
\tag{7}
$$

No inverse parameter, unit-circle continuation, or normalized geometric mean is used in (7). Although the statement of the cited note first emphasizes such a normalized quantity, its equation (6) explicitly proves the stronger raw bounds in both bases at $(|a|,|s|)=(1,U)$.

Let $\rho\subseteq\lambda$ with $|\lambda/\rho|=r$, and let $\nu=(\nu_1,\ldots,\nu_k)\vdash r$. Every intermediate partition in a contributing product of multiplication operators $p_{\nu_i}$ lies between the prescribed endpoints. There are at most

$$
\frac{r!}{\prod_{i=1}^k\nu_i!}
\tag{8}
$$

such chains: assign the $r$ prescribed cells to the ordered steps, with $\nu_i$ cells assigned to step $i$. The partition condition only decreases this count. Since $\nu_i\le\nu_i!$, equation (7) gives, in either raw basis,

$$
\boxed{
\left\|[P_\lambda]p_\nu P_\rho\right\|_{H,U},\quad
\left\|[Q_\lambda]p_\nu Q_\rho\right\|_{H,U}
\le r!C_U^r.
}
\tag{9}
$$

This estimate is independent of $|\rho|$ and its shape.

## Source coefficient estimate

For a degree-$r$ symmetric polynomial $F[A]=\sum_{\alpha\vdash r}F_\alpha s_\alpha[A]$, use

$$
\|F\|_{\mathrm{dim};Q,H,U}
=\sum_{\alpha\vdash r}f^\alpha\|F_\alpha\|_{Q,H,U}.
\tag{10}
$$

The analogous paired norm has weight $f^\alpha f^\beta$. Frobenius expansion and $|\chi^\alpha(\nu)|\le f^\alpha$ imply

$$
\|p_\nu\|_{\mathrm{dim}}
\le\sum_{\alpha\vdash r}(f^\alpha)^2=r!,
\qquad
\sum_{\nu\vdash r}\frac1{z_\nu}=1.
\tag{11}
$$

Take $0\le Q\le1$, $0\le H<1$, and put $\delta=1-H$. Expanding the first exponential in (4) and then using (5) gives

$$
Q_{\lambda/\rho}\!\left[\frac A{1-u}\right]
=\sum_{\nu\vdash r}
\frac{p_\nu[A]}{z_\nu}
\prod_{i=1}^{\ell(\nu)}\frac1{1-h^{\nu_i}}
[P_\lambda]p_\nu P_\rho.
\tag{12}
$$

There are $\ell(\nu)\le r$ reciprocal factors, each of norm at most $\delta^{-1}$. Equations (9)–(11) prove

$$
\boxed{
\left\|Q_{\lambda/\rho}\!\left[\frac A{1-u}\right]\right\|_{\mathrm{dim};Q,H,U}
\le C_U^r(r!)^2\delta^{-r}.
}
\tag{13}
$$

For the second source, the same expansion uses the $Q$-basis coefficient in (9) and replaces each factor $(1-h^{\nu_i})^{-1}$ by

$$
-\frac{(1-q^{\nu_i})(1-u^{\nu_i})}{1-h^{\nu_i}}.
$$

Its joint coefficient norm is at most $4\delta^{-1}$. Therefore

$$
\boxed{
\left\|P_{\lambda/\rho}[-(1-q)B]\right\|_{\mathrm{dim};Q,H,U}
\le4^rC_U^r(r!)^2\delta^{-r}.
}
\tag{14}
$$

The cancellation of the first source's factor $1-u$ took place in (4) before the estimate. In particular, (13) introduces no reciprocal pure-$u$ factor.

## Normalized finite insertion

Normalize each summand of (6) by its original bath weight. The finite norm ratio is exactly a product over the added cells:

$$
\frac{D_{N,\lambda}}{D_{N,\rho}}
=\prod_{(i,j)\in\lambda/\rho}
\frac{1-h^{j-1}u^{N-i+1}}{1-h^ju^{N-i}},
\qquad \ell(\lambda)\le N.
\tag{15}
$$

Every denominator has strictly positive $h$ exponent $j\ge1$, while $N-i\ge0$. There are exactly $r$ denominators. Each numerator has norm at most two, so

$$
\left\|\frac{D_{N,\lambda}}{D_{N,\rho}}\right\|_{H,U}
\le(2/\delta)^r.
\tag{16}
$$

Combining (13), (14), and (16) gives the local paired estimate

$$
\boxed{
\left\|
\frac{D_{N,\lambda}}{D_{N,\rho}}
Q_{\lambda/\rho}\!\left[\frac A{1-u}\right]
P_{\lambda/\rho}[-(1-q)B]
\right\|_{\mathrm{dim}\otimes\mathrm{dim};Q,H,U}
\le(8C_U^2)^r(r!)^4\delta^{-3r}.
}
\tag{17}
$$

The three powers of $\delta^{-r}$ come from the two source expansions and the finite norm ratio. None is charged to a cell of $\rho$.

If $|\rho|=n$, there are at most $(n+r+1)^r$ partitions $\lambda\supseteq\rho$ with $|\lambda/\rho|=r$. Indeed, add the cells one at a time; every intermediate partition has at most $n+r+1$ addable corners, and every endpoint has at least one such chain. Thus, with

$$
\mathcal J_{N,\rho,r}(A,B)
=\sum_{\substack{\lambda\supseteq\rho,\ |\lambda/\rho|=r\\\ell(\lambda)\le N}}
\frac{D_{N,\lambda}}{D_{N,\rho}}
Q_{\lambda/\rho}\!\left[\frac A{1-u}\right]
P_{\lambda/\rho}[-(1-q)B],
\tag{18}
$$

the complete normalized insertion satisfies

$$
\boxed{
\|\mathcal J_{N,\rho,r}\|_{\mathrm{dim}\otimes\mathrm{dim};Q,H,U}
\le(8C_U^2)^r(r!)^4(n+r+1)^r\delta^{-3r}.
}
\tag{19}
$$

For $r=0$, the insertion is one. Formula (6), multiplied by the scalar mass, is therefore exactly

$$
\boxed{
W_NK_{N,r}
=\sum_{\ell(\rho)\le N}q^{|\rho|}W_ND_{N,\rho}\,
\mathcal J_{N,\rho,r}.
}
\tag{20}
$$

Equation (19) bounds the marked factor in (20). The remaining weight $q^{|\rho|}W_ND_{N,\rho}$ has not been split into separate hook factors or estimated in this argument.

## Bath radius enlargement

For fixed $0<Q<Q'<1$, put $a=\log(Q'/Q)>0$. If $r\ge1$, then

$$
(n+r+1)^r e^{-an}
\le\left[r\left(2+a^{-1}\right)\right]^r,
\qquad n\ge0.
\tag{21}
$$

To prove this, write the left side as $[(n+r+1)e^{-an/r}]^r$ and use $ne^{-an/r}\le r/(ae)$ and $r+1\le2r$. Consequently the polynomial bath-degree cost can be absorbed by changing only the bath radius:

$$
Q^n\|\mathcal J_{N,\rho,r}\|
\le(Q')^n
\left[8C_U^2(2+a^{-1})\right]^r(r!)^4r^r\delta^{-3r}.
\tag{22}
$$

This is $\exp O_{Q,Q',U}(r\log(r+1))\delta^{-3r}$, with no factorial in $n$. If a universal degree-cost constant is preferred, any fixed factor $L^r$ in (22) can be replaced by $e^Lr!$, since $L^r/r!\le e^L$. The extra cost then belongs to a parameter-dependent prefactor and one additional source factorial.

Combining (20) or (22) with a retained scalar bath estimate is a separate step. In particular, no unrestricted absolute value of the original grand-rank integrand has been used to prove this insertion lemma.
