# Growing odd-chain core bound

Batch 63, starting from `8597c34`. On the terminating slice \(u=p^2\), the forward-chain estimate extends to arbitrary positive lengths, with an explicit cost for the population of odd chains. In particular, a growing odd population \(o=o(\sqrt N)\) is compatible with the subquadratic bound throughout cubic source windows and every prescribed \(O(N)\) normal packet. The full colored bath, original Ward carrier, inherited period, and single \(SU\) quotient remain present.

Let \(k_1,\ldots,k_c\ge1\), \(\sum_i k_i=N\), and write

\[
e=\#\{i:k_i\text{ is even}\},\qquad
o=\#\{i:k_i\text{ is odd}\},\qquad
a=\lfloor o/2\rfloor,\qquad \kappa=e+a.
\tag{1}
\]

For the actual forward-chain current on \(u=p^2\), with the entire physical \(z\) source and the norm defined below, the result is

\[
\boxed{
\log\!\left(1+
\left\|h^\kappa\mathcal J_{\boldsymbol k,\mathfrak h}^{G}
\right\|_{J;P,D}\right)
\le C_A\left[(N+o^2)\log(N+2)
+(o+\delta_G)\sqrt{D+1}\right],
}
\tag{2}
\]

uniformly for \(J\le AN\), \(P,D\le AN^3\), and original filter-plus-mark degree \(B_{\rm carr}\le AN^2\). Here \(\delta_U=0\) and \(\delta_{SU}=1\). The expression \(h^\kappa\mathcal J^G\) is normal-holomorphic. Thus (2) is \(o(N^2)\) whenever \(o=o(\sqrt N)\); the remaining even-chain population may be proportional to \(N\).

The [entry](../ENTRY.md) was read in full. The style-markdown skill is used. The proof extends the [macroscopic even-chain estimate](macdonald-full-even-chain-macroscopic-bound-62.md), using its actual continuation chamber and all-edge affine-flow continuation. The exact input is the [arbitrary-length chain identity](macdonald-chain-determinant-transfer-60.md). The original carrier is kept as in the [Ward encoding](macdonald-ward-filter-operator-53.md), and scalar normal jets use the [finite-jet estimate](macdonald-polar-deficit-finite-jet-bound-58.md). This note creates a new mixed-parity result; it does not reopen the closed even-chain theorem. No numerical calculation, old rerun, or independent review was used.

## Original current and normalization

The entire source means the physical \(z\) source on this slice. No estimate for an independent \(u\) source is asserted. Keep the original parameters and labels:

\[
u=p^2,\qquad \tau=-e^\nu,\qquad q=\tau z=-e^\nu z,\qquad
h=1-e^{2\nu},\qquad
Z_{i,b}=\tau^bX_i,\quad 0\le b<k_i.
\tag{3}
\]

Let \(F_h(\boldsymbol X)\) be the complete original-label Ward-transformed carrier after these internal chain restrictions. The current is

\[
\mathcal J_{\boldsymbol k,\mathfrak h}^{G}
=c_{\rm ab}(h)^{-\delta_G}
\left(\prod_iG_{k_i}\right)
\operatorname{CT}_{\Gamma^0}
\left[\prod_{i<j}B_{k_i,k_j}\,F_h\right].
\tag{4}
\]

The symbol \(\Gamma^0\) denotes the inherited defining period and its continuation. The abelian scalar is the complete original one, \(c_{\rm ab}=G_1\), and occurs only once for \(SU\). The norm is

\[
\|R\|_{J;P,D}
=\sum_{j=0}^{J}\sum_{|b|\le P}\sum_{d=0}^{D}
\left|[h^jp^bz^d]R\right|.
\tag{5}
\]

Write \(q_0=-z\), \(Q_0=(q_0;q_0)_\infty\), and

\[
c_0=c_{\rm ab}(0)
=\frac{pQ_0^2\theta(p;q_0)}
{\theta(-p;q_0)\theta(-1;q_0)}.
\tag{6}
\]

For \(\ell\ge0\), the exact chain scalar gives

