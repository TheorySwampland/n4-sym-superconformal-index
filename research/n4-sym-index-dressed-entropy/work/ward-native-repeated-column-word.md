# Exponential cost of a repeated native column word

Date: 2026-10-23. A complete legal creation word can retain a positive quantum-dilogarithmic cost under arbitrarily many repetitions. For a block partition and a determinant-shift word, the joint coefficient norm requires a per-source leading constant at least

\[
\frac{7\zeta(3)}{2\pi}=1.3391930861\ldots.
\]

Thus a polynomial-gap bound for every individual complete word is false, even after allowing any finite prefactor depending on the fixed rank and radii. This constant is strictly below the threshold \(\pi^2/2\), so a sufficiently sharp word bound remains possible. Cancellation in the complete legal-word sum and the signed thermal packet is untouched. The derivation awaits independent review.

## Complete legal word

Use the balanced native edge and the factor

\[
F(a,d)=\frac{(1-h^au^{d-1})(1-h^{a-1}u^{d+1})}
{(1-h^au^d)(1-h^{a-1}u^d)}
\]

from [the creation shuffle](ward-native-creation-shuffle.md). Fix integers \(K,L\ge1\), put \(N=KL\), and take the partition whose \(K\) consecutive row blocks have height \(L\) and lengths

\[
K-1,K-2,\ldots,1,0
\]

from top to bottom. The selected word adds one box to every row. It completes the bottom block first, then the block immediately above it, and so forth. Inside a block it adds from top to bottom.

Every addition is legal: before a block of length \(b\) is increased, the block above it has length \(b+1\); the additions inside the active block respect its row order. The endpoint is \(\nu+(1^N)\). The same word can immediately be repeated, since all row gaps have returned to their initial values. After \(T\) repetitions the endpoint is \(\nu+(T^N)\) and the source degree is \(r=TN\).

For a row pair of distance \(d\) and initial gap \(a\), its two balanced square-root factors multiply to \(F(a,d)\) if the lower row is added first, and to \(F(a+1,d)\) if the upper row is added first. This follows directly from the balanced edge formula: the first addition shifts the gap by one before the second factor occurs. Consequently the weight of a complete determinant shift equals the corresponding ordinary path weight. The analytic square roots introduce no extra endpoint factor.

Rows in the same block contribute

\[
G_L=\prod_{d=1}^{L-1}F(1,d)^{L-d}
=\left(\frac{1-h}{1-u}\right)^L\frac{(u;u)_L}{(h;u)_L}.
\tag{1}
\]

For blocks separated by \(g\ge1\) block steps, the row distance runs from \((g-1)L+1\) to \((g+1)L-1\), with multiplicity \(L-|d-gL|\). Define

\[
C_g^-=
\prod_{d=(g-1)L+1}^{(g+1)L-1}
F(g,d)^{L-|d-gL|},
\qquad
C_g^+=
\prod_{d=(g-1)L+1}^{(g+1)L-1}
F(g+1,d)^{L-|d-gL|}.
\tag{2}
\]

The superscripts mean lower-block-first and upper-block-first, respectively. There are \(K-g\) block pairs at separation \(g\). Hence the exact selected balanced word weight is

\[
\boxed{
\mathcal W_{K,L}=G_L^K\prod_{g=1}^{K-1}(C_g^-)^{K-g}.
}
\tag{3}
\]

All factors are regular on the strict native bidisk. The weight of \(T\) repetitions is exactly \(\mathcal W_{K,L}^{\,T}\), since the balanced edge depends only on row gaps.

## Fused block calculation

Set

\[
Q_a(d)=\frac{1-h^{a-1}u^d}{1-h^au^{d-1}},
\qquad F(a,d)=\frac{Q_a(d+1)}{Q_a(d)}.
\]

Summation by parts in the triangular multiplicity of (2) gives

\[
C_g^-=
\frac{\prod_{d=gL+1}^{(g+1)L}Q_g(d)}
{\prod_{d=(g-1)L+1}^{gL}Q_g(d)}.
\tag{4}
\]

Every logarithm below is the analytic logarithm with value zero at \((h,u)=(0,0)\). Expanding the logarithms in (4) and summing each finite geometric progression gives

