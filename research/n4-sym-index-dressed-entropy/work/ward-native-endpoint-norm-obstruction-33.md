# Endpoint norm obstruction

Date: 2026-10-23. Batch 33. The exact endpoint norm identity in [the second thermal coefficient note](ward-native-second-thermal-one-source-33.md#complete-endpoint-norm-reduction) does not admit universal coefficientwise positivity term by term. A two-row endpoint already has a negative coefficient at source degree one, including its full positive boundary weight. An infinite family identifies a neighboring endpoint with the opposite coefficient at the same thermal degree. This obstruction does not affect the proved all-rank second thermal coefficient theorem.

## Exact two-row norm

Use the notation of the linked note:
\[
\mathsf H_\lambda[X]=c_\lambda P_\lambda[X/(1-u);h,u],\qquad
\Phi_{\lambda,1}
=\frac{\langle\partial_{p_1}\mathsf H_\lambda,
\partial_{p_1}\mathsf H_\lambda\rangle_*}
{c_\lambda c'_\lambda}.
\]
For \(\lambda=(a,b)\), \(a\geq b\geq1\), put \(d=a-b\), and for \(k\geq1\) define
\[
F_k=\frac{(1-h^k)(1-h^{k-1}u^2)}
{(1-h^ku)(1-h^{k-1}u)}.
\tag{1}
\]
Then
\[
\boxed{
\Phi_{(a,b),1}=\frac1{(1-h)^2}
\left[
\mathbf1_{d\geq1}F_d
\frac{1-uh^a}{1-u^2h^{a-1}}
+F_{d+1}\frac{1-h^b}{1-uh^{b-1}}
\right].}
\tag{2}
\]
The first summand is omitted when \(d=0\); no value of \(F_0\) is needed.

Here is a direct hook-product derivation. If \(d_{\lambda\mu}\) is the coefficient of \(P_\lambda\) in \(p_1P_\mu\), adjunction and star orthogonality give
\[
\Phi_{\lambda,1}
=\frac1{(1-h)^2}
\sum_{\mu\nearrow\lambda}
d_{\lambda\mu}^{\,2}
\frac{c_\mu}{c_\lambda}
\frac{c'_\lambda}{c'_\mu}.
\tag{3}
\]
For a two-row partition, the complete hook products are
\[
\begin{aligned}
c_{(a,b)}&=(u^2h^d;h)_b(u;h)_d(u;h)_b,\\
c'_{(a,b)}&=(uh^{d+1};h)_b(h;h)_d(h;h)_b.
\end{aligned}
\tag{4}
\]
For the top corner \(\mu=(a-1,b)\), present only when \(d\geq1\), the forward Pieri coefficient is one, and
\[
\frac{c_\mu}{c_\lambda}
=\frac{1-u^2h^{d-1}}
{(1-u^2h^{a-1})(1-uh^{d-1})},\qquad
\frac{c'_\lambda}{c'_\mu}
=\frac{(1-uh^a)(1-h^d)}{1-uh^d}.
\tag{5}
\]
Their product is the first summand in the bracket in (2). For the bottom corner \(\mu=(a,b-1)\), removing a zero part if needed,
\[
d_{\lambda\mu}=F_{d+1},\qquad
\frac{c_\mu}{c_\lambda}
=\frac{1-uh^d}{(1-u^2h^d)(1-uh^{b-1})},\qquad
\frac{c'_\lambda}{c'_\mu}
=\frac{(1-uh^{d+1})(1-h^b)}{1-h^{d+1}}.
\tag{6}
\]
One copy of \(F_{d+1}\) cancels against the hook ratios in (6), giving the second summand in (2). Thus (2) is an exact identity with both removable corners retained.

## Negative coefficient with complete boundary weight

At \(\lambda=(4,2)\), equation (2) reads
\[
\Phi_{(4,2),1}
=\frac1{(1-h)^2}
\left[
F_2\frac{1-uh^4}{1-u^2h^3}
+F_3\frac{1-h^2}{1-uh}
\right].
\tag{7}
\]
As formal series in \(h\) with coefficients in \(\mathbb Z[[u]]\),
\[
F_2=1+h(u-u^2)+O(h^2),\qquad F_3=1+O(h^2).
\]
Consequently,
\[
\boxed{\Phi_{(4,2),1}=2+h(4+2u-u^2)+O(h^2),\qquad
[hu^2]\Phi_{(4,2),1}=-1.}
\tag{8}
\]

The complete rank-two boundary product is
\[
W_2D_{2,(a,b)}
=\frac1{(h;h)_b}
\prod_{e=b}^{a}\frac1{1-h^eu}
\prod_{e=a}^{\infty}\frac1{1-h^eu^2}.
\tag{9}
\]
For \((a,b)=(4,2)\), it equals \(1+h+O(h^2)\). Multiplication therefore preserves the negative coefficient:
\[
\boxed{[hu^2]\bigl(W_2D_{2,(4,2)}\Phi_{(4,2),1}\bigr)=-1.}
\tag{10}
\]
This endpoint has size six. At source degree one its contribution is in thermal degree \(q^5\), since \(|\lambda|=m+r\) in the exact endpoint identity. It is a distinct obstruction from the negative fixed-initial-bath example in [the generic packet note](ward-native-normalized-packet-conjecture-30.md), which occurs at thermal degree \(q^6\).

## Infinite cancellation family

For every \(j\geq2\), consider the two rank-two endpoints
\[
\lambda_-=(j+2,j),\qquad \lambda_+=(j+1,j+1).
\]
They have the same size \(2j+2\), so both contribute to \([q^{2j+1}]\mathcal F_{2,1}\). Equation (2) gives
\[
\Phi_{\lambda_-,1}
=2+h\bigl(4+(1+\mathbf1_{j=2})u-u^2\bigr)+O(h^2).
\tag{11}
\]
For the rectangle \(\lambda_+\), only the bottom corner occurs. Since
\[
F_1=\frac{(1-h)(1+u)}{1-hu},
\]
the same formula gives
\[
\begin{aligned}
\Phi_{\lambda_+,1}
&=\frac{1+u}{(1-h)(1-hu)}
\frac{1-h^{j+1}}{1-uh^j}\\
&=(1+u)+h(1+2u+u^2)+O(h^2).
\end{aligned}
\tag{12}
\]
For both endpoints, (9) equals \(1+h+O(h^2)\), with no \(u\)-dependence through degree one in \(h\). Thus
\[
\boxed{
\begin{aligned}
[hu^2]\bigl(W_2D_{2,\lambda_-}\Phi_{\lambda_-,1}\bigr)&=-1,\\
[hu^2]\bigl(W_2D_{2,\lambda_+}\Phi_{\lambda_+,1}\bigr)&=+1.
\end{aligned}}
\tag{13}
\]
The displayed coefficient cancels exactly between these two endpoints for every \(j\geq2\). Equation (13) is a coefficient identity; it does not assert positivity of their entire combined series or of the complete packet.

## Consequence for the endpoint reduction

The full-bath identity
\[
[q^m]\mathcal F_{N,r}
=\sum_{\substack{\lambda\vdash m+r\\\ell(\lambda)\leq N}}
W_ND_{N,\lambda}
\frac{\langle\partial_{p_1}^{\,r}\mathsf H_\lambda,
\partial_{p_1}^{\,r}\mathsf H_\lambda\rangle_*}
{c_\lambda c'_\lambda}
\tag{14}
\]
remains exact. Equations (10) and (13) rule out universal positivity of its individual endpoint summands, both before and after retaining the full boundary product. Any proof of complete generic positivity through (14) must account for cancellation between endpoints.

The counterexample has thermal degree five or higher. It does not disprove coefficient positivity of the special second-thermal kernel \(\mathcal Q_\lambda\), which uses \(r=|\lambda|-2\). In particular, the established theorem \([q^2]\mathcal F_{N,1}\in\mathbb Z_{\geq0}[[h,u]]\) for every rank, the row and column second-thermal formulas, and the rectangle propagation identity are unchanged. Positivity for the full second thermal coefficient at arbitrary source degree and for the complete generic packet remain open.
