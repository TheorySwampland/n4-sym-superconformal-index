# Determinant-layer reduction of the complete native p1 packet

The actual finite-rank \(p_1\) packet, including its diagonal thermal density, has an exact determinant-layer reduction. It becomes a constant term of a boundary Laurent exponential, with the determinant-layer bath summed once. The boundary symbols commute algebraically; this does not make them normal in a positive complex-parameter metric.

The same block decomposition gives an actual all-order joint coefficient bound
\[
\boxed{
\|\mathcal S_{N,r}\|_{Q,H,U}
\le A_N(Q,H,U)\bigl(N^2\mathcal J(H,U)^2\bigr)^r,
\qquad
\log A_N=O_{Q,H,U}(N).
}
\tag{1}
\]
Here \(\mathcal J\) is the diagonal commutator bound from [the native boundary calculation](ward-native-diagonal-commutator.md). Its square has leading logarithmic constant \(\pi^2\), exactly the excluded threshold for the proposed corner argument. No bound paying only one \(\mathcal J\) per pair is proved. The derivation awaits independent review.

## Actual weighted packet

Use the finite Macdonald polynomial space with parameters \((h,u)\), multiplication \(M=M_{p_1}\), and its finite bilinear adjoint \(A=M^{\dagger_N}\). All adjoints below mean rational continuation of the finite Macdonald pairing; they do not conjugate \(h,u\).

Write
\[
D_{N,\lambda}
=\prod_{i=1}^N
 \frac{(u^{N-i+1};h)_{\lambda_i}}
      {(hu^{N-i};h)_{\lambda_i}},
\qquad
g_{N,\lambda}=\frac{D_{N,\lambda}}{b_\lambda}.
\tag{2}
\]
Let \(\mathsf D\) be polynomial degree and let \(D_N\) denote the diagonal operator in (2). The packet considered here is
\[
\mathcal S_{N,r}
=W_N\operatorname{Tr}\!\left(q^{\mathsf D}D_NA^rM^r\right),
\qquad
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty}.
\tag{3}
\]
The density \(D_N\) is retained. In particular, applying the unweighted thermal commutator recurrence directly to (3) would omit an additional density commutator.

## Determinant layer

Every partition of length at most \(N\) has a unique decomposition
\[
\lambda=\nu+k(1^N),\qquad \nu_N=0,\quad k\ge0.
\tag{4}
\]
Let \(\mathcal H_\partial\) be the span of \(P_\nu\) with \(\nu_N=0\), equipped with the restriction of the rank-\(N\) pairing. Determinant multiplication is an isometry and translates the Macdonald basis, so (4) identifies the full space with
\[
\ell^2(\mathbb Z_{\ge0})\otimes\mathcal H_\partial,
\qquad
\mathsf D=N\mathsf n+\mathsf D_\partial.
\tag{5}
\]
This is first an algebraic graded identification; no positive metric at complex parameters is asserted.

Put
\[
B=P_0MP_0,\qquad T=P_0M_{e_{N-1}},
\tag{6}
\]
where \(P_0\) is the zero-determinant-layer projection. On the boundary basis, \(B\) has exactly the rank-\(N-1\) multiplication-by-\(p_1\) matrix. Its adjoint \(B^\dagger\), however, uses the restricted rank-\(N\) metric, not the usual rank-\(N-1\) metric.

Multiplication by \(p_1\) can increase the last part by at most one. Its zero-layer block is \(B\), while its one-layer block is
\[
S^{\dagger_N}MP_0
=M_{e_{N-1}}^{\dagger_N}P_0=T^\dagger.
\]
Consequently
\[
\boxed{
M=I\otimes B+S_+\otimes T^\dagger,
\qquad
A=I\otimes B^\dagger+S_-\otimes T.
}
\tag{7}
\]
Here \(S_+\) is the unilateral layer shift and \(S_-=S_+^{\mathsf T}\).

The compressed multiplications \(B,T\) commute, as do their adjoints. Comparing (7) with the exact boundary commutator
\[
[A,M]=|0\rangle\langle0|\otimes T^\dagger T
\]
gives
\[
[B^\dagger,B]=T^\dagger T-TT^\dagger.
\tag{8}
\]
Define the bilateral Laurent symbols
\[
L(\zeta)=B+\zeta T^\dagger,\qquad
L^\sharp(\zeta)=B^\dagger+\zeta^{-1}T.
\tag{9}
\]
Then (8) and the two multiplication commutativities imply
\[
\boxed{[L^\sharp(\zeta),L(\zeta)]=0.}
\tag{10}
\]
The symbol \(\sharp\) denotes the displayed bilinear operation.

