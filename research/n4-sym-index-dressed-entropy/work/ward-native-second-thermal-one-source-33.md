# Second thermal coefficient with one source pair

Date: 2026-10-23. Batch 33. The complete second thermal coefficient of the proposed normalized packet is coefficientwise nonnegative for source degree one, at every rank and all geometric and remaining thermal degrees. The proof reorganizes the two thermal bath partitions into three endpoint partitions and gives positive rational factors explicitly. A general-source endpoint identity is also derived. Universal positivity of its individual endpoint terms at arbitrary thermal degree is false, as shown in [the endpoint obstruction note](ward-native-endpoint-norm-obstruction-33.md); the second-thermal general-source kernel remains open.

## Exact statement

Retain the packet and normalization of [the generic positivity conjecture](ward-native-normalized-packet-conjecture-30.md):
\[
\mathcal F_{N,r}(q,h,u)=\frac{\mathcal S_{N,r}(q,h,u)}{(1-h)^{2r}}.
\]
Then
\[
\boxed{[q^2]\mathcal F_{N,1}(q,h,u)
\in\mathbb Z_{\geq0}[[h,u]]\qquad(N\geq1).}
\tag{1}
\]
The source is the actual \(p_1p_{-1}\) insertion, and the full central bath remains present. Symmetry gives the transposed statement for \([u^2]\mathcal F_{N,1}\). This theorem is an all-degree statement, not a finite coefficient calculation.

## Endpoint reorganization for arbitrary source degree

For a partition \(\lambda\), use the ordinary Macdonald hook products
\[
c_\lambda=\prod_{s\in\lambda}(1-h^{a(s)}u^{\ell(s)+1}),\qquad
c'_\lambda=\prod_{s\in\lambda}(1-h^{a(s)+1}u^{\ell(s)}),
\qquad b_\lambda=c_\lambda/c'_\lambda.
\]
Let \(J_\lambda=c_\lambda P_\lambda\), and define the transformed polynomial
\[
\mathsf H_\lambda[X]=J_\lambda[X/(1-u);h,u].
\tag{2}
\]
The substitution is plethystic: \(p_m[X/(1-u)]=p_m[X]/(1-u^m)\).

Fix \(|\lambda|=r+2\), and define the two coefficients
\[
\partial_{p_1}^{\,r}\mathsf H_\lambda
=A_\lambda(h,u)s_{(2)}+B_\lambda(h,u)s_{(1,1)}.
\tag{3}
\]
No coefficient-positivity assumption on (3) is required for the identities below.

