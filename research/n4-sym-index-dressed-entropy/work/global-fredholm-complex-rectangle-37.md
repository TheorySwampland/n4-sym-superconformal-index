# Complex-nome bound for the rectangular Fredholm jet

Date: 2026-10-25. Batch 37. The exploration entry and input were read in full. This note bounds the exact first nonzero physical coefficient of every Fredholm sector at the actual complex nome. It removes the real-nome restriction of the leading-coefficient estimate in [batch 36](global-fredholm-hl-trace-36.md), while retaining the distinction between the leading monomial and the complete sector. The complete shifted trace and the universal entropy proposition remain unresolved.

The main auxiliary result is an exponentially small sum of the minimal monomials for all sectors with $m\ge32N$, together with an exponentially small sum for $m\le N/2$. Thus a failure of suppression among these particular monomials can only come from a bounded macroscopic aspect interval. No absolute envelope of the full double-unitary integrand is introduced.

## Exact rectangular coefficient

Put $R=(N^m)$, $d=mN$, $\phi_m(p)=(p;p)_m$, and

$$
C_{m,N}(p)=[x^{mN}]G_N^{(m)}(x).
$$

The exact formula established in batch 36 is

$$
C_{m,N}(p)=p^{m^2}\langle P_R[3X;p],P_R[X;p]\rangle_p,
\qquad
\langle p_\nu,p_\nu\rangle_p
=z_\nu\prod_j(1-p^{\nu_j})^{-1}.
\tag{1}
$$

At complex $p$ this is a bilinear form. Define the transformed polynomial

$$
Q'_R[X;p]=Q_R[X/(1-p);p],
\qquad Q_R=\phi_m(p)P_R.
\tag{2}
$$

The plethystic quotient in (2) multiplies $p_k$ by $(1-p^k)^{-1}$. Write

$$
Q'_R[X;p]=\sum_{\nu\vdash d}q_\nu(p)p_\nu(X)
=\sum_{\mu\vdash d}K_{\mu R}(p)s_\mu(X).
\tag{3}
$$

