# Hook spectral projector and finite-difference contraction

A spectral hook $\lambda=(r,1^s)$ has an exact finite row–elementary expansion. After the row normalization is absorbed, its coefficients telescope to one elementary factor. The complete character contraction is therefore a two-variable finite-difference coefficient of a single Schur specialization. Its underlying Gram matrix has bandwidth controlled by the character tail. An additional supersymmetric specialization reduces the hook polynomial to two monomials. These identities retain the cancellation needed for a hook projector estimate.

The absolute coefficient mass of the normalized row–elementary expansion is exponentially large on an explicit fixed parameter torus, even with all its mixed denominators separated. Thus that coefficient mass does not extend the row/column estimate in [ward-boundary-projector.md](ward-boundary-projector.md). No uniform all-character bound for the hook projector is proved here. The identities and obstruction are new derivations awaiting independent review.

## Convention

Use ordinary Macdonald parameters $(q,t)$ with $t=u^{-1}$, and set

$$
a=qu=q/t,\qquad
A=\frac{1-t}{1-q},\qquad
B=A^{-1}=\frac{1-q}{1-t}.
$$

An inverse here means reciprocal power sums: $p_m[B]=p_m[A]^{-1}$. Put

$$
c_n=\frac{(q;q)_n}{(t;q)_n},\qquad
g_n=Q_{(n)}=c_n^{-1}P_{(n)},\qquad
v_n=\frac{(q;t)_n}{(t;t)_n}=h_n[B].
$$

Thus $h_n[A]=c_n^{-1}$, $\langle P_{(n)},P_{(n)}\rangle_{q,t}=c_n$, and $\langle e_n,e_n\rangle_{q,t}=v_n$. Let

$$
d=r+s,\qquad
j_k=q^{d-k}t^k=q^d a^{-k},\qquad
C_{r,s}=\frac{c_{r-1}}{1-j_{s+1}},
\qquad r\geq1,\ s\geq0.
$$

Write $n_{r,s}=\langle P_{(r,1^s)},P_{(r,1^s)}\rangle_{q,t}$. The inner product is bilinear. All algebraic formulas are initially at generic parameters and then are rational identities.

For $\mu\vdash d$, the contracted projector is

$$
Y_{\mu,(r,1^s)}
=\frac{\langle P_{(r,1^s)},\mathsf K_\mu P_{(r,1^s)}\rangle_{q,t}}{n_{r,s}}.
$$

The power-sum diagonal change between the ordinary and modified Macdonald realizations preserves this quantity.

## Pieri telescope

The elementary Pieri rule has only two endpoints:

$$
e_sP_{(r)}
=P_{(r+1,1^{s-1})}+\alpha_{r,s}P_{(r,1^s)},
$$

$$
\alpha_{r,s}
=\frac{(1-q^r)(1-q^{r-1}t^{s+1})}
{(1-q^rt^s)(1-q^{r-1}t)}.
\tag{1}
$$

For $s=0$, interpret $\alpha_{r,0}=1$ and omit the first endpoint. One direct derivation uses the vertical-strip pair factor in [ward-macdonald-skew.md](ward-macdonald-skew.md). When row one is inactive, the factors at distances $1,\ldots,s$ telescope to (1). When row one is active, the coefficient of the other endpoint is one.

Iterating gives

$$
P_{(r,1^s)}
=\sum_{\ell=0}^s(-1)^\ell
\frac{1-q^{r+\ell}t^{s-\ell}}{1-q^{r-1}t^{s+1}}
\frac{(q^{r-1}t;q)_{\ell+1}}{(q^r;q)_{\ell+1}}
P_{(r+\ell)}e_{s-\ell}.
\tag{2}
$$

Multiplication by $c_{r+\ell}$ cancels the Pochhammer quotient in (2). In terms of $g_n$, the result is

$$
\boxed{
P_{(r,1^s)}
=C_{r,s}\sum_{k=0}^s
(-1)^{s-k}(1-j_k)\,g_{d-k}e_k.
}
\tag{3}
$$

The hook-product norm is equally explicit:

$$
\boxed{
n_{r,s}
=c_{r-1}v_s\,\frac{1-j_s}{1-j_{s+1}}.
}
\tag{4}
$$

Indeed, the corner cell gives the displayed ratio, the remaining first-row cells give $c_{r-1}$, and the remaining first-column cells give $v_s$.

Define the exchanged row norm

$$
\widetilde c_s=\frac{(u;u)_s}{(q^{-1};u)_s}.
$$

Reversing each factor in the column norm gives

