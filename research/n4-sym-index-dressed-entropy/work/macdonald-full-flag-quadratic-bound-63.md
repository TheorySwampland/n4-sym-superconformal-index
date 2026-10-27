# Full marked flag quadratic bound

Date: 2026-10-27. Batch 63, from `8597c34`. On the terminating slice \(u=p^2\), with \(x=p t_{\mathrm{orig}}\) in the original source coordinates, the complete inherited marked current has a finite quadratic coefficient envelope in the prescribed quadratic nome and \(z\)-source windows, through its whole principal part and a linear regular normal jet. Every ordered charged flag is included, with the original bounded polynomial filter and the single full-rank special-unitary scalar. The estimate is uniform in block count and block sizes, including a macroscopic block accompanied by many small blocks. It does not yet estimate coefficients in independent \(u\).

The [entry](../ENTRY.md) was read in full afresh, and the style-markdown skill is used. The proof combines the exact [batch-62 marked assembly](macdonald-marked-boundary-assembly-62.md) with two new estimates: the [mass-weighted charged jet](macdonald-mass-weighted-flag-bound-63.md) and the [inherited Pfaffian matching jet](macdonald-inherited-matching-jet-63.md). It is an analytic derivation with no numerical calculation, old rerun, independent review, report edit, or commit.

## Physical statement

Let \(N=2m\), fix \(L>0\), and assume

\[
\deg f\le K\le LN^2,\qquad
\sup_{0\le t\le N^2}|f(t)|\le1,\qquad
P,D\le LN^2,\qquad J\le LN.
\tag{1}
\]

Use the normal coordinate and entire \(z\)-source on this terminating slice,

\[
x=-\sqrt{1-h},\qquad X_N=p_1(U)p_{-1}(U),
\qquad F^G=f(X_N)\mathcal S^G,
\tag{2}
\]

\[
\mathcal S^G
=\exp\!\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G\right),
\qquad
\delta_n=\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}{1-(xz)^n},
\tag{3}
\]

where \(\chi_n^U=p_np_{-n}\) and \(\chi_n^{SU}=p_np_{-n}-1\). The displayed three-variable source has already imposed \(u=p^2\); retaining every \(z\) coefficient does not restore independent \(u\). Write

\[
\mathscr I_N^G[f]
=\mathfrak c_N^G\mathcal I_N[F^G](x,x/p),
\tag{4}
\]

\[
\mathfrak c_N^U=(-p)^{N^2},\qquad
\mathfrak c_N^{SU}=(-p)^{N^2-1}
\frac{(1+\sqrt{1-h})(p+\sqrt{1-h})}{p-1}.
\tag{5}
\]

Here \(\mathcal I_N\) is the completed defining-chamber period on this slice followed by its inherited rational continuation. There is a constant \(C_L\), independent of \(N\), the permitted filter, and the window parameters, such that

\[
\boxed{
\sum_{b=-m}^{J}\sum_{d=0}^{D}\sum_{|\nu|\le P}
\left|[h^bp^\nu z^d]\mathscr I_N^G[f]\right|
\le \exp(C_LN^2),\qquad G=U,SU.
}
\tag{6}
\]

The same estimate holds after the original scalar-residue contraction with \(|Q_s|\le LN^2\): its weights \((Q_s/2+1)_{j-1}/(j-1)!\) and common factor \(-(-1)^{Q_s}p^{Q_s}/2\) add only \(O_L(N\log(N+2))\) to the logarithmic cost and an \(O_L(N^2)\) nome translation.

Equation (6) proves a finite upper envelope. It gives neither a sharp value of \(C_L\), a limiting rate, a matching lower bound, nor the proposed entropy formula.

## Exact completed assembly

For an ordered composition \(\boldsymbol n=(n_1,\ldots,n_k)\) of \(N\), put \(M_{\boldsymbol n}=\sum_an_a^2\). The exact formula is

\[
\begin{aligned}
\mathscr I_N^G[f]
={}&\mathfrak c_N^G\sum_{k=1}^{N}(-1)^k
\sum_{\substack{n_1+\cdots+n_k=N\\n_a\ge1}}
x^{-N^2-M_{\boldsymbol n}}\\
&\times\left(\bigotimes_{a=1}^k\mathcal H_{n_a,x^{-1}}\right)
\left[
\operatorname{Jet}_{\boldsymbol n}F^G
\prod_a\frac{D_p(V_{B_a})}{D_{p/x}(V_{B_a})}
\right].
\end{aligned}
\tag{7}
\]

