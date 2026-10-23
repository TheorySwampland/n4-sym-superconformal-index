# Quadratic growth of the complete Whittaker operator norm

Date: 2026-10-23. The complete finite-variable Whittaker operator is bounded on the entire positive power-sum Fock space at each fixed gauge rank. Its norm nevertheless has a strictly positive quadratic rank rate whenever the nome is nonreal. This rules out an entire-space bound of the form $e^{o(N^2)}$ in the proposed norm. The same obstruction survives every positive diagonal change of the power-sum norm. It does not rule out a bound that retains the source degree, and it gives no positive pressure for the signed physical index. The derivation awaits separate review.

The entry was reread in full. The operator and the complete physical source are those of [the exact trace](one-nome-whittaker-trace-31.md) and [the source contraction](one-nome-source-contraction-31.md). The [rank-two computation](whittaker-rank-two-gram-32.md) independently observes the large-degree approach to the analytic lower bound below.

## Operator and restriction

Fix $0<|p|<1$ and put

$$
g_m=|1-p^m|,\qquad
f_m^{(0)}=-\frac{p^m}{1-p^m},\qquad
c_m=\frac1{g_m}-1.
\tag{1}
$$

Let $\mathcal H_g$ be the completion of stable symmetric polynomials with orthogonal power sums and

$$
\|p_\nu\|_g^2=z_\nu\prod_{m\in\nu}g_m.
$$

For class functions on $U(N)$, let $P_+$ be the Haar-orthogonal projection onto the span of the polynomial Schur characters $s_\lambda$ with $\ell(\lambda)\le N$. Write $M_\nu$ for multiplication by $p_\nu(U)$ and $R_N$ for restriction of a stable symmetric polynomial to the $N$ eigenvalues of $U$. The pure-vector density relative to normalized Haar measure is

$$
W_{N,p}(U)=\exp\left[\sum_{m\ge1}\frac{f_m^{(0)}}m
\left(|\operatorname{Tr}U^m|^2-1\right)\right].
\tag{2}
$$

All series involving $c_m$ or $f_m^{(0)}$ below converge absolutely because their terms decay exponentially in $m$.

The positive restriction kernel is the usual power-sum Cauchy kernel,

$$
K_g(U,V)=\exp\sum_{m\ge1}
\frac{p_m(U)\overline{p_m(V)}}{m g_m}.
$$

Expanding its ratio to the Hall Cauchy kernel gives the bounded operator identity

$$
\boxed{K_N:=R_NR_N^*
=\sum_\nu\frac{c_\nu}{z_\nu}
M_\nu P_+M_\nu^*,\qquad c_\nu=\prod_{m\in\nu}c_m.}
\tag{3}
$$

This is an operator-norm convergent series: $\|M_\nu\|\le N^{\ell(\nu)}$, and therefore

$$
\sum_\nu\frac{|c_\nu|}{z_\nu}\|M_\nu\|^2
\le\exp\left[N^2\sum_{m\ge1}\frac{|c_m|}m\right].
\tag{4}
$$

One may first use radial Cauchy kernels and then pass to the limit, or identify matrix coefficients on the dense subspace of Laurent Schur polynomials. Equation (4) proves that the polynomial restriction map extends to a bounded $R_N:\mathcal H_g\to L^2(U(N))^{\mathrm{class}}$ and that (3) is its positive Gram operator. Individual coefficients $c_\nu$ need not be positive.

Let

$$
A_N=R_N^*M_{W_{N,p}}R_N.
\tag{5}
$$

In the normalized power-sum basis, the finite Whittaker Gram matrix is complex symmetric. Dividing by the stable bilinear norm $z_\nu\prod(1-p^m)$ gives the exact $D_N$ from the trace note. Thus

$$
D_N=J^{-1}A_N,\qquad
Jp_\nu=\prod_{m\in\nu}\frac{1-p^m}{g_m}\,p_\nu,
\qquad J^*J=1.
\tag{6}
$$

In particular $\|D_N\|_g=\|A_N\|_g$, degree by degree and on the full Fock space. This includes the bottom-part factor $(p;p)_{\lambda_N}^{-1}$; no replacement by an idempotent projection has been made.

Equations (4)–(6) already prove the fixed-rank bound

$$
\boxed{
\|D_N\|_g\le\frac1{|(p;p)_\infty|}
\exp\left[N^2\left\{
\sum_{m\ge1}\frac{|c_m|}m
+\sum_{m\ge1}\frac{(\Re f_m^{(0)})_+}m
\right\}\right].}
\tag{7}
$$

