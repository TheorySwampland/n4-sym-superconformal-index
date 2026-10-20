# Boundary row source

Date: 2026-10-20. The uncleared boundary rows of the triangular compact-core identity can be retained as raw moment currents instead of being estimated at a pole contact. This leaves a signed pole-cleared analytic core of rank at least \(m-d\), with \(d=O(D)\). Every exposed boundary-row determinant retains both raw diagonal zero sets. Its quotient is a Laurent polynomial with holomorphic coefficients; its coefficient allowance is \(O(MD)\), rather than a quadratic rank logarithm. On a fixed physical source tube, normalized source jets can then be taken after the signed core and original Gaussian source estimate. Their order does not replace the \(O(D)\) source-field coefficient by \(O(ND)\). The complete raw current, including endpoint clipping, its singular kernel, and its coefficient norm, remains outside this source estimate. The deduction has not undergone a separate review.

The actual stopped current and the original-source convention are [damping-side exceptional prism](double-scalar-damping-prism.md). The exact triangular identity is [compact light core](squashed-geronimus.md), its same-endpoint version is [cleared contour core](double-scalar-cleared-contour-core.md), and its selected-minor tail is [adaptive core minor tail](double-scalar-adaptive-core-minor-tail.md). The argument uses those identities as inputs.

## Freeze the analytic core path

At fixed real Fourier parameter, retain every marked physical coordinate in \(Z\). The other \(m\) original roots lie on the actual same-endpoint path \(B\), including its endpoint curtains. The path and its inherited joint pole prescription may depend on the outer current. All clipping involving a stopped component remains part of that outer current.

Decouple the original quadratic source before any row operation. At fixed source fields, write
\[
\begin{aligned}
d\mu_\ell(x;Z)
&=
e^{-\pi iMx^2-\pi i\zeta^{-1}\ell x}
W(x;Z)V(x;Z)e^{g(z)+k(w)}\,dx,\\
z&=e^{2\pi bx},\qquad
w=e^{2\pi x/b},\qquad
a_i(z)=z^{(m+1)/2-i},\qquad
b_j(w)=w^{(m+1)/2-j}.
\end{aligned}
\tag{1}
\]
The light count is \(f=O(D)\), and \(W,V\), the Gaussian level, the affine scalar, and all external source values are the inherited ones. The original source expectation is not replaced by one at the retained rank.

Let \(P=P_+P_-\), with fixed clearing degrees \(d_+,d_-\), and \(d=d_++d_-=L_0f\). The finite row operation \(T=T_-T_+\) has determinant one. Define
\[
e_i(z;Z)=\sum_{r=1}^{m}T_{ir}(Z)a_r(z)-P(z;Z)a_i(z).
\tag{2}
\]
Only the first \(d_+\) and last \(d_-\) of these functions can be nonzero. Each is a finite Laurent polynomial times the fixed common half-monomial.

The full moment matrix on \(B\) satisfies
\[
\boxed{
T\mathsf X^B=\mathsf Y^A+\mathsf E^B,
}
\qquad
\begin{aligned}
\mathsf Y^A_{ij}
&=\int_A P(z)a_i(z)b_j(w)\,d\mu_\ell(x;Z),\\
\mathsf E^B_{ij}
&=\int_B e_i(z)b_j(w)\,d\mu_\ell(x;Z).
\end{aligned}
\tag{3}
\]
Here \(A\) is the original interval. The cleared weight \(PW\) is holomorphic on the fixed crossed strip, so its moment on \(B\) equals its moment on \(A\). Thus the large analytic matrix has the fixed contour \(A\), even when the uncleared path \(B\) changes with the outer parameters or Fourier parameter.

At generic positive regulators (3) is an ordinary moment identity. At a boundary pole it is read with the inherited joint current on every term. No absolute estimate or independent indentation of \(\mathsf E^B\) is used to obtain it. All moving-path derivatives, endpoint corrections, and clipping stay in \(\mathsf E^B\) and the outer current; none is transferred into the fixed contour of \(\mathsf Y^A\).

## Expose only the boundary rows

