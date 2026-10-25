# Triangular frequency comparison in the optical coefficient block

Date: 2026-10-25. Batch 45. Each of the two internal color blocks of the positive escaping-cell pencil admits an exact comparison with its zero-frequency block after an explicit positive diagonal scaling. Their finite triangular resolvents inherit the comparison. Thus the full-frequency M-matrix question reduces to the positive return operator between the two colors. No entrywise comparison of that return operator, or uniform growing-catalog spectral theorem, is asserted here.

The [entry](../ENTRY.md) was reread in full. This is a new analytic calculation using the [positive coefficient pencil](finite-beta-escape-positive-coefficient-schur-44.md); no previous certificate is rerun. The actual positive stationary branch remains an input. Its [annulus and cross-resultant bound](finite-beta-positive-escape-annulus-45.md) supplies additional quantitative information but does not by itself establish optical invertibility.

## Optical block in deficit order

Let \(1\le n\le k\), \(l=n+k\), \(\lambda=1+\delta\), and assume an actual stationary cell has

\[
A(z)=z^n-\sum_{p=1}^n\alpha_pz^{n-p},
\qquad
B(z)=z^k+\sum_{q=1}^{k-1}\beta_qz^{k-q}-1,
\qquad \alpha_p,\beta_q\ge0,
\tag{1}
\]

with \(\alpha_n=\eta\) and \(\beta_0=1\). Retain the two constant-coefficient directions \(A_0,B_0\), and order the remaining directions by \(\alpha_p\), \(1\le p<n\), and \(\beta_h\), \(1\le h<k\). These are a simultaneous row and column reordering of the optical principal block of
\(\mathcal D_\theta=-H_\theta\operatorname{diag}(-I_n,I_k)\).

Put

\[
\begin{aligned}
d&=k\delta, &e&=n\delta, &c&=l\lambda,\\
D^A_p(\theta)&=(n-p+\theta)(p-d-\theta),\\
D^B_h(\theta)&=(h-\theta)(k-h-e+\theta).
\end{aligned}
\tag{2}
\]

Throughout

\[
0\le\theta\le\tfrac12,
\qquad 0\le\delta<\frac1{2k},
\tag{3}
\]

all pivots in (2) are strictly positive. Divide each optical row by its pivot. The resulting matrix is exactly

\[
\mathcal O_\theta=
\begin{pmatrix}
I-U^A_\theta&-V_\theta\\
-W_\theta&I-U^B_\theta
\end{pmatrix}.
\tag{4}
\]

Every entry of the four displayed kernels is nonnegative. Their nonzero entries are

\[
(U^A_\theta)_{pr}
=\beta_{k+p-r}
\left(1+\frac{c(r-p)}{D^A_p(\theta)}\right),
\qquad p<r<n,
\tag{5}
\]

\[
(U^B_\theta)_{hq}
=\alpha_{h-q}
\left(1+\frac{c(h-q)}{D^B_h(\theta)}\right),
\qquad 1\le q<h<k,
\tag{6}
\]

\[
(V_\theta)_{pq}
=\alpha_{k+p-q}
\left(1+\frac{c(k-q+\theta)}{D^A_p(\theta)}\right),
\tag{7}
\]

and

\[
(W_\theta)_{hr}
=\beta_{h-r}
\left(1+\frac{c(r-\theta)}{D^B_h(\theta)}\right).
\tag{8}
\]

An entry is zero whenever its coefficient index lies outside its declared range; \(\alpha_n=\eta\) and \(\beta_0=1\) are allowed in these formulas. The indices of \(V\) range over \(1\le p<n\), \(1\le q<k\), and those of \(W\) over \(1\le h<k\), \(1\le r<n\).

To obtain (5)–(8), use the exact coefficient weights of the full Bloch pencil. In an \(A_p\) row, with \(r+q=k+p\), their magnitudes are
\(D^A_p+c(r-p)\) for an \(A\)-variation and
\(D^A_p+c(r-p+\theta)\) for a \(B\)-variation. In a \(B_h\) row, with \(r+q=h\), they are
\(D^B_h+c(r-\theta)\) and \(D^B_h+cr\), respectively. No frequency expansion is taken.

The first internal kernel is strictly upper triangular and the second strictly lower triangular in these deficit orders. Consequently

\[
R^A_\theta=(I-U^A_\theta)^{-1}
=\sum_{j=0}^{n-2}(U^A_\theta)^j,
\qquad
R^B_\theta=(I-U^B_\theta)^{-1}
=\sum_{j=0}^{k-2}(U^B_\theta)^j
\tag{9}
\]

are finite sums of nonnegative matrices. Empty blocks when \(n=1\) or \(k=1\) are interpreted in the usual way.

## Positive diagonal comparison

Define

\[
\varphi_A(p)=\frac{\Gamma(p-d-\theta)}{\Gamma(p-d)},
\qquad
\varphi_B(h)=\frac{\Gamma(h+1)}{\Gamma(h+1-\theta)},
\tag{10}
\]

