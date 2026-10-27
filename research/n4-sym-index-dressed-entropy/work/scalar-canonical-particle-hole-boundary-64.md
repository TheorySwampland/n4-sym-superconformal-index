# Canonical particle–hole transform and the chemical boundary

Date: 2026-10-27. Batch 64. Complementing the finite source head gives an exact transform of the complete canonical scalar bath. Its head occupancy is bounded below by \(L-N\), whereas an ordinary rank-\(r\) canonical bath bounds that occupancy above by \(r\). This is a concrete obstruction to replacing the transformed functional by canonical ranks near \(N\) when \(L\asymp N^2\).

There are two further statements about the actual physical packet. Its Euler-dressed canonical trace has no simple reciprocity with any single ordinary rank after scalar inversion, already at the first original source coefficient. More substantially, the original coefficient \([u^D]\) has a genuine chemical pole at head level \(D-1\), after the complete signed packet and grand vacuum have both been assembled. Thus the macroscopic chemical boundary is not an artifact of bounding arbitrary occupation operators.

These are exact structural results and limitations of the particle–hole route. They give no lower entropy bound, no scalar capture, and no impossibility theorem for additional identities involving the physical source.

## Physical dressing and canonical trace

Keep the original variables and involution
\[
q=xuv/p,\qquad
g=(1-x)h,\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad
\mathscr T(x,u,v,p,q)=(x^{-1},p,q,u,v).
\tag{1}
\]
Let \(H=b+c+d\) for \(x^a u^b v^c p^d\), and work through \(H\le K\le L\), with \(L\ge N\). Write
\[
\mathcal U=(u;u)_\infty(v;v)_\infty,
\qquad
\widehat A_S=\mathcal U\sum_\nu r_\nu(S)h_\nu,
\qquad
\widehat A_S=\mathscr T\widehat A_{S^c}.
\tag{2}
\]
The last identity and the original-variable meaning of the source prefix are proved in the [physical duality note](scalar-physical-particle-hole-duality-63.md). The dressing and its inverse have subquadratic prefix cost at \(K=O(N^2)\), but they do not by themselves preserve a specified small charge window.

For \(E_j=j(j-1)/2\), define the dressed original numerator
\[
B_N=\mathcal U\operatorname{PE}[g]\mathscr P_N
=\Phi_{N,L}(\widehat A;x).
\tag{3}
\]
The exact scalar bath from the [finite-head transfer](scalar-dense-assembly-finite-head-transfer-61.md) is
\[
\Phi_{N,L}(a;x)
=\sum_{\substack{S\subseteq[0,L)\\|S|\le N}}
a_S\,x^{\sum S+L(N-|S|)+E_{N-|S|}-E_N}
\frac{(x;x)_N}{(x;x)_{N-|S|}}.
\tag{4}
\]
Here \(\sum S\) denotes the sum of the occupied integers. Equation (4) is a scalar polynomial for every head array independent of the tail; its derivation does not discard tail particles.

## Exact complementary scalar weight

Set
\[
y=x^{-1},\qquad n'=L-N,\qquad T=S^c,
\qquad k=|T|-n'=N-|S|.
\]
Complementing (4) and applying (2) gives
\[
\boxed{
B_N=(x;x)_N x^{E_L-E_N}
\sum_{\substack{T\subseteq[0,L)\\|T|\ge L-N}}
\frac{(-1)^k x^{(L-1)k}\,y^{\sum T}}{(y;y)_k}
\,\widehat A_T(\mathscr T\mathbf f),
\qquad k=|T|-(L-N).
}
\tag{5}
\]
Indeed, the original tail factor transforms by
\[
\frac{x^{Lk+E_k}}{(x;x)_k}
=\frac{(-1)^k x^{(L-1)k}}{(y;y)_k}.
\tag{6}
\]
No infinite tail product at \(|y|>1\) has been introduced. The sum in (5) is finite, and its apparently rational scalar factors are the transformed versions of the original polynomial weights in (4).

The transformed count \(k\) increases with complementary head occupancy. In an ordinary rank-\(r\) canonical functional \(\Phi_{r,L}(a;y)\), the tail count is instead \(r-|T|\), and only \(|T|\le r\) occurs. Thus (5) is not an ordinary canonical bath with a renamed rank.