Indeed, $|\operatorname{Tr}U^m|\le N$ in (2), and $\sum_m\Re f_m^{(0)}/m=\log|(p;p)_\infty|$. This bound is uniform in source degree, but its rank cost is quadratic.

## Determinant translation

Let $S$ be unitary multiplication by $\det U$ on the Haar class-function space. Since determinant translation adds one to every component of an integral highest-weight signature,

$$
S^{-k}P_+S^k\longrightarrow 1
\quad\text{strongly as }k\to\infty.
\tag{8}
$$

The ranges increase and contain every Laurent Schur character eventually. Multiplication operators commute with $S$. Applying (8) termwise in the uniformly summable series (3) gives

$$
\boxed{S^{-k}K_NS^k\longrightarrow M_{b_N}\quad\text{strongly},}
\qquad
b_N(U)=\exp\sum_{m\ge1}\frac{c_m}{m}|\operatorname{Tr}U^m|^2.
\tag{9}
$$

To translate this into an operator-norm lower bound, choose finite Laurent class polynomials $F,G$ of total central charge zero, and set

$$
v_k=R_N^*S^kF,\qquad w_k=R_N^*S^kG.
$$

They belong to source degree $Nk$. Equations (5) and (9) give

$$
\begin{aligned}
\|v_k\|_g^2&\longrightarrow\int b_N|F|^2\,dU,\\
\|w_k\|_g^2&\longrightarrow\int b_N|G|^2\,dU,\\
\langle v_k,A_Nw_k\rangle_g
&\longrightarrow\int b_N^2\overline F\,W_{N,p}G\,dU.
\end{aligned}
\tag{10}
$$

Charge-zero Laurent class polynomials are dense among center-invariant class functions. Localizing $F,G$ near a point maximizing the continuous center-invariant function $b_N|W_{N,p}|$, and then approximating by such polynomials, proves

$$
\liminf_{k\to\infty}\|D_N|_{\Lambda_{Nk}}\|_g
\ge\operatorname*{ess\,sup}_{U\in U(N)}
b_N(U)|W_{N,p}(U)|.
\tag{11}
$$

The localization is legitimate even when the supremum is attained at coincident eigenvalues: every neighborhood of a scalar unitary matrix has positive Haar measure. No saddle approximation or finite Fourier truncation is involved.

## Explicit quadratic lower bound

Define

$$
\mathfrak a_m(p)
=\frac1{|1-p^m|}-\Re\frac1{1-p^m},
\qquad
\mathfrak A(p)=\sum_{m\ge1}\frac{\mathfrak a_m(p)}m.
\tag{12}
$$

If $1-p^m=a+ib$ and $g=\sqrt{a^2+b^2}$, then $a>0$ and

$$
\mathfrak a_m(p)=\frac1g-\frac a{g^2}
=\frac{b^2}{g^2(g+a)}\ge0.
\tag{13}
$$

It is strictly positive for $m=1$ whenever $p$ is nonreal. Combining (1), (2), and (9) gives

$$
b_N(U)|W_{N,p}(U)|
=\frac1{|(p;p)_\infty|}
\exp\sum_{m\ge1}\frac{\mathfrak a_m(p)}m
|\operatorname{Tr}U^m|^2.
$$

Every coefficient in this exponent is nonnegative, and scalar unitary matrices simultaneously attain $|\operatorname{Tr}U^m|=N$. Therefore

$$
\boxed{
\liminf_{k\to\infty}\|D_N|_{\Lambda_{Nk}}\|_g
\ge\frac{e^{\mathfrak A(p)N^2}}{|(p;p)_\infty|},
\qquad
\|D_N\|_g\ge\frac{e^{\mathfrak A(p)N^2}}{|(p;p)_\infty|}.}
\tag{14}
$$

In particular,

$$
\liminf_{N\to\infty}\frac1{N^2}\log\|D_N\|_g
\ge\mathfrak A(p)>0
\qquad(p\notin\mathbb R).
\tag{15}
$$

For the two one-nome benchmark points, the [Arb certificate](one-nome-whittaker-norm-obstruction-32.py) encloses the rapidly convergent series and gives

| $\theta$ | $\mathfrak A(p)$ | $-\log|(p;p)_\infty|$ | Rank-two lower bound |
| --- | ---: | ---: | ---: |
| $1.3$ | $4.242762879045809\ldots$ | $2.452430197231510\ldots$ | $272590632.5858105\ldots$ |
| $2$ | $2.601067744821302\ldots$ | $3.408467535555866\ldots$ | $997231.795440630\ldots$ |

