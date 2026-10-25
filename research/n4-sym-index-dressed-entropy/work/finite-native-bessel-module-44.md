# A finite Bessel differential module for every balanced native jet

Date: 2026-10-25. Batch 44. The exploration entry was reread in full. Every balanced polynomial insertion of degree at most $D$ on $U(N)$ has a first-mode probe in an explicit $(N+1)$-component Bessel differential system. The dimension of this system is independent of $D$; the insertion appears in rational output coefficients whose degrees are bounded below. Consequently the actual native density or bath jet admits a scalar linear differential equation of order at most $N+1$. For the normalized complete bath jet, the existing $L^1$ nome approximation transfers to the first-mode probe and gives an exponentially accurate finite operator on the macroscopic physical-ray interval $0\le t\le N^2$. The entire physical Laplace ray can also be applied exactly to the finite insertion. No smallness estimate for the resulting signed operator value is claimed.

## Balanced polynomial insertion

Let $P(U)$ have a finite expansion

$$
P(U)=\sum_{d=0}^{D}
\sum_{\substack{\lambda,\mu\vdash d\\\ell(\lambda),\ell(\mu)\le N}}
w_{\lambda\mu}\,s_\lambda(U)s_\mu(U^{-1}),
\qquad w_{\lambda\mu}\in\mathbb C.
\tag{1}
$$

No positivity or Hermitian symmetry of the coefficient matrix is assumed. In particular, all complex signs of an actual physical jet remain in (1).

This form includes both native jets

$$
\left(T_D\left[C(p)\exp\sum_{k\ge1}\frac{f_k(p)}k
|\operatorname{Tr}U^k|^2\right]\right)(p_*),
$$

$$
\left(T_D\left[C(p)\exp\sum_{k\ge2}\frac{f_k(p)}k
|\operatorname{Tr}U^k|^2\right]\right)(p_*),
\tag{2}
$$

with the normalization inside the truncation. Indeed, $f_k(p)=O(p^k)$ on the native curve. Any term through nome degree $D$ has balanced power-sum degree at most $D$ in each species, and Frobenius expansion gives (1). The scalar factor $C(p)$ does not increase that degree.

Define the entire probe

$$
H_P(\zeta)=\int_{U(N)}P(U)
I_0\!\left(2\sqrt\zeta\,|\operatorname{Tr}U|\right)dU.
\tag{3}
$$

Central rotation invariance of (1) gives, for arbitrary $a,b\in\mathbb C$ with $ab=\zeta$,

$$
H_P(\zeta)=\int_{U(N)}P(U)
e^{a\operatorname{Tr}U+b\operatorname{Tr}U^{-1}}\,dU.
\tag{4}
$$

Both expressions extend regularly to $a=0$ or $b=0$ by their power series.

## Exact Schur minor

Pad every partition with zeros to length $N$, and put

$$
k_{ij}=\lambda_i-\mu_j-i+j.
$$

Weyl integration, cancellation of the two alternant denominators, and the determinant integration formula give

$$
\int s_\lambda(U)s_\mu(U^{-1})
e^{a\operatorname{Tr}U+b\operatorname{Tr}U^{-1}}dU
=\det_{1\le i,j\le N}
\left[(b/a)^{k_{ij}/2}I_{k_{ij}}(2\sqrt{ab})\right].
\tag{5}
$$

The one-variable entry is the constant term of
$z^{k_{ij}}e^{az+b/z}$. The phase factor in (5) splits into a row factor and a column factor. Their product is $(b/a)^{(|\lambda|-|\mu|)/2}=1$ for the balanced pairs in (1). Therefore

$$
\boxed{
H_P(\zeta)=\sum_{d,\lambda,\mu}
w_{\lambda\mu}\,
\det_{1\le i,j\le N}
\left[I_{\lambda_i-\mu_j-i+j}(2\sqrt\zeta)\right].
}
\tag{6}
$$

There is no extra factorial: Haar measure has mass one, and at $\zeta=0$ the minor is $\delta_{\lambda\mu}$. The apparent square roots in (5)–(6) are harmless. Every determinant is an even entire function of $2\sqrt\zeta$ because its balanced index sum is zero in each permutation term.

## Laurent degree and the common module

Set $z=2\sqrt\zeta$. The integer Bessel identities

$$
I_{-k}(z)=I_k(z),\qquad
I_{k+1}(z)=I_{k-1}(z)-\frac{2k}{z}I_k(z)
\tag{7}
$$

