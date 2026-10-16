# Finite-time contracted marked trace

The regular marked operator of [ward-baxter-finite.md](ward-baxter-finite.md) has explicit power-sum diagonal traces at its first two powers. Summing over every auxiliary occupation leaves a single Laguerre product at the first time and a two-variable diagonal of a Laguerre product at the second. Both have joint Wiener bounds that are stretched exponential in the external degree, uniformly on the independent closed $q,u$ bidisc. At $q=u=-1$, the external vacuum also has an exact all-time formula with only linear time growth. These statements preserve the external contraction before taking absolute values. They do not yet bound the repeated contracted resolvent products that produce the full Ward ratio. The derivations below await independent review.

## Convention

Put

$$
s=qu,\qquad M_m=(1-q^m)(1-u^m),
$$

$$
A(v)=\frac{1-v}{(1-qv)(1-uv)},\qquad
\omega(v)=\frac{(1-v)(1-sv)}{(1-qv)(1-uv)}=(1-sv)A(v).
$$

The creation and translation series are

$$
Q(v;p)=\exp\left(\sum_{m\ge1}\frac{1-u^m}{m}p_mv^m\right)
=\sum_{n\ge0}Q_nv^n,
$$

$$
T(v)=\exp\left(\sum_{m\ge1}(q^m-1)v^m\partial_{p_m}\right)
=\sum_{n\ge0}T_nv^n.
$$

Here $Q_n$ acts by multiplication. On

$$
V_d=\bigoplus_{i=0}^d y^i\Lambda_{d-i},
$$

the regular marked operator is

$$
(K_d)_{ij}=\sum_{k=0}^{\min(i,j)}s^kT_{i-k}Q_{j-k}.
$$

For a cycle partition $\nu=(1^{k_1}2^{k_2}\cdots)$ of degree $h=\sum_mmk_m$, define the auxiliary trace at time $n$ by

$$
\mathcal T_{\nu}^{(n)}(a;q,u)
=\sum_{i\ge0}a^i[p_\nu](K_{h+i}^{\,n})_{ii}p_\nu.
$$

The block index $i$ fixes the auxiliary occupation, so the external degree in every term is exactly $h$. In particular, this is not a sum of diagonals in a single fixed $V_d$.

Write

$$
L_k(x)=\sum_{j=0}^k\binom kj\frac{(-x)^j}{j!},
\qquad
\operatorname{Li}_2(\alpha)=\sum_{m\ge1}\frac{\alpha^m}{m^2}.
$$

All Wiener norms below are absolute Taylor coefficient norms in the independent variables $a,q,u$, with radii $\alpha,1,1$ respectively.

## First marked time

The exact formula is

$$
\boxed{\quad
\mathcal T_\nu^{(1)}(a;q,u)
=A(a)\prod_{m\ge1}L_{k_m}\left(\frac{M_ma^m}{m}\right).
\quad}
\tag{1}
$$

For every $0\le\alpha<1$,

$$
\boxed{\quad
\|\mathcal T_\nu^{(1)}\|_{\alpha,1,1}
\le\frac{1+\alpha}{(1-\alpha)^2}
\exp\left(4\sqrt{h\operatorname{Li}_2(\alpha)}\right)
\le\frac{1+\alpha}{(1-\alpha)^2}
\exp\left(\frac{4\pi}{\sqrt6}\sqrt h\right).
\quad}
\tag{2}
$$

There is also a coefficientwise auxiliary bound:

$$
\boxed{\quad
\bigl\|[p_\nu](K_{h+i})_{ii}p_\nu\bigr\|_{1,1}
\le(2i+1)\exp\left(\frac{4\pi}{\sqrt6}\sqrt h\right).
\quad}
\tag{3}
$$

For the external vacuum $h=0$, the factor $2i+1$ is exact: the coefficient of $a^i$ in $A(a)$ is the sum of $i+1$ monomials of total parameter degree $i$ minus $i$ monomials of degree $i-1$.

### Kernel derivation

Translation acts on the creation series by

$$
Q(v;p_m+(q^m-1)y^m)
=Q(v;p)\exp\left(-\sum_{m\ge1}\frac{M_m(yv)^m}{m}\right)
=Q(v;p)\omega(yv).
$$

Summing the block definition on the auxiliary monomials gives

$$
\sum_{j\ge0}K(y^j)v^j
=\frac{Q(v;p)\omega(yv)}{1-syv}
=Q(v;p)A(yv).
$$

The same calculation with an external factor $g(p)$ shows that $K(g(p)f(p,y))=g(p_m+(q^m-1)y^m)Kf(p,y)$. Consequently the full operator has the regular kernel

