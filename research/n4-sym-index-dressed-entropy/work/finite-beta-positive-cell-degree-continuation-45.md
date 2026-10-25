# Real positive-cell existence by degree continuation

Date: 2026-10-25. Batch 45, baseline `fd973bf`. Let $1\le n\le k$ be coprime. For every
\begin{equation}
1<\lambda<1+\frac1k,
\tag{1}
\end{equation}
the stationary two-color polynomial equation has a real positive-coefficient solution with all minority roots strictly inside all majority roots in modulus. The proof uses a bounded coefficient simplex, excludes every boundary zero, and continues the nonzero Brouwer degree of the unique small escape solution.

This proves existence at the real crossings $\lambda-1\asymp(n+k)^{-2}$ required by the dyadic catalog once the stage is sufficiently large. It does not identify the zero-coupling word of the solution, prove uniqueness at finite coupling, exclude a stationary Jacobian zero, or give an analytic continuation along the actual complex coupling path. In particular no full Bloch stability is asserted.

The [entry](../ENTRY.md) was reread in full. The proof uses the [local escape theorem](finite-beta-general-escape-bloch-normal-form-44.md), [positive coefficient recursion](finite-beta-escape-positive-coefficient-schur-44.md), and [positive harmonic budget](finite-beta-positive-escape-annulus-45.md). No numerical computation or certificate rerun is needed. The new derivation awaits separate review.

## Bounded positive chart

Put $l=n+k$ and $\delta=\lambda-1$. Normalize the positive majority root to one and its constant coefficient to minus one. The polynomials are
\begin{equation}
A(z)=z^n-\sum_{p=1}^{n}a_pz^{n-p},
\qquad
B(z)=-1+\sum_{j=1}^{k}d_jz^j.
\tag{2}
\end{equation}
Use the bounded open simplex product
\begin{equation}
\Omega=\left\{
a_p>0,\quad\sum_{p=1}^{n}a_p<1;
\quad d_j>0,\quad\sum_{j=1}^{k}d_j=1
\right\}.
\tag{3}
\end{equation}
Eliminate $d_k=1-\sum_{j<k}d_j$, so $\Omega$ is an open bounded set in $\mathbb R^{l-1}$. For $n=k=1$, the empty majority simplex has dimension zero, as usual.

Define
\begin{equation}
\begin{aligned}
E_\delta(A,B)
&=z(AB)''-c_A A'B-c_B AB',\\
c_A&=n-1-k\delta,\qquad
c_B=2n+k-1+n\delta.
\end{aligned}
\tag{4}
\end{equation}
The coefficient of $z^{l-1}$ cancels identically, even though $B$ is not monic. Let $F_\delta:\overline\Omega\to\mathbb R^{l-1}$ be its coefficients of $z^0,\ldots,z^{l-2}$. This is a polynomial map continuous jointly in all variables and $\delta$.

Every zero in $\Omega$ has the desired separated root geometry. The polynomial $A$ has a unique positive root $a<1$ and all its roots have modulus at most $a$. The polynomial $B$ has a unique positive root one and all its roots have modulus at least one. These conclusions follow directly from the positive coefficient inequalities, as in the annulus note. Its constant coefficients are nonzero, so no root is zero.

All roots of $AB$ are simple at a zero of (4). Indeed, if a nonzero point $c$ had total multiplicity $m\ge2$ in $AB$, then the leading term of $z(AB)''$ at $c$ would have order $m-2$ with nonzero coefficient, while each remaining term has order at least $m-1$. This contradicts (4). Thus the polynomial solution is an actual regular root configuration, even if the stationary implicit Jacobian happens to be singular.

## Boundary exclusion

Fix $0<\delta<1/k$. The boundary of (3) has nonnegative coefficients and the same majority sum one. We show that $F_\delta$ has no zero there.

First, if $\sum_pa_p=1$, both polynomials vanish at one, and
\begin{equation}
A'(1)=\sum_pp a_p>0,\qquad
B'(1)=\sum_jj d_j>0.
\tag{5}
\end{equation}
Equation (4) at one would give $2A'(1)B'(1)=0$, which is impossible. Therefore a boundary zero must still have $\sum_pa_p<1$.

If $a_n=0$, let $r\ge1$ be the multiplicity of the zero of $A$ at the origin. Since $B(0)=-1$, the lowest nonzero coefficient in (4) is proportional to
\begin{equation}
r(r-1-c_A)=r(r-n+k\delta).
\tag{6}
\end{equation}
It can vanish only if
\begin{equation}
\delta=\frac{n-r}{k}.
\tag{7}
\end{equation}
For $1\le r\le n$, this is either zero or at least $1/k$. Thus $a_n=0$ is excluded in the stated interval.

If $d_k=0$, write $k'<k$ for the actual degree of $B$. Its coefficient sum one forces $k'\ge1$. The highest potentially nonzero coefficient of (4), after its nonzero leading scalar is removed, is
\begin{equation}
(n+k')(n+k'-1)-nc_A-k'c_B
=(k-k')(n\delta-k').
\tag{8}
\end{equation}
It vanishes only if $\delta=k'/n\ge1/n\ge1/k$. Hence $d_k=0$ is also excluded.

It remains to exclude an isolated zero among the other coefficients when $a_n>0$ and $d_k>0$. Rescale the variable by the positive number $d_k^{-1/k}$ to make $B$ monic while preserving $B(0)=-1$, and make $A$ monic. The new coefficients still have the signs
\begin{equation}
A=z^n-\sum_{p=1}^n\alpha_pz^{n-p},
\qquad
B=z^k+\sum_{q=1}^{k-1}\beta_qz^{k-q}-1,
\quad\alpha_n>0,\quad\alpha_p,\beta_q\ge0.
\tag{9}
\end{equation}
For $0<\delta<1/k$, every coefficient multiplying a product in the positive recursions (3)--(4) of [batch 44](finite-beta-escape-positive-coefficient-schur-44.md) is strictly positive. In particular the following implications hold:

