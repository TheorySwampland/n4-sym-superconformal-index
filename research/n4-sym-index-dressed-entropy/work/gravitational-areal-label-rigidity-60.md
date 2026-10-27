# Label rigidity and the analytic-density obstruction

Date: 2026-10-27. Batch 60, clean baseline `7cf92a3`. The exploration entry and original question were read in full. The [complete contact equation](gravitational-areal-contact-force-59.md) excluded every ordinary full-support density for the standard ordered half-Haar problem. This note allows a general smooth continuum assignment of the labels. It proves that such an assignment is necessarily one of the two monotone horizontal orders. The forward order remains impossible. For the reverse order, an exact one-dimensional equation excludes every real-analytic marginal in \(y\), including marginals that vanish to infinite order at the outer boundary.

These are necessary conditions on an ordinary continuum force limit. They do not exclude a nonsmooth label assignment, a nonanalytic density, a proper support, or an additional limiting contact current. They do not estimate the signed index.

## Original kernel and regular label rank

Use the actual scale-one chemical point and notation of the preceding note:

\[
u=x\sigma+y\tau,\qquad
\mathcal P=\{|x|,|y|<1/2\},\qquad
A_0=\operatorname{Im}(\sigma\overline\tau)>0,
\]
\[
3\delta-\sigma-\tau=1,\qquad
\delta=a\sigma+b\tau,\qquad
k=3b-1,
\qquad \frac{4719}{10000}<b<\frac{4721}{10000}.
\tag{1}
\]

