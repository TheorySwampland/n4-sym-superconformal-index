# A general Bloch normal form for the escaping cell

Date: 2026-10-25. Batch 44. For every \(1\le n\le k\), the physical boundary \(\lambda=1\) has one local escaping relative cell, after common root scaling is identified. Its normalized Bloch determinant extends analytically through the degenerate cell and has the exact boundary value

\[
P_{\rm esc}(s,1)=sU_n(s)U_k(s),
\qquad
U_m(s)=\prod_{j=1}^{m-1}\bigl(s+j(j+1)\bigr).
\tag{1}
\]

Writing \(l=n+k\), \(g=\gcd(n,k)\), its nearby nonacoustic zero satisfies

\[
\boxed{
s=\frac{l^2}{g}(\lambda-1)+O((\lambda-1)^2).
}
\tag{2}
\]

This is an analytic all-size endpoint statement. The remainder in (2) is not uniform in \(n,k\), and (2) does not locate the full zero curve on \(0<s\le1/4\). It also does not identify the zero-coupling word of this local branch without a continuation argument. Those distinctions are essential for the proposed growing-catalog application.

The inputs are the existing [positive boundary-multiplicity recursion](finite-beta-cell-boundary-multiplicity-30.md), [cell continuation equation](finite-beta-varying-coupling-cell-continuation-35.md), [coefficient Bloch pencil](finite-beta-quasipolynomial-bloch-pencil-38.md), and [finite-coupling relative-collision bound](finite-beta-bloch-branch-norm-degree-42.md). No previous calculation is rerun. The [entry](../ENTRY.md) was reread in full. This is a new analytic derivation with no computation subprocess or independent review; the deduction awaits separate independent review.

## The unique local escape

The root-force equation is

\[
\sum_{j\ne i}\frac{w_i+w_j}{w_i-w_j}=-\lambda h_i,
\qquad h_i=k\text{ on }A,\quad h_i=-n\text{ on }B.
\tag{3}
\]

At a valuation split as \(\lambda\to1\), sum (3) over the smaller roots. If this subset has \(r\) minority roots and \(q\) majority roots, with \(m=r+q\), its necessary resonance is

\[
m(l-m)=kr-nq.
\]

The nonnegative identity

\[
m(l-m)-(kr-nq)
=r(n-r)+q(k-q)+2q(n-r)
\tag{4}
\]

shows that a proper nonempty subset must be all \(n\) minority roots and no majority root. A further inner split of \(r<n\) minority roots would require \(r(l-r)=kr\), hence \(r=n\), a contradiction. The relative-collision bound excludes a finer collision at a common valuation. The inner and outer limiting force equations are therefore the uniform \(n\)-root and \(k\)-root equations.

In the common-scale chart \(B(0)=-1\), every escape approaches

\[
A=z^n,\qquad B=z^k-1.
\tag{5}
\]

Set \(\eta=-A(0)\), \(\delta=\lambda-1\). Eliminate the other \(n+k-2\) coefficients using all stationary coefficient equations except the coefficient of \(z^{n-1}\) in the cell equation. The elimination Jacobian at (5) has determinant

\[
D_0=
\prod_{i=1}^{n-1}i(n-i)
\prod_{j=1}^{k-1}j(j-k)
=(-1)^{k-1}\bigl[(n-1)!(k-1)!\bigr]^2\ne0.
\tag{6}
\]

Thus the eliminated coefficients are analytic in \((\eta,\delta)\). The remaining equation, denoted \(R\), obeys

\[
R(0,\delta)=-nk\delta.
\tag{7}
\]

Let \(d=k/g\). The positive boundary theorem supplies

\[
R(\eta,0)=l\gamma_{n,k}\eta^d+O(\eta^{2d}),
\qquad \gamma_{n,k}>0.
\tag{8}
\]

For \(n=k\), the same formula uses \(d=1\), \(\gamma_{n,n}=n\). Common root rotations \(\mu^k=1\) preserve the chart and send \(\eta\) to \(\mu^n\eta\). Their image has order \(d\). Uniqueness of elimination makes \(R\) analytic in \(\eta^d\), so (7)–(8) and the implicit-function theorem give

\[
\boxed{
\delta=\kappa_{n,k}\eta^d+O(\eta^{2d}),
\qquad
\kappa_{n,k}=\frac{l\gamma_{n,k}}{nk}>0.
}
\tag{9}
\]

The \(d\) values of \(\eta\) at a small nonzero \(\delta\) are related by the residual common rotations. They are one relative cell, not \(d\) distinct physical branches. The stabilizing subgroup has order \(g\); the local polynomials are polynomials in \(z^g\). The quotient coordinate \(x=\eta^d\) is analytic and unramified in \(\delta\), because the coefficient in (9) is nonzero. Equation (5) therefore exhausts all local escaping relative branches.

## Full boundary polynomial

The Sylvester multiplication map stays invertible at (5):

\[
\det K\longrightarrow(-1)^n\ne0.
\]

Consequently the normalized polynomial defined by

\[
\det\mathcal B_\theta
=\frac{\det H_\theta}{\det K}
=(-1)^l sP(s,\lambda),
\qquad s=\theta(1-\theta),
\tag{10}
\]

is analytic in \(\eta\), coefficientwise in \(s\). It is invariant under common root scaling, hence analytic in \(x=\eta^d\) and therefore in \(\delta\). This statement concerns the normalized determinant; the finite physical cell itself escapes at \(\delta=0\).