$$
v_s=a^s\widetilde c_s^{-1}.
\tag{5}
$$

## Exact character coefficient

Let $\mathsf T_vF(v,w)=F(v/a,w)$ and $\mathsf T_wF(v,w)=F(v,w/a)$. Define

$$
\mathcal H_\mu(v,w)
=s_\mu[A-v-w+Bvw].
$$

The two-variable Schur alphabet has power sums

$$
p_m[A-v-w+Bvw]
=p_m[A]-v^m-w^m+p_m[B](vw)^m.
$$

Then the complete contracted hook projector is

$$
\boxed{
Y_{\mu,(r,1^s)}
=\frac{C_{r,s}^2}{n_{r,s}}
[v^s w^s]\,
\frac{(1-q^d\mathsf T_v)(1-q^d\mathsf T_w)
\mathcal H_\mu(v,w)}
{(1-v)(1-w)}.
}
\tag{6}
$$

The shift operators in (6) act on $\mathcal H_\mu$ before multiplication by the two geometric series. Thus a coefficient $[v^kw^\ell]\mathcal H_\mu$ receives exactly the factors $(1-j_k)(1-j_\ell)$.

For the proof, the power-sum expansion of $g_{d-k}e_k$ gives the Gram generating identity

$$
\sum_{k,\ell=0}^d
(-v)^k(-w)^\ell
\langle g_{d-k}e_k,\mathsf K_\mu g_{d-\ell}e_\ell\rangle_{q,t}
=s_\mu[A-v-w+Bvw].
\tag{7}
$$

For each power-sum mode, the two coefficient factors multiply to
$(p_m[A]-v^m)(p_m[A]-w^m)/p_m[A]$. Frobenius's character formula proves (7). Substituting (3) into the bilinear contraction proves (6).

The prefactor can also be written

$$
\frac{C_{r,s}^2}{n_{r,s}}
=\frac{c_{r-1}}
{v_s(1-j_s)(1-j_{s+1})}
=\frac{c_{r-1}\widetilde c_s\,a^{-s}}
{(1-j_s)(1-j_{s+1})}.
\tag{8}
$$

For $\mu=(d)$, the projector trace is one. Consequently (6) gives the exact scalar cancellation identity

$$
[v^sw^s]\,
\frac{(1-q^d\mathsf T_v)(1-q^d\mathsf T_w)
h_d[A-v-w+Bvw]}
{(1-v)(1-w)}
=\frac{v_s(1-j_s)(1-j_{s+1})}{c_{r-1}}.
\tag{9}
$$

The factor $v_s$, which has modulus comparable to $(QU)^s$ on a fixed admissible torus, is retained by the complete coefficient operation.

## Banded character Gram matrix

The scalar complete-function kernel satisfies

$$
\sum_{n\geq0}h_n[A-v-w+Bvw]z^n
=(1-vz)(1-wz)H_A(z)H_B(vwz).
\tag{10}
$$

Every coefficient of $h_n[A-v-w+Bvw]$ therefore has $v$-degree and $w$-degree differing by at most one.

Now let $\mu=(d-b,\tau)$, with $|\tau|=b$. The Bernstein identity gives

$$
s_\mu=\sum_{j\geq0}(-1)^j
h_{d-b+j}s_{\tau/(1^j)}.
$$

The specialization of $s_{\tau/(1^j)}$ at $A-v-w+Bvw$ has degree at most $b-j$ in each of $v,w$. Together with (10), this proves

$$
\boxed{
\langle g_{d-k}e_k,\mathsf K_\mu g_{d-\ell}e_\ell\rangle_{q,t}=0
\qquad\text{if }|k-\ell|>b+1.
}
\tag{11}
$$

Thus the character tail controls the bandwidth before the inverse Pieri transformation.

At $b=0$ there is an explicit tridiagonal factorization. Put
$H_\ell=P_{(r+\ell,1^{s-\ell})}$ and $V_\ell=e_{s-\ell}P_{(r+\ell)}$, with $H_{s+1}=0$. Equation (1) says

$$
V_\ell=\alpha_{r+\ell,s-\ell}H_\ell+H_{\ell+1}.
$$

Orthogonality of the $H_\ell$ gives a tridiagonal Gram matrix for the $V_\ell$. Its diagonal entries are
$\alpha_{r+\ell,s-\ell}^2n_{r+\ell,s-\ell}+n_{r+\ell+1,s-\ell-1}$ and its adjacent entries are
$\alpha_{r+\ell+1,s-\ell-1}n_{r+\ell+1,s-\ell-1}$, with the last nonexistent norm omitted. This retains the cancellation underlying (9).

