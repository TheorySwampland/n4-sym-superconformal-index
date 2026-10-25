# Cumulative corner bath

Date: 2026-10-25. Batch 44. Exact skew-Cauchy division of an unprojected rectangular $q$-Whittaker kernel leaves a diagonal correction supported on a finite rectangle. Its difference from the finite top kernel has onset $L+1$ in combined scalar and paired skew degree. Explicit finite-alphabet and oblique-operator bounds control this correction. The distinction from the actual projected self kernel is crucial: the latter is exactly $D_{m,R}\mathcal T_m$ and loses the rectangle width. A mixed-leg skew-Cauchy identity remains an exact bridge for a joint two-node analysis, but its complete physical source pairing is not estimated here.

The result does not yet bound the complete two-node Fredholm sector. In particular, it is not an additive bound on the number of marked interface contacts, and the finite-alphabet estimate is not a bound on the complete physical Gaussian functional. Those distinctions are essential for the target $N^2$ asymptotic.

The [entry](../ENTRY.md) was reread in full. The reference and physical coefficient norm are those of [the Whittaker inverse theorem](cumulative-whittaker-inverse-43.md). The unsuppressed individual wall return in [batch 43](cumulative-rectangular-self-wall-43.md) is retained by the bath below; it is not assumed small. No numerical calculation is used, and the new derivation awaits separate review.

## Kernel and combined degree

Let $P_\lambda(\,\cdot\,;w,0)$ and $Q_\lambda=n_\lambda^{-1}P_\lambda$ be the stable $q$-Whittaker functions, with

$$
n_\lambda=\prod_{i\ge1}(w;w)_{\lambda_i-\lambda_{i+1}},
\qquad A_k=(1-w^k)^{-1}.
$$

For integers $m,L\ge1$, put $R=(L^m)$ and define

$$
\mathcal K_{m,L}(u;X,Y)
=\sum_{\lambda\supset R}
u^{|\lambda|-|R|}P_{\lambda/R}(X)Q_{\lambda/R}(Y).
\tag{1}
$$

Each coefficient of $u$ is a finite sum. All coefficient functions are power series in $w$ with no negative powers. Give both $u$ and $w$ degree one, and write $\mathcal I_{L+1}$ for the series supported on monomials $w^a u^n$ with $a+n\ge L+1$.

The free bath and finite top kernel are

$$
\begin{aligned}
\mathcal C_A(u;X,Y)
&=\sum_\beta u^{|\beta|}P_\beta(X)Q_\beta(Y)
=\exp\left[\sum_{k\ge1}\frac{u^k}{k(1-w^k)}
\mathsf p_k(X)\mathsf p_k(Y)\right],\\
\mathcal T_m(u;X,Y)
&=\sum_{\ell(\alpha)\le m}
u^{|\alpha|}D_{m,\alpha}P_\alpha(X)Q_\alpha(Y),
\qquad D_{m,\alpha}=(w;w)_{\alpha_m}^{-1}.
\end{aligned}
\tag{2}
$$

Partitions in the second sum are padded with zeros. The central identity is

$$
\boxed{
\mathcal K_{m,L}
=\mathcal C_A\mathcal T_m+\mathcal R_{m,L},
\qquad \mathcal R_{m,L}\in\mathcal I_{L+1}.
}
\tag{3}
$$

The entire below-rectangle bath is present in $\mathcal C_A$. Thus (3) is consistent with a nonzero first wall return at every rectangle width.

## Interface factorization

Suppose $\lambda\supset R$. Split its rows as

$$
\lambda=(L+\alpha_1,\ldots,L+\alpha_m,\beta_1,\beta_2,\ldots),
\qquad n=|\lambda|-|R|=|\alpha|+|\beta|.
\tag{4}
$$

For $n\le L$, every pair $(\alpha,\beta)$ with $\ell(\alpha)\le m$ and $|\alpha|+|\beta|=n$ gives a valid partition in (4), since $\beta_1\le n\le L$. At higher degree, the condition $\beta_1\le L+\alpha_m$ must still be imposed.

Use the skew Gelfand–Tsetlin formula, whose single-variable horizontal-strip coefficient is

