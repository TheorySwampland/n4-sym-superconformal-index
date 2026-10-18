# Second grand coefficient of the Ward diagonal

The first two grand-fugacity coefficients of every matching power-sum diagonal have stretched-exponential coefficient bounds, uniformly on the independent closed parameter bidisc. The second coefficient has an exact two-particle formula whose only apparent denominator is $(1-q^2)(1-u^2)$. Its cancellation follows directly from the parity of the Laguerre insertion at $q=-1$ and $u=-1$, together with its first-order limit at $q=1$ and $u=1$. Thus this calculation does not estimate singular Macdonald projectors or use a bound on complete matrix columns. The result concerns two fixed fugacity coefficients and does not establish a bound for the complete Ward ratio. It awaits independent review.

## Statement

Use the modified-Macdonald Ward operator of [ward-gaussian.md](ward-gaussian.md),

$$
\mathsf R_\xi\widetilde H_\lambda
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}
\widetilde H_\lambda.
$$

For $\nu=(1^{c_1}2^{c_2}\cdots)\vdash h$, let

$$
d_\nu(\xi;q,u)=[p_\nu]\mathsf R_\xi p_\nu,
\qquad
r_{j,\nu}(q,u)=[\xi^j]d_\nu(\xi;q,u),
\qquad
\|f\|_{1,1}=\sum_{a,b\ge0}|[q^au^b]f|.
$$

For every $h\ge1$ and every $\nu\vdash h$,

$$
\boxed{\qquad
\|r_{1,\nu}\|_{1,1}
\le2h\exp\left(\frac{4\pi}{\sqrt6}\sqrt h\right),
\qquad
\|r_{2,\nu}\|_{1,1}
\le96h^4\exp\left(\frac{8\pi}{\sqrt6}\sqrt h\right).
\qquad}
\tag{1}
$$

Both coefficients are polynomials. These are joint coefficient estimates before any specialization of $q,u$, so they are uniform over all parameter phases and root orders. At grand-fugacity radius $\rho$, their contributions to the full joint norm are bounded by $\rho$ and $\rho^2$ times the respective right sides. For the empty partition, both coefficients vanish.

## Laguerre insertion

Put

$$
a=qu,
\qquad M=(1-q)(1-u),
\qquad M_m=(1-q^m)(1-u^m),
\qquad S=(1+q)(1+u),
$$

and write

$$
L_c(v)=\sum_{j=0}^c\binom cj\frac{(-v)^j}{j!}.
$$

Define the two finite products

$$
\mathcal D_\nu
=\prod_{m\ge1}L_{c_m}\left(\frac{M_m}{m}\right),
\qquad
\mathcal L_\nu(x)
=\prod_{m\ge1}L_{c_m}\left(
\frac{M_m}{m}(2+x^m+x^{-m})\right).
\tag{2}
$$

Every nonconstant term contains $M$, because $M_m=M[m]_q[m]_u$. Consequently the expressions

$$
\widehat{\mathcal D}_\nu=\frac{\mathcal D_\nu-1}{M},
\qquad
\widehat{\mathcal L}_\nu(x)=\frac{\mathcal L_\nu(x)-1}{M}
=\sum_{k=-h}^h\ell_k(q,u)x^k
\tag{3}
$$

are polynomials in $q,u$, with a Laurent polynomial in $x$ in the second case. They satisfy $\ell_{-k}=\ell_k$. Each has separate $q$ and $u$ degree at most $h-1$.

For $k\ge0$, set

$$
H_k(q,u)=\sum_{j=0}^kq^ju^{k-j},
\qquad H_{-1}=0,
\qquad B=1+a-a(q+u).
$$

For $k\ge1$, define

$$
\begin{aligned}
\beta_k
&=H_k-a^2H_{k-2}-S(1-a)H_{k-1}\\
&=\bigl(a^2+a(q+u)-1\bigr)H_{k-1}
-a(1+a)H_{k-2}.
\end{aligned}
\tag{4}
$$

Only $H_{-1}$ is needed when $k=1$. The exact formula is

$$
\boxed{\qquad
r_{2,\nu}
=\frac{1-a}{(1-q^2)(1-u^2)}\,\mathcal P_\nu,
\qquad
\mathcal P_\nu
=B\ell_0+M\sum_{k=1}^h\beta_k\ell_k
-S(1-a)\widehat{\mathcal D}_\nu.
\qquad}
\tag{5}
$$

The apparent quotient in (5) is polynomial. A direct proof of its divisibility is given below.

## Two-particle kernel calculation

Write the exact shuffle identity of [ward-gaussian.md](ward-gaussian.md) as

$$
\sum_{N\ge0}\xi^N\mathsf A_N
=G(\xi;q,u)\mathsf R_\xi,
\qquad
G(\xi;q,u)=\sum_{N\ge0}g_N\xi^N,
\qquad
g_1=\frac{1-a}{M}.
$$