Here $K_{\mu R}$ are Kostka–Foulkes polynomials. Their nonnegative coefficients follow from the charge formula, for which [Nelsen–Ram, §4](https://arxiv.org/pdf/math/0401298) gives a proof. The transformed normalization and its Schur expansion are also recorded in [Désarménien–Leclerc–Thibon, §3](https://www.mat.univie.ac.at/~slc/s/s32leclerc.pdf). In particular, for $s=|p|<1$,

$$
|K_{\mu R}(p)|\le K_{\mu R}(s)\le K_{\mu R}(1).
\tag{4}
$$

The inequalities below use (4) only after the rectangular polynomial has been formed. They do not impose positivity on the physical Fredholm sector.

## Hermitian comparison after the signed projection

Let $\|\cdot\|_0$ be the usual Hermitian Hall norm, with the Schur basis orthonormal. Define the finite scalar

$$
L(p)=\sup_{k\ge1}\bigl(3|1-p^k|\bigr)^{1/k}.
\tag{5}
$$

Substituting (2)–(3) into the bilinear identity (1) gives the exact finite sum

$$
C_{m,N}(p)=\frac{p^{m^2}}{\phi_m(p)^2}
\sum_{\nu\vdash d}3^{\ell(\nu)}q_\nu(p)^2z_\nu
\prod_j(1-p^{\nu_j}).
\tag{6}
$$

Consequently

$$
|C_{m,N}(p)|
\le\frac{s^{m^2}L(p)^d}{|\phi_m(p)|^2}\,
\|Q'_R[p]\|_0^2
\le\frac{s^{m^2}L(p)^d}{|\phi_m(p)|^2}\,
\|Q'_R[s]\|_0^2.
\tag{7}
$$

The first inequality follows because $\prod_j3|1-p^{\nu_j}|\le L(p)^d$ and $\sum_\nu|q_\nu|^2z_\nu=\|Q'_R\|_0^2$. The second uses Schur orthonormality and (4), rather than a false positivity claim for the complex bilinear form.

There are two convenient bounds for the remaining real-nome norm. First, the real Hall–Littlewood norm of $Q_R$ gives

$$
\phi_m(s)
=\langle Q_R,Q_R\rangle_s
=\sum_{\nu\vdash d}q_\nu(s)^2z_\nu
\prod_j(1-s^{\nu_j}).
$$

Since $1-s^k\ge(1-s)^k$, every product in the last line is at least $(1-s)^d$, so

$$
\|Q'_R[s]\|_0^2\le\frac{\phi_m(s)}{(1-s)^d}.
\tag{8}
$$

Second, $Q'_R[X;1]=h_N(X)^m$. Equation (4) therefore gives

$$
\|Q'_R[s]\|_0^2\le\|h_N^m\|_0^2
=\#\{A\in\mathbb Z_{\ge0}^{m\times m}:A\mathbf1=A^{\mathsf T}\mathbf1=N\mathbf1\}
\le {N+m-1\choose N}^{m}.
\tag{9}
$$

The counting identity follows directly from the Cauchy product $\prod_{i,j}(1-u_iv_j)^{-1}$ by extracting all row and column degrees equal to $N$. The last bound counts every permitted row independently and drops the column constraint.

Combining (7)–(9) proves the uniform complex-nome estimate

$$
\boxed{
|C_{m,N}(p)|
\le\frac{s^{m^2}L(p)^{mN}}{|\phi_m(p)|^2}
\min\left\{
\frac{\phi_m(s)}{(1-s)^{mN}},
{N+m-1\choose N}^{m}
\right\}.
}
\tag{10}
$$

This holds for every $m,N\ge1$ and every complex $0<|p|<1$. For each fixed strict nome, $\inf_m|\phi_m(p)|>0$, since the nonzero infinite product converges. Thus no hidden dependence on the ranks occurs in the denominator.

## Physical rational nome

Take

$$
p=\frac9{10}-\frac i4,
\qquad r=\frac27,
\qquad |x|\le r.
\tag{11}
$$

The exact scalar certificate below establishes

$$
s^2=\frac{349}{400},\quad
s<\frac{187}{200},\quad
L(p)<\frac43,\quad
|\phi_m(p)|>\frac9{100}\quad(m\ge1).
\tag{12}
$$

The actual numerical value is $L(p)=1.3029661\ldots$, but no numerical maximization is used in the proof. Modes $1$ through $6$ are checked in exact rational arithmetic after squaring. For $k\ge7$, the bound follows from $3|1-p^k|<6<(4/3)^7\le(4/3)^k$.

The product bound is likewise finite plus geometric: the first 64 squared absolute products are rational and exceed $(9/100)^2$. For the remaining factors, use

$$
\prod_{j>64}(1-s^j)
\ge1-\frac{(187/200)^{65}}{1-187/200}>0
$$

and multiply this lower bound by $|\phi_{64}(p)|$. The result again exceeds $9/100$. In particular $|\phi_m(p)|^{-2}<128$ uniformly in $m$.

## Gaussian far-sector tail of the minimal monomial

From the first bound in (10), $\phi_m(s)\le1$, and (12),

$$
|x|^{mN}|C_{m,N}(p)|
\le128\exp\left[m^2\log s
+mN\log\frac{rL(p)}{1-s}\right].
\tag{13}
$$

The scalar inequalities

$$
\log s=\frac12\log\left(1-\frac{51}{400}\right)
\le-\frac{51}{800},
\qquad
\frac{rL(p)}{1-s}<\frac{1600}{273}<e^{9/5}
\tag{14}
$$

give, whenever $m\ge32N$,

$$
\boxed{
\sup_{|x|\le2/7}|x^{mN}C_{m,N}(p)|
\le128e^{-3m^2/400}.
}
\tag{15}
$$

Indeed, $-51/800+(9/5)/32=-3/400$. Consecutive Gaussian terms beyond $32N$ have ratio at most $e^{-3(64N+1)/400}<2/3$. The elementary estimate $\log(3/2)<5/12<195/400$ proves the last strict inequality already for $N=1$. Hence

$$
\boxed{
\sup_{|x|\le2/7}
\sum_{m\ge32N}|x^{mN}C_{m,N}(p)|
\le384\exp\left(-\frac{192}{25}N^2\right).
}
\tag{16}
$$

The sum over all minimal monomials converges absolutely at every fixed $N$ and every finite $x$, since (13) has a negative quadratic coefficient in $m$. This entire function of $x$ is only the sum of the leading monomials, not the full normalized index.

## Low-aspect suppression of the minimal monomial

Use the second bound in (10). For $\kappa=m/N$, the binomial theorem gives

$$
{N+m-1\choose N}
\le {N+m\choose N}
\le\exp\{N H(\kappa)\},
\quad
H(\kappa)=(1+\kappa)\log(1+\kappa)-\kappa\log\kappa.
\tag{17}
$$

Since $H$ increases on $(0,\infty)$, when $m\le N/2$ one obtains

$$
|x|^{mN}|C_{m,N}(p)|
\le128\left[\frac8{21}e^{H(1/2)}\right]^{mN}
=128\left(\frac{4\sqrt3}{7}\right)^{mN}.
\tag{18}
$$

The helpful factor $s^{m^2}$ was dropped. Because $(4\sqrt3/7)^2=48/49<1$, writing $a=4\sqrt3/7$ gives

$$
\boxed{
\sup_{|x|\le2/7}
\sum_{m=1}^{\lfloor N/2\rfloor}|x^{mN}C_{m,N}(p)|
\le128\frac{a^N}{1-a^N}\longrightarrow0.
}
\tag{19}
$$

The complete sectors were already controlled through $m\le N/10$ in batch 35. Equation (19) extends the controlled aspect range for their leading monomials only.

## Relation to the full signed assembly

The positivity used here belongs to a transformed Hall–Littlewood polynomial after exact unitary projection. It therefore avoids the contour-modulus obstruction proved in [batch 36](global-dual-modulus-obstruction-36.md). It also explains why analytically continuing the earlier real-nome inequality was unnecessary: the valid Hermitian comparison is made in the Schur basis after transforming $Q_R$, while the original complex scalar factors remain explicit.

Neither (16) nor (19) bounds the higher physical coefficients inside $G_N^{(m)}$. In particular, they do not make the complete Fredholm sum absolutely convergent. The complementary [finite resummation](global-fredholm-resummation-37.md) concerns every coefficient through a rank-dependent cutoff and approximates the full normalized index; the present result independently controls the far leading-jet tail at the actual complex nome. A complete macroscopic trace estimate still has to use the self-multiplier and reverse-kernel cancellation beyond the first physical degree.

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/global_fredholm_complex_rectangle_37.py
```

The [script](global_fredholm_complex_rectangle_37.py) verifies (12), the finite-product and geometric-tail margin, and the constants in (14)–(19) with exact rational arithmetic. Its [output](global-fredholm-complex-rectangle-37.json) records the margins. The Hall–Littlewood and norm argument above supplies the all-rank proof; no gauge-rank numerical experiment is used.