## Two-monomial super specialization

Define a homomorphism by

$$
\phi(p_m)=x^m-p_m[B]y^m.
$$

Then the complete hook image is

$$
\boxed{
\phi P_{(r,1^s)}
=(-1)^s v_s\,x^{r-1}y^s
\left(x-\frac{1-j_s}{1-j_{s+1}}y\right).
}
\tag{12}
$$

To prove it directly from (3), use

$$
\phi g_n=h_n[A]x^n-h_{n-1}[A]x^{n-1}y,
$$

$$
\phi e_k=(-y)^k h_k[B]+x(-y)^{k-1}h_{k-1}[B],
$$

where negative indices are zero. The ratios

$$
\frac{h_n[A]}{h_{n-1}[A]}
=\frac{1-tq^{n-1}}{1-q^n},
\qquad
\frac{h_k[B]}{h_{k-1}[B]}
=\frac{1-qt^{k-1}}{1-t^k}
$$

cancel every interior monomial in the sum. At $y$-degree $s$, the surviving coefficient is $(-1)^sv_s$; at degree $s+1$ it is
$(-1)^{s+1}v_s(1-j_s)/(1-j_{s+1})$. This proves (12), including $r=1$ and $s=0$.

For fixed $d$, set $a_s=(-1)^sv_s$. If
$F=\sum_{s=0}^{d-1}\beta_s\,\phi P_{(d-s,1^s)}$, then the triangular inverse also telescopes:

$$
\boxed{
\beta_s=\mathcal L_s(F)
=\frac1{a_s(1-j_s)}
\sum_{k=0}^s(1-j_k)[x^{d-k}y^k]F.
}
\tag{13}
$$

Multiplication of the coefficient equation by $1-j_k$ makes adjacent terms cancel. Applied in both alphabets to the super Cauchy kernel, this yields the equivalent projector formula

$$
Y_{\mu,(d-s,1^s)}
=n_{d-s,s}\,(\mathcal L_s\otimes\mathcal L_s)
s_\mu[Axx'-xy'-yx'+Byy'].
\tag{14}
$$

Equations (12)–(14) are an explicit $1|1$ interface. The Schur bounds of [ward-superalphabet-character.md](ward-superalphabet-character.md) apply to the corresponding centered alphabets. They do not alone bound the inverse functional (13).

## Absolute normalization obstruction

Fix positive $q=Q,u=U$ satisfying the row and column nonresonance conditions in [ward-boundary-projector.md](ward-boundary-projector.md). In particular, $c_n$ and $\widetilde c_n$ stay bounded above and away from zero as $n$ varies.

Let $s\to\infty$ and choose

$$
r=\left\lfloor s\frac{\log U}{\log Q}\right\rfloor+K
$$

with a sufficiently large fixed integer $K$. Then

$$
j_{s+1}=Q^{r-1}U^{-s-1}
$$

stays in a fixed compact subinterval of $(0,1/2)$. Both $1-j_{s+1}$ and $1-j_s$ are uniformly separated from zero. Equations (4)–(5) give

$$
|n_{r,s}|\asymp(QU)^s.
$$

The coefficient of $g_d$ in (3) is
$(-1)^sC_{r,s}(1-q^d)$, whose modulus stays bounded above and away from zero. Since $g_d=P_{(d)}/c_d$ with $|c_d|\asymp1$, the terminal row coefficient in $P_{(r,1^s)}/\sqrt{n_{r,s}}$ has size

$$
\boxed{\asymp(QU)^{-s/2}.}
\tag{15}
$$

This is exponential in the spectral degree $d$. It is not caused by an approaching mixed resonance.

Replacing $e_k$ by the centered elementary vector $a^{-k/2}e_k$ does not alter the terminal $k=0$ term. The same issue is visible in (13). Under $y=a^{-1/2}Y$, factoring $a^{s/2}$ out of the inverse functional leaves weights

$$
(1-j_k)a^{(k-s)/2},
$$

which grow when $k$ is much smaller than $s$. The centered prefactor may become bounded while these weights remain. A polynomial coefficient bound for the centered Schur kernel is therefore insufficient by itself.

This obstruction concerns the absolute inverse-Pieri coefficient estimate. The actual trivial-character contraction is exactly one by (9), demonstrating the cancellation it loses. A general hook-projector bound still needs control of the grouped finite difference (6), the inverse functional on the relevant super kernel, or an equivalent cancellation-preserving inner product.
