# Fusion capacity and the complete source jet

Date: 2026-10-20. A common pole of order \(h\), together with the quadratic vector zero between every pair of children, admits at most \(h\) simultaneous child residues. The nonzero residue is an explicit rectangular Schur coefficient of the full regular source. Its required jet has total degree \(r(h-r)\) for \(r\) children. At saturation \(r=h\), only the source value remains.

This local identity extends the simple-pole mechanism of [the signed scalar star](finite-beta-scalar-star-signed-collapse.md). It applies to a common holomorphic product neighborhood after all other divisor factors have been retained. An additional source or cross-cluster pole can change the pole order or invalidate that neighborhood; the capacity must not be applied before resolving that issue. The new derivation awaits independent review.

## Complete local form

Fix a parent and a common child location \(z_*\ne0\). Use logarithmic child coordinates

$$
w_j=\log(z_j/z_*),\qquad \frac{dz_j}{z_j}=dw_j,
\qquad 1\le j\le r.
\tag{1}
$$

Suppose the complete parent-child factor has order \(h\ge1\) at \(w=0\), with leading Laurent coefficient \(a_{-h}\ne0\), and that the complete child-child pair factor has its usual quadratic vector zero:

$$
P(w)=a_{-h}w^{-h}p(w),\qquad p(0)=1,
$$
$$
W(e^{w_i-w_j})
=v_2(w_i-w_j)^2g(w_i-w_j),\qquad
v_2\ne0,\quad g(0)=1.
\tag{2}
$$

Both \(p\) and \(g\) are holomorphic in the chosen neighborhood. The symmetry \(W(x)=W(x^{-1})\) makes \(g\) even. Put

$$
a_r=\frac{r(r-1)}2,\qquad
\Delta(w)=\prod_{i<j}(w_i-w_j).
\tag{3}
$$

Absorb the entire remaining physical source, all spectator interactions, and the regular factors in (2) into \(A(w)\). The resulting local form is exactly

$$
\omega_r
=a_{-h}^{\,r}v_2^{\,a_r}
\Delta(w)^2A(w)
\prod_{j=1}^r\frac{dw_j}{w_j^h}.
\tag{4}
$$

The hypothesis is that \(A\) is jointly holomorphic on a common product neighborhood of \(w=0\). It need not factor into one-child sources. In particular, correlations with the original source are not discarded.

If labels or external assignments make \(A\) nonsymmetric, define

$$
\operatorname{Sym}A(w)
=\frac1{r!}\sum_{\sigma\in S_r}A(w_{\sigma(1)},\ldots,w_{\sigma(r)}).
\tag{5}
$$

The simultaneous residue in (4) is unchanged by this symmetrization. The identical integration order and identical pole exponent in every child coordinate make its coefficient functional invariant under permutation.

## Rectangular Schur coefficient

For \(r\le h\), let \((h-r)^r\) denote the rectangular partition with \(r\) equal parts \(h-r\). Expand the symmetric Taylor series in Schur polynomials in \(r\) variables, and write \([s_\lambda]\) for the coefficient of \(s_\lambda\). Then

$$
\boxed{
\operatorname{Res}_{w_1=\cdots=w_r=0}\omega_r
=
(-1)^{a_r}r!\,
a_{-h}^{\,r}v_2^{\,a_r}
[s_{(h-r)^r}]\operatorname{Sym}A,
\qquad 0\le r\le h.
}
\tag{6}
$$

The empty residue at \(r=0\) is the identity. For \(r>h\),

$$
\boxed{\operatorname{Res}\omega_r=0.}
\tag{7}
$$

The required source degree in (6) is

$$
d_{r,h}=r(h-r)\le\left\lfloor\frac{h^2}{4}\right\rfloor.
\tag{8}
$$

Consequently the pole order, rather than the total number of unfused variables elsewhere in the current, bounds the derivative order at this node.

To prove (6), it suffices to take \(A=s_\lambda\). The alternant formula is

$$
s_\lambda(w)\Delta(w)
=\det\bigl(w_i^{\lambda_j+r-j}\bigr)_{i,j=1}^r.
\tag{9}
$$

