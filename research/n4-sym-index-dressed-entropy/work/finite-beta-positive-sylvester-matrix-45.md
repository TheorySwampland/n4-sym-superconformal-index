# Positive inverse of the signed multiplication map

Date: 2026-10-25. Batch 45. For any radially separated polynomial pair in the positive escape chart, the signed coefficient multiplication map is a nonsingular M-matrix. Its inverse, and the inverse of every principal submatrix, is entrywise nonnegative. This statement concerns the coefficient-to-product map, rather than the frequency-dependent optical block.

The [entry](../ENTRY.md) was reread in full. Inputs are the [positive coefficient chart](finite-beta-escape-positive-coefficient-schur-44.md), [positive-root annulus](finite-beta-positive-escape-annulus-45.md), and [real positive existence theorem](finite-beta-positive-cell-degree-continuation-45.md). The proof is algebraic and uses no computation or previous-certificate rerun.

## Sign and separation

Write

\[
A(z)=z^n-\sum_{i=0}^{n-1}a_i z^i,
\qquad
B(z)=z^k+\sum_{j=1}^{k-1}b_jz^j-1,
\qquad a_i,b_j\ge0,\quad a_0>0.
\tag{1}
\]

Let \(a>0\) and \(b>0\) be their unique positive roots, and assume

\[
a<b.
\tag{2}
\]

Every root of \(A\) has modulus at most \(a\), since a root \(z\) satisfies
\(|z|^n\le\sum_i a_i|z|^i\). Every root of \(B\) has modulus at least \(b\), since
\(1\le |z|^k+\sum_jb_j|z|^j\). The positive roots are unique by the strict monotonicity of the defining positive expressions after division by the highest power for \(A\), and directly for \(B\).

Use ascending coefficient columns, with the \(A\)-variation first and the \(B\)-variation second. Define the square multiplication map

\[
K(u,v)=uB+Av,
\qquad \deg u<n,\quad\deg v<k,
\qquad S=\operatorname{diag}(-I_n,I_k).
\tag{3}
\]

The output coefficients have degrees \(0,\ldots,n+k-1\). In the \(u_i\) column the matching diagonal is output degree \(i\), and in the \(v_j\) column it is degree \(n+j\). Therefore

\[
\boxed{L:=KS=I-Q,\qquad Q\ge0,\qquad Q_{ii}=0.}
\tag{4}
\]

Indeed, the two diagonal entries arise from \(-B_0=1\) and \(A_n=1\); all other entries are \(-B_j\) or \(A_i\), hence nonpositive.

## Positive homotopy

For \(0<t\le1\), introduce

\[
A_t(z)=z^n-t\sum_{i=0}^{n-1}a_i z^i,
\qquad
B_t(z)=t\left(z^k+\sum_{j=1}^{k-1}b_jz^j\right)-1.
\tag{5}
\]

The corresponding signed multiplication matrix is exactly

\[
K_tS=I-tQ.
\tag{6}
\]

Let \(a_t,b_t\) be the positive roots of (5). The same root-modulus argument gives

\[
\max_{A_t(z)=0}|z|\le a_t\le a<b\le b_t
\le\min_{B_t(z)=0}|z|.
\tag{7}
\]

Thus \(A_t\) and \(B_t\) have no common root. The multiplication map \(K_t\) is invertible: if \(uB_t+A_tv=0\), coprimality implies \(A_t\mid u\), which forces \(u=0\), and then \(v=0\). This proves

\[
\det(I-tQ)\ne0\qquad(0<t\le1).
\tag{8}
\]

By the Perron theorem, \(\rho(Q)\) is an eigenvalue of the nonnegative matrix \(Q\). If \(\rho(Q)\ge1\), taking \(t=1/\rho(Q)\) contradicts (8). Consequently

\[
\boxed{\rho(Q)<1,\qquad L^{-1}=\sum_{m=0}^{\infty}Q^m\ge0.}
\tag{9}
\]

Every principal submatrix \(Q_I\) has \(\rho(Q_I)\le\rho(Q)\), so all principal submatrices of \(L\) also have nonnegative inverses. Positive diagonal changes of coefficient gauge preserve these conclusions.

The proof requires only the coefficient signs and separation (2). Stationarity is used by the annulus theorem to supply that separation on a positive stationary solution. The degree-continuation theorem supplies at least one such solution for each coprime pair and \(0<\delta<1/k\), while permitting a singular stationary Jacobian.

## Relation to the Bloch pencil

The exact coefficient pencil has frequency expansion

\[
H_\theta=H_0+\theta H'_0+\theta^2K.
\tag{10}
\]

Hence the signed pencil used for optical elimination obeys

\[
\boxed{
\mathcal D_\theta=-H_\theta S
=\mathcal D_0+\theta\mathcal D'_0-\theta^2L,
\qquad L^{-1}\ge0.
}
\tag{11}
\]

The coefficient of the quadratic frequency term is thus itself a nonsingular M-matrix after its displayed minus sign is removed. This does not imply that the optical principal block of \(\mathcal D_\theta\) is an M-matrix: the constant and linear frequency coefficients remain essential.

The [annulus note](finite-beta-positive-escape-annulus-45.md) separately gives a polynomial bound on \(\|K^{-1}\|\) in a root-normalized coefficient gauge. Equation (9) adds an order structure, not a new uniform spectral margin. The [optical frequency theorem](finite-beta-optical-frequency-log-convexity-45.md) still requires the two endpoint optical M-matrix conditions, and the [final Schur scalar](finite-beta-escape-final-schur-scalar-45.md) still requires a positive-frequency feedback bound. No actual complex-path clearance is asserted here.
