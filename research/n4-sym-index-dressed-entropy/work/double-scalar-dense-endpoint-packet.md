# Dense Cauchy endpoint packet

Date: 2026-10-20. A dense endpoint packet with two Vandermonde squares and at most two Cauchy poles per opposite-endpoint pair has a uniform operator bound with only one logarithmic factor per matched endpoint variable. The source may couple every coordinate. The bound is independent of a factorization of the source and introduces no \(D^2\log N\) loss. It applies to the precise packet kernel below, including inhomogeneous positive normal gaps.

This is a proved dense endpoint model estimate, not an identification of every clipped mixed capture current with that model. A single completed axis has the required simple pole, and its first color derivative reaches the doubled threshold. Several interacting color derivatives can act on their mutual kernel; the required global packet factorization has not been proved. The higher-pole example at the end shows why that distinction matters. The new deduction awaits independent review.

The single-axis endpoint reduction is [axis endpoint contraction](double-scalar-axis-endpoint-contraction.md). Its actual curtain completion is [damped endpoint completion](double-scalar-damped-endpoint-completion.md). The regular signed physical source supplied by boundary-row extraction can be used directly in this note.

The numerator hypothesis also requires proof. The exact cross interaction of two complete axes in [fused hook character](double-scalar-fused-hook-character.md), equation (20), can have a finite nonzero anchor-collision limit at color confluence, even though the unfused pair has a quadratic vector zero. Thus the two Vandermonde squares in the model below cannot be inferred solely from retaining the full interaction within each fused axis. Their restoration, or an alternative signed boundary cancellation, is part of the unresolved identification with the completed current.

## Packet and exact rectangular identity

Let \(a,b\ge0\), \(L>0\), and \(E>0\). Put

\[
p=(p_1,\ldots,p_a),\qquad
q=(q_1,\ldots,q_b),\qquad
p_i,q_j\in[0,L],
\tag{1}
\]

and let \(\Delta\) denote the ordinary Vandermonde. For any bounded coupled function \(H(p,q)\), consider

\[
\mathcal I_{a,b,E}[H]
=\frac1{a!\,b!}
\int_{[0,L]^{a+b}}
H(p,q)\,
\frac{\Delta(p)^2\Delta(q)^2}
{\prod_{i,j}(p_i+q_j+iE)^2}\,dp\,dq.
\tag{2}
\]

No positivity or product form is assumed for \(H\). It can be the complete regular physical source and filter, including all already justified analytic multipliers.

Suppose first that \(a\ge b\), and write \(k=a-b\). The rectangular Cauchy–Vandermonde identity gives, up to a sign,

\[
\det\!\begin{bmatrix}
1&p_i&\cdots&p_i^{k-1}&
(p_i+q_1+iE)^{-1}&\cdots&(p_i+q_b+iE)^{-1}
\end{bmatrix}_{i=1}^{a}
=
\frac{\Delta(p)\Delta(q)}
{\prod_{i,j}(p_i+q_j+iE)}.
\tag{3}
\]

For \(k=0\), the polynomial columns are absent. Consequently the modulus of the rational kernel in (2) is exactly the squared modulus of the determinant in (3).

Let \(\mathcal P_k\subset L^2(0,L)\) be the span of \(1,p,\ldots,p^{k-1}\), and let \(\Pi_k^\perp\) be the orthogonal projection onto its complement. Define

\[
(T_E f)(p)=\int_0^L\frac{f(q)}{p+q+iE}\,dq,
\qquad
A_{E,k}=T_E^*\Pi_k^\perp T_E.
\tag{4}
\]

The Gram matrix of the polynomial columns is

\[
G_k=\left[\frac{L^{r+s+1}}{r+s+1}\right]_{r,s=0}^{k-1},
\qquad \det G_0=1.
\tag{5}
\]

Integrate the squared determinant in (3) over \(p\), using Andréief. Taking its Gram Schur complement separates the polynomial columns. Integrating the remaining \(b\times b\) Gram determinant over \(q\) gives the elementary symmetric function of the positive compact operator \(A_{E,k}\). Thus the exact positive kernel integral is

\[
\boxed{
\frac1{a!\,b!}
\int_{[0,L]^{a+b}}
\frac{|\Delta(p)|^2|\Delta(q)|^2}
{\prod_{i,j}|p_i+q_j+iE|^2}\,dp\,dq
=\det G_k\,e_b(A_{E,k}).
}
\tag{6}
\]

This identity is a finite Gram calculation. It does not invert a moment matrix of the physical source.

## Uniform logarithmic norm

Projection cannot increase the trace in (4). Moreover,

\[
\begin{aligned}
\operatorname{Tr}A_{E,k}
&\le\|T_E\|_{\mathrm{HS}}^2\\
&=\int_0^L\int_0^L
\frac{dp\,dq}{(p+q)^2+E^2}\\
&\le\int_0^{2L}\frac{s\,ds}{s^2+E^2}
\le\log(1+2L/E).
\end{aligned}
\tag{7}
\]

