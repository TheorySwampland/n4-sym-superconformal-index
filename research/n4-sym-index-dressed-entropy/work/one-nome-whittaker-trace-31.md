# Full one-nome Whittaker trace and first rank defect

Date: 2026-10-23. The complete physical source has an exact graded trace over the stable $q$-Whittaker space. Its first finite-rank defect is an explicit signed coefficient of a convergent Pochhammer quotient and decays as $N^2x^N$. This concerns the first auxiliary source degree, not the entire physical value. The complex Whittaker operator, combining the partition-length cutoff with a bottom-part norm factor, remains the obstruction to a full confinement theorem. The symbolic author certificate below passes; the deductions await separate review.

## Exact reference

Use $L=50$, $p=e^{2\pi i\omega}$, $q=p^{50}$ and $x=i e^{-\theta}$, with $x^3=pq$. Put

$$
f_m=-\frac{p^m}{1-p^m}+\frac{h_m}{1-p^m},\qquad
h_m=\frac{3x^m-3x^{2m}-q^m(1-p^m)}{1-q^m}.
\tag{1}
$$

Let $\mathcal T_{N,p}$ be the normalized finite $(p,0)$ Whittaker functional in [the Gram-compression note](ward-native-gram-compression.md). Its vacuum mass is one; equivalently the pure-vector SU$(N)$ index is exactly one. Introduce an auxiliary activity $s$ by replacing $h_m$ with $s^m h_m$, and define

$$
C(s)=\exp\left[-\sum_{m\ge1}\frac{s^mh_m}{m(1-p^m)}\right].
$$

The full physical index occurs at $s=1$ in

$$
I_N(s)=C(s)\,\mathcal T_{N,p}
\left(\exp\sum_{m\ge1}\frac{s^mh_m}{m(1-p^m)}p_m(Z)p_m(Z^{-1})\right).
\tag{2}
$$

The normalization follows by factoring the complete pure-vector contribution before the remaining source is expanded. Activity $s$ is an auxiliary deformation; it is not claimed to preserve the original balancing condition away from $s=1$.

## Graded trace

On stable symmetric functions use

$$
\langle p_\nu,p_\mu\rangle_p
=\delta_{\nu\mu}z_\nu\prod_{m\in\nu}(1-p^m).
$$

Let $P_\lambda(\cdot;p,0)$ be the monic Whittaker basis. Its stable squared norm is $\prod_{i\ge1}(p;p)_{\lambda_i-\lambda_{i+1}}$. The normalized finite norm drops the last factor $(p;p)_{\lambda_N}$ when $\ell(\lambda)\le N$, as recorded in the cited Gram note. Define

$$
D_NP_\lambda=
\begin{cases}
(p;p)_{\lambda_N}^{-1}P_\lambda,&\ell(\lambda)\le N,\\
0,&\ell(\lambda)>N,
\end{cases}
\qquad
H_hp_\nu=h_\nu p_\nu,\quad h_\nu=\prod_{m\in\nu}h_m.
\tag{3}
$$

Thus $D_N$ is the partition-length projection followed by a diagonal norm correction. It is not idempotent: partitions with $\lambda_N>0$ have the extra eigenvalue $(p;p)_{\lambda_N}^{-1}$. The term finite rank here refers to the $N$ gauge variables; its range over all source degrees is infinite-dimensional.

Then the exact identity is

$$
\boxed{I_N(s)=C(s)\sum_{d\ge0}s^d
\operatorname{Tr}_{\Lambda_d}(D_NH_h).}
\tag{4}
$$

It follows directly by expanding (2) in power sums and using the finite norm. At each degree it is a finite-dimensional trace. For fixed rank, its power-sum expansion converges absolutely wherever the source series in (2) converges absolutely on the compact gauge torus. No rank-uniform operator norm is implicit in (4).

The stable expression is

$$
I_\infty(s)=C(s)\prod_{m\ge1}(1-s^mh_m)^{-1}.
\tag{5}
$$

The [source-contraction certificate](one-nome-source-contraction-31.md) proves that $H_h$ has a convergent weighted diagonal trace norm at the physical target, with degree weight $7/6$ and bound $300$. But $D_N$ is diagonal in a different, complex Whittaker basis. Its bounded eigenvalues alone do not supply the needed norm estimate in the positive power-sum Hilbert space.

