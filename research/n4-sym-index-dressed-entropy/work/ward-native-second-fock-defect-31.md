# Second Fock defect and finite-rank positivity

The full-bath conjecture remains open. This note proves coefficient positivity through two layers beyond stable rank, uniformly in the rank and source degree. It extends the first-defect calculation in [the first-defect note](ward-native-stable-defect-31.md); it does not repeat that note's weaker-normalization counterexample.

## Statement

Use the exact packet and proposed normalization
\[
\mathcal F_{N,r}=\frac1{(h;h)_\infty(1-h)^{2r}}
\int_{U(N)}X_1^r
\exp\!\left(\sum_{m\geq1}\frac{f_mX_m}{m}\right)dU,
\quad
f_m=\frac{q^m+u^m-(qu)^m-h^m}{1-h^m}.
\]
Here the source is exactly \(p_1^rp_{-1}^r\), without a factorial. For \(0\leq r\leq N\), put \(d=N+1-r\). Then
\[
\boxed{
[q^a u^b h^c]\mathcal F_{N,r}\geq0
\quad\text{whenever }a+b+c\leq N-r+2.
}
\tag{1}
\]
The stable range is only \(a+b+c\leq N-r\). Thus (1) includes two complete finite-rank correction layers, with every bath partition summed.

## Full-bath cycle contraction

Write
\[
C_j[f]=[z^j]\exp\!\left(\sum_{m\geq1}\frac{f_mz^m}{m}\right),
\qquad C_j=0\quad(j<0).
\]
The universal character identity recorded in the cited stable-defect note is
\[
\int X_1^r\exp\!\left(\sum_m\frac{f_mX_m}{m}\right)dU
=\sum_\lambda\frac{f_\lambda}{z_\lambda}
\sum_{\substack{\mu\vdash|\lambda|+r\\\ell(\mu)\leq N}}
\chi^\mu(\lambda\cup1^r)^2.
\tag{2}
\]
It is also the trace of the conjugation representation on
\(\operatorname{End}_{GL_N}((\mathbb C^N)^{\otimes(n+r)})\), restricted to the first \(n\) tensor factors, followed by its cycle-index substitution. Hence the rank cutoff is entirely a Schur exclusion; no Macdonald bath has been isolated.

At bath cycle size \(d\), the excluded representation is the sign representation. At size \(d+1\), the excluded representations are the sign representation and the conjugate of the standard representation. If \(k=m_1(\lambda)\), their character-square sum is
\[
1+(k+r-1)^2.
\]
The fixed-point count operator is \(D=f_1\partial_{f_1}\), with
\[
DC_j=f_1C_{j-1},\qquad
D^2C_j=f_1C_{j-1}+f_1^2C_{j-2}.
\]
Consequently the complete omitted contribution through bath cycle size \(d+1\) is
\[
\boxed{
C_d[f]
+\bigl((r-1)^2+1\bigr)C_{d+1}[f]
+(2r-1)f_1C_d[f]+f_1^2C_{d-1}[f].
}
\tag{3}
\]
Terms of larger bath cycle size have total fugacity degree at least \(d+2\). Formula (3) is exact at the stated cycle sizes, before any total-degree truncation. The term \(2r-1\), including its sign when \(r=0\), follows from the full fixed-point character polynomial and must not be replaced by a pathwise positive bound.

## Second homogeneous defect

Define
\[
A_j(q,u)=\sum_{a+b=j}q^a u^b,\quad A_j=0\ (j<0),
\qquad H_j=A_j-hA_{j-1},
\]
\[
s=q+u,\qquad p=qu,\qquad a_r=r^2-2r+2.
\]
The leading power sums are \(q^m+u^m-h^m\), so their complete functions are \(H_j\). Only \(f_1\) has a correction one total degree above its leading part:
\[
f_1=(s-h)+(sh-h^2-p)+O_{\geq3}.
\]
The scalar normalization begins with
\[
\frac1{(h;h)_\infty(1-h)^{2r}}
=1+(2r+1)h+O(h^2).
\]

Let \(\Delta_{N,r}=\mathcal F_{\infty,r}-\mathcal F_{N,r}\), and use square brackets with a degree subscript for homogeneous total degree. The known first defect is \([\Delta_{N,r}]_d=H_d\). Combining all four terms of (3) with the two preceding expansions gives
\[
\boxed{
[\Delta_{N,r}]_{d+1}
=a_rH_{d+1}+\bigl((2r-1)s+2h\bigr)H_d
+(s^2-sh-p)H_{d-1}.
}
\tag{4}
\]
This expression already includes both scalar normalizations and the complete bath sum.

