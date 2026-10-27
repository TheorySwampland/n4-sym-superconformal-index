# Flavor completion and Ward bulk comparison

Batch 65, starting from `fcae678`. The two first-flavor tangents used in batch 64 agree at the actual zero-source coefficient. Nevertheless, their displayed correction operators cannot be identified: on the same unchanged carrier \(F=1\), the actual Ward bulk is identically zero, while the physically normalized rank-two Abel boundary has nonzero normal residues. An exact projector commutator identifies the accompanying transfer between neutral and charged content when the density is moved into the carrier.

This is a comparison inside the original rank-two physical normalization. It does not assert that the Abel boundary alone gives the completed restored period, or that the projector commutator equals that individual boundary. A full identity would have to include the other neutral and contact terms.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. This short joint endpoint combines the exact [Ward bulk](macdonald-independent-flavor-ward-obstruction-64.md) with the [rank-two Abel completion](macdonald-independent-flavor-completion-64.md). The marked-determinant route supplied the physical boundary normalization below. No child, numerical calculation, old rerun, broad inverse construction, report edit, or commit was used.

## Same physical tangent at zero source

Keep the original independent coordinates \((t,u,z,p)\), with \(q=tuz/p\), and put \(x=pt\). At \(u=p^2\), the two tangent directions are

\[
V=u\partial_u\big|_{t,z,p},
\qquad
W=u\partial_u-z\partial_z\big|_{t,p},
\qquad V-W=z\partial_z.
\tag{1}
\]

The direction \(W\) holds \(q\) fixed. For an actual physical period \(\mathcal I\), first use its holomorphic source germ in the defining chamber. Then

\[
\boxed{[z^0]V\mathcal I=[z^0]W\mathcal I.}
\tag{2}
\]

This follows coefficientwise from \([z^0]z\partial_z=0\), and continues with the same meromorphic coefficient functions. The identification is made on the complete actual period. It does not set \(q=0\) separately inside the annular cocycle, whose terms contain \(\Phi_p(qr)\) and whose inner contour degenerates as \(q\to0\).

## The actual Ward bulk on the constant carrier

For the generic density, the exact current identity is

\[
\mathcal J[F]
=\mathcal J[E_iF]+\mathcal S_i[D_iF]
+\mathcal J[(R_i-1)T_iD_iF].
\tag{3}
\]

Here \(E_i\) selects zero original-label charge, \(D_i\) has multiplier \((1-q^{k_i})^{-1}\) on nonzero charge and zero on charge zero, and \(R_i\) is the actual density cocycle. All contour residues in \(\mathcal S_i\) are complete and inherited.

For the unchanged allowed carrier \(F=1\),

\[
E_i1=1,\qquad D_i1=0,
\qquad
\boxed{\mathcal J[(R_i-1)T_iD_i1]=0.}
\tag{4}
\]

This identity holds before specialization, differentiation, source extraction, or abelian division. Hence its first derivative in either direction of (1), and its coefficient \(z^0\), are zero as well. The first-flavor period for this carrier belongs entirely to the neutral term \(\mathcal J_1[E_i1]=\mathcal J_1[1]\) of this decomposition.

## Physically normalized Abel boundary

At rank two and \(z^0\), the same first physical flavor tangent is represented on the terminating density by

\[
A_\xi^G
=\sum_{n\ge1}\xi^n a_n(x,p)\chi_n^G,
\qquad
a_n=\frac{p^{2n}-x^np^n}{1-p^n},
\qquad
\chi_n^U=2+r^n+r^{-n},\quad \chi_n^{SU}=\chi_n^U-1.
\tag{5}
\]

The Abel parameter \(\xi\) is removed from its convergent region. For the ordered singleton cut, the finite charged map and its Abel completion give

\[
[p^0]\operatorname{Jet}_{1,1}A_\xi^G
=-\frac{(x-1)x\xi}{1-\xi x^2}.
\tag{6}
\]

The jet has no negative nome powers. Its physical ordered \((1,1)\) summand has the normalization

\[
\mathscr B_\xi^G
=c_2^G x^{-6}b_1(x,p)^2
\operatorname{Jet}_{1,1}A_\xi^G,
\qquad
b_1(x,p)=\frac{x(1-p)}{(x-1)(1-p/x)}.
\tag{7}
\]

