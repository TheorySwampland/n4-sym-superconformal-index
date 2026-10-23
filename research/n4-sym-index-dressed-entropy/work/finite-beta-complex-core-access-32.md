# Global access to a complex core

Date: 2026-10-23. Batch 32. This note proves the global contour comparison needed to transfer a zero-free complex core integral to the complete conditional scalar integral. The source is \(N V\), so the theorem permits higher Fourier modes of order \(N\). A complete small analytic pair interaction and a bounded analytic one-body remainder are retained.

The inputs are a core contour near the original real arc and a uniform noncancellation estimate on that contour. The global comparison below proves the endpoint accounting, insertion estimate, and control of every exterior configuration. It does not construct the complex equilibrium transport or perform the physical Gaussian average.

## Conditional integral and input

Let \(\alpha=2\pi/5\), \(\zeta=e^{i\alpha}\), and retain the regulator collar

\[
q_N=\zeta e^{-\delta_N},\qquad
c_*N^{-A}\le\delta_N\le D/N,
\tag{1}
\]

with fixed positive \(c_*,A,D\). Let \(\mathcal A\) be a fixed annulus about the unit circle. The leading potential \(V\) is holomorphic on \(\mathcal A\). The functions \(h_N\) are holomorphic there with a uniform bound. The symmetric pair functions \(B_N(z,w)\) are holomorphic and uniformly bounded on \(\mathcal A\times\mathcal A\). Their size will be small when the theorem is applied near the real reference model.

For a contour \(C\), define

\[
\begin{aligned}
\mathcal J_N(C)
={}&\frac1{N!}\int_{C^N}\det[K_q(z_i,z_j)]\,
\exp\!\left[
N\sum_iV(z_i)+\sum_i h_N(z_i)
+\sum_{i<j}B_N(z_i,z_j)
\right]\prod_i\frac{dz_i}{2\pi iz_i},\\
K_q(z,w)={}&(1-qz/w)^{-1}.
\end{aligned}
\tag{2}
\]

The physical contour in this statement is the full unit circle \(\mathbb T\). For \(B_N=0\), its vacuum-normalized coefficient is exactly
\[
F_N=(q;q)_Nq^{-N(N-1)/2}\mathcal J_N(\mathbb T).
\]
The same scalar normalization is retained when an analytic pair bath is present. A diagonal term from integrating Gaussian modes can be included in \(h_N\).

Fix \(0<a<\alpha/4\), \(I=[-a,a]\), and \(b=a/4\). Choose a simply connected angular neighborhood \(\Omega\) of \(I\), sufficiently small that

\[
\inf_{\theta,\phi\in\Omega}|e^{i\phi}-q_Ne^{i\theta}|
\ge d_\Omega>0
\tag{3}
\]

for all sufficiently large \(N\), and \(e^{i\Omega}\subset\mathcal A\). Let
\[
\Gamma=\{e^{i\chi(x)}:x\in I\}
\]
be an oriented \(C^1\) embedded arc in \(e^{i\Omega}\), with \(\chi\) sufficiently close to the identity in \(C^1(I)\). Join each original endpoint to the corresponding endpoint of \(\Gamma\) by a short connector \(E_-\) or \(E_+\) in \(e^{i\Omega}\). With both connectors oriented from the original endpoint to its image, the exact chain identity is

\[
e^{iI}=\Gamma+E_--E_+.
\tag{4}
\]

An insertion subarc \(\Gamma_b\subset\chi([-b,b])\) has a monotone orthogonal projection covering a fixed interval of positive length, uniformly for curves in this neighborhood. Define the source bounds

\[
\begin{aligned}
S_{\rm in}&=\inf_{z\in\Gamma_b}\Re V(z),&
S_{\rm out}&=\sup_{\theta\in[-\pi,\pi]\setminus I}\Re V(e^{i\theta}),\\
S_{\rm real}&=\sup_{\theta\in I}\Re V(e^{i\theta}),&
S_{\rm conn}&=\sup_{z\in E_-\cup E_+}\Re V(z).
\end{aligned}
\tag{5}
\]

For fixed \(N\), put

\[
Z_m^\Gamma
=\int_{\Gamma^m}|\det K_q|\,
\exp\!\left[N\sum_i\Re V+\sum_i\Re h_N
+\sum_{i<j}\Re B_N\right]
\prod_i\frac{|dz_i|}{2\pi|z_i|},
\qquad Z_0^\Gamma=1.
\tag{6}
\]

Every auxiliary rank uses the same \(N V\), \(q_N\), \(h_N\), and \(B_N\). Only the number of variables changes.

## Access theorem

There is a finite constant \(C_0\), determined by the fixed contour neighborhood, collar, and analytic remainder bounds, such that the following explicit gap conditions suffice:

\[
\begin{aligned}
S_{\rm in}-S_{\rm out}
-2(S_{\rm real}-S_{\rm in})_+&>C_0,\\
S_{\rm in}-S_{\rm conn}&>C_0.
\end{aligned}
\tag{7}
\]

Here \(x_+=\max(x,0)\). With a fixed positive margin in (7), constants \(c,C>0\) independent of \(N\) satisfy