Its geometric-degree decomposition is especially simple:
\[
[h^0][\Delta_{N,r}]_{d+1}
=a_rA_{d+1}+(2r-1)sA_d+A_2A_{d-1},
\tag{5}
\]
\[
[h^1][\Delta_{N,r}]_{d+1}
=(-r^2+2r)A_d-2r sA_{d-1}-A_2A_{d-2},
\tag{6}
\]
\[
\boxed{
[h^2][\Delta_{N,r}]_{d+1}
=-q^{d-1}-u^{d-1},
}
\qquad
[h^j][\Delta_{N,r}]_{d+1}=0\quad(j\geq3).
\tag{7}
\]
For \(d=1\), the right side in (7) is \(-2\), as required. The simplification uses
\(sA_{d-2}=2A_{d-1}-q^{d-1}-u^{d-1}\), with the negative-index convention.

## Positivity proof

The stable product is
\[
\mathcal F_{\infty,r}
=\frac{r!}
{(q;q)_\infty(u;u)_\infty(1-q)^r(1-u)^r(1-h)^r}.
\tag{8}
\]
It has nonnegative coefficients. At total degree \(d\), the subtraction of \(H_d=A_d-hA_{d-1}\) removes only one from each \(h^0\) coefficient and adds one to selected \(h^1\) coefficients. Every affected stable \(h^0\) coefficient is at least one. Thus the first layer is positive.

At the second layer, (6) is coefficientwise nonpositive. For \(r=0\), it is \(-A_2A_{d-2}\). For \(r=1\), use \(sA_{d-1}\geq A_d\). For \(r\geq2\), every displayed term is nonpositive. Equation (7) is also nonpositive. Therefore the actual packet's positive-geometric-degree coefficients equal the positive stable coefficients plus nonnegative corrections. No coefficient with \(h\)-degree at least three is changed at this layer.

It remains to check the \(h^0\) subtraction (5). This can be done directly, without importing rational-face positivity. Write
\[
C_r(j)=[z^j]\frac1{(z;z)_\infty(1-z)^r}.
\]
The stable coefficient of \(q^a u^b\) is \(r!C_r(a)C_r(b)\). Put \(L=d+1\geq2\), so \(a+b=L\).

* If \(r=0\), \(C_0(j)\) is the partition number. The subtracted coefficient is 2 on the two axes; in the interior it is the coefficient of \(A_2A_{L-2}\), at most 3. If one exponent is 1, this coefficient is at most 2; if both are 1, it is 1. The products of partition numbers dominate these bounds: \(p(L)\geq2\), \(p(j)\geq2\) for \(j\geq2\), and \(p(1)=1\).
* If \(r=1\), the subtraction is 3 on the axes and at most 6 in the interior. Since \(C_1(1)=2\) and \(C_1(j)\geq4\) for \(j\geq2\), the stable product dominates. At the only small interior case \((a,b)=(1,1)\), the subtraction and stable coefficient are both 4.
* If \(r\geq2\), the subtraction is \(r^2+2\) on the axes and at most \((r+1)^2+2\) in the interior. Since
  \[
  C_r(j)\geq\binom{r+j}{j},\qquad r!\geq2,
  \]
  the axis coefficient is at least \((r+1)(r+2)\), and an interior coefficient is at least \(2(r+1)^2\). These dominate the corresponding subtractions.

This proves (1).

## Remaining Schur obstruction

The construction provides a finite-rank expansion organized by omitted Schur shapes rather than by individual Macdonald bath states. At the next layer, the two additional excluded shapes are conjugates of \((n-2,2)\) and \((n-2,1,1)\). Their character polynomials introduce both the fixed-point count and the number of two-cycles. Therefore the two-layer sign simplification does not automatically propagate.

It already fails as a general sign rule: at \(N=r=1\), the degree-three defect has \([q^2h]\Delta_{1,1}=1\). The normalized packet itself remains positive there. Thus one cannot prove the full conjecture by claiming that every geometric coefficient of the finite-rank defect is nonpositive.

The exact all-bath Schur description and (3)--(7) offer a tractable starting point for a sign-reversing involution or a positive quotient-module construction. No such all-layer construction has been established here; generic positivity at arbitrary fugacity degree remains open.
