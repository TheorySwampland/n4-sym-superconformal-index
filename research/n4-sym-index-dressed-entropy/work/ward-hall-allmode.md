# All-mode Hall–Littlewood boundary estimate

This note proves a uniform estimate for every power-sum multiplication mode on the Hall–Littlewood boundary. It gives a joint coefficient bound for every cycle type at $q=0$, extending the separate results in [ward-root-hall.md](ward-root-hall.md). The proof combines an explicit local skew coefficient, connected support, a root-of-unity filtration, and polynomial division. This is a new derivation and remains subject to independent review.

## Statement

Write $P_\lambda(X;t)=P_\lambda(X;0,t)$ and

$$
\phi_a(t)=\prod_{j=1}^a(1-t^j),
\qquad
b_\lambda(t)=\prod_{r\ge1}\phi_{m_r(\lambda)}(t).
$$

At a generic point $|t|=1$, define

$$
\mathsf B=\operatorname{diag}(|b_\lambda(t)|),
\qquad
\delta_m=|1-t^m|,
\qquad
\mathcal T_m=\sqrt{\delta_m}\,
\mathsf B^{-1/2}M_{p_m}\mathsf B^{1/2}.
$$

Here the coefficient matrix of $M_{p_m}$ uses the $P$ basis. There is a universal constant $C$ such that, for every $m\ge1$ and $n\ge0$,

$$
\boxed{\quad
\|\mathcal T_m:\Lambda_n\longrightarrow\Lambda_{n+m}\|_{2\to2}
\le C^m\sqrt{n+m}.
\quad}
$$

The argument below permits the conservative choice $C=2048$. No estimate depends on the order of a root of unity.

Let $d_\rho(\xi;0,u)$ be the power-sum diagonal of the Ward resolvent from [ward-gaussian.md](ward-gaussian.md), with $|\rho|=h$. For $\varrho\ge0$ put

$$
\|f\|_{1,\varrho}
=\sum_{j,k\ge0}|[u^j\xi^k]f|\varrho^k.
$$

The all-mode estimate implies, for every $\rho\vdash h$,

$$
\boxed{\quad
\|d_\rho(\xi;0,u)\|_{1,\varrho}
\le
\sqrt{(h+1)\left(1+\binom h2\right)}
[2C^2(1+\varrho)]^h.
\quad}
$$

Thus the full Hall–Littlewood boundary has a joint $(u,\xi)$ Wiener estimate with an exponential constant uniform in the cycle type. Independent complex $(q,u)$ control is a separate question.

## Polynomial coefficient

For $\mu\subset\lambda$, $|\lambda|-|\mu|=m$, write

$$
A_{\lambda\mu}=[P_\lambda]p_mP_\mu,
\qquad
D_{\mu\lambda}=[P_\mu]\partial_{p_m}P_\lambda.
$$

Both coefficients are polynomials in $t$. Indeed, the Hall–Littlewood transition to the monomial basis is unitriangular over $\mathbb Q[t]$, so its inverse in each homogeneous degree is also polynomial. Multiplication and differentiation have constant rational matrices in the power basis.

Hall–Littlewood adjunction gives

$$
mD_{\mu\lambda}
=(1-t^m)A_{\lambda\mu}\frac{b_\mu}{b_\lambda}.
$$

Define

$$
J_{\lambda\mu}=(1-t^m)A_{\lambda\mu},
\qquad
V_{\lambda\mu}=A_{\lambda\mu}^2\frac{b_\mu}{b_\lambda},
$$

$$
W_{\lambda\mu}=(1-t^m)V_{\lambda\mu}=mA_{\lambda\mu}D_{\mu\lambda},
\qquad
F_{\lambda\mu}=(1-t^m)W_{\lambda\mu}
=J_{\lambda\mu}^2\frac{b_\mu}{b_\lambda}.
$$

In particular, $W$ and $F$ are polynomials. On the unit circle, the squared absolute entry of $\mathcal T_m$ is $|W_{\lambda\mu}|$. The distinction between $W$ and $F$ is useful: the local transfer bounds $F$ directly, while a further zero of $F$ at each $m$th root controls the bulk part of $\mathcal T_m$.

## Local skew factor

