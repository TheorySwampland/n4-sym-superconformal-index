# Complete native creation as a weighted shuffle

Date: 2026-10-22. A complete finite-rank creation coefficient has an exact decomposition into a canonical row-run coefficient and a finite weighted shuffle sum. The canonical coefficient and its inverse have joint coefficient norms bounded by \(\exp(O_{H,U}(N))\), uniformly in the source degree and both endpoint partitions. Thus this normalization changes the grouped endpoint majorant only by a common background factor. The remaining shuffle sum has not been bounded with a source constant below the previous threshold. The derivation awaits independent review.

## Balanced creation coefficient

Use the notation of [the finite paired Pieri calculation](ward-node-paired-pieri-amplification.md):

\[
g_{N,\nu}=D_{N,\nu}/b_\nu,
\qquad A_N=G_N^{-1}M_N^{\mathsf T}G_N,
\qquad G_N=\operatorname{diag}(g_{N,\nu}).
\]

All Gram coefficients are holomorphic and nonzero on the strict native bidisk and have constant term one. Take their analytic square roots with constant term one and set

\[
\widetilde M_N=G_N^{1/2}M_NG_N^{-1/2},
\qquad
\widetilde A_N=\widetilde M_N^{\mathsf T}.
\tag{1}
\]

The transpose is bilinear; it does not conjugate either native parameter. For a legal addition at row \(i\), the balanced edge is

\[
\widetilde M_{\mu+\mathbf1_i,\mu}
=\prod_{j<i}\sqrt{F(\mu_j-\mu_i,i-j)}
 \prod_{j>i}\sqrt{F(\mu_i-\mu_j+1,j-i)},
\qquad
F(a,d)=\frac{(1-h^au^{d-1})(1-h^{a-1}u^{d+1})}
{(1-h^au^d)(1-h^{a-1}u^d)}.
\tag{2}
\]

Every displayed square root has constant term one. In (2), all arguments satisfy \(a,d\ge1\).

Fix partitions \(\nu\subseteq\lambda\), with at most \(N\) rows, and put

\[
r_i=\lambda_i-\nu_i,\qquad r=\sum_i r_i.
\]

The canonical creation path first adds all \(r_1\) boxes in row one, then all \(r_2\) boxes in row two, and so forth. This path is legal because the completed upper row has its final length. Denote its balanced weight by \(C_{\lambda\nu}\). Writing \(g_{ij}=\nu_i-\nu_j\) and \(d=j-i\), its complete endpoint formula is

\[
C_{\lambda\nu}^{\,2}
=\prod_{i<j}
 \left[\prod_{a=g_{ij}+1}^{g_{ij}+r_i}F(a,d)\right]
 \left[\prod_{a=g_{ij}+r_i-r_j+1}^{g_{ij}+r_i}F(a,d)\right].
\tag{3}
\]

An empty product is one. The lower endpoint in the second product is at least one because \(\lambda_i\ge\lambda_j\).

## Static inversion factor

Label the added boxes by \((i,a)\), where \(1\le a\le r_i\), in their fixed order within each row. Legal creation paths are the standard tableaux of the skew diagram \(\lambda/\nu\), or equivalently their row words. For \(i<j\), call \(((i,a),(j,b))\) an inversion when the lower-row box \((j,b)\) occurs first. Put

\[
\Delta=\nu_i-\nu_j+a-b,\qquad d=j-i.
\]

Every legal inversion has \(\Delta\ge1\). Indeed, when the lower box is added, suppose \(k<a\) upper-row boxes have already been added. Legality gives \(\nu_i+k-\nu_j-(b-1)\ge1\), hence \(\Delta\ge1\).

For two adjacent legal additions at rows \(i<j\), the ratio of the weight in upper-first order to the weight in lower-first order is

\[
\frac{F(\Delta+1,d)}{F(\Delta,d)}.
\]

All other row-pair factors agree. The balanced endpoint Gram factor also agrees, so this ratio holds in the balanced gauge. Sorting a lower-first adjacent pair into upper-first order preserves legality: adding a lower row cannot have enabled the upper addition, and moving the upper addition earlier cannot invalidate the lower addition. Repeated sorting reaches the canonical path and removes each inversion exactly once. Consequently

