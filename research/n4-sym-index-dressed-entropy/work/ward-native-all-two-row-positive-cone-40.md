# All-two-row positive cone

Date: 2026-10-25. Batch 40. Two disjoint weight-preserving insertions into the reversed Garsia--Haglund paths prove an integral positive cone for every native two-row shape. The construction gives an explicit potential in the batch-39 cumulative criterion. It does not require the averaged-gauge residual to be positive. The proof below is complete as a research result and remains available for separate review; no endpoint scan was used.

## Statement

Write \([r]=1+h+\cdots+h^{r-1}\), \([0]=0\), and \([r]!=\prod_{j=1}^{r}[j]\), with \([0]!=1\). For \(a\ge b\ge1\), let

\[
V_{a,b}=(A_{a,b},B_{a,b})
\]

be the Schur coefficient vector of
\(\partial_{p_1}^{a+b-2}\mathsf H_{(a,b)}\) in the native normalization. The [batch-39 ballot reduction](ward-native-two-row-ballot-reduction-39.md), derived from the Garsia--Haglund recursion, proves

\[
V_{a,b}=W(1,h)+G(h^{a-1}u,1),
\qquad
G=[b]F_{a-1,b-1},
\tag{1}
\]

where \(W,G\) have nonnegative integral coefficients. Put

\[
d=a-b,\qquad K=[b]![d]!,\qquad
N=\frac{G}{K},\qquad M=\frac{(1+h)W}{K}.
\tag{2}
\]

The path interpretation below proves that \(N,M\) are integral positive polynomials and establishes the stronger normalized statement

\[
\boxed{E:=M-(h+u)[a-1]N\in\mathbb Z_{\ge0}[h,u].}
\tag{3}
\]

Whenever \(b\ge2\) or \(d\ge2\), the factorial product contains \([2]=1+h\) as a factor. Thus

\[
\Gamma=\frac{[b]![d]!}{1+h}
\in\mathbb Z_{\ge0}[h]
\tag{4}
\]

is obtained by omitting one literal \([2]\) factor from the product. Define

\[
\boxed{
\begin{aligned}
C&=\Gamma h(1+u)[a-1]N,\\
R&=\Gamma E,\\
S&=\Gamma(1+h^a)N.
\end{aligned}}
\tag{5}
\]

These are integral positive polynomials and satisfy

\[
\boxed{V_{a,b}=C(1,1)+R(1,h)+S(u,1).}
\tag{6}
\]

The only two-row shapes excluded by the condition in (4) are elementary:

\[
\begin{array}{c|c|c|c}
(a,b)&C&R&S\\ \hline
(1,1)&0&0&1\\
(2,1)&hu&1&1.
\end{array}
\tag{7}
\]

Consequently every two-row shape has an integral positive cone.

## Reversed path normalization

Assume \(a\ge2\), and put \(m=a+b-2\). In the original ballot expansion, a first-row deletion is an \(A\)-step and a second-row deletion is a \(B\)-step. Reverse each path, and use its row difference as its height. A reversed \(A\)-step is an upstep; a reversed \(B\)-step is a downstep. A path contributing to \(G\) starts at height \(0\), ends at height \(d\), and has \(a-1\) upsteps and \(b-1\) downsteps. A path contributing to \(W\) starts at height \(2\), ends at height \(d\), and has \(a-2\) upsteps and \(b\) downsteps. Both kinds have length \(m\) and stay nonnegative.

The original second-row factors have the same product \([b]!\) in both cases. For a column-ending path this is \([b][b-1]\cdots[2]\); the missing factor \([1]\) equals one. For a row-ending path the product also includes \([1]\).

For a reversed path starting at height \(s\) and ending at \(d\), factorial telescoping gives

\[
\frac{\prod_{\mathrm{up}\text{ from }\ell}[\ell+1]}
{\prod_{\mathrm{down}\text{ from }\ell}[\ell]}
=\frac{[d]!}{[s]!}.
\tag{8}
\]

The extra factor at a reversed downstep is \(1+h^fu\), where \(f\) is the number of upsteps strictly after that downstep. Indeed these are precisely the first-row deletions preceding the corresponding second-row deletion in the original path. Equations (8) and (2) therefore identify

\[
\begin{aligned}
N&=\sum_{\gamma:0\to d}
\prod_{\substack{\mathrm{down}\text{ from }\ell}}
[\ell](1+h^fu),\\
M&=\sum_{\eta:2\to d}
\prod_{\substack{\mathrm{down}\text{ from }\ell}}
[\ell](1+h^fu),
\end{aligned}
\tag{9}
\]

with the step counts just specified. The factor \([2]\) in the definition of \(M\) is exactly the initial factorial \([s]!\) for \(s=2\).

Expand a downstep from height \(\ell>0\) by choosing a rank and a color,

\[
0\le r\le\ell-1,\qquad c\in\{0,1\},
\]

and give it weight

\[
h^{r+cf}u^c.
\tag{10}
\]

Upsteps have weight one. Thus \(N\) and \(M\) are the weight sums of finite sets of decorated paths, with every decorated path carrying one monomial. This interpretation establishes their positivity without dividing a general positive polynomial by \(1+h\).

## First insertion

Take a decorated path counted by \(N\), and mark one of its upsteps. Index the upsteps by \(i=0,\ldots,a-2\). Suppose the marked upstep begins at height \(\ell\), and let \(v\) be the number of earlier downsteps. Then

\[
v=i-\ell.
\tag{11}
\]

Start the output path at height \(2\), and change the marked upstep into a downstep. All step types before and after this change remain the same. Before the mark, output heights are two greater than input heights. Immediately after the changed step, the two heights agree. The output is therefore a legal nonnegative path counted by \(M\).