The full pair is \(W(u)\) of that note, and \(K=W'/W\) includes every physical source mode. Let \(\rho\) be a bounded nonnegative probability density on the coordinate square, positive almost everywhere there and extended by zero outside. Assume its marginal in \(x\)

\[
M(x)=\int_{-1/2}^{1/2}\rho(x,y)\,dy
\tag{2}
\]

is continuous and strictly positive on the open interval. These assumptions hold, for example, for a continuous strictly positive density on the closed square. The theorem does not require a positive lower bound uniform up to its boundary.

A regular continuum label rank is a real function \(r\in C^1(\mathcal P;(0,1))\) whose distribution under \(\rho\,dx\,dy\) is uniform:

\[
\int_{\{r<t\}}\rho\,dx\,dy=t,
\qquad 0<t<1.
\tag{3}
\]

This is the continuum version of assigning every ordered particle one distinct normalized rank. It is an additional regularity assumption on that assignment, not a consequence of weak convergence of an unlabeled empirical measure. The convention is that the removed factor is the first branch of equation (10) of the preceding note when \(r(u)>r(v)\). Thus the standard ordering corresponds to the increasing rank of \(x\).

Set

\[
c_\tau=\frac{2\pi i}{\tau},\qquad
R_0(w)=\frac{c_\tau}{e^{c_\tau w}-1}.
\tag{4}
\]

For arbitrary ranks, the removed logarithmic derivative is exactly
\(R_0(u-v)+c_\tau\mathbf1_{r(u)<r(v)}\). Ties have zero measure by (3). The ordinary reduced force is therefore

\[
F_{r,\rho}(u)
=\int_{\mathcal P}[K(u-v)-R_0(u-v)]\rho(v)\,dx_vdy_v
-c_\tau[1-r(u)].
\tag{5}
\]

No new contour deformation or replacement of the pair potential enters (5). It merely retains the actual order-dependent factor in the exact permutation reduction. Stationarity in this note means that (5) vanishes almost everywhere throughout the full support.

## Exact rank equation

Let

\[
(\mathcal D\rho)(x,y)
=\sum_{v\in\mathscr V}m_v\rho(x-X_v,y-Y_v)
\tag{6}
\]

be the complete 21-location divisor operator from the preceding note. All its coefficients and density values are real. On the interior of the square, the only pole of \(R_0\) that contributes to convolution is its residue-one pole at the origin. Consequently

\[
\partial_{\bar u}F_{r,\rho}
=\frac\pi{A_0}(\mathcal D\rho-\rho)
+c_\tau\partial_{\bar u}r.
\tag{7}
\]

Since

\[
\partial_{\bar u}r
=\frac{-\tau r_x+\sigma r_y}{2iA_0},
\]

ordinary stationarity gives

\[
\boxed{\quad
r_x-\frac\sigma\tau r_y=\mathcal D\rho-\rho.
\quad}
\tag{8}
\]

The imaginary part of \(\sigma/\tau\) is \(A_0/|\tau|^2>0\). Taking imaginary parts in (8), then using the continuity of the derivatives of \(r\), proves

\[
r_y=0,\qquad r(x,y)=R(x),\qquad
R'(x)=\mathcal D\rho(x,y)-\rho(x,y)
\quad\text{almost everywhere}.
\tag{9}
\]

Thus a smooth relabeling cannot absorb the contact defect through a vertical variation of the ranks.

There are only two possible functions \(R\). First, \(R'\) cannot vanish at an interior point \(x_0\). If it did, the image of \((x_0-\varepsilon,x_0+\varepsilon)\) would have length \(o(\varepsilon)\). Its \(M(x)dx\) mass is at least \(c\varepsilon\) for some \(c>0\), by the assumed positive continuity of \(M\). But (3) bounds that mass by the length of the image interval, a contradiction. Continuity of \(R'\) now makes its sign constant. Uniform pushforward and monotonicity give

\[
\boxed{
R(x)=\int_{-1/2}^{x}M(s)\,ds
\quad\text{or}\quad
R(x)=\int_x^{1/2}M(s)\,ds.
}
\tag{10}
\]

In particular \(R'=M\) or \(R'=-M\). This argument rules out smooth folds of the rank coordinate: their turning point would concentrate more rank mass than the uniform distribution permits. It does not rule out discontinuous or singular assignments.

The increasing choice is exactly the standard problem already excluded by the negative integrated defect in batch 59. The decreasing choice is a different reduced saddle problem and cannot be discarded just by applying that same integrated calculation.

## One-dimensional equation for the reverse order

Write

\[
g(y)=\int_{-1/2}^{1/2}\rho(x,y)\,dx,
\qquad g(y)=0\text{ for }|y|\ge1/2.
\tag{11}
\]

The two horizontal representatives of each nonzero divisor row differ by one and tile the source interval when integrated in \(x\). This exact tiling, rather than any periodicity assumption on \(\rho\), reduces (9) to

\[
\mathcal L g=+1\quad\text{for increasing ranks},
\qquad
\mathcal L g=-1\quad\text{for decreasing ranks},
\tag{12}
\]

where

\[
\begin{aligned}
(\mathcal Lg)(y)={}&g(y)
+g(y-k)+g(y+k)+g(y-2k)+g(y+2k)\\
&-3\{g(y-b)+g(y+b)+g(y-b-k)+g(y+b+k)\}\\
&+3\{g(y-2b)+g(y+2b)\}.
\end{aligned}
\tag{13}
\]

All equations are on \((-1/2,1/2)\), with the zero extension in (11). The normalization is \(\int g=1\). The operator retains the complete vector and chiral divisor, including their multiplicities. In particular the reverse equation is not obtained by changing the sign of the full pair kernel.

The operator is symmetric on the interval. Its action on the constant function is \(\mathcal L1=1+\mathfrak c(y)\), with \(\mathfrak c\) the exact six-band function of batch 59. Hence \(\mathcal L1\le0\), immediately contradicting the increasing equation for any nonnegative normalized \(g\). For decreasing ranks, the integrated necessary condition is instead

\[
\int g(y)\mathfrak c(y)\,dy=-2,
\tag{14}
\]

which is compatible with the known range \(-4\le\mathfrak c\le-1\). A different argument is necessary.

## Interior analyticity obstruction

Suppose \(g\) is real analytic on the open interval. No analyticity or nonzero trace at the outer endpoints is assumed. Put

\[
y_0=\frac12-b,\qquad J=(y_0-1/100,y_0+1/100).
\tag{15}
\]

The rational bounds (1) imply that, throughout \(J\), the arguments \(y\), \(y-k\), \(y+k\), and \(y-b\) remain strictly inside \((-1/2,1/2)\). All arguments \(y\pm2k\), \(y\pm(b+k)\), and \(y\pm2b\) remain outside that interval. The one remaining argument \(y+b\) crosses its upper endpoint exactly at \(y_0\). For example, the absolute values of the latter excluded arguments are respectively at least \(0.7933\), \(0.8495\), and \(0.9057\); the interior arguments have absolute value below \(0.4544\).

Define the real-analytic function on \(J\)

\[
H(y)=g(y)+g(y-k)+g(y+k)-3g(y-b).
\tag{16}
\]

Either equation in (12), with right side \(\eta\in\{1,-1\}\), becomes

\[
H(y)=\eta\quad(y_0<y<y_0+1/100),
\]
\[
H(y)-3g(y+b)=\eta\quad(y_0-1/100<y<y_0).
\tag{17}
\]

The first identity and real-analytic continuation give \(H=\eta\) throughout \(J\). The second then forces \(g=0\) on \((1/2-1/100,1/2)\). Analytic continuation of \(g\) contradicts its unit mass; positive almost-everywhere full support would already give a contradiction on this last interval.

Therefore

\[
\boxed{
\begin{gathered}
\text{No ordinary full-support stationary density satisfying (2)--(3)}\\
\text{has a real-analytic marginal in \(y\) on }(-1/2,1/2),\\
\text{for any }C^1\text{ continuum label-rank assignment.}
\end{gathered}}
\tag{18}
\]

The proof is local at four interior arguments. More precisely, even without assuming analyticity everywhere, a full-support solution must fail to be analytic at at least one of

\[
\frac12-b,\qquad
\frac12-b-k,\qquad
\frac12-b+k,\qquad
\frac12-2b.
\tag{19}
\]

Indeed, analyticity at all four points supplies the neighborhoods needed for (16)--(17), with a possibly smaller interval. Reflection gives the corresponding condition at the four opposite points. This is an interior requirement; choosing a smooth marginal flat at the outer endpoints does not evade it if that marginal remains analytic inside.

For a merely smooth marginal, (17) instead requires the boundary germ of \(g\) to be reproduced by the nonanalytic germ of the interior combination \(H\). It does not force that germ to vanish. The argument therefore makes no exclusion claim for general smooth or measurable reverse-order solutions.

## Consequence for the actual saddle problem

The forward full-support obstruction cannot be repaired by any smooth folded or vertically varying rank assignment. The only regular alternative is the reverse horizontal order, and its full-support marginal in \(y\) must have specified interior nonanalyticity. These necessary conditions retain the complete physical divisor and the exact ordered half-Haar factor.

A proper support is a substantive separate possibility. The [support contact analysis](gravitational-areal-proper-support-contact-60.md) constructs narrow vertical strips that satisfy the local contact equation, then excludes every vertically uniform density by an isolated theta-pole row of the complete force. Combining its two equations also excludes candidates with horizontal support width below \(0.197\). General nonseparable proper supports remain open. Neither result identifies an original-cycle contribution. A complete pressure argument still requires the full force, the appropriate contact or sheet current, original incidence, and the signed remainder.

This note contains an analytic derivation and finite inequalities from the existing chemical enclosure. It does not rerun that certificate or introduce a numerical saddle calculation. New conclusions await separate independent review.
