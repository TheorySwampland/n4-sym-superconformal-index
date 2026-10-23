# Endpoint Taylor remainder in the weighted force norm

Date: 2026-10-23. The endpoint disk

\[
 |b-b_0|\le d=0.005
\tag{1}
\]

preserves the complete analytic force domain and all six shifted Cauchy branches. On the Newton ball of radius \(r=2\times10^{-6}\), a degree-four Taylor expansion of the force in \(b-b_0\) has full derivative remainder below \(2.351973\times10^{-7}\) in the weighted operator norm. This is an analytic remainder certificate, not a Newton existence conclusion.

The [script](finite-beta-endpoint-taylor-remainder-36.py) and [result](finite-beta-endpoint-taylor-remainder-36.json) use one bounded 128-bit Arb calculation. They reuse the established bound \(M_R<791\) for the complete smooth remainder on \(2b_0E_{1.55}\) from the [force residual certificate](finite-beta-one-cut-residual-enclosure-35.md); that computation is not repeated.

## Endpoint disk

Use \(\rho=1.2\), \(R_o=1.3\), \(R_y=1.5\), and \(R_s=1.55\). Write the semiaxes of \(E_t\) as \(A_t=(t+t^{-1})/2\), \(B_t=(t-t^{-1})/2\).

For \(x\in E_{R_o}\), \(y\in E_{R_y}\), convexity gives \((x-y)/2\in E_{R_y}\). In the elliptic norm of \(E_{R_s}\), multiplication by \(b/b_0\) therefore obeys

\[
 \left\|(b/b_0)u\right\|_{E_{R_s}}
 \le\frac{A_{R_y}}{A_{R_s}}
 +\frac{dA_{R_y}}{|b_0|B_{R_s}}
 <0.998222991<1.
\tag{2}
\]

Thus \(b(x-y)\) remains in the previously certified smooth domain. The factor \(\sqrt2\) needed for a componentwise rectangle does not appear for the complex disk (1).

For each exact pole \(z_*\in\{\pm\alpha,\pm b_v,\pm2b_v\}\),

\[
 \left|\frac{z_*}{b}-\frac{z_*}{b_0}\right|
 \le\frac{|z_*|d}{|b_0|(|b_0|-d)}.
\tag{3}
\]

Subtracting this bound and \(B_{R_o}\) from \(|\Im(z_*/b_0)|\) leaves a margin greater than \(0.01143104860\) for every pole. Consequently \(Q(x-z_*/b)\), on its physical branch \(|Q|<1\), remains holomorphic throughout (1) and \(E_{R_o}\). The six pole terms are kept exactly. The source \(-bg\sin(bx)\), with the fixed exact \(g=c_1-1/4\), is entire in \(b\); it creates no additional endpoint restriction.

## Banach majorant

Use the input and output spaces of the [Newton map](finite-beta-one-cut-newton-enclosure-35.md):

\[
 \|(\eta,h)\|_X=|\eta|+\sum_{j\ge1}|h_j|\rho^{2j},
 \qquad \|f\|_Y=\sum_{k\ge0}|f_k|\rho^{2k}.
\tag{4}
\]

For an odd analytic function bounded by \(M\) on \(E_{R_o}\), its odd Chebyshev coefficient norm is at most

\[
 C_YM,\qquad C_Y=\frac{2}{R_o(1-(\rho/R_o)^2)}=10.4.
\tag{5}
\]

With \(B=|b_0|+d\), the complete force at the exact represented density has the uniform majorant

\[
 \begin{aligned}
 M_F\le{}&\sum_j|a_j^0|R_o^{2j+1}+5\sum_j|a_j^0|
 +\frac{BM_R}{4}\sum_j(2j+1)|a_j^0|\\
 &+B|g|\cosh\big((|\Im b_0|+d)A_{R_o}
 +( |\Re b_0|+d)B_{R_o}\big)
 <882.978053.
 \end{aligned}
\tag{6}
\]

Hence \(\sup_{|b-b_0|\le d}\|\mathcal F(b,a^0)\|_Y<9182.971746=:M_Y\). All complete products and pole terms are included in this bound.

Let \(\mathcal K(b)\) be the compact, nonprincipal density-to-force operator. Its column \(j\ge1\) has \(E_{R_o}\) bound \(5+BM_R(2j+1)/4\). After division by the input weight, the largest column occurs among \(j=1,2,3\); thereafter both terms decrease. Their maximum is below 515. Thus

\[
 \sup_{|b-b_0|\le d}\|\mathcal K(b)\|_{\ell^1_\rho\to Y}
 \le5356=:M_K.
\tag{7}
\]

The principal density term is independent of \(b\) and has no Taylor remainder.

## Correlated Taylor remainder

For any Banach-valued holomorphic function bounded by \(M\) on the disk of radius \(d\), Cauchy's estimate bounds its Taylor coefficient of order \(n\) by \(M/d^n\). If \(s=r/d<1\), the remainder after degree four and its derivative satisfy

\[
 \|R_4\|\le M\frac{s^5}{1-s},
 \qquad
 \|R_4'\|\le\frac Md
 \frac{s^4(5-4s)}{(1-s)^2}.
\tag{8}
\]

These estimates apply after the Fourier transform and any fixed linear preconditioner. The same endpoint variable must remain shared through those operations; replacing the individual sample values by independent endpoint intervals would lose the correlation being retained by the Taylor polynomial.

At \(r=2\times10^{-6}\), \(s=0.0004\), equations (6)–(8) give:

| Remainder | Weighted operator bound |
|---|---:|
| Endpoint column at the reference density | \(2.351969698\times10^{-7}\) |
| Density columns | \(5.486739\times10^{-14}\) |
| Mixed endpoint-density derivative | \(1.371795\times10^{-7}\) |

The mixed bound is multiplied by the density displacement, which is at most \(r\). Adding all three contributions bounds the full Jacobian remainder by \(2.351973\times10^{-7}\). If the chosen preconditioner is independently shown to have norm at most three, the preconditioned contribution is below \(7.055920\times10^{-7}\). The preconditioner-norm premise is conditional, not a new inverse certificate.

The finite Taylor coefficients still require their own ball enclosures, quadrature and product-error accounting. This note supplies the analytic endpoint disk and the common infinite Taylor remainder; it does not substitute a coarse majorant for the small finite derivative defect or the actual preconditioned residual.
