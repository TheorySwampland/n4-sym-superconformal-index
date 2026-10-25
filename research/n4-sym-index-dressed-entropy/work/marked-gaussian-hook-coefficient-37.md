# Integrable coefficient at the physical Fredholm mark

Date: 2026-10-25. Batch 37. The exploration entry and authoritative question were read in full. For the complete physical Gaussian contour of [batch 35](one-nome-gaussian-contour-35.md), every fixed Taylor coefficient of the Fredholm determinant at the physical mark $z=1$ is in $L^{101/100}$. Each coefficient has a convergent character formula retaining every source mode. The proof bounds Schur functions on a fixed hook before Gaussian integration; its leading quadratic Gaussian exponent is exactly the one already controlled at $z=1$. The remaining loss is quadratic in the coefficient order after integration. Consequently this result does **not** establish an analytic neighborhood in the mark or summability of the original Fredholm minor expansion. A one-mode continuation demonstrates why finite coefficients alone cannot establish either conclusion. The new derivation awaits separate review.

## Exact mark and normalization

Use all definitions and the same contour as [the complete Gaussian note](one-nome-gaussian-contour-35.md). In particular,

$$
p=e^{-\theta/17-5\pi i/102},\quad q=p^{50},\quad x=ie^{-\theta},\quad\theta=13/10,
$$

$$
h_m=\frac{3x^m-3x^{2m}-q^m(1-p^m)}{1-q^m},\qquad
f_m(s)=\frac{s^mh_m-p^m}{1-p^m},\qquad
\gamma_m=\frac{f_m}{1-f_m},
$$

$$
\kappa_1=1-i,\quad\kappa_m=1\ (m\ge2),\qquad
t_m=\kappa_m\gamma_m,\qquad
w(\xi)=(1-i)e^{i|\xi_1|^2}.
\tag{1}
$$

Here $0\le s\le1$, and the $\xi_m$ are independent standard circular complex Gaussians. Suppress $s$ when no confusion is possible. Write

$$
v_{+,m}=\sqrt{t_m/m}\,\xi_m,\qquad
v_{-,m}=\sqrt{t_m/m}\,\overline{\xi_m},\qquad
S=\sum_{m\ge1}t_m|\xi_m|^2.
\tag{2}
$$

Define two Schur specializations by their power sums

$$
A_m=(-1)^{m-1}m v_{+,m},\qquad
B_m=(-1)^{m-1}m v_{-,m}.
\tag{3}
$$

The signs in (3) are needed: the cutoff for the present Hankel convention is a width cutoff. Put

$$
r_N(\lambda)=\#\{i\ge1:\lambda_i-i\ge N\},\qquad u=1-z.
$$

For the kernel $\mathcal K_N$ defined in batch 35,

$$
\boxed{
F_N(u;\xi):=\det\bigl(I-(1-u)\mathcal K_N(\xi)\bigr)
=e^{-S}\sum_\lambda s_\lambda(A)s_\lambda(B)u^{r_N(\lambda)}.
}
\tag{4}
$$

