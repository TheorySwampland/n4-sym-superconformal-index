# Transposed rectangle with a uniform height bound

Date: 2026-10-25. Batch 42, based on commit `7e217b7`. The exploration entry was reread in full. This note proves a bound for the complex rectangular Hall–Littlewood projection that is uniform in the sector height $m$ and exponential only in the square of its width $N$. It resolves the general-width uniform-height question left open in [batch 41](global-fredholm-joint-charge-projection-41.md).

The mechanism is a finite-$N$ Cauchy realization after transposition. Its Gram kernel differs from the ordinary Schur Cauchy kernel by an operator-norm summable perturbation. The complex nome is retained in both the kernel and the affine weight. At the physical rational nome, an exact scalar certificate gives the quadratic constant $16.403$.

This result controls the leading physical monomials for $m\ge10N$, including part of the actual finite reconstruction corridor. It does **not** control every physical surplus in those sectors. No new complete physical-sector or complete $24N^2$-jet removal beyond batch 41 is asserted.

## Result

For $0<|p|<1$, put

$$
\phi_m(p)=(p;p)_m,\qquad \phi_\infty(p)=(p;p)_\infty,
\qquad R=(N^m),
$$

and define the convergent scalar sums

$$
\begin{aligned}
E(p)&=\sum_{k\ge1}\frac1k
\left|\frac1{|1-p^k|^2}-1\right|,\\
B(p)&=\sum_{k\ge1}\frac1k
\left(-\Re\frac{p^k}{1-p^k}\right)_+,\\
C(p)&=E(p)+2B(p).
\end{aligned}
\tag{1}
$$

Let $\|\cdot\|_0$ denote the ordinary Hermitian Hall norm, with the stable Schur basis orthonormal. For every $m,N\ge1$,

$$
\boxed{
\|Q'_{(N^m)}[X;p]\|_0^2
\le
\left|\frac{\phi_m(p)}{\phi_\infty(p)}\right|^2
e^{C(p)N^2}.
}
\tag{2}
$$

The prefactor is bounded uniformly in $m$ for every fixed strict nome. Thus (2) is genuinely uniform in the rectangle height. In particular, it does not have a hidden factor exponential in $mN$.

At the actual rational nome,

$$
p=\frac9{10}-\frac i4,
$$

the author certificate proves

$$
\boxed{C(p)<16.402054<\frac{16403}{1000}.}
\tag{3}
$$

The modulus and real part in (1) retain the phase of $p^k$. Replacing the parameter by $|p|$ before the transposed construction would give a substantially larger constant and is not used in (2)–(3).

## Bounded compressed Cauchy perturbation

Let $\mathcal H_N^+$ be the closed polynomial-character subspace of $L^2_{\rm class}(U(N),dU)$. Its orthonormal basis consists of $s_\lambda$ with $\ell(\lambda)\le N$. Identify it with the corresponding Schur subspace of the stable Hall Hilbert space, and write $\Pi_N$ for its orthogonal projection.

For a sequence $c=(c_k)$, let $\Psi_c$ act on power sums by $p_k\mapsto c_kp_k$. Suppose

$$
e_k=c_k-1,\qquad
\sum_{k\ge1}\frac{|e_k|}{k}<\infty.
\tag{4}
$$

Then the degreewise Schur compression of $\Psi_c$ extends to a bounded operator on $\mathcal H_N^+$, with

$$
\boxed{
\|\Pi_N\Psi_c\Pi_N\|
\le\exp\left[N^2\sum_{k\ge1}\frac{|e_k|}{k}\right].
}
\tag{5}
$$

Here $c_k$ need not be positive. To prove (5), let $M_{p_\nu,N}$ denote multiplication by the specialized power sum $p_\nu$ on $\mathcal H_N^+$. Since $|p_k(U)|\le N$,

$$
\|M_{p_\nu,N}\|\le N^{\ell(\nu)}.
\tag{6}
$$

The exact operator identity is

$$
\boxed{
\Pi_N\Psi_c\Pi_N
=\sum_\nu\frac{e_\nu}{z_\nu}
M_{p_\nu,N}M_{p_\nu,N}^*,
\qquad e_\nu=\prod_i e_{\nu_i}.
}
\tag{7}
$$

Indeed, its kernel is the product of the ordinary Schur Cauchy kernel and

$$
\exp\sum_{k\ge1}\frac{e_k}{k}p_k(U)p_k(V^{-1}),
$$

which is precisely the Cauchy kernel for $\Psi_c$. The identity can first be checked in each finite homogeneous block. On degree $h$, the adjoint in (7) kills every term with $|\nu|>h$, so this check involves only a finite sum and no boundary interpretation of an infinite Cauchy kernel.

The series in (7) converges in operator norm because