Let \(\mathcal B\subset\{1,\ldots,m\}\) be the at most \(d\) supported rows. Multilinearity and Laplace expansion give the exact identity
\[
\boxed{
\det\mathsf X^B
=
\sum_{S\subset\mathcal B}
\ \sum_{\substack{J\subset\{1,\ldots,m\}\\ |J|=|S|}}
(-1)^{\sum S+\sum J}
\det\mathsf E^B_{S,J}\,
\det\mathsf Y^A_{S^c,J^c}.
}
\tag{4}
\]
If \(j=|S|=|J|\), Andréief expresses the first factor as the actual \(j\)-variable raw current
\[
\boxed{
\det\mathsf E^B_{S,J}
=
\frac1{j!}\int_{B^j}
\det[e_i(z_a)]_{\substack{i\in S\\1\le a\le j}}\,
\det[b_r(w_a)]_{\substack{r\in J\\1\le a\le j}}\,
\prod_{a=1}^{j}d\mu_\ell(x_a;Z).
}
\tag{5}
\]
Its \(1/j!\), both determinants, original light weights, Fourier phases, and endpoint paths remain intact. A pole or a clipped endpoint in (5) belongs to the raw completed operator. It is not a reason to take a pointwise uncleared-row norm.

There are at most
\[
\sum_{j=0}^{d}\binom dj\binom mj\le(1+m)^d
\tag{6}
\]
terms. The retained analytic rank is
\[
r=m-j\ge m-d.
\tag{7}
\]
For a stopped sparse configuration, \(m\ge N-C_0D\) and \(d\le C_1D\). The additional exposed alphabet therefore remains \(O(D)\), and the signed analytic rank remains \(N-O(D)\). The operations are performed before a confluent residue is expanded into source derivatives. The count is not multiplied by its jet order.

## Raw zero and polynomial quotient

Equation (5) does not discard the diagonal zeros of the newly exposed original roots. To see this algebraically, write
\[
e_i(z)=z^{-\alpha}p_i(z),\qquad
\alpha=\frac{m-1}{2}+d_-,
\qquad
\deg p_i\le m+d-1.
\tag{8}
\]
The coefficients of the \(p_i\) are holomorphic in all the original external coordinates and obey the finite clearing-polynomial bounds. Since the determinant is alternating,
\[
\det[p_i(z_a)]_{i\in S,a}
=\Delta_j(z)\,\mathcal P_S(z;Z),
\tag{9}
\]
where \(\mathcal P_S\) is a polynomial. The second determinant in (5) similarly factors as the physical rank-\(j\) \(w\)-Vandermonde times a Schur polynomial and its exact half-monomial. Hence both raw vector zero sets are retained. No inverse Vandermonde is introduced.

A coefficient estimate for (9) avoids a power \(m^{j^2}\). Expand each \(p_i\) in its monomial coefficients. The sum of absolute determinants of the selected coefficient matrices is at most
\[
j!\prod_{i\in S}\|p_i\|_{\mathrm{coeff}}.
\tag{10}
\]
Every selected monomial alternant has exponents in \(\{0,\ldots,m+d-1\}\). Dividing by \(\Delta_j\) gives a Schur polynomial whose diagram has at most \(j\) rows and at most \(m+d-j\) columns. The column-subset count therefore gives
\[
s_\lambda(1^j)\le2^{j(m+d-j)}.
\tag{11}
\]
Consequently the polynomial quotient has coefficient bound
\[
\|\mathcal P_S\|_{\mathrm{coeff}}
\le
j!\exp[jB_{\rm pol}+Cj(m+d)],
\tag{12}
\]
where \(B_{\rm pol}\) is the inherited coefficient allowance of the clearing polynomials. The \(j!\) is paired with the exact \(1/j!\) in (5).

On the physical compact strip, the monomial degrees in (8)–(11) add at most
\[
Cj(m+d)(1+R_{\max})
\tag{13}
\]
to the logarithmic bound. This is \(O(ND/\beta)\) in the usual physical scaling. The clearing-coefficient part is at most \(jB_{\rm pol}\), of the already allowed \(O(D^2)\) light/source size. There is no quadratic \(\log N\) from the polynomial division.

These factorizations restore the two vector factors of the new raw roots. Every other physical pair factor and every inherited analytic factor remains in (1), the preexisting exceptional kernel, or the original source. Their pole factors are not absorbed into \(\mathcal P_S\), and a complete mixed exceptional activity is not replaced by an isolated residue coefficient.

## Signed analytic source

The second determinant in (4) is a selected-row and selected-column minor of the cleared matrix. Its path \(A\) is fixed. Its weights and clearing coefficients are holomorphic in independent physical-slot displacements on a tube of width
\[
\rho=c\beta,
\tag{14}
\]
provided that the tube lies in the original source annulus and the fixed mass-normal range used for pole clearing. Scalar poles that would have met the uncleared path have been removed from this analytic factor. No endpoint pole guard for the raw integral (5) is required to state its holomorphy.

