# Finite physical-degree resummation of the Fredholm expansion

Date: 2026-10-25. Batch 37. The exploration entry and input question were read in full. This note gives an exponentially accurate finite resummation of the complete Fredholm expansion on the rational scalar disk. It retains the signed sum of physical Taylor coefficients and requires at most $24N$ sector jets through physical degree $24N^2$. The error is uniform in that disk and exponentially small in $N^2$. This is an auxiliary reconstruction theorem; it does not bound the remaining finite signed polynomial, prove ordinary sector summability, or settle the entropy proposition.

## Result

Fix

\[
p=\frac9{10}-\frac i4,\qquad q=\frac{x^3}{p},\qquad r=\frac27,
\]

and retain the complete mode source

\[
f_k(x)=1-\frac{(1-x^k)^3}{(1-p^k)(1-q^k)}.
\]

Let

\[
R_N(x)=Z_N(f(x))\prod_{k\ge1}(1-f_k(x)),\qquad
Z_N(f)=\int_{U(N)}\exp\sum_{k\ge1}\frac{f_k}{k}|\operatorname{Tr}U^k|^2\,dU.
\tag{1}
\]

This is the exact ratio $I_N/I_\infty$; the SU(N) Cartan factor cancels. Write $T_DF=\sum_{d=0}^D[x^d]F\,x^d$. The [batch-35 complete sector identity](global-fredholm-pure-vector-subtraction-35.md) gives

\[
R_N=1+\sum_{m\ge1}G_N^{(m)}\quad\hbox{coefficientwise},\qquad
G_N^{(m)}(x)=O(x^{mN}).
\tag{2}
\]

Define the finite polynomial

\[
\boxed{
P_N(x)=1+\sum_{m=1}^{24N}T_{24N^2}G_N^{(m)}(x).
}
\tag{3}
\]

Then, for every integer $N\ge1$,

\[
\boxed{
\sup_{|x|\le2/7}|R_N(x)-P_N(x)|
\le\frac{4e^3}{3}\exp\left[-\frac{25}{12}N^2\right].
}
\tag{4}
\]

All higher physical degrees in (3) are discarded only after each sector coefficient has been assembled with its complete complex covariance. In particular, (3) is not the partial sector sum $1+\sum_{m\le24N}G_N^{(m)}(x)$. No error estimate for that ordinary partial sum is asserted.

## Analytic domain

Put $s=|p|$. For every compact disk $|x|\le R<s^{1/3}$, the three scales $s,R,R^3/s$ are strictly less than one. Consequently $f_k(x)$ decays geometrically in $k$, uniformly on the disk. The mode series in the compact Haar integral (1) converges locally uniformly, so $Z_N$ is holomorphic there. Moreover,

\[
\prod_{k\ge1}(1-f_k(x))
=\frac{(x;x)_\infty^3}{(p;p)_\infty(q;q)_\infty}
\tag{5}
\]

is holomorphic and nonzero in this domain. Thus $R_N$ is holomorphic on $|x|<s^{1/3}$. In particular the auxiliary circle $R=1/2$ lies strictly inside its analytic domain.

Equation (2) now implies the finite identity

\[
T_DR_N=1+\sum_{m\le\lfloor D/N\rfloor}T_DG_N^{(m)}.
\tag{6}
\]

Only a finite sum occurs in each coefficient. Neither a Fredholm-minor interchange at fixed $x$ nor the convergence of the infinite sector sum is used to infer (6). The coefficientwise identity and its continuation in the strict nome are the inputs from batch 35.

## Complete-source circle bound

The following bound is sufficient for (4):

\[
\boxed{
\sup_{|x|\le1/2}|R_N(x)|
\le\exp\left(3+\frac{45}{4}N^2\right).
}
\tag{7}
\]

Here is an explicit proof with an exact rational certificate. Set

\[
R=\frac12,\qquad S=\frac{15}{16},\qquad Q=\frac{25}{186}.
\]

The exact modulus $s^2=349/400$ satisfies $93/100<s<S$, so $|q|\le R^3/s<Q<1/7$. Split

