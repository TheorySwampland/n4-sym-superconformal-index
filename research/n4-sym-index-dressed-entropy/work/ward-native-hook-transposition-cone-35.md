# Hook transposition cone

Date: 2026-10-23. Batch 35. The complete degree-two derivative vector for every hook has an exact positive permutation decomposition. Its only negative primitive pairings are between a row vector and a column vector. A single uniform coefficientwise inequality would collapse these vectors to a three-generator cone whose full hook norm is positive. The cone is constructed here for one-leg hooks and in the companion note for every two-leg hook; unrestricted leg length remains open. No finite coefficient scan is used.

## Permutation model

Let \(\lambda=(a,1^b)\), \(n=a+b\), \(a\ge2\), \(b\ge1\), and retain
\[
\mathsf H_\lambda[X]=J_\lambda[X/(1-u);h,u],\qquad
\partial_{p_1}^{n-2}\mathsf H_\lambda=A s_{(2)}+B s_{(1,1)}.
\tag{1}
\]
The hook Schur formula of Stembridge, in [Adin--Remmel--Roichman, Theorem 1.16](https://arxiv.org/pdf/math/0703308), assigns a standard tableau \(T\) the modified-Macdonald weight
\(h^{\sum_{i<a,\,i\in\operatorname{Des}T}i}t^{\sum_{i\ge a,\,i\in\operatorname{Des}T}(n-i)}\). Substituting \(t=u^{-1}\) and multiplying by \(u^{b(b+1)/2}\) gives the native weight
\[
\operatorname{wt}_{a,b}(T)=
h^{\sum_{i<a,\,i\in\operatorname{Des}T}i}
u^{\sum_{i\ge a,\,i\notin\operatorname{Des}T}(n-i)}.
\tag{2}
\]
All exponents are nonnegative.

Apply the same formula to the descent set of a permutation \(\pi\in S_n\). RSK and Schur branching give the exact two-component interpretation
\[
\boxed{
A=\sum_{\pi^{-1}(1)<\pi^{-1}(2)}\operatorname{wt}_{a,b}(\pi),
\qquad
B=\sum_{\pi^{-1}(2)<\pi^{-1}(1)}\operatorname{wt}_{a,b}(\pi).
}
\tag{3}
\]
Indeed the recording tableau carries the descent weight, while the insertion tableau has initial shape \((2)\) or \((1,1)\) according to the displayed order of the two smallest values. The number of ways to remove its entries \(n,n-1,\ldots,3\) is precisely the ordinary derivative multiplicity in (1). No additional factorial occurs.

Swapping the values 1 and 2 preserves every descent unless those values occupy consecutive positions. Define the following positive polynomials.

* \(C\) sums the weights of permutations in which 1 precedes 2 and their positions are not consecutive.
* For \(1\le j<a\), \(R_j\) sums the weights of permutations having the consecutive block 12 in positions \(j,j+1\), with the comparison at position \(j\) omitted.
* For \(1\le\ell\le b\), \(S_\ell\) sums the weights of permutations having that block in positions \(n-\ell,n-\ell+1\), again omitting the comparison at its first position.

The comparison omitted in \(R_j\) has weight 1 for 12 and \(h^j\) for 21. The comparison omitted in \(S_\ell\) has weight \(u^\ell\) for 12 and 1 for 21. Comparisons with neighboring values are unchanged, since every other value exceeds both 1 and 2. Thus
\[
\boxed{
(A,B)=C(1,1)
+\sum_{j=1}^{a-1}R_j(1,h^j)
+\sum_{\ell=1}^{b}S_\ell(u^\ell,1).
}
\tag{4}
\]
This is uniform in both arm and leg length.

## Primitive pairing

Write the symmetric bilinear form underlying the second-thermal kernel as
\[
G((x,y),(x',y'))=(1+hu)(xx'+yy')-(h+u)(xy'+yx').
\tag{5}
\]
For \(v_0=(1,1)\), \(v_j=(1,h^j)\), and \(w_\ell=(u^\ell,1)\), its common-vector pairings are
\[
\begin{aligned}
G(v_0,v_0)&=2(1-h)(1-u),\\
G(v_0,v_j)&=(1-h)(1-u)(1+h^j),\\
G(v_0,w_\ell)&=(1-h)(1-u)(1+u^\ell).
\end{aligned}
\tag{6}
\]
The mixed row-column pairing has the exact negative factorization
\[
\boxed{
\frac{G(v_j,w_\ell)}{(1-h)(1-u)}
=-u[\ell-1]_u[j+1]_h-h[j-1]_h[\ell+1]_u.
}
\tag{7}
\]
Here \([0]_v=0\). To verify it, write its numerator as
\[
(u^\ell-u)(1-h^{j+1})+(h^j-h)(1-u^{\ell+1}).
\]
In particular \(G(v_1,w_1)=0\).

The same-type row pairing is positive after a fixed pure denominator:
\[
\frac{G(v_j,v_k)}{(1-h)(1-h^2)(1-u)}\ge_{\rm coeff}0
\qquad(j,k\ge1).
\tag{8}
\]
For a direct proof, its constant term in \(u\) is
\(g_0=1+h^{j+k}-h^{j+1}-h^{k+1}\), and the sum of its two coefficients in \(u\) is
\((1+h)(1-h^j)(1-h^k)\). Hence the left side of (8) equals
\[
\frac{[j+1]_h-h^{k+1}[j-1]_h}{1-h^2}
+\frac{u}{1-u}[j]_h[k]_h.
\tag{9}
\]
The first term has the explicit positive form
\[
\frac{[j+1]_h-h^{k+1}[j-1]_h}{1-h^2}
=\begin{cases}
[j-1]_h[(k+1)/2]_{h^2}
+\dfrac{h^{j-1}+h^j}{1-h^2},&k\text{ odd},\\[6pt]
h[j-1]_h[k/2]_{h^2}
+\dfrac{1+h^j}{1-h^2},&k\text{ even}.
\end{cases}
\]
Exchanging \(h,u\) proves the corresponding column statement.

## Three-generator criterion

Define
\[
\begin{aligned}
R&=\sum_{j=1}^{a-1}[j]_hR_j,\qquad
S=\sum_{\ell=1}^{b}[\ell]_uS_\ell,\\
C_0&=C-h\sum_{j=1}^{a-1}[j-1]_hR_j
-u\sum_{\ell=1}^{b}[\ell-1]_uS_\ell.
\end{aligned}
\tag{10}
\]
The identities
\[
v_j+h[j-1]_hv_0=[j]_hv_1,
\qquad
w_\ell+u[\ell-1]_uv_0=[\ell]_uw_1
\]
turn (4) into
\[
\boxed{(A,B)=C_0(1,1)+R(1,h)+S(u,1).}
\tag{11}
\]
The polynomials \(R,S\) are positive by construction. Positivity of \(C_0\) is the remaining proposed combinatorial inequality; equation (10) does not establish it.

More generally, any expression (11) with positive \(C_0,R,S\), whether or not it uses the particular permutation polynomials in (10), suffices. The quadratic numerator then has the exact decomposition
\[
\boxed{
\begin{aligned}
G((A,B),(A,B))={}&
2(1-h)(1-u)C_0^2\\
&+(1-h^2)(1-hu)R^2
+(1-u^2)(1-hu)S^2\\
&+2(1-h)(1-u)(1+h)C_0R\\
&+2(1-h)(1-u)(1+u)C_0S.
\end{aligned}}
\tag{12}
\]
The row-column term has disappeared exactly, rather than being bounded separately.

**Conditional hook theorem.** Suppose \(a\ge2,b\ge1,n\ge4\) and the vector (1) admits a positive cone expression (11). Then its complete second-thermal endpoint kernel \(\mathcal Q_{(a,1^b)}\) is coefficientwise nonnegative.

To prove this, retain the entire hook denominator
\[
\begin{aligned}
D_{a,b}:={c_\lambda c'_\lambda\over(1-h)(1-u)}
={}&(h;h)_{a-1}(u;u)_b
(1-h^{a-1}u^{b+1})(1-h^au^b)\\
&\times\prod_{i=1}^{a-2}(1-h^iu)
\prod_{j=1}^{b-1}(1-hu^j).
\end{aligned}
\tag{13}
\]
It contains both \(1-h\) and \(1-u\), and it contains \(1-hu\) because \(n\ge4\). Each scalar in (12), divided by (13), is positive. For the row square, cancel \(1-hu\) and \(1-h^2\) if \(a\ge3\); if \(a=2\), cancel \(1-h\) and leave the positive factor \(1+h\). The column square is identical with the variables exchanged. The other terms cancel \((1-h)(1-u)\). Every remaining denominator is a product of \(1-h^iu^j\), so the claim follows.

The exceptional smallest mixed hook \((2,1)\) lacks \(1-hu\) in (13); its complete kernel is already positive by the separate exact decomposition in [the one-source theorem](ward-native-second-thermal-one-source-33.md). Its vector nevertheless has \(C_0=1,R=u,S=h\).

## One-leg certificate

The cone condition holds uniformly for \((a,1)\). For \(a\ge3\), use the notation of [the one-leg hook theorem](ward-native-second-thermal-hook-34.md):
\[
\Gamma_a=\prod_{j=3}^{a-1}[j]_h,\qquad c=1+h,
\qquad A=\Gamma_a(P_a+uQ_a),
\]
\[
B=\Gamma_a\bigl(hP_a+c+u(hQ_a-h^ac)\bigr).
\]
Set
\[
\boxed{
\begin{aligned}
C_0&=\Gamma_ac[a-1]_h=[a-1]_h![a-1]_h,\\
S&=\Gamma_ac h^{a-1}=h^{a-1}[a-1]_h!,\\
R&=\Gamma_a\left(P_a-c[a-1]_h
+u(Q_a-ch^{a-1})\right).
\end{aligned}}
\tag{14}
\]
The last two differences have positive expansions
\[
P_a-c[a-1]_h
=(a-2)+\sum_{j=1}^{a-3}(a-j-2)h^j,
\]
\[
Q_a-ch^{a-1}
=\sum_{j=0}^{a-2}(j+1)h^j+(a-1)h^{a-1}.
\tag{15}
\]
Direct substitution proves (11), so (12)--(13) supply a short positive proof for this entire family. The transpose follows by exchanging the parameters and the two vector entries. For example \((3,1)\) gives
\[
C_0=(1+h)^2,\quad R=1+u+2hu+2h^2u,\quad S=h^2+h^3.
\]
This is an exact unbounded-arm identity, not extrapolation from those values.

## Remaining step

Equations (3)--(13) replace the collection of hook initial-coefficient inequalities by a uniform matching problem for two smallest permutation values. A proof of nonnegativity in (10), or another positive cone expression (11), would prove every mixed hook endpoint kernel. Such a proof is not supplied here. The hook basis theorem itself must not be treated as an automatically equivariant decomposition under the transposition; the requisite matching or filtration still needs construction.

The companion [two-leg cone theorem](ward-native-two-leg-positive-cone-35.md) constructs a different explicit positive gauge in (11) for every \((a,1,1)\). Together with conjugation, the completed endpoint region is now every hook \((a,1^b)\) with \(\min(a-1,b)\le2\). This construction does not assert positivity of the specific permutation expression (10) for general hooks.

The same three-generator form also proves the nonhook family \((a,2)\) in [the two-row cone theorem](ward-native-second-thermal-two-row-cone-35.md), where its full denominator is checked separately. Combining that family with the two-leg theorem covers every endpoint of size five and establishes \([q^2]\mathcal F_{N,3}\ge0\) at every rank, jointly in all remaining degrees. The size-six endpoint \((3,2,1)\) is still unresolved.

The separate [arbitrary-hook terminal theorem](ward-native-arbitrary-hook-terminal-35.md) proves all sufficiently high extracted coefficients uniformly in both arm and leg length. Its result and the present exact cone reduction are complementary. Neither establishes arbitrary-endpoint or all-source second-thermal positivity at unrestricted rank.