$$
\sum_\nu\frac{|e_\nu|}{z_\nu}
\|M_{p_\nu,N}M_{p_\nu,N}^*\|
\le
\sum_\nu\frac{|e_\nu|}{z_\nu}N^{2\ell(\nu)}
=\exp\left[N^2\sum_{k\ge1}\frac{|e_k|}{k}\right].
\tag{8}
$$

This proves (5), simultaneously over every homogeneous degree. The finite-variable projection is essential: the unrestricted stable operator can be unbounded when one $|c_k|>1$.

Apply this result to the stable plethystic map

$$
A_p:p_k\longmapsto\frac{p_k}{1-p^k},
\tag{9}
$$

restricted to the finite-$N$ Schur subspace. Its Gram operator is

$$
A_p^*A_p
=\Pi_N\Psi_c\Pi_N,
\qquad c_k=|1-p^k|^{-2}.
$$

Thus

$$
\boxed{\|A_p f\|_0^2\le e^{E(p)N^2}\|f\|_2^2,
\qquad f\in\mathcal H_N^+.}
\tag{10}
$$

The map in (9) is applied in the stable symmetric-function space after the finite Schur input has been chosen. It is not a plethystic operation on an unjustified finite-variable quotient.

## Finite-rank extraction after transposition

The ordinary involution $\omega$ is an isometry for $\|\cdot\|_0$. Macdonald duality gives

$$
\omega Q'_{(N^m)}[X;p]=P_{(m^N)}[X;p,0].
\tag{11}
$$

The right side is the monic $q$-Whittaker polynomial. The conventions and finite norm are the ones in [the native Gram compression](ward-native-gram-compression.md). In particular, define

$$
T_{N,p}(U)=\prod_{i\ne j}\prod_{\ell\ge1}(1-p^\ell u_i/u_j),
$$

$$
\mathcal T_{N,p}(H)
=\phi_\infty(p)^{N-1}
\int_{U(N)}T_{N,p}(U)H(U)\,dU.
\tag{12}
$$

This complex functional has mass one, and

$$
\langle P_\lambda,P_\lambda\rangle_{p,0,N}
=\prod_{i=1}^{N-1}\phi_{\lambda_i-\lambda_{i+1}}(p).
\tag{13}
$$

In $N$ variables, $P_{(m^N)}(U;p,0)=\det(U)^m$, and its norm in (13) is one. The stable $q$-Whittaker factor for this rectangle is $b_{(m^N)}=1/\phi_m(p)$.

Use the exact Macdonald Cauchy kernel

$$
K_p(X,Y)=
\exp\sum_{k\ge1}\frac{p_k(X)p_k(Y)}{k(1-p^k)}.
$$

Finite-$N$ orthogonality, including the preceding stable normalization, gives

$$
\boxed{
P_{(m^N)}[X;p,0]
=\phi_m(p)\phi_\infty(p)^{N-1}
\int_{U(N)}T_{N,p}(U)\det(U)^m
K_p(X,U^{-1})\,dU.
}
\tag{14}
$$

All equalities in (14) can be read in the single homogeneous degree $mN$. The full Cauchy identity causes no analytic convergence issue in that finite degree. The finite orthogonality and its nonzero normalizing factors extend holomorphically from real $p$ to $|p|<1$.

Set

$$
f_{m,N}=\Pi_N\bigl(\det^m T_{N,p}\bigr).
\tag{15}
$$

The center forces $f_{m,N}$ to have degree $mN$. Expanding the ordinary Schur Cauchy kernel in (14) identifies it exactly as

$$
P_{(m^N)}[X;p,0]
=\phi_m(p)\phi_\infty(p)^{N-1}A_p f_{m,N}.
\tag{16}
$$

This is the finite-$N$ realization that exchanges the original rectangle height and width. Equations (10), (15), and (16) give

$$
\|Q'_{(N^m)}\|_0^2
\le |\phi_m(p)|^2|\phi_\infty(p)|^{2N-2}
e^{E(p)N^2}\|T_{N,p}\|_\infty^2.
\tag{17}
$$

No degree-dependent estimate has entered this bound.

## Complex affine weight

The complete logarithm of the weight in (12) is

$$
\log T_{N,p}(U)
=-\sum_{k\ge1}\frac{p^k}{k(1-p^k)}
\left(|\operatorname{Tr}U^k|^2-N\right).
\tag{18}
$$

Put $b_k=-\Re[p^k/(1-p^k)]$. Since

$$
\sum_{k\ge1}\frac{b_k}{k}=\log|\phi_\infty(p)|,
$$

equation (18) implies

$$
\log|T_{N,p}(U)|
\le B(p)N^2-N\log|\phi_\infty(p)|.
\tag{19}
$$

Substitution into (17) cancels the linear-rank infinite-product factors exactly and proves (2). In particular, bounding each factor of $T_{N,p}$ separately by $1+|p|^\ell$ is unnecessary and would discard the useful phase in (18).

## Complete scalar certificate