\[
f_k(x)=-\frac{p^k}{1-p^k}
+\frac{3x^k-3x^{2k}-q^k(1-p^k)}{(1-p^k)(1-q^k)}.
\tag{8}
\]

Hence

\[
\Re f_k(x)\le v_k,
\]

where

\[
v_k=\max\left\{0,
-\Re\frac{p^k}{1-p^k}
+\frac{3(R^k+R^{2k})}{|1-p^k|(1-Q^k)}
+\frac{Q^k}{1-Q^k}\right\}.
\tag{9}
\]

The nonnegative maximum permits the estimate

\[
|Z_N(f)|\le
\exp\left[N^2\sum_{k\ge1}\frac{v_k}{k}\right].
\tag{10}
\]

No positive model is substituted for the Fredholm integrand. Equation (10) bounds the complete original Haar integral only on the larger Cauchy circle; its $N^2$ cost is compensated by the subsequent physical-degree cutoff.

For $k\le K=128$, use exact rational complex powers $p^k=A_k+iB_k$. Put

\[
d_k=(1-A_k)^2+B_k^2,
\qquad \ell_k=10^{-40}\left\lfloor10^{40}\sqrt{d_k}\right\rfloor.
\]

Then $0<\ell_k\le|1-p^k|$, while

\[
-\Re\frac{p^k}{1-p^k}=1-\frac{1-A_k}{d_k}
\]

is rational. Replacing the modulus by $\ell_k$ in (9) therefore produces a rational upper bound $\overline v_k$.

Write $L=K+1$, $a=S^L$, $b=Q^L$. The infinite remaining sum satisfies

\[
\sum_{k>K}\frac{v_k}{k}\le
\frac1L\left[
\frac{a}{(1-S)(1-a)}
+\frac{3}{(1-a)(1-b)}
\left(\frac{R^L}{1-R}+\frac{R^{2L}}{1-R^2}\right)
+\frac{b}{(1-Q)(1-b)}
\right].
\tag{11}
\]

This follows from $|1-p^k|\ge1-S^k$, $|p^k/(1-p^k)|\le S^k/(1-S^k)$, and three geometric sums. The exact certificate gives

\[
\sum_{k\le128}\frac{\overline v_k}{k}
+\text{right-hand side of (11)}
=11.2150331679\ldots<\frac{45}{4}.
\tag{12}
\]

The infinite product in (5) has a rank-independent bound smaller than $e^3$. To see this without an estimated complex phase, the same rational certificate proves

\[
\prod_{k=1}^{128}|1-p^k|^2>\frac54,
\qquad
\frac{S^{129}}{(1-S)(1-S^{129})}<\frac1{100}.
\tag{13}
\]

Since $\log(1-t)\ge-t/(1-t)$ for $0\le t<1$, the modulus of the product tail is at least $e^{-1/100}$. Therefore

\[
|(p;p)_\infty|>\sqrt{5/4}\,e^{-1/100}>1.
\tag{14}
\]

The last strict inequality follows, for example, from $\sqrt{5/4}>11/10$ and $e^{1/100}\le100/99<11/10$. Finally, $\log(1+t)\le t-t^2/2+t^3/3$ for $0\le t\le1$, so

\[
3\sum_{k\ge1}\log(1+R^k)
\le3\left(\frac{R}{1-R}-\frac{R^2}{2(1-R^2)}
+\frac{R^3}{3(1-R^3)}\right)=\frac{37}{14},
\]

and

\[
-\log|(q;q)_\infty|
\le\sum_{k\ge1}\frac{Q^k}{1-Q^k}
\le\frac{1/7}{(1-1/7)^2}=\frac7{36}.
\]

Their sum is (715/252<3). Equations (10), (12), and (14) establish (7).

## Taylor remainder

Cauchy's coefficient estimate on $|x|=1/2$, followed by the geometric tail sum, gives for every $D\ge0$

\[
\sup_{|x|\le2/7}|R_N(x)-T_DR_N(x)|
\le e^{3+(45/4)N^2}
\frac{(4/7)^{D+1}}{1-4/7}.
\tag{15}
\]