## Exact p1 generating packet

The symbol \(L\) has only nonnegative layer powers and \(L^\sharp\) only nonpositive ones. Let \(\Pi_+\) project the bilateral layer space onto nonnegative layers. The analytic and coanalytic Toeplitz identities give
\[
A^rM^r
=\Pi_+(L^\sharp)^rL^r\Pi_+.
\tag{11}
\]
In particular, every diagonal layer block is the same operator,
\[
[A^rM^r]_{kk}
=\operatorname{CT}_\zeta (L^\sharp(\zeta))^rL(\zeta)^r.
\tag{12}
\]

Define the diagonal boundary density by
\[
\overline D_N(\nu;q)
=\sum_{k\ge0}q^{Nk}D_{N,\nu+k(1^N)}.
\tag{13}
\]
The bar in this notation means the summed layer density, not a coefficient majorant. Equations (3), (5), and (12) yield the exact identity
\[
\boxed{
\frac{\mathcal S_{N,r}}{W_N}
=\operatorname{Tr}_{\partial}\!\left[
 q^{\mathsf D_\partial}\overline D_N(q)
 \operatorname{CT}_\zeta (L^\sharp)^rL^r
\right].
}
\tag{14}
\]
Using (10), its thermal exponential generating function is
\[
\boxed{
\sum_{r\ge0}\frac{z^r}{r!}\frac{\mathcal S_{N,r}}{W_N}
=\operatorname{Tr}_{\partial}\!\left[
 q^{\mathsf D_\partial}\overline D_N(q)
 \operatorname{CT}_\zeta e^{zL^\sharp(\zeta)L(\zeta)}
\right].
}
\tag{15}
\]
There is also the paired coherent form
\[
\sum_{r\ge0}\frac{x^ry^r}{(r!)^2}\frac{\mathcal S_{N,r}}{W_N}
=\operatorname{Tr}_{\partial}\!\left[
 q^{\mathsf D_\partial}\overline D_N(q)
 \operatorname{CT}_\zeta e^{xL^\sharp(\zeta)+yL(\zeta)}
\right].
\tag{16}
\]
Terms with unequal powers of \(x,y\) vanish in the graded trace. These formulas retain the original diagonal density, rather than dropping its commutator with \(A\).

## The layer density is a common cost

For strict \(H,U<1\), define
\[
\begin{aligned}
D_+(H,U)
&=\prod_{a,d\ge0}
 \frac{1+H^aU^{d+1}}{1-H^{a+1}U^d},\\
D_-(H,U)
&=\prod_{a,d\ge0}
 \frac{1+H^{a+1}U^d}{1-H^aU^{d+1}}.
\end{aligned}
\tag{17}
\]
Both products converge, and none of their denominator monomials is one. The product (2) uses a subset of the pairs \((a,d)\) in (17), so
\[
\sup_{N,\lambda}\|D_{N,\lambda}\|_{H,U}\le D_+,
\qquad
\sup_{N,\lambda}\|D_{N,\lambda}^{-1}\|_{H,U}\le D_-.
\tag{18}
\]
In particular,
\[
\|\overline D_N(\nu;q)\|_{Q,H,U}
\le\frac{D_+}{1-Q^N},
\tag{19}
\]
and the scalar sum over the boundary bath is bounded by
\[
\sum_{\nu_N=0}Q^{|\nu|}
 \|\overline D_N(\nu;q)\|_{Q,H,U}
\le
\frac{D_+}{(1-Q)(Q;Q)_\infty}.
\tag{20}
\]
Thus the complete determinant-layer bath has a rank-independent coefficient-norm bound, paid once. This does not estimate the mixed Laurent exponential in (15).

## A complex coefficient bound with squared commutator cost