The residue extracts the coefficient of \(\prod_iw_i^{h-1}\) in the product of (9) and \(\det(w_i^{r-j})\). The exponents in each alternant are distinct. For a term to contribute, the exponent set of the first alternant must be

$$
\{h-r,h-r+1,\ldots,h-1\}.
\tag{10}
$$

Its strictly decreasing ordering forces \(\lambda_j=h-r\) for every \(j\). This is a partition only when \(r\le h\). Each of the \(r!\) contributing permutation pairs then differs by the reversal permutation, whose sign is \((-1)^{a_r}\). This proves both formulas.

The same vanishing is visible from total degree: the vector factor has degree \(r(r-1)\), whereas the residue can differentiate only \(r(h-1)\) times. For \(r>h\), the latter is smaller. The alternant argument also identifies the exact surviving functional in the permitted range.

## Saturation and the first double pole

At \(r=h\), the rectangle is empty, so

$$
\boxed{
\operatorname{Res}\omega_h
=(-1)^{h(h-1)/2}h!\,
a_{-h}^{\,h}v_2^{\,h(h-1)/2}A(0).
}
\tag{11}
$$

This coefficient is nonzero whenever \(A(0)\ne0\). The capacity is therefore sharp as a local statement; one cannot reduce it merely from the quadratic vector zero.

At a simple pole \(h=1\), precisely one child can fuse. This recovers the local algebra behind the signed scalar-star cancellation.

At a double pole \(h=2\), a single child requires a first jet:

$$
\operatorname{Res}\omega_1=a_{-2}A'(0).
\tag{12}
$$

