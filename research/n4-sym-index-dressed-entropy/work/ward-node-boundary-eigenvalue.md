# Boundary product for the complete node eigenvalue

Date: 2026-10-20. The complete grand eigenvalue of the original node is the reciprocal product over a partition boundary. Its Taylor coefficients in the two tangential parameters are nonnegative, and their sum over native rank is bounded independently of the partition. The boundary also gives exponential rank decay controlled by the Durfee square. Ordinary addable-box differences and arbitrary-order Gaussian-binomial row or column differences retain this positive denominator without repeated lattice factors. These are spectral estimates; they do not bound the ordinary Macdonald change of basis or the complete source matrix. The derivation below awaits independent review.

## Complete boundary product

Use the eigenvalues from [the original-node row source](ward-node-row-source.md). With \(q,u\) independent, put

\[
\mathcal A_\lambda(\xi;q,u)
=\sum_{N\ge0}\xi^N a_{N,\lambda}(q,u)
=G(\xi;q,u)
\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i},
\qquad
G=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
\tag{1}
\]

Let \(k=\ell(\lambda)\), set \(\lambda_{k+1}=0\), and take \(\lambda_1=0\) if \(\lambda=\varnothing\). Cancellation between adjacent rows gives

\[
\boxed{
\mathcal A_\lambda
=
\frac1{
(\xi q^{\lambda_1};q)_\infty
(\xi u^{k+1};u)_\infty
\displaystyle\prod_{i=1}^k
(\xi u^i q^{\lambda_{i+1}};q)_{\lambda_i-\lambda_{i+1}+1}
}.
}
\tag{2}
\]

Indeed, the numerator in row \(i+1\) has \(q\)-exponents \(0,\ldots,\lambda_{i+1}-1\), while the denominator in row \(i\) has exponents \(1,\ldots,\lambda_i\), both at \(u\)-exponent \(i\). Their quotient leaves the numerator \(1-\xi u^i\) and the denominator with exponents \(\lambda_{i+1},\ldots,\lambda_i\). The numerators cancel the first \(k-1\) factors of \((\xi u;u)_\infty\). Its next factor joins the bottom row denominator, yielding (2).

Equivalently,

\[
\mathcal A_\lambda
=\prod_{(a,b)\in\mathscr B_\lambda}
(1-\xi q^a u^b)^{-1},
\tag{3}
\]

where the disjoint boundary set is

\[
\begin{aligned}
\mathscr B_\lambda={}&
\{(a,0):a\ge\lambda_1\}\\
&{}\cup
\bigcup_{i=1}^k
\{(a,i):\lambda_{i+1}\le a\le\lambda_i\}\\
&{}\cup
\{(0,b):b\ge k+1\}.
\end{aligned}
\tag{4}
\]

For nonempty \(\lambda\), the origin is absent. For the empty partition, it occurs exactly once.

## Uniform grand and rank bound

For \(0\le Q,U<1\), define the finite scalar

\[
\mathcal B(Q,U)
=
\prod_{\substack{a,b\ge0\\a+b>0}}
(1-Q^aU^b)^{-1}.
\tag{5}
\]

The conventions at zero radii are obtained by continuity. Finiteness follows, for example, from

\[
\log\mathcal B(Q,U)
=
\sum_{m\ge1}\frac1m
\left[
\frac1{(1-Q^m)(1-U^m)}-1
\right].
\]

All coefficients of \(a_{N,\lambda}(q,u)\) are nonnegative. Since the boundary contains each lattice point at most once, (3) gives

\[
\boxed{
\sum_{N\ge0}\|a_{N,\lambda}\|_{Q,U}
=\mathcal A_\lambda(1;Q,U)
\le\mathcal B(Q,U),
\qquad \lambda\ne\varnothing.
}
\tag{6}
\]

For the vacuum, remove its factor \((1-\xi)^{-1}\). The remaining positive series at \(\xi=1\) equals
\[
Z_\infty(Q,U)
=\frac1{(Q;Q)_\infty(U;U)_\infty}
\le\mathcal B(Q,U).
\]
Its cumulative coefficients bound every coefficient of the full vacuum series. Consequently,

