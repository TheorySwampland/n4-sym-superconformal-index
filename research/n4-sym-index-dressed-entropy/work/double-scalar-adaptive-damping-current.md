# Adaptive damping capture current

Date: 2026-10-20. The actual finite completed mean fiber admits a Fourier-dependent same-endpoint contour whose normal height is selected from only \(O(D)\) candidates. The selection controls the product of all roof-to-pole distances without a \(D^2\log D\) loss. Every selected capture remains on the Fourier damping side, and changes of the selected height are absorbed by the complete bulk/partial/maximal polynomial. This gives exact adaptive reassembly and a regulator-independent roof product estimate. It does not bound the complete raw current: its original-interval pieces, endpoint contacts, and the joint exceptional kernel still need their signed completion.

The accepted input is [finite completed mean fiber](double-scalar-finite-completed-fiber.md), with the signed-core extension in [cleared contour core](double-scalar-cleared-contour-core.md). No previous capacity or core estimate is reproved here.

## Damping scale and finite choice

Use the scaled real coordinate \(u\), Fourier factor \(e^{-\pi i\ell u}\), and \(\sigma=\operatorname{sign}\ell\). Let \(M\asymp N\) be the physical core scale and set

\[
\eta_\ell=\frac{M}{M+|\ell|}.
\tag{1}
\]

Choose a fixed small \(a>0\) inside the actual source-strip reserve. A candidate roof has coordinate \(u=x-i\sigma h\), with \(h\in[a\eta_\ell,2a\eta_\ell]\). Include both endpoint curtains so that its complete chain \(B_{\sigma,h}\) has the same endpoints as the original real interval \(A\).

For the fixed actual mean and auxiliary tuple, list the finitely many relevant one-body pole levels \(y_1,\ldots,y_s\), with multiplicity, in the signed height coordinate \(y=-\sigma\operatorname{Im}u_{\rm pole}\). Here \(s=O(D)\); the rational central kernel has at most \(2D\) such levels. A finite number of cleared nome layers can enlarge only the constant in this count. The list may contain coincident levels.

There is a constructive product-distance choice using only \(s+1\) roofs. For \(s\ge1\), put

\[
h_j=a\eta_\ell\left(1+\frac js\right),\qquad
p(h)=\prod_{e=1}^s(h-y_e),\qquad 0\le j\le s.
\tag{2}
\]

Since \(p\) is monic, its \(s\)-th finite difference gives

\[
s!\left(\frac{a\eta_\ell}{s}\right)^s
=\left|\sum_{j=0}^s(-1)^{s-j}\binom sjp(h_j)\right|
\le2^s\max_j|p(h_j)|.
\tag{3}
\]

Thus the first maximizing index defines a measurable choice \(h_*\) with

\[
\boxed{\quad
\prod_{e=1}^s|h_*-y_e|
\ge\left(\frac{a\eta_\ell}{2e}\right)^s.
\quad}
\tag{4}
\]

The same proof permits complex levels and repeated roots. For \(s=0\), choose \(h_*=a\eta_\ell\). The selected roof never meets a listed level. There is no estimate of the smallest pairwise level gap and no factor \(D^s\).

For a bounded normal window, the product of truncated distances \(\min(1,|h_*-y_e|)\) satisfies the same bound with a changed fixed constant. Indeed all omitted upper factors are bounded by a fixed constant. Pole levels outside the chosen window have a fixed lower distance and are kept in the regular boundary factor. Tangential separation only improves the distance of a point on the roof from the actual pole.

Consequently a one-body boundary weight with these pole factors has a roof allowance \(e^{C_\beta D}\eta_\ell^{-C D}\), retaining its actual regular numerator. Applying such a product allowance to only \(O(D)\) explicit slots or uncleared boundary rows gives

\[
e^{C_\beta D^2}
\left(1+\frac{|\ell|}{M}\right)^{C D^2}.
\tag{5}
\]

