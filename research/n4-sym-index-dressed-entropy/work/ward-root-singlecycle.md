# Cycle contraction at a simultaneous root

The complete Ward diagonal has at most exponential growth in its degree at every fixed pair of roots of unity when the number of power-sum cycles is bounded. The proof controls the full absolute coefficient norm in the grand fugacity. Its algebraic mechanism is an exact selection rule: on a curve where $qu$ has order $d$, a coefficient with $k$ cycles vanishes unless the Macdonald partition has Durfee size at most $dk$. A shrinking contour then controls the remaining hook products. This is a new derivation awaiting independent review. The exponential constant depends on the root orders and the cycle bound, so it does not establish the uniform root-grid estimate in [ward-root-uniform.md](ward-root-uniform.md). The first part gives a sharper single-cycle estimate at the fourth-root collision; the final part proves the general selection rule and the bounded-cycle theorem.

## Statement at the fourth root

Use the convention of [ward-root.md](ward-root.md):

$$
\mathsf R_\xi\widetilde H_\lambda
=R_\lambda\widetilde H_\lambda,
\qquad
R_\lambda
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i},
\qquad
d_{(h)}=[p_h]\mathsf R_\xi p_h.
$$

For $0\le\rho<1$, write $\|\cdot\|_\rho$ for the absolute Taylor coefficient norm in $\xi$ at radius $\rho$. Choose any $c$ such that

$$
0<c\le\frac18,
\qquad \rho e^c<1,
$$

and define

$$
B_{\rho,c}=\frac{1+\rho e^c}{1-\rho e^c},
\qquad
K_{\rho,c}
=2(1+e^c)^2e^c\sqrt{\frac{4e}{c}}\,B_{\rho,c}.
$$

Then, for every $h\ge1$,

$$
\boxed{\qquad
\|d_{(h)}(\xi;i,i)\|_\rho\le K_{\rho,c}^{\,h}.
\qquad}
$$

When $4\mid h$, the exact root factorization already gives $d_{(h)}(\xi;i,i)=1$. The proof below also covers those degrees. For $\rho>0$, one possible choice is $c=\min\{1/8,\frac12\log(1/\rho)\}$; at $\rho=0$ take $c=1/8$.

## Single-cycle coefficient and Durfee selection

The modified Macdonald evaluation identity is

$$
\widetilde H_\lambda[1-z;q,u]
=\prod_{(i,j)\in\lambda}(1-zq^{j-1}u^{i-1}).
$$

Differentiate at $z=1$. In the power-sum expansion, every partition of length greater than one contributes a product with at least two vanishing factors. The single part $(h)$ therefore gives

$$
\boxed{\qquad
[p_h]\widetilde H_\lambda
=\frac1h
\prod_{\substack{(i,j)\in\lambda\\(i,j)\ne(1,1)}}
(1-q^{j-1}u^{i-1}).
\qquad}
$$

The evaluation identity is the same modified Macdonald specialization used to define the evaluation operator in [ward-gaussian.md](ward-gaussian.md). The displayed coefficient formula is its direct derivative, rather than an estimate of an inverse transition matrix.

Let $q_0,u_0$ be roots of unity, let $r=q_0u_0\ne1$, and let $d$ be the order of $r$. Along

$$
q(s)=q_0e^{-s},\qquad u(s)=u_0e^s,
$$

the product $qu=r$ is fixed. If $\lambda$ contains the cell $(d+1,d+1)$, its single-cycle coefficient contains the factor

$$
1-q^du^d=1-r^d=0.
$$

Thus only partitions with Durfee size at most $d$ contribute to the single-cycle spectral expansion, identically along the path. In particular, at $q_0=u_0=i$ only Durfee size at most two survives. Those diagrams are covered by their first two rows and the remaining cells in their first two columns.

## Analytic contour for the complete diagonal

Fix $h\ge1$ and set $\tau=c/h$. The parameter-resonance cancellation theorem in [ward-gaussian.md](ward-gaussian.md) says that

