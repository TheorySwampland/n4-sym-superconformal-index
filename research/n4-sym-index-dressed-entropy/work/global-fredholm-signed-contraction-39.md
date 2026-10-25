# Signed Schur contraction beyond unit aspect

Date: 2026-10-25. Batch 39, based on commit `87fecb8`. The exploration entry was reread in full and the batch-38 sector and surplus results were inspected. This note contracts the complete forward and reverse kernels in Schur degree blocks **before taking a norm**. Both self-multipliers remain inside the contracted coefficient matrix. The resulting single-unitary estimate controls growing physical-surplus bands at $m/N=1$ and up to $m/N=103/100$ at the actual complex nome.

The argument uses the phase-sensitive finite-rank estimate from [the projected-norm note](global-fredholm-projected-norm-39.md). It does not improve the already obstructed modulus integral of the original double-unitary sector. It removes an additional explicit part of the finite signed polynomial $H_N$, but the remaining polynomial and the original entropy proposition are still unresolved.

## Result

Fix

$$
p=\frac9{10}-\frac i4,\qquad r=\frac27,
\qquad d=mN,
\qquad
G_N^{(m)}(x)=\sum_{j\ge0}c_{m,N,j}(p)x^{d+j}.
\tag{1}
$$

Put $b_0=787/26$. For every integer $m,N\ge1$,

$$
\boxed{
\sum_{j=0}^{\lfloor d/100\rfloor}
r^{d+j}|c_{m,N,j}(p)|
\le\frac{1000}{993}\exp\left(b_0m-\frac3{250}mN\right),
\qquad m\le N,
}
\tag{2}
$$

and

$$
\boxed{
\sum_{j=0}^{\lfloor d/200\rfloor}
r^{d+j}|c_{m,N,j}(p)|
\le\frac{1000}{993}\exp\left(b_0m-\frac1{100}mN\right),
\qquad m\le\frac{103}{100}N.
}
\tag{3}
$$

For $N\ge8192$, each right-hand side is at most

$$
\frac{1000}{993}e^{-mN/200}.
\tag{4}
$$

These are bounds on every physical coefficient in a band of $O(N^2)$ width at macroscopic sector size, with all integer $N$ included. The first band reaches unit aspect and the second extends beyond it. No asymptotic conclusion is inferred from finite-rank data.

## Exact contracted block

Retain the complete residual and reverse source

$$
\delta_k(t)=(1-p^k)\left[\frac{1-t^{3k}/p^k}{(1-t^k)^3}-1\right],
\qquad \eta_k=2-p^k-p^{-k},
\tag{5}
$$

and absorb both within-species factors into

$$
F_t(U)=\exp\sum_{k\ge1}\frac{p^k-\delta_k(t)}k
|\operatorname{Tr}U^k|^2.
\tag{6}
$$

Thus each of the two factors $F_t$ is exactly $W_{m,p}M_a$ in the complete Hall–Littlewood trace. In particular, the self contribution has not been discarded or expanded separately.

For $t\ne0$, introduce the surplus-regraded cross sequences

$$
\alpha_k(t)=t^{-k}\delta_k(t),
\qquad
\beta_k(t)=t^k[\delta_k(t)+\eta_k].
\tag{7}
$$

Their definitions extend analytically to $t=0$: $\alpha_k(0)=3(1-p^k)$ and $\beta_k(0)=0$. On the homogeneous symmetric-function space of degree $h$, let $\Psi_\alpha$ be the operation $p_k\mapsto\alpha_kp_k$. Use the ordinary Hermitian Hall scalar product with its orthonormal Schur basis. Let $A_h(t)$ be the matrix of $\Psi_\alpha$ compressed to partitions of degree $h$ and length at most $m$, and define $B_j(t)$ similarly from $\beta$.

The compressed matrices are the coefficients of the actual finite-variable Cauchy kernels. Plethysm is performed in the full homogeneous symmetric-function space and then compressed; it is not applied to an unjustified finite-variable quotient. Since the power-sum basis is orthogonal,

$$
\|A_h(t)\|\le A(t)^h,
\qquad \|B_j(t)\|\le B(t)^j,
\quad
A(t)=\sup_{k\ge1}|\alpha_k(t)|^{1/k},
\quad B(t)=\sup_{k\ge1}|\beta_k(t)|^{1/k}.
\tag{8}
$$

