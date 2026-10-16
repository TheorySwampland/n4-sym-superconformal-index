# Ward partial trace

This note gives an exact operator underlying the normalized grand-rank Ward trace in [ward-transfer.md](ward-transfer.md), an all-degree calculation of its first grand-rank coefficient, and several coefficient-norm bounds. Identification of the complete operator with a ratio of modified Macdonald Delta operators belongs to the separate shuffle argument; the partial-trace construction alone does not establish it. The eigenvalue bound at the end does not give a uniform bound for the complete Ward trace.

## Exact operator

Write $T_\xi P_\lambda(X;q,0)=\xi^{\lambda_1}P_\lambda(X;q,0)$ and let $\Psi_{\mathbf c}p_m=c_mp_m$, extended multiplicatively. The exact grand-rank and Ward resummations give

$$
\overline{\mathcal C}(\xi;\mathbf b;q,u)
=(\xi u;u)_\infty\prod_{m\ge1}(1+b_m)^{-1}
\operatorname{Tr}\left(\Psi_{\mathbf w}T_\xi\right),
\qquad w_m=\frac{u^m+b_m}{1+b_m}.
$$

Define the algebra homomorphism $\Gamma_*$ on two symmetric-function copies by

$$
\begin{aligned}
p_m(X)&\longmapsto u^mp_m(X)+p_m(Y),\\
p_m(Y)&\longmapsto p_m(Y)-(1-u^m)p_m(X).
\end{aligned}
$$

Then the degree-preserving operator

$$
\widehat R_\xi
=(\xi u;u)_\infty
\operatorname{Tr}_X\left[\Gamma_*(T_\xi\otimes1)\right]
$$

satisfies the exact identity

$$
\boxed{\quad
\overline{\mathcal C}(\xi;\mathbf b;q,u)
=\operatorname{Tr}_Y\left(\Psi_{-\mathbf b}\widehat R_\xi\right).
\quad}
$$

To prove it, use the single-mode partial-trace identity from [ward-kernel.md](ward-kernel.md). For a substitution matrix $A$ and a second-mode weight $z$, tracing the second mode gives scalar $(1-zA_{22})^{-1}$ and first-mode multiplier $A_{11}+zA_{12}A_{21}/(1-zA_{22})$. Here

$$
A_m=\begin{pmatrix}u^m&1\\-(1-u^m)&1\end{pmatrix},
\qquad z=-b_m,
$$

so those two quantities are $(1+b_m)^{-1}$ and $(u^m+b_m)/(1+b_m)$, respectively. Apply this modewise and interchange the two traces coefficientwise.

Equivalently, using the $q$-Whittaker scalar product,

$$
\widehat R_\xi f[Y]
=(\xi u;u)_\infty\sum_\lambda\xi^{\lambda_1}
\left\langle Q_\lambda[X],
P_\lambda[uX+Y]f[Y-(1-u)X]\right\rangle_{q,0;X}.
$$

These expressions are formal in $\xi,u$ and the graded external variables. At fixed external degree $d$, a contributing term from $P_\lambda[uX+Y]$ carries at least $u^{|\lambda|-d}$. Thus fixed $u$-degree leaves finitely many partitions. No positivity or analytic trace-class assertion is used. In particular, $\widehat R_0=1$ and $\widehat R_\xi1=1$.

The alternative substitution $X\mapsto uX+(1-u)Y$, $Y\mapsto Y-X$ gives an operator conjugate by $S_uf[Y]=f[(1-u)Y]$. Its trace against $\Psi_{-\mathbf b}$ is identical, but its eigenvectors would be $S_u\widetilde H_\lambda$, not $\widetilde H_\lambda$. The displayed $\Gamma_*$ avoids this normalization issue and contains no division by $1-u^m$.

## First grand-rank coefficient

Put $M=(1-q)(1-u)$ as a plethystic alphabet, so $p_m[M]=(1-q^m)(1-u^m)$, and write $M_1=(1-q)(1-u)$ for its first power sum. Define

$$
D_0f[Y]=\operatorname{CT}_z\Omega[-zY]f[Y+M/z],
\qquad
\Omega[A]=\exp\left(\sum_{m\ge1}\frac{p_m[A]}m\right).
$$

The exact operator calculation is

$$
\boxed{\quad
\widehat R_\xi
=1+\xi\frac{1-qu}{M_1}(D_0-1)+O(\xi^2).
\quad}
$$

Indeed, $[\xi]T_\xi$ projects onto the nonempty column partitions. For $k\ge1$, $P_{(1^k)}=e_k$ and $\langle e_k,e_k\rangle_{q,0}=1-q$. Let

