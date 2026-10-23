# Finite-variable Whittaker Gram and degree damping

Date: 2026-10-23. An exact affine determinant certifies $(6/7)^{140}\|D_4|_{\Lambda_{140}}\|_+>4.2577\times10^{11}$ at the target $\theta=1.3$. It evaluates a coherent-vector lower bound with bounded memory and retains the actual Whittaker bottom-part factor. A separate exact finite-variable Gram reduction supplies full numerical norms at ranks three and four, including a rank-three weighted sample near $1.67\times10^8$. These finite-rank values constrain a possible uniform constant; they do not decide whether a degree-weighted bound uniform in rank exists.

The entry was reread in full. The operator and positive metric are those of [the complete one-nome trace](one-nome-whittaker-trace-31.md):

$$
p=\exp\left(-\frac{3.9}{51}-\frac{5\pi i}{102}\right),\qquad
g_m=|1-p^m|,\qquad
\|p_\nu\|_+^2=z_\nu\prod_{m\in\nu}g_m,
$$

$$
D_NP_\lambda=
\begin{cases}
(p;p)_{\lambda_N}^{-1}P_\lambda,&\ell(\lambda)\le N,\\
0,&\ell(\lambda)>N.
\end{cases}
\tag{1}
$$

## Exact finite matrix

At degree $d$, let $\mathcal P_N(d)$ be the partitions of $d$ padded to $N$ parts. Let $E$ evaluate the positive orthonormal stable power sums into the finite monomial basis indexed by $\mathcal P_N(d)$. All coefficients of $E$ are real. Put $G=EE^T$, and let $B$ be the normalized finite Whittaker bilinear Gram in that monomial basis. As in [the rank-two reduction](whittaker-rank-two-gram-32.md),

$$
D_N=J^{-1}E^TBE,\qquad
J_{\nu\nu}=\prod_{m\in\nu}\frac{1-p^m}{g_m}.
$$

The matrix $J$ is unitary in the positive norm. If $G=LL^T$ is the real Cholesky factorization, then

$$
\boxed{\|D_N|_{\Lambda_d}\|_+=\|L^TBL\|_2.}
\tag{2}
$$

Its dimension is $|\mathcal P_N(d)|$, rather than the number of all partitions of $d$. No source-degree or partition-length approximation is made inside this degree block. In particular, the finite Whittaker normalization in $B$ retains the bottom-part factor in (1).

## Positive Gram by polynomial convolution

Define

$$
A(t)=\exp\sum_{m\ge1}\frac{t^m}{m g_m}
=\sum_{n\ge0}a_nt^n,
\qquad
na_n=\sum_{m=1}^n\frac{a_{n-m}}{g_m}.
$$

The positive Cauchy kernel on $N$ variables is $\prod_{i,j=1}^N A(X_iY_j)$. For

$$
F_n(Y)=\sum_{k_1+\cdots+k_N=n}
\left(\prod_{j=1}^N a_{k_j}\right)Y_1^{k_1}\cdots Y_N^{k_N},
$$

coefficient extraction gives

$$
\boxed{G_{\lambda\mu}=[Y^\mu]\prod_{i=1}^N F_{\lambda_i}(Y).}
\tag{3}
$$

This is an exact finite expression. Set $Y_N=1$ and substitute $Y_j=u^{(d+1)^{j-1}}$ for $j<N$. Every individual exponent in the final product is at most $d$, so base-$d+1$ encoding introduces no coefficient collisions. Ordinary univariate polynomial multiplication therefore computes each entire Gram row.

The main implementation uses Arb polynomial multiplication at 15 guard digits above the requested precision, followed by high-precision real Cholesky and complex matrix multiplication. A separate exact-integer version and a conditioning-independent fixed-form congruence bound are developed in the [positive Gram transfer note](whittaker-positive-gram-transfer-33.md) and its [implementation](whittaker-positive-gram-transfer-33.py). Both use (3); neither forms the stable Whittaker basis.

## Finite Whittaker Gram

For an integer vector $m$ with $\sum_i m_i=0$, let $w_m$ denote the Fourier coefficient of the normalized density

$$
\frac{(p;p)_\infty^{N-1}}{N!}
\prod_{i\ne j}(Z_i/Z_j;p)_\infty.
$$

The [affine denominator derivation](whittaker-affine-fourier-33.md) proves a finite formula. Enumerate permutations $a$ of $(0,\ldots,N-1)$ and set $b_i=(a_i-m_i)\bmod N$. Retain terms only when the residues $b_i$ are distinct. Then

$$
\boxed{
w_m=\frac1{N!}\sum_a
\operatorname{sgn}(a)\operatorname{sgn}(b)
p^{(\|m\|^2-2m\cdot a)/(2N)}.
}
\tag{4}
$$

Every retained exponent is a nonnegative integer. Thus at most $N!$ powers of $p$ replace an infinite product. If $\mathcal O_\lambda$ is the set of distinct coordinate permutations of $\lambda$, symmetry gives

