# Two-row ballot reduction

Date: 2026-10-25. Batch 39 follow-on. The Garsia--Haglund recursion becomes a polynomial-positive recursion for every native two-row derivative vector. Iterating it gives a positive expansion in a row vector and a stretched column vector. The column coefficient is exactly the first-column Hilbert polynomial from the two-row difference identity. This reduces positivity of the averaged three-generator cone to one explicit polynomial inequality. The recursion, path expansion, last-run identity, and adjacent-step comparison below are proved; the remaining inequality for arbitrary row gap is not.

## Native recursion

Write

\[
\mathsf H_{a,b}[X;h,u]=J_{(a,b)}[X/(1-u);h,u],
\qquad
V_{a,b}=(A_{a,b},B_{a,b}),
\]

where \(V_{a,b}\) is the Schur coefficient vector of
\(\partial_{p_1}^{a+b-2}\mathsf H_{a,b}\). A zero second part means a row. Put \([m]=[m]_h\), with \([0]=0\).

The primary identity is [Garsia and Haglund, *A New Recursion in the Theory of Macdonald Polynomials*, equation (I.7), proved in §4](https://www2.math.upenn.edu/~jhaglund/preprints/garsiarec.pdf); the [same paper is available in this PDF mirror](https://scispace.com/pdf/a-new-recursion-in-the-theory-of-macdonald-polynomials-85882tb39k.pdf). Their two-column modified form obeys

\[
\begin{aligned}
\partial_{p_1}\widetilde H_{(2^b,1^{a-b})}(q,t)
={}&[b]_t(1+q)\widetilde H_{(2^{b-1},1^{a-b+1})}(q,t)\\
&+[a-b]_t t^b\widetilde H_{(2^b,1^{a-b-1})}(q/t,t).
\end{aligned}
\tag{1}
\]

The second term is absent when \(a=b\). To convert it, set
\(M_{a,b}=\binom a2+\binom b2\). Native grading reversal and [native transposition](ward-native-two-row-difference-reduction-39.md) give

\[
\omega\mathsf H_{a,b}[X;h,u]
=h^{M_{a,b}}\widetilde H_{(2^b,1^{a-b})}[X;u,h^{-1}].
\tag{2}
\]

The exponent losses in the two terms of (1) are respectively

\[
M_{a,b}-M_{a,b-1}=b-1,
\qquad
M_{a,b}-M_{a-1,b}=a-1.
\]

They cancel exactly against
\([b]_{h^{-1}}=h^{-(b-1)}[b]\) and
\([a-b]_{h^{-1}}h^{-b}=h^{-(a-1)}[a-b]\).
The shifted parameter \(q/t\) becomes \(hu\). Since \(\omega\) commutes with \(\partial_{p_1}\), this proves

\[
\boxed{
\partial_{p_1}\mathsf H_{a,b}(h,u)
=[b](1+u)\mathsf H_{a,b-1}(h,u)
+[a-b]\mathsf H_{a-1,b}(h,hu).
}
\tag{3}
\]

Applying the remaining derivatives gives, whenever \(a+b\ge3\),

\[
\boxed{
V_{a,b}(h,u)
=[b](1+u)V_{a,b-1}(h,u)
+[a-b]V_{a-1,b}(h,hu).
}
\tag{4}
\]

At \(b=0\), the first term is absent and (3)--(4) agree with the usual row derivative identity. At \(a=b\), only the first term remains. The degree-two initial vectors are

\[
V_{2,0}=(1,h),\qquad V_{1,1}=(u,1).
\tag{5}
\]

All scalar coefficients and the substitution in (4) preserve coefficientwise positivity of the individual vector entries. Preservation of the three-generator cone is a stronger condition and does not follow from this observation.

## Positive ballot path

Fix \(a\ge b\ge1\), \(a\ge2\). Consider paths of partitions \((i,j)\), with \(i\ge j\ge0\), starting at \((a,b)\) and ending at one of \((2,0)\), \((1,1)\). A path stops as soon as its size is two. Its two allowed steps and weights are

| Step | Move | Condition | Weight |
| --- | --- | --- | --- |
| \(A\) | \((i,j)\to(i-1,j)\) | \(i>j\) | \([i-j]\) |
| \(B\) | \((i,j)\to(i,j-1)\) | \(j>0\) | \([j](1+h^{a-i}u)\) |

Here \(a-i\) counts the preceding \(A\)-steps. Each such step in (4) replaces \(u\) by \(hu\) in the rest of the recursion, explaining the exponent in the \(B\)-weight. The gap \(i-j\) remains nonnegative, so these are ballot paths. Let \(w(P)\) be the product of the weights along a path, and define

\[
W_{a,b}=\sum_{P:(a,b)\to(2,0)}w(P),
\qquad
\widetilde G_{a,b}=\sum_{P:(a,b)\to(1,1)}w(P).
\tag{6}
\]

Both polynomials have nonnegative integral coefficients. Every path ending at \((1,1)\) has exactly \(a-1\) first-row deletions, so its terminal column vector is \((h^{a-1}u,1)\). The terminal row vector is unaffected by the parameter substitution. Iterating (4) therefore proves

\[
\boxed{
V_{a,b}=W_{a,b}(1,h)+\widetilde G_{a,b}(h^{a-1}u,1).
}
\tag{7}
\]

The exact [two-row difference identity](ward-native-two-row-difference-reduction-39.md) is

\[
B_{a,b}-hA_{a,b}
=(1-u h^a)[b]F_{a-1,b-1},
\qquad
F_{i,j}=A_{i,j}+B_{i,j}.
\tag{8}
\]

The same difference in (7) is \((1-u h^a)\widetilde G_{a,b}\). Polynomial cancellation gives the promised identification

\[
\boxed{
G_{a,b}:=\widetilde G_{a,b}=[b]F_{a-1,b-1},
\qquad
V_{a,b}=W_{a,b}(1,h)+G_{a,b}(h^{a-1}u,1),
}
\tag{9}
\]

where \(F_\varnothing=1\). In particular,

\[
W_{a,b}=A_{a,b}-u h^{a-1}[b]F_{a-1,b-1}
\in\mathbb Z_{\ge0}[h,u].
\tag{10}
\]

Equation (10) is a proved coefficientwise inequality for every two-row shape. The direction of the stretched column vector in (9) still has to be repaired to obtain the three allowed cone generators.

## Single remaining inequality

Define the explicit polynomial

\[
\boxed{
\mathcal P_{a,b}
=2W_{a,b}-(1+u)[a-1]G_{a,b}.
}
\tag{11}
\]

The averaged gauge of [the balanced two-row proof](ward-native-balanced-two-row-positive-cone-39.md), now for arbitrary \(a,b\), is exactly

\[
\boxed{
\begin{aligned}
C_{a,b}&=\tfrac12(1+hu)[a-1]G_{a,b},\\
S_{a,b}&=\tfrac12(1+h^{a-1})G_{a,b},\\
R_{a,b}&=\tfrac12\mathcal P_{a,b}.
\end{aligned}}
\tag{12}
\]

To verify this, substitute (9). The amount of its row coefficient used by \(C+uS\) is

\[
\tfrac12\bigl((1+hu)[a-1]+u(1-h^{a-1})\bigr)G
=\tfrac12(1+u)[a-1]G.
\]

Thus (12) always gives the exact vector decomposition
\(V=C(1,1)+R(1,h)+S(u,1)\). The coefficients \(C,S\) are positive. The sole remaining question for this specific gauge is

\[
\boxed{\mathcal P_{a,b}\ge_{\mathrm{coeff}}0.}
\tag{13}
\]

For comparison with the Hilbert residual used earlier, put

\[
K_a=2+(1+h)[a-1]
+u\bigl(2h^{a-1}+(1+h)[a-1]\bigr).
\]

Equation (9) gives the exact polynomial identity

\[
\boxed{
2F_{a,b}-K_a[b]F_{a-1,b-1}
=(1+h)\mathcal P_{a,b}.
}
\tag{14}
\]

The path expansion explicitly supplies the quotient in (14); no inference about its sign is made by dividing a positive polynomial by \(1+h\).

The balanced proof establishes (13) for \((a,b)=(n,n)\) and \((n,n-1)\). This note does not establish (13) for arbitrary row gap. Moreover, (13) is sufficient for cone existence, but not asserted necessary: another gauge can succeed even if this averaged gauge fails. The exact unrestricted feasibility criterion is recorded in [the cumulative transport reduction](ward-native-two-row-cumulative-cone-39.md).

## Exact last-run refinement

The paths in (6) admit a useful exact comparison without enumerating any endpoint. For a column-ending path \(P\), let \(k(P)\) be the first-row length immediately after its last \(B\)-step. If \(b=1\), there is no \(B\)-step and set \(k(P)=a\). In either case \(2\le k(P)\le a\), and its final run consists of \(A\)-steps from \((k(P),1)\) to \((1,1)\).

For any \(2\le r\le k(P)\), replace the \(A\)-step at \((r,1)\) by a \(B\)-step, then keep the remaining \(A\)-steps. This gives a row-ending path. Conversely every row-ending path is obtained uniquely this way: replace its last \(B\)-step by an \(A\)-step. The resulting column path remains in the partition region.

The terminal column segment at \((r,1)\) has weight \([r-1]!\). Its replacement has weight

\[
(1+h^{a-r}u)\frac{[r]!}{1+h}.
\]

All earlier weights agree, so the row path weight is
\(w(P)[r](1+h^{a-r}u)/(1+h)\). Define

\[
G_{a,b}^{(k)}=\sum_{\substack{P\to(1,1)\\k(P)=k}}w(P),
\qquad
L_{a,k}=\sum_{r=2}^k[r](1+h^{a-r}u).
\]

The bijection proves

\[
\boxed{
G_{a,b}=\sum_{k=2}^{a}G_{a,b}^{(k)},
\qquad
(1+h)W_{a,b}=\sum_{k=2}^{a}L_{a,k}G_{a,b}^{(k)}.
}
\tag{15}
\]

Each \(G_{a,b}^{(k)}\) is positive and contains the final-run factor \([k-1]!\). For \(k\ge3\), this factor cancels \(1+h\) positively in its contribution to \(W\). At \(k=2\), \(L_{a,2}=(1+h)(1+h^{a-2}u)\) cancels it directly. Hence (15) is also a positive polynomial construction of \(W\) grouped by final run. It identifies the precise weighted path distribution that must supply the row capacity in (13).

## Adjacent-step comparison and induction defect

There is a positive finite difference between paths. At a state \((i,j)\), put \(d=i-j\) and let \(t\) be the number of preceding \(A\)-steps. If \(AB\) is legal, so is \(BA\). Their local weights obey

\[
\begin{aligned}
w(BA)-w(AB)
&=[j]\bigl((1+h^tu)[d+1]-(1+h^{t+1}u)[d]\bigr)\\
&=\boxed{[j](h^d+h^tu)}\ge_{\mathrm{coeff}}0.
\end{aligned}
\tag{16}
\]

The two segments reach the same state and have the same number of first-row deletions, so their common prefix and suffix may be multiplied into (16). Moving a second-row deletion one place earlier therefore increases its full path weight coefficientwise. This is a proved local comparison; a global allocation from short final runs to long final runs is still needed before it can prove (13).

There is also an explicit reason that ordinary induction on (4) does not immediately settle the averaged gauge. Both \(W\) and \(G\) obey its scalar recursion. Substituting them in (11), and using

\[
(1+u)[a-1]-(1+hu)[a-2]=h^{a-2}+u,
\]

gives

\[
\boxed{
\begin{aligned}
\mathcal P_{a,b}(h,u)
={}&[b](1+u)\mathcal P_{a,b-1}(h,u)
+[a-b]\mathcal P_{a-1,b}(h,hu)\\
&-[a-b](h^{a-2}+u)G_{a-1,b}(h,hu).
\end{aligned}}
\tag{17}
\]

The last line is a positive polynomial with a minus sign. Thus positivity of the two preceding \(\mathcal P\)'s alone is insufficient; the induction needs a quantitative reserve that absorbs this specified term. On the balanced boundary \(a=b\), it vanishes and (17) reduces to the established scalar propagation.

## Scope

The proved gain is the exact native recursion (3)--(4), the positive stretched-column expansion (9)--(10), the last-run comparison (15), and the positive adjacent-step difference (16). They replace a general endpoint matching problem by explicit weighted ballot-path capacities. Equation (17) locates the missing reserve in an attempted gap induction.

The unresolved statement is precisely (13), or more generally feasibility of another gauge in the cumulative transport criterion. Neither positive path weights nor the adjacent-step comparison by itself proves that all required capacities can be assigned simultaneously. No arbitrary-gap cone theorem, new complete source order, or entropy conclusion is claimed. No endpoint scan or new numerical test was performed for this follow-on.