\[
\boxed{
|\mathcal J_N(\mathbb T)-\mathcal J_N(\Gamma)|
\le C e^{-cN}\frac{Z_N^\Gamma}{N!}.}
\tag{8}
\]

Suppose the complex-core theorem supplies, uniformly over the parameter domain,

\[
|\mathcal J_N(\Gamma)|\ge c_{\rm core}\frac{Z_N^\Gamma}{N!},
\qquad c_{\rm core}>0.
\tag{9}
\]

Then the actual complete conditional integral obeys

\[
\boxed{
\mathcal J_N(\mathbb T)
=\mathcal J_N(\Gamma)\,[1+O(e^{-cN})].}
\tag{10}
\]

Thus every zero-free asymptotic and leading free energy established on the same core contour transfers to the original full circle. Estimate (9) is needed only at rank \(N\); no complex-core theorem at a lower auxiliary rank is assumed.

## Insertion on the common complex contour

The positive comparison required in (8) is

\[
\boxed{
\frac{Z_m^\Gamma}{Z_N^\Gamma}
\le \exp[-N(N-m)S_{\rm in}+C N(N-m)],
\qquad 0\le m\le N.}
\tag{11}
\]

Here is a direct proof without a reality assumption on \(\Gamma\). Let a projection coordinate \(x=\Re(\omega z)\), \(|\omega|=1\), parametrize an insertion subarc over \([x_0-\rho,x_0+\rho]\), where \(\rho>0\) is fixed. Let \(|z|\le R\) on the local patch. For any retained points \(z_1,\ldots,z_m\), the principal Cauchy insertion identity is

\[
\frac{|\det K_q(z_1,\ldots,z_m,z)|}
{|\det K_q(z_1,\ldots,z_m)|}
=\frac{|q|^m}{|1-q|}
\prod_{j=1}^m
\frac{|z-z_j|^2}{|z-qz_j|\,|z_j-qz|}.
\tag{12}
\]

The denominators are at most \(4R^2\) per retained point. Also
\[
|z-z_j|\ge|x-\Re(\omega z_j)|,\qquad
\frac{|dz|}{2\pi|z|}\ge\frac{dx}{2\pi R}.
\]
For every real \(y\), the uniform logarithmic potential of the projection interval satisfies
\[
\frac1{2\rho}\int_{x_0-\rho}^{x_0+\rho}\log|x-y|\,dx
\ge\log\rho-1.
\]
Jensen's inequality therefore gives

\[
\int_{\Gamma_b}\prod_{j=1}^m|z-z_j|^2
\frac{|dz|}{2\pi|z|}
\ge\frac{\rho}{\pi R}(\rho/e)^{2m}.
\tag{13}
\]

The inserted source contributes at least \(e^{NS_{\rm in}-\|h_N\|_\infty}\), and its pair bath contributes at least \(e^{-m\|B_N\|_\infty}\). Finally \(|q|^m\ge e^{-D}\) for \(m\le N\). Equations (12)--(13) prove
\[
Z_{m+1}^\Gamma\ge e^{NS_{\rm in}-CN}Z_m^\Gamma.
\]
Iteration proves (11). All constants are uniform in a \(C^1\) neighborhood of the curve. Each physical variable carries one contour Jacobian.

## Original exterior variables

Partition the original torus by the number \(k\) of variables outside \(e^{iI}\). Use the exact two-stage Laplace expansion from [the fixed real-source proof](finite-beta-fixed-real-source-31.md): expand the \(k\) exterior rows, then the remaining exterior columns. Each term has:

* Two small minors whose kernel entries involve only exterior variables and a set of \(K\le2k\) discarded real-core variables.
* A principal Cauchy determinant on the remaining \(m=N-k-K\) core variables.
* A holomorphic multiplier bounded by \(e^{CNk}\) when those remaining variables range over the local complex patch.

The last assertion is valid for complex coordinates. For row and column sets \(R,S\) of size \(p\), the Cauchy formula includes the extra column factor \(\prod_{s\in S}z_s\). Dividing by the principal minor on \(T=R\cap S\) cancels \(\Delta(z_T)^2\), the retained column factors, and all retained denominators. The remaining Vandermonde factors are numerators. The new denominators have both endpoints in the local patch and satisfy (3). The remaining column product has at most \(2k\) factors with uniformly bounded modulus. Hence the quotient extends holomorphically through collisions and has the stated bound.

Crucially, none of the near-pole entries in the two small minors involves a retained core variable. Their directed graph consists of paths and cycles, with at most \(2k\) edges and at most \(k\) cycles. The unit-circle kernel bounds
\[
\|K_q\|_\infty\le C\delta_N^{-1},\qquad
\sup_\phi\int|K_q(\theta,\phi)|\,dm(\theta)
\le C\log(e/\delta_N)
\]
bound their integrated absolute value by

\[
(C\delta_N^{-1})^k[C\log(e/\delta_N)]^{2k}.
\tag{14}
\]

Its logarithm is \(O(k\log N)\) throughout the collar. All original variables in this graph remain on their original real contours.