\[
G_{2\ell+1}(0)=(-1)^\ell p^{(2\ell+1)^2-1}c_0,
\qquad
[h^{-1}]G_{2\ell}
=\frac{(-1)^{\ell+1}}\ell p^{4\ell^2}
\quad(\ell\ge1).
\tag{7}
\]

Define scalar normal units by

\[
u_i=
\begin{cases}
\displaystyle
\frac{hG_{k_i}}{(-1)^{k_i/2+1}p^{k_i^2}/(k_i/2)},
&k_i\text{ even},\\[6pt]
\displaystyle
\frac{G_{k_i}}
{(-1)^{(k_i-1)/2}p^{k_i^2-1}c_{\rm ab}(h)},
&k_i\text{ odd}.
\end{cases}
\qquad u_i(0)=1.
\tag{8}
\]

With

\[
\gamma_{\boldsymbol k}
=\frac{(-1)^{(N-o)/2+e}}{\prod_{k_i\text{ even}}(k_i/2)},
\qquad |\gamma_{\boldsymbol k}|\le1,
\qquad \widehat B_{ij}=p^{-2k_ik_j}B_{k_i,k_j},
\tag{9}
\]

the exact normalized current is

\[
\boxed{
h^\kappa\mathcal J_{\boldsymbol k,\mathfrak h}^{G}
=\gamma_{\boldsymbol k}p^{N^2-o}
c_{\rm ab}^{\,o-\delta_G}
\left(\prod_i u_i\right)
h^a\operatorname{CT}_{\Gamma^0}
\left[\prod_{i<j}\widehat B_{ij}\,F_h\right].
}
\tag{10}
\]

All chain lengths and the original rank remain visible in this formula.

## Exact parity reduction and its limitation

At generic anchor ratios, the full theta pair identity at the wall gives

\[
\widehat B_{k,l}(v)\big|_{h=0}
=\begin{cases}
1,&\text{at least one of }k,l\text{ is even},\\[2pt]
\displaystyle
-\frac{\theta(v;q_0)^2\theta(pv;q_0)\theta(p/v;q_0)}
{\theta(-v;q_0)^2\theta(-pv;q_0)\theta(-p/v;q_0)},
&k,l\text{ odd}.
\end{cases}
\tag{11}
\]

The second line is exactly \(\widehat B_{1,1}(v)|_{h=0}\). Thus the generic wall bath of the odd chains is independent of their lengths. The phase in (11) comes from \(\tau^{-3kl}\); it must be retained.

For example, let \(O\) be the odd-label set and introduce the complete finite-\(h\) singleton weight

\[
W_o(h)=c_{\rm ab}(h)^o
\prod_{\substack{i<j\\i,j\in O}}B_{1,1}(X_i/X_j;h).
\]

There is an exact meromorphic identity

\[
h^e\mathcal J^{U}_{\boldsymbol k,\mathfrak h}
=\gamma_{\boldsymbol k}p^{N^2-o^2}
\operatorname{CT}_{\Gamma^0}
[W_o(h)\,D_h\,F_h],
\quad
D_h=\left(\prod_i u_i\right)
\frac{\prod_{i<j}\widehat B_{k_i,k_j}}
{\prod_{i<j,\ i,j\in O}\widehat B_{1,1}},
\quad D_0=1.
\tag{12}
\]

This identifies the exact odd core, but \(D_h\) has apparent poles on endpoint divisors which cancel against \(W_o\). Consequently \(D_0=1\) cannot be substituted under the pinching period. The estimate below retains the rational endpoint determinant for all original chain lengths and freezes only the regular odd/odd background.

## Regular odd background in the inherited chamber

Use the actual chamber reached in batch 62: keep \(|\tau|\) small while continuing \(p\) from the defining region to \(|p|>1\), take the source sufficiently small, and then approach \(\tau=-1\) from \(|\tau|<1\). The cancellation of finite color intervals holds for every positive \(k_i\). Its colored inside poles are \(\tau^b/p\), \(b\ge1\), and its outside poles are \(p\tau^{-b}\), \(b\ge1\). Neither family crosses the unit-ratio contour on this path. Nonzero nome translates stay separated after the source is chosen sufficiently small.

