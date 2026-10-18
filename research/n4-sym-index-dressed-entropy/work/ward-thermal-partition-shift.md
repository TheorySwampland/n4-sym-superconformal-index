# Thermal partition shift at fixed charge

The complete hook source has a rational thermal coefficient at every fixed tangential charge and hook degree. Its numerator admits a bound uniform in the finite rank. The resulting positive partition-shift envelope grows as $\exp(O((k+b)\log(k+b+2)))$ in the charge $k$ and hook degree $b$; it does not establish summability over all tangential charges. This constructive bound retains the scalar hook factor and awaits independent review.

## Normalization

Write

$$
D_m=1-h^m,\qquad M_m=(1-q^m)(1-u^m),\qquad y_m=(-hz)^m,
\qquad A_m=h^m-y_m.
$$

The scalar hook factor and the finite-rank Haar integral are

$$
Z_A=\prod_{m\geq1}(D_m+y_m)^{-1},\qquad
I_N=\mathbb E_{U(N)}\exp\left[\sum_{m\geq1}\frac1m
\left(1-\frac{M_m}{D_m+y_m}\right)p_m(Z)p_m(Z^{-1})\right].
\tag{1}
$$

All identities below are formal coefficient identities. For $N\geq1$, the baseline activity $-h^m/D_m$ has mass $(h;h)_\infty$, independent of $N$. After dividing by that mass, its pairing is the normalized finite-variable Macdonald pairing with parameters $(h,0)$, denoted $\langle\cdot,\cdot\rangle_{N;h,0}$. Thus

$$
\begin{aligned}
Z_A I_N
&=\prod_{m\geq1}\left(1+\frac{y_m}{D_m}\right)^{-1}
\sum_\nu\frac{S_\nu}{z_\nu}
\langle p_\nu,p_\nu\rangle_{N;h,0},\\
S_m
&=\frac{q^m+u^m-(qu)^m}{D_m}
+\sum_{\ell\geq1}(-1)^{\ell-1}
\frac{M_m y_m^\ell}{D_m^{\ell+1}},
\qquad S_\nu=\prod_iS_{\nu_i}.
\end{aligned}
\tag{2}
$$

Here $z_\nu=\prod_m m^{m_m(\nu)}m_m(\nu)!$. In particular, (2) has no extra rank-dependent vacuum denominator. The case $N=0$ is separate: $I_0=1$, so $Z_AI_0=Z_A$.

Put $\mathfrak D_j(h)=(h;h)_j$, with $\mathfrak D_0=1$. For $a,c,b\geq0$, set $k=a+c$ and $s=k+b$. The fixed-charge claim is

$$
\boxed{
[q^a u^c z^b](Z_A I_N)
=\frac{h^b P_{N,a,c,b}(h)}{\mathfrak D_k(h)\mathfrak D_b(h)^2},
\qquad P_{N,a,c,b}\in\mathbb Q[h],\quad N\geq1.
}
\tag{3}
$$

## Polynomial pairing and denominator

The finite $q$-Whittaker norm is

$$
\langle P_\lambda,P_\mu\rangle_{N;h,0}
=\mathbf1_{\lambda=\mu}\prod_{i=1}^{N-1}
(h;h)_{\lambda_i-\lambda_{i+1}},\qquad \ell(\lambda)\leq N.
\tag{4}
$$

In this paragraph $P_\lambda$ denotes the Macdonald polynomial, rather than the numerator in (3). The elementary Pieri rule is polynomial: if $\lambda/\mu$ is a vertical $r$-strip, its coefficient in $e_rP_\mu$ is

$$
\prod_{\substack{i\geq1:\lambda_i=\mu_i,\quad
\lambda_{i+1}=\mu_{i+1}+1}}
(1-h^{\mu_i-\mu_{i+1}}).
\tag{5}
$$

There are at most $r$ factors. Iterating (5) and using Newton's identity expresses every $p_\nu$ polynomially in the $P_\lambda$ basis. Equation (4) therefore makes every pairing in (2) a polynomial in $h$.

In a term contributing to $q^a u^c z^b$, let $r_m$ count baseline insertions from the first term of $S_m$, let $j_m$ count hook insertions, and let $\beta_m$ count the total scalar and inserted hook order at mode $m$. Its denominator is

$$
\prod_mD_m^{r_m+\beta_m+j_m},\qquad
\sum_m m r_m\leq k,\quad \sum_m m\beta_m=b,\quad
\sum_m m j_m\leq b.
\tag{6}
$$