$$
Cf[Y]=\sum_{k\ge0}
\left\langle e_k[X],e_k[uX+Y]f[Y-(1-u)X]\right\rangle_{q,0;X}.
$$

Pairing against $e_k$ evaluates the degree-$k$ part at the alphabet with power sums $(-1)^{m-1}(1-q^m)$. The generating function for the $e_k$, followed by changing the constant-term variable $z$ to $-z$, therefore gives

$$
C=\Omega[u(1-q)]D_0=\frac{1-qu}{1-u}D_0.
$$

The nonempty-column projection contributes $(C-1)/(1-q)$, while $(\xi u;u)_\infty=1-\xi u/(1-u)+O(\xi^2)$. Combining these terms proves the boxed formula.

For $B_\lambda=\sum_{(i,j)\in\lambda}q^{j-1}u^{i-1}$, the conventional modified Macdonald operator has eigenvalue $D_0\widetilde H_\lambda=(1-M_1B_\lambda)\widetilde H_\lambda$. Thus this coefficient agrees in every degree with the candidate spectral operator

$$
R_\xi\widetilde H_\lambda
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}\,
\widetilde H_\lambda.
$$

This is a full operator calculation at order $\xi$, not a check restricted to low symmetric-function degree.

## Uniform bound at first order

Let $Z_{\mathbf b}=\prod_m(1+b_m)^{-1}$. The oscillator trace of the displayed vertex operator is

$$
\operatorname{Tr}(\Psi_{-\mathbf b}D_0)
=Z_{\mathbf b}\exp\left(
\sum_{m\ge1}\frac{(1-q^m)(1-u^m)b_m}{m(1+b_m)}
\right).
$$

Consequently

$$
[\xi]\overline{\mathcal C}
=\frac{1-qu}{M_1}Z_{\mathbf b}
\left[
\exp\left(\sum_{m\ge1}\frac{(1-q^m)(1-u^m)b_m}{m(1+b_m)}\right)-1
\right].
$$

This has a joint absolute coefficient bound uniform on $|q|,|u|\le1$. For activity radii $0\le\beta_m<1$, put

$$
S_1=\sum_m\frac{m\beta_m}{1-\beta_m},
\qquad
S_{-1}=\sum_m\frac{\beta_m}{m(1-\beta_m)}.
$$

Then

$$
\boxed{\quad
\bigl\|[\xi]\overline{\mathcal C}\bigr\|
\le 2\prod_m(1-\beta_m)^{-1}\,S_1e^{4S_{-1}}.
\quad}
$$

The cancellation of $M_1$ occurs before taking the norm: $(1-q^m)(1-u^m)/M_1=[m]_q[m]_u$ has coefficient norm $m^2$. Writing $(e^A-1)/M_1=(A/M_1)\int_0^1e^{tA}\,dt$ gives the bound. In particular, $\beta_m\le R^m$ with any $R<1$ is admissible. This controls the first grand-rank coefficient only.

## Single cycle at the Hall–Littlewood boundary

At $u=0$, the partial-trace formula becomes a finite operation on each input polynomial:

$$
\widehat R_\xi f[Y]
=\sum_\lambda\xi^{\lambda_1}P_\lambda[Y;q,0]
\langle Q_\lambda[X;q,0],f[Y-X]\rangle_{q,0;X}.
$$

In particular, $\widehat R_\xi p_m=(1-T_\xi)p_m$. Its power-sum diagonal has the closed formula

$$
\boxed{\quad
[p_m]\widehat R_\xi p_m
=1-\frac1m\sum_{k=1}^{m}
\xi^k(q;q)_{k-1}\begin{bmatrix}m\\k\end{bmatrix}_q,
\qquad u=0.
\quad}
$$

Here is a derivation for arbitrary $m$. If $|\lambda|=m$ and $\lambda_1=k$, the $q$-Whittaker evaluation product gives

