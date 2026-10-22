# Global column normalization of native creation

Date: 2026-10-22. The weight of the complete column-first canonical creation path factors into one transient product and explicit one-column factors. Its coefficient norm and reciprocal cost a common rank-linear background times a polynomial gap factor per source box. The ratio to the row-first canonical path controls the product of inversion factors over **all** incomparable source-box pairs at once. This is a global orientation normalization, not a bound for arbitrary subsets of inversions or the complete legal shuffle sum. The derivation awaits independent review.

## Two canonical paths

Fix partitions \(\nu\subseteq\lambda\) with at most \(N\) rows, and let \(r=|\lambda|-|\nu|\). Use the native one-box coefficient

\[
F(a,d)=\frac{(1-h^au^{d-1})(1-h^{a-1}u^{d+1})}
{(1-h^au^d)(1-h^{a-1}u^d)},
\qquad a,d\ge1,
\tag{1}
\]

from [the complete creation shuffle](ward-native-creation-shuffle.md). The superscript \(P\) below means the ordinary \(P\)-basis path weight, before the finite Gram balancing.

The row-first path completes rows from top to bottom, adding boxes left to right in each row. When it adds \((i,c)\), the upper row \(j<i\) already has length \(\lambda_j\). Hence its complete weight is

\[
C_{\mathrm{row}}^P
=\prod_{1\le j<i\le N}
 \prod_{c=\nu_i+1}^{\lambda_i}
 F(\lambda_j-c+1,i-j).
\tag{2}
\]

The column-first path completes active columns from left to right and adds their boxes top to bottom. Both paths are legal. In the column-first path, immediately before adding \((i,c)\), an upper row has length \(\max(\nu_j,c)\). Its contribution is therefore

\[
F\bigl(\max(\nu_j-c+1,1),i-j\bigr).
\tag{3}
\]

Separate the factors with \(c\le\nu_j\) and define the complete transient product

\[
T_{\lambda\nu}
=\prod_{1\le j<i\le N}
 \prod_{c=\nu_i+1}^{\min(\lambda_i,\nu_j)}
 F(\nu_j-c+1,i-j).
\tag{4}
\]

All products with an empty index range equal one.

## Complete active column factor

The source boxes in column \(c\) occupy the consecutive rows \(\nu'_c+1,\ldots,\lambda'_c\). Put \(k_c=\lambda'_c-\nu'_c\). The remaining factors in (3), those with \(c>\nu_j\), come from pairs of active boxes in this column. They give

\[
G_k=\prod_{d=1}^{k-1}F(1,d)^{k-d},
\qquad G_0=1.
\]

Since

\[
F(1,d)=\frac{(1-hu^{d-1})(1-u^{d+1})}
{(1-hu^d)(1-u^d)},
\]

the full column product telescopes. With the ordinary scalar \(\chi=(1-h)/(1-u)\),

\[
\boxed{
G_k=\chi^k\frac{(u;u)_k}{(h;u)_k},
\qquad
C_{\mathrm{col}}^P
=T_{\lambda\nu}\prod_{c:\,k_c>0}G_{k_c}.
}
\tag{5}
\]

In particular \(G_1=1\). Formula (5) is a factorization of the complete canonical path; no individual local edge is replaced by a pointwise estimate.

## Joint coefficient estimate

Let \(\|\cdot\|_{H,U}\) be the joint Taylor coefficient norm at strict radii \(0<H,U<1\). Define

\[
\begin{aligned}
\mathcal W_+(H,U)
&=\prod_{a,d\ge1}
\frac{(1+H^aU^{d-1})(1+H^{a-1}U^{d+1})}
{(1-H^aU^d)(1-H^{a-1}U^d)},\\
\mathcal W_-(H,U)
&=\prod_{a,d\ge1}
\frac{(1+H^aU^d)(1+H^{a-1}U^d)}
{(1-H^aU^{d-1})(1-H^{a-1}U^{d+1})}.
\end{aligned}
\tag{6}
\]

These are finite at every strict pair of radii. No denominator monomial is one, and the sums of their monomial magnitudes over \((a,d)\) converge.

For a fixed lower row \(i\), the distance \(d=i-j\) identifies the upper row. As \(c\) varies in either (2) or (4), each positive arm parameter \(a\) occurs at most once for that distance. Consequently

\[
\begin{aligned}
\|T_{\lambda\nu}\|_{H,U},\ \|C_{\mathrm{row}}^P\|_{H,U}
&\le\mathcal W_+^N,\\
\|T_{\lambda\nu}^{-1}\|_{H,U},\ \|(C_{\mathrm{row}}^P)^{-1}\|_{H,U}
&\le\mathcal W_-^N.
\end{aligned}
\tag{7}
\]

Set

\[
B(H,U)=\frac{(1+H)(1+U)}{(1-H)(1-U)}.
\tag{8}
\]

