# Positive coefficient structure near the escaping branch

Date: 2026-10-25. Batch 44. The escaping real branch near \(\lambda=1\) has a positive coefficient chart whose eliminated fixed-point coefficients increase with the coupling. In that chart the complete Bloch coefficient matrix becomes a real Z-matrix throughout one half of the physical frequency interval. Here a Z-matrix means a real matrix with nonpositive off-diagonal entries; it need not be positive or invertible.

These facts provide a precise route to a two-dimensional Schur problem. They do not yet bound the positive fixed-point criticality or prove that the frequency-dependent eliminated block is an M-matrix over the required catalog. Actual branch continuation and a uniform complete-frequency zero-location or clearance theorem remain open.

The inputs are the [positive boundary recursion](finite-beta-cell-boundary-multiplicity-30.md), [full coefficient pencil](finite-beta-quasipolynomial-bloch-pencil-38.md), and [general escape normal form](finite-beta-general-escape-bloch-normal-form-44.md). The [entry](../ENTRY.md) was reread in full. This is a new analytic derivation, with no computation subprocess, previous-certificate rerun, or independent review. The deduction awaits separate independent review.

## Positive elimination chart

Let \(1\le n\le k\), \(l=n+k\), \(\lambda=1+\delta\), and use

\[
\begin{aligned}
A(z)&=z^n-\sum_{p=1}^{n}\alpha_pz^{n-p},
&\alpha_n&=\eta,\\
B(z)&=z^k+\sum_{q=1}^{k-1}\beta_qz^{k-q}-1.
\end{aligned}
\tag{1}
\]

Put \(\beta_0=1\). The coefficient weights are

\[
\begin{aligned}
W_\delta(p,q)
&=(n+2k)p+kq-(p+q)^2+\delta(kp-nq),\\
W_0(p,q)&=p(n-p)+(k-q)(2p+q).
\end{aligned}
\tag{2}
\]

The equations other than deficit \(k\) have the exact fixed-point form

\[
\boxed{
\alpha_p=
\sum_{\substack{p<i\le n\\j=k+p-i}}
\frac{W_\delta(i,j)}{(n-p)(p-k\delta)}
\alpha_i\beta_j,
\qquad1\le p<n,
}
\tag{3}
\]

and

\[
\boxed{
\beta_h=
\frac{W_\delta(h,0)}{h(k-h-n\delta)}\alpha_h
+\sum_{\substack{i+j=h\\i,j\ge1,\ i\le n}}
\frac{W_\delta(i,j)}{h(k-h-n\delta)}\alpha_i\beta_j,
\quad1\le h<k,
}
\tag{4}
\]

where \(\alpha_h=0\) for \(h>n\). For

\[
0\le\delta<1/k,
\tag{5}
\]

all displayed denominators are positive.

The coefficients in (3)–(4) are positive and increase with \(\delta\). This last assertion is stronger than positivity of \(W_\delta\), whose individual slopes can have either sign. For an \(\alpha_p\) coefficient, \(i+j=k+p\), direct differentiation gives

\[
\frac{d}{d\delta}
\frac{W_\delta(i,j)}{(n-p)(p-k\delta)}
=\frac{l(k+p)(i-p)}{(n-p)(p-k\delta)^2}>0.
\tag{6}
\]

For a \(\beta_h\) coefficient, \(i+j=h\), including its linear term when \(j=0\),

\[
\frac{d}{d\delta}
\frac{W_\delta(i,j)}{h(k-h-n\delta)}
=\frac{li(l-h)}{h(k-h-n\delta)^2}>0.
\tag{7}
\]

The coefficients at \(\delta=0\) are positive by the boundary recursion, so (6)–(7) prove the claim throughout (5).

For fixed \(\delta\) in (5), the elimination Jacobian at \(\eta=0\) is invertible. The analytic solutions \(\alpha_p(\eta,\delta)\), \(\beta_q(\eta,\delta)\) have nonnegative Taylor coefficients in \(\eta\), by the coefficientwise induction used in the boundary theorem. Equations (6)–(7) also make these coefficients nondecreasing in \(\delta\). Thus the minimal positive solution dominates its \(\delta=0\) counterpart wherever both series converge. These statements do not assert that their common convergence radius reaches the coupling required by the growing catalog.

## A scalar overlap bound

The remaining coefficient equation is exactly

\[
nk\delta
=\sum_{p=1}^{n}
\bigl[l(1+\delta)p-nk\delta\bigr]
\alpha_p\beta_{k-p}.
\tag{8}
\]

Define the nonnegative quantities

\[
\mathcal A=\sum_{p=1}^{n}\alpha_p\beta_{k-p},
\qquad
\mathcal H=\sum_{p=1}^{n}p\alpha_p\beta_{k-p}.
\]

Then

\[
\boxed{
\frac{\delta}{1+\delta}
=\frac{l}{nk}\frac{\mathcal H}{1+\mathcal A}.
}
\tag{9}
\]

Since \(\mathcal H\ge\mathcal A\), every positive solution in (5) satisfies

\[
\boxed{
\mathcal A\le
\frac{nk\delta}{l(1+\delta)-nk\delta}.
}
\tag{10}
\]