The $\theta=2$ index is known to converge to a nonzero stable limit. Its strictly positive operator-norm rate is a direct warning that (15) is not a pressure statement for the signed physical trace. The large norm is reached in source degrees escaping to infinity at each fixed rank.

## Optimal diagonal power-sum norm

The chosen norm is not merely a poor diagonal preconditioner. For every fixed $N,d$, it minimizes the spectral operator norm of $D_N|_{\Lambda_d}$ over all positive diagonal power-sum norms, including norms whose weights do not factor over cycle lengths.

To see this, the matrix $A_N|_{\Lambda_d}$ in (5) is symmetric under transpose: inversion $U\mapsto U^{-1}$ exchanges the two power-sum insertions and preserves $W_{N,p}$. Consequently

$$
B=J^{1/2}D_NJ^{-1/2}=J^{-1/2}A_NJ^{-1/2}
$$

is complex symmetric and is unitarily similar to $D_N$. A positive diagonal change of the power-sum norm replaces $B$ by $TBT^{-1}$ for a positive real diagonal matrix $T$.

For a complex symmetric matrix $B$, there is a unit vector $u$ with $B\overline u=\|B\|u$. This is the top-vector case of Takagi factorization; directly, the antilinear map $u\mapsto B\overline u$ restricts after division by $\|B\|$ to an antilinear isometric involution on its top singular subspace, which has a fixed vector. Hence

$$
\|TBT^{-1}\|
\ge\frac{\|TB\overline u\|}{\|T\overline u\|}
=\|B\|\frac{\|Tu\|}{\|T\overline u\|}
=\|B\|.
\tag{16}
$$

The last equality uses that $T$ is real diagonal. Thus changing the positive diagonal power-sum metric cannot remove (14) or improve a degreewise norm estimate.

## Scope of the obstruction

The proposed entire-Fock estimate $\|D_N\|=e^{o(N^2)}$ is unavailable in this norm or any positive diagonal power-sum norm. A bound retaining source degree,

$$
\|D_N|_{\Lambda_d}\|_g\le C\kappa^d,
\qquad\kappa<7/6,
$$

is not excluded by (14): the determinant translation there takes $d=Nk\to\infty$ before comparing ranks. Such a bound would have to control the competition between the norm growth and the complete physical source weight. An equivalent target is uniform boundedness in $N$ of $\kappa^{-\mathsf D}D_N$, where $\mathsf D$ counts source degree. Quantifying determinant localization when $k$ grows proportionally to $N$ may test this target, but no such weighted lower bound is claimed here.

The [Hall-duality and degree-bound note](one-nome-whittaker-hall-duality-32.md) supplies a rigorous weaker estimate: $\|D_N|_{\Lambda_d}\|\le C_RR^d$ uniformly in rank for $R>R_*(p)$, where

$$
R_*(p)=\sup_{m\ge1}
\left(\frac{|1-p^m|}{1-\Re p^m}\right)^{1/m}.
$$

At $\theta=1.3$, $R_*=1.95508938\ldots$ misses the available source radius $7/6$. At $\theta=2$, $R_*=1.50314925\ldots$, so $R=8/5$ and the certified source radius $12/5$ imply convergence of the complete physical index at rate $O((2/3)^N)$. This positive result is fully compatible with the quadratic unweighted norm growth.

The [Gaussian-transfer note](one-nome-wick-transfer-32.md) gives a separate obstruction to treating the inverse heat transform as a bounded channel on arbitrary Hall operators. Both obstructions leave the special, degree-weighted signed trace as the appropriate remaining problem.

## Scalar certificate

Run the certificate with

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-whittaker-norm-obstruction-32.py
```

It uses Arb balls for $p$, the first $M=800$ terms, and the exponential of the resulting lower-bound constants. With $P=|p|$, the omitted terms are bounded by

$$
\sum_{m>M}\frac{\mathfrak a_m(p)}m
\le\frac{P^{2(M+1)}}{2(M+1)(1-P^2)(1-P^{M+1})^3},
$$

$$
\left|\sum_{m>M}\frac{p^m}{m(1-p^m)}\right|
\le\frac{P^{M+1}}{(M+1)(1-P)(1-P^{M+1})}.
$$

The first estimate follows from (13) and $g,\Re(1-p^m)\ge1-P^m$; the second is a geometric bound. These scalar checks do not replace the operator proof or establish the remaining degree-weighted target.