Its symmetric-function degree is $n=\sum_m m(r_m+j_m)\leq s$, and its thermal numerator contains $h^b$. If $\sum_m m m_m\leq K$, then $\prod_m(1-h^m)^{m_m}$ divides $\mathfrak D_K(h)$: its multiplicity at a primitive $d$th root is at most $\lfloor K/d\rfloor$. Applying this separately to the three groups in (6) proves (3). The only possible poles are roots of unity; their orders at a primitive $d$th root are at most

$$
\left\lfloor\frac{k}{d}\right\rfloor
+2\left\lfloor\frac{b}{d}\right\rfloor.
\tag{7}
$$

## Stable rank

If $N>s$, every pairing needed in (2) equals the stable pairing

$$
\langle p_\nu,p_\nu\rangle_{h,0}=z_\nu\prod_iD_{\nu_i}.
$$

The stable sum in (2) is $\prod_m(1-D_mS_m)^{-1}$. Since

$$
1-D_mS_m=\frac{M_mD_m}{D_m+y_m},
$$

the complete scalar hook factor cancels it to give

$$
\boxed{
[q^a u^c z^b](Z_A I_N)
=\mathbf1_{b=0}[q^a u^c]
\frac1{(q;q)_\infty(u;u)_\infty},\qquad N>k+b.
}
\tag{8}
$$

This is exact stabilization at fixed charge, including the hook source.

## Numerator bound

For a polynomial $F$, write $\|F\|_1=\sum_j|[h^j]F|$. The following coarse but uniform pairing estimate is sufficient:

$$
\boxed{\quad
\|\langle p_\nu,p_\nu\rangle_{N;h,0}\|_1
\leq32^n n!,\qquad n=|\nu|.
\quad}
\tag{9}
$$

Indeed, (5) bounds the coefficient norm of $P_\lambda$ in $e_\alpha$ by $2^nK_{\lambda',\alpha}\leq2^nf^\lambda$. The number $K_{\lambda',\alpha}$ counts the same vertical-strip chains as in the Schur Pieri rule, and standardization injects these tableaux into the $f^\lambda$ standard tableaux. Newton's identity gives

$$
p_m=\sum_{\alpha\vdash m}(-1)^{m-\ell(\alpha)}
\frac{m(\ell(\alpha)-1)!}{\prod_jm_j(\alpha)!}\,e_\alpha.
$$

Its absolute coefficient sum is $2^m-1$. Consequently the elementary expansion of $p_\nu$ has absolute coefficient sum at most $2^n$, and its $P_\lambda$ coefficient has norm at most $4^nf^\lambda$. Each norm in (4) has at most $n$ factors $1-h^j$, hence norm at most $2^n$. Finally, $\sum_{\lambda\vdash n}(f^\lambda)^2=n!$ proves (9), also after omitting partitions of length greater than $N$.

For denominator clearing, suppose $m_1+\cdots+m_\ell\leq K$. Partition an initial segment of $\{1,\ldots,K\}$ into consecutive blocks of lengths $m_i$, and choose a multiple $a_i$ of $m_i$ in its block. Pairing the distinct numerator factors $1-h^{a_i}$ with their denominators gives positive geometric polynomials. Therefore

$$
\left\|\frac{\mathfrak D_K(h)}{\prod_{i=1}^\ell(1-h^{m_i})}\right\|_1
\leq K^\ell2^{K-\ell}\leq(2K)^K.
\tag{10}
$$

The value for $K=0$ is defined to be one. The three denominator groups in (6) thus cost at most $(2k)^k(2b)^{2b}$.

It remains to bound the numerical activity weights, including all exponential factorials. After taking their absolute values, setting both tangential variables to $x$, and omitting the thermal numerators and denominators already estimated, their generating function is

$$
E(x,z)=\frac1{(1-x)^2(1-x^2)}
\prod_{r\geq1}
\frac1{(1-z^r)^2(1-xz^r)^2(1-x^2z^r)}.
\tag{11}
$$

The first factor comes from the baseline insertions. The scalar hook product contributes one copy of $\prod_r(1-z^r)^{-1}$, and the hook insertions contribute the remaining product by exponentiating $\sum_{m,r\geq1}(1+x^m)^2z^{mr}/m$. Thus

$$
C_0:=E(1/2,1/2)<\infty,
\qquad [x^kz^b]E(x,z)\leq C_0\,2^{k+b}.
$$

Combining (9)--(11), using $n\leq s$, proves

