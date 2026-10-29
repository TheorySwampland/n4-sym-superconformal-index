# Sharp scalar convolution and its extremal representation

Date: 2026-10-28. Thirteenth analytic batch, after commit `5ef911a`. Status: an exact finite representation of the complete target coefficient and a sharp formula for its extremal scalar polynomial coefficient. No new signed pressure theorem is obtained by this route. The unit entry and twelfth continuation were reread. No numerical scan, isolated-residue estimate, independent review, shared-report edit, or commit was performed.

## Result

The complete scalar-pole packet admits a finite scalar convolution after the three transverse coefficients have been extracted. The earlier degree bound on the equal-charge line extends sharply to every original transverse charge. Its highest scalar coefficient is the character of an explicit genuine representation, with one known fermionic sign.

For \(N\ge2\), write

\[
a=(A,B,C,D),\qquad
H=B+C+D,\qquad \ell=\min(B,C),\qquad
d=|B-C|,\qquad M=H+\ell.
\tag{1}
\]

For \(B,C\ge0\) and \(\ell+D\ge0\), the complete regular scalar polynomial defined in (5) below has

\[
\boxed{\deg_x P_{N;B,C,D}\le M.}
\tag{2}
\]

Its degree-\(M\) coefficient is exactly

\[
\boxed{
[x^M]P_{N;B,C,D}(U;x)
=(-1)^d
\chi_{\Lambda^d\mathfrak g}(U)
\chi_{\operatorname{Sym}^{\ell+D}\mathfrak g}(U)
\chi_{\operatorname{Sym}^{\ell}\mathfrak g}(U),
\qquad\mathfrak g=\mathfrak{sl}_N(\mathbb C).}
\tag{3}
\]

Every Adams mode of the three representations in (3) is included. If \(d\le N^2-1\), the displayed character is nonzero as a class function, so the bound (2) is sharp. If \(d>N^2-1\), the exterior power vanishes and the degree is lower.

For \(B=C=L\) and \(D=0\), equation (3) becomes

\[
[x^{3L}]P_{N;L,L,0}
=\chi_{\operatorname{Sym}^L\mathfrak g}^{\,2}.
\tag{4}
\]

After the scalar SU factor is included, its contribution to the original coefficient has the opposite sign and is a positive gauge-invariant multiplicity. This statement identifies one complete polynomial layer. It does not evaluate the sum of all layers or control its signed complement. In particular, it gives no lower bound for the original index and no improvement of its existing Gaussian cap.

## Complete transverse extraction

Keep the original physical source and balance relation,

\[
q=xuv/p,\qquad
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\]

For \(U\in U(N)\), let

\[
\chi_m(U)=|\operatorname{Tr}U^m|^2-1
=\operatorname{Tr}_{\mathfrak g}U^m.
\]

Define the actual transverse coefficient, before gauge integration, by

\[
\boxed{
P_{N;B,C,D}(U;x)
=[u^Bv^Cp^D]
\exp\!\left[\sum_{m\ge1}\frac{g_m}{m}\chi_m(U)\right].}
\tag{5}
\]

This uses the complete regular source, not the finite residual alphabet alone. Hence it retains the whole derivative background that is frozen in the auxiliary scalar-pole construction. Its SU subtraction is already present in \(\chi_m\).

The geometric expansion of \(h_m\) consists of terms with

\[
a,b\in\{0,1\},\qquad i,j\ge0,\qquad
a+b+i+j\ge1.
\]

The excluded zero-grade term cancels between the initial one and the constant term of the quotient. After multiplication by \(1-x^m\) and substitution of physical \(q\), each remaining monomial has charge

\[
(d_x,d_u,d_v,d_p)
=m(j+\varepsilon,a+j,b+j,i-j),
\qquad\varepsilon\in\{0,1\}.
\tag{6}
\]

The grade of such a monomial is

\[
d_u+d_v+d_p=m(a+b+i+j)\ge m.
\tag{7}
\]

At fixed transverse charge, the total of these grades is exactly \(H\). Consequently only finitely many factors and Adams modes can contribute to (5); modes above \(H\) cannot contribute. This is an exact consequence of extraction and does not truncate the physical integrand.