$$
P_\lambda[1-a;q,0]
=(a;q)_k(-a)^{m-k}
q^{n(\lambda')-\binom{k}{2}}.
$$

Only the $p_m$ term contributes to the coefficient linear in $1-a$, so

$$
[p_m]P_\lambda
=\frac{(-1)^{m-k}}m(q;q)_{k-1}
q^{n(\lambda')-\binom{k}{2}}.
$$

The squared $q$-Whittaker norm is $b_{\lambda'}(q)=\prod_i(q;q)_{m_i(\lambda')}$. Orthogonality then expresses $[p_m]T_\xi p_m$ as a sum of $m(1-q^m)([p_m]P_\lambda)^2/b_{\lambda'}(q)$, weighted by $\xi^k$.

The remaining length-$k$ Hall–Littlewood sum is

$$
\sum_{\substack{\mu\vdash m\\\ell(\mu)=k}}
\frac{q^{2n(\mu)}}{b_\mu(q)}
=\frac{q^{k(k-1)}}{(q;q)_k}
\begin{bmatrix}m-1\\k-1\end{bmatrix}_q.
$$

For completeness, principal specialization of the Hall–Littlewood Cauchy identity gives, for every $N$,

$$
\sum_{k=0}^{N}\frac{(q;q)_N}{(q;q)_{N-k}}
\sum_{\ell(\mu)=k}\frac{z^{|\mu|}q^{2n(\mu)}}{b_\mu(q)}
=\frac1{(z;q)_N}.
$$

The finite $q$-binomial identity

$$
\sum_{k=0}^{N}\begin{bmatrix}N\\k\end{bmatrix}_q
\frac{q^{k(k-1)}z^k}{(z;q)_k}
=\frac1{(z;q)_N}
$$

solves this triangular system, and extraction of $z^m$ gives the displayed length-$k$ sum. Substitution into the diagonal coefficient and the identity $(1-q^m)\left[\begin{smallmatrix}m-1\\k-1\end{smallmatrix}\right]_q=(1-q^k)\left[\begin{smallmatrix}m\\k\end{smallmatrix}\right]_q$ prove the boxed formula.

Since Gaussian binomial coefficients have nonnegative coefficients with value $\binom{m}{k}$ at $q=1$, the joint $q,\xi$ coefficient norm satisfies

$$
\boxed{\quad
\bigl\|[p_m]\widehat R_\xi p_m\bigr\|_{|q|\le1,\,|\xi|=\rho}
\le1+\frac{(1+2\rho)^m-1}{2m}.
\quad}
$$

Thus this single-cycle sector has an explicit exponential bound, uniformly at the Hall–Littlewood boundary. It cannot furnish a superexponential obstruction. Parameter exchange gives the corresponding statement at $q=0$.

For a general occupation vector $\mathbf k$, the same partial trace gives an exact finite reduction:

$$
[p^{\mathbf k}]\widehat R_\xi p^{\mathbf k}
=\sum_{0\le\mathbf r\le\mathbf k}
(-1)^{|\mathbf r|}\prod_m\binom{k_m}{r_m}
[p^{\mathbf r}]T_\xi p^{\mathbf r},
\qquad u=0.
$$

Write $D_\rho=[p_\rho]T_\xi p_\rho$, $d=|\rho|$, and $K=\ell(\rho)$. Its two extremal widths are explicit:

$$
[\xi]D_\rho
=\frac{\prod_{m\in\rho}(1-q^m)}{z_\rho(1-q)},
\qquad
[\xi^d]D_\rho
=\frac{(q;q)_d}{z_\rho\prod_{m\in\rho}(1-q^m)}.
$$

The first formula uses the column $e_d$. The second uses $P_{(d)}=(q;q)_dh_d[X/(1-q)]$. Both have exponential coefficient-norm bounds for arbitrary cycle type. For the second, order the $K$ parts $m_i$ decreasingly and match each denominator $1-q^{m_i}$ to a distinct numerator $1-q^{j_i}$ with $m_i\mid j_i$ and $j_i\le d$. Such a match exists greedily: at the $i$th step there are at least $i$ multiples of $m_i$ up to $d$. Each quotient has nonnegative coefficient sum $j_i/m_i$, and the remaining numerator factors have norm at most $2$. If $k_m$ is the multiplicity of $m$ in $\rho$, this gives

$$
\bigl\|[\xi^d]D_\rho\bigr\|
\le\frac{2^{d-K}d^K}{\prod_m k_m!}
\le(4e)^d.
$$

For the last inequality, use $K!/\prod_mk_m!\le\binom{d-1}{K-1}\le2^d$ and $d^K/K!\le e^d$. The first extremal coefficient has norm at most $2^{K-1}$ by canceling one factor against $1-q$.

Neither endpoint width therefore supplies a superexponential obstruction. The single-cycle calculation does not bound the intermediate-width mixed entries. Its evaluation at $1-a$ works because only length-one power sums survive linearly in $1-a$; extracting a specified mixed cycle type requires several virtual alphabets, whose coproduct introduces skew Hall–Littlewood functions. Controlling that mixed Green-polynomial sum is the remaining boundary problem.

## Schur baseline

At $q=u=0$, write $a_m=b_m/(1+b_m)$. The exact trace becomes

$$
\overline{\mathcal C}=Z_{\mathbf b}\sum_\rho a_\rho D_\rho(\xi),
\qquad
D_\rho(\xi)=\sum_{\lambda\vdash|\rho|}
\xi^{\lambda_1}\frac{\chi^\lambda(\rho)^2}{z_\rho}.
$$

Character orthogonality gives $D_\rho(1)=1$, and all its $\xi$ coefficients are nonnegative. Since

$$
[b^k]\frac{b^n}{(1+b)^{n+1}}
=(-1)^{k-n}\binom{k}{n},
$$

the coefficient norm in $\xi$ at radius at most one obeys

$$
\bigl\|[\mathbf b^{\mathbf k}]\overline{\mathcal C}\bigr\|_\xi
\le2^{\sum_mk_m},
\qquad
\|\overline{\mathcal C}\|\le\prod_m(1-2\beta_m)^{-1}.
$$

The last bound requires $\beta_m<1/2$ and a summable activity sequence. It is an exact baseline at $q=u=0$, not a uniform continuation to the tangential boundary.

## Repeated-mode majorant obstruction

There is a sharp obstruction to separately estimating the Pieri expansion and terminal power-sum coefficient, already for $p_1^d$ at $u=0$. Write

$$
p_1^d=\sum_{\lambda\vdash d}a_\lambda(q)P_\lambda(X;q,0),
\qquad
c_\lambda(q)=[p_1^d]P_\lambda(X;q,0).
$$

Macdonald duality gives $P_\lambda(X;q,0)=\omega Q'_{\lambda'}(X;q)$, where $Q'$ is the transformed Hall–Littlewood polynomial. Its Schur coefficients are the nonnegative Kostka–Foulkes polynomials. Hence $c_\lambda(q)$ has nonnegative coefficients, and the specialization $P_\lambda(X;1,0)=e_{\lambda'}(X)$ gives

$$
\|c_\lambda\|_{|q|=1}=c_\lambda(1)
=\frac1{\prod_j\lambda'_j!}
=\prod_i i^{-\lambda_i}.
$$

At $q=0$, $a_\lambda(0)=f^\lambda$, the number of standard tableaux of shape $\lambda$. Therefore even the optimal separated-factor majorant obeys

$$
\sum_{\lambda\vdash d}\|a_\lambda\|\,\|c_\lambda\|
\ge S_d:=\sum_{\lambda\vdash d}
\frac{f^\lambda}{\prod_j\lambda'_j!}.
$$

In fact,

$$
\boxed{\qquad \liminf_{d\to\infty}S_d^{1/d}=+\infty.\qquad}
$$

To prove this, fix $L$ and put $H_L=\sum_{i=1}^L1/i$ and $p_i=1/(iH_L)$. Choose partitions with $L$ rows and $\lambda_i=dp_i+O_L(1)$. The fixed-row hook formula gives

$$
\log f^\lambda=dH(\mathbf p)+O_L(\log d),
\qquad H(\mathbf p)=-\sum_i p_i\log p_i.
$$

For example, this follows directly from

$$
f^\lambda=d!\,
\frac{\prod_{i<j}(\lambda_i-\lambda_j+j-i)}
{\prod_{i=1}^L(\lambda_i+L-i)!}.
$$

Thus a single term of $S_d$ has logarithm

$$
d\left(H(\mathbf p)-\sum_i p_i\log i\right)+O_L(\log d)
=d\log H_L+O_L(\log d).
$$

It follows that $\liminf S_d^{1/d}\ge H_L$ for every fixed $L$, proving the claim.

The elementary $p_1$ Pieri coefficients are $1$ or $1-q^{\mathrm{gap}}$, so the valid bound $\|a_\lambda\|\le2^df^\lambda$ leads to the superexponential majorant $2^dS_d$. The obstruction persists even if that Pieri bound is sharpened: the preceding lower bound uses the actual separate norms. This does not prove superexponential growth of $D_{1^d}$ or of the Ward trace. Cancellation between $a_\lambda(q)$ and $c_\lambda(q)$, or between shapes, must remain before taking the joint coefficient norm.

## Spectral limitation

At $|\xi|=\rho<1$, the proposed eigenvalue satisfies the uniform joint coefficient bound

$$
\|r_\lambda\|\le
\left(\frac{1+\rho}{1-\rho}\right)^{|\lambda|},
\qquad |q|,|u|\le1.
$$

This does not bound $\operatorname{Tr}(\Psi_{-\mathbf b}R_\xi)$: $\Psi_{-\mathbf b}$ is diagonal in power sums, while $R_\xi$ is diagonal in modified Macdonald polynomials. Their transition matrix degenerates as $q,u\to1$, and the modified Macdonald scalar product is not a positive Hilbert norm on the independent complex disks. Bounding eigenvalues and then treating the basis change as uniformly bounded is therefore unjustified. A uniform estimate still needs control of the full operator or trace, preserving the cancellations already visible in the first-order formula.
