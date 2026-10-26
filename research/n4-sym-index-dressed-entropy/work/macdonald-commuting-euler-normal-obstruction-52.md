# Commuting Euler identity and its normal correction

Date: 2026-10-27. Batch 52, from `8e830f4`. The depth-one kernel admits an exact comparison with the all-rank commuting-matrix Euler identity. The comparison retains a nontrivial covariant correction, whose first normal contribution is computed below. Consequently the known finite Weyl sum does not by itself evaluate the physical principal part. The complete transverse source and the original first-mode insertion remain explicit in the comparison.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. This is an analytic deduction; no numerical computation, old calculation, or independent review was used. The companion [flow reciprocity result](macdonald-flow-face-reciprocity-52.md) supplies the separate quantitative advance of this batch.

## Exact Euler identity

Let \(A_N(U)\) denote the conjugation action on \(\operatorname{End}(\mathbb C^N)\), and define

\[
\mathscr H_N^U[F](x,y)
=\int_{U(N)}F(U)
\frac{\det(1-xyA_N(U))}
{\det(1-xA_N(U))\det(1-yA_N(U))}\,dU.
\tag{1}
\]

Initially \(|x|,|y|<1\); elsewhere the expression denotes continuation of that chamber. For \(F=1\), [Berest, Felder, Patotski, Ramadoss, and Willwacher, Theorem 5.1 and the following remark](https://arxiv.org/pdf/1410.0043), prove

\[
\boxed{
\mathscr H_N^U[1](x,y)
=\sum_{r=0}^{N}\frac{y^r}{(x;x)_{N-r}(y;y)_r}
=\frac1{N!}\sum_{\sigma\in S_N}
\frac{\det(1-xy\sigma)}
{\det(1-x\sigma)\det(1-y\sigma)}.
}
\tag{2}
\]

Here the permutation determinants act on \(\mathbb C^N\). This Euler-character identity is proved for every rank. Their stronger derived Harish-Chandra assertion for commuting matrices is a conjecture; it is not an input here. Equation (2) does not state an arbitrary class-function insertion identity.

For \(SU(N)\), use the traceless conjugation representation in (1). Dividing the \(U(N)\) kernel by its one-dimensional scalar kernel gives

\[
\mathscr H_N^{SU}[1](x,y)
=\frac{(1-x)(1-y)}{1-xy}\mathscr H_N^U[1](x,y).
\tag{3}
\]

Equivalently, the Weyl determinants in (2) use the standard \((N-1)\)-dimensional representation.

## Physical comparison with the full carrier

Keep

\[
N=2m,\quad \tau=-s,\quad h=1-s^2,\quad q=\tau z,
\quad x=-s,\quad y=-s/p,
\quad M_U=N^2,\quad M_{SU}=N^2-1.
\tag{4}
\]

Write \(\chi_n^U(U)=\operatorname{Tr}(U^n)\operatorname{Tr}(U^{-n})\), \(\chi_n^{SU}=\chi_n^U-1\), and \(X_N=\chi_1^U\). At source degree zero the physical depth-one integrand is

\[
\frac{\det(1-pA_G)}{\det(1+sA_G)\det(1+sp^{-1}A_G)}.
\tag{5}
\]

The adjoint eigenvalue multiset is inversion-invariant and its determinant is one. Therefore the finite numerator identity

\[
\det(1-pA_G)=(-p)^{M_G}\det(1-p^{-1}A_G)
\tag{6}
\]

holds without changing any denominator expansion. Set

\[
\mathcal R_h^G(U)
=\frac{\det(1-p^{-1}A_G(U))}
{\det(1-(1-h)p^{-1}A_G(U))}.
\tag{7}
\]

For the complete source, direct subtraction of the depth-one zero-source letter gives

\[
\delta_n(s,p,z)
=\frac{z^n(1-\tau^n)(1+p^n)(1-\tau^np^{-n})}
{1-(\tau z)^n},
\qquad
\mathcal S^G(s,p,z;U)
=\exp\!\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G(U)\right).
\tag{8}
\]

Thus, for every finite polynomial \(f\), the exact physical comparison is

\[
\boxed{
\mathcal I_N^G[f(X_N)](s,p,z)
=(-p)^{M_G}
\mathscr H_N^G
\bigl[f(X_N)\mathcal R_h^G\mathcal S^G\bigr]
(-s,-s/p).
}
\tag{9}
\]

Every normal coefficient and source coefficient remains inside the functional in (9). Both sides first agree in \(|s|<|p|<1\), coefficientwise in \(z\), and then continue together. The scalar factor, the \(SU(N)\) subtraction, and the original finite filter are included.

Inverting the second bosonic denominator would instead produce parameters \((-s,-p/s)\), whose product is \(p\). Its compact-torus expansion belongs to a different chamber. Such an inversion does not permit replacement of (9) by the vacuum Weyl sum without the transported contour contribution.