The scalar conventions are those of the [actual physical reciprocal assembly](macdonald-marked-boundary-assembly-62.md). Their leading nome terms are

\[
c_2^U=p^4,
\qquad
c_2^{SU}=p^3x(x-1)+O(p^4).
\tag{8}
\]

Thus (6)--(8), including the original single \(SU\) scalar, give

\[
\boxed{
[p^4]\mathscr B_\xi^U
=-\frac{x^{-3}\xi}{(x-1)(1-\xi x^2)},
\qquad
[p^3]\mathscr B_\xi^{SU}
=-\frac{x^{-2}\xi}{1-\xi x^2}.
}
\tag{9}
\]

Take \(\xi\to1\) first for \(|x|<1\), then continue the resulting functions to \(x=-\sqrt{1-h}\). Their exact leading normal coefficients are

\[
\boxed{
[h^{-1}p^4]\mathscr B^U=-\frac12,
\qquad
[h^{-1}p^3]\mathscr B^{SU}=-1.
}
\tag{10}
\]

These are coefficients of the normalized Abel-completed charged boundary, not merely of its unnormalized jet. They concern the same constant original carrier and, by (2), the same zero-source physical tangent. Their nonzero values cannot equal the Ward bulk in (4). This proves nonidentification of these two displayed correction operators. It does not compare the Abel boundary alone with the complete original period.

## Exact neutral reallocation

The reason is that the two constructions place the restored density on different sides of the charge projector. Let \(\mathcal J_0^G\) be the actual terminating rank-two period with its full physical normalization. Write the exact density-restoration relation as

\[
\mathcal J_\eta^G[F]
=\mathcal J_0^G[\mathcal D_\eta^G F],
\qquad
A^G=\left.\partial_\eta\mathcal D_\eta^G\right|_{\eta=0}.
\tag{11}
\]

The original-cycle prescription is common to both sides, first in their defining chamber. For \(SU\), \(\mathcal D_\eta^{SU}\) includes the one full abelian restoration factor, equivalently the character \(\chi_n^{SU}\) in (5). The gauge projector \(E\) is kept on the original labels.

For the infinite source, \(E(\mathcal D_\eta^GF)\) is defined in the original convergent Laurent annulus, or by its convergent finite-mode completion there; only the complete expressions are continued. This is not a claim of finite-carrier closure. The difference of the two neutral terms is exactly

\[
\boxed{
\mathcal J_\eta^G[EF]
-\mathcal J_0^G[E(\mathcal D_\eta^G F)]
=\mathcal J_0^G[(M_{\mathcal D_\eta^G}E
-EM_{\mathcal D_\eta^G})F].
}
\tag{12}
\]

Here \(M\) denotes multiplication. For \(F=1\), the first derivative reads

\[
\boxed{
\mathcal J_1^G[1]-\mathcal J_0^G[EA^G]
=\mathcal J_0^G[A^G-EA^G].
}
\tag{13}
\]

At \(z^0\), its gauge content is explicit:

\[
EA^U=2\sum_{n\ge1}a_n,
\qquad EA^{SU}=\sum_{n\ge1}a_n,
\qquad
A^G-EA^G=\sum_{n\ge1}a_n(r^n+r^{-n}).
\tag{14}
\]

These identities can first be read with a finite cutoff or convergent Abel factor on the original contour. Their completed actual-period meaning is fixed by (11), rather than by completing an individual cut in isolation.

Consequently a charged contribution can be created when the density derivative is treated as a carrier even though the Ward bulk on the unchanged carrier is zero. Equation (13) identifies the actual period whose neutral-to-charged reallocation must be represented. It does not equate that whole period with the single ordered boundary in (10); the other reciprocal, neutral, and contact terms still participate.

The finite endpoint is therefore precise: tangent choice does not explain the discrepancy at \(z^0\), and the two correction operators are genuinely different. Any future completed identity must reconcile the explicit projector commutator (12) with the whole signed boundary assembly before assigning the Abel pole to an annular Ward bulk. No broader inverse or full-index asymptotic is asserted.