\[
\boxed{
\|a_{N,\lambda}\|_{Q,U}\le\mathcal B(Q,U)
\quad\text{for every }N\ge0\text{ and every }\lambda.
}
\tag{7}
\]

There is no row-count or source-degree cost in this eigenvalue bound. At any grand radius \(0\le\rho<1\), it also gives
\[
\|\mathcal A_\lambda\|_{\rho,Q,U}
\le
\begin{cases}
\mathcal B(Q,U),&\lambda\ne\varnothing,\\
Z_\infty(Q,U)/(1-\rho),&\lambda=\varnothing.
\end{cases}
\tag{8}
\]

## Boundary and Durfee rank decay

Suppose \(0<Q,U<1\) and \(\lambda\ne\varnothing\). The largest boundary weight is

\[
w_\lambda(Q,U)
=\max_{0\le i\le k}Q^{\lambda_{i+1}}U^i
<1.
\tag{9}
\]

For \(0<\theta<1\), set \(R=w_\lambda^{-(1-\theta)}>1\). Every boundary weight \(w=Q^aU^b\) satisfies
\[
Rw\le w^\theta.
\]
Evaluating the positive product at \(\xi=R\) therefore proves

\[
\boxed{
\|a_{N,\lambda}\|_{Q,U}
\le
\mathcal B(Q^\theta,U^\theta)
w_\lambda(Q,U)^{(1-\theta)N}.
}
\tag{10}
\]

Let \(d\) be the Durfee size of \(\lambda\), and put \(M=\max(Q,U)\). Every boundary point has \(a\ge d\) or \(b\ge d\): for \(b<d\), the boundary segment begins at \(a=\lambda_{b+1}\ge d\). Hence \(w_\lambda\le M^d\), giving the convenient consequence

\[
\boxed{
\|a_{N,\lambda}\|_{Q,U}
\le
\mathcal B(\sqrt Q,\sqrt U)\,M^{dN/2}.
}
\tag{11}
\]

The more precise weight (9) can be much smaller than the Durfee estimate for a long rectangle.

There is an exact total-degree counterpart. Put \(\tau(\lambda)=\min_{0\le i\le k}(\lambda_{i+1}+i)\). Every boundary generator has total tangential degree at least \(\tau(\lambda)\), and one attains it. Positivity in (3) therefore gives
\[
\operatorname{ord}_{q,u}a_{N,\lambda}=N\tau(\lambda)\ge Nd,
\qquad \lambda\ne\varnothing.
\]

## Addable-box difference

Let \(E_i\) add one box to row \(i\), and put \(x_i=q^{\lambda_i}u^{i-1}\). For an addable row, the cell product in (1) gives

\[
E_i\mathcal A_\lambda
=\mathcal A_\lambda
\frac{1-\xi x_i}{1-\xi qux_i}.
\tag{12}
\]

For any set \(I\) of initially addable rows, all vertices obtained by independently adding the selected boxes remain partitions. Since the row factors are independent, \(\Delta_i=1-E_i\) satisfies

\[
\boxed{
\Delta_I\mathcal A_\lambda
=
\mathcal A_\lambda\,\xi^{|I|}(1-qu)^{|I|}
\prod_{i\in I}\frac{x_i}{1-\xi qux_i}.
}
\tag{13}
\]

The added denominator site is \((\lambda_i+1,i)\). It lies strictly beyond the corresponding boundary segment, and different rows give different sites. Thus the boundary and these additional factors still form a subset of the lattice in (5), without multiplicities. The vacuum origin, when present, is handled by the cumulative-coefficient argument used for (7). It follows that

\[
\boxed{
\|\Delta_Ia_{N,\lambda}\|_{Q,U}
\le
\mathcal B(Q,U)(1+QU)^{|I|}
\prod_{i\in I}Q^{\lambda_i}U^{i-1},
\qquad
\Delta_Ia_{N,\lambda}=0\quad(N<|I|).
}
\tag{14}
\]

