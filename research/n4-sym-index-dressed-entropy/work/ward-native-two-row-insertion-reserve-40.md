# Two-row insertion reserve

Date: 2026-10-25. Batch 40. The averaged cone is coefficientwise positive for every two-row shape. Two disjoint insertions into normalized ballot paths supply a positive remainder strong enough to absorb the entire negative correction in the batch-39 residual problem. The proof is uniform in both row lengths and uses no endpoint scan. It gives an explicit positive rational cone; integral cone existence follows from the established potential theorem. Consequently every complete two-row second-thermal endpoint kernel, and every transposed kernel, is positive.

## Normalized Hilbert polynomial

Retain

\[
\mathsf H_{a,b}[X;h,u]=J_{(a,b)}[X/(1-u);h,u],
\qquad
F_{a,b}=\partial_{p_1}^{a+b}\mathsf H_{a,b},
\]

with a zero second part omitted and \(F_{0,0}=1\). Write \([j]=[j]_h\), \([j]!=[j]_h!\), and put

\[
d=a-b,\qquad
M_{d,b}=[d]![b]!,\qquad
U_{d,b}=\frac{F_{b+d,b}}{M_{d,b}}.
\tag{1}
\]

The [native Garsia--Haglund recurrence](ward-native-two-row-ballot-reduction-39.md) gives

\[
F_{a,b}(h,u)
=[b](1+u)F_{a,b-1}(h,u)
+[d]F_{a-1,b}(h,hu).
\tag{2}
\]

Substituting (1), all factorial ratios cancel explicitly:

\[
\boxed{
U_{d,b}(h,u)
=U_{d-1,b}(h,hu)
+[d+1](1+u)U_{d+1,b-1}(h,u).
}
\tag{3}
\]

The first term is absent at \(d=0\), and the second is absent at \(b=0\). The row boundary is \(U_{d,0}=1\). Both terms on the right have smaller total size \(d+2b\). Thus (3) proves directly, without dividing an arbitrary positive polynomial by a factorial, that

\[
\boxed{U_{d,b}\in\mathbb Z_{\ge0}[h,u].}
\tag{4}
\]

## Ballot weight

Let \(\mathcal B_{d,b}\) be the nearest-neighbor paths from height zero to height \(d\), staying at nonnegative height, with \(a=d+b\) up-steps and \(b\) down-steps. Each up-step has weight one. For a down-step \(i\), let \(\ell_i\ge1\) be its starting height and \(e_i\) the number of up-steps occurring after it. Give the whole path the polynomial weight

\[
\boxed{
\mathrm{wt}(P)
=\prod_{i=1}^{b}[\ell_i]\bigl(1+u h^{e_i}\bigr).
}
\tag{5}
\]

The last-step split proves

\[
\boxed{U_{d,b}=\sum_{P\in\mathcal B_{d,b}}\mathrm{wt}(P).}
\tag{6}
\]

Indeed a final up-step leaves the down-step heights unchanged and increases every \(e_i\) by one, producing \(U_{d-1,b}(h,hu)\). A final down-step has starting height \(d+1\) and \(e=0\), producing \([d+1](1+u)U_{d+1,b-1}\). The empty and all-up paths give the initial condition in (3).

## Height-product inequality

Fix an old path \(P\in\mathcal B_{d,b-1}\), so it has \(a-1\) up-steps and \(b-1\) down-steps. Number its down-steps from left to right. Their starting heights satisfy

\[
1\le\ell_i\le a-i,
\qquad 1\le i\le b-1,
\tag{7}
\]

because at most \(a-1\) up-steps and exactly \(i-1\) down-steps precede the \(i\)-th down-step.

The elementary identity

\[
[m][\ell+1]-[m+1][\ell]
=h^\ell[m-\ell]
\qquad(m\ge\ell)
\tag{8}
\]

gives the following explicit positive remainder:

\[
\boxed{
\begin{aligned}
E(P)
:={}&[d+1]\prod_{i=1}^{b-1}[\ell_i+1]
-[a]\prod_{i=1}^{b-1}[\ell_i]\\
={}&\sum_{i=1}^{b-1}
h^{\ell_i}[a-i-\ell_i]
\prod_{j<i}[\ell_j+1]
\prod_{j>i}[\ell_j]
\in\mathbb Z_{\ge0}[h].
\end{aligned}}
\tag{9}
\]