$$
\boxed{\quad
Kf(p,y)
=\operatorname{CT}_w Q(w^{-1};p)A(y/w)
f\bigl(p_m+(q^m-1)y^m;w\bigr).
\quad}
\tag{4}
$$

Every denominator in $A(y/w)$ is expanded in nonnegative powers of $y/w$.

For one polynomial variable,

$$
[p^k]e^{Ap}e^{B\partial_p}p^k=L_k(-AB).
\tag{5}
$$

Applying (5) modewise to (4) gives $-AB=M_m(y/w)^m/m$. Taking the diagonal auxiliary coefficient and summing it with weight $a^i$ proves (1).

### Norm derivation

If $\|W\|\le x$, the Laguerre polynomial satisfies

$$
\|L_k(W)\|
\le\sum_{j=0}^k\binom kj\frac{x^j}{j!}
\le\sum_{j\ge0}\frac{(kx)^j}{(j!)^2}
\le e^{2\sqrt{kx}}.
\tag{6}
$$

For the last inequality, each coefficient $1/(j!)^2$ is at most $4^j/(2j)!$, and the even exponential series is bounded by the full exponential series.

Since $\|M_m\|_{1,1}=4$,

$$
\left\|\prod_mL_{k_m}\left(\frac{M_ma^m}{m}\right)\right\|_{\alpha,1,1}
\le\exp\left(4\sum_m\sqrt{\frac{k_m\alpha^m}{m}}\right)
\le\exp\left(4\sqrt{h\operatorname{Li}_2(\alpha)}\right).
$$

The second step is Cauchy–Schwarz, using $\sqrt{k_m\alpha^m/m}=\sqrt{mk_m}\,\alpha^{m/2}/m$. The estimate $\|A(a)\|\le(1+\alpha)/(1-\alpha)^2$ proves (2). The Laguerre product is a polynomial of $a$ degree at most $h$; its norm at $\alpha=1$ is at most $\exp(4\pi\sqrt{h/6})$. Convolution with the exact coefficient norm $\|[a^i]A(a)\|=2i+1$ proves (3).

## Second marked time

For a series $H(x,y)=\sum_{r,s\ge0}c_{rs}x^ry^s$, write

$$
\operatorname{Diag}_{x,y\to a}H
=\sum_{i\ge0}c_{ii}a^i.
$$

The second-time identity is

$$
\boxed{\quad
\mathcal T_\nu^{(2)}(a;q,u)
=\operatorname{Diag}_{x,y\to a}\left[
A(x)A(y)\omega(xy)
\prod_{m\ge1}L_{k_m}\left(
\frac{M_m(1+x^m)(1+y^m)}m\right)
\right].
\quad}
\tag{7}
$$

In particular, let

$$
S_2(\alpha)=\frac{\pi^2}{6}
+2\operatorname{Li}_2(\sqrt\alpha)+\operatorname{Li}_2(\alpha),
$$

$$
C_2(\alpha)
=\frac{(1+\sqrt\alpha)^2}{(1-\sqrt\alpha)^4}
\frac{(1+\alpha)^2}{(1-\alpha)^2}.
$$

Then

$$
\boxed{\quad
\|\mathcal T_\nu^{(2)}\|_{\alpha,1,1}
\le C_2(\alpha)\exp\left(4\sqrt{hS_2(\alpha)}\right)
\le C_2(\alpha)\exp\left(\frac{8\pi}{\sqrt6}\sqrt h\right).
\quad}
\tag{8}
$$

### Two-step contraction

Applying (4) twice yields

$$
\begin{aligned}
K^2f(p,y_0)
=\operatorname{CT}_{y_1,y_2}\;&
Q(y_1^{-1};p)Q(y_2^{-1};p)
A(y_0/y_1)A(y_1/y_2)\omega(y_0/y_2)\\
&\times f\left(p_m+(q^m-1)(y_0^m+y_1^m);y_2\right).
\end{aligned}
\tag{9}
$$

The extra factor $\omega(y_0/y_2)$ is the normal-ordering contraction of the first translation with the second creation series. In the external diagonal, (5) therefore has argument

$$
\frac{M_m}{m}(y_1^{-m}+y_2^{-m})(y_0^m+y_1^m).
$$

Set $x=y_0/y_1$ and $y=y_1/y_2$. This argument becomes $M_m(1+x^m)(1+y^m)/m$, and the scalar factor becomes $A(x)A(y)\omega(xy)$. On an input $p_\nu y_2^i$, the constant terms in $y_1,y_2$ and the output coefficient of $p_\nu y_0^i$ select exactly the coefficient $x^iy^i$. This proves (7).