The block identity also gives a direct matrix bound in ordinary \(P_\lambda\) coordinates. In these coordinates \(T^\dagger\) is a weighted partial shift; its nonzero weight at \(\nu=\mu+(1^{N-1})\) is
\[
\frac{g_{N,\nu}}{g_{N,\mu}}=c_{N,\mu}.
\]
The bound proved in the native commutator calculation is
\[
\|c_{N,\mu}\|_{H,U}\le\mathcal J(H,U).
\tag{21}
\]
Induction in (7), beginning with the rank-one unilateral shift, shows that every nonzero coefficient of \(M\) has joint norm at most \(\mathcal J\). Each row and each column has at most \(N\) nonzero entries. Hence the entry-majorant matrix \(\mathfrak M_N\) satisfies
\[
\|\mathfrak M_N\|_{\ell^1\to\ell^1}\le N\mathcal J,
\qquad
\|\mathfrak M_N\|_{\ell^\infty\to\ell^\infty}\le N\mathcal J,
\qquad
\|\mathfrak M_N\|_{\ell^2\to\ell^2}\le N\mathcal J.
\tag{22}
\]
The same bound holds for its transpose. These are bounds on the full parameter coefficient majorant, not just on a positive-real specialization.

The finite Gram similarity can be paid once for an entire paired word. Set
\[
B_+=\frac{(-U;H)_\infty}{(H;H)_\infty},
\qquad
B_-=\frac{(-H;H)_\infty}{(U;H)_\infty}.
\tag{23}
\]
The hook product for \(b_\lambda\), grouped by rows and then bounded by all nonnegative arm lengths, gives
\[
\|b_\lambda\|_{H,U}\le B_+^N,\qquad
\|b_\lambda^{-1}\|_{H,U}\le B_-^N.
\tag{24}
\]
Together with (18), the diagonal matrix \(G_N=\operatorname{diag}(g_{N,\lambda})\) obeys
\[
\|\overline G_N\|_{\rm op}\le D_+B_-^N,\qquad
\|\overline{G_N^{-1}}\|_{\rm op}\le D_-B_+^N.
\tag{25}
\]
Here the overlines in (25) denote coefficient majorants.

Bilinear adjunction in this fixed coordinate matrix is exactly
\[
A=G_N^{-1}M^{\mathsf T}G_N.
\]
Therefore
\[
A^rM^r=G_N^{-1}(M^{\mathsf T})^rG_NM^r.
\tag{26}
\]
No repeated Gram condition cost is needed. Equations (22), (25), and (26) imply
\[
\left\|\overline{A^rM^r}\right\|_{\rm op}
\le D_+D_-(B_+B_-)^N(N^2\mathcal J^2)^r.
\tag{27}
\]
Taking diagonal entries, retaining the diagonal density, and summing the degree weight gives
\[
\left\|
\operatorname{Tr}(q^{\mathsf D}D_NA^rM^r)
\right\|_{Q,H,U}
\le
\frac{D_+^2D_-}{(Q;Q)_\infty}
 (B_+B_-)^N(N^2\mathcal J^2)^r.
\tag{28}
\]
Finally,
\[
\|W_N\|_{H,U}
\le W_*:=\frac1{(U;U)_\infty(H;H)_\infty}.
\]
Thus (1) holds with the explicit common prefactor
\[
\boxed{
A_N=
\frac{W_*D_+^2D_-}{(Q;Q)_\infty}
 (B_+B_-)^N.
}
\tag{29}
\]
All parameters are fixed before the rank limit, so \(\log A_N=O_{Q,H,U}(N)\). This proof uses the rational Macdonald-coordinate matrices and trace invariance; it does not assume a bounded change from the Macdonald basis to a fixed positive physical metric.

## Threshold and remaining mixed word

Writing \(\beta=-\log H\), the established diagonal bound gives
\[
\log\mathcal J(H,U)
\le\frac{\pi^2}{2\beta}+\log\frac2{1-U}.
\]
The source constant in (1) consequently satisfies only
\[
\boxed{
\log(\mathcal J^2)
\le\frac{\pi^2}{\beta}+2\log\frac2{1-U}.
}
\tag{30}
\]
At \(H=e^{-c/\theta}\), this is \((\pi^2/c)\theta+O(\log\theta)\). Its leading constant is exactly \(\pi^2\), whereas the weakened corner criterion needs an explicit constant below some \(c<\pi^2\). Hence (1) is an actual complex-parameter packet bound but is not a qualifying pressure estimate.

The complete determinant-only packets have the stronger uniform shift bound in the native commutator note. The symbols in (15), however, contain all mixed \(B,T^\dagger,B^\dagger,T\) words. Their algebraic commutativity in (10) is not positivity or Hilbert-space normality at complex parameters. No estimate reducing their cost from \(\mathcal J^2\) to one \(\mathcal J\) per pair is established.

The result concerns the complete \(p_1\) packet. It does not supply the common all-source bound or the full thermal-index pressure bound.