The exact endpoint formula is
\[
\boxed{
[q^2]\mathcal F_{N,r}
=\sum_{\substack{\lambda\vdash r+2\\\ell(\lambda)\leq N}}
W_ND_{N,\lambda}\,\mathcal Q_\lambda,
}
\tag{4}
\]
where
\[
\boxed{
\mathcal Q_\lambda
=\frac{(1+hu)(A_\lambda^2+B_\lambda^2)
-2(h+u)A_\lambda B_\lambda}
{c_\lambda c'_\lambda/[(1-h)(1-u)]}.
}
\tag{5}
\]
The weight \(W_ND_{N,\lambda}\) is precisely the complete positive boundary product from the generic-packet note, now indexed by the endpoint rather than the initial bath. In particular it has nonnegative joint coefficients for every \(N,\lambda\).

To derive (4), write
\[
p_1^rP_\nu=\sum_\lambda d_{\lambda\nu}P_\lambda.
\]
At thermal degree two the initial bath consists of \(\nu=(2),(1,1)\), subject to the rank cutoff. The finite Gram coefficient is \(g_{N,\lambda}=D_{N,\lambda}/b_\lambda\). Hence, before taking any absolute values,
\[
[q^2]\mathcal F_{N,r}
=\sum_{\ell(\lambda)\leq N}\frac{W_ND_{N,\lambda}}{b_\lambda}
\sum_{\nu\vdash2}b_\nu\frac{d_{\lambda\nu}^2}{(1-h)^{2r}}.
\tag{6}
\]
Terms with an inadmissible initial partition vanish: successive one-box additions cannot reduce the number of rows. Thus the stable multiplication coefficient may be used for every admissible endpoint.

In the ordinary Macdonald scalar product, multiplication by \(p_1\) has adjoint
\((1-h)(1-u)^{-1}\partial_{p_1}\). If
\[
\partial_{p_1}^{\,r}\mathsf H_\lambda
=j_{(2)}\mathsf H_{(2)}+j_{(1,1)}\mathsf H_{(1,1)},
\]
then adjunction and (2) give the exact relation
\[
\frac{d_{\lambda\nu}}{(1-h)^r}
=\frac{c'_\nu}{c'_\lambda}j_\nu.
\tag{7}
\]
There is no omitted factorial: the ordinary derivative in (7) supplies all multiplicities from the source word.

The degree-two transformed basis is
\[
\mathsf H_{(2)}=s_{(2)}+h s_{(1,1)},\qquad
\mathsf H_{(1,1)}=u s_{(2)}+s_{(1,1)},
\]
so
\[
j_{(2)}=\frac{A_\lambda-uB_\lambda}{1-hu},\qquad
j_{(1,1)}=\frac{B_\lambda-hA_\lambda}{1-hu}.
\]
Inserting these into (6), together with the four degree-two hook products, gives
\[
\sum_{\nu\vdash2}c_\nu c'_\nu j_\nu^2
=(1-h)(1-u)
\bigl((1+hu)(A_\lambda^2+B_\lambda^2)
-2(h+u)A_\lambda B_\lambda\bigr).
\]
This proves (4)--(5).

## Positive endpoint factor at source degree one

For \(r=1\), the endpoints are \((3),(2,1),(1,1,1)\), with inadmissible lengths omitted. Put \([3]_v=1+v+v^2\). The degree-three transformed polynomials give
\[
\begin{array}{c|c|c}
\lambda&A_\lambda&B_\lambda\\ \hline
(3)&[3]_h&h[3]_h\\
(2,1)&1+u+hu&1+h+hu\\
(1,1,1)&u[3]_u&[3]_u
\end{array}
\tag{8}
\]
For example,
\[
\mathsf H_{(2,1)}
=u s_{(3)}+(1+hu)s_{(2,1)}+h s_{(1,1,1)},
\]
and \(\partial_{p_1}s_{(2,1)}=s_{(2)}+s_{(1,1)}\).

Equation (5) now simplifies to
\[
\boxed{
\mathcal Q_{(3)}=
\frac{[3]_h^2}{(1-h^3)(1-h^2u)},\qquad
\mathcal Q_{(1,1,1)}=
\frac{[3]_u^2}{(1-u^3)(1-hu^2)}.
}
\tag{9}
\]
The middle endpoint has the positive decomposition
\[
\boxed{
\begin{aligned}
\mathcal Q_{(2,1)}={}&
\frac{2+h+u+2hu}{(1-hu^2)(1-h^2u)}\\
&+\frac{u(1+h)}{(1-u)(1-h^2u)}
+\frac{h(1+u)}{(1-h)(1-hu^2)}.
\end{aligned}}
\tag{10}
\]
Every numerator and reciprocal denominator in (9)--(10) is coefficientwise positive.

For an elementary check of the only nontrivial decomposition, the numerator of (5) at \(\lambda=(2,1)\) equals
\[
(1-h^2)(1-hu^3)+(1-u^2)(1-h^3u)
+2hu(1-h)(1-u).
\]
Its denominator is
\((1-h)(1-u)(1-hu^2)(1-h^2u)\). Use
\[
1-hu^3=(1-u)+u(1-hu^2),\qquad
1-h^3u=(1-h)+h(1-h^2u)
\]
to obtain (10).

Finally, insert (9)--(10) into (4):
\[
\begin{aligned}
[q^2]\mathcal F_{N,1}
={}&W_ND_{N,(3)}\mathcal Q_{(3)}\\
&+\mathbf1_{N\geq2}W_ND_{N,(2,1)}\mathcal Q_{(2,1)}\\
&+\mathbf1_{N\geq3}W_ND_{N,(1,1,1)}\mathcal Q_{(1,1,1)}.
\end{aligned}
\tag{11}
\]
All three terms are positive complete formal series. This proves (1), including rank one.

## Unbounded endpoint family

The row and column cancellations extend to every source degree. For \(n\geq2\), the one-row identity is
\[
\mathsf H_{(n)}[X]=(h)_n\,h_n[X/(1-h)].
\]
Differentiating \(n-2\) times gives
\[
A_{(n)}=\frac{[n]_h!}{1+h}=\prod_{j=3}^n[j]_h,
\qquad B_{(n)}=hA_{(n)}.
\]
After the hook factors in (5) have been cancelled,
\[
\boxed{
\mathcal Q_{(n)}=
\frac{\prod_{j=3}^n[j]_h}
{(1-h)^{n-2}(h^2u;h)_{n-2}},\qquad
\mathcal Q_{(1^n)}=
\frac{\prod_{j=3}^n[j]_u}
{(1-u)^{n-2}(hu^2;u)_{n-2}}.
}
\tag{12}
\]
Empty products are one. Thus these endpoint contributions are positive at every source order, not merely at \(r=1\).

There is also an exact positive propagation factor for a rectangle. Let
\(\lambda=(k^m)\), \(\mu=(k^{m-1},k-1)\), and \(km\geq3\), removing a zero part if necessary. The only removable corner is the bottom right one. Telescoping its one-box Pieri coefficient gives
\[
\partial_{p_1}\mathsf H_\lambda=[k]_h[m]_u\,\mathsf H_\mu.
\]
More explicitly, the forward \(p_1\) coefficient is
\[
d_{\lambda\mu}
=\prod_{j=1}^{m-1}
\frac{(1-hu^{j-1})(1-u^{j+1})}
{(1-hu^j)(1-u^j)}
=\frac{(1-h)[m]_u}{1-hu^{m-1}},
\]
while
\[
\frac{c'_\lambda}{c'_\mu}
=[k]_h(1-hu^{m-1}).
\]
Equation (7) therefore yields the derivative identity. The full hook-norm ratio is
\[
\frac{c_\lambda c'_\lambda}{c_\mu c'_\mu}
=[k]_h[m]_u(1-h^{k-1}u)(1-hu^{m-1}).
\]
Since both entries in (3) acquire the same derivative factor, one obtains
\[
\boxed{
\mathcal Q_{(k^m)}=
\frac{[k]_h[m]_u}
{(1-h^{k-1}u)(1-hu^{m-1})}
\mathcal Q_{(k^{m-1},k-1)}.
}
\tag{13}
\]
All new factors are positive. For example, (10) implies positivity of
\(\mathcal Q_{(2,2)}=(1+h)(1+u)(1-hu)^{-2}\mathcal Q_{(2,1)}\).
Equation (13) propagates established endpoint positivity; it does not settle the nonrectangular endpoint on its right in general.

## Complete endpoint norm reduction

The same reorganization works at every thermal degree, not only degree two. Define the bilinear star pairing by
\[
\langle p_\rho,p_\sigma\rangle_*
=\delta_{\rho\sigma}z_\rho
\prod_i(1-h^{\rho_i})(1-u^{\rho_i}).
\]
The transformed basis in (2) is orthogonal for this pairing, with
\(\langle\mathsf H_\lambda,\mathsf H_\lambda\rangle_*=c_\lambda c'_\lambda\). This follows directly from the ordinary Macdonald pairing and the plethystic substitution in (2).

For \(m,r\geq0\), the exact full-bath identity is
\[
\boxed{
[q^m]\mathcal F_{N,r}
=\sum_{\substack{\lambda\vdash m+r\\\ell(\lambda)\leq N}}
W_ND_{N,\lambda}\,
\frac{\left\langle\partial_{p_1}^{\,r}\mathsf H_\lambda,
\partial_{p_1}^{\,r}\mathsf H_\lambda\right\rangle_*}
{c_\lambda c'_\lambda}.
}
\tag{14}
\]
To prove it, replace the two initial partitions in (6) by every \(\nu\vdash m\), apply (7), and use star orthogonality. The finite-rank cutoff remains exactly \(\ell(\lambda)\leq N\). No extra stable-rank limit is taken: the derivative expansion only removes boxes, so an admissible endpoint cannot contribute an inadmissible initial partition. The full boundary weight \(W_ND_{N,\lambda}\) is unchanged.

The individual endpoint series is
\[
\frac{\langle\partial_{p_1}^{\,r}\mathsf H_\lambda,
\partial_{p_1}^{\,r}\mathsf H_\lambda\rangle_*}
{c_\lambda c'_\lambda}
\tag{15}
\]
Universal coefficientwise positivity of (15) is false. The exact two-row calculation in [the endpoint obstruction note](ward-native-endpoint-norm-obstruction-33.md) gives
\[
[hu^2]\frac{\langle\partial_{p_1}\mathsf H_{(4,2)},
\partial_{p_1}\mathsf H_{(4,2)}\rangle_*}
{c_{(4,2)}c'_{(4,2)}}=-1,
\]
and this coefficient remains \(-1\) after multiplication by \(W_2D_{2,(4,2)}\). More generally, at source degree one the endpoints \((j+2,j)\) and \((j+1,j+1)\) have boundary-weighted coefficients \(-1\) and \(+1\) at \(hu^2\), respectively, for every \(j\geq2\). Both belong to thermal degree \(2j+1\). Thus the exact identity (14) requires cancellation between endpoints if the complete generic packet is positive. This obstruction starts at thermal degree five and does not disprove positivity of the special second-thermal kernel (5).

Equation (15) is a bilinear norm expression, not a coefficientwise sum of squares. The star pairing contains the signed factors \((1-h^j)(1-u^j)\), so ordinary or modified Macdonald Schur positivity does not make (15) positive. A geometric or representation-theoretic interpretation of the full packet must retain this pairing, the complete hook denominator, and the necessary cancellation between endpoints. At \(m=2\), (15) is precisely (5), including its cross term.

## Remaining general-source kernel

Formula (4) is exact for arbitrary \(r\). A sufficient next theorem would be coefficientwise positivity of \(\mathcal Q_\lambda\) for every partition \(\lambda\), with \(A_\lambda,B_\lambda\) defined by (3). Such positivity has not been proved here and is not implied merely by positivity of the transformed Macdonald Schur coefficients.

In particular, the numerator of (5) need not itself be positive. Even the row endpoint produces factors \((1-h^2)(1-hu)\), which must cancel against its hook denominator before positivity becomes visible. The rank-three endpoint (10) similarly needs the complete rational combination. Thus neither discarding the cross term nor taking separate coefficient norms of the two degree-two basis components preserves the established result.

The all-rank, all-source second thermal coefficient and the complete generic packet remain open. Equations (4)--(5) isolate their remaining cancellation in a finite endpoint sum, and (9)--(11) close the actual one-source case without a finite coefficient cutoff.
