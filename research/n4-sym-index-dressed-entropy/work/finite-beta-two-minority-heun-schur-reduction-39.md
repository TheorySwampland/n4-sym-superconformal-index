# A minority-size Schur reduction and the two-root Heun obstruction

Date: 2026-10-25. The exact frozen coefficient pencil admits a Schur reduction to the smaller color count throughout \(|\lambda|<1\). For two minority roots, this leaves a \(2\times2\) determinant with an explicit nonzero eliminated factor. The stationary quadratic cell is governed by a tridiagonal accessory eigenproblem. Its accessory values are real and simple for real \(-1<\lambda<1\), but its differential equation has genuine logarithmic singularities that obstruct direct reuse of the one-minority Gauss–Whipple calculation.

These reductions preserve the full \(l=n+k\) coefficient dimension and its acoustic factor. They do not prove all-frequency Bloch nonvanishing for a general two-minority branch or for middle color fractions. This targeted continuation uses the [general Bloch pencil](finite-beta-quasipolynomial-bloch-pencil-38.md), the [cell continuation equation](finite-beta-varying-coupling-cell-continuation-35.md), and the [one-minority positive expansion](finite-beta-one-minority-bloch-positive-expansion-39.md). The deduction awaits separate independent review.

## Minority-size determinant

Let \(A(z)=\sum_{i=0}^n A_i z^i\) and \(B(z)=\sum_{j=0}^kB_jz^j\) be a regular cell, with \(A_n=B_k=1\), \(A_0B_0\ne0\), and \(l=n+k\). The coefficient domain consists of all \(\deg\alpha<n\), \(\deg\beta<k\). No coefficient direction is discarded.

For the column \(\beta=z^j\), the coefficient of \(z^{j+i}\) in \(H_t\) is

\[
A_i\left[(j+i+t)(j+i+t-l)
+\lambda\{ki-n(j+t)\}\right].
\tag{1}
\]

For the column \(\alpha=z^h\), its coefficient at \(z^r\) is

\[
B_{r-h}\left[(r+t)(r+t-l)
+\lambda\{k(h+t)-n(r-h)\}\right],
\tag{2}
\]

with out-of-range coefficients set to zero. The corresponding columns of \(K\) have coefficients \(A_i\) and \(B_{r-h}\).

Order the domain as \((\beta,\alpha)\) and split the target into its first \(k\) and last \(n\) monomials. Write

\[
H_t=\begin{pmatrix}T_H&C_H\\F_H&E_H\end{pmatrix},
\qquad
K=\begin{pmatrix}T_K&C_K\\F_K&E_K\end{pmatrix}.
\]

The \(k\times k\) block \(T_H\) is lower triangular, with diagonal

\[
A_0 L_j,
\qquad L_j=(j+t)(j+t-l-n\lambda),
\qquad 0\le j<k.
\tag{3}
\]

For \(0<t\le1\), \(|\lambda|<1\), these entries are nonzero: \(j+t>0\) and \(l-j-t\ge n>n|\lambda|\). The block \(T_K\) has diagonal \(A_0\). Define the \(n\times n\) Schur complements

\[
S_H=E_H-F_HT_H^{-1}C_H,
\qquad
S_K=E_K-F_KT_K^{-1}C_K.
\]

Coprimality of \(A,B\) makes \(K\), and hence \(S_K\), invertible. The exact determinant quotient is

\[
\boxed{
\frac{\det H_t}{\det K}
=\left[\prod_{j=0}^{k-1}(j+t)(j+t-l-n\lambda)\right]
\frac{\det S_H(t,\lambda)}{\det S_K}.
}
\tag{4}
\]

Thus every interior-frequency zero inside the coupling disk lies in the remaining \(n\times n\) determinant. This conclusion is conditional on the chosen regular cell branch; it does not assert that every complex-disk branch is free of stationary discriminant points.

There is a complementary chart valid at \(t=0\). Use the last \(k\) target rows for the \(\beta\)-block. Its triangular diagonal is

\[
U_j=(j+t-k)(j+t+n-n\lambda),
\qquad 0\le j<k,
\tag{5}
\]

which is nonzero for \(0\le t<1\), \(|\lambda|<1\). The two Schur charts therefore cover the entire closed frequency interval. The common row and column permutations cancel in the quotient. Neither chart removes translation: the full determinant still has the identity