Hence only endpoint poles approach the unit-ratio cycle. For fixed \(|p|>1\), all remaining factors are analytic in a fixed annular neighborhood of that cycle, also containing the narrow endpoint deformations. This continues the original germ; it does not install a new small-\(p\) unit-root prescription.

For arbitrary positive lengths, the exact factorization is

\[
\prod_{i<j}\widehat B_{ij}
=\tau^{-H}\left(\prod_{i<j}E^0_{ij}\right)
\mathcal L_h\mathcal S_h,
\qquad H=\sum_{i<j}k_ik_j,
\tag{13}
\]

where

\[
E^0_{ij}
=\frac{(1-X_i/X_j)(1-\tau^{k_i-k_j}X_i/X_j)}
{(1-\tau^{-k_j}X_i/X_j)(1-\tau^{k_i}X_i/X_j)},
\tag{14}
\]

\[
\mathcal L_h=\prod_{i<j}\left[
\prod_{b=1}^{k_j}
\frac{1-p^{-1}\tau^{b-k_i}X_j/X_i}
{1-p^{-1}\tau^bX_j/X_i}
\prod_{b=1}^{k_i}
\frac{1-p^{-1}\tau^{b-k_j}X_i/X_j}
{1-p^{-1}\tau^bX_i/X_j}\right].
\tag{15}
\]

The exact factor \(\mathcal S_h\) contains the positive-source corrections of every theta function, including the endpoint correction. Set

\[
\phi(x;q)=\frac{\theta(x;q)}{1-x}
=\prod_{r\ge1}(1-q^rx)(1-q^r/x),\qquad x=p^{-1}.
\]

The regular wall backgrounds are explicitly

\[
\begin{aligned}
\mathcal L_{\rm bg}
&=\prod_{\substack{i<j\\i,j\in O}}
\frac{(1-xv_{ij})(1-x/v_{ij})}
{(1+xv_{ij})(1+x/v_{ij})},\\
\mathcal S_{\rm bg}
&=\prod_{\substack{i<j\\i,j\in O}}
\frac{\phi(v_{ij};q_0)^2}{\phi(-v_{ij};q_0)^2}
\frac{\phi(xv_{ij};q_0)\phi(x/v_{ij};q_0)}
{\phi(-xv_{ij};q_0)\phi(-x/v_{ij};q_0)},
\qquad v_{ij}=X_i/X_j.
\end{aligned}
\tag{16}
\]

Direct parity counting in each finite interval proves

\[
\mathcal L_h|_{h=0}=\mathcal L_{\rm bg},\qquad
\mathcal S_h|_{h=0}=\mathcal S_{\rm bg}.
\tag{17}
\]

For example, when both lengths are odd, one orientation in (15) leaves precisely \((1-xv)/(1+xv)\). If either length is even, the two parity counts agree and that orientation has wall value one. The same cancellation holds for the positive-source Euler factors. The prefactor in (13) has wall phase \((-1)^{\binom o2}\).

In the inherited \(|p|>1\) chamber, both backgrounds and their reciprocals are analytic in the required annular neighborhood when the source is small. Therefore

\[
\mathcal A_h=\mathcal L_h/\mathcal L_{\rm bg},\qquad
\mathcal T_h=\mathcal S_h/\mathcal S_{\rm bg},\qquad
\log\mathcal A_h=O(h),\quad
\log\mathcal T_h=O(h)
\tag{18}
\]

are legitimate analytic insertions into the unchanged endpoint period. No endpoint quotient or odd-core wall period has been substituted.

## Mixed endpoint valuation

The rational Cauchy identity remains exact for all lengths:

\[
\boxed{
\prod_{i<j}E^0_{ij}
=\left(\prod_i(1-\tau^{k_i})\right)
\det_{i,j}\frac1{1-\tau^{k_j}X_j/X_i}.
}
\tag{19}
\]

The numerator has exactly \(e\) normal zeros. Each permutation term has one zero-nome edge entering and leaving each original vertex. A cycle \(C\) has mass