Equivalently, setting $x=z^{-1}$ and $y=az$ gives a one-variable constant term:

$$
\begin{aligned}
\mathcal T_\nu^{(2)}(a;q,u)
=\omega(a)\operatorname{CT}_z\;&
\frac{(1-z^{-1})(1-az)}
{(1-q/z)(1-u/z)(1-aqz)(1-auz)}\\
&\times\prod_mL_{k_m}\left(
\frac{M_m(1+z^m)(z^{-m}+a^m)}m\right).
\end{aligned}
\tag{10}
$$

The negative-power factors are expanded in $z^{-1}$ and the positive-power factors in $az$. The two-variable diagonal formulation fixes this chamber without analytic continuation.

### Norm derivation

Diagonal extraction is a contraction from the $(x,y)$ coefficient norm at radii $(\sqrt\alpha,\sqrt\alpha)$ to the $a$ coefficient norm at radius $\alpha$. At these radii,

$$
\left\|\frac{M_m(1+x^m)(1+y^m)}m\right\|
\le\frac4m(1+\alpha^{m/2})^2.
$$

Applying (6) and Cauchy–Schwarz gives

$$
\left\|\prod_mL_{k_m}\left(
\frac{M_m(1+x^m)(1+y^m)}m\right)\right\|
\le\exp\left(4\sum_m\sqrt{\frac{k_m}{m}}(1+\alpha^{m/2})\right)
\le\exp\left(4\sqrt{hS_2(\alpha)}\right).
$$

The norms of $A(x)A(y)$ and $\omega(xy)$ are bounded by the two respective factors in $C_2(\alpha)$. This proves (8), including $\alpha=0$ by direct coefficient extraction or continuity.

### Vacuum diagnostic

For the external vacuum, write $A(v)=\sum_{n\ge0}g_nv^n$. Equation (7) reduces to $\omega(a)\sum_{n\ge0}a^ng_n^2$. At generic $q\ne u$,

$$
g_n=\frac{(q-1)q^n-(u-1)u^n}{q-u},
$$

so three geometric sums and cancellation give

$$
\boxed{\quad
\mathcal T_\varnothing^{(2)}(a;q,u)
=\frac{(1-a)\left[1+a(qu-2q-2u+1)+a^2qu\right]}
{(1-aq)(1-aq^2)(1-au)(1-au^2)}.
\quad}
\tag{11}
$$

Rational regularity extends this identity to $q=u$. The possible mixed factor $1-aqu$ cancels completely. At $q=u=0$ the result is $1-a^2$, and at $q=u=1$ it is $(1-a)^{-1}$. This is an exact second-time cancellation; no analogous denominator theorem for arbitrary time is asserted.

## Relation to the Ward ratio

Let $J:\Lambda_h\to V_h$ be inclusion at auxiliary index zero, and let $P:V_h\to\Lambda_h$ be projection. The row-boundary operator $E_z$ from [ward-baxter-finite.md](ward-baxter-finite.md) obeys

$$
\boxed{\quad
E_{uz}E_z^{-1}
=(1-z)P(1-zK_h)^{-1}K_hJ
=\frac{1-z}{z}\left(P(1-zK_h)^{-1}J-I\right).
\quad}
\tag{12}
$$

The $K_h$ insertion is essential. To verify (12) directly, write the marked block form as

$$
K_h=\begin{pmatrix}I&C\\B&sK_{h-1}+BC\end{pmatrix},
\qquad
X=C(1-zsK_{h-1})^{-1}B.
$$

The Nazarov–Sklyanin Schur complement is

$$
L=(1-z)I-zX=(1-z)E_zE_{uz}^{-1}.
$$

Solving $(1-zK_h)v=K_hJf$ gives $Pv=L^{-1}f$, which proves the first equality. The second is the elementary resolvent identity.

Writing $F_h(z)=E_{uz}E_z^{-1}$, the full Ward operator is the commuting product

$$
\widehat{\mathsf R}_\xi
=\prod_{k\ge0}F_h(\xi u^k)
\prod_{j\ge1}F_h(\xi q^j).
\tag{13}
$$

Indeed, the first product telescopes to $E_\xi^{-1}$; combining this with the second product gives the Baxter product already established in [ward-baxter-finite.md](ward-baxter-finite.md). The products converge on each degree at strict parameter radii. Power-sum diagonals agree with the modified-Macdonald realization.

Equations (1) and (7) control the diagonal after summing auxiliary occupations at two fixed times. The resolvent in (12) needs every power $PK_h^{n+1}J$, and (13) needs products of these contracted operators. Neither multiplying scalar diagonal bounds nor bounding two fixed powers supplies that estimate. The remaining question is whether the finite-time contraction and its scalar cancellations can be retained with constants summable in the resolvent time and in the complete paired Baxter product.

