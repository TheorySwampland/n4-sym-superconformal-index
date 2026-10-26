# Scalar first jet and additive subtraction

Date: 2026-10-27. Batch 51. The complete signed scalar numerator has an exact first derivative at the scalar wall. Combining it with the existing cyclotomic constraints gives an additive subtraction whose explicit part has scalar degree \(O(K+N)\) and subexponential transverse coefficient mass. The remaining polynomial has both factors \(1-x^N\) and \(1-x^{N-1}\) removed. At the first mixed four-charge sector this residual is exactly \((1+x)^2\), independent of rank. At intensive transverse charge its scalar degree can still be \(\Theta(N^3)\); no pressure-capture theorem is claimed.

The [entry](../ENTRY.md) was reread in full. The Markdown style skill is used. The inputs are the exact [scalar module and cyclotomic constraints](scalar-module.md), the [sharp scalar degree](scalar-degree.md), and the species count in the [harmonic cap](scalar-harmonic-cap-30.md). The cyclotomic constraints are earlier results, not new claims of this note. Every statement below applies to all integer ranks \(N\ge2\), including both parity subsequences, and keeps the original four charges.

## Exact first jet

Write \(x=x_1\), \(u=x_2\), \(v=x_3\), \(p=y\), and impose \(q=xuv/p\). Define

\[
A(u,v,p,q)=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad g=(1-x)A.
\tag{1}
\]

All formal operations use the positive transverse grading

\[
K=b+c+d,
\qquad \deg_K u=\deg_K v=\deg_K p=\deg_K q=1.
\]

Let

\[
P_N(x;u,v,p)=D_N(x)\mathcal I_{SU(N)}(x,u,v,p),
\qquad D_N(x)=\prod_{j=2}^N(1-x^j),
\]

and introduce the rank-independent signed series

\[
R(x;u,v,p)=\operatorname{PE}[-g].
\tag{2}
\]

Each transverse coefficient of \(P_N\) and \(R\) is an integral polynomial in \(x\). Their transverse constant terms are one. Their wall values and first scalar derivatives obey

\[
P_N(1)=R(1)=1,
\qquad
\boxed{P_N'(1)=-(N-1)R'(1).}
\tag{3}
\]

More explicitly, with \(q_0=uv/p\),

\[
R'(1)=\sum_{m\ge1}A(u^m,v^m,p^m,q_0^m).
\tag{4}
\]

The primes differentiate at fixed original transverse fugacities \((u,v,p)\); in particular \(q=xuv/p\) is differentiated as well.

To prove (3), let \(\mathcal L_{N,x}\) be the linear harmonic multiplicity functional on the representation ring, \(\mathcal L_{N,x}(V)=B_V(x)\). The exact numerator is

\[
P_N=\mathcal L_{N,x}(W_N(x)),
\qquad W_N(x)=\operatorname{PE}[g\chi_{\rm adj}].
\]

At \(x=1\), every nonconstant transverse coefficient of \(W_N\) vanishes. Thus the derivative of the functional contributes only \(\mathcal L_{N,x}'(1)=B_{\mathbf1}'(1)=0\). Differentiating the plethystic exponential gives

\[
W_N'(1)=-\sum_{m\ge1}
A(u^m,v^m,p^m,q_0^m)\,\psi_m(\mathfrak{sl}_N).
\tag{5}
\]

The factor \(1-x^m\) makes derivatives of \(q^m\) disappear at this first derivative. Kostant's multiplicity identity says \(\mathcal L_{N,1}(V)=\dim V^T\), interpreted linearly for virtual representations. The weights of \(\psi_m(\mathfrak{sl}_N)\) are the roots multiplied by \(m\), together with \(N-1\) zero weights. Therefore

\[
\mathcal L_{N,1}(\psi_m(\mathfrak{sl}_N))=N-1.
\]

Equations (3) and (4) follow. This uses the complete virtual source; it does not estimate its positive and negative summands separately.

For the balanced original sector \(\beta=(b,b,0)\), \(b\ge1\), the coefficient of \(u^bv^b p^0\) in \(A(u,v,p,uv/p)\) is \(-2\). Only Adams orders dividing \(b\) contribute to (4). Hence

