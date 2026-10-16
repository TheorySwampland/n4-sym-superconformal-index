# Uniform Hall–Littlewood boundary bound

This note proves joint coefficient bounds for every power partition containing only parts $1$ and $2$, and for every single-cycle diagonal, on the entire Hall–Littlewood boundary $q=0$. Their exponential constants are independent of the order of a root of unity. The first proof replaces spectral-projector denominators by two polynomial Pieri paths and balances their absolute coefficients using a positive occupation weight. Resolving the two-row block separately extends it to mixed $1$- and $2$-cycles. The single-cycle proof uses the exact Green polynomial and a polynomial division estimate. The results do not yet cover every power partition or the independent complex $(q,u)$ norm.

## Statement

Use the convention of [ward-gaussian.md](ward-gaussian.md):

$$
\mathsf R_\xi\widetilde H_\lambda
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}\,
\widetilde H_\lambda,
\qquad
d_h(\xi,u)=[p_1^h]\mathsf R_\xi p_1^h\big|_{q=0}.
$$

For every $h\ge1$ and $\varrho\ge0$,

$$
\boxed{\quad
\sup_{|u|=1}\sum_{k=0}^h
\bigl|[\xi^k]d_h(\xi,u)\bigr|\varrho^k
\le [16(1+\varrho)]^h.
\quad}
$$

Moreover, $d_h$ is a polynomial with $\deg_\xi d_h\le h$ and $\deg_u d_h\le\binom h2$. Consequently its joint Wiener norm satisfies

$$
\boxed{\quad
\sum_{j,k\ge0}|[u^j\xi^k]d_h|\varrho^k
\le
\sqrt{(h+1)\left(1+\binom h2\right)}
[16(1+\varrho)]^h.
\quad}
$$

The polynomial factor can be absorbed into a fixed exponential constant. In particular, roots whose order grows with $h$ cannot produce superexponential repeated-$p_1$ growth on this boundary.

## Polynomial path representation

For generic nonzero $u$, set $t=u^{-1}$ and use the ordinary Hall–Littlewood basis $P_\lambda(X;t)=P_\lambda(X;0,t)$. The change from this basis to the modified Macdonald basis consists of scalar normalization of each basis vector and a plethystic substitution diagonal in the power-sum basis. Neither operation changes a power-sum diagonal. At $q=0$ the eigenvalue becomes

$$
R_\lambda=(\xi;u)_{\ell(\lambda)}.
$$

Let $M$ denote multiplication by $p_1$, let $D=\partial_{p_1}$, and define

$$
A_\lambda(t)=[P_\lambda]M^h1,
\qquad
B_\lambda(t)=D^hP_\lambda=h![p_1^h]P_\lambda,
\qquad |\lambda|=h.
$$

Then the exact diagonal is

$$
d_h(\xi,u)
=\frac1{h!}\sum_{\lambda\vdash h}
A_\lambda(u^{-1})B_\lambda(u^{-1})
(\xi;u)_{\ell(\lambda)}.
$$

Both $A_\lambda$ and $B_\lambda$ are polynomials in $t$. In contrast to the separate star-projector formula, this expression has no denominator at a nonzero root of unity.

Write $m_i=m_i(\lambda)$ for the number of rows of length $i$. Adding a box either creates a row of length $1$, or moves one row from length $i$ to length $i+1$. If the destination multiplicity after the move is $b+1$, the elementary Hall–Littlewood Pieri coefficient is

$$
M_{\lambda\mu}=[b+1]_t,
\qquad [a]_t=1+t+\cdots+t^{a-1}.
$$

The reverse derivative coefficient follows directly from adjunction. The Hall–Littlewood norm is $\langle P_\lambda,P_\lambda\rangle_t=b_\lambda(t)^{-1}$, where $b_\lambda(t)=\prod_i(t;t)_{m_i}$, and $M^*=D/(1-t)$. Therefore, when the forward move removes one row from a positive level with multiplicity $a$, the reverse derivative coefficient is

$$
D_{\mu\lambda}=1-t^a.
$$