The one-particle normal vertex has diagonal $\mathcal D_\nu$. For two particles, put $x=z_2/z_1$. Its diagonal is $\mathcal L_\nu(x)$, because

$$
p_m(z_1,z_2)p_m(z_1^{-1},z_2^{-1})
=2+x^m+x^{-m}.
$$

The paired kernel is $W(x)=F(x)F(x^{-1})$, where

$$
F(x)=\frac{(1-x)(1-ax)}{(1-qx)(1-ux)}
=1-M\sum_{n\ge1}H_{n-1}(q,u)x^n.
\tag{6}
$$

All denominator factors are expanded in $q,u$ with $|q|,|u|<1$ and $|x|=1$. The normal-order identity $[p^c]e^{Ap}e^{B\partial_p}p^c=L_c(-AB)$ gives

$$
[p_\nu]\mathsf A_1p_\nu=g_1\mathcal D_\nu,
\qquad
[p_\nu]\mathsf A_2p_\nu
=\frac{g_1^2}{2}\operatorname{CT}_xW(x)\mathcal L_\nu(x).
$$

The vacuum gives $g_2=(g_1^2/2)\operatorname{CT}_xW(x)$. Comparing the first two coefficients of $G\mathsf R_\xi$ therefore yields

$$
r_{1,\nu}=(1-a)\widehat{\mathcal D}_\nu,
$$

$$
r_{2,\nu}
=g_1^2\left\{
\frac12\operatorname{CT}_xW(x)(\mathcal L_\nu(x)-1)
-(\mathcal D_\nu-1)\right\}.
\tag{7}
$$

For completeness, all Fourier coefficients of this two-particle kernel are explicit. Let $C_k=[x^k]W(x)$, so $C_{-k}=C_k$. Then

$$
C_0=\frac{2B}{S(1-a)},
\qquad
C_k=\frac{M\beta_k}{S(1-a)}\quad(k\ge1).
\tag{8}
$$

To verify (8), let $D=(1-q^2)(1-u^2)(1-a)=MS(1-a)$. Summing geometric series gives

$$
\sum_{n\ge0}H_n^2=\frac{1+a}{D},
\qquad
\sum_{n\ge0}H_{n+1}H_n=\frac{q+u}{D}.
$$

The recurrence $H_k=(q+u)H_{k-1}-aH_{k-2}$ then gives, for $k\ge1$,

$$
\sum_{n\ge0}H_{n+k}H_n
=\frac{H_k-a^2H_{k-2}}{D}.
$$

Expanding (6) now yields

$$
C_0=1+M^2\frac{1+a}{D},
\qquad
C_k=-MH_{k-1}+M^2\frac{H_k-a^2H_{k-2}}{D},
$$

which simplify to (8). Substituting (3) and (8) into (7), and using $MS=(1-q^2)(1-u^2)$, proves (5).

## Cancellation at the four boundary roots

The polynomial $\mathcal P_\nu$ vanishes identically at $q=1$ and $q=-1$. Parameter symmetry gives the same statements at $u=1$ and $u=-1$, proving

$$
(1-q^2)(1-u^2)\mid\mathcal P_\nu
\quad\text{in }\mathbb Q[q,u].
\tag{9}
$$

At $q=1$, retain the first power of $M$ in (2). Since $[m]_q=m$ there,

$$
\widehat{\mathcal D}_\nu\big|_{q=1}
=-\sum_m c_m[m]_u,
\qquad
\ell_0\big|_{q=1}
=-2\sum_m c_m[m]_u
=2\widehat{\mathcal D}_\nu\big|_{q=1}.
$$

At this specialization, $M=0$, $B=1-u^2$, and $S(1-a)=2(1-u^2)$. These identities make the right side defining $\mathcal P_\nu$ vanish.

At $q=-1$, one has

$$
M=2(1-u),
\qquad S=0,
\qquad B=(1-u)^2,
\qquad \beta_k=(-1)^k(1-u).
$$

For the last equality, use the first expression in (4): $H_k(-1,u)-u^2H_{k-2}(-1,u)=(-1)^k(1-u)$. Thus

$$
\mathcal P_\nu\big|_{q=-1}
=(1-u)^2\left(\ell_0+2\sum_{k\ge1}(-1)^k\ell_k\right)
=(1-u)^2\widehat{\mathcal L}_\nu(-1)\big|_{q=-1}.
$$

For every mode $m$, the Laguerre argument in $\mathcal L_\nu(-1)$ vanishes: $M_m=0$ when $m$ is even, while $2+(-1)^m+(-1)^{-m}=0$ when $m$ is odd. Consequently $\mathcal L_\nu(-1)=1$. Since $M=2(1-u)$ is a nonzero polynomial on this specialization, the polynomial $\widehat{\mathcal L}_\nu(-1)$ also vanishes. This proves (9) without invoking the general resonance-cancellation theorem.

## Coefficient estimate

All norms in this section are coefficient norms in $q,u$, and also in the Laurent variable $x$ when it is present, at radius one. Put

