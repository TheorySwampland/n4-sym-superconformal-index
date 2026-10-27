# Complete areal force and the canonical contact defect

Date: 2026-10-27. Batch 59, baseline `d809b33`. The exploration entry and original question were read in full. This note turns the eight-pole pattern at the scale-one canonical chemical point into an exact, nonzero bulk force defect. It treats both the original pair kernel and the permutation-reduced half-Haar integral. The latter distinction matters: the known areal construction uses the reduced saddle problem, rather than asserting that a uniform area distribution is stationary for the original symmetric pair potential.

The new result is an explicit contact equation whose integrated defect excludes every ordinary nonnegative stationary density with full support on this fixed parallelogram in the standard \(x\)-ordered half-Haar problem. For the uniform density, a central force circulation has magnitude \(\pi/15\). It does not determine original-cycle incidence, the signed index pressure, or the density of a contributing saddle.

## Full source and fixed chemical point

Use the chemical point certified in [the complete pole calculation](gravitational-chemical-pole-obstruction-58.md). With additive variables \(\delta,\sigma,\tau\),

\[
3\delta-\sigma-\tau=1,\qquad
\delta=a\sigma+b\tau,\qquad
1=h\sigma+k_0\tau,
\quad h=3a-1,\quad k_0=3b-1,
\tag{1}
\]

and its existing outward certificate gives

\[
-\frac{6601}{1000}<a<-\frac{6599}{1000},\qquad
\frac{4719}{10000}<b<\frac{4721}{10000}.
\tag{2}
\]

Set

\[
A_0=\operatorname{Im}(\sigma\overline\tau)>0,
\qquad
\mathcal P=\{u=x\sigma+y\tau:|x|,|y|<1/2\}.
\tag{3}
\]

The physical pair and its logarithmic derivative are