If the forward move creates a row of length $1$, the reverse coefficient is $1$. These formulas also prove polynomiality of the two path coefficients directly.

## Positive occupation weight

Assume $|t|=1$ and $t\ne1$. Put

$$
\delta=|1-t|,\qquad
c_a=\min(a,2/\delta)\quad(a\ge1),\qquad c_0=0.
$$

The elementary bounds

$$
|[a]_t|\le c_a,
\qquad |1-t^a|\le\delta c_a
$$

hold simultaneously. Introduce the positive diagonal weight

$$
G_\lambda
=\delta^{\ell(\lambda)}
\prod_{i\ge1}\prod_{a=1}^{m_i(\lambda)}c_a,
\qquad G_\varnothing=1,
$$

and let $\widetilde M=G^{-1/2}MG^{1/2}$ and $\widetilde D=G^{-1/2}DG^{1/2}$. Here $G$ denotes the diagonal matrix with entries $G_\lambda$.

For each transition from degree $n$ to degree $n+1$, define a nonnegative matrix $C_n$ as follows. Creation of a row of length $1$ has coefficient

$$
\sqrt{c_{m_1+1}}.
$$

A move from level $i\ge1$ to level $i+1$ has coefficient

$$
\sqrt\delta\,
\sqrt{c_{m_i}c_{m_{i+1}+1}}.
$$

The Pieri formulas and the ratios of $G$ give the entrywise bounds

$$
\sqrt\delta\,|\widetilde M_n|\le C_n,
\qquad
\delta^{-1/2}|\widetilde D_n|\le C_n^{\mathsf T},
$$

where $\widetilde D_n$ maps degree $n+1$ to degree $n$. The factors of $\delta$ cancel between a forward path and its return path.

## Degree estimate

For a partition of degree $n$, put

$$
S=\sum_{i\ge1}c_{m_i},
\qquad L=\#\{i:m_i>0\},
\qquad M_0=2/\delta.
$$

The occupation energy is $\sum_i i m_i=n$. Since $0\le c_{m_i}\le M_0$, filling the lowest levels first gives

$$
S^2\le2M_0\sum_i i c_{m_i}\le2M_0n.
$$

Also $L(L+1)/2\le n$. Finally $c_{a+1}\le c_a+1$. Applying the arithmetic–geometric mean inequality to the hopping coefficients yields

$$
\begin{aligned}
\sum_{i:m_i>0}\sqrt\delta\sqrt{c_{m_i}c_{m_{i+1}+1}}
&\le\sqrt\delta\,(S+L/2)\\
&\le3\sqrt n,
\end{aligned}
$$

because $\delta\le2$. The creation coefficient is at most $\sqrt{n+1}$. Thus every column sum of $C_n$ is at most $4\sqrt{n+1}$.

For a fixed target partition, the reverse transitions consist of removal of one row of length $1$ and moves from a positive level to its preceding positive level. Applying the same estimate to its occupations, whose degree is $n+1$, bounds every row sum by $4\sqrt{n+1}$. The Schur bound therefore gives

$$
\|C_n\|_{2\to2}\le4\sqrt{n+1}.
$$

Let $v=C_{h-1}\cdots C_0 e_\varnothing$. Entrywise path domination and cancellation of the gauge and $\delta$ factors give

$$
|A_\lambda(t)B_\lambda(t)|\le v_\lambda^2.
$$

Consequently,

$$
\frac1{h!}\sum_{\lambda\vdash h}|A_\lambda B_\lambda|
\le\frac{\|v\|_2^2}{h!}
\le\frac1{h!}\prod_{n=0}^{h-1}16(n+1)
=16^h.
$$

This estimate is uniform as $t\to1$; the endpoint follows by continuity of the polynomial path coefficients. Since $\|(\xi;u)_{\ell(\lambda)}\|_\varrho\le(1+\varrho)^h$ on $|u|=1$, the first boxed assertion follows.

## Joint coefficient estimate