For the first insertion, modify every earlier downstep by

\[
(r,c)\longmapsto(r+1+c,c).
\tag{12}
\]

Make the new downstep uncolored, with highest possible rank \(\ell+1\). Leave all later decorations unchanged. At a preceding downstep whose input height is \(t\), the output height is \(t+2\). Its new ranks lie in

\[
\begin{array}{c|c}
c&\text{output rank interval}\\ \hline
0&1,\ldots,t\\
1&2,\ldots,t+1.
\end{array}
\tag{13}
\]

They are valid ranks. The number of future upsteps at every such preceding downstep decreases by one. Consequently its net change in the exponent of \(h\) is \((1+c)-c=1\). The changed step contributes \(h^{\ell+1}\), so the total weight multiplier is

\[
h^{v+\ell+1}=h^{i+1}.
\tag{14}
\]

The marker can be recovered uniquely: it is the first uncolored downstep of highest possible rank. Every earlier uncolored downstep in (13) avoids that rank. Once the marker is known, the preceding height and rank changes can be reversed, so this is an injection. Summing (14) over the marked upstep realizes the polynomial

\[
h[a-1]N
\tag{15}
\]

as the weight sum of a subset of the paths counted by \(M\).

## Second insertion

Use the same change of step type and initial height, but modify each earlier downstep by

\[
(r,c)\longmapsto(r+c,c).
\tag{16}
\]

Make the new downstep colored with rank zero. Leave all later decorations unchanged. At a preceding downstep with input height \(t\), the valid output rank intervals are now

\[
\begin{array}{c|c}
c&\text{output rank interval}\\ \hline
0&0,\ldots,t-1\\
1&1,\ldots,t.
\end{array}
\tag{17}
\]

The rank shift \(c\) cancels the change \(-c\) coming from the lost future upstep. Thus all preceding downstep weights are unchanged. There are \(a-2-i\) upsteps after the marker, so the new downstep gives the total multiplier

\[
u h^{a-2-i}.
\tag{18}
\]

Here the marker is the first colored rank-zero downstep; every preceding colored downstep in (17) has positive rank. This uniquely determines the inverse on the image. Summing (18) over the marked upstep realizes

\[
u[a-1]N
\tag{19}
\]

as another subset of the decorated paths counted by \(M\).

## Disjoint image

The two subsets in (15) and (19) are disjoint. Suppose an output had markers for both insertions.

* If the first insertion's marker came earlier, it would be an uncolored highest-rank downstep preceding the second insertion's marker. This contradicts (17): before the second marker, an uncolored downstep avoids the two highest ranks.
* If the second insertion's marker came earlier, it would be a colored rank-zero downstep preceding the first insertion's marker. This contradicts (13): before the first marker, a colored downstep has rank at least two.
* The markers cannot coincide because their colors differ.

The complementary decorated paths therefore have weight sum

\[
M-h[a-1]N-u[a-1]N=E\ge_{\mathrm{coeff}}0.
\tag{20}
\]

This proves (3) directly, including integrality. It does not assert that all four possible rank variants of the insertion have bounded multiplicity; only the two uniquely decodable, disjoint variants are used.

## Cone identity and potential

Equation (1) and the definitions give

\[
W=\Gamma M,\qquad G=(1+h)\Gamma N.
\tag{21}
\]

For the polynomials (5), elementary simplification using
\((1-h)[a-1]=1-h^{a-1}\) gives

\[
\begin{aligned}
C+R+uS
&=\Gamma\bigl(M+(1+h)u h^{a-1}N\bigr)=A,\\
C+hR+S
&=\Gamma\bigl(hM+(1+h)N\bigr)=B.
\end{aligned}
\tag{22}
\]

All terms in (5) are positive integral polynomials because \(\Gamma,N,E\) are. In the two exceptional cases, (7) follows from
\(V_{1,1}=(u,1)\) and
\(V_{2,1}=(1+u+hu,1+h+hu)\).

Equivalently, the constructed gauge is

\[
\boxed{
C=\frac{h(1+u)[a-1]G}{1+h},\qquad
S=\frac{(1+h^a)G}{1+h},\qquad
R=W-\frac{(h+u)[a-1]G}{1+h}.
}
\tag{23}
\]

The factorial and decorated-path proof, rather than formal division alone, certifies all three signs in this display.

In the notation of the [cumulative criterion](ward-native-two-row-cumulative-cone-39.md), where \(S=G+(1-h)T\), the explicit integral potential is

\[
\boxed{T=-\frac{h[a-1]G}{1+h}=-\Gamma h[a-1]N.}
\tag{24}
\]

Thus this potential satisfies all of that criterion's finite cumulative inequalities. Relative to the averaged gauge, the correction is

\[
\boxed{Z=\frac{(1-h)[a-1]G}{2(1+h)}.}
\tag{25}
\]

The known reciprocity of \(G\) makes (25) anti-reciprocal with the required bidegree. This supplies a closed potential for arbitrary row gap even though the sign of the previous averaged residual
\(2W-(1+u)[a-1]G\) has not been established here.

## Consequence and scope

The theorem covers every two-row shape, including arbitrary row gap. Rows themselves have the positive cone
\(C=S=0\), \(R=[a]!/(1+h)\) for \(a\ge2\). Native transposition exchanges \(h,u\), the two entries of the vector, and the two nonconstant cone generators. Hence the result also covers every two-column shape: transpose (5) and exchange \(R,S\).

The substantive new ingredient is the disjoint decorated-path insertion proving (3), together with the positive factorial cancellation in (4). It establishes the native degree-two cone for these unbounded shape families. It does not establish cones for arbitrary partition shapes, a new complete source order, or the entropy statement of the main research problem.
