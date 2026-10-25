# Two-row kernel closure

Date: 2026-10-25. Batch 40. Every native second-thermal endpoint kernel indexed by a partition with at most two rows, or at most two columns, is coefficientwise nonnegative with its complete denominator retained. In particular the complete second thermal coefficient is positive at every source order for ranks one and two. The new input is the all-gap two-row integral cone; arbitrary partitions and the original entropy proposition remain open.

## Uniform cone input

For \(\lambda=(a,b)\), \(a\ge b\ge1\), retain

\[
\partial_{p_1}^{a+b-2}\mathsf H_\lambda
=A_\lambda s_2+B_\lambda s_{11},
\qquad
\mathsf H_\lambda[X]=J_\lambda[X/(1-u);h,u].
\tag{1}
\]

The [all-two-row cone theorem](ward-native-all-two-row-positive-cone-40.md) constructs integral polynomials \(C,R,S\ge_{\rm coeff}0\) satisfying

\[
\boxed{(A_\lambda,B_\lambda)=C(1,1)+R(1,h)+S(u,1).}
\tag{2}
\]

For clarity, its closed formula uses the positive ballot polynomials

\[
(A_\lambda,B_\lambda)
=W(1,h)+G(h^{a-1}u,1),
\qquad G=[b]_hF_{a-1,b-1},
\]

and sets

\[
d=a-b,\quad K=[b]_h![d]_h!,\quad
\mathcal N=G/K,\quad \mathcal M=(1+h)W/K,\quad
\Gamma=K/(1+h).
\]

Two disjoint decorated-path insertions prove
\(E=\mathcal M-(h+u)[a-1]_h\mathcal N\in\mathbb Z_{\ge0}[h,u]\). Hence

\[
\boxed{
C=\Gamma h(1+u)[a-1]_h\mathcal N,\qquad
R=\Gamma E,\qquad
S=\Gamma(1+h^a)\mathcal N.
}
\tag{3}
\]

The factor \(1+h\) is removed literally from \([b]_h![d]_h!\) whenever \(b\ge2\) or \(d\ge2\). The two exceptions \((1,1)\), \((2,1)\) have the explicit elementary cones already recorded in that proof. Rows have \(C=S=0\), \(R=[a]_h!/(1+h)\). Thus (2) holds for every partition of size at least two with at most two rows. Native transposition supplies every partition with at most two columns.

This result closes the row-gap problem left by the [batch-39 ballot reduction](ward-native-two-row-ballot-reduction-39.md). The explicit potential

\[
T=-\frac{h[a-1]_hG}{1+h}
\]

also gives a uniform feasible solution to the [cumulative capacity criterion](ward-native-two-row-cumulative-cone-39.md); no finite list of endpoint solutions is being extrapolated.

## Averaged gauge reserve

An independent [positive insertion-reserve proof](ward-native-two-row-insertion-reserve-40.md) also closes the particular averaged-gauge inequality left open in batch 39. Define
\(U_{d,b}=F_{a,b}/([b]_h![d]_h!)\), with \(a=b+d\). The two disjoint insertions that prepend an up-down pair and that enclose the old path in a pair prove the exact form

\[
U_{d,b}
=\bigl(1+u h^{a-1}+(1+u)[a]_h\bigr)U_{d,b-1}
+Z_{d,b},
\qquad Z_{d,b}\in\mathbb Z_{\ge0}[h,u].
\tag{4}
\]

Here \(a+b\ge3\); the empty old path at \((1,1)\) is handled directly. The comparison for the enclosing insertion is a finite telescoping sum of positive identities
\([m]_h[\ell+1]_h-[m+1]_h[\ell]_h=h^\ell[m-\ell]_h\), with \(m\ge\ell\). It does not divide a coefficientwise inequality by a positive polynomial.

For the earlier averaged residual, (4) yields

\[
\boxed{
2W-(1+u)[a-1]_hG
=\Gamma\left(2Z_{d,b}
+(1+u)(1+h^{a-1})U_{d,b-1}\right)
\ge_{\rm coeff}0.
}
\tag{5}
\]

The exceptional small hook has the separately evaluated residual \(1+u\). Thus the averaged rational cone and the explicit integral cone (3) both work for all row gaps. The negative term in the direct parameter-shift recurrence from batch 39 remains present; the positive insertion reserve supplies a different proof, without assuming that positivity of its two parent residuals absorbs that term.

## Complete endpoint denominator

Define the exact endpoint kernel by

\[
\mathcal Q_\lambda
=\frac{(1+hu)(A_\lambda^2+B_\lambda^2)-2(h+u)A_\lambda B_\lambda}
{c_\lambda c'_\lambda/[(1-h)(1-u)]}.
\tag{6}
\]

All factors of the denominator in (6) remain present. For every nonrectangular \((a,b)\) of size at least four, the [universal endpoint cone criterion](ward-native-universal-endpoint-cone-36.md) applies directly to (2). Its five-term quadratic identity cancels against actual corner and hook factors, leaving positive geometric series. Consequently

\[
\mathcal Q_{(a,b)}\in\mathbb Z_{\ge0}[[h,u]]
\qquad(a>b\ge1,\ a+b\ge4).
\tag{7}
\]

The remaining two-row rectangle follows from the exact one-corner propagation identity

\[
\boxed{
\mathcal Q_{(n,n)}
=\frac{[n]_h(1+u)}{(1-h^{n-1}u)(1-hu)}
\mathcal Q_{(n,n-1)}.
}
\tag{8}
\]

Its prefactor is positive as a formal power series. The small \((2,1)\) kernel and all row and column kernels have their established direct positive formulas. These include the degree-two endpoints needed at zero source order. Thus

\[
\boxed{
\mathcal Q_\lambda\in\mathbb Z_{\ge0}[[h,u]]
\quad\text{whenever }\ell(\lambda)\le2
\text{ or }\lambda_1\le2.
}
\tag{9}
\]

The two-column conclusion follows by transposition, which exchanges \(h,u\), \(A,B\), and the corresponding complete hook products. No rank cutoff or boundary factor is altered.

## All-source low-rank consequence

The exact endpoint norm reduction gives

\[
[q^2]\mathcal F_{N,r}
=\sum_{\substack{\lambda\vdash r+2\\\ell(\lambda)\le N}}
W_ND_{N,\lambda}\,\mathcal Q_\lambda,
\tag{10}
\]

with the complete bath and boundary weights \(W_ND_{N,\lambda}\) coefficientwise nonnegative. For \(N=1\) or \(2\), every endpoint allowed by the exact cutoff in (10) belongs to (9). Therefore

\[
\boxed{
[q^2]\mathcal F_{N,r}\ge_{\rm coeff}0
\qquad\text{for every }r\ge0\text{ and }N\in\{1,2\}.
}
\tag{11}
\]

This is positivity of the full second-thermal coefficient at unbounded source order in these two ranks. For arbitrary rank, (9) supplies complete positive endpoint contributions from every two-row or two-column shape, at unbounded size.

The rank-three and higher sums also contain shapes with more than two rows and columns, so (11) is not an all-rank theorem. For example, the size-seven pair \((3,3,1)\), \((3,2,2)\) remains outside the two-row/two-column family and the previously proved hook and augmented-hook families. Thus this closure alone does not establish a new complete source order for every rank.

## Status

The proof uses the published native-converted recurrence, the two explicit decorated-path insertions, and the existing complete-denominator criterion. It is a new unbounded family theorem, recorded subject to separate review. No endpoint scan, interpolation, or extra numerical verification is part of the result. The general all-shape cone and the original entropy proposition remain unresolved.