At low Fourier parameter, the original analytic-symbol exterior estimate controls this minor. Selecting \(j\le d\) rows changes its field allowance by \(CjX\), where \(X=F+G\); it does not create \(rX\). The actual source values of the previously exceptional and newly exposed roots contribute at most \(C D X\). Including the raw polynomial allowance (12)–(13), the regular signed factor therefore has the form
\[
\|\mathcal G_{S,J}(Z;\ell,\text{fields})\|_{\mathcal B}
\le
\mathfrak M_{N,D}(\ell)
\exp[C(1+F^2+G^2)+CDX].
\tag{15}
\]
Here \(\mathcal B\) can be a supplied \(L^1\) base norm or a norm on the remaining regular parameters. The physical deterministic allowance \(\mathfrak M_{N,D}\) includes the exact common reference, original affine scalar, light masses, polynomial factors, and raw regular weights. Its usual sparse contributions are \(O(ND L^2/\beta^2)+O(ND/\beta)+O(ND)+O(D^2/\beta^2)+O(D\log(N/\beta))\); physical far-slot coercivity remains an additional inherited factor. No lower bound or inverse of a core determinant is used.

The original Gaussian expectation now acts on (15), with exactly the same field variables and diagonal scalar as before the row expansion. It costs
\[
C(1+D^2\epsilon_\beta).
\tag{16}
\]
The same ordering works with the actual collective filter. Its analytic probes are inserted in the fixed-contour minor, and its original \(N\)-slot statistic still contains every exposed physical coordinate. The established complex plateau and collective-source bound apply on the tube (14). The filter degree does not become a derivative coefficient norm.

The important distinction is that (15) estimates the **regular signed factor**. It does not estimate \(\det\mathsf E^B\), its light poles, or its clipping by an independent source supremum. Those remain in the exact raw operator (5).

## Source jet after the estimate

Let \(\nu\) be independent ambient physical-slot or component-star coordinates whose displacement map has bounded row sum on the tube. If \(\mathcal G\) denotes a regular signed factor after the original source expectation, Cauchy's estimate gives
\[
\boxed{
\left\|\frac{\partial_\nu^\gamma\mathcal G}{\gamma!}\right\|_{\mathcal B}
\le
\left(\frac C\beta\right)^{|\gamma|}
\mathfrak M_{N,D},
}
\tag{17}
\]
on a slightly smaller tube. The filter-removal difference has the same estimate with its inherited exponentially small factor.

The estimate is taken after (15), not by differentiating the Gaussian field factor separately. Its surviving linear field coefficient is therefore \(O(D)\), independent of \(|\gamma|\). There is no substitution \(f\mapsto f+|\gamma|\), no \(NDX\) term, and no factor equal to the filter degree raised to \(|\gamma|\).

Formula (17) holds for arbitrary finite jet order within the stated holomorphic source class. A budget \(J=O(D^2)\) costs \(O(D^2\log(1/\beta))\). Even a larger derivative budget does not by itself enlarge the number of flavors or marked roots. Its actual coefficient mass and any derivatives of the Fourier phase remain properties of the raw current and must still be estimated there.

At high Fourier parameter, the analytic factor has the selected-minor tail
\[
\left(\frac{CM}{|\ell|}\right)^{\lceil(m-d)^2/2\rceil}
\tag{18}
\]
with the physical Gaussian/source allowance of adaptive-core-minor-tail. The same bound is uniform on the fixed source tube, so normalized external source derivatives retain (18) and acquire only the factor in (17). Derivatives of endpoint indicators or raw Fourier phases are not assigned to this regular factor.

## Clipping stays in the operator

A stopped component keeps its actual sweep inequalities and its inherited endpoint domains. In (4)–(5), those constraints remain in the outer current acting on \(\mathcal G\). In particular, differentiating a clipped residue may produce endpoint-supported currents. The source estimate does not discard them or replace the clipped anchor path by a larger one.

The [clipped source transfer](double-scalar-clipped-source-transfer.md) supplies the exact Cauchy pairing of such a current with a Banach-valued holomorphic source. Its transferred Cauchy-kernel norm is the remaining operator problem. Equations (14)–(18) provide its regular signed source input, while (5) supplies the extra raw boundary variables and their full inherited singular factors.

This separation is also compatible with the original central/complement sector boundary representation. No new sharp far-angle cut is required by the row operation or Cauchy source estimate. Existing central faces and their captured descendants retain their original currents.

The result is an exact finite-row source interface for the stopped current. It removes the need to demand a pointwise endpoint pole gap before estimating the regular large core. It does not bound the complete raw boundary-row current, the dense interactions between merged packets, or their transferred Cauchy-kernel norm.