For a direct telescoping proof, define

\[
T_i=[a-i]
\prod_{j\le i}[\ell_j+1]
\prod_{j>i}[\ell_j],
\qquad 0\le i\le b-1.
\]

Then \(T_0=[a]\prod_j[\ell_j]\), and
\(T_{b-1}=[d+1]\prod_j[\ell_j+1]\). Equation (8) gives each positive increment

\[
T_i-T_{i-1}
=h^{\ell_i}[a-i-\ell_i]
\prod_{j<i}[\ell_j+1]
\prod_{j>i}[\ell_j].
\]

Summing these increments proves (9). No cancellation of a positive polynomial factor is used in this coefficientwise comparison. At \(b=1\), the products are empty, \(a=d+1\), and \(E(P)=0\).

## Two disjoint insertions

Assume \(b\ge1\) and \((d,b)\ne(0,1)\). Every old path in \(\mathcal B_{d,b-1}\) is then nonempty and begins with an up-step. Define two injections into \(\mathcal B_{d,b}\):

* Prepend an up-step followed immediately by a down-step: \(P\mapsto\uparrow\downarrow P\).
* Put the path between an initial up-step and a final down-step: \(P\mapsto\uparrow P\downarrow\).

Both paths remain nonnegative and end at height \(d\). Their images are disjoint: the first starts \(\uparrow\downarrow\), while the second starts \(\uparrow\uparrow\).

Write

\[
Q(P)=\prod_{i=1}^{b-1}(1+u h^{e_i}),
\qquad
\mathrm{wt}(P)=Q(P)\prod_i[\ell_i].
\]

In the first insertion, the new down-step has height one and exactly \(a-1\) future up-steps. All old heights and future-up counts are unchanged. Hence

\[
\mathrm{wt}(\uparrow\downarrow P)
=(1+u h^{a-1})\mathrm{wt}(P).
\tag{10}
\]

In the second insertion, each old down-step height increases by one and its future-up count remains unchanged. The new final down-step has height \(d+1\) and future-up count zero. Thus (9) gives

\[
\begin{aligned}
\mathrm{wt}(\uparrow P\downarrow)
&=(1+u)Q(P)[d+1]\prod_i[\ell_i+1]\\
&=(1+u)[a]\mathrm{wt}(P)+(1+u)Q(P)E(P).
\end{aligned}
\tag{11}
\]

Let \(\mathcal R_{d,b}\) be the new paths outside these two images, and define

\[
\boxed{
Z_{d,b}
=\sum_{P'\in\mathcal R_{d,b}}\mathrm{wt}(P')
+(1+u)\sum_{P\in\mathcal B_{d,b-1}}Q(P)E(P).
}
\tag{12}
\]

Every summand is a nonnegative integral polynomial. Summing (10)--(11), together with the remaining new paths, proves the exact insertion-reserve theorem

\[
\boxed{
U_{d,b}
=\bigl(1+u h^{a-1}+(1+u)[a]\bigr)U_{d,b-1}
+Z_{d,b},
\qquad Z_{d,b}\in\mathbb Z_{\ge0}[h,u].
}
\tag{13}
\]

The sole excluded old path is the empty path at \((d,b)=(0,1)\): its two insertions coincide. That case is the primitive column, \(U_{0,1}=1+u\), and is handled separately below.

## Averaged residual

Use the exact stretched-column decomposition from [batch 39](ward-native-two-row-ballot-reduction-39.md):

\[
V_{a,b}=W_{a,b}(1,h)+G_{a,b}(u h^{a-1},1),
\qquad
G_{a,b}=[b]F_{a-1,b-1}=M_{d,b}U_{d,b-1}.
\tag{14}
\]

The averaged row residual was

\[
\mathcal P_{a,b}=2W_{a,b}-(1+u)[a-1]G_{a,b}.
\tag{15}
\]

Since \(F_{a,b}=(1+h)W_{a,b}+(1+u h^{a-1})G_{a,b}\), substitution of (13) gives

\[
W_{a,b}
=\frac{M_{d,b}}{1+h}
\bigl((1+u)[a]U_{d,b-1}+Z_{d,b}\bigr).
\]

Now use
\(2[a]-(1+h)[a-1]=1+h^{a-1}\). The previously open residual becomes