With $D=24N^2$, equation (6) identifies $T_DR_N=P_N$. The elementary positive series

\[
\log\frac74
=2\sum_{j\ge0}\frac{(3/11)^{2j+1}}{2j+1}
>2\left(\frac3{11}+\frac{(3/11)^3}{3}\right)
>\frac59
\]

implies

\[
24\log\frac74-\frac{45}{4}>\frac{25}{12}.
\]

Substitution into (15) proves (4).

The same argument gives any desired fixed absolute exponential accuracy: for $\sigma>0$, choose $D=\lceil cN^2\rceil$ with $c\log(7/4)>45/4+\sigma$. Then a finite sum of at most $cN+1$ sector jets approximates $R_N$ with error $O(e^{-\sigma N^2})$. The coefficient (24) is a convenient explicit choice, not an optimized threshold.

## Finite macroscopic remainder

The degree cutoff also makes the complementary role of the earlier small-sector theorem precise. Set $M_N=\lfloor N/10\rfloor$, $D_N=24N^2$, and

\[
H_N(x)=\sum_{m=M_N+1}^{24N}T_{D_N}G_N^{(m)}(x).
\tag{16}
\]

For any fixed $0<\tau<1$, [batch 35](global-fredholm-pure-vector-subtraction-35.md) bounds the complete sum $S_N=\sum_{m\le M_N}G_N^{(m)}$ on $|x|\le r$ by

\[
B_N=2^{128}\frac{2^{-N/2}}{1-2^{-N/2}}.
\]

Cauchy's estimate now yields

\[
\sup_{|x|\le\tau r}|T_{D_N}S_N(x)|
\le\frac{B_N}{1-\tau}.
\]

Together with (3)–(4), this gives the finite macroscopic reduction

\[
\boxed{
\sup_{|x|\le\tau r}|R_N(x)-1-H_N(x)|
\le\frac{B_N}{1-\tau}
+\frac{4e^3}{3}e^{-25N^2/12}.
}
\tag{17}
\]

It applies in particular at the actual outer test point $x_*=99i/350$, with $\tau=99/100$. Thus the full normalized defect at that point differs by an exponentially small error in $N$ from an explicitly specified finite signed polynomial assembled from sectors $N/10<m\le24N$.

Each polynomial in (16) can in principle be obtained from the [complete Hall–Littlewood trace](global-fredholm-hl-trace-36.md), without a fixed-mode approximation. For physical degree at most $D_N$, only residual source modes $k\le D_N$ and finitely many terms from their exponentials contribute. The negative-central kernel has degree at most $D_N$; central charge conservation restricts the reverse kernel to degree at most $D_N-mN$. Its pure-vector part therefore also requires only a finite Taylor expansion in central degree. The finite Hall–Littlewood scalar product then evaluates the remaining projections. This observation is a finite algebraic prescription, not a claim of computational feasibility at large $N$.

## Scope

The obstruction in [batch 36](global-dual-modulus-obstruction-36.md) concerns the absolute integral of untruncated complete sectors at fixed $x$. Equations (3)–(4) remain compatible with that obstruction: physical-degree projection and signed addition precede the error estimate. They neither justify $\sum_m|G_N^{(m)}(x)|<\infty$ nor identify the analytic sum with the limit of ordinary partial sector sums.

Equation (17) removes an infinite analytic reconstruction issue by placing all unresolved large-rank behavior in a finite family with $m=O(N)$ and physical degree $O(N^2)$. It does not show that $H_N\to0$, and the Cauchy estimate is too expensive to do so. It supplies absolute error rather than relative error when the exact index is exponentially tiny. No lower bound, nonvanishing theorem, coefficient-window asymptotic, or conclusion about the universal entropy proposition is obtained.

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/global_fredholm_resummation_37.py
```

The [script](global_fredholm_resummation_37.py) uses only exact integer and rational arithmetic for every inequality, including a directed square-root approximation. Its [output](global-fredholm-resummation-37.json) records decimal summaries of the certified bounds. The script verifies the complete-source circle constant and product margin; equations (6), (15), and the finite resummation are derived above.