For $h-j=d$, define the rectangular coefficient matrix

$$
C_{h,j}(t)_{\lambda\mu}
=\int_{U(m)}F_t(U)\det(U)^{-N}
s_\lambda(U)s_\mu(U^{-1})\,dU,
\quad |\lambda|=h,\ |\mu|=j,
\quad\ell(\lambda),\ell(\mu)\le m.
\tag{9}
$$

Expanding the two cross kernels in the [complete sector identity](global-fredholm-hl-trace-36.md) and integrating their two sides gives the exact signed formula

$$
\boxed{
t^{-d}G_N^{(m)}(t)
=p^{m^2}\sum_{j\ge0}
\operatorname{Tr}\left[
A_{d+j}(t)C_{d+j,j}(t)B_j(t)C_{d+j,j}(t)^{\mathsf T}
\right].
}
\tag{10}
$$

The transpose is not a Hermitian adjoint. The two coefficient matrices coincide because $F_t(U^{-1})=F_t(U)$ and Haar inversion exchanges the second integral with the first. The net central degree forces $h-j=d$; the circular-ratio factors then cancel. Factoring $t^h$ from the forward block and $t^{-j}$ from the reverse block gives precisely the displayed $t^d$.

For the circle used below, $|t|=1/500$, the identity can be justified on the original circular ratio $\rho=2|t|$. Both cross kernels converge absolutely there. Equivalently, in the surplus grading use central radius $y=1/2$, for which $A(t)y<1$ and $B(t)/y<1$. Each homogeneous block is finite, and the contracted series is absolutely bounded by the estimate below. There is no interchange with an infinite sum over sector size $m$.

## Single-unitary estimate after contraction

For a finite complex matrix $C$, the ordinary operator and Hilbert–Schmidt norms give

$$
|\operatorname{Tr}(ACBC^{\mathsf T})|
\le\|A\|\,\|B\|\,\|C\|_{\mathrm{HS}}^2.
\tag{11}
$$

For each fixed $\mu$ in (9), Bessel's inequality in $L^2(U(m),dU)$ implies

$$
\sum_{\lambda}|C_{h,j}(t)_{\lambda\mu}|^2
\le\int_{U(m)}|F_t(U)|^2|s_\mu(U)|^2,dU.
\tag{12}
$$

The determinant insertion has modulus one. Its charge is already retained by the restriction $h=d+j$; (12) does not erase that restriction. Combining (8), (10), and (12), then applying the ordinary Schur Cauchy identity, yields the central estimate

$$
\boxed{
|t^{-d}G_N^{(m)}(t)|
\le s^{m^2}A(t)^d
\int_{U(m)}|F_t(U)|^2
W_{m,A(t)B(t)}(U)\,dU,
\qquad A(t)B(t)<1,
}
\tag{13}
$$

where $s=|p|$ and, for a real $0\le w<1$,

$$
W_{m,w}(U)=\sum_{j\ge0}w^j
\sum_{\substack{\mu\vdash j\\\ell(\mu)\le m}}|s_\mu(U)|^2
=\prod_{i,j=1}^m(1-wu_i/u_j)^{-1}.
\tag{14}
$$

The terms of (14) are nonnegative, so this last summation is justified by monotone convergence. Equation (13) takes the modulus after the two cross kernels have been contracted against the complex self-weight. It is therefore a different estimate from the modulus integral of the original double-unitary integrand.

To obtain an explicit bound, set

$$
Z_m^{\mathrm{ph}}(p)=\int_{U(m)}|W_{m,p}(U)|^2,dU
=\int_{U(m)}\exp\sum_{k\ge1}\frac{2\Re(p^k)}k
|\operatorname{Tr}U^k|^2,dU.
\tag{15}
$$

Let $D_k(u)$ be the coefficient majorant from [batch 38](global-fredholm-surplus-band-38.md),

$$
D_k(u)=|1-p^k|\left[\frac{1+(u^3/s)^k}{(1-u^k)^3}-1\right].
\tag{16}
$$

