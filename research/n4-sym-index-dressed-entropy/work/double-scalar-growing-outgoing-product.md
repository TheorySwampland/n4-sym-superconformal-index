# Growing outgoing product

Date: 2026-10-20. The negative-only phase component of a general positive primitive has an exact common product-contour representation for every pair of counts \(p,q\). The Abel–Goncharov residual polynomial becomes the \(q\)-th power of one negative outgoing annular boundary because its factors are homologous on this phase component. The full rational interaction between the \(p\) positive and \(q\) negative auxiliaries then admits a rectangular Cauchy determinant bound with scalar-gap exponent \(2\min(p,q)\), rather than a multiple of \(pq\).

This resolves the auxiliary-to-auxiliary part of the growing outgoing product. It does not by itself bound the remaining physical couplings to the original roots after a signed-core reduction. Those couplings must stay in their actual current; the same auxiliary zeros cannot be used a second time in an independent core determinant estimate. The complete-source and all-face identities below are exact. The deduction awaits independent review.

The fixed-deficit prototype is [deficit-three outgoing block](double-scalar-deficit-three-outgoing-block.md). The primitive polynomial is [growing-deficit forward-wall subset current](double-scalar-growing-wall-subset.md), and its Abel–Goncharov convention is [pure annular attached current](double-scalar-annular-current.md).

## Common product geometry

Let the original roots be \(v_i=e^{2\pi i\xi_i}\), with \(\xi_i\in[-L_0,L_0]\), on their original real affine trace. Use

$$
|t|=|u|=e^\delta,\qquad
\frac{\arg s}{2\pi}=\frac13+\epsilon_s,
\qquad |\epsilon_s|\le E=O(\beta),
\quad s=t,u.
\tag{1}
$$

Take the same domains as in the fixed-deficit construction:

$$
\begin{aligned}
D_+&=
\left\{
\left|\theta-\frac13\right|<L_0+E+\tau,\quad
\frac{3\delta}{4}<\varrho<\frac{5\delta}{4}
\right\},\\
A_-&=
\left\{
\left|\theta-\frac23\right|<L_0+2E+2\tau,\quad
-\frac{\delta}{2}<\varrho<3\delta
\right\},
\end{aligned}
\tag{2}
$$

where \(z=e^{\varrho+2\pi i\theta}\), \(\tau\asymp\beta\), and the phase windows are small enough to keep the three cubic components disjoint. Write \(\Gamma_+=\partial D_+\), \(\Gamma_-=\partial A_-\), with positive complex orientation. The number of variables does not enter these domains.

The exact inclusions are

$$
t\overline D_+,\ u\overline D_+\Subset A_-,
\qquad
\{v_i/t,v_i/u\}_i\cap\overline A_-=\varnothing,
\qquad
(tu)^{-1}\overline D_+\cap\overline A_-=\varnothing.
\tag{3}
$$

The corresponding radial ranges are \([7\delta/4,9\delta/4]\), \(\{-\delta\}\), and \([-5\delta/4,-3\delta/4]\). Thus every product face satisfies

$$
\operatorname{dist}_{\log}
\left(\frac{x}{y},\{t^{-1},u^{-1},tu\}\right)
\ge c\min(\delta,\tau),
\qquad
x\in\Gamma_+,\ y\in\Gamma_-.
\tag{4}
$$

All same-phase pair ratios avoid scalar poles throughout the domain products and their radial deformations. Their diagonal zeros remain present. Small independent scalar radial perturbations of size \(c\delta\) preserve these guards.

The source annulus must contain the initial primitive levels as well as (2). The existing choice with highest logarithmic radius \(O((p+q)\delta)\) does so whenever \((p+q)\delta\ll\beta\). This includes \(p+q=O(N)\), \(\delta\asymp N^{-2}\), at fixed small temperature.

## Exact primitive component

Set \(D=p+q\). The actual positive-wall primitive contains

$$
\frac{(-1)^p}{p!\,q!}\,
\rho^p P_q(A^-_1,\ldots,A^-_q),
\tag{5}
$$

with the overall restoration sign retained from the parent wall identity. Here \(\rho\) is the complete positive original-root cloud before choosing assignments. Restrict every residual factor to its closed negative-phase annular sector; this selects the negative-only component of (5), not the full residual polynomial.

For positive variables on \(\Gamma_+\), the negative poles are precisely

$$
y=tx_a,\ ux_a,\qquad 1\le a\le p,
\tag{6}
$$

inside the sector. The original inverse-root poles lie below its inner boundary. No negative-negative pair pole appears during the deformation because both coordinates stay in the negative phase component.

Each outer residual level, initially above \(9\delta/4\), can therefore be moved to \(3\delta\) without crossing a negative-phase pole. The actual prewall inner level can be moved to \(-\delta/2\) inside the pole-free gap between \(-\delta\) and \(7\delta/4\). This includes a thin prewall level just below \(+\delta\). Every angular connecting side is retained. The same deformation applies simultaneously in every residual monomial, with the unchanged coupled source.