\[
\boxed{P'_{N,(b,b,0)}(1)=2(N-1)\tau(b),}
\tag{6}
\]

where \(\tau(b)\) is the number of positive divisors of \(b\). The sum of scalar-degree-weighted signed coefficients is thus small even when their full scalar support reaches order \(N^3\).

As a direct arithmetic check, (6) agrees with all four stored exact original-charge sample polynomials in [scalar_numerator_result.json](scalar_numerator_result.json), at \(N=2,3\) and \(b=1,2\). This check is not an asymptotic input.

## Double factor

Put

\[
B_{\rm ad}(x)=x+x^2+\cdots+x^{N-1},
\qquad H_N(x)=(1-x^N)(1-x^{N-1}).
\]

There is an integral polynomial series \(C_N\), coefficientwise in the original transverse charges, such that

\[
\boxed{
P_N=1-B_{\rm ad}(R-1)+H_N C_N.
}
\tag{7}
\]

Here \(C_{N,0}=0\). To see the divisibility, use the previously proved identities

\[
P_N\equiv1\pmod{1-x^{N-1}},
\qquad P_N^U\equiv1\pmod{1-x^N},
\qquad P_N^U=P_N/R.
\tag{8}
\]

The last equality follows from \(P_1^U=\operatorname{PE}[g]=R^{-1}\). The inverse exists in the formal transverse ring and has polynomial coefficients. Thus \(P_N\equiv R\pmod{1-x^N}\).

Let \(F_N=1-B_{\rm ad}(R-1)\). At a nontrivial \((N-1)\)-st root, \(B_{\rm ad}=0\), so \(F_N=1\). At a nontrivial \(N\)-th root, \(B_{\rm ad}=-1\), so \(F_N=R\). At \(x=1\), both equal one. The difference \(P_N-F_N\) therefore vanishes at every root of \(H_N\). Its first derivative at one also vanishes by (3), since

\[
F_N'(1)=-(N-1)R'(1).
\]

The only repeated root of \(H_N\) is its double root at one. Consequently \(H_N\) divides the difference. Its leading coefficient is one, so polynomial division preserves integrality. This proves (7), including \(N=2\).

## Size of the explicit term

For an admissible fixed transverse charge \(\beta=(b,c,d)\), put \(S_\beta=K+\min(b,c)\). The same letter count used for the sharp degree bound gives

\[
\deg_x R_\beta\le S_\beta\le2K.
\tag{9}
\]

Indeed a Fock monomial has at most \(K\) residual letters, and its total number of \(q\) powers is at most \(\min(b,c)\). Its intrinsic scalar degree is at most their sum. Thus the nonconstant transverse coefficient of the explicit term in (7) has degree at most

\[
2K+N-1.
\tag{10}
\]

For its coefficient mass, use the injective refinement \(u=tr\), \(v=t/r\), \(p=tw\), \(q=xt/w\). At transverse degree \(k\), the exact residual letter \(g\) has \(3k+1\) positive and \(3k+1\) negative monomials before any grouping. Changing \(g\) to \(-g\) interchanges these counts. Taking absolute coefficients only to establish an upper bound gives

\[
\sum_{j,b,c,d:\ b+c+d=K}
\left|[x^ju^bv^cp^d]R\right|
\le [t^K]\prod_{k\ge1}
\left(\frac{1+t^k}{1-t^k}\right)^{3k+1}
\le \exp\bigl(C(K+1)^{2/3}\bigr).
\tag{11}
\]

The last bound follows from \(\log Z(e^{-\eta})\le C\eta^{-2}\), \(0<\eta\le1\), and the choice \(\eta\asymp(K+1)^{-1/3}\). Hence multiplying by \(B_{\rm ad}\) costs only \(N-1\). When \(K=O(N^2)\), the entire explicit term has zero \(N^2\) exponential rate, and its scalar support is \(O(N^2)\).

This upper bound is applied to the exact rank-independent subtraction only. It is not a lower bound for the full signed numerator and does not promote an unsigned Fock sector to a physical index sector.

## First mixed sector

At \(\beta=(1,1,0)\), the independent-letter extraction receives \(uv\) and \(pq\) terms. Equation (2) gives

\[
R_{(1,1,0)}=(1+x)(1-x)(2-x).
\tag{12}
\]

The exact all-rank numerator recorded in the [scalar degree calculation](scalar-degree.md) expands to

\[
\begin{aligned}
P_{N,(1,1,0)}={}&1+x^3-x^{N-1}-x^N
-2x^{N+1}-2x^{N+2}\\
&+x^{2N-1}+2x^{2N}+x^{2N+1}.
\end{aligned}
\tag{13}
\]

Substituting (12) into (7) and collecting powers gives the exact identity

\[
\boxed{C_{N,(1,1,0)}=(1+x)^2\qquad(N\ge2).}
\tag{14}
\]

This additive subtraction removes all rank dependence at this first mixed sector. The earlier multiplicative derivative-tower subtraction instead left a polynomial of degree \(2N\); the operations are different, so their degree statements do not conflict.

## Remaining scalar distribution

The new subtraction isolates the unknown distribution in one actual signed residual polynomial. It does not bound that distribution. For balanced \(\beta=(b,b,d)\), let \(M=NK+b\) be the exact numerator degree. Whenever \(M>S_\beta+N-1\), (9) implies

\[
\deg C_{N,\beta}=M-(2N-1),
\qquad [x^{M-(2N-1)}]C_{N,\beta}=1.
\tag{15}
\]

In particular, at \((b,b,d)=(3N^2,3N^2,0)\), its degree is \(6N^3+3N^2-2N+1\). The first mixed cancellation therefore does not extend to a general \(O(N^2)\) degree theorem.

For scalar prefixes, multiplication by \(H_N\) has coefficient norm at most four, and

\[
H_N^{-1}=\sum_{a,b\ge0}x^{aN+b(N-1)}
\]

has prefix mass at most \((L+1)^2\) through degree \(L\). Thus at polynomial scalar cutoffs the passage between \(C_N\) and \(H_NC_N\) costs only subexponential mass and shifts degrees by \(O(N)\). Together with the explicit term's bound (11), any strictly positive \(N^2\) coefficient pressure and its scalar-capture question remain in \(C_N\). This is an exact simplification of the unresolved numerator, not a proof that its superquadratic part is negligible or captured at scalar charge \(O(N^2)\).