$$
\psi_{\lambda'/\lambda}(w)
=\prod_{i\ge1}
\begin{bmatrix}
\lambda'_i-\lambda'_{i+1}\\
\lambda'_i-\lambda_i
\end{bmatrix}_w.
\tag{5}
$$

This is the same Gaussian-binomial branching formula used in the companion inverse proof, now applied to a chain starting at $R$ rather than at the empty partition. Away from the interface between rows $m$ and $m+1$, its factors are those of the independent top and bottom chains. At the interface, put $r=\alpha'_m-\alpha_m$. The factor is exactly

$$
\begin{bmatrix}
L+\alpha'_m-\beta'_1\\r
\end{bmatrix}_w
=\frac1{(w;w)_r}
\prod_{j=1}^{r}
\left(1-w^{L+\alpha_m-\beta'_1+j}\right).
\tag{6}
$$

The horizontal-strip condition ensures $\beta'_1\le L+\alpha_m$, so the exponents in (6) are positive. Replacing the product by one leaves $1/(w;w)_r$. Relative to the ordinary top-chain last-row factor, these replacements telescope to $(w;w)_{\alpha_m}^{-1}=D_{m,\alpha}$. The resulting top and bottom chains are independent.

Every omitted term from the product in (6) has $w$ degree at least $L+\alpha_m-\beta'_1+1$. The final skew degree satisfies $n\ge\beta'_1$. Therefore every such term has

$$
\deg_w+n\ge L+1.
\tag{7}
$$

If an independent pair of chains violates the interface interlacing condition, then $\beta'_1\ge L+\alpha_m+1\ge L+1$, and its skew degree already satisfies $n\ge L+1$. It is excluded below the same threshold. Thus, coefficientwise in the combined degree,

$$
P_{\lambda/R}(X)
\equiv D_{m,\alpha}P_\alpha(X)P_\beta(X).
\tag{8}
$$

For the dual skew polynomial, use $Q_{\lambda/R}=(n_R/n_\lambda)P_{\lambda/R}$. The exact norm ratio is

$$
\frac{n_R}{n_\lambda}
=\frac{(w;w)_L(w;w)_{\alpha_m}}
{(w;w)_{L+\alpha_m-\beta_1}\,n_\alpha n_\beta}.
\tag{9}
$$

The ratio $(w;w)_L/(w;w)_{L+\alpha_m-\beta_1}$ differs from one only at $w$ degree at least $L-\beta_1+1$, or at a higher degree. Since $n\ge\beta_1$, this difference also satisfies (7). The factor $(w;w)_{\alpha_m}$ cancels $D_{m,\alpha}$ in (8). Hence

$$
Q_{\lambda/R}(Y)
\equiv Q_\alpha(Y)Q_\beta(Y).
\tag{10}
$$

Summing (8) and (10), with the exact correspondence of pairs at $n\le L$, proves (3). Products of interface factors may reuse the same large $\beta'_1$. The proof supplies the first total-degree threshold, not one independent cost $L+1$ for each marked factor.

## Exact bath division and diagonal correction

The skew-Cauchy identity strengthens (3) to an exact finite complement formula:

$$
\boxed{
\mathcal K_{m,L}=\mathcal C_A\mathcal H_{m,L},\qquad
\mathcal H_{m,L}
=\sum_{\nu\subset R}u^{|R|-|\nu|}
P_{R/\nu}(X)Q_{R/\nu}(Y).
}
\tag{10a}
$$

For $\nu\subset R$, write $\mu=\nu^c=(L-\nu_m,\ldots,L-\nu_1)$. The rectangular skew functions have the exact expressions

$$
\boxed{
P_{R/\nu}=F_{L,\mu_1}Q_\mu,\qquad
Q_{R/\nu}=D_{m,\mu}P_\mu,
\qquad F_{L,j}=\frac{(w;w)_L}{(w;w)_{L-j}}.
}
\tag{10b}
$$

To derive them, take the coefficient of $P_R$ in $P_\nu P_\sigma$ by the finite $q$-Whittaker inner product. Complementation in $m$ variables gives
$\det(U)^L P_\nu(U^{-1})=P_{\nu^c}(U)$.
The normalized finite norm of $P_R$ is one, while that of $P_\nu$ is
$h_\nu=\prod_{i<m}(w;w)_{\nu_i-\nu_{i+1}}$.
Thus the product coefficient is $\delta_{\sigma,\nu^c}h_\nu$. Terms of length greater than $m$ cannot contribute to $P_R$, because they vanish after restriction to $m$ variables and the remaining basis is independent. The stable skew adjunction formula then gives
$P_{R/\nu}=(n_R D_{m,\nu}/n_{\nu^c})P_{\nu^c}$, which is (10b); the $Q$ formula follows by its norm ratio.

Consequently the bath-divided kernel is diagonal:

$$
\boxed{
\mathcal H_{m,L}
=\sum_{\mu\subset(L^m)}u^{|\mu|}
D_{m,\mu}F_{L,\mu_1}P_\mu(X)Q_\mu(Y).
}
\tag{10c}
$$

It has $q$-Whittaker length at most $m$ in each alphabet and degree at most $mL$. At $w=0$ this is also ordinary Schur-length support. At nonzero $w$, its full stable Schur realization uses the oblique lift controlled in the [Whittaker inverse theorem](cumulative-whittaker-inverse-43.md#lift-to-the-stable-space).

Define $\widehat F_{L,j}=F_{L,j}$ for $j\le L$ and zero for $j>L$. Then

$$
\mathcal H_{m,L}-\mathcal T_m
=\sum_{\ell(\mu)\le m}u^{|\mu|}
D_{m,\mu}(\widehat F_{L,\mu_1}-1)P_\mu(X)Q_\mu(Y).
\tag{10d}
$$

For $\mu_1\le L$, the scalar difference starts at $w^{L-\mu_1+1}$; for $\mu_1>L$, its skew degree is already at least $L+1$. Equation (10d) gives a second direct proof of the combined-degree onset. It also isolates the width-$L$ factor: after transposing $\mu$, $F_{L,\mu_1}$ is the usual finite Hall–Littlewood length correction at rank $L$.

Uniformly in $L$ and $\mu$, the coefficient norms satisfy

$$
\|\widehat F_{L,\mu_1}\|_Q\le\mathcal P(Q),
\qquad
\|D_{m,\mu}(\widehat F_{L,\mu_1}-1)\|_Q
\le2\mathcal P(Q)^2.
\tag{10e}
$$

Thus the actual oblique operator diagonalized by (10d) is controlled by the same proof as the full $\mathcal D_m^{(+)}$ estimate in batch 43, with only an additional factor $2\mathcal P(Q)$ in that displayed majorant. On degree $d$, its logarithmic cost remains
$O(m^2/\tau^2+m^2\log(1+d/m^2)+\sqrt d)$.
This is an operator bound for the exact rectangle correction, not yet a bound on its pairing with the physical source.

More explicitly, use $p_m(d)$, $C_{m,d}=\binom{d+m^2-1}{d}$, the basis matrix $U$, and the stable-lift exponent $R_{m,d}(\tau)$ from batch 43, and put $\ell_\tau=\log\mathcal P(Q)$. The finite Schur coefficient matrix of the degree-$d$ kernel $\mathcal H_{m,L}$ is
$U\operatorname{diag}(D_\mu\widehat F_{L,\mu_1}n_\mu^{-1})U^{\mathsf T}$.
Its common diagonal majorant is $\mathcal P(Q)^{m+2}$. The exact endomorphism diagonalized by $P_\mu$ has the matrix
$U\operatorname{diag}(D_\mu\widehat F_{L,\mu_1})U^{-1}$.
The preceding inverse theorem therefore gives

$$
\boxed{
\begin{aligned}
\|[u^d]\mathcal H_{m,L}\|_{\tau,\mathrm{kernel}}
&\le p_m(d)C_{m,d}e^{(m^2+2)\ell_\tau},\\
\|\mathscr H_{m,L,d}^{\mathrm{fin}}\|_{\tau,\mathrm{op}}
&\le p_m(d)C_{m,d}e^{(2m^2+2)\ell_\tau},\\
\log\|\mathscr H_{m,L,d}^{\mathrm{stable}}\|_{\tau,\mathrm{op}}
&\le R_{m,d}(\tau)+(5m^2+2m+2)\ell_\tau
+2\log\bigl(p_m(d)C_{m,d}\bigr).
\end{aligned}
}
\tag{10f}
$$

The first norm is the coefficient-operator Wiener norm of the finite Schur kernel matrix; the other two refer to the corresponding endomorphism in fixed coordinates. The stable operator vanishes outside the $q$-Whittaker length-at-most-$m$ subspace. All three bounds are uniform in $L$ and remain valid under physical coefficient truncation. Replacing $\widehat F$ by $\widehat F-1$ gives the same endomorphism bounds with an additional factor two.

## Uniform finite-alphabet bound

Take $X$ and $Y$ to be alphabets of $r\ge1$ variables on the unit circle. For $0<Q,S<1$, define

$$
\|F\|_{Q,S;r}
=\sum_{a,n\ge0}Q^aS^n
\sup_{X,Y\in\mathbb T^r}|[w^a u^n]F(X,Y)|,
\qquad \mathcal P(Q)=(Q;Q)_\infty^{-1}.
\tag{11}
$$

There is the explicit bound, uniform in $L$,

$$
\boxed{
\|\mathcal R_{m,L}\|_{Q,S;r}
\le2\mathcal P(Q)^{c_{m,r}}(1-S)^{-2r^2},
\qquad c_{m,r}=2r(m+r)+2m+r.
}
\tag{12}
$$

For the proof, a nonzero skew polynomial evaluated in $r$ variables is represented by a chain of $r$ horizontal strips. Its final partition has at most $m+r$ rows. There are at most $r(m+r)$ Gaussian-binomial factors, and each is coefficientwise bounded by $\mathcal P(w)$. The number of unweighted paths is $s_{\lambda/R}(1^r)$. Therefore the coefficient norm of $P_{\lambda/R}$ is at most $\mathcal P(Q)^{r(m+r)}s_{\lambda/R}(1^r)$. The extra ratio $n_R/n_\lambda$ for $Q_{\lambda/R}$ has the sufficient coefficient majorant $\mathcal P(Q)^{2m+r}$.

Every semistandard tableau on $\lambda/R$ restricts to a tableau on the right-hand shape $\alpha$ and one on the lower shape $\beta$ from (4). Relations between the two regions can only reduce their number. Consequently

$$
s_{\lambda/R}(1^r)
\le s_\alpha(1^r)s_\beta(1^r).
$$

Summing over all independent pairs $(\alpha,\beta)$ and using the Schur Cauchy identity gives

$$
\sum_{\lambda\supset R}S^{|\lambda|-|R|}
s_{\lambda/R}(1^r)^2
\le(1-S)^{-2r^2}.
\tag{13}
$$

This bounds $\mathcal K_{m,L}$ by the right side of (12) without its factor two. For the factorized term, the same branching estimate yields

$$
\|\mathcal T_m\|_{Q,S;r}
\le\mathcal P(Q)^{r^2+1}(1-S)^{-r^2},
\qquad
\|\mathcal C_A\|_{Q,S;r}
\le\mathcal P(Q)^{r^2}(1-S)^{-r^2}.
$$

The latter follows directly from its Cauchy exponential. Since $2r^2+1\le c_{m,r}$ for $m,r\ge1$, the triangle inequality proves (12).

The support condition in (3) can now be used without marking individual contacts. For $Q<Q_*<1$ and $S<S_*<1$, put $\eta=\max(Q/Q_*,S/S_*)$. Then

$$
\boxed{
\|\mathcal R_{m,L}\|_{Q,S;r}
\le2\eta^{L+1}
\mathcal P(Q_*)^{c_{m,r}}(1-S_*)^{-2r^2}.
}
\tag{14}
$$

For example, $Q=S=e^{-2\tau}$, $Q_*=S_*=e^{-\tau}$, and $r=m$ give

$$
\log\|\mathcal R_{m,L}\|_{e^{-2\tau},e^{-2\tau};m}
\le-\tau(L+1)+\frac{\pi^2(4m^2+3m)}{6\tau}
+2m^2\log\frac1{1-e^{-\tau}}+\log2.
\tag{15}
$$

This is a bound on the complete coupling kernel, including any number of interface contacts, at finite external alphabet size. It does not assign an independent rank cost to those contacts.

## Physical pairing and remaining step

For the actual residual source

$$
b_k=\frac{(1-p^k)(1-q^k)}{(1-x_2^k)(1-x_3^k)}-1,
$$

every nonconstant monomial has physical height at least $2k$. A mixed Gaussian pairing with covariance $k b_k$ maps a bihomogeneous expression of skew degree $(n,n)$ to physical height at least $2n$. The same is true with covariance $k b_k/A_k$, since $A_k^{-1}=1-w^k$ has no negative physical powers. Because $h(w)=2$, applying such a pairing to the remainder in (3) gives the exact physical onset

$$
\boxed{h\ge2(L+1).}
\tag{16}
$$

This is the filtration statement needed to retain the low-degree wall bath before taking a physical coefficient cutoff. It follows from actual mode costs, rather than treating Gaussian contraction as degree preserving without justification.

The finite-alphabet estimate (14) is not automatically a bound for this Gaussian functional: its independent mode moments are not evaluations on a fixed finite alphabet. The complete Fredholm sector also contains both cross kernels, one of which has a constant mode coefficient, and the rectangular determinant shifts. Their joint contraction must be organized so that paired skew degree has the cost used in (16), and its norm must then be bounded. No such complete contraction estimate is supplied here.

For clarity, a formal Gaussian pairing with mixed covariance $k c_k$ has the exact bath-resummation rule

$$
\mathfrak G_c[\mathcal C_A F]
=\prod_k(1-A_kc_k)^{-1}
\mathfrak G_{c/(1-Ac)}[F].
\tag{17}
$$

The degree marker is absorbed into the first alphabet here; with explicit $u$, replace $c_k$ by $u^kc_k$ in the rule.

For the covariance $c_k=-b_k/A_k$ appearing in the normal-order representation, the new covariance is

$$
\frac{c_k}{1-A_kc_k}
=-\frac{b_k}{A_kB_k}
=w^k-f_k.
\tag{18}
$$

This has only the two physical spin denominators. However, (17) applies to the unprojected kernel $\mathcal K_{m,L}$ in (1). The actual same-rectangle kernel with the finite correction inserted is instead

$$
\begin{aligned}
\mathcal K^{D}_{m,L}
&=\sum_{\substack{\lambda\supset R\\\ell(\lambda)\le m}}
u^{|\lambda|-|R|}D_{m,\lambda}
P_{\lambda/R}(X)Q_{\lambda/R}(Y)\\
&=\boxed{D_{m,R}\mathcal T_m(u;X,Y).}
\end{aligned}
\tag{19}
$$

Indeed, for $\lambda=R+\alpha$ the exact shifted formulas are
$P_{\lambda/R}=\begin{bmatrix}L+\alpha_m\\\alpha_m\end{bmatrix}_wP_\alpha$
and $Q_{\lambda/R}=Q_\alpha$. Multiplication by
$D_{m,\lambda}=(w;w)_{L+\alpha_m}^{-1}$ leaves precisely
$D_{m,R}D_{m,\alpha}$. Thus a projected individual self kernel has no surviving width barrier, consistently with the earlier wall calculation. Substituting (18) for its source without first establishing the required joint inclusion-exclusion would be incorrect.

For mixed polynomial legs, the exact available identity is

$$
\sum_\eta P_{\eta/(R+\lambda)}(X)Q_{\eta/\mu}(Y)
=\mathcal C_A(X,Y)
\sum_{\kappa\subset\mu}
P_{\mu/\kappa}(X)Q_{(R+\lambda)/\kappa}(Y).
\tag{20}
$$

If $\lambda,\mu$ have length at most $m$, the bath-divided expression has $q$-Whittaker length at most $m$ in each alphabet. This follows from the same finite-variable length ideal used in (10b). It supplies finite relative-Cauchy kernels for a joint analysis. Their pairing with the effective covariance is still required: bounding the two full stable lifts separately can produce a compression with modes $A_k^2 c_k^{\rm eff}$, restoring a third scalar denominator after the metric factors are included. The finite-alphabet and oblique-operator estimates therefore do not automatically establish an $O(\tau^{-2})$ bound for that relative-source contraction.

Finally, (3) is not yet a first-return resolvent with a reset after each coupling. Several interface contacts can share a lower partition with $\beta_1$ near $L$, so their costs need not add. A proof of an iterated renewal expansion requires an actual reset or an estimate of the whole coupling kernel under the physical Gaussian functional. Equations (3), (14), and (16) provide an explicit bath factorization and a uniform kernel bound for that next step. They establish no new $a^{4/3}$ or $a^{3/2}$ upper rate for the original signed coefficients.
