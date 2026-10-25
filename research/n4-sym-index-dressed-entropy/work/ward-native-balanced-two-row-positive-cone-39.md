# Balanced two-row positive cone

Date: 2026-10-25. Batch 39. Every two-row rectangle \((n,n)\), every nearrectangle \((n,n-1)\), and every transpose of these shapes has a positive three-generator cone. The proof gives an explicit cone with nonnegative rational polynomial coefficients, and the integral potential theorem upgrades existence to an integral cone. Consequently the complete second-thermal endpoint kernels are positive for these unbounded nonhook families. Arbitrary unequal two-row shapes and the all-shape theorem remain open.

## Statement and convention

For \(\lambda\vdash d\), retain the native transformed integral form

\[
\mathsf H_\lambda[X]=J_\lambda[X/(1-u);h,u],\qquad
\partial_{p_1}^{d-2}\mathsf H_\lambda
=A_\lambda s_2+B_\lambda s_{11},
\qquad
F_\lambda=\partial_{p_1}^d\mathsf H_\lambda=A_\lambda+B_\lambda.
\tag{1}
\]

There is no factorial scaling in \(F_\lambda\). Write \([k]=[k]_h\), \([k]!=[k]_h!\), and \(F_n=F_{(n,n)}\). The theorem is

\[
\boxed{
(A_\lambda,B_\lambda)=C(1,1)+R(1,h)+S(u,1),
\qquad C,R,S\in\mathbb Q_{\ge0}[h,u],
}
\tag{2}
\]

for \(\lambda=(n,n)\) or \((n,n-1)\), \(n\ge2\), and their transposes. The explicit formula below applies simultaneously to every \(n\ge3\); the \(n=2\) boundary is also given.

Since the vector in (1) has integral coefficients, the [finite cone potential theorem](ward-native-cone-potential-lattice-39.md) implies that (2) also has a solution in \(\mathbb Z_{\ge0}[h,u]\). Rational coefficients already suffice for the positive quadratic-norm argument; the shortest-path theorem supplies an integral matching if one is required.

## Two-row difference identity

For every \(a\ge b\ge1\), let \(\mu=(a-1,b-1)\), omitting a zero part. Then

\[
\boxed{
B_{(a,b)}-hA_{(a,b)}
=[b](1-u h^a)F_\mu.
}
\tag{3}
\]

Here \(F_\varnothing=1\). This is an exact identity for all two-row shapes, independently of the cone theorem. A derivation with the integral-form normalization is in [the two-row difference note](ward-native-two-row-difference-reduction-39.md). Its essential steps are as follows. Expand the degree-two derivative in the native basis \(\mathsf H_2=(1,h)\), \(\mathsf H_{11}=(u,1)\). If \(\beta\) is its \(\mathsf H_{11}\) coefficient and
\(w=[P_{(a,b)}]p_1^{a+b-2}P_{11}\), Macdonald adjointness gives

\[
\beta=\frac{c'_{(a,b)}}{c'_{11}(1-h)^{a+b-2}}w.
\]