and let \(\Phi_A,\Phi_B\) be the corresponding diagonal matrices. All Gamma arguments are positive under (3). At \(\theta=0\), both scales are the identity.

For \(r>p\), the integer shift formula gives

\[
\frac{\varphi_A(r)}{\varphi_A(p)}
=\prod_{j=0}^{r-p-1}
\frac{p-d-\theta+j}{p-d+j}
\le\frac{p-d-\theta}{p-d}.
\tag{11}
\]

Every factor is in \((0,1]\). Therefore

\[
\begin{aligned}
\left(1+\frac{c(r-p)}{D^A_p(\theta)}\right)
\frac{\varphi_A(r)}{\varphi_A(p)}
&\le
1-\frac\theta{p-d}
+\frac{c(r-p)}{(n-p+\theta)(p-d)}\\
&\le
1+\frac{c(r-p)}{(n-p)(p-d)}.
\end{aligned}
\tag{12}
\]

Multiplication by the nonnegative coefficient in (5) proves the entrywise inequality

\[
\boxed{\Phi_A^{-1}U^A_\theta\Phi_A\le U^A_0.}
\tag{13}
\]

Similarly, for \(q<h\),

\[
\frac{\varphi_B(q)}{\varphi_B(h)}
=\prod_{j=q+1}^{h}\frac{j-\theta}{j}
\le\frac{h-\theta}{h}.
\tag{14}
\]

Using (6),

\[
\begin{aligned}
\left(1+\frac{c(h-q)}{D^B_h(\theta)}\right)
\frac{\varphi_B(q)}{\varphi_B(h)}
&\le
1-\frac\theta h
+\frac{c(h-q)}{h(k-h-e+\theta)}\\
&\le
1+\frac{c(h-q)}{h(k-h-e)}.
\end{aligned}
\]

Thus

\[
\boxed{\Phi_B^{-1}U^B_\theta\Phi_B\le U^B_0.}
\tag{15}
\]

Powers preserve entrywise inequalities between nonnegative matrices. The finite sums (9) consequently imply

\[
\boxed{
\Phi_A^{-1}R^A_\theta\Phi_A\le R^A_0,
\qquad
\Phi_B^{-1}R^B_\theta\Phi_B\le R^B_0.
}
\tag{16}
\]

These are exact inequalities at the same stationary cell and the same coupling. They require no small norm for an internal triangular block.

## The remaining positive return operator

The entire optical block is a nonsingular M-matrix if and only if

\[
\boxed{
\rho\!\left(R^A_\theta V_\theta R^B_\theta W_\theta\right)<1.
}
\tag{17}
\]

This is the standard positive splitting criterion, here obtained directly by eliminating \(I-U^B_\theta\) and then using the invertible M-matrix \(I-U^A_\theta\). If (17) holds, the inverse follows from a convergent nonnegative Neumann series. Conversely, a positive supersolution for the optical M-matrix gives a strict positive supersolution for the return operator, hence spectral radius less than one. For \(n=1\), the return operator is empty and the optical block is triangular automatically.

After the diagonal changes (10), its two internal resolvents are bounded by their stationary counterparts. The cross maps remain

\[
\widetilde V_\theta=\Phi_A^{-1}V_\theta\Phi_B,
\qquad
\widetilde W_\theta=\Phi_B^{-1}W_\theta\Phi_A.
\tag{18}
\]

Their Gamma factors compensate only along connected paths. Separate entrywise suprema generally lose that index dependence. In particular, (13) and (15) do not establish
\(\rho(R^A_\theta V_\theta R^B_\theta W_\theta)\le
\rho(R^A_0V_0R^B_0W_0)\).

The [column-normalized log-convexity theorem](finite-beta-optical-frequency-log-convexity-45.md) now reduces qualitative optical M-matrix positivity on this whole interval to the two endpoint conditions at \(\theta=0,1/2\). The [cross-feedback envelope](finite-beta-bloch-cross-feedback-envelope-45.md) supplies a compatible quantitative sufficient condition using (16). Neither endpoint condition has been established uniformly over the growing catalog.

The [real positive-cell existence theorem](finite-beta-positive-cell-degree-continuation-45.md) supplies at least one separated positive stationary solution for every coprime pair and \(0<\delta<1/k\). It allows an interior stationary Jacobian singularity and does not identify an analytic branch along the actual complex path. The [positive signed multiplication inverse](finite-beta-positive-sylvester-matrix-45.md) also does not settle the optical condition.

The remaining task is a positive return-cycle or endpoint estimate compatible with the stationary overlap or harmonic-trace budget. Establishing it would control the optical block while retaining the two constant-coefficient directions for the [final Schur scalar](finite-beta-escape-final-schur-scalar-45.md). The original acoustic factor and coefficient-to-root and logarithmic gauges must still be restored there; none is removed by the comparison proved above.