express every entry in (6) as

$$
I_k(z)=A_k(z^{-1})I_0(z)+B_k(z^{-1})I_1(z),
\tag{8}
$$

where $A_k,B_k$ are polynomials of degree at most $|k|$. The recurrence starts from $(A_0,B_0)=(1,0)$ and $(A_1,B_1)=(0,1)$, so it is an explicit finite construction.

For any permutation $\pi$ and any pair of degree $d$,

$$
\sum_{i=1}^N|\lambda_i-\mu_{\pi(i)}-i+\pi(i)|
\le2d+\sum_i|i-\pi(i)|
\le2d+\left\lfloor\frac{N^2}{2}\right\rfloor.
\tag{9}
$$

The last maximum follows by pairing the smallest and largest positions; equivalently, the sum of positive displacements is at most $\max_k k(N-k)=\lfloor N^2/4\rfloor$.

Define

$$
M=D+\left\lfloor\frac{N^2}{4}\right\rfloor,
\qquad P_0=\left\lfloor\frac N2\right\rfloor.
\tag{10}
$$

Equations (8)–(9) give

$$
H_P(z^2/4)=\sum_{j=0}^{N}q_j(z^{-1})I_0(z)^{N-j}I_1(z)^j,
\qquad\deg q_j\le2M.
\tag{11}
$$

Parity is also retained: only powers $z^{-\ell}$ with $\ell\equiv j\pmod2$ occur in $q_j$. This follows directly from (7) and $\sum_i k_{i,\pi(i)}=0$.

Use the entire functions

$$
a(\zeta)=I_0(2\sqrt\zeta),\qquad
b(\zeta)=\frac{I_1(2\sqrt\zeta)}{\sqrt\zeta},
\qquad b(0)=1,
$$

$$
V_j(\zeta)=a(\zeta)^{N-j}b(\zeta)^j,
\qquad0\le j\le N.
$$

Then (11) becomes the rational output formula

$$
\boxed{
H_P(\zeta)=\sum_{j=0}^{N}r_j(\zeta)V_j(\zeta),
\qquad
\zeta^M r_j(\zeta)\in\mathbb C[\zeta],
\quad
\deg(\zeta^M r_j)\le M+P_0.
}
\tag{12}
$$

To see both degree bounds, a term $z^{-\ell}I_1(z)^j$ becomes a constant times $\zeta^{(j-\ell)/2}b(\zeta)^j$. Its exponent lies between $-M$ and $P_0$. The coefficients in (12) are not bounded in modulus by this statement; the point is the exact finite operator and its explicit degree.

## First-order system and scalar order bound

The two base functions obey

$$
a'=b,\qquad b'=\frac{a-b}{\zeta}.
$$

Consequently the common $(N+1)$-component system is

$$
\boxed{
V_j'=(N-j)V_{j+1}
+\frac j\zeta(V_{j-1}-V_j),
\qquad0\le j\le N,
}
\tag{13}
$$

with the out-of-range terms omitted. Its apparent singularity at the origin is resolved by the entire Bessel solution; all $V_j(0)=1$.

Write (13) as $V'=A(\zeta)V$ and let $\mathbf r=(r_0(\zeta),\ldots,r_N(\zeta))$ denote the output row in (12). Define rows recursively by

$$
\mathfrak r_0=\mathbf r,\qquad
\mathfrak r_{k+1}=\mathfrak r_k'+\mathfrak r_kA.
\tag{14}
$$

Then $H_P^{(k)}=\mathfrak r_kV$. Among the $N+2$ rows with $0\le k\le N+1$ there is a rational linear dependence. Therefore

$$
\boxed{
H_P\text{ satisfies a nonzero scalar linear ODE of order at most }N+1.
}
\tag{15}
$$

An explicit polynomial-coefficient degree bound is also available. Put $n=N+1$. Every entry of $\mathfrak r_k$ has Laurent exponents between $-M-k$ and $P_0$. Multiplying all rows $0\le k\le n$ by $\zeta^{M+n}$ gives polynomial entries of degree at most $M+n+P_0$. Cofactors of a maximal independent set of rows then construct an equation whose polynomial coefficients have degree at most

$$
\boxed{
(N+1)\left(D+\left\lfloor\frac{N^2}{4}\right\rfloor
+N+1+\left\lfloor\frac N2\right\rfloor\right).
}
\tag{16}
$$