\[
\boxed{
\log C_g^-=\sum_{n\ge1}D_n y^{n(g-1)},
\qquad
\log C_g^+=\sum_{n\ge1}h^nD_n y^{n(g-1)},
}
\tag{5}
\]

where

\[
y=hu^L,
\qquad
D_n=\frac{(u^n-h^n)(1-u^{nL})^2}{n(1-u^n)}.
\tag{6}
\]

For example, the coefficient before summing in \(d\) is

\[
\log Q_g(d)
=\sum_{n\ge1}\frac{h^{n(g-1)}u^{n(d-1)}(h^n-u^n)}n.
\]

The upper interval minus the lower interval contributes
\(-u^{n(g-1)L}(1-u^{nL})^2/(1-u^n)\), fixing the sign in (5).

Using

\[
\sum_{g=1}^{K-1}(K-g)z^{g-1}
=\frac K{1-z}-\frac{1-z^K}{(1-z)^2},
\]

equation (3) becomes the exact expression

\[
\frac{\log\mathcal W_{K,L}}{KL}
=\frac{\log G_L}{L}
+\frac1L\sum_{n\ge1}D_n
\left[\frac1{1-y^n}
-\frac{1-y^{nK}}{K(1-y^n)^2}\right].
\tag{7}
\]

## Anisotropic limit

Take the prescribed type of corner

\[
H=e^{-\beta},\qquad U=e^{-\delta},\qquad
\beta=\frac c\theta,\qquad
\delta=\frac12\theta^{-\kappa},
\qquad c>0,\quad\kappa>1.
\]

Choose

\[
L=\left\lfloor\sqrt{\frac\beta\delta}\right\rfloor,
\qquad
K=\left\lceil\beta^{-1}\log(1/\beta)\right\rceil,
\qquad
h=-H,\qquad
u=U\exp\left(\frac{i(\pi-\beta)}L\right).
\tag{8}
\]

Thus \(L\to\infty\), \(L\delta=o(\beta)\), \(K\beta\to\infty\), and, with \(s=\beta+L\delta\),

\[
y=e^{-s-i\beta},\qquad s/\beta\to1.
\]

For each fixed positive integer \(n\), equations (6) and (8) give

\[
\frac{D_n}{L}\longrightarrow
\begin{cases}
\dfrac{8i}{\pi n^2},&n\text{ odd},\\[4pt]
0,&n\text{ even},
\end{cases}
\qquad
\frac\beta{1-y^n}\longrightarrow\frac1{n(1+i)}.
\tag{9}
\]

Here \(u^{nL}\to(-1)^n\), \(h^n\to(-1)^n\), and \(L(1-u^n)\to-i\pi n\). In particular, the real part of the product of the two limits in (9) is \(4/(\pi n^3)\) for odd \(n\).

For completeness, the series limit is controlled without an interchange across a small-denominator resonance. The finite geometric identity implies

\[
\frac{|D_n|}{L}
\le\frac{2(U^n+H^n)}n.
\tag{10}
\]

For \(n\beta\le1\), use \(|1-y^n|\ge1-e^{-sn}\) to dominate
\(\beta|D_n|/(L|1-y^n|)\) by a constant times \(n^{-2}\). For \(n\beta>1\), the total bound from (10) is

\[
O\left(\beta\sum_{n>1/\beta}\frac{U^n+H^n}{n}\right)
=O\bigl(\beta\log(\beta/\delta)+\beta\bigr)=o(1).
\tag{11}
\]

This proves convergence of the main series in (7). The correction containing \(1-y^{nK}\) is bounded, in the same two ranges, by

\[
O\left(\frac1{K\beta}\right)
+O\left(\frac\beta K\log(\beta/\delta)+\frac\beta K\right)=o(1)
\tag{12}
\]

after multiplying by \(\beta\). Finally, (1) and the inequalities
\(|1-u^d|\ge1-U\), \(|1-hu^{d-1}|\ge1-H\) imply

\[
\frac\beta L\left|\log|G_L|\right|
=O\bigl(\beta\log(1/\delta)+\beta\log(1/\beta)\bigr)=o(1).
\tag{13}
\]