In root coordinates, \(\mathcal B_\theta\) tends to an upper block triangular matrix. Its diagonal blocks are the uniform \(n\)-root and \(k\)-root Bloch matrices. The inner-to-outer off-diagonal entries tend to \(-2\theta\), and the reverse entries tend to zero. Each uniform block has determinant \((-1)^m sU_m(s)\). Thus (10) gives exactly (1), with both cluster blocks and both limiting acoustic factors retained.

In particular, set

\[
A_*:=U_n(0)U_k(0)
=n!\,(n-1)!\,k!\,(k-1)!.
\tag{11}
\]

Then \(\partial_sP_{\rm esc}(0,1)=A_*>0\).

## Stationary derivative with its normalization

Use ascending coefficient order and let \(J\) be the stationary coefficient Jacobian determinant in the variables

\[
(A_0,A_1,\ldots,A_{n-1},B_1,\ldots,B_{k-1}),
\]

with output rows given by the coefficients of \(z^0,\ldots,z^{l-2}\) in the cell equation. Equivalently these are rows \(1,\ldots,l-1\) of \(H_0\). Let \(D\) be the elimination determinant from (6), before specialization. Moving the remaining row to the first position and using \(A_0=-\eta\) gives the exact Schur identity

\[
J=(-1)^nD\,\partial_\eta R.
\tag{12}
\]

The full coefficient translation vector is

\[
T=(nA-zA',\ kB-zB'),
\qquad T_{B_0}=-k.
\]

Row zero of \(H_0\) vanishes. Its derivative in frequency satisfies

\[
e_0^TH'_0T=-l^2A(0)B(0)=-l^2\eta.
\]

Expansion by that row, with the \(B_0\)-cofactor sign retained, yields

\[
\boxed{
P(0,\lambda)
=(-1)^{l+n}\frac{l^2}{k}
\frac{\eta J}{\det K}.
}
\tag{13}
\]

Equations (6), (8), (9), (12), and (13) cancel the otherwise unknown positive coefficient \(\gamma_{n,k}\). The result is

\[
\boxed{
\partial_\lambda P_{\rm esc}(0,1)
=-\frac{l^2}{g}A_*.
}
\tag{14}
\]

In particular the escaping stationary factor always has a simple zero in \(\lambda-1\), independently of other branches or a complete branch-norm calculation.

Combining (1) and (14), the local determinant has the normal form

\[
\frac{P_{\rm esc}(s,1+\delta)}{A_*}
=s-\frac{l^2}{g}\delta
+O(s^2+s\delta+\delta^2).
\tag{15}
\]

The coefficients are real. The implicit-function theorem gives a unique local real zero curve, with

\[
\lambda_*(s)=1+\frac{g}{l^2}s+O(s^2),
\qquad
\lambda_*(s)^2=1+\frac{2g}{l^2}s+O(s^2).
\tag{16}
\]

For every fixed \((n,k)\), a real coupling just above one therefore has a genuine nonzero-frequency Bloch zero on this regular local continuation. The lower frequency is

\[
\theta_-(\lambda)=\frac{l^2}{g}(\lambda-1)+O((\lambda-1)^2),
\]

and the other is its reflection. This includes the one-minority slope and the \((3,5)\) slope as special cases, without repeating their determinant calculations.

## A factorial coefficient bound

For coprime \(n<k\), the positive recursion gives a useful explicit lower bound for \(\kappa\). Its successive residues \(rn\bmod k\) visit every \(p=1,\ldots,k-1\) once. The strictly positive path factors are

\[
\frac{(n+2k-p)(l+p)}{p(k-p)}\quad(1\le p<n),
\qquad
\frac{(l-p)(n+p)}{p(k-p)}\quad(n\le p<k).
\tag{17}
\]

Their product \(L\) satisfies \(\gamma_{n,k}\ge nL\). Multiplying the factorial products and using (9) gives

\[
\boxed{
\kappa_{n,k}\ge
\frac{(2k+n-1)!\,(k+2n-1)!}
{(2k)!\,n!\,(2n-1)!\,(k-1)!}.
}
\tag{18}
\]

For fixed \(n\), this lower bound is asymptotic to

\[
\frac{2^{n-1}}{n!(2n-1)!}\,k^{3n-1}.
\]

For \(n/k\to\rho\in(0,1)\), its logarithm divided by \(k\) tends to

\[
\begin{aligned}
F(\rho)={}&(2+\rho)\log(2+\rho)
+(1+2\rho)\log(1+2\rho)-2\log2\\
&-\rho\log\rho-2\rho\log(2\rho)>0.
\end{aligned}
\tag{19}
\]

The positivity also follows directly from (17): its factors are respectively \(1+l(n+2k)/[p(k-p)]\) and \(1+nl/[p(k-p)]\). However \(F(\rho)\to0\) as \(\rho\to0\). Thus (18) supplies strong leading-coefficient growth at fixed positive density, but no density-uniform radius-ratio bound by itself.

## Remaining complete-frequency condition

The quantity \(\eta=-A(0)\) is a product of minority roots in a fixed outer gauge. Its leading estimate is not an upper bound for the largest minority-root radius. Nor does the local expansion (15) control its remainder at \(\delta\asymp l^{-2}\) uniformly in the cell size.

The growing-catalog route therefore still needs actual continuation of the chosen escaping branch to the required complex coupling path and a complete-frequency zero-location or clearance theorem, uniform over the catalog. In particular, the exact slope in (16) cannot alone bound the maximum of the zero curve on \(0<s\le1/4\). The [positive-coefficient Schur structure](finite-beta-escape-positive-coefficient-schur-44.md) provides an exact route to that remaining question, while the [common-metric obstruction](finite-beta-common-positive-metric-obstruction-44.md) rules out one simpler universal positive-metric argument.