## Vacuum at the simultaneous sign resonance

At $q=u=-1$, the complete vacuum trace is explicit at every time. Define

$$
c_n=2(-1)^n\left\lceil\frac n2\right\rceil
\qquad(n\ge0).
$$

Then

$$
\boxed{\quad
[y^d]K_d^{\,n}y^d=1-c_dc_n,
\qquad q=u=-1.
\quad}
\tag{14}
$$

Equivalently,

$$
\boxed{\quad
\mathcal T_\varnothing^{(n)}(a;-1,-1)
=\frac{1+(1+(-1)^n(2n+1))a+a^2}
{(1-a)(1+a)^2}
=\frac1{1-a}+\frac{2c_na}{(1-a)(1+a)^2}.
\quad}
\tag{15}
$$

In particular, this source has only linear time growth. Its joint generating function in auxiliary occupation and time has the symmetric form

$$
\boxed{\quad
\sum_{d,n\ge0}a^dz^n[y^d]K_d^{\,n}y^d
=\frac1{(1-a)(1-z)}
-\frac{4az}{(1-a)(1+a)^2(1-z)(1+z)^2}.
\quad}
\tag{16}
$$

For $0\le\alpha<1$, the absolute $a$ coefficient norm after this parameter specialization satisfies

$$
\|\mathcal T_\varnothing^{(n)}(a;-1,-1)\|_\alpha
\le(n+1)\frac{1+\alpha}{(1-\alpha)^2}.
\tag{17}
$$

Thus summing this specialized vacuum norm against any time radius below one is harmless. This does not estimate the independent $q,u$ Wiener norm before specialization, and it does not cover a nonempty external cycle type.

### Cyclic calculation

At this resonance, put

$$
v=ay,\qquad
G=\frac1{1-v},\qquad H=\frac1{1+v},\qquad
A(v)=\frac{1-v}{(1+v)^2},\qquad
\omega(v)=\frac{(1-v)^2}{(1+v)^2},
$$

$$
\mathcal Q=Q(a;p)
=\exp\left(2\sum_{\substack{m\ge1\\m\text{ odd}}}\frac{p_ma^m}{m}\right),
\qquad
\mathcal L=a\partial_a\log\mathcal Q
=2\sum_{\substack{m\ge1\\m\text{ odd}}}p_ma^m.
$$

The kernel (4) gives $KG=\mathcal QA(v)$. Its semilinearity sends

$$
\mathcal Q\longmapsto\mathcal Q\omega(v),\qquad
\mathcal Q^{-1}\longmapsto\mathcal Q^{-1}\omega(v)^{-1},\qquad
\mathcal L\longmapsto\mathcal L-\frac{4v}{1-v^2}.
$$

Since $A(v)=(1+2a\partial_a)H$ and $KH=\mathcal Q^{-1}A(-v)$, differentiation gives

$$
K^2G=2G-A(v)-2\mathcal LH.
$$

For clarity, before simplifying this expression it is

$$
\omega(v)\left[(1-2\mathcal L)A(-v)
+2v\frac{d}{dv}A(-v)\right],
$$

which reduces to the preceding formula by elementary rational algebra. Applying $K$ once more and using the displayed substitutions yields

$$
K^3G=2KG-\mathcal Q^{-1}G,
\qquad
K(\mathcal Q^{-1}G)=G.
$$

Consequently

$$
(K^2-I)^2G=0.
\tag{18}
$$

This is an identity on the cyclic subspace generated by the vacuum series $G$; no global polynomial identity for $K$ is asserted. It gives, for $r\ge0$,

$$
K^{2r+1}G=(r+1)KG-r\mathcal Q^{-1}G,
$$

and, for $r\ge1$,

$$
K^{2r}G=rK^2G-(r-1)G.
$$

Setting every external $p_m$ to zero sends $KG$ to $A(v)$, $\mathcal Q^{-1}G$ to $G$, and $K^2G$ to $2G-A(v)$. Hence

$$
\mathcal T_\varnothing^{(2r)}=(r+1)\frac1{1-a}-rA(a),
\qquad
\mathcal T_\varnothing^{(2r+1)}=(r+1)A(a)-r\frac1{1-a}.
$$

These formulas prove (15) and the norm estimate (17). Finally,

$$
\sum_{d\ge0}c_da^d=-\frac{2a}{(1-a)(1+a)^2},
$$

so coefficient extraction gives (14), and summing once more gives (16). The identities were also checked by exact rational iteration through degree $12$ and time $28$; the cyclic calculation is the proof.