\[
\det J(t)=\left(\frac{4\pi^2}{l^2}\right)^l
\frac{\det H_t}{\det K},
\qquad
\frac{\det H_t}{\det K}=t(1-t)\,\mathcal P(t(1-t)).
\tag{6}
\]

When the stationary cell is nondegenerate, the acoustic zero at each endpoint is simple. The Schur complement in a chart regular at that endpoint retains this zero. Exchanging the two colors and replacing \(\lambda\) by \(-\lambda\) allows the determinant size in (4) to be \(\min(n,k)\).

For \(n=2\), the eliminated block has bandwidth three, and (4) is exactly a \(2\times2\) target. The coefficients of this remaining matrix depend on the actual quadratic branch. The one-minority positive scalar expansion does not supply its sign or zero set.

## Quadratic stationary equation

Now put \(n=2\), \(l=k+2\). Common root scaling permits the local normalization

\[
A(z)=z^2+az+1.
\]

The exact cell equation is equivalent to

\[
\begin{aligned}
z(z^2+az+1)B''
&+\bigl[(3-k-2\lambda)z^2
+(1-k-2\lambda)az-(k+1+2\lambda)\bigr]B'\\
&+\bigl[2k(\lambda-1)z-(k+1-k\lambda)a\bigr]B=0.
\end{aligned}
\tag{7}
\]

For a regular quadratic, this is a Heun equation at \(0,r_1,r_2,\infty\), where \(r_1,r_2\) are the roots of \(A\). Unlike the one-minority equation, it includes an accessory parameter \(a\) that is determined by polynomial termination.

Writing \(B=\sum_{j=0}^k b_jz^j\), with \(b_{-1}=b_{k+1}=0\), gives the exact recurrence

\[
\begin{aligned}
0={}&(j+1)(j-k-1-2\lambda)b_{j+1}\\
&+a\bigl[j(j-k-2\lambda)-k-1+k\lambda\bigr]b_j\\
&+(j-k-1)(j+1-2\lambda)b_{j-1},
\qquad 0\le j\le k.
\end{aligned}
\tag{8}
\]

This is a tridiagonal generalized eigenproblem of dimension \(k+1\) for \(a\). It concerns the stationary cell; it is not the full \((k+2)\)-dimensional Bloch pencil in (1)–(6).

For real \(-1<\lambda<1\), set

\[
D_j=j(k-j)+k+1+\lambda(2j-k)>0.
\]

After multiplying (8) by minus one, the matrix is \(T+aD\), where \(D\) is the positive diagonal above and

\[
T_{j,j-1}=(k+1-j)(j+1-2\lambda),
\qquad
T_{j,j+1}=(j+1)(k+1+2\lambda-j).
\]

Every actual adjacent off-diagonal entry is positive. Hence \(D^{-1}T\) is diagonally similar to an irreducible real symmetric tridiagonal matrix. All \(k+1\) accessory values are real and simple. This is a real-coupling stationary result, not a complex-coupling or nonzero-frequency coercivity theorem.

For \(|\lambda|<1\), any nonzero coefficient solution in (8) has degree exactly \(k\) and nonzero constant term. A lower highest degree \(j<k\) would require \((j-k)(j+2-2\lambda)=0\); a positive lowest degree \(j\) would require \(j(j-k-2-2\lambda)=0\). Neither is possible in this disk. Nonzero multiple roots of \(AB\) are excluded by the original cell equation, whose \(z(AB)''\) term would otherwise have unmatched lowest order. Thus the real accessory simplicity gives regular, locally nondegenerate stationary branches throughout the real interval.

## Direct hypergeometric obstruction