At $p=9/10-i/4$, the [author script](global_fredholm_transpose_norm_42.py) evaluates the first 128 terms of both sums in (1) with exact rational arithmetic. Let $a=187/200>|p|$ and $K=129$. The omitted tails satisfy

$$
\sum_{k\ge K}\frac1k
\left|\frac1{|1-p^k|^2}-1\right|
\le
\frac{2a^K/(1-a)+a^{2K}/(1-a^2)}{K(1-a^K)^2},
\tag{20}
$$

$$
\sum_{k\ge K}\frac1k
\left(-\Re\frac{p^k}{1-p^k}\right)_+
\le\frac{a^K}{K(1-a)(1-a^K)}.
\tag{21}
$$

For (20), use $|2\Re(p^k)-|p|^{2k}|\le2a^k+a^{2k}$ and $|1-p^k|\ge1-a^k$. Equation (21) follows from the geometric bound $|p^k/(1-p^k)|\le a^k/(1-a^k)$.

The complete upper sum is below $16.402053391$, proving (3). The infinite modes are bounded rather than omitted. No matrix-rank computation or numerical extrapolation is used.

## Consequence inside the finite sector corridor

Let

$$
C_{m,N}(p)=[x^{mN}]G_N^{(m)}(x),\qquad r=\frac27.
$$

The exact rectangular identity and signed Hermitian comparison from [batch 37](global-fredholm-complex-rectangle-37.md) give

$$
|C_{m,N}(p)|
\le\frac{|p|^{m^2}L(p)^{mN}}{|\phi_m(p)|^2}
\|Q'_{(N^m)}[p]\|_0^2,
\qquad
L(p)=\sup_{k\ge1}(3|1-p^k|)^{1/k}<\frac43.
\tag{22}
$$

Applying (2) removes the finite product in this denominator:

$$
\boxed{
r^{mN}|C_{m,N}(p)|
\le|\phi_\infty(p)|^{-2}
\exp\left[m^2\log|p|+mN\log\frac8{21}
+\frac{16403}{1000}N^2\right].
}
\tag{23}
$$

The established product bound gives $|\phi_\infty|^{-2}<128$. The new scalar certificate checks

$$
\log|p|<-\frac{3409}{50000},\qquad
\log\frac{21}{8}>\frac{193}{200}.
$$

For $m\ge10N$, first use $N^2\le mN/10$, then $mN\le m^2/10$ on the resulting positive linear coefficient. The exponent in (23) is at most

$$
\left[-\frac{3409}{50000}
+\frac1{10}\left(\frac{16403}{10000}-\frac{193}{200}\right)\right]m^2
=-\frac{13}{20000}m^2< -\frac{m^2}{2000}.
\tag{24}
$$

Therefore

$$
\boxed{
\sup_{|x|\le2/7}|x^{mN}C_{m,N}(p)|
\le128e^{-m^2/2000},\qquad m\ge10N.
}
\tag{25}
$$

Summing the Gaussian majorant gives

$$
\boxed{
\sup_{|x|\le2/7}
\sum_{m\ge10N}|x^{mN}C_{m,N}(p)|
\le
128\frac{e^{-N^2/20}}{1-e^{-(20N+1)/2000}}.
}
\tag{26}
$$

The previous far-sector leading bound began at $m\ge32N$, outside the $m\le24N$ reconstruction corridor. Equation (25) now controls the actual leading monomial of every corridor sector with $10N\le m\le24N$. It removes precisely those monomials, not their full Taylor jets.

## Remaining interface

The complementary [complete reverse theorem](global-fredholm-uniform-reverse-42.md) uses a weighted version of the same compressed Cauchy operator to control the entire pure-reference reverse-degree sum by $\exp(CN^2)$, uniformly in $m$. Its multiplication comparison replaces the nome by $|p|$, so its constants do not retain the gain in (1).

For the full physical self weight, multiplication by

$$
\exp\left[-\sum_{k\ge1}\frac{\delta_k(x)}k
|\operatorname{Tr}U^k|^2\right]
$$

couples different reverse degrees. The rectangle extraction (14) alone does not control this coupling. In particular, the charge-projected matrix still contains the signed dual vacuum $\int F_x(U)\,dU$, independently of $N$. The pure-reference bound cannot be substituted for that integral.

A useful next target is a finite-$N$ realization of the **entire complex** matrix $C_{mN+j,j}(W_{m,p})$ that retains the perturbation $|1-p^k|^{-2}-1$, together with a compatible norm for the full self multiplication. The present result proves the rectangle case and its actual leading-monomial application, but leaves that physical interface and the universal entropy proposition unresolved.

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/global_fredholm_transpose_norm_42.py
```

The [output](global-fredholm-transpose-norm-42.json) records the finite sums, complete tails, and exact rate margin in (24). A narrow internal check covered the finite-$N$ normalization, transposition, and compressed-kernel identity before this note was written; no discrepancy was found. The remaining derivation and author certificate await separate independent review.