This difference gives an exact functional obstruction. Suppose a linear combination
\[
\sum_{r=0}^{R}c_r(x)\Phi_{r,L}(a;y)
\tag{7}
\]
were to reproduce the complementary functional in (5) for every diagonal head array \(a\). If \(R<L-N\), the two sides have disjoint occupancy support. More strongly, take \(a_T\) supported only on the full head \(T=[0,L)\). Every term of (7) vanishes when \(R<L\), while the complementary weight is exactly
\[
x^{NL}\ne0.
\tag{8}
\]
Consequently any such universal canonical representation must reach rank at least \(L\). When \(L\asymp N^2\), it cannot use only ranks \(N+o(N^2)\). The coefficients \(c_r\) may be arbitrary scalar functions; the support obstruction is unchanged.

The universal qualifier matters. This argument does not rule out extra relations among the particular physical arrays \(\widehat A_T\), or source-dependent operations which create new head support.

## No simple reciprocity for the actual canonical packet

Even the actual complete physical trace fails a direct single-rank reciprocal identity. At degree one, with \(n_0(S)\) the occupation of level zero,
\[
[u]\widehat A_S=n_0(S)-1,
\qquad
[p]\widehat A_S=-n_0(S).
\tag{9}
\]
The normalized canonical occupation is \(\Phi_{N,L}(n_0;x)=1-x^N\). Hence
\[
[u]B_N=-x^N,
\qquad
[p]B_N=x^N-1,
\qquad
\left.B_N\right|_{H=0}=1.
\tag{10}
\]
If an identity \(B_N=c(x)\,\mathscr T B_r\) held with a source-independent scalar normalization, its degree-zero term would force \(c(x)=1\). Since \(\mathscr T\) exchanges \(p\) with \(u\), its \(u\)-coefficient would then require
\[
-x^N=x^{-r}-1.
\tag{11}
\]
For \(N\ge1\), this is impossible as a Laurent identity for any nonnegative integer \(r\). Thus even allowing a large rank change does not turn the dressed full canonical trace into a single ordinary reciprocal trace. A new source-dependent factor could change (11), so this is not an obstruction to every more elaborate transformation.

## Exact rank-tail convolution after grand normalization

The [grand canonical companion](scalar-grandcanonical-particle-hole-64.md) defines
\[
\mathcal H_L(z;\mathbf f)
=\sum_{S\subseteq[0,L)}z^{|S|}x^{\sum S}\widehat A_S,
\qquad
V_L(z;x)=\prod_{j=0}^{L-1}(1+zx^j),
\qquad
\mathcal F_L=\mathcal H_L/V_L,
\tag{12}
\]
and proves the exact finite rational identity
\[
\mathcal F_L(z;\mathbf f)
=\mathcal F_L(z^{-1};\mathscr T\mathbf f).
\tag{13}
\]
In the original interior domain \(0<|x|<1\), put
\[
V_\infty(z;x)=\prod_{j\ge0}(1+zx^j)
=\sum_{n\ge0}v_n(x)z^n,
\qquad
v_n(x)=\frac{x^{E_n}}{(x;x)_n},
\]
\[
d_j(\mathscr T\mathbf f)
=[w^j]\mathcal F_L(w;\mathscr T\mathbf f).
\tag{14}
\]
The original rank projection of \(V_\infty\mathcal F_L\), after (13), is the exact infinite convolution
\[
\boxed{
B_N(\mathbf f)
=\frac1{v_N(x)}
\sum_{j\ge0}v_{N+j}(x)\,d_j(\mathscr T\mathbf f).
}
\tag{15}
\]
To justify it coefficientwise in the source prefix, take the chemical contour at radius \(\varrho>|x|^{-(L-1)}\). The Taylor series of the transformed finite rational \(\mathcal F_L(w;\mathscr T\mathbf f)\) converges at \(w=z^{-1}\) on that contour. The factor \(V_\infty\) is entire, and it cancels the head denominator in the original product. Thus the contour may be enlarged without crossing a pole of the complete grand trace. Multiplication of the two absolutely convergent series then gives (15). Equivalently, the quadratic decay of \(v_{N+j}\) dominates the finite exponential growth of the rational Taylor coefficients \(d_j\).