## First normal discrepancy

At \(h=0\), \(\mathcal R_0^G=1\), but

\[
\left.\partial_h\mathcal R_h^G\right|_{h=0}
=-\mathcal F_G(U;p),
\qquad
\mathcal F_G(U;p)=\sum_{n\ge1}p^{-n}\chi_n^G(U).
\tag{10}
\]

The series in (10) is the rational resolvent trace, first expanded in an independent variable \(a=p^{-1}\) and then continued. Logarithmically differentiating (2) with respect to \(x\) or \(y\) only evaluates insertions

\[
\sum_{n\ge1}\bigl(x^n-(xy)^n\bigr)\chi_n^G,
\qquad
\sum_{n\ge1}\bigl(y^n-(xy)^n\bigr)\chi_n^G,
\tag{11}
\]

respectively. Equation (2) contains no separate evaluation of (10).

There is nevertheless an exact first-jet consequence. Put \(z=0\), \(N=2m\ge4\), and define the matched Euler comparison current

\[
\mathcal J_N^G[f]
=(-p)^{M_G}\mathscr H_N^G[f(X_N)](-s,-s/p).
\tag{12}
\]

Both the original and comparison currents, including the resolvent insertions in their fixed normal jets, have pole order at most \(m\): their only zero-color denominator graph is still the permutation-cycle graph. Colored resolvent factors do not create an additional zero-color resonance. The [complete highest-current formula](macdonald-terminating-highest-current-42.md) therefore applies coefficientwise to (10), followed by rational continuation.

On a fully paired alphabet \(U=(y_1,-y_1,\ldots,y_m,-y_m)\), \(X_N=0\), and center constant terms give

\[
\operatorname{CT}_{Y}\chi_{2r}^U(U)=4m=2N,
\qquad
\chi_{2r+1}^U(U)=0.
\tag{13}
\]

Consequently

\[
-\operatorname{CT}_{Y}\mathcal F_U
=\frac{2N}{1-p^2},
\qquad
-\operatorname{CT}_{Y}\mathcal F_{SU}
=\frac{2N}{1-p^2}-\frac1{1-p}.
\tag{14}
\]

Define the full highest scalar coefficients

\[
c_{N,U}(p)=\frac{p^{N^2}}{2^m m!},
\qquad
c_{N,SU}(p)=\frac{p^{N^2}}{2^m m!}
\frac{2(1+p^{-1})}{1-p}.
\tag{15}
\]

Only the first term of \(\mathcal R_h^G-1=-h\mathcal F_G+O(h^2)\) can contribute at order \(h^{-m+1}\). Equations (13)--(15) prove

\[
\boxed{
\begin{aligned}
[h^{-m+1}](\mathcal I_N^U[f]-\mathcal J_N^U[f])
&=c_{N,U}(p)f(0)\frac{2N}{1-p^2},\\
[h^{-m+1}](\mathcal I_N^{SU}[f]-\mathcal J_N^{SU}[f])
&=c_{N,SU}(p)f(0)
\left(\frac{2N}{1-p^2}-\frac1{1-p}\right).
\end{aligned}
}
\tag{16}
\]

The scalar baseline therefore disagrees with the matched vacuum Weyl sum at the first lower pole. For \(f(0)=0\), including a positive first-mode mark, this particular discrepancy vanishes; (16) supplies no cancellation statement for the subsequent covariant jets. The normal scalar-residue weights multiply these retained coefficients and do not justify omitting them.

## Insertion obstruction

A direct Cartan-character replacement also fails for the first-mode carrier. At \(x=y=0\), the left side of (1) with \(F=X_N^3\) is

\[
\int_{U(N)}|\operatorname{Tr}U|^6\,dU=6
\qquad (N\ge3),
\tag{17}
\]

by Schur-Weyl duality on three tensor factors. Replacing each adjoint character by the Cartan character \(\operatorname{Tr}_{\mathbb C^N}(\sigma)\) in a putative insertion version of (2) would instead give

\[
\frac1{N!}\sum_{\sigma\in S_N}\operatorname{Tr}(\sigma)^3=5
\qquad (N\ge3).
\tag{18}
\]

Indeed, if \(F_1(\sigma)\) counts fixed points, then \(F_1^3=(F_1)_3+3(F_1)_2+F_1\), and the mean of each falling factorial is one. Thus a universal extension of (2) by this direct source substitution is false. This does not exclude a more elaborate covariant Weyl formula.

The exact remaining task exposed by (9) is to evaluate or bound the completed functional with \(f\mathcal R_h^G\mathcal S^G\), retaining its normal and source coefficients before taking absolute values. The vacuum identity alone does not furnish that estimate.