This is the multiplicative-observable version of the Schur correlation formula in [Borodin–Okounkov, §3, equations (3.1)–(3.3)](https://arxiv.org/pdf/math/9907165). Their correlation kernel differs from the Hankel-product convention only by the diagonal conjugation $e_j\mapsto(-1)^je_j$, which leaves every principal minor unchanged. Thus the mark acts on exactly the same determinant. The cited derivation permits complex Schur specializations.

For completeness, (4) is an ordinary convergent identity at almost every Gaussian sample, not just a formal identity. The source is analytic on an annulus about the unit circle. Moreover,

$$
r_N(\lambda)\ge r\quad\Longrightarrow\quad |\lambda|\ge r(N+r),
\tag{5}
$$

so $r_N(\lambda)\le\sqrt{|\lambda|}$. For any fixed compact set of $u$ and any $a>1$, the factor $|u|^{r_N(\lambda)}$ is bounded by a finite constant times $a^{|\lambda|}$. Cauchy–Schwarz and the Schur Cauchy identity bound the resulting absolute sum by a finite multiple of

$$
\exp\left(\sum_{m\ge1}a^m|t_m||\xi_m|^2\right),
$$

provided $a>1$ is sufficiently close to one. This is almost surely finite because $t_m=O(|p|^m)$. Hence the right side of (4) is entire in $u$ and locally absolutely convergent. Its correlation expansion proves (4).

At $u=0$, the surviving partitions obey $\lambda_1\le N$. Gessel's identity with (3) gives precisely $e^{-S}D_N(e^{V_++V_-})$, so the normalization matches the batch-35 physical determinant. At $u=1$, the unrestricted Cauchy identity gives $F_N(1;\xi)=1$.

Define its sample Taylor coefficient

$$
J_{N,r}(\xi)
=[u^r]F_N(u;\xi)
=e^{-S}\sum_{r_N(\lambda)=r}s_\lambda(A)s_\lambda(B).
\tag{6}
$$

In the original mark, $\partial_z^r\det(I-z\mathcal K_N)|_{z=1}=(-1)^rr!J_{N,r}$. These are coefficients at $z=1$, not the Fredholm minors at $z=0$.

## Hook character estimate

The condition $r_N(\lambda)\le r$ is equivalent to

$$
\lambda_{r+1}\le N+r.
\tag{7}
$$

Thus these partitions lie in the $(r,N+r)$ hook. Set $k=N+2r$. For every cycle type $\mu\vdash|\lambda|$,

$$
\boxed{|\chi^\lambda(\mu)|\le k^{\ell(\mu)}\qquad
\text{if }r_N(\lambda)\le r.}
\tag{8}
$$

Here is a direct proof. In the Maya set $X_\lambda=\{\lambda_i-i\}$, let $r'=r_N(\lambda)$. There are $r'$ occupied positions at or above $N$, and exactly $N+r'$ vacant positions below $N$. Removal of a border strip of a prescribed length $m$ moves one occupied position $a$ to a vacant position $a-m$. At most $r'$ such moves start at or above $N$. Every remaining move ends in one of the $N+r'$ vacancies below $N$, and each endpoint fixes its possible starting point. Hence there are at most $N+2r'\le k$ possible removals. Removing a border strip preserves containment in the hook. Applying the Murnaghan–Nakayama recursion once per cycle proves (8).

The hook also has a useful partition-count bound. For $0<v<1$,

$$
\sum_{r_N(\lambda)\le r}v^{|\lambda|}
\le\frac1{(v;v)_r(v;v)_{N+r}}
\le\frac1{(v;v)_\infty^2}.
\tag{9}
$$

Indeed, encode a hook partition by its first $r$ rows and its residual partition of width at most $N+r$. Dropping the compatibility condition between these two pieces gives the first bound. The last constant is independent of both $N$ and $r$.

## Same quadratic Gaussian exponent

Choose a fixed $R>1$ with $R^2|p|<1$, for example $R=51/50$. Define

$$
c_m=R^m\sqrt{|t_m|/m},\qquad
L_R(\xi)=\sum_{m\ge1}c_m|\xi_m|,\qquad
C_R=(R^{-2};R^{-2})_\infty^{-2}.
\tag{10}
$$

Both $\sum_m c_m$ and $\sum_m c_m^2$ converge, uniformly on the complete activity segment. For a partition in (7), the Frobenius character formula and (8) give

$$
|s_\lambda(A)|
\le[v^{|\lambda|}]\exp\left(k\sum_{m\ge1}\frac{|A_m|v^m}{m}\right)
\le R^{-|\lambda|}e^{kL_R(\xi)}.
\tag{11}
$$

The same bound holds for $B$, since $|A_m|=|B_m|$. Combining (9)–(11) proves the pointwise bound

$$
\boxed{
e^{-\operatorname{Re}S}
\sum_{r_N(\lambda)\le r}|s_\lambda(A)s_\lambda(B)|
\le C_R\exp\left[-\operatorname{Re}S+2(N+2r)L_R(\xi)\right].
}
\tag{12}
$$

In particular (12) bounds $|J_{N,r}|$. Its quadratic exponent is exactly $-\operatorname{Re}S$, independent of the Taylor order. The entire cost of the fixed hook is linear in the Gaussian absolute values. This avoids the unrestricted absolute Schur sum, whose quadratic coefficient is too large at the physical first mode.

Let $\eta=101/100$ and

$$
a_{m,\eta}=1+\eta\operatorname{Re}t_m.
$$

The batch-35 certificate gives $a_{m,\eta}>203/10000$ uniformly in $m$ and $s\in[0,1]$, while $a_{m,\eta}=1+O(|p|^m)$. Set

$$
P_\eta=\prod_{m\ge1}a_{m,\eta}^{-1},\qquad
B_{1,\eta}=2\sqrt\pi\,\eta\sum_{m\ge1}\frac{c_m}{\sqrt{a_{m,\eta}}},\qquad
B_{2,\eta}=\eta^2\sum_{m\ge1}\frac{c_m^2}{a_{m,\eta}}.
\tag{13}
$$

All are finite, uniformly on the activity segment. A radial Gaussian integral, with $b\ge0$ and $q=b/\sqrt a$, obeys

$$
\int_{\mathbb C}\frac{d^2\xi}{\pi}e^{-a|\xi|^2+2b|\xi|}
=\frac1a\left[1+\sqrt\pi q e^{q^2}\operatorname{erfc}(-q)\right]
\le\frac1a e^{q^2+2\sqrt\pi q}.
\tag{14}
$$

Apply (14) mode by mode to the $\eta$th power of (12). Since $|w|=\sqrt2$, this proves

$$
\boxed{
\mathbb E|wJ_{N,r}|^\eta
\le2^{\eta/2}C_R^\eta P_\eta
\exp\left[B_{1,\eta}(N+2r)+B_{2,\eta}(N+2r)^2\right]<\infty.
}
\tag{15}
$$

The same bound holds with $|J_{N,r}|$ replaced by the full absolute hook sum on the left of (12), and holds uniformly for mode truncations. Almost-sure convergence and this uniform $L^\eta$ bound justify passage to all modes and integration of the Schur sum at each fixed $r$. No truncation of the physical source is used in the resulting statement.

## Exact contracted coefficient

Put

$$
a_{N,r}(f)=\mathbb E[wJ_{N,r}],\qquad
C(f)=\prod_{m\ge1}(1-f_m),\qquad
f_\mu=\prod_{j=1}^{\ell(\mu)}f_{\mu_j}.
$$

Fixed-hook interchange is justified by (12)–(15). In the Frobenius expansions of the two Schur functions, circular Gaussian integration pairs only identical cycle multiplicities. For multiplicity $b_m$, the covariance after the $e^{-S}$ tilt is $mf_m$, and its normalization is $1-f_m$. The two signs from (3) cancel. Hence

$$
\boxed{
a_{N,r}(f)=C(f)
\sum_{r_N(\lambda)=r}
\sum_{\mu\vdash|\lambda|}
\frac{\chi^\lambda(\mu)^2}{z_\mu}f_\mu.
}
\tag{16}
$$

The full double sum in (16) is absolutely convergent for each fixed $N,r$, including at $s=1$. This can also be checked without a Gaussian integral. For any $T>1$ such that

$$
A_T(f)=\sum_{m\ge1}\frac{T^m|f_m|}{m}<\infty,
$$

equations (8)–(9) give

$$
\boxed{
\sum_{r_N(\lambda)\le r}\sum_{\mu\vdash|\lambda|}
\frac{\chi^\lambda(\mu)^2}{z_\mu}|f_\mu|
\le(T^{-1};T^{-1})_\infty^{-2}
\exp\left[(N+2r)^2A_T(f)\right].
}
\tag{17}
$$

Indeed, the inner sum is bounded by the degree-$|\lambda|$ coefficient of $\exp[k^2\sum_m|f_m|v^m/m]$, and evaluation at $v=T$ supplies the factor $T^{-|\lambda|}$. The physical $f_m$ decay geometrically, so such a $T$ exists. Equation (17) also defines the coefficient continuation on the weighted source space $A_T(f)<\infty$.

For $r=0$, (16) is the ordinary finite-rank character expansion after transposing $\lambda$. Since $\chi^{\lambda'}(\mu)^2=\chi^\lambda(\mu)^2$, it equals the exact normalized index $R_N$. Thus (16) has the required physical constant term.

## Why the order estimate matters

Neither (15) nor (17) supplies a positive radius for

$$
\sum_{r\ge0}a_{N,r}(f)u^r.
\tag{18}
$$

Their upper bounds grow as $\exp[O(r^2)]$. In particular, the existence of every averaged sample derivative does not justify differentiating an averaged determinant on an open mark neighborhood: existence of that averaged determinant there is still the missing statement.

A simple continuation proves that this warning is substantive. Retain just one letter, $f_1=g$ and $f_m=0$ for $m\ge2$. Equation (16) becomes

$$
a_{N,r}(g)
=(1-g)\sum_{n\ge0}g^n
\sum_{\substack{\lambda\vdash n\\r_N(\lambda)=r}}
\frac{(\dim\lambda)^2}{n!}.
\tag{19}
$$

Each fixed-$r$ expression is entire in $g$ by (17), or directly by the fixed-hook dimension bound. For every real $g>1$, all its nonzero terms have the same negative sign. The Plancherel probabilities $\mathbb P_n(\lambda)=(\dim\lambda)^2/n!$ sum to one. Therefore Tonelli's theorem gives, for every $0<u\le1$,

$$
\begin{aligned}
\sum_{r\ge0}|a_{N,r}(g)|u^r
&=(g-1)\sum_{n\ge0}g^n\mathbb E_{\mathbb P_n}[u^{r_N(\lambda)}]\\
&\ge(g-1)\sum_{n\ge0}g^n u^{\sqrt n}
=\infty.
\end{aligned}
\tag{20}
$$

The inequality uses only (5). Thus the coefficientwise continuation has **zero Taylor radius in $u$ for every real $g>1$**, even though every coefficient in (19) is finite and its physical constant term is well-defined.

This is not a counterexample at the complete physical source. For real $g>1$, $1+\gamma=1/(1-g)$ is negative real, and the common paired Gaussian contour with $\operatorname{Re}\kappa>0$ and $\operatorname{Re}[\kappa(1+\gamma)]>0$ does not exist. Equation (19) there is a coefficientwise analytic continuation, not a new absolutely convergent Gaussian representation. No zero-radius claim for the physical complex $f_m$ follows from (20).

## Remaining target

The exact physical determinant now has a rigorously integrable Taylor jet at $z=1$, with a complete-source character formula for every coefficient. Proving an analytic mark neighborhood still requires a substantially sharper order estimate, cancellation between the character terms in (16), or direct control of the intact marked determinant before taking its Gaussian modulus. The coefficientwise theorem does not exchange the original Fredholm minor sum with the Gaussian integral, does not establish a path from $z=0$ to $z=1$, and does not imply the signed coefficient-window entropy formula. The separate [finite-degree resummation](global-fredholm-resummation-37.md) remains a way to obtain a finite signed approximation without assuming this missing mark analyticity.