In two variables \(P_{11}=x_1x_2\), and multiplication by \(x_1x_2\) shifts both parts of a Macdonald polynomial by one. Hence
\(w=(1-h)^{a+b-2}F_\mu/c'_\mu\). Finally
\(c'_{11}=(1-h)(1-hu)\) and

\[
\frac{c'_{(a,b)}}{c'_\mu}=(1-h^b)(1-u h^a),
\]

which prove (3). Restriction to two variables loses no coefficient of a partition of length at most two, because the Macdonald polynomials of greater length vanish and the surviving basis is independent.

For \(\lambda=(n,n)\), set

\[
G_n=[n]F_{n-1},\qquad z=h^{n-1}.
\]

Equation (3) becomes \(B-hA=(1-u h^n)G_n\). The two signed gauges

\[
(C,S)=([n-1]G_n,zG_n),
\qquad
(C,S)=(hu[n-1]G_n,G_n)
\]

both have this difference. Their average gives

\[
\boxed{
C_n=\frac{1+hu}{2}[n-1]G_n,
\qquad
S_n=\frac{1+z}{2}G_n,
\qquad
R_n=A_{(n,n)}-C_n-uS_n.
}
\tag{4}
\]

The first two entries are positive. Define

\[
K_n=K_{n,0}+uK_{n,1},\qquad
K_{n,0}=2+(1+h)[n-1],\qquad
K_{n,1}=2h^{n-1}+(1+h)[n-1].
\tag{5}
\]

A direct substitution using \(A=(F_n-(1-u h^n)G_n)/(1+h)\) gives

\[
\boxed{2(1+h)R_n=2F_n-K_nG_n.}
\tag{6}
\]

Thus one explicit Hilbert-series inequality, with a controlled \(1+h\) divisor, remains.

## Positive refined rectangle recursion

Use the refined native Hilbert polynomials of [Loehr and Niese, *Recursions and divisibility properties for combinatorial Macdonald polynomials* (2011), Proposition 6.7, Proposition 6.8, Theorem 6.10 and Proposition 6.11](https://dmtcs.episciences.org/541/pdf). Put
\(r_{m,k}(h,u)=R_{(2^m),k}(u,h)\). These count standard fillings with fixed bottom row \(1,k\), with nonnegative weights. Native transposition gives \(F_{(m,m)}(h,u)=F_{(2^m)}(u,h)\). The required identities are

\[
\begin{aligned}
r_{1,2}&=1,\\
r_{m,2m-k+2}&=h^{m-k+1}r_{m,k},\\
r_{m,k}&=[m-1]\sum_{c=2}^{2m-2}
\left(h^{\max(k-c-1,0)}+u h^{m-1-\max(c+1-k,0)}\right)r_{m-1,c},\\
F_m&=r_{m+1,2}.
\end{aligned}
\tag{7}
\]

The recursion in its symmetric form can contain Laurent monomials, so it cannot alone be used as a coefficientwise-positive recurrence. Pairing its summands using the mirror identity gives, for \(2\le k\le m+1\),

\[
\begin{aligned}
r_{m,k}=[m-1]\bigg[&
\sum_{c=2}^{m-1}
\left(h^{\max(k-c-1,0)}+h^{m-c}
+u h^{k-2}+u h^{m-1-\max(c+1-k,0)}\right)r_{m-1,c}\\
&+(1+u h^{k-2})r_{m-1,m}\bigg].
\end{aligned}
\tag{8}
\]

Every exponent in (8) is nonnegative. In particular
\(m-1-\max(c+1-k,0)\ge0\) because \(c\le m-1\) and \(k\ge2\). Induction on \(m\), followed by the mirror identity for \(k>m+1\), proves the stronger positive divisibility

\[
\boxed{q_{m,k}:=\frac{r_{m,k}}{[m-1]!}\in\mathbb Z_{\ge0}[h,u].}
\tag{9}
\]

This establishes the sign of the quotient, beyond mere polynomial divisibility. Define
\(T_m=\sum_{k=2}^{2m}r_{m,k}\). Setting \(k=2\) in the last recursion level and applying the mirror identity to its second sum gives

\[
\boxed{F_m=(1+u)[m]T_m.}
\tag{10}
\]

The source supplies the refined recursion; the residual pairing below is the new cone argument.

## Positive residual pairing

Sum the recurrence for \(r_{n,k}\) over \(2\le k\le2n\). For a fixed \(2\le c\le2n-2\), the two coefficient sums are

\[
\begin{aligned}
U_{n,c}&=c-1+[2n-c],\\
V_{n,c}&=h^{n-c}[c-1]+(2n-c)h^{n-1}.
\end{aligned}
\tag{11}
\]

Thus \(T_n=[n-1]\sum_c(U_{n,c}+uV_{n,c})r_{n-1,c}\). Combining this with (10) gives

\[
2F_n-K_nG_n
=[n](1+u)[n-1]
\sum_{c=2}^{2n-2}
\left(2(U_{n,c}+uV_{n,c})-K_n\right)r_{n-1,c}.
\tag{12}
\]

The individual summands in (12) need not be positive. Pair \(c\) with \(c'=2n-c\), for \(2\le c\le n-1\). The mirror identity says
\(r_{n-1,c'}=h^{n-c}r_{n-1,c}\). Define

\[
\begin{aligned}
P_{n,c}(h)
={}&(2c-3)+(4n-2c-3)h^{n-c}
+h^{n-1}+h^{2n-c-1},\\
Z_{n,c}(h,u)
={}&P_{n,c}(h)+u h^{2n-c-1}P_{n,c}(h^{-1}).
\end{aligned}
\tag{13}
\]

Every coefficient and exponent in \(Z_{n,c}\) is nonnegative on the stated domain. Direct finite-geometric-sum simplification gives the exact paired identities

\[
\begin{aligned}
2(U_{n,c}+h^{n-c}U_{n,2n-c})
&-K_{n,0}(1+h^{n-c})=P_{n,c}(h),\\
2(V_{n,c}+h^{n-c}V_{n,2n-c})
&-K_{n,1}(1+h^{n-c})=h^{2n-c-1}P_{n,c}(h^{-1}).
\end{aligned}
\tag{14}
\]

At the unpaired central index \(c=n\), put

\[
\boxed{
Z_{n,n}=(2n-3)+h^{n-1}
+u\left(1+(2n-3)h^{n-1}\right).
}
\tag{15}
\]

This is exactly \(2(U_{n,n}+uV_{n,n})-K_n\). Consequently (12) is the manifestly positive expression

\[
\boxed{
2F_n-K_nG_n
=[n](1+u)[n-1]\sum_{c=2}^{n}Z_{n,c}r_{n-1,c}.
}
\tag{16}
\]

For \(n\ge3\), equations (6), (9), and (16) yield

\[
\boxed{
R_n=\frac{[n](1+u)}2\,
\frac{[n-1]!}{1+h}
\sum_{c=2}^{n}Z_{n,c}q_{n-1,c}.
}
\tag{17}
\]

The quotient \([n-1]!/(1+h)\) is a product of positive geometric polynomials, because \([2]=1+h\) occurs in the factorial. Therefore \(R_n\ge_{\rm coeff}0\), completing the rectangle cone proof without dividing an arbitrary positive polynomial by \(1+h\).

## Nearrectangle and transpose

The exact one-corner derivative identity is

\[
\boxed{
(A_{(n,n)},B_{(n,n)})
=[n](1+u)(A_{(n,n-1)},B_{(n,n-1)}).
}
\tag{18}
\]

It is the \(b=2\) case of the established rectangle derivative relation underlying [rectangle kernel propagation](ward-native-universal-endpoint-cone-36.md). Unlike a generic division of a positive cone by a positive polynomial, all three coefficients constructed here visibly contain this factor with positive quotient. In fact (4), (10), and (17) give the following explicit nearrectangle cone for \(n\ge3\):

\[
\boxed{
\begin{aligned}
\widehat C_n&=\frac{1+hu}{2}[n-1]^2T_{n-1},\\
\widehat S_n&=\frac{1+h^{n-1}}2[n-1]T_{n-1},\\
\widehat R_n&=\frac12\frac{[n-1]!}{1+h}
\sum_{c=2}^{n}Z_{n,c}q_{n-1,c}.
\end{aligned}}
\tag{19}
\]

Multiplying this triple by \([n](1+u)\) recovers the rectangle triple. At \(n=2\), the valid nearrectangle triple is

\[
(\widehat C_2,\widehat R_2,\widehat S_2)
=\frac12(1+hu,\ 1+u,\ 1+h).
\tag{20}
\]

The rectangle triple is again its product by \((1+h)(1+u)\). Equivalently, \(Z_{2,2}=(1+h)(1+u)\) cancels the single denominator directly in (16). The remaining degenerate boundary \((1,1)\) is the primitive column vector \((u,1)\).

Native conjugation exchanges \(h,u\) together with \(A,B\). It preserves \((1,1)\) and exchanges the row and column generators, proving (2) for all transposed shapes.

## Endpoint consequence and remaining target

For every \(n\ge3\), \((n,n-1)\) is nonrectangular of size at least four. The [universal endpoint cone criterion](ward-native-universal-endpoint-cone-36.md) applies to (19), retaining the complete hook-product denominator. Its five-term norm proof is unchanged for nonnegative rational coefficients. The resulting formal kernel was already integral, hence

\[
\mathcal Q_{(n,n-1)}\in\mathbb Z_{\ge0}[[h,u]].
\]

Rectangle propagation gives

\[
\boxed{
\mathcal Q_{(n,n)}
=\frac{[n](1+u)}{(1-h^{n-1}u)(1-hu)}
\mathcal Q_{(n,n-1)}
\in\mathbb Z_{\ge0}[[h,u]].
}
\tag{21}
\]

The \(n=2\) nearrectangle is the previously proved \((2,1)\) case; its rectangle follows by the same propagation. Transposition gives both corresponding column families. This is a result at unbounded source order, not a finite list of new endpoints.

For a general \((a,b)\), the same averaged gauge based on (3) gives

\[
C=\tfrac12(1+hu)[a-1][b]F_{(a-1,b-1)},\qquad
S=\tfrac12(1+h^{a-1})[b]F_{(a-1,b-1)},
\]

and reduces its row coefficient to

\[
2(1+h)R
=2F_{(a,b)}-K_a[b]F_{(a-1,b-1)}.
\tag{22}
\]

No general positive remainder for (22) is proved here. The rectangle mirror pairing uses equal column heights after transposition, and the passage to \((n,n-1)\) uses the exact scalar derivative relation. These mechanisms do not cover arbitrary \(a-b\). The complete all-source second-thermal coefficient and the original entropy proposition therefore remain unresolved.

## Algebraic certificate

The [symbolic identity script](ward_native_balanced_two_row_certificate_39.py) verifies (14), the central identity (15), the exact gauge difference and row residual (6), and the \(n=2\) boundary. For a mirror pair it writes \(n=c+m\), \(t=h^m\), \(z=h^{c-1}\), and simplifies the finite geometric sums as rational functions in independent \(h,t,z,c,m\). Thus the calculation is uniform in the shape parameter; it does not enumerate endpoints, sample arm lengths, or infer a formula from a coefficient scan. Its [saved output](ward_native_balanced_two_row_certificate_39.json) records every check as true.

```sh
uv run --with sympy research/n4-sym-index-dressed-entropy/work/ward_native_balanced_two_row_certificate_39.py
```

The proof consists of the exact two-row difference identity, the published positive refined recursion, and the explicit paired residual (13)--(17). It is recorded as a new family-level proof, subject to independent review.
