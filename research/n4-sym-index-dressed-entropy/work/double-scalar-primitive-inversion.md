# Primitive two-scalar inversion

Date: 2026-10-18. An anchored first peel gives an exact triangular recurrence for the same-size Young-cluster functional. Iterating it on rank-proportional radial slots gives an exact alternating composition formula in a specified inward scalar layer. The signed rank functional then bounds a primitive insertion by \(\exp[C N^2(1+\log(1/a))]\) times one positive reference partition function. The scalar-gap loss is at most linear in rank. This is an inward analytic-functional statement; it does not bound a cluster interacting with a large core across a shrinking intercenter gap. These deductions await independent review.

The cluster weights and contour proof are from [double-scalar-grouping.md](double-scalar-grouping.md). Their same-size regularity and a stronger direct regularized norm are already proved in [double-scalar-grouped-regularity.md](double-scalar-grouped-regularity.md). The signed norm used here is [double-scalar-functional.md](double-scalar-functional.md). Inversion is an alternative quantitative description, not a missing proof of primitive mixed-hook cancellation.

## Anchored functional

Write

\[
W(x)=\frac{(1-x)(1-tu x)}{(1-tx)(1-ux)},
\qquad
c=\frac{1-tu}{(1-t)(1-u)},
\]

and let \(J_{m,R}\) denote the ordinary rank-\(m\) functional with all its gauge variables on the circle of radius \(R\):

\[
J_{m,R}[F]=\frac{c^m}{m!}
\oint_{|z_i|=R}\prod_{i\ne j}W(z_i/z_j)F(Z)
\prod_i\frac{dz_i}{2\pi iz_i}.
\tag{1}
\]

Put \(J_{0,R}[F]=F\). The scalar parameters initially satisfy \(0<|t|,|u|<1\). All finite identities are first taken at generic parameters and then continued across removable mixed-hook collisions.

For \(v\ne0\), define the anchored rank functional

\[
H_{m,v}[F]=\frac{c^m}{(m-1)!}
\oint_{|z_i|=|v|,\ i<m}
\prod_{i\ne j}W(z_i/z_j)
F(z_1,\ldots,z_{m-1},v)
\prod_{i<m}\frac{dz_i}{2\pi iz_i},
\quad z_m=v.
\tag{2}
\]

The insertion is symmetric in the \(m\) variables. External parameters are allowed. It need not be invariant under common rescaling. For

\[
\mathscr A_vF(Z)=\frac1m\sum_{i=1}^m
F(vz_1/z_i,\ldots,vz_m/z_i),
\]

common-angle integration and permutation symmetry give exactly

\[
\boxed{H_{m,v}[F]=mJ_{m,1}[\mathscr A_vF].}
\tag{3}
\]

Thus the anchored functional is controlled by the signed rank norm. If \(F\) is holomorphic when each member lies in
\(\mathcal A_{2b}(v)=\{e^{-2b}|v|\le|z_i|\le e^{2b}|v|\}\), then

\[
|H_{m,v}[F]|
\le mZ_m(r,s)\mathfrak C_m(b)\|F\|_{\mathcal A_{2b}(v)},
\quad r=|t|,\ s=|u|,
\tag{4}
\]

where

\[
\log\mathfrak C_m(b)\le Cm^2+m(m-1)\log(1/b),
\qquad 0<b\le1.
\tag{5}
\]

The factor two in the member annulus comes from the ratios \(z_j/z_i\) in (3).

## Exact first peel

For a Young diagram \(\lambda\), put \(\chi_{ij}=t^iu^j\) and \(A_\lambda=c^{|\lambda|}C_\lambda\), using the weight of double-scalar-grouped-regularity.md. The primitive functional, with its center retained, is

\[
\mathcal S_{\ell,v}[F]
=\sum_{\lambda\vdash\ell}A_\lambda F(v\chi_\lambda).
\tag{6}
\]

For two alphabets define

\[
\mathcal W(X,Z)=
\prod_{x\in X,\ z\in Z}W(x/z)W(z/x).
\tag{7}
\]

Suppose \(F\) is symmetric and holomorphic on a neighborhood of the full member polyannulus \(\mathcal A_a(v)\). Set
\(\delta_*=\max\{-\log|t|,-\log|u|\}\). Choose

\[
0<g<a,\qquad 2m\delta_*<g,
\tag{8}
\]

with a fixed strict margin. The anchored first stage of the contour proof gives

\[
\boxed{
H_{m,v}[F]
=\sum_{\ell=1}^m
\mathcal S_{\ell,v}^{X}
\left\{
J_{m-\ell,e^{-g}|v|}^{Z}
[\mathcal W(X,Z)F(X,Z)]
\right\}.
}
\tag{9}
\]