Here \(A\) includes the regularized parent factor \(p\), so \(A'(0)\) includes the subleading Laurent coefficient of that factor as well as the derivative of the remaining source. Keeping only the derivative of the bare source would change the residue.

Two children at the same double pole are saturated:

$$
\boxed{
\operatorname{Res}\omega_2
=-2a_{-2}^{\,2}v_2A(0,0).
}
\tag{13}
$$

Every residue with three or more children at this double pole vanishes. Thus a double pole is not equivalent to two independently estimated simple residues: the single-child contribution retains a derivative, while the double-child contribution is a value with the fixed coefficient (13).

## A norm for the grouped jet

Suppose \(A\) is holomorphic on a neighborhood of the closed polydisk \(|w_j|\le\rho\), and let

$$
M_\rho=\sup_{|w_1|=\cdots=|w_r|=\rho}|A(w)|.
\tag{14}
$$

For \(r\le h\), the rectangular Schur coefficient has the exact torus representation

$$
\begin{aligned}
[s_{(h-r)^r}]\operatorname{Sym}A
={}&\frac{\rho^{-d_{r,h}}}{r!(2\pi)^r}
\int_{[0,2\pi]^r}
A(\rho e^{i\theta_1},\ldots,\rho e^{i\theta_r})\\
&\qquad\times e^{-i(h-r)\sum_j\theta_j}
|\Delta(e^{i\theta})|^2\,d^r\theta.
\end{aligned}
\tag{15}
$$

This follows by inserting the alternants from (9). The rectangular Schur polynomial on the unit torus is the determinant character \(e^{i(h-r)\sum_j\theta_j}\). The nonnegative measure \(|\Delta(e^{i\theta})|^2d^r\theta/[r!(2\pi)^r]\) has total mass one, as its own two alternants show. Hence

$$
\boxed{
\left|[s_{(h-r)^r}]\operatorname{Sym}A\right|
\le \rho^{-r(h-r)}M_\rho,
}
\tag{16}
$$

and

$$
\boxed{
|\operatorname{Res}\omega_r|
\le r!\,|a_{-h}|^r|v_2|^{a_r}
\rho^{-r(h-r)}M_\rho.
}
\tag{17}
$$

This bound does not introduce a count of individual Taylor derivatives or monomials. For fixed pole order and polynomially small \(\rho\), its derivative cost is polynomial. It estimates the actual regularized coupled source; establishing a useful \(M_\rho\) in a physical current remains a separate task.

## Several separated fusion nodes

Let the child contour enclose distinct nodes \(z_{*,1},\ldots,z_{*,s}\) of orders \(h_1,\ldots,h_s\). Suppose their small product neighborhoods are mutually clear: every cross-node pair factor and the remaining source is holomorphic jointly on the chosen product. Such cross factors may have zeros, and they remain in \(A\).

Assign \(r_\alpha\) labeled children to node \(\alpha\). Apply (6) separately in each group, while retaining all cross-group factors in the joint source. The resulting multiresidue is zero whenever

$$
r_\alpha>h_\alpha
\quad\text{for at least one }\alpha.
\tag{18}
$$

In the permitted range it is the product of the rectangular coefficient functionals

$$
\prod_{\alpha=1}^s
[s_{(h_\alpha-r_\alpha)^{r_\alpha}}]_\alpha
\tag{19}
$$

applied to that same joint source, with the explicit factors from (6). The total source-jet degree is

$$
\sum_{\alpha=1}^s r_\alpha(h_\alpha-r_\alpha),
\tag{20}
$$

and no more than \(\sum_\alpha h_\alpha\) children can be captured in total.

If a cross-node pair has a pole, (18) is not justified by this argument. One must first retain and resolve the joint singularity. Merely treating a divergent cross factor as a scalar coefficient would lose the hypothesis needed to commute the local coefficient extractions.

## Complete paired star

Suppose \(k\) labeled free children have complete transverse chains \(\Gamma_j=\gamma_j+\Delta_j\), where each \(\Delta_j\) is a small loop around the same isolated node of order \(h\). The rest of the integrand obeys the common-neighborhood condition of (4), uniformly while the unselected children run on their \(\gamma_j\).

Multilinearity gives the exact labeled expansion

$$
\int_{\prod_{j=1}^k\Gamma_j}\Omega
=
\sum_{\substack{S\subseteq\{1,\ldots,k\}\\|S|\le h}}
\int_{\prod_{j\notin S}\gamma_j}
\left(\prod_{j\in S}\int_{\Delta_j}\right)\Omega.
\tag{21}
$$

All larger subsets vanish by (7). The loop integrals in (21) are given by (6), with one extra factor \(-1\) per clockwise loop. The coefficients retain labels. Only if the complete source and all reference chains are permutation invariant may the subsets of a fixed size be combined into a binomial coefficient.

If the original current has the usual \(1/k!\), this invariant case carries coefficient \(1/[r!(k-r)!]\) at capture number \(r\). The factor \(r!\) in (6) then cancels exactly. This cancellation belongs to the whole residue and must precede an absolute estimate.

Equation (21) is a finite-rank contour identity, not an assertion about an arbitrary one-sign subbox. The positive absolute mass in [the many-outlier obstruction](finite-beta-many-outlier-absolute-obstruction.md) can therefore coexist with the truncated signed expansion.

## One contour around a complete pole cluster

The capacity has a formulation which remains regular when several enclosed pole locations merge. Let

$$
P(w)=\prod_{\alpha=1}^{H}(w-a_\alpha)
\tag{21a}
$$

be monic, with its roots repeated according to their pole multiplicities. Let \(\Gamma\) be a positively oriented circle enclosing every \(a_\alpha\), and assume that the complete regular source \(A(w_1,\ldots,w_r)\) is holomorphic on a larger closed polydisk. Consider

$$
\mathcal R_{P,r}[A]
=\int_{\Gamma^r}\Delta(w)^2 A(w)
\prod_{j=1}^r\frac{dw_j}{2\pi iP(w_j)}.
\tag{21b}
$$

Any nonconstant regular leading coefficients are included in \(A\). The defining source remains coupled. The integral is zero for \(r>H\). At saturation it has the exact evaluation formula

$$
\boxed{
\mathcal R_{P,H}[A]
=(-1)^{H(H-1)/2}H!\,
\operatorname{Sym}A(a_1,\ldots,a_H).
}
\tag{21c}
$$

In particular, no inverse separation between pole locations appears. For simple roots, only assignments with all roots distinct survive the vector zero. Their denominator product satisfies

$$
\prod_{\alpha=1}^{H}P'(a_\alpha)
=(-1)^{H(H-1)/2}\Delta(a)^2.
\tag{21d}
$$

The \(H!\) surviving assignments give (21c). Both sides are holomorphic in the coefficients of \(P\) as long as all roots remain inside \(\Gamma\), so the formula extends to repeated roots without an additional limit prescription. Alternatively, the coefficient calculation below proves the confluent case directly.

For a symmetric \(A=\sum_\lambda A_\lambda s_\lambda\) in \(r\) variables, the complete formula for \(r\le H\) is

$$
\boxed{
\mathcal R_{P,r}[A]
=(-1)^{a_r}r!
\sum_{\lambda\supseteq(H-r)^r}
A_\lambda\,
s_{\lambda-(H-r)^r}(a_1,\ldots,a_H).
}
\tag{21e}
$$

The subtraction means subtracting \(H-r\) from every one of the \(r\) parts of \(\lambda\). This is an ordinary partition in the displayed range. Thus the local residue is an exact lowering of a rectangular Schur degree, followed by evaluation on the complete pole multiset.

For the proof, put \(h_j(a)=0\) for \(j<0\). Expansion outside all poles gives

$$
\int_\Gamma\frac{w^n\,dw}{2\pi iP(w)}
=h_{n-H+1}(a).
\tag{21f}
$$

Expand the two alternants and integrate each monomial. For \(A=s_\lambda\), the result is

$$
r!\det\bigl(h_{\lambda_j+2r-j-k-H+1}(a)\bigr)_{j,k=1}^r.
\tag{21g}
$$

Reversing its columns gives the sign \((-1)^{a_r}\) and the Jacobi–Trudi determinant for \(\lambda-(H-r)^r\). If \(\lambda_r<H-r\), its last row vanishes. If \(r>H\), the same expression is a Schur polynomial with \(r\) positive parts evaluated on only \(H\) letters, hence is zero. This proves the capacity and (21e); at \(r=H\), it gives (21c) immediately.

The identities can first be proved for polynomial \(A\) and then extended by uniform analytic approximation on the chosen contour product. They continue to hold when some roots coincide with zero. Setting \(P(w)=w^h\) recovers (6), because only the empty Schur polynomial survives evaluation on the zero alphabet.

## Saturated source transfer

Suppose the regular source also depends on original variables \(x\), with their inherited integration measure, and that the complete pole multiset \(a(x)\) stays inside the common holomorphic domain. Equation (21c) is pointwise in \(x\) and therefore gives

$$
\left|
\frac1{H!}\int \mathcal R_{P_x,H}[A(\,\cdot\,;x)]\,dx
\right|
\le
\int\left|\operatorname{Sym}A(a_1(x),\ldots,a_H(x);x)\right|\,dx.
\tag{21h}
$$

Thus saturation transfers an available \(L^1\) bound on the actual evaluated source directly. It does not require replacing that bound by a pointwise supremum over the original variables. All dependence of the physical pole positions on those variables remains inside the source evaluation.

This is the same determinant mechanism underlying the saturated rectangular inverse cloud in [the two-scalar current](double-scalar-inverse-cloud-above-root-count.md), now stated for an arbitrary finite pole divisor and its confluent multiplicities. It does not supply the required source norm where none has been proved. Nor does it permit replacing the inherited real trace or the full contour boundary by another one.

## Physical pole order and scope

For generic parameters of the balanced equal-nome pair kernel, the possible chiral parent-child poles occur at

$$
z_*=z_0/(tp^n),\qquad h=n+1,
$$
$$
z_*=z_0/(vp^n),\qquad h=2(n+1),
\qquad n\ge0,
\tag{22}
$$

and in the reversed orientations. These multiplicities follow from the \(n+1\) equal-nome factors of \(\Gamma_e\), with the doubled \(v\) flavor retained. Formula (22) gives the pole order only when no other numerator or denominator divisor changes the net order. At a collision, the complete local form must be calculated first.

Thus the simple \(t\) node has capacity one, while the generic doubled \(v\) node has capacity two. Higher nome layers have higher capacities and larger but explicit rectangular source jets. Whether a particular node is actually enclosed by a physical paired transverse chain is a contour question; the algebraic list (22) does not answer it.

The result provides a finite local operator for each admissible fusion node, with the exact retained source derivative and factorial. Applying these operators along a contact graph still requires a common domain, consistent orientations, all inherited boundary faces, and control of the new poles created after earlier fusions. No arbitrary forest bound or complete many-outlier integral estimate is inferred here.