\[
W(u)=
\frac{\Gamma_e(\delta+u;\sigma,\tau)^3
      \Gamma_e(\delta-u;\sigma,\tau)^3}
     {\Gamma_e(u;\sigma,\tau)\Gamma_e(-u;\sigma,\tau)},
\qquad K(u)=\frac{W'(u)}{W(u)}.
\tag{4}
\]

No source mode is omitted. A zero of order \(m\) of \(W\) gives residue \(+m\) of \(K\); a pole gives the negative residue. Every such logarithmic singularity is locally integrable as a function of the two real coordinates. The force of the uniform areal probability distribution is consequently the well-defined area convolution

\[
F_{\rm full}(u)=\int_{-1/2}^{1/2}\!\int_{-1/2}^{1/2}
K(u-x'\sigma-y'\tau)\,dx'\,dy'.
\tag{5}
\]

The integral is a Lebesgue integral of a locally integrable complex function, not a deformation of the original gauge cycle. It defines the proposed continuum force that a contact-free force limit of the uniform ansatz would have to reproduce.

## Exact divisor equation

Let \(\mathscr V\) be the divisor of \(W\) in the open difference parallelogram \(\mathcal P-\mathcal P\), and write each point as \(v=X_v\sigma+Y_v\tau\), with signed order \(m_v\). For a density \(\rho(x,y)\) supported on the coordinate square, extended by zero outside it, put

\[
F_\rho(u)=\int K(u-x'\sigma-y'\tau)\rho(x',y')\,dx'\,dy'.
\]

The distribution identity \(\partial_{\bar u}(1/u)=\pi\delta_0\) gives, inside \(\mathcal P\),

\[
\boxed{
\partial_{\bar u}F_\rho(x\sigma+y\tau)
=\frac\pi{A_0}\sum_{v\in\mathscr V}
m_v\rho(x-X_v,y-Y_v).
}
\tag{6}
\]

The Jacobian of \((x,y)\mapsto u\) has absolute value \(A_0\); its orientation is negative. This accounts for the positive density factor in (6). Poles outside the difference domain cannot enter the convolution at an interior point. Holomorphic terms in the logarithmic derivative contribute zero to its \(\bar\partial\) derivative.

The complete list in this domain is finite:

| Kind | Coordinate representative \((X,Y)\) | Order | Opposite included |
| --- | --- | --- | --- |
| Vector origin | \((0,0)\) | \(+2\) | Already counted |
| Vector translate | \((20+h,k_0),(21+h,k_0),(41+2h,2k_0),(42+2h,2k_0)\) | \(+1\) | Yes |
| Chiral pole | \((-a-6,-b),(-a-7,-b),(-a-27-h,-b-k_0),(-a-28-h,-b-k_0)\) | \(-3\) | Yes |
| Chiral zero | \((13+2a,2b),(14+2a,2b)\) | \(+3\) | Yes |

The chiral list and absence of cancellations are established in the preceding pole note. For completeness, the vector factor is

\[
\frac1{\Gamma_e(u)\Gamma_e(-u)}
=-e^{-2\pi iu}\theta(e^{2\pi iu};p)\theta(e^{2\pi iu};q).
\tag{7}
\]

Its first family has coordinates \((l+jh,jk_0)\). The bound (2) forces \(j=0,\pm1,\pm2\) in the difference domain. For \(j=1\), only \(l=20,21\) occur; for \(j=2\), only \(l=41,42\) occur. The negative values give their opposites. At \(j=0\), only the origin is interior. The second family has coordinates \((jh,l+jk_0)\); because \(|h|>20\), only its origin is interior. Thus the table contains all 21 distinct divisor locations, including the origin's double order.

## Exact permutation reduction

Let \(c_\tau=2\pi i/\tau\). On the original real integration cube, factor each full pair as

\[
W(u)=
(1-e^{c_\tau u})(1-e^{-c_\tau u})\,B(u),
\qquad B(u)=B(-u).
\tag{8}
\]

The apparent singularity of \(B\) at zero is removable. Expanding one Vandermonde and permuting the integration variables proves the exact identity

\[
\frac1{N!}\int\prod_{i<j}W(u_i-u_j)\,d^Nu
=\int\prod_{i<j}(1-e^{c_\tau(u_i-u_j)})B(u_i-u_j)\,d^Nu.
\tag{9}
\]

The physical Cartan factor multiplies both sides and is unchanged. The integrals in (9) have the same value but different pointwise saddle equations. This is the reduction used in [Choi–Jeong–Kim–Lee, section 2, equations (2.3)–(2.16)](https://arxiv.org/html/2111.10720v2#S2). Their areal construction additionally requires the relevant logarithmic potentials to be free of branch points in the proposed support. Here the actual source violates that condition, and the calculation below retains its divisor contributions explicitly.

For the proposed areal configuration, order labels so that \(x_i>x_j\) when \(i<j\). Relative to the full force, the removed factor has the following ordered logarithmic derivative:

\[
R(u)=
\begin{cases}
\displaystyle\frac{c_\tau}{e^{c_\tau u}-1},&x>0,\\[6pt]
\displaystyle\frac{c_\tau e^{c_\tau u}}{e^{c_\tau u}-1},&x<0,
\end{cases}
\quad u=x\sigma+y\tau.
\tag{10}
\]

Its jump from \(x<0\) to \(x>0\) is \(-c_\tau\). Each meromorphic part has residue one at \(u=n\tau\). Since

\[
\partial_{\bar u}x=-\frac\tau{2iA_0},
\]

the full distributional derivative, including the jump, is

\[
\partial_{\bar u}R
=\pi\sum_{n\in\mathbb Z}\delta_{n\tau}
+\frac\pi{A_0}\delta(x).
\tag{11}
\]

For an interior point of the coordinate square, convolution with \(\rho\) receives only the \(n=0\) point term. Write \(M_\rho(x)=\int\rho(x,y')\,dy'\). The reduced force

\[
F_{\rm half,\rho}(u)=F_\rho(u)-\int R(u-x'\sigma-y'\tau)\rho(x',y')\,dx'\,dy'
\]

therefore satisfies the exact contact equation

\[
\boxed{
\partial_{\bar u}F_{\rm half,\rho}
=\frac\pi{A_0}
\left[\sum_{v\in\mathscr V}m_v\rho(x-X_v,y-Y_v)
-\rho(x,y)-M_\rho(x)\right].
}
\tag{12}
\]

This is a necessary local equation for a stationary reduced areal density whose force is given by this convolution. It is not sufficient: the remaining holomorphic part of the force, support boundary, positivity of a proposed density, and original-cycle participation must also be determined. The row-marginal term in (12) is essential; merely halving the zero at the origin gives the wrong equation.

## Exclusion of a full-support density

Each nonzero horizontal row of the divisor table has exactly two representatives whose \(X\) coordinates differ by one, one in \((-1,0)\) and the other in \((0,1)\). For almost every \(x\in(-1/2,1/2)\), precisely one of these two representatives has \(|x-X|<1/2\). Consequently the column sum relevant to (12) is independent of \(x\). With \(k=k_0\), define

\[
\begin{aligned}
\mathfrak c(y)={}&
\mathbf1_{|y-k|<1/2}+\mathbf1_{|y+k|<1/2}
+\mathbf1_{|y-2k|<1/2}+\mathbf1_{|y+2k|<1/2}\\
&-3\bigl(
\mathbf1_{|y-b|<1/2}+\mathbf1_{|y+b|<1/2}
+\mathbf1_{|y-(b+k)|<1/2}+\mathbf1_{|y+(b+k)|<1/2}
\bigr)\\
&+3\bigl(\mathbf1_{|y-2b|<1/2}+\mathbf1_{|y+2b|<1/2}\bigr).
\end{aligned}
\tag{13}
\]

The origin contributes two; the two removed terms in (12) subtract two after integration over the square. Since \(k=3b-1\) and \(4/9<b<1/2\), all breakpoints in the following table are strictly ordered. Here \(s=|y|\); boundary lines have measure zero.

| Interval for \(s\) | \(\mathfrak c(y)\) |
| --- | --- |
| \(0<s<1/2-b\) | \(-4\) |
| \(1/2-b<s<1/2-k\) | \(-1\) |
| \(1/2-k<s<2k-1/2\) | \(-2\) |
| \(2k-1/2<s<b+k-1/2\) | \(-1\) |
| \(b+k-1/2<s<2b-1/2\) | \(-4\) |
| \(2b-1/2<s<1/2\) | \(-1\) |

In particular,

\[
-4\le\mathfrak c(y)\le-1\quad\text{almost everywhere},
\qquad
\int_{-1/2}^{1/2}\mathfrak c(y)\,dy=-2.
\tag{14}
\]

Let \(\rho\ge0\) have mass one on the square. The divisor is symmetric under \(v\mapsto-v\). Integrating (12), changing variables in its translated density terms, and using \(\int\rho=\int M_\rho=1\) therefore gives

\[
\boxed{
\int_{\mathcal P}\partial_{\bar u}F_{\rm half,\rho}(u)\,dA(u)
=\pi\int_{-1/2}^{1/2}\!\int_{-1/2}^{1/2}
\rho(x,y)\mathfrak c(y)\,dx\,dy
\in[-4\pi,-\pi].
}
\tag{15}
\]

All derivatives here are the interior distributions represented by the integrable right side of (12). Equation (15) rules out \(F_{\rm half,\rho}=0\) almost everywhere on \(\mathcal P\). In particular, no nonnegative density that is positive almost everywhere throughout this parallelogram can satisfy the ordinary stationary-force equation on its support. For bounded densities, the force is continuous; a stationary density with full topological support is likewise excluded. This conclusion is stronger than the failure of the uniform ansatz: changing its positive weights while retaining the full support cannot repair the force.

The argument does not exclude a proper support with holes or a different boundary, since its force need not vanish on the unused part of \(\mathcal P\). Nor does it exclude a limiting contact current that changes the ordinary convolution law (12). A different assignment of the nonsymmetric half-Haar labels can change the reduced force; the exclusion is for the standard ordering used above.

## A nonzero uniform bulk defect

Take \(\rho=1\) on the square. Consider the strictly interior rectangle

\[
\mathcal C=\{u=x\sigma+y\tau:|x|<1/12,\ |y|<1/40\}.
\tag{16}
\]

For every \(u\in\mathcal C\), exactly five divisor locations have \(u-v\in\mathcal P\): the origin, the two vector zeros

\[
v=\pm[(21+h)\sigma+k_0\tau],
\]

and the two chiral poles

\[
v=\pm[(-a-7)\sigma-b\tau].
\]

All other rows of the table are absent throughout this rectangle. The rational bounds (2) suffice for the inclusions and exclusions; the smallest coordinate clearance is at least \(29/10000\). The new [rational contact check](gravitational-areal-contact-force-certificate-59.py) verifies these finite inequalities and records the result in [its output](gravitational-areal-contact-force-certificate-59.json), without rerunning the earlier chemical certificate.

The signed order sum is consequently

\[
2+1+1-3-3=-2.
\]

Equations (6) and (12) give the exact bulk identities

\[
\boxed{
\partial_{\bar u}F_{\rm full}=-\frac{2\pi}{A_0},
\qquad
\partial_{\bar u}F_{\rm half}=-\frac{4\pi}{A_0}
\quad\text{throughout }\mathcal C.
}
\tag{17}
\]

Thus the nonstationarity survives the actual permutation reduction. It is not the generic full-Haar objection already accounted for by that reduction.

Give \(\partial\mathcal C\) its positive complex-plane orientation. Its area is \(A_0/120\), so Cauchy–Green gives

\[
\boxed{
\oint_{\partial\mathcal C}F_{\rm half}(u)\,du
=-\frac{\pi i}{15}.
}
\tag{18}
\]

In particular,

\[
\sup_{\partial\mathcal C}|F_{\rm half}|
\ge\frac\pi{5|\sigma|+\tfrac32|\tau|}
>\frac{36\pi}{37}>3.
\tag{19}
\]

The last inequality uses \(|\sigma|<1/18\), \(|\tau|<1/2\), which follow directly from the saved additive-potential enclosure. No numerical saddle solve enters this lower bound. This is the normalized continuum force; the corresponding unnormalized particle force has leading scale \(N\) if its force limit commutes with the areal approximation.

## What a continuation must supply

The full index is still analytic at the strict chemical point. Equations (12)–(19) instead constrain how an attempted areal construction could represent it. The uniform parallelogram has an explicit bulk defect, and changing its nonnegative density while keeping full support cannot remove that defect. A successful construction must change the support, supply a nontrivial limiting contact current, or use another saddle and cycle.

In particular, weak convergence of eigenvalues to the uniform parallelogram alone cannot identify the finite-rank force limit near the chiral divisors. Close particle pairs may create contact contributions not captured by (5). No exclusion of such a critical sequence is inferred without the additional force-integrability or contact control. Likewise a nonzero continuum force does not bound the original integral: the exact permutation identity preserves all cancellation, and the net contribution of the repaired cycle remains to be estimated.