$$
\mathcal D_h\,\mathsf R_\xi\big|_{\Lambda_h}
\quad\text{has polynomial matrix entries},
\qquad
\mathcal D_h
=\prod_{\substack{a,b\ge1\\ab\le h}}(1-\xi q^au^b).
$$

For $q(s)=ie^{-s}$ and $u(s)=ie^s$, every factor on $|s|\le\tau$ satisfies

$$
|q(s)^au(s)^b|
\le e^{|a-b|\tau}\le e^c.
$$

Hence $\mathcal D_h$ is nonzero when $|\xi|\le\rho$. The complete diagonal is analytic on the full $s$ disc, even though part of the contour has $|q|>1$ or $|u|>1$. Its value at $s=0$ is the constant Laurent coefficient of the spectral expansion on $|s|=\tau$:

$$
d_{(h)}(\xi;i,i)
=\frac1{2\pi i}\int_{|s|=\tau}
d_{(h)}(\xi;q(s),u(s))\frac{ds}{s}.
$$

The same formula holds coefficientwise in $\xi$, with absolute summation justified by $\rho e^c<1$.

For generic nonzero $s$, orthogonality gives

$$
d_{(h)}(\xi;q(s),u(s))
=\sum_{\substack{\lambda\vdash h\\\operatorname{Durfee}(\lambda)\le2}}
\Pi_{\lambda,(h)}(s)R_\lambda(\xi;s),
$$

where

$$
\Pi_{\lambda,(h)}
=\frac{(-1)^{h-1}(1-q^h)(1-u^h)}{h\,w_\lambda(q,u)}
\prod_{\substack{(i,j)\in\lambda\\(i,j)\ne(1,1)}}
(1-q^{j-1}u^{i-1})^2.
$$

The next estimate bounds this sum on the shrinking contour. It does not bound the separate projectors at the collision itself.

## Hook product on the contour

For a cell of arm $a$, leg $l$, and hook length $H=a+l+1$, its two norm factors pair exactly as

$$
(q^a-u^{l+1})(u^l-q^{a+1})
=-i^{2l+1}e^{(2l+1)s}
\bigl(1-(-1)^H e^{-2Hs}\bigr).
$$

On $|s|=c/h$, one has $|2Hs|\le2c\le1/4$. For odd $H$,

$$
|1+e^{-2Hs}|
\ge2-(e^{2c}-1)>1.
$$

For even $H$, Taylor's remainder bound gives

$$
|1-e^{-2Hs}|
\ge |2Hs|-\bigl(e^{|2Hs|}-1-|2Hs|\bigr)
\ge\frac{|2Hs|}{2}
=\frac{Hc}{h}.
$$

Also

$$
\left|\prod_{s\in\lambda}e^{(2l(s)+1)s}\right|
\ge\exp\left(-\frac ch(2n(\lambda)+h)\right)
\ge e^{-ch}.
$$