\[
\boxed{
(\widetilde M_N^{\,r})_{\lambda\nu}
=C_{\lambda\nu}\,\Psi_{\lambda\nu},
\qquad
\Psi_{\lambda\nu}
=\sum_{\sigma\in\operatorname{SYT}(\lambda/\nu)}
 \prod_{((i,a),(j,b))\in\operatorname{Inv}(\sigma)}
 \frac{F(\nu_i-\nu_j+a-b,j-i)}
      {F(\nu_i-\nu_j+a-b+1,j-i)}.
}
\tag{4}
\]

Thus every factor in the sum is static: it depends on the two labeled boxes, not on the sequence of adjacent swaps used to sort the path.

## Uniform canonical bound

Let \(\|\cdot\|_{H,U}\) denote the joint Taylor coefficient norm at strict radii \(0<H,U<1\). The exact one-variable numerator norm is

\[
\phi(x)=\|(1-z)^{1/2}\|_x=2-\sqrt{1-x},
\qquad
\|(1-z)^{-1/2}\|_x=(1-x)^{-1/2}.
\]

Define the convergent products

\[
\begin{aligned}
\Lambda_+(H,U)
&=\prod_{a,d\ge1}
\frac{\phi(H^aU^{d-1})\phi(H^{a-1}U^{d+1})}
{\sqrt{(1-H^aU^d)(1-H^{a-1}U^d)}},\\
\Lambda_-(H,U)
&=\prod_{a,d\ge1}
\frac{\phi(H^aU^d)\phi(H^{a-1}U^d)}
{\sqrt{(1-H^aU^{d-1})(1-H^{a-1}U^{d+1})}}.
\end{aligned}
\tag{5}
\]

No monomial in these products equals one. Their sums over \((a,d)\) are finite, proving convergence at strict radii.

During one complete run of additions in a fixed row, every upper-side pair \((a,d)\) occurs at most once: \(d\) fixes the other row, while \(a\) decreases by one at each addition. The same holds on the lower side, where \(a\) increases by one. Formula (2) therefore bounds the balanced weight of an entire row run by \(\Lambda_+^2\), regardless of its length. Its reciprocal is bounded by \(\Lambda_-^2\). There are at most \(N\) canonical row runs, so

\[
\boxed{
\|C_{\lambda\nu}\|_{H,U}\le\Lambda_+^{2N},
\qquad
\|C_{\lambda\nu}^{-1}\|_{H,U}\le\Lambda_-^{2N}.
}
\tag{6}
\]

These are common rank-linear background costs, rather than costs paid at every source box. In particular, for the grouped endpoint majorants

\[
\begin{aligned}
B_{N,r}&=\sup_\nu\sum_{\lambda:\,|\lambda|-|\nu|=r}
 \|(\widetilde M_N^r)_{\lambda\nu}\|_{H,U}^{\,2},\\
T_{N,r}&=\sup_\nu\sum_{\lambda:\,|\lambda|-|\nu|=r}
 \|\Psi_{\lambda\nu}\|_{H,U}^{\,2},
\end{aligned}
\]

one has

\[
B_{N,r}\le\Lambda_+^{4N}T_{N,r},
\qquad
T_{N,r}\le\Lambda_-^{4N}B_{N,r}.
\tag{7}
\]

This comparison concerns grouped endpoint majorants only. It does not assert that either majorant is necessary for bounding the signed physical trace.

## Actual thermal packet

Retain the actual diagonal thermal density from [the native layer packet](corner-native-layer-source-packet.md):

\[
\mathcal S_{N,r}
=W_N\operatorname{Tr}(q^{\mathsf D}D_NA_N^rM_N^r),
\qquad
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty}.
\]

The diagonal similarity in (1) commutes with \(q^{\mathsf D}D_N\). Before any coefficient norm is taken, (4) therefore gives the exact signed identity

\[
\boxed{
\frac{\mathcal S_{N,r}}{W_N}
=\sum_{\ell(\nu)\le N}q^{|\nu|}D_{N,\nu}
 \sum_{\substack{\lambda\supseteq\nu\\
                  \ell(\lambda)\le N\\
                  |\lambda|-|\nu|=r}}
 C_{\lambda\nu}^{\,2}\Psi_{\lambda\nu}^{\,2}.
}
\tag{8}
\]