The regularity theorem of [ward-gaussian.md](ward-gaussian.md) implies that $d_h(\xi,u)$ is polynomial at $q=0$, because its common denominator becomes $1$. In the polynomial path representation, $A_\lambda(u^{-1})B_\lambda(u^{-1})$ contains only nonpositive powers of $u$, while $(\xi;u)_{\ell(\lambda)}$ has $u$-degree at most $\binom{\ell(\lambda)}2$. Cancellation of the negative powers therefore leaves

$$
\deg_u d_h\le\binom h2,
\qquad\deg_\xi d_h\le h.
$$

Parseval on $|u|=1$, $|\xi|=\varrho$, followed by Cauchy–Schwarz over the at most $(h+1)(1+\binom h2)$ monomials, converts the uniform torus bound into the second boxed assertion.

## Single cycle

For the power partition $(h)$, a separate argument gives the direct joint coefficient bound

$$
\boxed{\quad
\sum_{j,k\ge0}
|[u^j\xi^k]d_{(h)}(\xi;0,u)|\varrho^k
\le4(1+\varrho)(3+2\varrho)^{h-1}.
\quad}
$$

Let $L=\ell(\lambda)$, $n(\lambda)=\sum_i(i-1)\lambda_i$, and $\phi_a(t)=\prod_{j=1}^a(1-t^j)$. The classical single-cycle Green polynomial gives

$$
p_h=\sum_{\lambda\vdash h}A_\lambda(t)P_\lambda,
\qquad
A_\lambda(t)=t^{n(\lambda)}\phi_{L-1}(t^{-1}).
$$