If the row rank is smaller than $N+1$, the same construction uses smaller minors and yields a lower-order equation. Thus (15)–(16) do not require linear independence of all the displayed Bessel monomials.

## Exact complete Laplace application

For any fixed $g\ne0$ and ray with $\Re(e^{i\phi}/g)>0$, the finite insertion has the exact signed transform

$$
\boxed{
\int_{U(N)}P(U)e^{g|\operatorname{Tr}U|^2}dU
=\frac{e^{i\phi}}g\int_0^\infty
e^{-e^{i\phi}t/g}H_P(e^{i\phi}t)\,dt.
}
\tag{17}
$$

At fixed rank, $P$ is bounded on the compact group and $H_P$ has at most polynomial times $e^{O(N\sqrt{|\zeta|})}$ growth. Hence the complete ray is absolutely integrable, and the elementary Bessel-Laplace identity proves (17). For the normalized bath polynomial in (2), the left side is precisely the first-mode-resummed finite bath jet. No residual auxiliary tail is introduced in (17).

The Laurent terms in (12) must not be integrated separately through the origin without preserving their cancellation. An exact finite regularization is available. Write $r_j(\zeta)=\sum_{\ell=-M}^{P_0}c_{j\ell}\zeta^\ell$. Replace each negative-power term $\zeta^{-k}V_j(\zeta)$ by

$$
\frac{V_j(\zeta)-T_{k-1}V_j(\zeta)}{\zeta^k},
\qquad k\ge1,
\tag{18}
$$

where $T_{k-1}$ is the Taylor polynomial in $\zeta$, and leave nonnegative powers unchanged. The removed principal parts sum to zero because $H_P$ is entire. Each replacement is entire and individually Laplace-integrable on the ray in (17), so (18) permits a fully finite termwise application when needed.

## Approximation scale and normalization of the probe

Let $D=348N^2$ and let $P$ be the normalized bath polynomial in (2). The $L^1$ Cauchy proof of [batch 43](marked-corridor-trace-contraction-43.md) applies to this bath density with the same bound

$$
\varepsilon_N=41e^{64+64N-7N^2/10}.
$$

Indeed, setting the first-mode coefficient to zero can only decrease the two positive-part source sums used in that circle estimate, while $C(p)$ is unchanged. With $C_*=C(p_*)$ and $B_N$ the complete physical bath transform,

$$
\boxed{
|H_P(\zeta)-C_*B_N(\zeta)|
\le\varepsilon_N e^{2N|\Re\sqrt\zeta|}.
}
\tag{19}
$$

This follows from $|I_0(2\sqrt\zeta\,|\operatorname{Tr}U|)|\le e^{2N|\Re\sqrt\zeta|}$ and the density difference in $L^1$. Thus on $|\zeta|\le A$ the bound is $e^{2N\sqrt A}\varepsilon_N$. The rank-independent factor $e^{2\sqrt A}$ applies instead to the normalized microprobe $H_P(\zeta/N^2)$, whose trace is divided by $N$.

For the physical ray $\phi=5\pi/6$ and $0\le t\le N^2$,

$$
2|\Re\sqrt{te^{i\phi}}|
=\sqrt{2-\sqrt3}\,\sqrt t<\frac{13}{25}\sqrt t.
$$

Consequently the actual finite operator obeys the macroscopic-interval approximation

$$
\boxed{
\sup_{0\le t\le N^2}
|H_P(te^{i\phi})-C_*B_N(te^{i\phi})|
\le41e^{64+64N-9N^2/50}.
}
\tag{20}
$$

Unlike the earlier linear Gaussian core, the right side compares the full signed bath transform with a finite non-Gaussian operator on an interval proportional to $N^2$. It does not assert that the finite operator itself is close to the stable Gaussian expression there. Equation (17) separately provides its exact complete-ray value; a physical error estimate for that fully resummed observable requires the corresponding mixed-density Cauchy bound.

The [rank-two obstruction](first-mode-scalar-closure-obstruction-44.md) concerns the untruncated complete bath and is consistent with (15). As $D$ grows, the rational output degrees in (12) and the scalar equation coefficients in (16) grow. No fixed rational-coefficient equation is obtained for the complete-source limit. Likewise, the small dimension of (13) does not bound the output coefficients or resolve their cancellations. The present result supplies an exact finite operator with a controlled physical approximation scale, while a signed value estimate remains necessary for the intermediate trace region and the finite corridor.