The squares in (8) are algebraic squares, not squared moduli. Both endpoint summation and the base-partition thermal sum can still cancel.

For example, the sufficient shuffle estimate

\[
T_{N,r}\le N^{2r}K_\theta^{2r}
\tag{9}
\]

would imply a bound for the full joint coefficient norm of the actual packet:

\[
\|\mathcal S_{N,r}\|_{Q,H,U}
\le A_{\theta,N}(N^2K_\theta^2)^r,
\qquad
\log A_{\theta,N}=O_\theta(N).
\tag{10}
\]

Indeed, the density bound already proved in the layer packet is

\[
\sup_{N,\nu}\|D_{N,\nu}\|_{H,U}
\le D_+(H,U)
=\prod_{a,d\ge0}\frac{1+H^aU^{d+1}}{1-H^{a+1}U^d}.
\]

One may take

\[
A_{\theta,N}
=\frac{D_+(H,U)\Lambda_+(H,U)^{4N}}
{(Q;Q)_\infty(U;U)_\infty(H;H)_\infty}.
\tag{11}
\]

An additional subquadratic rank prefactor in (9) would also suffice. For \(H=e^{-\beta}\), the sought improvement is a source bound with

\[
\log K_\theta\le\frac{A}{\beta}+O(\log\theta),
\qquad A<\frac{\pi^2}{2},
\tag{12}
\]

so that the paired source cost has leading constant strictly below \(\pi^2\). No estimate (9) with (12) is proved here. Moreover, (9) is only sufficient for the physical trace: taking the two sums in (8) before absolute values could give a stronger result.

## Exchange-kernel form and remaining estimate

For a legal inversion put \(z=h^\Delta u^d\). Its factor in (4) reduces to

\[
\frac{F(\Delta,d)}{F(\Delta+1,d)}
=\frac{(1-hz)(1-z/u)(1-uz/h)}
       {(1-hz/u)(1-uz)(1-z/h)}.
\tag{13}
\]

The symbols involving \(h^{-1}\) or \(u^{-1}\) in this display are harmless shorthand: \(\Delta,d\ge1\) makes every substituted denominator monomial have positive degree. Thus (13) introduces no extra pole in the strict native bidisk.

Equivalently, define the rational exchange kernel

\[
\omega(z)=\frac{(1-hz)(1-z/u)}{(1-z)(1-hz/u)}.
\]

Then the right side of (13) is \(\omega(z)/\omega(z^{-1})\). Its three numerator parameters are \(h,u^{-1},u/h\), whose product is one, and the denominator parameters are their reciprocals. This is a precise exchange-kernel reformulation of the weighted shuffle. It is not a single-ratio symmetrizer giving an immediate elementary \(q\)-factorial evaluation. No unrestricted permutation formula or norm estimate is inferred from this observation.

There is also a direct two-factor expression for the complete full-column endpoint \(\lambda=\nu+(1^N)\). Put

\[
x_i=h^{\nu_i}u^{N-i},\qquad
K(z)=\frac{(1-(h/u)z)(1-uz)}{(1-hz)(1-z)}.
\]

For \(i<j\), the two additions contribute the pair factor \(F(\nu_i-\nu_j+1,j-i)=K(x_i/x_j)\) when \(i\) occurs first, and \(F(\nu_i-\nu_j,j-i)=K(x_j/x_i)\) when \(j\) occurs first. Therefore

\[
\boxed{
(\widetilde M_N^{\,N})_{\nu+(1^N),\nu}
=\sum_{\sigma\text{ legal}}\prod_{p<q}
K(x_{\sigma_p}/x_{\sigma_q}).
}
\tag{14}
\]

Here each row occurs once and the sum retains its partition-legality constraint. Formula (14) is an exact complete-column symmetrizer, with no coefficient-norm claim. Only the legal specializations are used.

The unresolved term is now explicit: the complete sum \(\Psi_{\lambda\nu}\), followed by the grouped endpoint sum in (9), or directly the signed thermal expression (8). Canonical normalization has removed all source-degree dependence from its own cost. A strict improvement still requires cancellation or an amortized estimate within the complete shuffle sum.