Write \(\Lambda_E=\log(1+2L/E)\). For nonnegative eigenvalues,
\[
e_b(A_{E,k})\le\frac{(\operatorname{Tr}A_{E,k})^b}{b!}.
\tag{8}
\]
Also,
\[
\det G_k
=L^{k^2}\det\!\left[\frac1{r+s+1}\right]_{r,s=0}^{k-1}
\le L^{k^2}.
\tag{9}
\]

Equations (6)–(9), and symmetry when \(b>a\), prove

\[
\boxed{
|\mathcal I_{a,b,E}[H]|
\le
\|H\|_\infty\,
L^{(a-b)^2}\,
\frac{\Lambda_E^{\min(a,b)}}{\min(a,b)!}.
}
\tag{10}
\]

The estimate already bounds the absolute integral of the complete rational packet. It therefore also bounds any restriction to an inherited measurable clipped subdomain of \([0,L]^{a+b}\). No extension of that clipped domain is used as an equality; only its absolute integral is majorized by (6).

The same bound holds if the two denominator factors for a pair are

\[
p_i+q_j+h_{ij}^{(\nu)}+iE_{ij}^{(\nu)},
\qquad
h_{ij}^{(\nu)}\ge0,\quad
E_{ij}^{(\nu)}\ge E,\quad \nu=1,2.
\tag{11}
\]

Indeed, each factor has modulus at least \(\sqrt{(p_i+q_j)^2+E^2}\), so the absolute kernel is bounded by the common-gap kernel in (6). This extension permits different positive capture depths and nonnegative endpoint detunings without requiring a new determinant identity.

If some pair has only one pole, multiply its missing denominator into \(H\); on the compact packet this is an ordinary bounded analytic multiplier. A finite number of regular pair factors can likewise remain in the full \(H\). Their already established physical allowances must be included in \(\|H\|_\infty\).

## Large-rank allowance

Suppose \(a+b=O(D)\), \(L\le1\), and \(E\ge cN^{-A}\) for a fixed \(A\), as for a positive scalar regulator and its finite positive sums. Then

\[
\log\!\left(
\frac{|\mathcal I_{a,b,E}[H]|}{\|H\|_\infty}
\right)
\le C D\log\log(N+2)+CD.
\tag{12}
\]

Keeping the factorial in (10) improves this bound. In particular, dense incidence among all \(ab=\Theta(D^2)\) pairs produces no quadratic regulator logarithm. This is precisely the gain lost by estimating every Cauchy factor independently.

If a regular physical source obeys an ambient bound \(\mathfrak M_{N,D}\), put \(\|H\|_\infty\le\mathfrak M_{N,D}\) in (10). A normalized source jet of order \(J\), whose *actual representation leaves the packet kernel (2) unchanged*, can be treated by its ambient Cauchy bound

\[
\|H_J\|_\infty
\le(C/\beta)^J\mathfrak M_{N,D}.
\tag{13}
\]

For \(J=O(D^2)\), this is an allowed \(O(D^2\log(1/\beta))\) cost at fixed temperature, followed by the logarithmic endpoint cost (12). The whole coupled source and its original rank are retained. Formula (13) does not apply when the derivative acts on an unresolved endpoint denominator instead.

For a damping Fourier phase on the endpoint variables, taking its modulus only improves (10). The estimate can consequently be combined with the adaptive signed-core tail once the actual endpoint operator has the displayed kernel form and its regular source has the stated ambient bound.

## Sharp obstruction for an unresolved higher pole

The doubled threshold cannot be extended to arbitrary denominator order by appealing only to source analyticity. Already with one variable at each endpoint and \(H=1\),

\[
J_r(E)=
\int_0^L\int_0^L
\frac{dp\,dq}{(p+q+iE)^r}.
\tag{14}
\]

For \(r>2\), direct integration gives

\[
J_r(E)=
\frac{
(2L+iE)^{2-r}
-2(L+iE)^{2-r}
+(iE)^{2-r}}
{(1-r)(2-r)}.
\tag{15}
\]

Thus \(J_r(E)\) has a nonzero \(E^{2-r}\) leading term. At \(r=2\), the growth is logarithmic, and \(r=1\) has a finite endpoint limit. These are signed integrals, so the higher-order power is not merely an artifact of taking absolute values.

The same issue is visible by local power counting. For \(a'\) left and \(b'\) right variables approaching the endpoint together, the two Vandermonde squares and the measure have degree \(a'^2+b'^2\). With exactly two poles per opposite pair, the denominator degree is \(2a'b'\), leaving

\[
a'^2+b'^2-2a'b'=(a'-b')^2\ge0.
\tag{16}
\]

Every subcluster is therefore at worst logarithmic. An additional unresolved pole can violate this property for a balanced subcluster. A source-jet estimate or a finite mark count does not remove that violation.

Consequently (10) supplies a uniform dense endpoint norm for a concrete class, while (15) specifies what remains to be proved for the complete mixed current: its higher color and merger jets must be kept in a representation with compensating zeros, grouped residues, or completed lower-dimensional terms. Merely counting those jets as \(O(D^2)\) is insufficient.