The charged jet acts on the whole original insertion on \(u=p^2\). Every reciprocal block uses its own inherited continuation, with insertion coefficients held fixed. The scalar in (5) is applied to the complete rank-\(N\) sum once, rather than separately to its blocks. Thus the exact identity retains the entire \(z\)-source on the slice, the polynomial filter, and the special-unitary quotient.

At source degree at most \(D\), the original gauge bandwidth is \(B_0=K+D\). A flag has total cross Taylor degree at most \((k-1)B_0\). Consequently the physical nome window in (6) uses only positive block-input degree through

\[
Q_k=P+N^2+D+(k-1)B_0+3=O_L(N^3).
\tag{8}
\]

This finite range is a coefficient consequence of the completed identity, not a restriction of its original input-size sum. Its possible cubic size is retained throughout the proof.

## Complete charged jet

Let \(\|\cdot\|_1\) denote the coefficient norm in all gauge and physical nome letters, also summed over the finite source window. The original filter and entire slice source satisfy, on the common inverse-polynomial normal circle,

\[
\|F^G_{\le D}\|_1
\le\exp\!\left(C_LN\log(N+2)+CN\sqrt{D+1}\right).
\tag{9}
\]

For every composition, the mass-weighted estimate proves

\[
\boxed{
\|\operatorname{Jet}_{\boldsymbol n}F^G_{\le D}\|_1
\le e^{B_0+8N^2}\|F^G_{\le D}\|_1.
}
\tag{10}
\]

Its scale positions are the midpoints of consecutive intervals of lengths \(n_a/N\) in \([0,1]\). The selected charge flow has weighted degree at most \(B_0\). Convexity then bounds the complete cross generating function by an integrable kernel on that unit interval. This proves (10) uniformly in \(k\), without evaluating the filter at a hierarchy of radii whose span grows with \(k\).

Choose, for example,

\[
\rho=\frac{c_L}
{\bigl(N^2+P+D+K+J+N(B_0+1)+2\bigr)^3}.
\tag{11}
\]

Equations (9)--(10) give \(\exp(C_LN^2)\) for the full charged insertion on \(|h|=\rho\). Its Taylor coefficients through any joint order \(O_L(N)\) have the same quadratic cost, since Cauchy extraction adds only \(O_L(N\log(N+2))\). The remaining gauge bandwidth after the jet is polynomial in \(N\).

## Signed reciprocal block

Set \(t=x^{-1}\) and \(a=1+t\). For one block of size \(n\), the reciprocal density has the exact fixed-color Pfaffian factorization

\[
\frac{\Delta_nD_p}{D_tD_{pt}}
=(-1)^{n(n-1)/2}2^{-n}
\operatorname{Pf}\!\left[\frac{Z_i-Z_j}{Z_i+Z_j}\right]
\frac{D_{-1}}{D_t}\frac{D_{-p}}{D_{pt}},
\qquad Z=(U,pU).
\tag{12}
\]

After identifying the two copies of each gauge label, the zero-color edges of a Pfaffian matching are paths and even cycles. There are at most \(n\) such edges and at most \(n/2\) cycles. Crucially, the entire zero-color regulator \(D_{-1}/D_t\) is retained.

For a finite Laurent monomial insertion, its product with the zero-color matching factors and \(D_{-1}\) is a Laurent polynomial: every apparent fixed antipodal denominator cancels. Its defining-side period over \(D_t\) is rational. A universal common denominator is

\[
\prod_{\ell=1}^{n}(1-t^\ell)^{n^2-n+1}.
\tag{13}
\]

The numerator degree is polynomial in \(n\) and the insertion bandwidth. One way to see this is to triangulate the homogenized affine nonnegative-flow polyhedron. Its vertex flows are integral and acyclic; its recession rays are simple directed cycles of lengths at most \(n\). Every height-one cell has a bounded remainder and at most \(n^2-n+1\) cycle denominators. The number of cells does not enter the rational degree bound.

On the defining radial side \(t=-r\), \(r<1\), the complete matching regulator has bound

\[
|R(-r)|
\le\exp(Cn^2(1-r)+Cn)
(1-r)^{-c}\left(\log\frac2{1-r}\right)^n,
\tag{14}
\]

where \(c\) is its number of zero-color cycles. Rationality and (14) force the inherited pole order at \(t=-1\) to be at most \(c\). This argument uses the reciprocal period's own convergent chamber; it does not replace the original physical continuation by a fresh outside torus.