Consequently all negative-phase annular factors have the same period as \(\Gamma_-\). The polynomial itself satisfies

$$
P_q(A,\ldots,A)=A^q.
\tag{7}
$$

For example \(P_2(A,A)=2A^2-A^2=A^2\); the general identity follows directly from the defining recurrence and the binomial theorem. Hence the negative-only component of (5) equals

$$
\boxed{
\frac{(-1)^p}{p!\,q!}\,
\Gamma_+^p\times\Gamma_-^q
}
\tag{8}
$$

as a period of the complete physical form.

To replace \(\rho^p\) by \(\Gamma_+^p\) in (8), hold the negative variables on \(\Gamma_-\). Their possible positive mixed nodes \(y/t,y/u\) lie outside \(D_+\), by (3). The positive boundary thus captures precisely the original-root nodes \(tv_i,uv_i\), and positive-positive scalar images have the wrong phase. This is the same full-form identity used at deficit three, now independent of \(p,q\).

At finite \(\delta>0\), either auxiliary integration order is legitimate on these clear product boundaries. Coincident providers, color confluence and shared-parent squares are defined by the entire period (8). No individual outgoing history receives a new coefficient.

## Whole outgoing density

Let \(X=(x_1,\ldots,x_p)\), \(Y=(y_1,\ldots,y_q)\), and define the complete auxiliary mutual kernel

$$
\mathcal K_{p,q}(X,Y)=
\prod_{a<c}Q(x_a/x_c)
\prod_{b<d}Q(y_b/y_d)
\prod_{a,b}Q(y_b/x_a).
\tag{9}
$$

The full physical form in (8) contains

$$
\mathcal K_{p,q}(X,Y)
\prod_{i,a}Q(x_a/v_i)
\prod_{i,b}Q(y_b/v_i)\,
F_N(V,X,Y),
\tag{10}
$$

as well as the original-root kernel and normalization. The source \(F_N\), including its collective insertion when present, keeps every physical slot. All original roots and their original Fourier marks are unchanged.

For fixed generic \(X\), the \(q\)-variable negative period is the complete unordered subset of the \(2p\) nodes (6), with its original \(1/q!\). The negative pair double zero kills repeated simple nodes. The subset operation retains the full mutual kernel and source. At a positive fork \(x_1=tv,x_2=uv\), the shared outgoing node \(tu\,v\) has two scalar poles and one wheel zero, hence survives as a mixed square. The product period has not reduced it to independent axes.

The complete product has the sharper actual capacity \(q\le\lfloor3p/2\rfloor\), obtained by taking the positive root residues first and retaining the one-node pool of a single positive child and the three-node pool of a positive fork. The fixed-provider saturation \(q=2p\) therefore vanishes after the positive integration for \(p>0\). The full-source proof, including the nonzero \(p=2,q=3\) triangle, is [provider outgoing capacity](double-scalar-provider-outgoing-capacity.md).

## Exact two-color Cauchy factor

On the chosen same-phase charts, each same-phase \(Q\) has exactly its displayed quadratic zero times a uniformly bounded holomorphic factor. On the mixed chart, its two nearby poles are \(y=tx,ux\), and its nearby wheel zero is \(y=x/(tu)\). Therefore there is an exact factorization

$$
\boxed{
\mathcal K_{p,q}(X,Y)=
\mathcal A_{p,q}(X,Y)\,
\frac{\Delta(X)^2\Delta(Y)^2
\displaystyle\prod_{a,b}(y_b-x_a/(tu))}
{\displaystyle\prod_{a,b}(y_b-tx_a)(y_b-ux_a)}.
}
\tag{11}
$$

All monomials and regular factors are in \(\mathcal A_{p,q}\). On the full product domains,

$$
|\mathcal A_{p,q}|\le C_\beta^{(p+q)^2},
\tag{12}
$$

uniformly in the scalar radius and in color confluence. This is a factorization of the full rational kernel, not its leading singular approximation.

For instance the mixed factor follows by writing \(z=y/x\) and factoring \(1-tu z=-tu(z-(tu)^{-1})\), together with \((1-t/z)(1-u/z)=(z-t)(z-u)/z^2\). The other two mixed denominators are in the heavy phase and stay uniformly clear. Thus the mixed wheel numerator in (11) has not been discarded.

Put

$$
m=\min(p,q),\qquad K=\max(p,q).
\tag{13}
$$

For each \(s\in\{t,u\}\), construct the rectangular Cauchy–Vandermonde determinant \(B_s\):

* If \(q\le p\), it is \(p\times p\), with its first \(q\) rows \((y_b-sx_a)^{-1}\), and its remaining rows \((sx_a)^r\), \(0\le r<p-q\).
 If \(q\ge p\), it is \(q\times q\), with its first \(p\) columns \((y_b-sx_a)^{-1}\), and its remaining columns \(y_b^r\), \(0\le r<q-p\).

The product identity is