$$
\boxed{
B_{\lambda\mu}=|\mathcal O_\lambda|
\sum_{\beta\in\mathcal O_\mu}w_{\lambda-\beta}.
}
\tag{5}
$$

The code caches $w_m$ by the sorted vector $m$. The independent affine note includes exact product certificates and an alternative Schur formula that cancels the permutation sums before coefficient extraction.

## Degree-damped sample

The [finite Gram implementation](whittaker-finite-gram-33.py) uses 70 decimal digits before the final double-precision singular value calculation. The [rank-three data](whittaker-finite-gram-rank-three-high-33.json) and [rank-four data](whittaker-finite-gram-rank-four-high-33.json) give:

| Rank $N$ | Degree $d$ | Matrix dimension | $\|D_N|_{\Lambda_d}\|_+$ | $(6/7)^d\|D_N|_{\Lambda_d}\|_+$ |
| --- | --- | --- | --- | --- |
| 3 | 40 | 154 | $4.40938\times10^7$ | $9.25776\times10^4$ |
| 3 | 50 | 234 | $2.47699\times10^9$ | $1.11323\times10^6$ |
| 3 | 60 | 331 | $8.43605\times10^{10}$ | $8.11581\times10^6$ |
| 3 | 80 | 574 | $2.04596\times10^{13}$ | $9.01892\times10^7$ |
| 3 | 100 | 884 | $8.26273\times10^{14}$ | $1.66895\times10^8$ |
| 4 | 18 | 84 | $550.807538$ | $34.3524457$ |
| 4 | 24 | 169 | $5327.62685$ | $131.768271$ |
| 4 | 30 | 297 | $61179.9003$ | $600.074367$ |
| 4 | 36 | 478 | $797984.446$ | $3103.91628$ |
| 4 | 42 | 720 | $11241429.8$ | $17340.2914$ |

The largest full matrix here, rank three at degree $100$, took approximately $223$ seconds and a measured peak RSS of $1.60$ GB. Rank four at degree $42$ took $175$ seconds and $1.17$ GB. Cholesky dominates the high-degree rank-three cost; polynomial convolution becomes a larger part of the rank-four cost. The number of finite-variable partitions still grows rapidly with rank, so this algorithm is not a large-rank proof method.

For real $p\in(0,1)$ the expected norm is exactly $(p;p)_{\lfloor d/N\rfloor}^{-1}$. The [rank-three benchmark](whittaker-finite-gram-real-three-33.json) at $p=1/2,d=18$ and [rank-four benchmark](whittaker-finite-gram-real-four-33.json) at $p=1/2,d=16$ agree within $1.3\times10^{-16}$. Repeating the complex rank-four degree-$30$ calculation at [100 decimal digits](whittaker-finite-gram-four-precision-33.json) gives the same displayed norm as the 70-digit computation.

## Rayleigh lower probe

The exact reduction also permits lower probes without Cholesky. For any nonzero vector $x$ in the finite monomial coefficient space, choose the stable vector $E^Tx$. Its norm ratio gives

$$
\boxed{
\|D_N|_{\Lambda_d}\|_+^2
\ge\frac{(BGx)^*G(BGx)}{x^*Gx}.
}
\tag{6}
$$

The operator $\overline B G B G$ is similar to $(L^TBL)^*(L^TBL)$ and is self-adjoint in the $G$ metric. Power iteration therefore supplies useful test vectors for (6). Each exact-arithmetic quotient is a valid lower bound regardless of convergence; observed convergence alone supplies no upper bound.

The [Rayleigh implementation](whittaker-damped-rayleigh-33.py) evaluates these quotients in high precision, selecting a new midpoint test vector after every step to avoid propagation of interval widths through the nonnormal similarity. Its output is a numerical lower probe, not a certified enclosure. At rank three and degree $60$ it reproduces the full singular-value norm within the displayed double precision after nine iterations.

The [higher-degree rank-three probes](whittaker-damped-rayleigh-three-33.json) give:

| Degree $d$ | Dimension | Rayleigh norm probe | Damped probe | Iteration count |
| --- | --- | --- | --- | --- |
| 60 | 331 | $8.43605\times10^{10}$ | $8.11581\times10^6$ | 9 |
| 120 | 1261 | $9.01283\times10^{15}$ | $8.34154\times10^7$ | 9 |
| 140 | 1704 | $4.03265\times10^{16}$ | $1.71017\times10^7$ | 10 |

The degree-$140$ probe took $117$ seconds and the process peak RSS was $2.17$ GB. The fall in the converged damped probes after degree $100$ is evidence of a peak on this degree scale, not a certified global maximum: lower probes at larger degrees do not give upper bounds there. The sampled rank-three peak scale near $d=100$ compared with the rank-two maximum at $d=43$ is compatible with $d$ of order $N^2$, but two ranks do not establish a scaling law. The rank-four sample does not reach its apparent peak. Further finite-rank sampling cannot establish or refute a bound uniform in $N$ without an additional analytic argument.