The denominator is positive under (5). In the proposed scale \(\delta=t/l^2\), with bounded \(t>0\), this gives \(\mathcal A=O_t(l^{-1})\), uniformly in the color fraction, on any such positive solution. It bounds this coefficient overlap. It is not yet a bound on the fixed-point Jacobian, the largest minority-root radius, or the full Bloch inverse.

## Exact Z-matrix form of the full pencil

Use ascending indices \(i\) for an \(A\)-variation column and \(j\) for a \(B\)-variation column. The corresponding coefficient weights in output row \(i+j\) are

\[
\begin{aligned}
F_A(i,j)&=(i+j+\theta)(i+j+\theta-l)
+\lambda\{k(i+\theta)-nj\},\\
F_B(i,j)&=(i+j+\theta)(i+j+\theta-l)
+\lambda\{ki-n(j+\theta)\}.
\end{aligned}
\tag{11}
\]

Let \(S=\operatorname{diag}(-I_n,I_k)\) on the variation columns and define

\[
\mathcal D_\theta=-H_\theta S.
\tag{12}
\]

Order columns as \(A_0,\ldots,A_{n-1},B_0,\ldots,B_{k-1}\), and output rows by increasing degree. The distinguished diagonal entries occur in row \(i\) for \(A_i\) and row \(n+j\) for \(B_j\).

Suppose the actual cell has the nonnegative coefficients in (1), and

\[
0<\theta\le1/2,
\qquad 0\le\delta<1/(2k).
\tag{13}
\]

Then every off-diagonal entry of \(\mathcal D_\theta\) is nonpositive. To see this for an \(A_i\)-column, put \(x=i+\theta\). The function \(F_A(i,j)\) is convex in \(j\), while

\[
F_A(i,0)=x(x-n+k\delta)<0,
\qquad
F_A(i,k)=(x-n)(x+k(2+\delta))<0.
\]

Thus it is negative for every \(0\le j\le k\). The factor \(B_0=-1\) gives its positive diagonal entry; all other \(B_j\) are nonnegative and give nonpositive off-diagonal entries in (12).

For a \(B_j\)-column, put \(y=j+\theta\). The function \(F_B(i,j)\) is convex in \(i\). At the ends of the off-diagonal range \(0\le i\le n-1\),

\[
F_B(0,j)=y(y-k-2n-n\delta)<0,
\]

and

\[
F_B(n-1,j)
=y\bigl[y-k-n\delta-2\bigr]
+(n-1)(k\delta-1)<0.
\]

The lower coefficients of \(A\) are nonpositive, so \(-A_iF_B(i,j)\le0\) off the diagonal. This proves the Z-matrix assertion without discarding any of the \(l\) coefficient directions.

All diagonal entries except possibly the \(B_0\) entry are positive. That exceptional entry is

\[
-(\theta-k)(\theta-n\delta).
\tag{14}
\]

Its sign can change at the low-frequency scale. The Z-matrix claim therefore cannot be replaced by an assertion of positivity or M-matrix invertibility.

## The remaining two-dimensional Schur problem

Keep the two columns and matching rows associated with \(A_0\) and \(B_0\), and denote the remaining \((l-2)\)-dimensional block of \(\mathcal D_\theta\) by \(\mathcal M_\theta\). At \(\theta=0\), up to fixed index permutations, this block is the Jacobian of the eliminated positive equations (3)–(4). In fixed-point notation it has the form

\[
\mathcal M_0=D_{\rm diag}(I-\partial_xT_\delta),
\qquad D_{\rm diag}>0,
\qquad \partial_xT_\delta\ge0.
\tag{15}
\]

On the analytic minimal positive branch before its positive fixed-point criticality, this is a nonsingular M-matrix. Differentiation in the positive source \(\eta\) gives a positive supersolution on each sourced irreducible component. At the critical radius that argument can lose its finite derivative and its strict margin. The denominator condition \(\delta<1/k\) alone does not rule out such criticality.

If \(\mathcal M_\theta\) can be controlled throughout (13), exact elimination leaves a \(2\times2\) Schur matrix and the explicit determinant factor \(\det\mathcal M_\theta\). The two remaining directions retain the acoustic translation and the additional soft mode created by the split cell. The transformation (12) changes only an overall determinant sign. It does not alter physical zeros; norm estimates must still restore the coefficient-to-root and logarithmic Bloch gauges.

The missing uniform step has two parts: continue the actual positive branch to \(\delta\asymp l^{-2}\) without an uncontrolled elimination criticality, and bound the frequency-dependent block and resulting Schur determinant for the complete interval \(0<\theta<1\). Frequency reflection reduces the latter to the half interval used above. The small overlap (10), monotone coefficient ratios (6)–(7), and the [exact boundary polynomial and slope](finite-beta-general-escape-bloch-normal-form-44.md) are concrete inputs, but none alone proves that step.

In particular, no full growing-catalog clearance theorem or affine scaling limit is claimed. The [common-positive-metric obstruction](finite-beta-common-positive-metric-obstruction-44.md) explains why simultaneous positive Hermitianization of the integer-spectrum interpolation matrices cannot replace this missing estimate.