For quantitative complex normal jets, multiply \(R\) by \((1+t)^{c+1}\). The radial logarithm is then bounded at the endpoint. Clear (13), cancel its wall factors, and normalize the remaining denominator to equal one at \(t=-1\). Its other roots have distance at least \(2/n\), and its degree is \(O(n^4)\), so it and its inverse are uniformly bounded on an inverse-polynomial normal disk. The ordinary polynomial Markov inequality on a real interval in that disk, followed by Cauchy extraction of the inverse denominator, bounds every required inherited jet. Across all blocks, with polynomial gauge bandwidth and total normal order \(O_L(N)\), the logarithmic cost is \(O_L(N^2)\). The detailed coefficient bound is equation (11) of the [matching jet proof](macdonald-inherited-matching-jet-63.md).

This step supplies both the inherited pole order and its quantitative complex normal coefficients. A real radial estimate alone would not supply the latter.

## Only a linear colored defect

The colored correction in (12) has an exact normal expansion:

\[
\frac{D_{-p}}{D_{pt}}
=\prod_{i,j}\left(1-a\frac{pU_i/U_j}{1+pU_i/U_j}\right)^{-1}.
\tag{15}
\]

Across all blocks, let \(M=\sum_an_a^2\). Its coefficient of order \(a^j\) has coefficientwise absolute majorant

\[
\binom{M+j-1}{j}\left(\frac p{1-p}\right)^j.
\tag{16}
\]

The fixed Pfaffian matching has at most \(N\) colored edges altogether. Through positive nome degree \(Q_k\), the full colored coefficient norm at order \(j\) is therefore at most

\[
2^N\binom{M+j-1}{j}\binom{Q_k+N+j}{N+j}.
\tag{17}
\]

For each such coefficient, the zero-color operator has inherited normal pole at most \(c=\sum_ac_a\le m\), independently of the additional gauge bandwidth. Thus only

\[
0\le j\le J+c\le J+m=O_L(N)
\tag{18}
\]

can contribute to the requested whole normal packet. If the analytic charged insertion contributes normal order \(l\), the sharper joint condition is \(j+l\le J+c\). No independent linear jet budget is assigned to each factor or block.

Since \(M\le N^2\) and \(Q_k=O_L(N^3)\), the logarithm of (17), summed over (18), is \(O_L(N\log(N+2))\). The finite positive-nome coefficients increase the gauge bandwidth by at most \(Q_k\), which is still polynomial and hence within the inherited jet estimate above. The coordinate change \(h=1-t^{-2}=-2a+O(a^2)\) and the prefactor \(x^{-N^2-M}\) also cost only \(\exp(O_L(N\log(N+2)))\) through the joint window.

The dense block binomial \(\binom{Q_k+M}{M}\) from batch 62 has therefore been replaced by (17) with a linear effective denominator count. This is where the exact signed Pfaffian numerator removes the remaining logarithmic loss.

## All compositions

Combining (10), the inherited zero-color jet estimate, and (17)--(18) gives, for every ordered composition without restriction,

\[
\boxed{
\sum_{b=-m}^{J}\sum_{d=0}^{D}\sum_{|\nu|\le P}
|[h^bp^\nu z^d]\mathscr T_{\boldsymbol n}^G[f]|
\le\exp(C_LN^2).
}
\tag{19}
\]

The Pfaffian matching count has logarithm \(O(N\log(N+2))\), even before exploiting the block factorial normalization. There are \(2^{N-1}\) ordered compositions. Summing these complete terms in the exact identity (7), and applying the single scalar (5), proves (6). The special-unitary geometric factor adds only a polynomial count in the already retained nome window.

The [singleton valuation calculation](macdonald-singleton-resolvent-valuation-63.md) shows that cubic negative-nome support may survive the complete signed assembly even for an allowed bounded filter. The present proof does not remove that support. It controls the compensating positive-degree block coefficients throughout the actual range (8).

The batch-62 \(O_L(N^2\log N)\) estimate is thus improved to \(O_L(N^2)\) for the complete marked packet on \(u=p^2\), with its entire \(z\)-source. Extending the estimate to the original independent-\(u\) source problem remains open. Even on the slice, a sharp quadratic constant and the cancellations or lower bounds needed for the proposed entropy comparison remain undetermined. A finite quadratic upper envelope alone does not settle those questions.