Every contributing monomial also has nonnegative \(u,v\) charge and has \(p\) charge at least minus its \(u\) charge and minus its \(v\) charge. Therefore (5) vanishes unless

\[
B,C\ge0,\qquad D\ge-\min(B,C).
\tag{8}
\]

## Two sharp scalar inequalities

Since the positive integer \(a+b+i+j\) is at least one, the elementary bounds

\[
\varepsilon\le a+2b+i+j,
\qquad
\varepsilon\le2a+b+i+j
\]

hold for every monomial in (6). Equivalently,

\[
\boxed{
d_x\le d_u+2d_v+d_p,
\qquad
d_x\le2d_u+d_v+d_p.}
\tag{9}
\]

Both inequalities are preserved under products. Summing them over a coefficient of (5) gives

\[
d_x\le\min(B+2C+D,2B+C+D)
=B+C+D+\min(B,C)=M.
\tag{10}
\]

This proves (2). On the equal-charge line it recovers the bound \(3L\) from [scalar-window-filter.md](scalar-window-filter.md), while for unequal transverse charges it is sharper than taking only the average of the two inequalities.

Suppose first that \(B\ge C\), so the first inequality in (9) is the controlling one. Equality requires

\[
\varepsilon=1,\qquad a+2b+i+j=1.
\]

Its only surviving complete source letters are

\[
xp,\qquad xq,\qquad -xu.
\tag{11}
\]

The positive signs of \(xp,xq\) come from multiplying the negative \(p,q\) letters of \(h\) by \(-x\). The negative \(xu\) letter comes from the positive \(u\) letter of \(h\). Thus the entire saturated face, including all its Adams modes, is

\[
\operatorname{PE}[(xp+xq-xu)\mathfrak g].
\tag{12}
\]

To reach transverse charge \((B,C,D)\), the numbers of these three letters must be

\[
\#(xq)=C,\qquad
\#(xp)=C+D,\qquad
\#(xu)=B-C.
\tag{13}
\]

The complete bosonic and fermionic identities

\[
\operatorname{PE}[z\mathfrak g]
=\sum_{k\ge0}z^k\chi_{\operatorname{Sym}^k\mathfrak g},
\qquad
\operatorname{PE}[-z\mathfrak g]
=\sum_{k=0}^{N^2-1}(-z)^k\chi_{\Lambda^k\mathfrak g}
\tag{14}
\]

give (3) in this case. When \(C\ge B\), the controlling face is instead \(xp+xq-xv\), and the same calculation proves the symmetric formula. At \(B=C\), no fermionic letter is allowed on the intersection of the two faces; precisely \(L\) copies of each complete bosonic alphabet remain. This proves (4).

## Scalar Cauchy convolution

Let \(W=\mathbb C^N\otimes(\mathbb C^N)^*\). Its complete scalar factor is

\[
\exp\!\left[\sum_{m\ge1}\frac{x^m}{m}|\operatorname{Tr}U^m|^2\right]
=\frac1{\det(1-xW)}
=\sum_{k\ge0}h_k[W](U)x^k,
\tag{15}
\]

where \(h_k[W]\) is the character of \(\operatorname{Sym}^kW\). Cauchy's character identity gives the pointwise positivity

\[
h_k[W](U)
=\sum_{\substack{\lambda\vdash k\\\ell(\lambda)\le N}}
|s_\lambda(U)|^2\ge0.
\tag{16}
\]

The scalar SU factor is exactly \((1-x)\). Put

\[
Q_{N;B,C,D}(U;x)=(1-x)P_{N;B,C,D}(U;x)
=\sum_{j=0}^{M+1}Q_j(U)x^j.
\tag{17}
\]

Then the complete original four-charge coefficient is

\[
\boxed{
c_N(A,B,C,D)
=\int_{U(N)}\sum_{j=0}^{M+1}
Q_j(U)h_{A-j}[W](U)\,dU,}
\tag{18}
\]

with \(h_k=0\) for \(k<0\). Passing from \(SU(N)\) to \(U(N)\) is exact here because every character in (18) is invariant under the common central phase. All coefficient sums are finite before this integration.