$$
\boxed{
\|P_{N,a,c,b}\|_1
\leq L_{k,b}:=C_0\,64^s s!\,(2k)^k(2b)^{2b},
\qquad s=k+b,
}
\tag{12}
$$

with $0^0=1$. The estimate is independent of $N,a,c$ once $k=a+c$ is fixed.

## Positive partition-shift envelope

Let $V_{k,b}(h)=(\mathfrak D_k\mathfrak D_b^2)^{-1}$ and set its coefficients at negative indices to zero. If $k+2b>0$, its coefficients are nonnegative and nondecreasing, because its denominator contains $1-h$. Equation (3) and the triangle inequality yield

$$
\boxed{
\left|[h^d q^a u^c z^b](Z_A I_N)\right|
\leq L_{k,b}\,[h^{d-b}]V_{k,b}(h).
}
\tag{13}
$$

For $k=b=0$, the coefficient in (3) is exactly one and the same assertion holds directly. For $0\leq H<1$, the full thermal coefficient norm consequently obeys

$$
\sum_{d\geq0}H^d\left|[h^d q^a u^c z^b](Z_A I_N)\right|
\leq\frac{H^b L_{k,b}}{(H;H)_k(H;H)_b^2}.
\tag{14}
$$

For $d\geq b$ and $k+2b>0$, the partition coefficient in (13) is also at most $\binom{d-b+k+2b-1}{k+2b-1}$. These are fixed-charge bounds: the numerator grows as $\exp(O(s\log(s+2)))$, and the denominator retains a charge-dependent thermal loss. Neither (12) nor (14) provides an all-charge Wiener bound at fixed nonzero tangential radii.

## Single-mode refinement

For one cycle, (9) improves to

$$
\|\langle p_n,p_n\rangle_{N;h,0}\|_1\leq8^n.
\tag{15}
$$

To see this, write $p_n=\sum_{\lambda\vdash n}a_\lambda(h)P_\lambda$ and put $L=\lambda_1$, $\delta_i=\lambda_i-\lambda_{i+1}$. The evaluation identity

$$
P_\lambda[1-v;h,0]
=(-v)^{n-L}h^{\sum_{i\geq2}\binom{\lambda_i}{2}}(v;h)_L
$$

linearized at $v=1$, followed by stable orthogonality, gives

$$
a_\lambda(h)=(-1)^{n-L}h^{\sum_{i\geq2}\binom{\lambda_i}{2}}
\frac{(1-h^n)(h;h)_{L-1}}{\prod_i(h;h)_{\delta_i}}.
\tag{16}
$$

The quotient is a polynomial with nonnegative coefficients. Indeed, it equals

$$
\frac{1-h^n}{1-h^L}{L\brack\delta_1,\delta_2,\ldots}_h.
$$

For any $d\mid L$ with $d\nmid n=\sum_i i\delta_i$, the remainders of the $\delta_i$ modulo $d$ have positive sum divisible by $d$. The Gaussian multinomial therefore contains the missing cyclotomic factor, proving polynomiality. It is also symmetric unimodal. If a nonnegative symmetric unimodal polynomial $P=\sum_jp_jh^j$ of degree $D$ has polynomial quotient $Q=(1-h^a)P/(1-h^b)$, then $Q$ is symmetric and, for $j\leq\deg(Q)/2$,

$$
[h^j]Q=\sum_{r\geq0}(p_{j-rb}-p_{j-a-rb})\geq0.
$$

The inequality follows from symmetry and unimodality, since $j-rb\leq(D+a-b)/2<(D+a)/2$. This proves the asserted positivity in (16).

Thus $\|a_\lambda\|_1=|a_\lambda(1)|=n(L-1)!/\prod_i\delta_i!$. Summing these values over $\lambda\vdash n$ gives $2^n-1$, the same Newton coefficient sum used above. Equation (4) now bounds the pairing norm by $2^n(2^n-1)^2\leq8^n$. This refinement treats a single cycle only; it does not prove a bound of the form $C^n z_\nu$ for arbitrary cycle type, which would be needed to remove the factorial loss in (12). One possible sufficient input would be a native finite-rank compression whose $p_m$ creation operator has Wiener norm $O(C^{m/2}\sqrt m)$, with the usual occupation factor $\sqrt{j+1}$; positivity at real $h$ alone does not supply that estimate.

The companion [ward-native-gram-compression.md](ward-native-gram-compression.md) now proves the multicycle bound $4^n z_\nu$ by affine Laurent-character contraction. The coarse numerator estimate (12) is retained as proved here; no improved all-charge summation is claimed from that new input.