For a skew diagram $\nu/\mu$, put

$$
d_j=\nu'_j-\mu'_j,
\qquad
e_j=d_{j+1},
\qquad
b_j=m_j(\mu),
\qquad
a_j=b_j+d_j-e_j=m_j(\nu).
$$

The specialization of the skew Hall–Littlewood function at the negative alphabet factors as

$$
Q_{\nu/\mu}[-1]=\prod_{j\ge1}C(d_j,e_j,b_j),
$$

where

$$
C(d,e,b)
=t^d\sum_{k=0}^d(-t)^{-k}
t^{\binom{d-k}{2}}
\begin{bmatrix}b+d-e\\k\end{bmatrix}_t
\begin{bmatrix}b+d-k\\b\end{bmatrix}_t.
\tag{1}
$$

A Gaussian binomial with an inadmissible lower index is zero. The expression is polynomial for the admissible data $d,e,b\ge0$, $b+d-e\ge0$.

For a primary source for the skew specialization, see [Jing and Liu, §4.1, equations (4.1)–(4.2)](https://arxiv.org/html/2310.15730#S4.SS1). To obtain (1), their sum over a vertical strip $\nu/\eta$ uses independent integers $k_j=\nu'_j-\eta'_j$ with $0\le k_j\le\min(d_j,a_j)$. The vertical-strip coefficient is $\prod_j\bigl[\begin{smallmatrix}a_j\\k_j\end{smallmatrix}\bigr]_t$, while the remaining specialization contributes $t^{\sum_j\binom{d_j-k_j}{2}}\prod_j\bigl[\begin{smallmatrix}b_j+d_j-k_j\\b_j\end{smallmatrix}\bigr]_t$. This gives the displayed product.

The finite Gaussian binomial identity converts (1) into either of the forms

$$
C(d,e,b)
=t^{d(d+1)/2}[z^d]
\frac{(t^{-d}z;t)_d}{(t^{b-e}z;t)_{e+1}},
\tag{2}
$$

$$
C(d,e,b)
=(-1)^d\sum_{r=0}^d(-1)^r
t^{r(r+1)/2-er}
\begin{bmatrix}d\\r\end{bmatrix}_t
\begin{bmatrix}e+r\\r\end{bmatrix}_t(t^b)^r.
\tag{3}
$$

Regard (3) as a polynomial in $X=t^b$, with $|t|=1$. Since the Gaussian binomial has nonnegative coefficients, the sum of the absolute coefficients in $X$ is at most

$$
\sum_{r=0}^d\binom dr\binom{e+r}r
\le2^e3^d.
\tag{4}
$$

If $d>e$, put $h=d-e$. At $X=t^{-s}$, $1\le s\le h$, the denominator in (2) divides its numerator and leaves a polynomial in $z$ of degree $h-1<d$. Thus

$$
C(X)=\prod_{s=1}^{h}(1-Xt^s)R(X),
\qquad\deg R\le e.
$$

The first $e+1$ coefficients of $\prod_{s=1}^{h}(1-Xt^s)^{-1}$ have total absolute sum at most $\binom{h+e}{e}$. Therefore

$$
\|R\|_{X,1}\le2^e3^d\binom de\le2^e6^d.
$$

After multiplying by the Hall–Littlewood norm ratio, the extracted factors become square roots. Together with the direct estimate (4) when $d\le e$, this proves

$$
\left|C(d,e,b)\right|
\sqrt{\left|\frac{\phi_b(t)}{\phi_{b+d-e}(t)}\right|}
\le(6\sqrt2)^{d+e}.
\tag{5}
$$

All statements are first made at generic $t$ and then extended when the displayed polynomial expressions have limits. Multiplying (5) over the sites gives

$$
|Q_{\nu/\mu}[-1]|\sqrt{|b_\mu/b_\nu|}
\le72^{|\nu|-|\mu|}.
\tag{6}
$$

## Derivative bound

The Hall–Littlewood Cauchy identity gives the coefficient identity

$$
J_{\lambda\mu}
=\left.\partial_xQ_{\lambda/\mu}[x-1]\right|_{x=1}.
\tag{7}
$$

Indeed, differentiation of $\exp(\sum_{k\ge1}(1-t^k)(x^k-1)p_k/k)$ at $x=1$ gives $\sum_{k\ge1}(1-t^k)p_k$.

Use the horizontal-strip split

$$
Q_{\lambda/\mu}[x-1]
=\sum_{\nu}x^{|\lambda|-|\nu|}
\phi_{\lambda/\nu}(t)Q_{\nu/\mu}[-1].
$$

For a horizontal strip of size $r$, its normalized Pieri coefficient obeys

$$
|\phi_{\lambda/\nu}|\sqrt{|b_\nu/b_\lambda|}\le2^r.
$$

To see this, write the column indicators of the strip as $\varepsilon_j\in\{0,1\}$. Each change between $0$ and $1$ gives a factor $\sqrt{|1-t^a|}\le\sqrt2$ after normalization. There are at most $2r$ such endpoints; a strip starting at the boundary has one fewer endpoint.

There are at most $\binom mr$ horizontal splits of size $r$ inside a skew diagram of size $m$. Combining this count with (6) and (7) yields

$$
|J_{\lambda\mu}|\sqrt{|b_\mu/b_\lambda|}
\le\sum_{r=0}^m r\binom mr2^r72^{m-r}
=2m74^{m-1}=:K_m.
\tag{8}
$$

Consequently the polynomial $F$ satisfies $\sup_{|t|=1}|F(t)|\le K_m^2$.

## Connected support

For the fixed skew diagram $\lambda/\mu$, now write $d_j=\lambda'_j-\mu'_j$, $e_j=d_{j+1}$, $b_j=m_j(\mu)$, and $a_j=m_j(\lambda)$. A horizontal split has $\nu'_j=\lambda'_j-r_j$, where $r_j\in\{0,1\}$ and $r_j\le d_j$. The preceding sum becomes the two-state transfer product

$$
Q_{\lambda/\mu}[x-1]
=(1,1)\prod_{j\ge1}\mathsf L_j(x)\binom10,
$$

$$
\mathsf L_j(x)=
\begin{pmatrix}
C(d_j,e_j,b_j)&C(d_j,e_j-1,b_j)\\
x(1-t^{a_j})C(d_j-1,e_j,b_j)&xC(d_j-1,e_j-1,b_j)
\end{pmatrix}.
\tag{9}
$$

The row indexed by $1$ is omitted if $d_j=0$, and the column indexed by $1$ is omitted if $e_j=0$. Impossible partition transitions have zero weight. Thus (9) is simply a compact expression for the finite sum over admissible $r_j$.

Gaussian Pascal gives

$$
C(d,e,b)+(1-t^{b+d-e})C(d-1,e,b)
=C(d,e-1,b)+C(d-1,e-1,b).
\tag{10}
$$

For $d,e>0$, equation (10) says that $\mathsf L_j(1)$ preserves the line spanned by $v=(1,-1)^{\mathsf T}$. At a right endpoint $e=0$,

$$
C(d,0,b)=(-1)^d(t^{b+1};t)_d,
\qquad
\mathsf L_j(1)\binom10=C(d,0,b)v.
$$

At a gap $d=0$, the available row is $(1,1)$, since $C(0,e,b)=1$. It annihilates $v$. Therefore the product factors over the positive blocks of $d_j$, and each nonempty block has a zero at $x=1$. Its first derivative vanishes whenever there are at least two such blocks.

It follows from (7) that a nonzero $J_{\lambda\mu}$ has

$$
\{j:d_j>0\}=[s,r],
\qquad r-s+1\le m.
\tag{11}
$$

For fixed start $s$, the positive integers $d_s,\ldots,d_r$ form a composition of $m$. Hence there are at most $2^{m-1}$ possible flows, and each flow determines the target from the source or the source from the target.

If $s\ge2$, the number of rows is unchanged. The local occupations lie in $[s-1,r]$, and their sum

$$
N_{\mathrm{loc}}=\sum_{j=s-1}^r m_j(\mu)
=\sum_{j=s-1}^r m_j(\lambda)
\tag{12}
$$

is the same at both endpoints. Source feasibility gives $m_{s-1}(\mu)\ge d_s>0$, while target feasibility gives $m_r(\lambda)\ge d_r>0$. In particular $N_{\mathrm{loc}}\ge1$. If $s=1$, the number of rows increases by $d_1$; this is the boundary creation case, with only one possible starting site.

## Local polynomial degree

Equation (1) gives

$$
\deg_t C(d,e,b)\le db+\frac{d(d+1)}2.
$$

For example, the degree of its $k$th summand falls below the right side by $k(k+2e+1)/2$. In a horizontal split, replace $d_j$ by $d_j-r_j$. The lost degree is $r_j(b_j+d_j)$, which covers the degree $b_j+d_j-e_j$ of every additional endpoint factor in (9). Therefore

$$
\deg_t J_{\lambda\mu}
\le\sum_{j\ge1}\left(d_jb_j+\frac{d_j(d_j+1)}2\right).
$$

Since $F=J^2b_\mu/b_\lambda$ is polynomial, subtracting the factorial degrees gives

$$
\begin{aligned}
\deg_t F
&\le\sum_{j\ge1}(d_j+d_{j+1})b_j
+m+\sum_{j\ge1}d_jd_{j+1}+\frac{d_1(d_1-1)}2\\
&\le mN_{\mathrm{loc}}+\frac{m(m+1)}2
\le m(N_{\mathrm{loc}}+m).
\end{aligned}
\tag{13}
$$

For $s=1$ use $N_{\mathrm{loc}}=\sum_{j=1}^r m_j(\mu)$. The first inequality is ordinary degree subtraction for the nonzero rational expression $J^2b_\mu/b_\lambda$; polynomiality was already established from adjunction. Only the occupations in the connected interval enter it.

## Root filtration

The extra bulk cancellation is the following algebraic fact:

$$
\ell(\lambda)=\ell(\mu)
\quad\Longrightarrow\quad
V_{\lambda\mu}(t)
=A_{\lambda\mu}(t)^2b_\mu(t)/b_\lambda(t)
\text{ is polynomial.}
\tag{14}
$$

Fix a primitive $l$th root $\zeta$, including $l=1$, and put

$$
j_\lambda=\sum_{r\ge1}\left\lfloor\frac{m_r(\lambda)}l\right\rfloor.
$$

Give every $p_{lr}$ degree one and every $p_k$ with $l\nmid k$ degree zero. Then $P_\lambda(X;\zeta)$ has filtered degree at most $j_\lambda$, and its top component is a nonzero scalar times

$$
\prod_{r\ge1}p_{lr}^{\lfloor m_r(\lambda)/l\rfloor}
P_{\lambda^{\mathrm{res}}}(X;\zeta),
\tag{15}
$$

where $m_r(\lambda^{\mathrm{res}})$ is the residue of $m_r(\lambda)$ modulo $l$.

Here is a derivation with the normalization issue made explicit. The relation to modified Macdonald polynomials is

$$
\widetilde H_\lambda(X;0,t^{-1})
=t^{-n(\lambda)}b_\lambda(t)
P_\lambda[X/(1-t);t].
\tag{16}
$$

The scalar $b_\lambda$ has a zero of order $j_\lambda$ at $\zeta$. A power monomial with $k$ divisible-power factors acquires a pole of order $k$ under the plethysm in (16). Polynomiality of the modified function therefore forces its $P_\lambda$ coefficient to vanish to order at least $k-j_\lambda$ when $k>j_\lambda$. This proves the filtered-degree assertion.

The root factorization and rectangle specialization of [Descouens and Morita](https://arxiv.org/abs/math/0611522) express the specialization of $\widetilde H_\lambda$ as its residual factor times one rectangle factor for each block of $l$ equal rows. At $q=0$ that rectangle factor is a nonzero scalar multiple of $h_r[p_lX]$. Its lowest divisible-power degree is one, with nonzero term proportional to $p_{lr}$. Comparing the degree-$j_\lambda$ term of (16) gives (15). The case $l=1$ is also immediate from $P_\lambda(X;1)=m_\lambda(X)$.

The residual functions form a basis of the algebra generated by the nondivisible powers. They belong to that algebra by the filtered-degree assertion, and are independent because the full $P$ basis remains unitriangular at $t=\zeta$. Their dimension in each ordinary degree agrees with that algebra, since

$$
\prod_{r\ge1}\frac{1-x^{lr}}{1-x^r}
=\prod_{l\nmid k}(1-x^k)^{-1}.
$$

Thus the top components (15), as $\lambda$ varies, are a basis of the associated graded algebra. If $l\mid m$, multiplication by $p_m$ raises this filtered degree by one. Its coefficient from $P_\mu$ to a $P_\lambda$ with $j_\lambda=j_\mu+1$ can be nonzero at $t=\zeta$ only for

$$
\lambda=\mu\cup((m/l)^l).
\tag{17}
$$

Indeed, in (15) multiplication merely adds one factor $p_m$, leaving the residual basis vector and all other divisible-power exponents unchanged. The transition (17) adds $l$ rows, so it cannot be a bulk transition.

To prove (14), all potential finite poles of $V$ are roots of unity. At a primitive $l$th root write $k=j_\lambda-j_\mu$ and $a=\operatorname{ord}_\zeta A_{\lambda\mu}\ge0$. If $l\nmid m$, polynomiality of $D$ and adjunction give $a\ge k$, so $2a-k\ge0$. If $l\mid m$, they give $a\ge k-1$. For $k\le0$ the valuation $2a-k$ is nonnegative directly. For $k\ge2$ it is at least $k-2\ge0$. The remaining case is $k=1$; for a bulk transition, (17) forces $a\ge1$, again giving a nonnegative valuation. Thus $V$ has no finite pole and is polynomial.

Consequently, for a bulk transition,

$$
F=(1-t^m)^2V
\quad\text{is divisible by }(1-t^m)^2.
\tag{18}
$$

Every boundary creation transition still has the first zero supplied by $F=(1-t^m)W$.

## Division on the circle

Let $F$ be a polynomial of degree $D$, with $\sup_{|t|=1}|F(t)|\le B$. If $F$ is divisible by $1-t^m$, Bernstein's inequality on the unit circle gives

$$
\sup_{|t|=1}\left|\frac{F(t)}{1-t^m}\right|
\le\frac{\pi D}{2m}B.
\tag{19}
$$

If it is divisible by $(1-t^m)^2$, then

$$
\sup_{|t|=1}\left|\frac{F(t)}{(1-t^m)^2}\right|
\le\frac{\pi^2D^2}{8m^2}B.
\tag{20}
$$

For completeness, choose the nearest $m$th root and let $|\theta|\le\pi/m$ be its angular distance from $t$. The denominator obeys $|1-t^m|\ge2m|\theta|/\pi$. The first angular derivative is bounded by $DB$ and the second by $D^2B$. Integrating once from a zero proves (19); integrating twice from a double zero proves (20). These estimates hold by continuity at the roots themselves.

Use (8), (13), and the trivial bound $|F/(1-t^m)|\le B/\delta_m$. Boundary creation entries satisfy

$$
\sqrt{|W|}
\le K_m\sqrt{\min\left(\delta_m^{-1},
\frac\pi2(N_{\mathrm{loc}}+m)\right)}.
\tag{21}
$$

For bulk entries, (18) and (20) give

$$
\sqrt{|W|}
\le\frac\pi{2\sqrt2}K_m\sqrt{\delta_m}\,
\min(N_{\mathrm{loc}}+m,\delta_m^{-1}).
\tag{22}
$$

The constant in (22) is at least one, so it covers both bounds inside the minimum.

## Occupation sum

Let $b_j$ be the source occupations for a column sum, or the target occupations for a row sum, and let their energy be $E=\sum_jjb_j$. For either choice, $E\le n+m$.

For an interval with bulk start $s\ge2$, set $i=s-1$ and

$$
N_i=\sum_{j=i}^{i+m}b_j.
$$

This dominates the actual local occupation, and every valid transition has $N_i\ge1$. Therefore $N_i+m\le(m+1)N_i$. For every cap $L>0$,

$$
\begin{aligned}
\sum_{i:\,N_i\ge1}\min(N_i+m,L)
&\le(m+1)\sum_i\min(N_i,L)\\
&\le(m+1)^2\sum_{j\ge1}\min(b_j,L).
\end{aligned}
$$

The last sum obeys

$$
\sum_{j\ge1}\min(b_j,L)\le\sqrt{2LE}.
\tag{23}
$$

Indeed, among occupations bounded by $L$, filling the lowest sites first minimizes energy and gives $E\ge S^2/(2L)$ for total occupation $S$.

Take $L=\delta_m^{-1}$ in (23) and apply (22). For each anchor there are at most $2^{m-1}$ compositions. Thus the bulk part of either row or column sum is at most

$$
2^{m-1}K_m\frac\pi2(m+1)^2\sqrt{n+m}.
$$

Boundary creation has one possible start and at most $2^{m-1}$ compositions. For a column sum, $N_{\mathrm{loc}}\le n$; for a row sum it is at most the target occupation, hence at most $n+m$. Equation (21) bounds its contribution by

$$
2^{m-1}K_m\sqrt\pi\sqrt{n+m}.
$$

Both row and column sums of the absolute matrix of $\mathcal T_m$ are consequently bounded by

$$
m148^{m-1}\left[\frac\pi2(m+1)^2+\sqrt\pi\right]\sqrt{n+m}
\le2048^m\sqrt{n+m}.
$$

The Schur bound proves the all-mode operator estimate. Degenerate roots are excluded only while defining the positive norm weight $\mathsf B$; the subsequent polynomial diagonal estimate extends to them by continuity.

## Arbitrary cycle

Let $\rho=(m_1,\ldots,m_r)\vdash h$, with the parts in nondecreasing order, and put $s_j=m_1+\cdots+m_j$. Set

$$
A_{\lambda\rho}=[P_\lambda]p_\rho.
$$

Adjunction gives the exact identity

$$
[p_\rho]P_\lambda
=\frac{A_{\lambda\rho}}{z_\rho b_\lambda}
\prod_{j=1}^r(1-t^{m_j}).
$$

Therefore

$$
\sum_{\lambda\vdash h}|A_{\lambda\rho}[p_\rho]P_\lambda|
=\frac1{z_\rho}
\|\mathcal T_{m_r}\cdots\mathcal T_{m_1}e_\varnothing\|_2^2
\le C^{2h}\frac{\prod_js_j}{z_\rho}.
$$

Since $s_j\le jm_j$,

$$
\frac{\prod_js_j}{z_\rho}
\le\frac{r!}{\prod_km_k(\rho)!}
\le\binom{h-1}{r-1}
\le2^h.
$$

The middle expression counts the distinct orderings of the parts of $\rho$, a subset of the compositions of $h$ into $r$ positive parts. Thus the total absolute spectral weight is at most $(2C^2)^h$, uniformly on the unit circle.

At $q=0$ the Ward eigenvalue is $(\xi;u)_{\ell(\lambda)}$. Scalar normalization of the Hall–Littlewood basis and the plethystic change to the modified basis do not change a power-sum diagonal. Consequently

$$
d_\rho(\xi;0,u)
=\sum_{\lambda\vdash h}
A_{\lambda\rho}(u^{-1})[p_\rho]P_\lambda(u^{-1})
(\xi;u)_{\ell(\lambda)}.
$$

On $|u|=1$, the $\xi$-Wiener norm of the last factor is at most $(1+\varrho)^h$. The preceding estimate gives

$$
\sup_{|u|=1}\sum_k|[\xi^k]d_\rho(\xi;0,u)|\varrho^k
\le[2C^2(1+\varrho)]^h.
$$

The regularity theorem in [ward-gaussian.md](ward-gaussian.md) makes $d_\rho$ polynomial at $q=0$. Its Laurent representation above has only nonpositive $u$-powers outside the eigenvalue, so

$$
\deg_u d_\rho\le\binom h2,
\qquad\deg_\xi d_\rho\le h.
$$

Parseval on the two-variable torus, followed by Cauchy–Schwarz over at most $(h+1)(1+\binom h2)$ coefficients, proves the joint coefficient estimate stated at the start.

## Scope

The argument establishes the all-cycle Hall–Littlewood boundary theorem. It retains cancellation within each skew power-sum coefficient, then removes every mode-dependent root singularity before summing over occupation locations. It does not provide an independent complex $(q,u)$ Wiener estimate for the full two-parameter resolvent, nor does this boundary theorem alone complete the original entropy problem.