Taking real parts in (7), and using
\(\sum_{n\text{ odd}}n^{-3}=7\zeta(3)/8\), proves

\[
\boxed{
\frac\beta N\log|\mathcal W_{K,L}(h,u)|
\longrightarrow\frac4\pi\sum_{n\text{ odd}}\frac1{n^3}
=\frac{7\zeta(3)}{2\pi}.
}
\tag{14}
\]

The rank in this construction is only
\(N=O(\theta^{(\kappa+1)/2}\log\theta)\). The evaluation lies on the same physical torus as the native sharpness example: if \((h,u)=(t_{\rm orig}u_{\rm orig}w,t_{\rm orig})\), take \(t_{\rm orig}=u\), \(u_{\rm orig}=U\), and \(w=h/(uU)\). Their moduli are \(U,U,e^{2\delta-\beta}\).

## Consequence for a word majorant

Fix \(\theta\), and therefore fix \(H,U,K,L,N\), before sending the repetition number \(T\) to infinity. Evaluation on the parameter torus is bounded by the joint coefficient norm, so

\[
\|\mathcal W_{K,L}^{\,T}\|_{H,U}
\ge|\mathcal W_{K,L}(h,u)|^T.
\tag{15}
\]

Suppose every complete legal word of source degree \(r\) had a bound

\[
\|\operatorname{wt}(\sigma)\|_{H,U}
\le A_{\theta,N}B_\theta^r,
\tag{16}
\]

where \(A_{\theta,N}<\infty\) may depend arbitrarily on the fixed rank and radii but is independent of \(r\) and the endpoints. Apply (16) to the repeated word, set \(r=TN\), and let \(T\to\infty\). Then

\[
B_\theta\ge|\mathcal W_{K,L}(h,u)|^{1/N},
\qquad
\liminf_{\theta\to\infty}\beta\log B_\theta
\ge\frac{7\zeta(3)}{2\pi}.
\tag{17}
\]

Thus no \(\log B_\theta=O(\log\theta)\) estimate of this form is possible. An additional factor \(N^{ar}\), for fixed \(a\), does not change the leading conclusion, since \(\beta\log N\to0\) along (8). A common rank prefactor cannot absorb an amplification that repeats at the same fixed rank for arbitrarily large source degree.

The same conclusion applies to an individual row-normalized inversion product in the exact shuffle. The canonical row coefficient satisfies \(\|C_{\lambda\nu}\|\le\Lambda_+^{2N}\), independently of the endpoint and source degree. Dividing the selected word by that coefficient therefore changes (15) by at most this fixed-rank factor when evaluated on the torus. The column normalization from [the global column formula](ward-native-global-column-normalization.md) additionally costs only a polynomial gap factor per source box, which also does not remove the positive leading constant in (17).

## Scope of the obstruction

The constant in (14) is below \(\pi^2/2\). It therefore does not rule out the sufficient strict source bound proposed in the creation-shuffle note.

There is also a useful limitation within this particular block family. Any permutation of the \(K\) whole-block additions is legal, and (5) gives either \(D_n\) or \(h^nD_n\) for each block pair. At the evaluation (8), bounding their logarithmic contributions by absolute values and summing the geometric tail yields

\[
\limsup_{\theta\to\infty}
\sup_{\text{block permutation}}
\frac\beta N\log|\operatorname{wt}(\sigma)|
\le\frac8\pi\sum_{n\text{ odd}}\frac1{n^3}
=\frac{7\zeta(3)}\pi<\frac{\pi^2}2.
\tag{18}
\]

The justification uses the same tail bounds (10)–(11), now with
\(\beta/(1-|y|^n)\to1/n\); the within-block term remains negligible by (13). Equation (18) is only a pointwise bound on this specified parameter sequence and block family, not a coefficient-norm upper bound on general legal words.

Neither (14) nor (17) is a lower bound on a complete creation coefficient: that coefficient sums many legal words before taking a norm. Still less is it a lower bound on the paired thermal packet, which also sums endpoints and bath partitions. The present result identifies a persistent cost that an individual-word method must pay, while leaving amortized strict-constant estimates and the complete signed source available.