The coefficients \(d_j\) belong to a vacuum-normalized finite head. They are not the original rank-\(j\) physical index at \(x^{-1}\). Formula (15) explicitly displays the rank convolution that remains after the grand particle–hole prefactor has canceled.

## A genuine physical pole at macroscopic head degree

The original face obtained by taking \(v=0\) and then \(p=0\) has \(q=0\) and \(h=u\). It is a legitimate coefficientwise restriction of the original expansion. The consistent monomial identity from [batch 62](scalar-gaussian-frobenius-boundary-62.md) gives
\[
\sum_\nu r_\nu(S)u^{D(\nu)}
=\frac1{(u;u)_{\rho(S)}},
\qquad
\rho(S)=\min\{j\ge0:j\notin S\}.
\tag{16}
\]
It includes every Adams mode, not just the first one. The complete dressed packet on this face is therefore
\[
\widehat A_S(u)=\frac{(u;u)_\infty}{(u;u)_{\rho(S)}}
=\prod_{m>\rho(S)}(1-u^m).
\tag{17}
\]
For \(1\le D\le L\), its coefficient of \(u^D\) is zero at \(\rho\ge D\), is \(-1\) at \(\rho=D-1\), and depends only on the first \(D\) occupations. Expanding a function of the initial occupied run in its successive indicators consequently gives
\[
[u^D]\widehat A_S
=\prod_{i=0}^{D-1}n_i(S)
+\text{a function of }n_0(S),\ldots,n_{D-2}(S).
\tag{18}
\]
The coefficient of the displayed product is exactly one.

Under the grand vacuum, occupations are algebraically independent Bernoulli variables with weights \(zx^i/(1+zx^i)\). Applying (18) to (12) yields
\[
[u^D]\mathcal F_L(z;\mathbf f)
=\prod_{i=0}^{D-1}\frac{zx^i}{1+zx^i}
+R_{D-1}(z;x),
\tag{19}
\]
where every pole of \(R_{D-1}\) lies among \(-x^{-i}\) with \(0\le i\le D-2\). Thus the actual coefficient has a nonremovable simple pole at
\[
z=-x^{-(D-1)}.
\]
Its exact principal part is
\[
\boxed{
[u^D]\mathcal F_L(z;\mathbf f)
=-\frac1{(x;x)_{D-1}(1+zx^{D-1})}
+\text{a function regular at }z=-x^{-(D-1)}.
}
\tag{20}
\]
For example, at this pole each preceding occupation weight equals \(1/(1-x^{D-1-i})\), giving precisely the product in (20). For \(0<|x|<1\), these pole locations are distinct.

Equation (20) is an obstruction for an actual original source coefficient. Any head of length \(J<D\), with chemical-independent diagonal source coefficients and only its usual vacuum denominator, has poles only at \(-x^{-i}\) for \(i<J\). It cannot reproduce (20). At \(D\asymp N^2\), grand vacuum division therefore does not reduce the necessary chemical head to \(O(N)\). A transformation which adds the missing poles explicitly is outside this excluded form.

No coefficient lower bound follows from this pole. The final canonical projection can cancel large terms in (15), and the one-monomial face itself is not the full mixed physical source.

## Finite-cutoff scope

The companion note also proves that a finite whole-level cutoff \(M\ge L\) has exact rank reflection \(N\mapsto M-N\). Rank preservation would require \(M=2N\), incompatible with a localized head of macroscopic length.

There is a separate original-coefficient obstruction even at transverse degree zero. With the original scalar normalization, the finite-cutoff vacuum is
\[
\prod_{j=M-N+1}^{M}(1-x^j),
\tag{21}
\]
whereas the original vacuum is one. Its first spurious scalar coefficient is \(-1\) at degree \(M-N+1\). Agreement on a scalar prefix through \(A\) therefore requires \(M-N+1>A\). For a quadratic scalar window, this condition alone forces a macroscopic cutoff and hence a macroscopic complementary rank.

The results isolate three exact issues: the excess-hole scalar weight in (5), the chemical rank convolution in (15), and the physical moving pole in (20). None is removed by a chemical-fugacity choice while preserving the original fixed-rank coefficient extraction. Further signed cancellations or source identities are still possible and would have to address these explicit formulas.