The [complete scalar-pole identity](singlet-boundary-asymptotic.md) gives

\[
c_N=s_N^{\rm sc}+o_N,
\qquad\operatorname{supp}o_N\subset\{H\ge N^2\}.
\tag{19}
\]

Therefore, whenever \(H<N^2\), equation (18) is also an exact representation of the entire retained scalar-pole coefficient \(s_N^{\rm sc}(A,B,C,D)\). The repeated scalar poles, frozen derivative background, and physical phases have not been removed; (19) transfers the already completed current to this coefficient formula.

At the target

\[
\alpha_\star=(1,b,b,0),\qquad
b=\frac{544}{3375},\qquad n=N^2,
\]

the whole sufficiently small fixed charge window has \(H<n\). On the central sequence \(A/n\to1\), \(L/n\to b\), every scalar index in (18) satisfies

\[
A-j\ge A-3L-1
=\left(\frac{581}{1125}+o(1)\right)n.
\tag{20}
\]

A positive lower bound proportional to \(n\) also holds uniformly on a sufficiently small target window. Thus this formula does not reduce to finitely many scalar degrees. It is a finite sum of macroscopic scalar-degree gauge correlations.

## Extremal layer and exact remaining sum

Assume \(A\ge M+1\). Set

\[
V_{B,C,D}
=\Lambda^d\mathfrak g\otimes
\operatorname{Sym}^{\ell+D}\mathfrak g\otimes
\operatorname{Sym}^{\ell}\mathfrak g.
\]

Equations (3) and (17) show that the top layer of (18) is

\[
\boxed{
T_N(A,B,C,D)
=(-1)^{d+1}
\dim\left(
\operatorname{Sym}^{A-M-1}W\otimes V_{B,C,D}
\right)^{U(N)}.}
\tag{21}
\]

The remaining sum is defined exactly by

\[
R_N(A,B,C,D)
=\int_{U(N)}\sum_{j=0}^{M}
Q_j(U)h_{A-j}[W](U)\,dU.
\tag{22}
\]

For \(H<n\), the complete scalar-pole coefficient is consequently

\[
\boxed{s_N^{\rm sc}(A,B,C,D)=T_N(A,B,C,D)+R_N(A,B,C,D).}
\tag{23}
\]

The top layer is a whole saturated source face, not an isolated diagonal scalar residue. Nevertheless it is only one layer of the complete scalar convolution, and (22) remains a signed sum.

On the equal-charge line, (21) specializes to

\[
T_N(A,L,L,0)
=-\int_{U(N)}h_{A-3L-1}[W]
\chi_{\operatorname{Sym}^L\mathfrak g}^{\,2}\,dU.
\tag{24}
\]

For \(N\ge2\), its magnitude is a strictly positive integer. Indeed, \(\operatorname{Sym}^{A-3L-1}W\) contains a trivial representation generated by powers of the scalar trace, and the self-dual nonzero representation \(\operatorname{Sym}^L\mathfrak g\) has a trivial summand in its tensor square. This proves nonvanishing of that layer only.

## Limitation of the route

No asymptotic for the invariant multiplicity in (21), and no sufficiently small bound for the complete sum (22), has been established here. Even knowing the exact large-rank rate of the positive multiplicity in (24) would not determine the rate of (23). Its full complementary sum is at precisely the same original charges and can cancel it.

Pointwise positivity of (16) also does not give a sign to (18): the characters \(Q_j\) remain signed and are correlated with the same gauge variable. Replacing those correlations by separate positive norms loses the quantity that must be evaluated. The finite scalar polynomial does not imply a uniform large-scalar-degree stabilization after gauge integration when the transverse degrees themselves are proportional to \(N^2\).

The new result of this supporting route is the sharp degree \(H+\min(B,C)\), its complete representation formula (3), and the exact all-charge convolution and remaining sum (18), (22). The original target equality, its full four-charge Gaussian norm, and the signed scalar-pole rate outside the separately evaluated physical phase family remain unresolved. No pressure value is assigned to (21) or to (23).