\[
K_C=\sum_{i\in C}k_i>0.
\tag{20}
\]

For a Laurent monomial insertion, a zero-edge path has at most one flow solution; a zero-edge cycle has one free common flow, giving a factor \((1-\tau^{K_C})^{-1}\). This factor has a normal pole precisely when \(K_C\) is even, equivalently when \(C\) contains an even number of odd-chain vertices.

A resonant cycle with no odd vertex consumes at least one even vertex. A resonant cycle with odd vertices consumes at least two of them. Since the cycles are vertex-disjoint,

\[
r_{\rm res}\le e+\lfloor o/2\rfloor=e+a.
\tag{21}
\]

Thus the \(e\) zeros in (19), together with the external \(h^a\), cancel every possible normal pole. This includes one-vertex loops and disconnected cycles. A nonresonant cycle has \(1-\tau^{K_C}=2+O(h)\) and needs no zero.

It follows that

\[
F_h\longmapsto h^a\operatorname{CT}_{\Gamma^0}
\left[\prod_{i<j}E^0_{ij}\,F_h\right]
\tag{22}
\]

is normal-holomorphic on analytic insertions in the fixed annular neighborhood. To extend the Laurent-monomial argument, use their exponentially decaying Fourier coefficients. The flow minima and corresponding powers of \(\tau\) grow at most linearly in the Fourier charge, so this convergence is uniform in a sufficiently small normal neighborhood for each fixed \(N\).

In particular, an analytic insertion remainder of order \(h^{J+1}\) stays of that order after (22). Only the first \(J\) normal jets of (18) are needed to bound the first \(J\) coefficients of the regularized current. There is no additional \(a\)-jet loss. The same valuation persists in the reciprocal-flow pieces below: their zero-edge graphs are subgraphs of the original permutation graph, and their surviving cycles obey (21).

## Background cost and sparse normal correction

The zero-source background \(\mathcal L_{\rm bg}\) has

\[
E_{\rm bg}=2\binom o2=o(o-1)
\tag{23}
\]

unbounded colored denominators. Expand its finite numerator; there are at most \(2^{E_{\rm bg}}\) terms, with total nome and gauge translation at most \(E_{\rm bg}\).

For every positive normal order \(j\), the logarithm of \(\mathcal A_h\) is a finite sum of kernels

\[
\sum_{m\ge1}P_{j,ij,\epsilon}(m)
(\epsilon p^{-1})^m(X_i/X_j)^m,
\qquad \epsilon\in\{1,-1\},\qquad
\deg P_{j,ij,\epsilon}\le j-1.
\tag{24}
\]

Indeed, subtracting the wall logarithm removes the zeroth normal coefficient. Every positive derivative of a theta argument supplies a factor \(m\), cancelling the logarithmic \(1/m\). This holds without any evenness assumption. The polynomial coefficients and the choices of original theta occurrences cost at most \((C(N+1))^{Cj}\).

The analogous positive-source logarithm \(\log\mathcal T_h\) has terms with source indices \(r,m\ge1\). The retained source window requires \(rm\le D\). Across one coefficient of the whole product, their total gauge and nome bandwidth is \(O(D)\). Differentiating \(q=-e^\nu z\) adds slope \(rm\), so it obeys the same finite budget. Their coefficient cost through normal order \(J\) is \((C(N+D+J+2))^{CJ}\).

Both logarithms in (18) have positive normal order. Consequently at most \(J\) logarithmic occurrences appear in any normal coefficient through \(J\), and

\[
E_{\rm col}\le o(o-1)+J,\qquad
\deg P_{\rm flow}\le J.
\tag{25}
\]

Every index \(m\ge1\) in (24) remains summed. The background denominators in (23) are also retained exactly.

The source background in (16) is different: it has \(O(o^2)\) ordinary Euler letters at every positive source degree. Taking the absolute coefficient majorant gives

\[
\sum_{d=0}^{D}\sum_{\beta,b}
\left|[z^dp^bX^\beta]\mathcal S_{\rm bg}\right|
\le \exp\!\left(C o\sqrt{D+1}\right).
\tag{26}
\]