* If $n<k$, then $\alpha_n>0$ implies $\beta_n>0$.
* If $\beta_q>0$ and $q+n<k$, then the term $\alpha_n\beta_q$ implies $\beta_{q+n}>0$.
* If $\beta_q>0$ and $q+n>k$, then the same term implies $\alpha_{q+n-k}>0$, and its positive linear term implies $\beta_{q+n-k}>0$.

Because $\gcd(n,k)=1$, the residues $n,2n,\ldots,(k-1)n$ modulo $k$ visit every nonzero residue before returning to zero. The displayed implications therefore force every $\beta_q>0$. For each $1\le p<n$, the positive term $\alpha_n\beta_{k+p-n}$ then forces $\alpha_p>0$. The exceptional coprime equal-count case is $n=k=1$, where there are no remaining coefficients to check.

Thus every coefficient of a boundary zero would in fact be strictly positive, contradicting its location on the boundary. We have proved
\begin{equation}
\boxed{\qquad
F_\delta^{-1}(0)\cap\partial\Omega=\varnothing,
\qquad 0<\delta<1/k.
\qquad}
\tag{10}
\end{equation}

## Unique limit at the escape endpoint

The closed coefficient domain is compact. We identify the possible limit of positive solutions as $\delta\downarrow0$.

The common-root and majority-degree arguments above remain valid at $\delta=0$. Thus a limiting boundary zero has $\sum_pa_p<1$ and $d_k>0$. If $a_n=0$, (6) forces $r=n$, so $A=z^n$. Substitution into (4) then gives
\begin{equation}
z^n\bigl[zB''-(k-1)B'\bigr]=0.
\tag{11}
\end{equation}
Together with the majority coefficient sum one, this forces $B=z^k-1$.

If instead $a_n>0$, the root configuration is separated and the positive harmonic identity applies at $\delta=0$:
\begin{equation}
\sum_{m\ge1}u_mv_m=0.
\tag{12}
\end{equation}
Its terms are nonnegative. The nonnegative companion tensor has a positive spectral radius, so it contains a positive directed cycle, and the trace of some positive power is strictly positive. This contradicts (12).

Therefore the only possible limit in $\overline\Omega$ is
\begin{equation}
A=z^n,\qquad B=z^k-1.
\tag{13}
\end{equation}
In particular every positive solution for sufficiently small $\delta>0$ belongs to the local escape chart, rather than an additional compact branch elsewhere in the domain.

## Nonzero degree

In the monic-majority chart, the local escape theorem gives
\begin{equation}
\delta=\kappa_{n,k}\eta^k+O(\eta^{2k}),
\qquad \kappa_{n,k}>0,
\qquad \eta=-A(0).
\tag{14}
\end{equation}
The exponent is $k$ because the counts are coprime. The eliminated coefficients have nonnegative convergent series, and the residue argument in the boundary proof makes them strictly positive at small positive $\eta$. For each sufficiently small positive $\delta$, (14) has exactly one small positive $\eta$. The other complex solutions cannot have the positive coefficient $\alpha_n=\eta$ required by (9).

The elimination Jacobian is nonzero at escape, and $\partial_\eta\delta\ne0$ for small positive $\eta$. Hence this unique positive solution is a nondegenerate zero of the full stationary coefficient map. Passing to the majority-root-one chart is an analytic change of gauge because the positive majority root is simple. Thus, for sufficiently small $\delta_0>0$,
\begin{equation}
\deg(F_{\delta_0},\Omega,0)=\pm1.
\tag{15}
\end{equation}
Equation (13) ensures there are no additional zeros in $\Omega$ at that small parameter.

For any fixed $\delta_1\in(0,1/k)$, the polynomial homotopy $F_\delta$, $\delta\in[\delta_0,\delta_1]$, has no boundary zero by (10). Homotopy invariance of Brouwer degree gives
\begin{equation}
\deg(F_{\delta_1},\Omega,0)=\deg(F_{\delta_0},\Omega,0)=\pm1.
\tag{16}
\end{equation}
A nonzero degree requires an interior zero. This proves the claimed existence throughout (1). The argument permits interior singular zeros; excluding them would require an additional estimate and is not a consequence of degree.

## Consequence and limitation

Every solution furnished by (16) has separated roots and satisfies the quantitative bounds of [the annulus theorem](finite-beta-positive-escape-annulus-45.md):
\begin{equation}
1-\frac{\max|a_i|}{\min|b_j|}
\ge\frac2{nk+1+nk\delta},
\qquad
|\operatorname{Res}(A,B)|\ge e^{-nk\delta/2}
\tag{17}
\end{equation}
in its monic-majority gauge. Its multiplication inverse has the stated polynomial coefficient bound after the explicit common-scale normalization. The positive real crossing of the actual dyadic paths lies in (1) for every sufficiently large stage.

This supplies a positive stationary cell at each such crossing. The proof does not show that it is the adjacent-color branch selected at zero coupling, that the chosen branch reaches it without a Jacobian singularity, or that its full Bloch matrix stays invertible for $0<\theta<1$. A degree argument cannot replace those continuation and frequency conditions. The remaining optical M-matrix and scalar Schur estimates must still be established on the actual branch before the triangular-array construction becomes unconditional.