\[
\boxed{
\mathcal P_{a,b}
=\frac{M_{d,b}}{1+h}
\left(2Z_{d,b}+(1+u)(1+h^{a-1})U_{d,b-1}\right).
}
\tag{16}
\]

If \(b\ge2\) or \(d\ge2\), the factorial \(M_{d,b}=[d]![b]!\) contains the literal factor \([2]=1+h\), and its quotient is a product of nonnegative geometric polynomials. Thus the right-hand side of (16) is manifestly nonnegative. This handles every nonprimitive two-row shape except \((a,b)=(2,1)\).

For \((a,b)=(2,1)\), the old path is the single up-step. Its two images are all the new paths and \(E=0\), so \(Z_{1,1}=0\). The factor \(1+h^{a-1}=1+h\) cancels directly in (16), leaving
\(\mathcal P_{2,1}=1+u\). The primitive column has \(V_{1,1}=(u,1)\), while rows were already positive. Therefore

\[
\boxed{\mathcal P_{a,b}\in\mathbb Z_{\ge0}[h,u]
\quad\text{for every }a\ge b\ge1.}
\tag{17}
\]

For the primitive column, the definition gives \(\mathcal P_{1,1}=0\). The identity (16) is asserted only outside that separate boundary.

## Explicit cone and kernel consequence

For every nonprimitive two-row shape, an explicit positive rational cone is

\[
\boxed{
\begin{aligned}
C_{a,b}&=\frac{M_{d,b}}2(1+hu)[a-1]U_{d,b-1},\\
S_{a,b}&=\frac{M_{d,b}}2(1+h^{a-1})U_{d,b-1},\\
R_{a,b}&=\frac{M_{d,b}}{1+h}
\left(Z_{d,b}+\frac{(1+u)(1+h^{a-1})}{2}U_{d,b-1}\right).
\end{aligned}}
\tag{18}
\]

It satisfies the complete exact identity

\[
\boxed{V_{a,b}=C_{a,b}(1,1)+R_{a,b}(1,h)+S_{a,b}(u,1).}
\tag{19}
\]

The cancellation at \((2,1)\) is the one just described. At \((1,1)\), take \(C=R=0,S=1\). Since the native vector has integral coefficients, the [integral potential theorem](ward-native-cone-potential-lattice-39.md) also supplies an integral positive cone. A complementary [batch-40 construction](ward-native-all-two-row-positive-cone-40.md) gives an explicit integral gauge. The rational cone (18) itself suffices for the quadratic-norm positivity proof; the stronger statement proved here is positivity of the specific averaged residual.

Every nonrectangular \((a,b)\) of size at least four now satisfies the [universal endpoint cone criterion](ward-native-universal-endpoint-cone-36.md), with the complete hook-product denominator unchanged. Rectangles follow from the exact positive propagation

\[
\mathcal Q_{(n,n)}
=\frac{[n](1+u)}{(1-h^{n-1}u)(1-hu)}
\mathcal Q_{(n,n-1)}.
\]

The elementary row, column and \((2,1)\) cases were already established. Native transposition exchanges the parameters and the two vector entries. Consequently

\[
\boxed{
\mathcal Q_\lambda\in\mathbb Z_{\ge0}[[h,u]]
\quad\text{whenever }\ell(\lambda)\le2\text{ or }\lambda_1\le2.
}
\tag{20}
\]

## Induction defect and scope

The direct parameter-shift recurrence still has the exact negative correction

\[
\begin{aligned}
\mathcal P_{a,b}(h,u)
={}&[b](1+u)\mathcal P_{a,b-1}(h,u)
+[a-b]\mathcal P_{a-1,b}(h,hu)\\
&-[a-b](h^{a-2}+u)G_{a-1,b}(h,hu).
\end{aligned}
\tag{21}
\]

Nothing in this proof discards that term or claims it is positive. The two-insertion argument instead proves the stronger exact reserve (13), which yields the full residual (16) without that induction. The factorial quotient in (16) is canceled as an actual product factor, so positivity is never inferred from division by a generic positive polynomial.

The all-gap two-row averaged-cone problem is now solved. Partitions with at least three rows and at least three columns remain outside this theorem. In particular, this result alone does not prove the complete all-source second-thermal coefficient or settle the entropy proposition. The proof consists of the known native recurrence, the normalized last-step path model, two explicit disjoint injections, and the elementary telescoping identity (9). No endpoint enumeration or coefficient scan is used. The new theorem is recorded subject to independent review.