## Coherent certificate

The [coherent-vector construction](whittaker-positive-gram-transfer-33.md) removes both finite Gram matrices for a lower bound. Let $q_d$ be the degree-$d$ stable reproducing-kernel vector at $X=(1,\ldots,1)$. Its squared positive norm and its finite evaluation are

$$
h_d=[t^d]A(t)^{N^2},\qquad
P_d(U)=[t^d]\prod_{i=1}^N A(tU_i)^N.
$$

The finite bilinear form gives

$$
\boxed{
\|D_N|_{\Lambda_d}\|_+
\ge\frac{|\mathcal T_{N,p}(P_d(U)P_d(U^{-1}))|}{h_d}.
}
\tag{7}
$$

This retains all coherent power-sum modes and the actual finite Whittaker normalization. The numerator is computed by exact integer polynomial autocorrelation and the finite Fourier formula (4), followed by Arb evaluation. Rounded scalar coefficients are checked by recovering their exact logarithmic coefficients. A proved fixed-form congruence bound transfers the result to the specified target metric, without assuming that an approximate Gram is well conditioned.

A further affine determinant removes the dense autocorrelation grid. Put $c_a=[t^a]A(t)^N$ and, for $i,j=0,\ldots,N-1$, define

$$
Q_{ij}(t,s)=
\sum_{\substack{0\le a,b\le d\\b-a\equiv j-i\pmod N}}
c_ac_b\,p^{N k(k-1)/2+jk}\,t^as^b,
\qquad k=\frac{b-a-j+i}{N}.
$$

The [affine derivation and determinant implementation](whittaker-positive-gram-transfer-33.md) give

$$
\boxed{
\mathcal T_{N,p}(P_d(U)P_d(U^{-1}))
=[t^ds^d]\det Q(t,s).
}
\tag{8}
$$

The nome exponents are nonnegative integers, and equal final source degrees impose zero affine-lattice charge automatically. The cutoffs $a,b\le d$ are exact. The [implementation](whittaker-coherent-determinant-33.py) uses an equivalent charge-variable encoding and a column-subset determinant recurrence, with $O(d^2)$ polynomial storage per subset. It evaluates the scalar coherent test moment while preserving every complex phase. Small-rank results agree with the independent integer-autocorrelation calculation.

The [certified rank-three autocorrelation output](whittaker-coherent-evaluation-rank-three-33.json) and [rank-four determinant output](whittaker-coherent-determinant-rank-four-33.json) prove the following downward-rounded bounds:

| Rank $N$ | Degree $d$ | Certified lower bound on $(6/7)^d\|D_N|_{\Lambda_d}\|_+$ |
| --- | --- | --- |
| 3 | 80 | $17{,}512{,}915$ |
| 3 | 100 | $58{,}462{,}087$ |
| 3 | 120 | $39{,}164{,}577$ |
| 4 | 140 | $425{,}778{,}921{,}736$ |

These are rigorous lower bounds, in contrast to the full matrix norms and iterative probes reported above. The rank-four result also proves $\|D_4|_{\Lambda_{140}}\|_+>1.0040\times10^{21}$. It used 112-bit dyadic scalar coefficients, 768-bit Arb evaluation, exact finite determinant cutoffs, and the proved fixed-form congruence correction. Runtime was $115.3$ seconds, with peak RSS $1.187$ GB. This single degree does not locate the rank-four weighted peak.

The rank-three degree-$120$ autocorrelation calculation took approximately $0.31$ seconds. Its dense encoding has a memory cost growing as $d^{N-1}$; the determinant supplies the bounded-memory route to higher-rank coherent tests.

## Consequence and limitation

Any bound $\|D_N|_{\Lambda_d}\|_+\le C_0\kappa^d$ with $\kappa\le7/6$ requires $C_0>425{,}778{,}921{,}736$ by the rank-four coherent certificate. For strict $\kappa<7/6$, this constraint becomes stronger. A large finite lower constraint on $C_0$ is compatible with existence of the uniform bound.

The fixed-rank plateau and entire-space quadratic rank obstruction in [the earlier analytic note](one-nome-whittaker-norm-obstruction-32.md) concern a different order of limits. The present data keep source degree explicit, but they still cover only small ranks. They supply a tractable exact kernel representation and diagnostic evidence, not a conclusion about the signed physical index or its entropy.

The reported singular-value norms are numerical results rather than interval enclosures. Smallest singular values retained in the raw JSON become unreliable when the reduced matrix condition number approaches double-precision resolution; no conclusion here uses them.

To reproduce the full rank-three sample:

```sh
OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2 uv run --with python-flint --with numpy --with scipy --with mpmath --with gmpy2 research/n4-sym-index-dressed-entropy/work/whittaker-finite-gram-33.py --rank 3 --degrees 40 50 60 80 100 --output research/n4-sym-index-dressed-entropy/work/whittaker-finite-gram-rank-three-high-33.json
```