One primary reference is [Liu and Yang, Proposition 2.4 and equation (23)](https://arxiv.org/abs/2107.10472), where the coefficient is written in the $Q$ basis; multiplying it by $b_\lambda$ gives the displayed $P$ coefficient. Adjunction gives the diagonal weight

$$
W_\lambda(t)
=A_\lambda(t)[p_h]P_\lambda
=\frac{1-t^h}{h\,b_\lambda(t)}A_\lambda(t)^2.
$$

It is a polynomial because both factors in its first expression are polynomials. Define the ordinary Gaussian multinomial polynomial

$$
F_\lambda(t)
=\frac{\phi_L(t)}{\prod_r\phi_{m_r(\lambda)}(t)}.
$$

Its coefficients are nonnegative, and $F_\lambda(1)=L!/\prod_r m_r!$. Since

$$
A_\lambda(t)
=(-1)^{L-1}t^{n(\lambda)-\binom L2}\phi_{L-1}(t),
$$

we obtain

$$
W_\lambda(t)
=\frac{t^{2n(\lambda)-L(L-1)}}h
\frac{f_\lambda(t)}{1-t^L},
\qquad
f_\lambda(t)=(1-t^h)\phi_{L-1}(t)F_\lambda(t).
$$

The exponent of $t$ is nonnegative. Polynomiality of $W_\lambda$ and coprimality of $t$ with $1-t^L$ show that $f_\lambda$ is divisible by $1-t^L$.

For any polynomial $f=(1-t^L)g$, the coefficient sums in each residue class modulo $L$ vanish. Writing each coefficient of $g$ as the negative of the remaining tail gives

$$
\|g\|_1\le\frac1L\|t\partial_t f\|_1
\le\frac{\deg f}{L}\|f\|_1.
$$

Here the norm is the sum of the absolute coefficients at $|t|=1$. We have

$$
\deg f_\lambda\le h+L^2,
\qquad
\|f_\lambda\|_1
\le2^L\frac{L!}{\prod_r m_r!}.
$$

As $1\le L\le h$, the monomial factor does not change the norm and

$$
\|W_\lambda\|_1
\le\frac{h+L^2}{hL}\,2^L\frac{L!}{\prod_r m_r!}
\le2^{L+1}\frac{L!}{\prod_r m_r!}.
$$

The eigenvalue $(\xi;u)_L$ has joint coefficient norm at most $(1+\varrho)^L$. Substituting $t=u^{-1}$ preserves the Laurent coefficient norm of each weight. Finally,

$$
\sum_{\substack{\lambda\vdash h\\\ell(\lambda)=L}}
\frac{L!}{\prod_r m_r(\lambda)!}
=\binom{h-1}{L-1},
$$

because the left side counts compositions of $h$ with $L$ positive parts. Summing the weight bound therefore gives

$$
\begin{aligned}
\|d_{(h)}(\xi;0,u)\|_{1,\varrho}
&\le\sum_{L=1}^h2^{L+1}(1+\varrho)^L
\binom{h-1}{L-1}\\
&=4(1+\varrho)(3+2\varrho)^{h-1}.
\end{aligned}
$$

Cancellation of negative Laurent powers of $u$ can only reduce this absolute coefficient norm.

## Actual norm weight

The occupation argument can also be used with the actual Hall–Littlewood norm, provided that the roots associated with each mode are resolved before estimating coefficients. For generic $t$ on the unit circle define

$$
\mathsf B=\operatorname{diag}(|b_\lambda(t)|),
\qquad \delta_m=|1-t^m|,
\qquad
\mathcal T_m
=\sqrt{\delta_m}\,\mathsf B^{-1/2}M_{p_m}\mathsf B^{1/2}.
$$

For a power partition $\nu=(m_1,\ldots,m_r)$, let $A_{\lambda\nu}=[P_\lambda]p_\nu$. Adjunction gives

$$
[p_\nu]P_\lambda
=\frac{A_{\lambda\nu}}{z_\nu b_\lambda(t)}
\prod_{j=1}^r(1-t^{m_j}).
$$

Consequently the total absolute diagonal weight is exactly

$$
\sum_{\lambda\vdash |\nu|}
\left|A_{\lambda\nu}[p_\nu]P_\lambda\right|
=\frac1{z_\nu}
\left\|\mathcal T_{m_r}\cdots\mathcal T_{m_1}
e_\varnothing\right\|_2^2.
$$

This formula retains cancellation inside each power-sum multiplication operator. With $x_a=|1-t^a|$, the mode-one hopping amplitude is $\sqrt{x_a x_{b+1}/\delta_1}$, and its birth amplitude is $\sqrt{x_{b+1}/\delta_1}$. The bounds $x_a\le\delta_1\min(a,2/\delta_1)$ therefore compare $\mathcal T_1$ to the previously constructed matrix $C_n$:

$$
\|\mathcal T_1:\Lambda_n\to\Lambda_{n+1}\|_2
\le4\sqrt{n+1}.
$$

## Mode two

The identity $p_2=p_1^2-2e_2$ cancels all moves supported on separated bonds of the occupation lattice. The surviving transitions have two forms.

First, one row moves from length $i$ to length $i+2$. Write $b=m_{i+1}$ and $c=m_{i+2}$ before the move. Its coefficient is

$$
t^b[c+1]_t.
$$

For $i\ge1$ the move requires $a=m_i>0$; $i=0$ denotes creation of a row of length $2$. To derive the formula, the two orders of one-box addition contribute $[c+1]_t([b+1]_t+[b]_t)$, with $[0]_t=0$, while the vertical-strip term contributes $2[c+1]_t[b]_t$. Their difference is the displayed coefficient. Thus the corresponding $\mathcal T_2$ amplitude is

$$
\frac{\sqrt{\delta_2}}{\delta_1}\sqrt{x_a x_{c+1}}
$$

for a positive source level, and $\sqrt{\delta_2x_{c+1}}/\delta_1$ for creation. Since $\delta_2=\delta_1|1+t|$, these are bounded by $\sqrt2$ times the mode-one occupation bounds, with hops of length $2$. The row and column sum proof uses the same occupation energy and applies equally to these longer hops. This transition family therefore has row and column sums at most $4\sqrt2\sqrt{n+2}$.

Second, two rows move from length $i$ to length $i+1$. For $i\ge1$ this requires $a=m_i\ge2$, and let $b=m_{i+1}$. The coefficient is

$$
[b+1]_t[b+2]_t
-2\begin{bmatrix}b+2\\2\end{bmatrix}_t
=-\frac{(1-t^{b+1})(1-t^{b+2})}{1-t^2}.
$$

The case $i=0$ creates two rows of length $1$. After applying the actual norm weight, the amplitudes are

$$
\sqrt{\frac{x_a x_{a-1}x_{b+1}x_{b+2}}{\delta_2}}
\quad\text{and}\quad
\sqrt{\frac{x_{b+1}x_{b+2}}{\delta_2}},
$$

respectively. Exactly one exponent in each consecutive pair is even. Hence, with

$$
k_i=\lfloor m_i/2\rfloor,
\qquad c^{(2)}_k=\min(k,2/\delta_2),
$$

we have

$$
x_a x_{a-1}\le2\delta_2 c^{(2)}_{\lfloor a/2\rfloor},
\qquad
x_{b+1}x_{b+2}\le2\delta_2 c^{(2)}_{\lfloor b/2\rfloor+1}.
$$

The first inequality uses $x_{2k}\le k\delta_2$, the bound $x_j\le2$, and the independent product bound $x_ax_{a-1}\le4$; the second is identical. Thus the hopping amplitude is at most

$$
2\sqrt{\delta_2}
\sqrt{c^{(2)}_{k_i}c^{(2)}_{k_{i+1}+1}},
$$

and the creation amplitude is at most $\sqrt{2c^{(2)}_{k_1+1}}$. The pair occupations have energy $\sum_i i k_i\le n/2$. Applying the same positive occupation estimate to them bounds this second family by $8\sqrt{n+2}$ in both row and column sum. Combining the families gives the convenient conservative bound

$$
\boxed{\quad
\|\mathcal T_2:\Lambda_n\to\Lambda_{n+2}\|_2
\le14\sqrt{n+2}
\le4^2\sqrt{n+2}.
\quad}
$$

The argument is made at generic $t$, where the norm weight is invertible. The resulting diagonal bounds extend to every root by polynomial continuity.

## Mixed cycle of length one and two

Let $\nu=(1^a2^b)$ and $h=a+2b$. Order its $r=a+b$ parts increasingly and put $s_j=m_1+\cdots+m_j$. The mode bounds imply

$$
\left\|\mathcal T_{m_r}\cdots\mathcal T_{m_1}e_\varnothing\right\|_2^2
\le16^h\prod_{j=1}^r s_j.
$$

Since $s_j\le j m_j$ and $z_\nu=(\prod_jm_j)a!b!$,

$$
\frac{\prod_j s_j}{z_\nu}
\le\frac{r!}{a!b!}
\le2^h.
$$

The total absolute projector weight is therefore at most $32^h$. Multiplying by the eigenvalue norm gives

$$
\sup_{|u|=1}\|d_\nu(\xi;0,u)\|_\varrho
\le[32(1+\varrho)]^h.
$$

For every $\nu\vdash h$, both $A_{\lambda\nu}(t)$ and $[p_\nu]P_\lambda(t)$ are polynomials: the Hall–Littlewood transition to the monomial basis is unitriangular over $\mathbb Q[t]$. Thus the earlier Laurent-degree argument gives $\deg_u d_\nu\le\binom h2$ and $\deg_\xi d_\nu\le h$ on the $q=0$ boundary. Parseval now proves the joint estimate

$$
\boxed{\quad
\|d_{(1^a2^b)}(\xi;0,u)\|_{1,\varrho}
\le\sqrt{(h+1)\left(1+\binom h2\right)}
[32(1+\varrho)]^h,
\qquad h=a+2b.
\quad}
$$

## Scope

These proofs establish genuine joint $(\xi,u)$ Wiener bounds at $q=0$ for every cycle type $(1^a2^b)$ and for a single cycle of arbitrary length, with uniform exponential constants. They also bound the respective total absolute spectral weights after polynomial cancellation. For higher modes, the fixed mode-one occupation weight is insufficient: additional roots require their own block occupation estimate. Extending the connected calculation to all modes, or extending the single-cycle argument to skew Green coefficients, would give an all-cycle boundary theorem. Independent complex $q,u$ control remains a separate step.