Uniformly for $|t|=u$, one has $|\delta_k(t)|\le D_k(u)$. Also $W_{m,w}(U)\le(1-w)^{-m^2}$. Hence (13) gives

$$
|t^{-d}G_N^{(m)}(t)|
\le s^{m^2}A_u^d
\exp\left\{m^2\left[
2\sum_{k\ge1}\frac{D_k(u)}k-\log(1-A_uB_u)
\right]\right\}
Z_m^{\mathrm{ph}}(p),
\tag{17}
$$

for any uniform upper bounds $A_u\ge A(t)$ and $B_u\ge B(t)$ with $A_uB_u<1$.

## Phase-sensitive pressure input

The [projected-norm note, finite pressure theorem](global-fredholm-projected-norm-39.md) proves, for every integer $m\ge1$,

$$
\boxed{
Z_m^{\mathrm{ph}}(p)
\le\exp\left(\frac{241}{250}m^2+\frac{787}{26}m\right).
}
\tag{18}
$$

Its quadratic constant retains the actual phases of $p^k$. The proof uses the negative fourth, fifth, and sixth Fourier coefficients together with constraints on moments of a probability measure. It then converts the moment bound into (18) using a Poisson-smoothed Weyl determinant estimate. Thus (18) is a finite-rank upper bound with an explicit linear cost, not an inference from a large-deviation limit or small-rank computation.

The quadratic cost in (18) is positive. Suppression below follows because it is smaller than the central-charge penalty in (17) at the specified aspect ratios. No claim that this positive model has zero pressure is made.

## All-mode spectral certificate

Take

$$
u=\frac1{500},\qquad A_u=\frac43,
\qquad B_u=\frac43u.
\tag{19}
$$

The new exact rational certificate establishes, for every $k\ge1$ and every $|t|=u$,

$$
|\delta_k(t)|u^{-k}<\left(\frac43\right)^k,
\qquad
|\delta_k(t)+\eta_k|<\left(\frac43\right)^k.
\tag{20}
$$

Thus (19) bounds the two complete block norms. For completeness, the verification separates only finitely many scalar modes, without truncating the actual kernels. Set $s_0=93/100<s$ and $a_k=|1-p^k|$. For $1\le k\le6$, the first inequality in (20) follows by checking

$$
a_k^2\left\{
u^{-k}\left[\frac{1+(u^3/s_0)^k}{(1-u^k)^3}-1\right]
\right\}^2<\left(\frac43\right)^{2k}
$$

with exact rational arithmetic. For the second, use $|\eta_k|\le a_k^2s_0^{-k}$ and a directed rational square-root enclosure for $a_k$.

For $k\ge7$, $a_k\le2$ gives

$$
|\alpha_k(t)|\le
\frac{2[3+(u^2/s_0)^7]}{(1-u^7)^3}
<\left(\frac43\right)^7\le\left(\frac43\right)^k.
\tag{21}
$$

After dividing by $(4/3)^k$, the reverse bound follows from

$$
4\left(\frac{3}{4s_0}\right)^7
+\frac2{(1-u^7)^3}
\left[3\left(\frac{3u}{4}\right)^7
+\left(\frac{3u^3}{4s_0}\right)^7\right]<1.
\tag{22}
$$

A further finite sum through mode 32 with a geometric tail gives

$$
2\sum_{k\ge1}\frac{D_k(u)}k
<0.003250275024<\frac{33}{10000}.
$$

Since $A_uB_u=4/1125$, the elementary bound $-\log(1-w)\le w/(1-w)$ proves

$$
\boxed{
2\sum_{k\ge1}\frac{D_k(u)}k
-\log(1-A_uB_u)<\frac7{1000}.
}
\tag{23}
$$

Every mode of the self and reverse sources is included in (23).

## Physical-surplus extraction

Combine (17)–(19), (23), and the scalar bound $\log s<-3409/50000$ from batch 38. On $|t|=u$,

$$
|t^{-d}G_N^{(m)}(t)|
\le\exp(b_0m)
\left(\frac43\right)^d
\exp\left(\frac{45141}{50000}m^2\right).
\tag{24}
$$

The analytic function $t^{-d}G_N^{(m)}(t)$ has Taylor coefficient $c_{m,N,j}$. Cauchy's estimate and a finite geometric sum imply