Equation (2) also equals the complex-time Coxeter heat evaluation established in [the heat-source note](ward-native-coxeter-heat-source-30.md), with time $-\log p$. This keeps the signed reference cancellation intact.

## First defect

One has $D_N=1$ in every degree $d<N$. In degree $N$, only the column $\lambda=(1^N)$ differs. Since $P_{(1^N)}=e_N$, its stable squared norm is $1-p$, and its eigenvalue correction is $p/(1-p)$. The power-sum expansion of $e_N$ gives

$$
\langle e_N,H_he_N\rangle_p
=[z^N]E(z),\qquad
E(z)=\exp\sum_{m\ge1}\frac{(1-p^m)h_m}{m}z^m.
$$

Therefore

$$
\boxed{[s^N]\bigl(I_N(s)-I_\infty(s)\bigr)
=\frac{p}{(1-p)^2}[z^N]E(z).}
\tag{6}
$$

The Cartan factor $C(s)$ has constant term one and cannot alter this first nonzero difference. Substitution of the complete source (1) yields

$$
E(z)=\frac{(pxz;q)_\infty^3(x^2z;q)_\infty^3(qz;q)_\infty(p^2qz;q)_\infty}
{(xz;q)_\infty^3(px^2z;q)_\infty^3(pqz;q)_\infty^2}.
\tag{7}
$$

For every $\theta>0$ on this slice, its unique nearest pole is $z=x^{-1}$, of order three. Indeed, the other denominator factors have first arguments with moduli $|xq|$, $|px^2|$, and $|pq|=|x|^3$, all strictly smaller than $|x|$; all numerator factors are nonzero there. Write $E(z)=(1-xz)^{-3}A(z)$. Then

$$
A(x^{-1})=
\frac{(p;q)_\infty^3(x;q)_\infty^3(x^2/p;q)_\infty(px^2;q)_\infty}
{(q;q)_\infty^3(px;q)_\infty^3(x^2;q)_\infty^2}\ne0.
\tag{8}
$$

Expanding the analytic factor around the nearest pole gives the signed asymptotic

$$
\boxed{[s^N](I_N-I_\infty)
=\frac{pA(x^{-1})}{2(1-p)^2}\,N^2x^N\,[1+O(N^{-1})].}
\tag{9}
$$

The complete complex phase is present in (8)–(9). In particular its exponential modulus rate on the rank scale is $\log|x|=-\theta$.

This is not an asymptotic for $I_N(1)-I_\infty(1)$. All source degrees above $N$ remain in (4); degrees proportional to $N^2$ could invalidate any inference from the first correction alone.

## Remaining estimate

Fix the positive diagonal power-sum Hilbert norm $\|p_\nu\|_+^2=z_\nu\prod_{m\in\nu}|1-p^m|$. The [source-contraction note](one-nome-source-contraction-31.md) supplies the weighted trace norm of $H_h$ in this norm. If constants $C_0$ and $1\le\kappa<7/6$ existed such that

$$
\|D_N|_{\Lambda_d}\|_+\le C_0\kappa^d
\qquad\text{for every }N,d,
\tag{10}
$$

then at $\theta=1.3$ equations (4)–(5) would give

$$
|I_N(1)-I_\infty(1)|
\le300|C(1)|(C_0+1)(6\kappa/7)^N.
\tag{11}
$$

The stable value $I_\infty(1)$ is nonzero because $C(1)\ne0$, $|h_m|<1$, and $\sum_m|h_m|<\infty$. Thus (10) would imply confinement at the target. At $\theta=2$, the same argument uses $160$ and $5\kappa/12$, allowing $\kappa<12/5$. No such uniform bound for $D_N$ is proved here; this is the next analytic target.

This trace evaluates the complete gauge integral without choosing a Bethe residue prescription. The complementary [Hesse classification](one-nome-hesse-classification-31.md) restricts the regular reduced Bethe root set but leaves its shift and component periods unresolved. Neither representation currently supplies the missing full signed cancellation estimate.

## Author certificate

Run [the symbolic certificate](one-nome-whittaker-trace-31.py) with

```sh
uv run --with sympy python research/n4-sym-index-dressed-entropy/work/one-nome-whittaker-trace-31.py
```

Its exact assertions check the complete source subtraction modulo $x^3=pq$, the all-mode logarithmic coefficient of (7), the all-degree column norm generating function, and the normalization of (6) against direct rank-one and rank-two calculations. The nearest-pole argument is given above. The certificate does not test or claim the unresolved estimate (10).
