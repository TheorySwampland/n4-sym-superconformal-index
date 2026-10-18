# Character bound for a finite superalphabet kernel

A Schur specialization in geometric even and odd alphabets admits an all-tail estimate whose exponential base depends only on the largest odd letter. The number of geometric alphabets costs a polynomial in the total degree. Applied to the formal $r|r$ Macdonald Cauchy contraction, this gives a universal base $2$ and polynomial degree $O(r^2)$ for its complete character factor. This is a new derivation awaiting review. A bound for the dual spectral functional is still required before this becomes a bounded-Durfee projector theorem.

## Superalphabet estimate

Let $E=(e_i)$ and $O=(o_j)$ be nonnegative alphabets satisfying

$$
0\leq e_i\leq1,\qquad
0\leq o_j\leq T,\qquad T\geq1,
\qquad \sum_i e_i+\sum_j o_j<\infty.
$$

There may be finitely many unit letters. Let $p$ be the number of $e_i=1$, and let $v$ be the number of $o_j=T$. Assume $p+v\geq1$; a harmless even unit letter can otherwise be adjoined. Define $z_j=o_j/T$ and

$$
C(E,O;T)
=T^v
\prod_{e_i<1}\frac1{1-e_i}
\prod_{z_j<1}\left(1+\frac{Tz_j}{1-z_j}\right).
\tag{1}
$$

The products are finite under the summability assumption. Write $\varepsilon O$ for the odd alphabet, with $p_m[\varepsilon O]=(-1)^{m-1}p_m[O]$. If $\mu\vdash d$ and $b=d-\mu_1$, then

$$
\boxed{
s_\mu[E+\varepsilon O]
\leq C(E,O;T)\,T^b f^\mu
\binom{d+p+v-1}{p+v-1}.
}
\tag{2}
$$

The same bound applies to the absolute value of a complex superalphabet after replacing each letter by its modulus. A virtual negative alphabet $-Y$ can be written $\varepsilon(-Y)$, so it is included as well.

## Standardization proof

Use the usual super semistandard tableaux: even letters may repeat in a row but not in a column, while odd letters may repeat in a column but not in a row. Fix any total order of the labelled even and odd letters. Standardizing a tableau gives a standard tableau of shape $\mu$ and a weakly increasing word of its $d$ letters. This is an injection: the word and the standard tableau recover the original filling. Ignoring the compatibility restrictions between that word and the standard tableau only increases the resulting positive sum.

There are at most $b$ odd cells below the first row. In the first row, each odd letter occurs at most once. For a tableau using $a$ distinct odd letters,

$$
\prod_{\text{odd cells}}o_j
=T^{\#\{\text{odd cells}\}}
\prod_{\text{odd cells}}z_j
\leq T^bT^a\prod_{\text{odd cells}}z_j.
\tag{3}
$$

Thus it suffices to charge one factor $T$ for the presence of each distinct odd letter in the weak word. The generating function for these weak words is

$$
W(x)
=\prod_i\frac1{1-e_ix}
\prod_j\left(1+\frac{Tz_jx}{1-z_jx}\right).
\tag{4}
$$

There are $f^\mu$ possible standard tableaux, so (3) gives

$$
s_\mu[E+\varepsilon O]
\leq T^b f^\mu[x^d]W(x).
$$

Separate the unit letters in (4). Their factor is

$$
\frac{(1+(T-1)x)^v}{(1-x)^{p+v}}.
$$

Its degree-$n$ coefficient is at most
$T^v\binom{n+p+v-1}{p+v-1}$. All other factors have nonnegative coefficients and total coefficient sum equal to the products in (1) without $T^v$. Their convolution therefore proves (2). Infinite alphabets follow by monotone passage from their finite truncations.

The only exponential cost in $b$ is $T^b$. Dense geometric progressions near the unit circle enlarge the prefactor, rather than changing this tail base.

## Macdonald Cauchy alphabet

Set $a=qu$, $t=u^{-1}$, and use plethystic alphabets

$$
A=\frac{1-u^{-1}}{1-q},
\qquad
\widehat A=\frac{1-q^{-1}}{1-u}.
$$

Then $A^{-1}=a\widehat A$, where the inverse is modewise: $p_m[A^{-1}]=p_m[A]^{-1}$. For $r$-letter alphabets $X,Y,X',Y'$, consider

$$
\mathcal B_r
=A XX'+\widehat A YY'
-a^{-1/2}(XY'+YX').
\tag{5}
$$

All letters of $X,Y,X',Y'$ are taken on the unit circle. Either consistent square-root branch may be used in (5). The estimate only uses its modulus.

For clarity, this alphabet arises algebraically from

$$
C_m(X,Y)=p_m(X)-a^{-m/2}p_m[A]^{-1}p_m(Y),
$$

because

$$
p_m[A]C_m(X,Y)C_m(X',Y')=p_m[\mathcal B_r].
\tag{6}
$$

Thus a power-sum contraction with the character $\chi^\mu$ retains the whole character as the single Schur value $s_\mu[\mathcal B_r]$. Equation (6) is only algebraic; it makes no assertion about a super-Macdonald scalar product or its contour continuation.

On the parameter torus $|q|=Q$, $|u|=U$, with $1/2\leq Q,U<1$, take

$$
T=\max(Q^{-1},U^{-1})\leq2.
$$

An absolute superalphabet majorant for (5) consists, for each of $r^2$ pairs, of the even letters

$$
1,Q,Q^2,\ldots,
\qquad
1,U,U^2,\ldots,
$$

and the odd letters

$$
U^{-1},U^{-1}Q,U^{-1}Q^2,\ldots,
\qquad
Q^{-1},Q^{-1}U,Q^{-1}U^2,\ldots,
$$

together with two odd letters $(QU)^{-1/2}$. All odd moduli are at most $T$. There are $2r^2$ even unit letters and at most $4r^2$ odd letters attaining $T$.

Since the alphabets are $r^2$ copies of this fixed list, their constant in (1) is at most $C_*(Q,U)^{r^2}$ for a finite $C_*$. Applying (2) yields

$$
\boxed{
\sup_{|X_i|=|Y_i|=|X'_i|=|Y'_i|=1}
|s_\mu[\mathcal B_r]|
\leq C_*(Q,U)^{r^2}\,2^b f^\mu
\binom{d+6r^2-1}{6r^2-1}.
}
\tag{7}
$$

For distinct $Q,U$, exactly one odd geometric head attains $T$ in each copy, and the binomial in (7) can be replaced by $\binom{d+3r^2-1}{3r^2-1}$. The coarser version covers both cases uniformly.

Every coefficient in the finite variables of $s_\mu[\mathcal B_r]$ is bounded by the same supremum, by Cauchy extraction. Therefore (7) also supplies a degree-polynomial estimate when a finite hook or determinant formula extracts such coefficients.

## Scope

Equation (7) has the desired all-tail form for the character factor: a universal exponential base, a parameter-dependent prefactor raised to $r^2$, and a polynomial in $d$ of degree $O(r^2)$. For $r$ logarithmic in $d$, its logarithm is $O_*(\log^3 d)$.

The full contracted projector additionally contains dual-function evaluations and spectral norm factors. Those factors have not been estimated here. In particular, this lemma does not authorize taking absolute values in a super-Macdonald contour formula outside its proved chamber, and it does not establish a bound for the sum of large-Durfee projectors.