$$
\sum_{j=0}^Jr^{d+j}|c_{m,N,j}|
\le\frac1{1-u/r}
\exp(b_0m)
\left(\frac{4r}{3}\right)^d
\left(\frac r u\right)^J
\exp\left(\frac{45141}{50000}m^2\right).
\tag{25}
$$

Here $1/(1-u/r)=1000/993$. The same exact scalar certificate proves

$$
\log\frac{21}{8}>\frac{193}{200},
\qquad
\log\frac{1000}{7}<5.
\tag{26}
$$

For $m\le N$, $J\le d/100$, the exponent in (25), apart from $b_0m$, is at most

$$
d\left[-\frac{193}{200}+\frac{45141}{50000}+\frac5{100}\right]
=-\frac{609}{50000}d<-\frac3{250}d,
\tag{27}
$$

proving (2). For $m\le103N/100$ and $J\le d/200$, it is at most

$$
d\left[-\frac{193}{200}
+\frac{103}{100}\frac{45141}{50000}+\frac5{200}\right]
=-\frac{50477}{5000000}d<-\frac1{100}d,
\tag{28}
$$

proving (3). Finally, $b_0<N/200$ for $N\ge8192$, which gives (4) without omitting any large-$N$ subsequence.

## Further removed region of the signed polynomial

Let $W_N$ be the region already removed from $H_N$ in [batch 38](global-fredholm-surplus-band-38.md). The genuinely new part controlled here can be chosen as

$$
\begin{aligned}
V_N(x)={}&
\sum_{m=\lfloor N/2\rfloor+1}^{\lfloor3N/4\rfloor}
\sum_{j=\lfloor mN/200\rfloor+1}^{\lfloor mN/100\rfloor}
c_{m,N,j}(p)x^{mN+j}\\
&+\sum_{m=\lfloor3N/4\rfloor+1}^{N}
\sum_{j=0}^{\lfloor mN/100\rfloor}
c_{m,N,j}(p)x^{mN+j}\\
&+\sum_{m=N+1}^{\lfloor103N/100\rfloor}
\sum_{j=0}^{\lfloor mN/200\rfloor}
c_{m,N,j}(p)x^{mN+j}.
\end{aligned}
\tag{29}
$$

All displayed degrees lie below the reconstruction cutoff $24N^2$. These sums are disjoint from the previously removed region and are actual terms of the remaining signed polynomial. For every integer $N\ge8192$, (4) and $m>N/2$ give

$$
\boxed{
\sup_{|x|\le2/7}|V_N(x)|
\le\frac{1000}{993}
\frac{e^{-N^2/400}}{1-e^{-N/200}}.
}
\tag{30}
$$

Thus $H_N-W_N$ can be replaced by $H_N-W_N-V_N$ at an additional exponentially small absolute error. The control now reaches positive physical surplus on both sides of unit sector aspect. Higher surplus and the larger remaining aspects still require further signed control.

## Scope and next obstruction

The crucial order is: form the exact degree block, contract both unitary sides against $F_t$, and then apply the matrix norm. Taking the pointwise modulus of the original double-unitary integrand would not yield (13). In particular, the reference cost here is the phase-sensitive single-unitary pressure (18), rather than the known divergent double-unitary modulus envelope.

The estimates still discard cancellation between different reverse degrees $j$ after contraction, and bound the self perturbation by its modulus at the small auxiliary circle. For physical-surplus fractions outside (2)–(3), the Cauchy penalty can exceed the available margin. No bound on the complete remainder $H_N-W_N-V_N$, ordinary infinite-sector summability, nonvanishing statement, or microcanonical coefficient-window equality is asserted.

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/global_fredholm_signed_contraction_39.py
```

The [script](global_fredholm_signed_contraction_39.py) verifies all mode bounds in (20)–(23) and the rational margins in (26)–(28), using exact rational arithmetic and directed square-root enclosures. Its [output](global-fredholm-signed-contraction-39.json) records the margins. The separately proved finite pressure input (18) and its own certificate are in [the projected-norm note](global-fredholm-projected-norm-39.md). The block contraction (10)–(14) is proved above and is not inferred from numerical rank tests.