The pair bath is split into the retained-core bath and the terms having at least one removed index. There are \(O(Nk)\) such terms. Their exponential is a holomorphic multiplier bounded by \(e^{CNk\|B_N\|_\infty}\). Holomorphy on mixed complex-core and real-exterior arguments is essential here; a bound only on the local core square would not suffice.

## Exact connector accounting

Keep these multipliers holomorphic while deforming the retained \(m\) interval variables. Apply (4) in each variable and expand the finite tensor product. A term with \(\ell\) connectors has at most \(\binom m\ell2^\ell\) choices. All its remaining variables already lie on \(\Gamma\).

The connectors require no additional pole-sensitive expansion. If \(X\) are the \(\ell\) connector variables and \(Y\) are the remaining variables on \(\Gamma\), the principal determinant factors exactly:

\[
\det K_q(X\cup Y)=\det K_q(Y)\,\mathcal R_X.
\tag{15}
\]

With \(s=|Y|\), one expression for the quotient is
\[
\mathcal R_X=
q^{s\ell+\ell(\ell-1)/2}(1-q)^{-\ell}
\prod_{\{x,x'\}\subset X}S_q(x/x')
\prod_{x\in X,y\in Y}S_q(x/y),
\]
where
\[
S_q(u)=\frac{(1-u)(1-u^{-1})}{(1-qu)(1-qu^{-1})}.
\]
Every denominator is separated from zero by the local-patch condition. The numerator vanishes harmlessly at collisions. Thus \(\mathcal R_X\) is holomorphic and bounded by \(e^{CN\ell}\). Splitting off the pair-bath terms meeting a connector costs a further \(e^{CN\ell\|B_N\|_\infty}\).

The final principal determinant has rank
\[
n=N-k-K-\ell,\qquad K\le2k.
\tag{16}
\]
Its contour is precisely \(\Gamma^n\). The old near-pole graph is unchanged, and no regulator loss is introduced by a connector. The contour Jacobian is carried once per variable in the original differential; it is not duplicated when a row or column is removed.

## Source comparison and summation

The old exterior variables have source at most \(NS_{\rm out}\) each, the \(K\) discarded real-core variables at most \(NS_{\rm real}\), and the connectors at most \(NS_{\rm conn}\). Keep the source, bath, and measure of the \(n\) good variables exactly. Compare their positive integral with \(Z_N^\Gamma\) by (11).

Including all minor factors, bath cross terms, contour lengths, label choices, and (14), a term with \((k,K,\ell)\) is bounded relative to \(Z_N^\Gamma\) by

\[
\exp\!\left\{
N\!\left[
k(S_{\rm out}-S_{\rm in})
+K(S_{\rm real}-S_{\rm in})
+\ell(S_{\rm conn}-S_{\rm in})
\right]
+CN(k+\ell)+C(k+\ell)\log N
\right\}.
\tag{17}
\]

Use \(K\le2k\) and choose \(C_0\) in (7) larger than the fixed linear cost in (17). For sufficiently large \(N\), each non-main term is bounded by \(e^{-cN(k+\ell)}Z_N^\Gamma\). The finite sum over all admissible \(k,K,\ell\) is bounded by a convergent geometric sum. The unique term with \(k=\ell=0\) is the full signed integral on \(\Gamma^N\). This proves (8), and (9) then proves (10).

## Open source domain near the real reference

The gap hypotheses have a nonempty open realization. Choose the fixed positive real \(g_*\) sufficiently large and put \(V_*(z)=g_*(z+z^{-1})\). At the real reference curve,
\[
S_{\rm in}\ge2g_*\cos b,\quad
S_{\rm real}\le2g_*,\quad
S_{\rm out},S_{\rm conn}\le2g_*\cos a.
\]
Consequently the two margins before the constant \(C_0\) are at least
\[
2g_*[3\cos b-2-\cos a],\qquad
2g_*[\cos b-\cos a],
\]
both strictly positive and arbitrarily large as \(g_*\) increases. Choose this reference once. For \(\|V-V_*\|_{\mathcal A}\) sufficiently small, \(\chi\) sufficiently close to the identity on the whole fixed interval \(I\), and a sufficiently small analytic pair bath, the constants stay bounded and both strict inequalities (7) persist. The endpoint connectors remain short and close to the original endpoints, so their source bound is preserved by continuity.

This is an open complex neighborhood of the leading potential, not a bounded one-body perturbation. For example it contains convergent series
\[
V(z)=g_*(z+z^{-1})
+\sum_{m\ge1}(u_mz^m+w_mz^{-m})
\]
with independent complex coefficients in a sufficiently small exponentially weighted absolute ball. Every displayed mode is multiplied by \(N\) in (2). Likewise, an infinite analytic pair-bath tail may be retained whenever its full norm on the mixed domain is small.

The global result is uniform on a smaller such neighborhood. Combining it with a near-identity equilibrium transport and the uniform complex-core estimate (9) supplies the complete conditional complex domain. Identifying the physically relevant rare Gaussian contour and averaging over it requires a further argument.