Writing (5) as a product over \(0\le d<k\) shows that both \(G_k\) and \(G_k^{-1}\) have norm at most \(B^k\): each factor and its reciprocal contain two numerator factors and two positive-degree geometric denominators. Since \(\sum_c k_c=r\),

\[
\boxed{
\|C_{\mathrm{col}}^P\|_{H,U}\le\mathcal W_+^N B^r,
\qquad
\|(C_{\mathrm{col}}^P)^{-1}\|_{H,U}\le\mathcal W_-^N B^r.
}
\tag{9}
\]

At the anisotropic corner \(H=e^{-\beta}\), \(U=e^{-\theta^{-\kappa}/2}\), \(\beta=c/\theta\), the per-box cost \(\log B\) is \(O(\log\theta)\). The factors \(\mathcal W_\pm^N\) have logarithm \(O_\theta(N)\); no uniformity in the parameter gaps is needed for that common background.

## Global orientation change

Let \(\mathcal I(S)\) be all pairs of source boxes \(A=(j,b)\), \(B=(i,c)\) with \(j<i\) and \(b>c\). These are the incomparable upper-right/lower-left pairs. The column-first path reverses exactly these pairs relative to the row-first path. The regular legal-word inversion formula therefore gives

\[
\boxed{
\Theta_{\lambda\nu}
:=\frac{C_{\mathrm{col}}^P}{C_{\mathrm{row}}^P}
=\prod_{(A,B)\in\mathcal I(S)}
 \frac{F(b-c,i-j)}{F(b-c+1,i-j)}.
}
\tag{10}
\]

This uses the already regular legal-word formula, rather than a termwise limit of singular conic vertices. Combining (7) and (9) proves the simultaneous bound

\[
\boxed{
\|\Theta_{\lambda\nu}\|_{H,U},\
\|\Theta_{\lambda\nu}^{-1}\|_{H,U}
\le(\mathcal W_+\mathcal W_-)^N B^r.
}
\tag{11}
\]

Thus the product over all column pairs need not be estimated by multiplying a separate worst-case interaction cost for every pair. Equation (11) retains their global cancellation.

## Finite balancing and scope

Retain the finite native Gram coefficient \(g_{N,\eta}=D_{N,\eta}/b_\eta\). The two balanced canonical weights are

\[
C_{\mathrm{row}}^{\mathrm{bal}}
=\sqrt{g_{N,\lambda}/g_{N,\nu}}\,C_{\mathrm{row}}^P,
\qquad
C_{\mathrm{col}}^{\mathrm{bal}}
=\sqrt{g_{N,\lambda}/g_{N,\nu}}\,C_{\mathrm{col}}^P.
\]

Their ratio remains exactly \(\Theta_{\lambda\nu}\). The existing row-path estimates in [the creation shuffle note](ward-native-creation-shuffle.md) are

\[
\|C_{\mathrm{row}}^{\mathrm{bal}}\|\le\Lambda_+^{2N},
\qquad
\|(C_{\mathrm{row}}^{\mathrm{bal}})^{-1}\|\le\Lambda_-^{2N}.
\]

Without separately estimating a new Gram ratio, (11) therefore gives

\[
\begin{aligned}
\|C_{\mathrm{col}}^{\mathrm{bal}}\|
&\le\Lambda_+^{2N}(\mathcal W_+\mathcal W_-)^N B^r,\\
\|(C_{\mathrm{col}}^{\mathrm{bal}})^{-1}\|
&\le\Lambda_-^{2N}(\mathcal W_+\mathcal W_-)^N B^r.
\end{aligned}
\tag{12}
\]

If \(\Psi_{\mathrm{row}}\) and \(\Psi_{\mathrm{col}}\) denote the complete legal-path sums normalized by their respective canonical paths, then

\[
(\widetilde M^r)_{\lambda\nu}
=C_{\mathrm{row}}^{\mathrm{bal}}\Psi_{\mathrm{row}}
=C_{\mathrm{col}}^{\mathrm{bal}}\Psi_{\mathrm{col}},
\qquad
\Psi_{\mathrm{row}}=\Theta_{\lambda\nu}\Psi_{\mathrm{col}}.
\tag{13}
\]

For the paired \(p_1\) kernel, one may equivalently write its square as
\(C_{\mathrm{row}}^{\mathrm{bal}}C_{\mathrm{col}}^{\mathrm{bal}}
\Psi_{\mathrm{row}}\Psi_{\mathrm{col}}\). The two legal-path sums remain independent sums. Their physical cutoff and common bath are retained as in [the conic cutoff pairing](ward-native-conic-cutoff-pairing.md).

The result bounds the complete orientation-change product in (10), including its inverse. It does not bound an arbitrary subset of its factors, either sum in (13), or the full physical source. The separate [two-column thermal packet](ward-native-two-column-thermal-packet.md) uses the stronger interval estimate available when only two active columns occur. No many-column pressure conclusion follows from the present normalization alone.