The coefficient of every term is one. Indeed, the assignments of the other \(\ell-1\) labels to a cluster anchored at \(v\) number
\((m-1)!/(m-\ell)!\). Together with (2), this leaves \(A_\lambda\) and exactly the Weyl normalization of \(J_{m-\ell}\).

Only positive addable Young contents cross during the shrink. The reverse contents are excluded by the occupied-box argument in double-scalar-grouping.md. Once the moving circle lies below all possible size-\(m\) addable contents, continuing it to \(e^{-g}|v|\) crosses no further reference pole. Consequently a single peel may use the full available drop \(g\); the smaller drop in the original ordered expansion was a choice for distributing a fixed radial budget among successive stages.

The \(\ell=m\) term in (9) is \(\mathcal S_{m,v}[F]\). Hence (9) is the exact triangular inversion

\[
\mathcal S_{m,v}[F]
=H_{m,v}[F]-
\sum_{\ell=1}^{m-1}\mathcal S_{\ell,v}^{X}
\left\{J_{m-\ell,e^{-g}|v|}^{Z}
[\mathcal W(X,Z)F(X,Z)]\right\}.
\tag{10}
\]

The bracketed insertion still depends on the entire first alphabet. It is not a scalar moment and cannot be replaced by a product of scalar integrals.

## Compatible inward slot

Fix \(0<a\le a_0\), with \(a_0\) a sufficiently small numerical constant, and set

\[
\delta=\frac{a}{8N},
\qquad
0<\delta_*<\frac{\delta}{8}.
\tag{11}
\]

Assume \(F\) is holomorphic on a neighborhood of \(\mathcal A_a(v)\). This includes any external kernel as part of \(F\); its poles must lie outside that domain.

An active anchored rank \(m\) uses the radial slot \([0,m]\), where slot coordinate \(s\) means radius \(|v|e^{-\delta s}\). Already removed blocks occupy successive slots beginning at \(m\) or later. A block of size \(b\), in \([s,s+b]\), has its common circle at the midpoint \(s+b/2\).

Apply (10) by first shrinking the active common circle to \(|v|e^{-\delta m}\). It remains above each older block and its scalar poles. For the nearest older block of size \(b\), the relevant gap is at least

\[
\delta b/2-(b+1)\delta_*>0.
\tag{12}
\]

After the anchored outcome has size \(\ell\), move the remaining common circle outward to

\[
|v|\exp[-\delta(\ell+(m-\ell)/2)].
\tag{13}
\]

Every anchored reference pole is above this circle, since its scalar displacement is at most \((\ell+1)\delta_*\). The circle stays above the older removed slots. This deformation therefore crosses no new pole. Recurse on \(\mathcal S_{\ell,v}\) in the smaller active slot \([0,\ell]\).

These inequalities also hold on product annuli of widths \(b_j=c\delta\ell_j\), for a sufficiently small fixed \(c\), for example \(c=1/128\). The first block is interpreted using (3), and therefore uses a member annulus of width \(2b_1\). The available margins in (11)–(12) cover this factor.

For a composition \(\ell_1+\cdots+\ell_k=N\), set

\[
s_j=\sum_{i<j}\ell_i,\qquad
R_1=|v|,\qquad
R_j=|v|e^{-\delta(s_j+\ell_j/2)}\quad(j\ge2).
\tag{14}
\]

Repeated use of (10) gives the exact finite formula

\[
\boxed{
\mathcal S_{N,v}[F]
=\sum_{\substack{\ell_1+\cdots+\ell_k=N\\\ell_j\ge1}}
(-1)^{k-1}
\left(H_{\ell_1,v}\otimes
\bigotimes_{j=2}^kJ_{\ell_j,R_j}\right)
[\mathcal W_{\rm cross}F].
}
\tag{15}
\]

Here \(\mathcal W_{\rm cross}\) is the product of (7) over distinct blocks. Each tensor product acts on the same joint insertion. The first block retains its fixed anchor; the others retain their closed midpoint circles. The proof uses actual slot-preserving contour moves, not a formal identification of different center cycles.

## Quantitative inward norm

The analytic width of block \(j\) is proportional to \(a\ell_j/N\). Applying (4) to the first block and the signed norm to each later block gives a factor

\[
\ell_1\prod_{j=1}^kZ_{\ell_j}(r,s)
\exp\left[C\sum_{j=1}^k
\ell_j^2\left(1+\log\frac{N}{a\ell_j}\right)\right].
\tag{16}
\]

The estimates apply successively while retaining all other blocks as holomorphic parameters. If \(p_j=\ell_j/N\), then

\[
\sum_j\ell_j^2\log\frac{N}{a\ell_j}
\le N^2\log(1/a)+N^2\sum_jp_j^2\log(1/p_j)
\le N^2\log(1/a)+N^2/e.
\tag{17}
\]