There is also a uniform bound after summing the chosen corners. Distinct addable rows have distinct nonnegative values of both \(\lambda_i\) and \(i-1\). Cauchy–Schwarz over subsets of size \(s\), followed by the elementary \(q\)-binomial identity, gives

\[
\sum_{\substack{I\subseteq\operatorname{Add}(\lambda)\\|I|=s}}
\prod_{i\in I}Q^{\lambda_i}U^{i-1}
\le
\frac{(QU)^{s(s-1)/2}}
{\sqrt{(Q^2;Q^2)_s(U^2;U^2)_s}}.
\tag{15}
\]

For example, the first square sum is bounded by
\(\sum_{0\le a_1<\cdots<a_s}Q^{2(a_1+\cdots+a_s)}
=Q^{s(s-1)}/(Q^2;Q^2)_s\); the second is identical with \(U\). Therefore

\[
\boxed{
\sum_{\substack{I\subseteq\operatorname{Add}(\lambda)\\|I|=s}}
\|\Delta_Ia_{N,\lambda}\|_{Q,U}
\le
\mathcal B(Q,U)
\frac{(1+QU)^s(QU)^{s(s-1)/2}}
{\sqrt{(Q^2;Q^2)_s(U^2;U^2)_s}}.
}
\tag{16}
\]

This bound is independent of rank, degree, and the number of available corners.

## Gaussian-binomial row packet

An ordinary repeated forward difference does not preserve the rank-order vanishing in (14). The appropriate packet is

\[
\mathcal D_{i,d}
=\prod_{a=0}^{d-1}(q^a-E_i),
\qquad \mathcal D_{i,0}=1.
\tag{17}
\]

Assume \(\lambda+d e_i\) is a partition, so every term in this row packet is defined on a partition. Then

\[
\boxed{
\mathcal D_{i,d}\mathcal A_\lambda
=
\mathcal A_\lambda\,
q^{\binom d2}(\xi x_i)^d
\frac{(qu;q)_d}{(\xi qux_i;q)_d}.
}
\tag{18}
\]

To prove this, use (12) for \(d=1\). If the formula holds at \(d\), apply \(q^d-E_i\), noting that \(E_i x_i=qx_i\). Relative to its previous value, the shifted expression has factor
\[
q^d\frac{1-\xi x_i}{1-\xi q^{d+1}u x_i}.
\]
Subtracting it from \(q^d\) supplies
\[
\frac{q^d\xi x_i(1-q^{d+1}u)}
{1-\xi q^{d+1}u x_i},
\]
which proves the next case.

The \(d\) new denominator sites are \((\lambda_i+a,i)\), \(1\le a\le d\). They are distinct and absent from \(\mathscr B_\lambda\). Consequently,

\[
\boxed{
\|\mathcal D_{i,d}a_{N,\lambda}\|_{Q,U}
\le
\mathcal B(Q,U)\,
Q^{d\lambda_i+\binom d2}U^{d(i-1)}
(-QU;Q)_d,
\qquad
\mathcal D_{i,d}a_{N,\lambda}=0\quad(N<d).
}
\tag{19}
\]

In particular, \((-QU;Q)_d\le(-QU;Q)_\infty<\infty\), independently of \(d\).

More generally, let \(\mathbf d=(d_i)\) have finite support, and require every vector \(0\le e_i\le d_i\) to give a partition \(\lambda+\mathbf e\). Equivalently, for each active row \(i>1\), require \(\lambda_i+d_i\le\lambda_{i-1}\). Write \(D=\sum_i d_i\). The row packets commute and (18) tensorizes:

\[
\boxed{
\left(\prod_i\mathcal D_{i,d_i}\right)\mathcal A_\lambda
=
\mathcal A_\lambda\,\xi^D
q^{\sum_i[d_i\lambda_i+\binom{d_i}{2}]}
u^{\sum_i d_i(i-1)}
\prod_i
\frac{(qu;q)_{d_i}}
{(\xi q^{\lambda_i+1}u^i;q)_{d_i}}.
}
\tag{20}
\]

All new denominator sites remain distinct and fresh. Thus