Every coefficient on the left has total gauge and nome bandwidth at most \(CD\). To see the estimate, majorize all numerator and denominator factors by \(\prod_{r\ge1}(1-z^r)^{-K}\), with \(K\le C o^2\). For \(t>0\), its logarithm at \(z=e^{-t}\) is at most \(C K/t\). Applying the coefficient bound and optimizing \(Dt+CK/t\) proves (26); the cumulative coefficient sum is handled by one additional Euler letter. For \(o=0,1\), the pair background is identically one.

Thus the dense odd background contributes a quadratic edge count and a linear-in-\(o\) Euler exponent. All new normal corrections remain sparse.

## Reciprocal flow estimate with the original cycle

For one permutation, one numerator term, and one finite source/carrier mark, the rational period has \(c\) zero edges and at most \(E_{\rm col}\) colored edges. Let

\[
E=c+E_{\rm col},\qquad
B_{\rm flow}\le C(B_{\rm carr}+D+o^2+J+1).
\tag{27}
\]

Apply the [affine-flow reciprocity identity](macdonald-flow-face-reciprocity-52.md) in independent edge variables before their physical specialization, exactly as in batch 62. Every edge is inverted, including the zero edges. The number of translation/support pieces is at most

\[
2^E\binom{U+E}{E},\qquad
U\le(c-1)B_{\rm flow}+E.
\tag{28}
\]

After inversion, a colored weight \(\epsilon p^{-1}\) becomes \(\epsilon p\), while a zero-edge weight \(\tau^{k_i}\) becomes \(\tau^{-k_i}\). A circulation containing a colored edge therefore has positive physical \(p\)-degree. A pure zero-edge cycle has exponent \(-K_C\ne0\). No circulation denominator specializes identically to \(1-1\).

The finite physical nome window reduces the reciprocal colored-flow total to

\[
Q_{\rm flow}\le C(P+N^2+D+U+o^2+J+1).
\tag{29}
\]

This includes the original scalar translation, every source-negative nome shift, and the finite numerator translations. There are at most \(\binom{Q_{\rm flow}+E_{\rm col}}{E_{\rm col}}\) colored flow vectors. For each one, the remaining zero-edge paths are fixed and each surviving cycle has one free flow.

Its sum is the exact rational function \((1-\tau^{-K_C})^{-1}\). Rewriting it uses

\[
\frac1{1-\tau^{-K_C}}
=-\frac{\tau^{K_C}}{1-\tau^{K_C}},
\tag{30}
\]

with its sign and monomial retained. Equation (21) cancels its resonant poles against \(h^a\prod_i(1-\tau^{k_i})\). Odd-mass cycles stay regular. Polynomial weights from (24) act as colored-edge Euler derivatives, so they do not differentiate the zero-cycle denominators. Their degree is at most \(J\).

The resulting cycle units and finite powers of \(\tau\) have normal coefficients bounded by a polynomial in the data raised to \(C(c+J)\). The permutation count, (28), (29), and the finite numerator count contribute at most a polynomial raised to \(C(c+J+o^2)\). All minimal flows and normal slopes have polynomial size because \(1\le k_i\le N\).

This is a rational continuation of the original inward endpoint class. One may sum the reciprocal zero cycles first as rational functions, or temporarily work with \(|\tau|>1\) and then continue them by (30). No reciprocal unit-root contour is substituted for the original prescription.

Writing

\[
L=N+P+D+B_{\rm carr}+J+o^2+2,
\]

the anchor estimate is consequently

\[
\left\|
h^a\operatorname{CT}_{\Gamma^0}
\left[\prod_{i<j}\widehat B_{ij}F_h\right]
\right\|_{J;P,D}
\le \mathcal W(F)\,
L^{C(c+J+o^2)}
\exp\!\left(C o\sqrt{D+1}\right),
\tag{31}
\]

with the shared source and normal budgets understood. Here \(\mathcal W(F)\) is the assembled coefficient cost of the original carrier. The scalar \(\tau^{-H}\) has normal slope \(O(N^2)\) and is already absorbed in the polynomial factor.