The cross-kernel norm has the same scale. Number the labels in contiguous blocks. For labels \(p<q\) in different blocks, their radial separation, after allowing the product annuli, is at least \(c a(q-p)/N\). Assumption (11) keeps the scalar shifts smaller than that separation. Each pair kernel is therefore bounded by

\[
|W(z_p/z_q)W(z_q/z_p)|
\le C\left[\frac{N}{a(q-p)}\right]^4.
\tag{18}
\]

Since

\[
\sum_{d=1}^{N-1}(N-d)\log(N/d)\le CN^2,
\]

the product of all cross kernels costs at most
\(\exp[C N^2(1+\log(1/a))]\).
Using a common width \(a/N\) for every whole block would lose an unnecessary \(N^2\log N\); (17) is the reason to allocate width by block rank.

Let

\[
B(r,s)=\frac{1-rs}{(1-r)(1-s)}.
\]

The positive reference bound \(Z_m(r,s)\le B(r,s)^m\), together with
\(\sum_{\text{compositions of }N}\ell_1=2^N-1\), proves

\[
\boxed{
|\mathcal S_{N,v}[F]|
\le (2^N-1)B(r,s)^N
e^{C N^2(1+\log(1/a))}
\|F\|_{\mathcal A_a(v)}.
}
\tag{19}
\]

One can retain just one positive partition function. Since \(Z_m\) is a complete homogeneous function of a positive alphabet,

\[
\prod_j Z_{\ell_j}(r,s)
\le\frac{N!}{\prod_j\ell_j!}Z_N(r,s).
\tag{20}
\]

The multinomial coefficient is at most \(N^N\). Its cost and the composition sum are absorbed in the quadratic term, giving the stronger form

\[
\boxed{
|\mathcal S_{N,v}[F]|
\le Z_N(r,s)\,
e^{C N^2(1+\log(1/a))}
\|F\|_{\mathcal A_a(v)}.
}
\tag{21}
\]

All constants are uniform in the inward scalar phases and radial gaps subject to (11). The explicit scalar singularity cost in (19) is \(N\log B(r,s)\), not \(N^2\log B(r,s)\).

Neither (19) nor (21) removes the remaining scalar factor. The sharper fact that the primitive has only separate-axis simple poles, and the direct norm for its regularization \((1-t^N)(1-u^N)\mathcal S_N\), are already supplied by double-scalar-grouped-regularity.md. The present argument does not continue the individual common-circle \(J_m\) blocks to exterior scalar radii.

## Cumulant distinction

For the labelled moments \(M_m=m!J_m\), the ordinary tensor cumulant is

\[
K_N=\sum_{\pi\in\Pi_N}
(-1)^{|\pi|-1}(|\pi|-1)!
\bigotimes_{B\in\pi}M_{|B|}.
\tag{22}
\]

This is a valid insertion functional, with the entire joint insertion retained. It is not generally \((N-1)!\mathcal S_N\). Already at rank two, the ordered Young expansion leaves

\[
K_2[F]
=\oint\mathcal S_2[F(v\chi)]
+c^2\oint_{\rm packed}
\bigl[W(z_1/z_2)W(z_2/z_1)-1\bigr]F(z_1,z_2).
\tag{23}
\]

The second term need not vanish for a nonconstant insertion. Vacuum agreement does not identify these operators.

If one packages compatible ordered contour products into a graded product \(\star\), their first-peel relation has the form
\(zJ'(z)=S(z)\star J(z)\). The primitive is a right logarithmic derivative
\((zJ')\star J^{-1}\), rather than an ordinary scalar logarithm. Equation (15) retains the contours explicitly and does not require this shorthand.

## Large-core limitation

An external interaction kernel must satisfy the holomorphy hypothesis on the member annulus before (19) or (21) can be applied. Same-size mixed-hook cancellation does not remove intercenter poles.

For example, at \(t=u=s\), with \(s\ne0\) and \(s,s^2,s^3\ne1\), the size-three fork has weight

\[
A_{(2,1)}
=\frac{(1-s^2)(1-s^3)^2}{s^2(1-s)^4},
\]

and its interaction with one external variable has a nonzero \((1-z)^{-2}\) term. The row and column terms have a jointly holomorphic diagonal continuation near \(z=1\), so the same-size sum retains that pole. For \(n\) external variables at distance \(\delta_N=N^{-K}\), the pointwise insertion norm consequently has a logarithmic loss at least \(2Kn\log N-O_s(n)\).

Thus even a fixed primitive size can create a large-core loss through the insertion norm. The primitive norm proved here and the stronger regularized primitive norm do not control that interface. A signed core estimate or a further regrouping of sectors is required to decide whether the integrated contribution has such a loss.