Divide (7) by \(zA\), and write \(B''+pB'+qB=0\), where

\[
p=\frac{2A'}A-\frac{k+1+2\lambda}{z},
\qquad
q=\frac{A''}A-\frac{(k+1-k\lambda)A'}{zA}.
\tag{9}
\]

At a simple \(A\)-root \(r\), with other root \(r'\), put \(x=z-r\). The expansions are

\[
p=\frac2x+p_0+O(x),\qquad
q=\frac{q_{-1}}x+O(1),
\]

where

\[
p_0=\frac2{r-r'}-\frac{k+1+2\lambda}{r},
\qquad
q_{-1}=\frac2{r-r'}-\frac{k+1-k\lambda}{r}.
\]

The exponents are \(0,-1\). A putative log-free solution \(B=x^{-1}(c_0+c_1x+\cdots)\), \(c_0\ne0\), would require its order-\(x^{-2}\) coefficient to vanish. That coefficient is

\[
\boxed{
(q_{-1}-p_0)c_0
=\frac{\lambda(k+2)}r c_0.
}
\tag{10}
\]

For \(\lambda\ne0\), both quadratic-root singularities therefore have logarithmic second solutions and nontrivial unipotent monodromy. They cannot be removed by a single-valued meromorphic scalar gauge. At zero and infinity, the exponent differences are respectively \(l+2\lambda\) and \(l-2\lambda\). For \(|\lambda|<1\), \(l\ge3\), neither difference is \(1\) or \(-1\), so a scalar meromorphic gauge cannot turn either point into an ordinary point. A Möbius transformation preserves the number of these distinct points. Consequently the quadratic equation at nonzero coupling cannot be reduced to the one-minority three-point Gauss equation by these operations.

This is an obstruction to the direct Gauss–Whipple transfer, not a proof that another positive determinant formula is impossible. A higher-degree pullback, a transformation involving derivatives or a matrix system, or an independent analysis of the \(2\times2\) Schur complement remains possible.

## Exact special case

At \(\lambda=0\), the logarithmic obstruction vanishes and the cell equation is simply \(AB=z^{k+2}+c\). When \(k=1\), exchanging the two colors reduces the full cell problem to the already solved one-minority family; this exchange does not amount to a scalar gauge of the particular equation (7).

There is also an exact antipodal pullback. For \(a=0\), a regular solution inside \(|\lambda|<1\) exists only when \(k=2q\) is even. Equation (8) then forces \(B\) to be even, and after a rotation the pair is

\[
A(z)=\widehat A(z^2),\qquad B(z)=\widehat B(z^2),
\qquad \deg\widehat A=1,\quad\deg\widehat B=q.
\]

The stationary cell equation is precisely the one-minority equation in \(z^2\). For odd \(k\), the bottom row of (8) and its successive even rows force every odd coefficient to vanish, contradicting the required nonzero leading coefficient \(b_k\). Thus this antipodal branch is a repeated one-minority cell, not a genuinely new fraction.

The full Bloch dimension is retained under this pullback. Splitting variations into even and odd powers gives the exact coefficient similarity

\[
H_tK^{-1}\cong
4\widehat H_{t/2}\widehat K^{-1}
\ \oplus\
4\widehat H_{(t+1)/2}\widehat K^{-1}.
\tag{11}
\]

The physical factor \(4\pi^2/l^2\), with \(l=2(q+1)\), cancels the extra factor four. The two primitive symbols occur at frequencies \(t/2\) and \((t+1)/2\). Both blocks are present, so the repeated-cell nonzero-frequency conclusion follows from the one-minority theorem without discarding any optical mode. At an endpoint only the appropriate primitive endpoint block has the translation zero, leaving one acoustic factor in the full determinant. Other special algebraic pullbacks are not classified here.

## Illustrative accessory check

For the first genuinely asymmetric case \(k=3\), elimination from (8), with \(y=a^2\) and \(u=\lambda^2\), gives

\[
\begin{aligned}
0={}&(9u^2-340u+576)y^2\\
&+(-72u^2+1540u-1728)y
+144u^2-720u+576.
\end{aligned}
\tag{12}
\]

Its discriminant in \(y\) is

\[
80(16109u^2-36000u+20736).
\tag{13}
\]

The two discriminant values are
\(u=(18000\pm3168i)/16109\), whose modulus is
\(\sqrt{20736/16109}>1\). The leading coefficient vanishes only at \(u=16/9,36\), and the constant coefficient only at \(u=1,4\). This exact example illustrates the accessory cover and supplies no interior-disk stationary obstruction at this size. It is not an evaluation of the Bloch determinant and supplies no all-frequency theorem for \((n,k)=(2,3)\).

The remaining finite target is therefore precise: evaluate or control the \(2\times2\) Schur complement on the selected Heun branch, retaining its coupling-dependent accessory root and the acoustic factor of the full pencil. Real stationary Jacobi simplicity and the one-minority sector proof do not yet provide that control.