## Scalar and original Ward restoration

The scalar \(c_0\) has zero-source part

\[
c_0\big|_{z=0}=\frac{p(1-p)}{2(1+p)}.
\tag{32}
\]

The coefficient cost of its power \(c_0^{o-\delta_G}\) in a finite physical nome window is polynomial to the \(O(o+\delta_G)\). This includes the case \(o=0\), \(G=SU\), where the exponent is \(-1\) and the finite leading nome translation is retained. Its positive-source part has \(O(o+\delta_G)\) Euler letters. Together with (26), it costs

\[
\exp\!\left(C(o+\delta_G)\sqrt{D+1}\right).
\tag{33}
\]

The normal units \((c_{\rm ab}/c_0)^{o-\delta_G}\) and \(\prod_i u_i\) have positive-order logarithms. Their original theta intervals have total length \(O(N)\), and their argument slopes are polynomially bounded in \(N\). The finite-jet Lambert estimate therefore adds \(L^{C(N+J)}\). A joint normal coefficient has one total normal budget, and its positive-source negative nome shifts obey the one total source budget. The convolution is performed before truncating the enlarged, still polynomial, physical nome window.

For the original bounded filter and normalized mark, retain the original-label Ward operator before chain restriction. Its assembled finite Fourier estimate has cost \(\exp(O(N\log(N+2)))\). The at most \(N-1\) Ward inverses add \((D+1)^{N-1}\); chain substitution adds internal normal slope at most \(CN B_{\rm carr}\). The finite jets thus contribute \(L^{C(N+J)}\) as well. The estimate uses the literal original threshold and original rank, including every original-label coefficient. Odd chains change only phases and these controlled internal slopes.

The original incidence/history and chain-choice counts are \(\exp(O(N\log(N+2)))\), and \(|\gamma_{\boldsymbol k}|\le1\). Combining (10), (31), and (33) gives the more general bound

\[
\boxed{
\log\!\left(1+
\left\|h^\kappa\mathcal J_{\boldsymbol k,\mathfrak h}^{G}
\right\|_{J;P,D}\right)
\le C\left[(N+J+o^2)\log L
+(o+\delta_G)\sqrt{D+1}\right].
}
\tag{34}
\]

The stated polynomial windows turn (34) into (2). For \(o=0\), this recovers the even-family scale, including the absence of a wall Euler term for \(U\).

## Original projection and growing family

The original rank projection is compatible with the mixed regularization because

\[
\lfloor N/2\rfloor-\kappa
=\sum_{k_i\text{ even}}(k_i/2-1)
+\sum_{k_i\text{ odd}}(k_i-1)/2
\ge0.
\tag{35}
\]

Thus

\[
h^{\lfloor N/2\rfloor}\mathcal J^G
=h^{\lfloor N/2\rfloor-\kappa}
\left(h^\kappa\mathcal J^G\right).
\tag{36}
\]

Every original polar layer and every prescribed \(O(N)\) extension is covered by (34). There is no replacement by an odd-core rank projection or a rebuilt filter.

For a concrete growing family, take \(o\asymp N^{1/3}\) singleton chains and \((N-o)/2\) dimers, with the parity adjusted so this is integral. Then \(c\asymp N/2\), the odd core grows without bound, and at \(D=O(N^3)\) the logarithmic bound is

\[
O_A\!\left(N^{11/6}+N\log(N+2)\right)=o(N^2).
\tag{37}
\]

More generally, every prescribed \(o=o(\sqrt N)\) gives a subquadratic bound in those windows. At smaller source width, (34) gives the explicit conditions \(o^2\log L=o(N^2)\) and \(o\sqrt D=o(N^2)\); for example, zero source allows \(o=o(N/\sqrt{\log N})\) when the other windows are polynomial and \(J=O(N)\).

The bound applies to every odd population, but it does not become subquadratic for an unrestricted \(o=\Theta(N)\) in cubic source windows. Equation (12) identifies the retained dense singleton core in that case; this note has not evaluated its cancellations. Other terminal geometries, the signed full-index assembly, and the universal entropy statement remain separate.