$$
E_h=\exp\left(\frac{8\pi}{\sqrt6}\sqrt h\right).
$$

For $v\ge0$,

$$
\sum_{j=0}^c\binom cj\frac{v^j}{j!}
\le\sum_{j\ge0}\frac{(cv)^j}{(j!)^2}
\le e^{2\sqrt{cv}}.
\tag{10}
$$

If $A$ is divisible by $M$, the same estimate with one factor marked gives

$$
\left\|\frac{L_c(A)-1}{M}\right\|
\le c\|A/M\|e^{2\sqrt{c\|A\|}}.
\tag{11}
$$

Indeed, for $j\ge1$,

$$
\frac1{j!}\binom cj
=\frac{c}{j^2}\frac1{(j-1)!}\binom{c-1}{j-1}
\le\frac{c}{(j-1)!}\binom{c-1}{j-1}.
$$

For the argument $A_m=M_m(2+x^m+x^{-m})/m$ in (2),

$$
\|A_m\|\le\frac{16}{m},
\qquad
\|A_m/M\|\le4m.
$$

Telescope the product in (2), apply (10) and (11), and use

$$
\sum_m\sqrt{\frac{c_m}{m}}
\le\sqrt{\sum_mmc_m}\sqrt{\sum_{m\ge1}\frac1{m^2}}
=\frac{\pi}{\sqrt6}\sqrt h.
$$

This gives

$$
\boxed{\qquad
\|\widehat{\mathcal L}_\nu\|\le4hE_h,
\qquad
\|\widehat{\mathcal D}_\nu\|
\le hE_h^{1/2}.
\qquad}
\tag{12}
$$

The second inequality follows by the same argument with $\|M_m/m\|\le4/m$ and $\|M_m/(mM)\|\le m$. Together with (7), it proves the first estimate in (1).

For the second estimate, $\|B\|\le4$, $\|M\|\le4$, $\|S(1-a)\|\le8$, and the second expression in (4) gives

$$
\|\beta_k\|\le6k-2\qquad(k\ge1).
$$

Symmetry in $x$ gives

$$
\|\ell_0\|+2\sum_{k=1}^h\|\ell_k\|
=\|\widehat{\mathcal L}_\nu\|.
$$

It follows that

$$
\begin{aligned}
\|\mathcal P_\nu\|
&\le(12h-4)\|\widehat{\mathcal L}_\nu\|
+8\|\widehat{\mathcal D}_\nu\|\\
&\le(48h^2-16h)E_h+8hE_h^{1/2}
\le48h^2E_h.
\end{aligned}
\tag{13}
$$

The separate $q,u$ degrees of $\widehat{\mathcal L}_\nu$ and $\widehat{\mathcal D}_\nu$ are at most $h-1$. The separate degrees of $\beta_k$ are at most $k+1$. Hence

$$
\deg_q\mathcal P_\nu\le2h+1,
\qquad
\deg_u\mathcal P_\nu\le2h+1.
\tag{14}
$$

The final division uses the following elementary coefficient estimate, valid also when the coefficients lie in a normed polynomial ring. If $F(v)=(1-v^m)Q(v)$ is polynomial and $\deg_vF\le D$, then

$$
\|Q\|\le\left\lfloor\frac Dm\right\rfloor\|F\|.
\tag{15}
$$

To prove it, split coefficients into residue classes modulo $m$. Within each class the coefficients of $F$ sum to zero, and each coefficient of $Q$ is the negative tail sum of those of $F$. A coefficient in the tail can occur at most $\lfloor D/m\rfloor$ times. The triangle inequality proves (15).

Apply (15) first in $q$ and then in $u$, using (9) and (14). The first division does not increase the degree in the other variable. Thus

$$
\left\|\frac{\mathcal P_\nu}{(1-q^2)(1-u^2)}\right\|
\le h^2\|\mathcal P_\nu\|.
$$

Finally $\|1-a\|=2$. Equation (13) proves the second estimate in (1).

## Verification and scope

Exact symbolic expansion was checked for every cycle type through degree five. In each case the quotient in (5) is polynomial, its separate parameter degrees are at most $2h$, and its specialization at $u=1$ agrees with

$$
r_{2,\nu}(q,1)
=\frac12\left[
\left(\sum_m c_m(q^m-1)\right)^2
+\sum_m c_m(q^{2m}-1)\right],
$$

as required by the stationary diagonal product. The degree-one formula is $r_{2,(1)}=a^2-a$. At $q=0$, the two degree-two formulas reduce to $r_{2,(1,1)}=(1+u)/2$ and $r_{2,(2)}=-(1-u)/2$, agreeing with the highest Hall coefficient.

The proof retains the normalized diagonal Laguerre insertion before estimating its coefficients. It gives no bound for unmatched power-sum outputs, and the full-column obstruction in [ward-power-obstruction.md](ward-power-obstruction.md) therefore does not apply to this argument. Extending (1) to a summable estimate over every grand-fugacity order requires cancellation beyond the four boundary roots treated here. No such extension is claimed.