Let $k$ be the number of even hooks. The hook correspondence for the $2$-quotient gives $k\le\lfloor h/2\rfloor$, as in [the fourth-root pole estimate](ward-root.md#sharper-fourth-root-estimate). Partition the diagram into the four row or column chains described above. Hook lengths are distinct along each chain. If chain $j$ contains $k_j$ even hooks, their product is at least $2^{k_j}k_j!$. Since $\sum_jk_j=k$,

$$
\prod_{H\text{ even}}H
\ge2^k\prod_{j=1}^4k_j!
\ge\frac{k!}{2^k}.
$$

The last inequality uses $\binom{k}{k_1,k_2,k_3,k_4}\le4^k$. Consequently

$$
|w_\lambda(q(s),u(s))|^{-1}
\le e^{ch}\frac{(2h/c)^k}{k!}
\le\left[e^c\sqrt{\frac{4e}{c}}\right]^h.
$$

For the final inequality, use $k!\ge(k/e)^k$ and maximize $k\log(2eh/(ck))$ over $0\le k\le h/2$; it is increasing on that interval. This is the point where bounded Durfee size turns potentially small hook factors into an exponential, rather than a factorial, cost.

## Completion of the fourth-root bound

On the contour, $|q^h|,|u^h|\le e^c$ and every cell weight has modulus at most $e^c$. The explicit single-cycle coefficient therefore gives

$$
|\Pi_{\lambda,(h)}(s)|
\le\frac1h
\left[(1+e^c)^2e^c\sqrt{\frac{4e}{c}}\right]^h.
$$

Each factor in the eigenvalue has numerator weight $w$ and denominator weight $-w$, with $|w|\le e^c$. Its $\xi$ coefficient norm is at most $B_{\rho,c}$, so

$$
\|R_\lambda(\xi;s)\|_\rho\le B_{\rho,c}^{\,h}.
$$

There are at most $p(h)\le2^{h-1}$ contributing partitions. Taking the coefficient norm under the contour integral proves

$$
\|d_{(h)}(\xi;i,i)\|_\rho
\le\frac{p(h)}h
\left[(1+e^c)^2e^c\sqrt{\frac{4e}{c}}\,B_{\rho,c}\right]^h
\le K_{\rho,c}^{\,h}.
$$

## Extension to a fixed root pair

The same argument proves an exponential single-cycle bound at every fixed root pair. Suppose $q_0u_0\ne1$, let $L$ be the least common multiple of the orders of $q_0,u_0$, and let $d$ be the order of $q_0u_0$. Set

$$
\delta_L=2\sin(\pi/L),
\qquad \gamma_L=\min(1,\delta_L/2).
$$

Choose $c$ with

$$
0<c\le\frac18,
\qquad e^c-1\le\frac{\delta_L}{2},
\qquad \rho e^c<1.
$$

Then one explicit bound is

$$
\boxed{\qquad
\|d_{(h)}(\xi;q_0,u_0)\|_\rho
\le
\left[
2(1+e^c)^2e^c\gamma_L^{-2}
\frac{4ed}{c}\,B_{\rho,c}
\right]^h.
\qquad}
$$

Here is the change in the norm estimate. Write

$$
\alpha=q_0^a u_0^{-(l+1)},
\qquad \beta=q_0^{a+1}u_0^{-l}.
$$

The paired cell norm is

$$
-u_0^{2l+1}e^{(2l+1)s}
(1-\alpha e^{-Hs})(1-\beta e^{-Hs}).
$$

At most one of $\alpha,\beta$ equals one, since $\beta/\alpha=q_0u_0\ne1$. Every nonresonant factor has modulus at least $\delta_L-(e^c-1)\ge\gamma_L$, and a resonant factor has modulus at least $Hc/(2h)$. Let $k\le h$ count the resonant factors. Durfee size at most $d$ supplies a cover by $2d$ row or column chains, giving

$$
\prod_{\text{resonant cell}}H
\ge\frac{k!}{(2d)^k}.
$$

Thus

$$
|w_\lambda|^{-1}
\le e^{ch}\gamma_L^{-2h}\frac{(4dh/c)^k}{k!}
\le\left[e^c\gamma_L^{-2}\frac{4ed}{c}\right]^h.
$$

The numerator, eigenvalue, partition count, and analytic contour estimates are unchanged. If $q_0u_0=1$, the exact operator identity is $\mathsf R_\xi=1$, so $d_{(h)}=1$.

The root-order dependence is explicit: $\gamma_L$ can tend to zero and $d$ can grow. The following extension replaces the single-cycle Durfee bound by one proportional to the number of cycles.

## Durfee selection for a general cycle partition

Let $\nu\vdash h$, put $k=\ell(\nu)$, and suppose $qu=\zeta_d$ is a primitive $d$th root of unity. Then

$$
\boxed{\qquad
\operatorname{Durfee}(\lambda)>dk
\quad\Longrightarrow\quad
[p_\nu]\widetilde H_\lambda(X;q,u)=0
\quad\text{identically on }qu=\zeta_d.
\qquad}
$$

This follows from the fat-hook vanishing of super-Macdonald polynomials, stated in [Sergeev and Veselov, Theorem 5.6](https://arxiv.org/html/0707.3129v2#S5). The needed vanishing has a short direct proof in ordinary Macdonald conventions. For finite alphabets $A,B$ of sizes $n,m$, coproduct and Macdonald involution give

$$
P_\lambda\!\left[A-\frac{1-q}{1-t}B;q,t\right]
=\sum_{\mu\subseteq\lambda}(-1)^{|\mu|}
P_{\lambda/\mu}[A;q,t]Q_{\mu'}[B;t,q].
$$

A nonzero summand requires $\mu_1\le m$. It also requires every column of $\lambda/\mu$ to contain at most $n$ cells, because the branching expansion in $n$ variables is a chain of $n$ horizontal strips. If $\lambda_{n+1}>m$, column $m+1$ of $\lambda/\mu$ instead contains at least $n+1$ cells. Thus the displayed specialization vanishes whenever $\lambda$ lies outside the fat $(n,m)$-hook. This argument is a rational identity in generic parameters and extends wherever the specialized polynomials are regular.

Set $t=u^{-1}$, so that $t^d=q^d$. Introduce independent variables $x_j,z_j$, $1\le j\le k$, and the alphabets

$$
A=\sum_{j=1}^k z_jx_j(1+t+\cdots+t^{d-1}),
\qquad
B=\sum_{j=1}^k x_j(1+q+\cdots+q^{d-1}).
$$

Both alphabets have $dk$ letters. Their deformed difference telescopes:

$$
(1-t)A-(1-q)B
=(1-q^d)\sum_{j=1}^k x_j(z_j-1).
$$

Since $\widetilde H_\lambda[X;q,u]$ is a scalar multiple of $P_\lambda[X/(1-t);q,t]$, the fat-hook vanishing proves

$$
\widetilde H_\lambda\!\left[(1-q^d)\sum_{j=1}^k x_j(z_j-1);q,u\right]=0
\qquad\text{if }\operatorname{Durfee}(\lambda)>dk.
$$

For the alphabet $Y=(1-q^d)\sum_jx_j(z_j-1)$,

$$
p_m[Y]=(1-q^{dm})\sum_{j=1}^k x_j^m(z_j^m-1).
$$

Apply $\partial_{z_1}\cdots\partial_{z_k}$ and then set all $z_j=1$. Every power-sum monomial of length greater than $k$ leaves an undifferentiated vanishing factor. Every monomial of length less than $k$ requires mixed derivatives in two distinct $z_j$ on the same factor, which vanish. For any ordering $\nu=(\nu_1,\ldots,\nu_k)$, the remaining extraction is exactly

$$
\begin{aligned}
&[x_1^{\nu_1}\cdots x_k^{\nu_k}]
\left.\partial_{z_1}\cdots\partial_{z_k}
\widetilde H_\lambda[Y;q,u]\right|_{z_1=\cdots=z_k=1}\\
&\hspace{12mm}
=z_\nu\prod_{j=1}^k(1-q^{d\nu_j})
[p_\nu]\widetilde H_\lambda.
\end{aligned}
$$

The factors $\prod_j\nu_j$ come from differentiation, and the multiplicity factorials in $z_\nu$ count assignments of repeated parts to the labeled variables. For generic $q$ on the curve, the displayed scalar is nonzero, proving the coefficient vanishing. Polynomiality of the modified Macdonald coefficients then extends the identity to every point of the curve, including simultaneous roots.

## Bound with a fixed number of cycles

Fix $k\ge1$ and a root pair $(q_0,u_0)$ with $q_0u_0\ne1$. Use $L,d,\gamma_L,c,B_{\rho,c}$ from the fixed-root statement above. For every $\nu\vdash h$ with $\ell(\nu)\le k$,

$$
\boxed{\qquad
\|d_\nu(\xi;q_0,u_0)\|_\rho
\le \mathcal K_{\rho,c,L,d,k}^{\,h},
\qquad
\mathcal K_{\rho,c,L,d,k}
=\frac{64e^{1+3c}dk^3}{c\gamma_L^2}
(1+e^c)^2B_{\rho,c}.
\qquad}
$$

At $(q_0,u_0)=(i,i)$, the paired even-hook estimate gives the sharper constant

$$
\boxed{\qquad
\|d_\nu(\xi;i,i)\|_\rho
\le
\left[
16e^{3c}k^2(1+e^c)^2
\sqrt{\frac{4ek}{c}}\,B_{\rho,c}
\right]^h,
\qquad \ell(\nu)\le k.
\qquad}
$$

To prove this, first bound the power-sum coefficient of a modified Macdonald polynomial on $|s|=c/h$. Write

$$
\widetilde H_\lambda
=\sum_{\mu\vdash h}\widetilde K_{\mu\lambda}(q,u)s_\mu.
$$

[Haiman's Macdonald positivity theorem](https://arxiv.org/abs/math/0010246) gives nonnegative coefficients in each $\widetilde K_{\mu\lambda}$. The specialization $\widetilde H_\lambda(X;1,1)=p_1^h$ gives $\widetilde K_{\mu\lambda}(1,1)=f^\mu$, the number of standard tableaux of shape $\mu$. The separate degree bounds proved in [ward-root-uniform.md](ward-root-uniform.md#degree-of-one-grand-coefficient) imply

$$
|\widetilde K_{\mu\lambda}(q(s),u(s))|
\le e^{ch} f^\mu.
$$

Indeed, a monomial $q^au^b$ gains modulus $e^{(b-a)\operatorname{Re}s}$, and $|b-a|\le\binom h2$ on the coefficient support. The displayed bound is a deliberately coarser consequence.

The classical Murnaghan–Nakayama rule gives $\chi_\nu^\mu=0$ when $\operatorname{Durfee}(\mu)>\ell(\nu)$. If $\operatorname{Durfee}(\mu)\le k$, its first $k$ rows and the remaining cells in its first $k$ columns form $2k$ chains. Every standard tableau is determined by the sequence of chains receiving its entries, so $f^\mu\le(2k)^h$. Character orthogonality gives $\sum_\mu|\chi_\nu^\mu|^2=z_\nu$. Therefore

$$
\begin{aligned}
|[p_\nu]\widetilde H_\lambda|
&=\frac1{z_\nu}
\left|\sum_\mu\widetilde K_{\mu\lambda}\chi_\nu^\mu\right|\\
&\le e^{ch}(2k)^h\sqrt{\frac{p(h)}{z_\nu}}.
\end{aligned}
$$

The general power-sum projector has the form

$$
\Pi_{\lambda,\nu}
=\frac{z_\nu(-1)^{h-\ell(\nu)}
\prod_{m\in\nu}(1-q^m)(1-u^m)}{w_\lambda}
\bigl([p_\nu]\widetilde H_\lambda\bigr)^2.
$$

The factor $z_\nu$ cancels the denominator in the squared coefficient estimate. Also $\prod_{m\in\nu}|(1-q^m)(1-u^m)|\le(1+e^c)^{2h}$. The Durfee selection restricts the sum to $\operatorname{Durfee}(\lambda)\le dk$, so the fixed-root hook estimate, now using $2dk$ chains, gives

$$
|w_\lambda|^{-1}
\le\left[e^c\gamma_L^{-2}\frac{4edk}{c}\right]^h.
$$

Combining this with $\|R_\lambda\|_\rho\le B_{\rho,c}^h$, summing over at most $p(h)$ partitions, and using $p(h)^2\le4^h$ proves the general constant. The contour extraction is exactly the analytic argument above and applies to every power-sum diagonal.

At $(i,i)$, a diagram of Durfee size at most $2k$ is covered by $4k$ chains. If $j\le h/2$ counts its even hooks, their product is at least $j!/(2k)^j$, giving

$$
|w_\lambda|^{-1}
\le\left[e^c\sqrt{\frac{4ek}{c}}\right]^h.
$$

Substituting this sharper norm estimate proves the stated fourth-root constant.

The exact root factorization in [ward-root.md](ward-root.md#exact-root-factorization) can first remove transparent cycles. In particular, at $(i,i)$ every part divisible by four disappears without a scalar factor, so the fixed-cycle theorem also applies when only the number of remaining parts is bounded. The exponential base still depends on that cycle bound and, at a general root pair, on the root orders. Neither dependence is uniform in the regimes needed for the complete all-cycle torus estimate.