$$
\boxed{
\frac{\Delta(X)^2\Delta(Y)^2}
{\prod_{a,b}(y_b-tx_a)(y_b-ux_a)}
=(tu)^{-p(p-1)/2}\det B_t\det B_u.
}
\tag{14}
$$

Both determinant signs are the same and cancel. The power of \(tu\) is the exact scaling of \(\Delta(sX)\). Translation or centering of the polynomial rows gives the equivalent rectangular formula.

Equation (14) spends the two auxiliary Vandermondes once, jointly across the whole outgoing pool. It preserves the actual negative-negative zero and the positive-positive zero. It must be applied before a separate absolute estimate of the scalar pair denominators.

## Linear scalar-gap power

Every permutation term of \(B_s\) contains exactly \(m\) Cauchy entries; its other entries are polynomials. On the full product boundary (4),

$$
|y_b-sx_a|\ge c\delta
\tag{15}
$$

for \(0<\delta<c\tau\). All coordinates stay in a fixed compact annulus. The polynomial degree is \(O(K^2)\), so a direct determinant expansion gives

$$
|\det B_s|
\le K!\,C_\beta^{K^2}\delta^{-m}.
\tag{16}
$$

The wheel numerator in (11) is bounded by \(C^{pq}\), and the monomial in (14) by \(C^{p^2}\). Combining these exact factorizations proves

$$
\boxed{
\sup_{\Gamma_+^p\times\Gamma_-^q}
|\mathcal K_{p,q}|
\le
(K!)^2 C_\beta^{(p+q)^2}
\delta^{-2m}.
}
\tag{17}
$$

The estimate holds on every angular and radial product face, including corners. It is uniform through \(t=u\), since no inverse color splitting appears in (14) or (16). Keeping the wheel polynomial unestimated in the first step can give a stronger bound on narrower resonant patches; (17) does not require such a patch.

Let \(\mathcal H(X,Y)\) be any supplied Banach-valued amplitude on these contours, with norm at most \(M\). The normalized contour lengths are bounded independently of \(p,q,\delta\). Therefore

$$
\boxed{
\left\|
\frac1{p!\,q!}
\int_{\Gamma_+^p\times\Gamma_-^q}
\mathcal K_{p,q}(X,Y)\mathcal H(X,Y)\,d\mu(X)d\mu(Y)
\right\|
\le
M\,
\frac{K!}{m!}\,
C_\beta^{D^2+D}\delta^{-2m},
\qquad D=p+q.
}
\tag{18}
$$

The factorial ratio is exactly \((K!)^2/(p!\,q!)=K!/m!\); it is one for \(p=q\). Its logarithm is at most \(D\log(D+1)\). With \(\delta\asymp N^{-2}\), the scalar-gap contribution is \(4m\log N+O(D)\), hence \(O(D\log N)\), instead of \(O(pq\log N)\).

A Banach \(L^1\) norm in retained raw original-root coordinates is allowed in (18), provided it is the actual norm of \(\mathcal H\). This is just integration of a bounded auxiliary multiplier against that supplied source; no pointwise original-root source estimate is inferred from \(L^1\).

## Source and zero budget

The amplitude in the physical form (10) contains the original-root interactions. Their light poles cannot be hidden inside the \(M\) in (18) without a justified signed-core estimate. In particular, after the mixed two-Cauchy reduction has divided out the auxiliary node Vandermondes, those zeros are no longer freely available for a second independent use of (14).

The direct boundary-row clearing interface offers a compatible starting point: it preserves the preexisting auxiliary mutual kernel (9), leaves the cleared large core signed, and exposes actual raw original roots with their own two vector zeros. The remaining exceptional kernel then has three phase groups. Formula (17) controls its positive-negative mutual subkernel, but a bound for all raw-original-to-auxiliary couplings still needs a joint estimate using their actual zeros and wheel factors.

Thus (18) is not, by itself, a dense physical theorem for (10). Its concrete contribution is the linear-gap estimate for the complete outgoing auxiliary interaction, together with the exact primitive incidence (8). A complete physical closure must combine it with the retained original-root current, rather than multiplying incompatible determinant bounds.

## Face and mark

Each factor in (8) is the entire closed boundary of its sector. The negative factors include the outer arc, inner arc, and both angular joining sides; the positive factors include the corresponding four sides of \(D_+\). The product retains every intersection. Their deformation from the residual annular levels keeps all connecting sides before any estimate.

If adjacent sectors are summed, their common sides cancel for the full coupled form. No such cancellation is needed to establish (17)–(18), since the bounds already include these sides. A later clipped subdivision must retain its own relative face current; it cannot replace a closed factor by an open angular arc.

The original real Fourier phase is

$$
\exp\!\left(2\pi i\lambda\sum_{\text{original }i}\xi_i\right).
\tag{19}
$$

No auxiliary location enters this sum. Grouping outgoing poles, including a shared square, changes only the source evaluation and pair factors. It does not change the original trace, coarea, normalization, or set of original marks.