\[
\boxed{
\left\|\left(\prod_i\mathcal D_{i,d_i}\right)a_{N,\lambda}\right\|_{Q,U}
\le
\mathcal B(Q,U)\,
Q^{\sum_i[d_i\lambda_i+\binom{d_i}{2}]}
U^{\sum_i d_i(i-1)}
\prod_i(-QU;Q)_{d_i},
}
\tag{21}
\]

and the packet vanishes if \(N<D\). For at most \(s\) active rows, its last product is at most \((-QU;Q)_\infty^s\), while
\[
\sum_i\binom{d_i}{2}\ge\frac{D^2}{2s}-\frac D2.
\]
This exhibits Gaussian decay in packet order at fixed row count, with no cost depending on the original row lengths.

For nonempty \(\lambda\), the new sites have weights at most \(w_\lambda\). The argument of (10) consequently improves the right side of (21) by replacing \(\mathcal B(Q,U)\) with
\[
\mathcal B(Q^\theta,U^\theta)
w_\lambda^{(1-\theta)(N-D)}
\qquad(N\ge D).
\tag{22}
\]
All other factors in (21) remain at the original radii.

## Vertical Pieri chain

The eigenvalue is invariant under \(q\leftrightarrow u\), \(\lambda\leftrightarrow\lambda'\). Thus a vertical chain has the transposed packet even when the independent row cube is inadmissible.

Specifically, suppose \(\lambda_i=\cdots=\lambda_{i+d-1}=j\), with row \(i\) addable. Let \(F_a\) be the eigenvalue after adding one box to each of rows \(i,\ldots,i+a-1\), and let \(E\) shift this sequence. Every \(F_a\), \(0\le a\le d\), is a valid partition eigenvalue. With \(x=q^j u^{i-1}\),

\[
\boxed{
\left[\prod_{a=0}^{d-1}(u^a-E)\right]F_0
=
\mathcal A_\lambda\,
u^{\binom d2}(\xi x)^d
\frac{(qu;u)_d}{(\xi qux;u)_d}.
}
\tag{23}
\]

The same positive-lattice argument bounds its rank-\(N\) coefficient norm by

\[
\mathcal B(Q,U)\,
Q^{dj}U^{d(i-1)+\binom d2}
(-QU;U)_d,
\tag{24}
\]

with vanishing for \(N<d\). This is a finite vertical Pieri chain estimate, not a bound on the full Pieri transition matrix.

## Ordinary forward difference

For comparison, let \(\Delta_i=1-E_i\). Newton interpolation at \(0,1-q,\ldots,1-q^{d-1}\) gives
\[
\Delta_i^d
=\sum_{j=1}^d
h_{d-j}(1-q,1-q^2,\ldots,1-q^j)\,
\mathcal D_{i,j},
\qquad d\ge1.
\tag{25}
\]
Here \(h_m\) is the ordinary complete homogeneous polynomial in the displayed finite alphabet. Assuming the length-\(d\) row packet is admissible, (19) implies
\[
\|\Delta_i^d a_{N,\lambda}\|_{Q,U}
\le
\mathcal B(Q,U)
\sum_{j=1}^d
\binom{d-1}{j-1}2^{d-j}
Q^{j\lambda_i+\binom j2}U^{j(i-1)}
(-QU;Q)_j.
\tag{26}
\]
Thus ordinary differences retain at least the first box weight, with the conversion loss explicit. They cannot satisfy the packet rank cutoff: already
\[
[\xi]\,\Delta_i^d\mathcal A_\lambda
=x_i(1-qu)(1-q)^{d-1}.
\]

## Scope

The complete grand scalar is essential in every positive boundary product above. The raw ratio eigenvalue need not have this positivity. Equations (7), (10), (16), and (21) control the exact complete eigenvalues and their displayed finite differences uniformly in source degree. They supply possible long-row and long-column cancellation factors before taking a source norm. The unresolved step is to retain these factors in the ordinary Macdonald expansion at \(t=u^{-1}\), including cancellation of its mixed-parameter resonance denominators. No bounded-row source-strip theorem or full matrix norm follows solely from these spectral estimates.