There is no \(D^2\log M\) or \(D^2\log D\) in (5). This is a roof product bound; it is not asserted for an endpoint curtain or an original-interval factor.

## Exact adaptive reassembly

At every fixed real \(\ell\) and admissible external tuple, set

\[
R_{\sigma,h_*}=A-B_{\sigma,h_*}.
\tag{6}
\]

With inherited orientations this is precisely the sum of the physical node loops between the real interval and the selected roof. Every captured node has signed height between \(0\) and \(h_*\), hence its original Fourier exponential is damped. All points on \(A\) and \(B_{\sigma,h_*}\) likewise satisfy

\[
|e^{-\pi i\ell u}|\le1.
\tag{7}
\]

For the rational actual mean fiber use \(n=N-D\), \(q=2D\), \(m=n-q=N-3D\). The accepted capacity and finite-polynomial identity give, at this very height,

\[
\frac{A^n}{n!}
\equiv
\frac{B_{\sigma,h_*}^{\,m}}{q!m!}
\sum_{j=0}^q(-1)^j\binom qj
\frac{m}{m+j}
A^{q-j}B_{\sigma,h_*}^{\,j}.
\tag{8}
\]

The full \(N\)-slot source \(e^{R_N}B_N\), all Fourier phases, and the entire exceptional kernel remain inside this equality. Its coefficient mass is at most \(2^q\), or \(4^q\) after expanding the explicit curtains. The \(s+1=O(D)\) possible roof choices add at most that many parameter patches, not an independent choice for each retained variable.

A change of maximizing index can move the roof across physical nodes. The pole loops in (6) then change, but the complete right side of (8) still equals the same left side pointwise. No derivative of the selected height is taken, and no isolated capture term is transported independently. One may partition parameter space by the first maximizing index and apply (8) on each patch. This is an identity before external integration, not an authorization to deform a nonholomorphic patch indicator in the external variables.

For fixed external data with every pole strictly off \(A\), sufficiently large \(|\ell|\) makes \(2a\eta_\ell\) smaller than the nearest positive pole height. Then \(R_{\sigma,h_*}\) is empty: captures disappear rather than accumulating an infinite sequence. The normalization in (8) continues to reconstruct the original current in this regime.

The physical source width is unchanged: \(h_*\le2a\), and in electric coordinates the maximal radial displacement is \(O(\beta a)\). No sum of \(D\) normal heights enters a ratio-annulus condition. The central filter has its original rank and arguments; no degree-dependent contour choice is made.

## Remaining signed pairing

The construction avoids the exponential Fourier growth of a fixed two-sided broad normal loop. It also avoids a minimal-distance pigeonhole estimate and its spurious \(D^2\log D\) cost. It is compatible with finite pole clearing because the clearing set can cover the fixed strip \(0\le h\le2a\), while the actual roof varies inside it.

The adaptive retained roof alone does not retain the fixed-height quadratic Fourier tail: its damping exponent has \(h_*|\ell|=O(M)\) as \(|\ell|\to\infty\). A tail estimate must use the cleared analytic bulk on a fixed strip, with the adaptive uncleared correction confined to its finite boundary rows. That signed-core step is separate from (8).

There are two further distinctions. First, (4) controls the horizontal roof, while a node can still meet an endpoint curtain at the same tangential endpoint. Such a contact needs the completed endpoint construction. Second, the raw polynomial contains \(A\)-pieces. Their pole products can remain at the scalar-regulator scale, and genuine composite poles of the integrated raw current are possible. Therefore (5) does not imply the same bound for the complete raw polynomial merely by taking absolute values term by term.

The useful interface is exact: the actual fiber can always use one of \(O(D)\) adaptive damping roofs; its full captures and connectors are prescribed by (8); its roof denominator product contributes only the normalized polynomial factor (5). A uniform estimate for the whole signed exceptional pairing additionally requires the original-interval and endpoint contributions to be completed with their actual joint kernel and external-current intersection data.
