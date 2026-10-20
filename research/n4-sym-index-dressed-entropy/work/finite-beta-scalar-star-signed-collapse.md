# Signed collapse of a scalar contact star

Date: 2026-10-20. A complete scalar star has an exact finite-rank transverse contour identity: after pairing the two radial branches of every free satellite, at most one satellite can contribute a scalar contact residue. Every term with two or more such residues vanishes because the complete pair kernel has a quadratic vector zero when the fused satellites coincide. The full projected Jacobian, a possible moved frozen-core vertex, and every spectator interaction are retained.

This is a local statement about complete paired transverse fibers. It does not make the signed integral of an arbitrary subbox vanish. In particular, it is compatible with the positive absolute mass established in [the many-outlier obstruction](finite-beta-many-outlier-absolute-obstruction.md). A subbox lying on selected branches omits the contour pieces required for the identity below. These deductions are new and await independent review.

## Local geometry

Use the full pair kernel and shortest-path cycle in [the triangular lift construction](finite-beta-triangular-lift-cycle.md):

$$
\begin{gathered}
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
p=e^{-\beta-i\gamma},\\
t=e^{-\delta+2i\gamma},\qquad
v=p e^{4i\gamma+\delta/2},\\
W_\delta(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}.
\end{gathered}
\tag{1}
$$

Put \(b=\beta/\gamma\) and \(a=-b/4\). A cap root has

$$
\theta_0=\gamma(x+2),\qquad
h_0=\frac{\beta(3-x)}4,\qquad
z_0=e^{h_0+i\theta_0},
\tag{2}
$$

where, for definiteness, \(9/10\le x<1\). Its height is unchanged. There are \(m\) free satellites with

$$
\theta_j=\theta_0-2\gamma+\varepsilon_j,\qquad
u_j=\min\{A+b\varepsilon_j,\ h_0+\delta/2+C|\varepsilon_j|\},
\qquad A=\beta x.
\tag{3}
$$

Thus each free satellite is either on its original strip or is lowered by the scalar edge from the cap. No other edge changes these heights. At most one frozen-core vertex may belong to this component. If present, it has fixed angle \(\theta_c\), original height \(b\theta_c\), and the same scalar correction

$$
u_c=\min\{b\theta_c,\ h_0+\delta/2+C|\varepsilon_c|\},
\qquad
\varepsilon_c=\theta_c-\theta_0+2\gamma.
\tag{4}
$$

Every other frozen-core point remains on the strip. The assumption that this is the active star, rather than a larger active graph, is part of the statement.

Let

$$
D=A-h_0=\frac{\beta(5x-3)}4,\qquad q=D-\delta/2.
\tag{5}
$$

Take \(0<\delta<\beta/8\), \(C>b\), and choose \(x\) so that the complete intervals below stay inside the strip. A sufficient endpoint margin is
\(\gamma(1-x)>q/(C-b)\). The active transverse path \(\Gamma_j\), oriented by increasing \(\varepsilon_j\), runs between

$$
\varepsilon_-=-\frac q{C+b},
\qquad
\varepsilon_+=\frac q{C-b}.
\tag{6}
$$

Its endpoints lie on the original strip. Let \(\gamma_j\) be the original strip arc with precisely the same endpoints and orientation. The closed chain

$$
\Delta_j=\Gamma_j-\gamma_j
\tag{7}
$$

is clockwise about the simple scalar pole

$$
z_*=\frac{z_0}{t}.
\tag{8}
$$

Indeed the inward tip has height \(h_0+\delta/2\), the pole has height \(h_0+\delta\), and \(D>\delta\). The root is held fixed while the transverse satellite integral is performed. The notation keeps the satellite labels distinct, even when their arcs coincide.

## Common pole isolation

The contour argument requires a joint product neighborhood of the loops and arcs, rather than separate checks before the other satellites move. That condition holds in the local phase-\(1\)/phase-\(3\) star just described, for sufficiently large \(C\) and the stated strip margin.

All free satellite points swept by the loops have angle \(\gamma x+O(C^{-1})\) and height between \(h_0+\delta/2\) and \(A+O(C^{-1})\). The swept radial span is less than \(\beta/2+O(C^{-1})\). A moved core point has the same angular location up to \(O(C^{-1})\) and a height in the same interval. For the cap-to-satellite ratio, the only pole in this span and phase neighborhood is \(1-tz_j/z_0=0\). Every \(tp^k\) pole with \(k\ge1\) has radial distance at least \(\beta+\delta\); every \(vp^k\) pole has radial distance at least \(\beta-\delta/2\). These are outside this radial span. The reversed scalar divisor has a different phase.

Between two swept satellites, or between a swept satellite and the moved core, the angle difference is \(O(C^{-1})\). The scalar phases are separated from zero, while the remaining possible pole bases again have radial distance larger than the available span. Consequently these pair factors have no pole on a common product neighborhood. They may have vector zeros.

For an unchanged strip spectator \(w=e^{\beta S+i\gamma S}\), \(S\in[-1,1]\), a selected pole in \(a_\ell z_j/w\) would require \(S=x+d+O(C^{-1})\), with \(d=1,2,3\). This is outside the strip for \(x\ge9/10\). A reversed selected pole in \(a_\ell w/z_j\) instead requires \(S=x-d+O(C^{-1})\). Whenever that phase is in the strip, its spectator height is smaller than the swept satellite height, whereas the radial pole equation requires it to be larger by a positive amount. Thus these poles are also absent. The remaining bases have radial distance at least \(2\beta+\delta\), beyond the complete height span.

The cap and possible moved-core factors that do not involve a free satellite are fixed parameters in this transverse argument. Their physical pole clearance follows from the original coupled representative. The preceding analysis proves that, as functions of all free satellite coordinates together, the only enclosed divisors are the coordinate hyperplanes \(z_j=z_*\), each of order one. A small joint open neighborhood exists at every finite \(N,\delta,C\). No independent-residue assumption is made at an intersection without this check.

## Exact Jacobian

Let
\(J_{\ell k}=\partial_{\theta_k}u_\ell+i\delta_{\ell k}\).
The active-forest determinant formula gives, on a differentiability chamber,

$$
\frac{\det J}{(b+i)^K}
=(a+i)\,\chi_c
\prod_{j=1}^m(C\,\operatorname{sgn}\varepsilon_j+i),
\tag{9}
$$

where \(K\) is the original frozen-core size and

$$
\chi_c=
\begin{cases}
1,&\text{if no core height moves},\\[2mm]
\displaystyle
\frac{C\,\operatorname{sgn}\varepsilon_c+i}{b+i},
&\text{if the core vertex in (4) moves}.
\end{cases}
\tag{10}
$$

The unaffected core tangents have canceled. Equation (9) includes derivatives of the moved core with respect to the cap angle. In particular, freezing its angle does not license deleting its factor in (10). A sign convention using cap-minus-target angular offsets replaces \(C\operatorname{sgn}\varepsilon+i\) by \(i-C\sigma\).

At fixed root angle, the corresponding satellite factor is exactly

$$
(C\,\operatorname{sgn}\varepsilon_j+i)\,d\varepsilon_j
=d\log z_j.
\tag{11}
$$

The change from satellite angles to \(\varepsilon_j\) has determinant one when the root angle is retained first. Therefore the projected physical fiber is

$$
\frac{(a+i)\chi_c\,d\theta_0}{2\pi i}
\int_{\Gamma_1\times\cdots\times\Gamma_m}
\mathcal H(z_1,\ldots,z_m)
\prod_{j=1}^m\frac{dz_j}{2\pi i z_j}.
\tag{12}
$$

Here \(\mathcal H\) is the full pair product divided by the original frozen-core pair product. It includes the actual moved-core coordinate (4), its interactions with every unchanged core point, its interactions with the cap and all satellites, and every other pair. Factors common to the complete gauge integral may be restored unchanged. The root and core dependence of \(\mathcal H\) and \(\chi_c\) remains in the subsequent \(\theta_0\) integration.

## Exact residue collapse

For clarity, write

$$
\mathcal H
=\mathcal A\,
\prod_{j=1}^m\left[Q(z_j)W_\delta(z_j/z_0)\right]
\prod_{j<k}W_\delta(z_j/z_k).
\tag{13}
$$

The factor \(\mathcal A\) includes all pairs involving no free satellite, including the original-core denominator. The function \(Q(z)\) is the product of interactions with all actual core coordinates, including the moved coordinate if present. Thus (13) does not discard any source.

Define

$$
\rho_t=
\left.(1-tz/z_0)W_\delta(z/z_0)\right|_{z=z_*}.
\tag{14}
$$

Define the oriented residue functional explicitly by

$$
\mathscr R_j\mathcal H
:=-\operatorname*{Res}_{z_j=z_*}
\left[\mathcal H\,\frac{dz_j}{z_j}\right]
=\left.(1-tz_j/z_0)\mathcal H\right|_{z_j=z_*}.
\tag{14a}
$$

The first minus sign is the clockwise orientation of \(\Delta_j\). The second equality uses the minus sign in the residue of \(dz_j/[z_j(1-tz_j/z_0)]\). Thus the simple-contact convention in [the local residue operator](finite-beta-contact-residue-operator.md) gives \(\int_{\Delta_j}\mathcal H\,dz_j/(2\pi i z_j)=\mathscr R_j\mathcal H\). For one satellite this gives

$$
\begin{aligned}
\mathcal H^{[j]}(\mathbf z_{\widehat j})
&=\left.(1-tz_j/z_0)\mathcal H(\mathbf z)\right|_{z_j=z_*}\\
&=\mathcal A\,Q(z_*)\rho_t
\prod_{k\ne j}
\left[Q(z_k)W_\delta(z_k/z_0)W_\delta(z_k/z_*)\right]
\prod_{\substack{k<\ell\\k,\ell\ne j}}W_\delta(z_k/z_\ell).
\end{aligned}
\tag{15}
$$

The vector identity

$$
\frac1{\Gamma_e(x;p,p)\Gamma_e(x^{-1};p,p)}
=-x^{-1}\theta(x;p)^2
\tag{16}
$$

implies

$$
W_\delta(e^u)=w_{2,\delta}u^2+O(u^4),
\qquad w_{2,\delta}\ne0
\tag{17}
$$

for the present parameters and sufficiently small positive \(\delta\). The remaining factors are holomorphic and nonzero at \(x=1\).

If a subset \(E\) of at least two satellites is integrated over its difference loops, their joint simple residue is

$$
\left.
\left[\prod_{j\in E}(1-tz_j/z_0)\right]\mathcal H
\right|_{z_j=z_*,\ j\in E}=0.
\tag{18}
$$

There is at least one factor \(W_\delta(z_j/z_k)=W_\delta(1)=0\) with \(j,k\in E\), and the common pole-isolation argument excludes a compensating unremoved pole. Equivalently, after one fusion the factor \(W_\delta(z_k/z_*)\) has a double zero at the next scalar pole and cancels that pole.

Expanding every chain as \(\Gamma_j=\gamma_j+\Delta_j\) therefore gives the exact identity

$$
\boxed{
\begin{aligned}
&\int_{\prod_{j=1}^m\Gamma_j}
\mathcal H\prod_{j=1}^m\frac{dz_j}{2\pi i z_j}\\
&\quad=
\int_{\prod_{j=1}^m\gamma_j}
\mathcal H\prod_{j=1}^m\frac{dz_j}{2\pi i z_j}
+\sum_{j=1}^m
\int_{\prod_{k\ne j}\gamma_k}
\mathcal H^{[j]}
\prod_{k\ne j}\frac{dz_k}{2\pi i z_k}.
\end{aligned}}
\tag{19}
$$

The sum retains its satellite labels. It is \(m\) times one term only when the arcs and source are permutation symmetric. Formula (19) holds at finite \(N,\delta,C\), before an absolute value or a large-rank limit. Multiplying it by the complete prefactor in (12) and integrating any root interval on which the star assumptions hold preserves the equality.

If a moved core is present, the one-fusion term also contains
\(W_\delta(z_c/z_0)W_\delta(z_*/z_c)\).
Near \(z_c=z_*\), the first factor has a simple scalar pole and the second a quadratic vector zero. Their product extends holomorphically and vanishes there. Thus a core scalar pole does not reappear after the free-satellite fusion. This observation does not remove the core source or its Jacobian.

## Nonzero remainder at fixed rank

The cancellation is not an assertion that the complete transverse integral is zero. A leading coefficient can be computed when there is no moving core, the background is fixed, and the \(m\) arcs are identical. Take \(C\to\infty\) with \(N,\delta,x\) fixed. Put

$$
s=e^{A+i\gamma x},\qquad n=m-1,
\qquad
S_n(q)=\int_{[-q,q]^n}
\prod_{r<\ell}(y_r-y_\ell)^2\,d^ny,
\qquad S_0(q)=1.
\tag{20}
$$

For \(q>0\), \(S_n(q)>0\). Define

$$
\mathcal B_n=
\mathcal A\,Q(z_*)\rho_t
\left[Q(s)W_\delta(s/z_0)W_\delta(s/z_*)\right]^n.
\tag{21}
$$

When these background factors are nonzero, expansion of the remaining short strip arcs and their mutual vector zeros gives

$$
\boxed{
\begin{aligned}
\int_{\Gamma^m}\mathcal H
\prod_j\frac{dz_j}{2\pi i z_j}
={}&
m\,\mathcal B_n\,
w_{2,\delta}^{\,n(n-1)/2}
\frac{(b+i)^{n^2}}{(2\pi i)^n}
\frac{S_n(q)}{C^{n^2}}\\
&+O(C^{-n^2-1}).
\end{aligned}}
\tag{22}
$$

To obtain the power, set \(y_j=C\varepsilon_j\). Each remaining measure contributes \(C^{-1}\), while each of its \(\binom n2\) vector zeros contributes \(C^{-2}\). The endpoints converge to \(\pm q\). The no-fusion term has order \(C^{-m^2}\), so it is included in the remainder in (22). No source is replaced by its absolute value in this calculation.

The coefficient in (22) is generically nonzero. Thus the structural cancellation removes simultaneous multiple fusion, while a single fused satellite and the remaining strip short arcs survive. Equation (22) is a fixed-rank asymptotic; it is not used to exchange \(C\to\infty\) with the balanced large-rank limit.

## Local signed exponential bound

There is a useful stronger consequence for the balanced triangular background, with a fixed number \(m\) of free satellites. Let \(K=N-m-1\) be the frozen-core size, use the same midpoint construction as in [the physical two-outlier contact bound](finite-beta-two-outlier-contact-gap.md), and set

$$
\delta=\beta/N^2,\qquad C=C_0N^4,\qquad
F(z)=\prod_{k=0}^{K-1}W_\delta(z/w_k).
\tag{23}
$$

Restrict the root angles to an interval \(I_N\) for which the star hypotheses hold, all the paired satellite arcs stay on the strip, and at most one core point moves. The interval may shrink with \(N\). It is essential to retain the full transverse intervals (6) over every root angle in \(I_N\).

After (19), all but possibly one free satellite are on their original strip arcs and have continuum spectator potential \(B=3\beta\). The possible fused satellite has angle \(\theta_0-2\gamma\) and height \(h_0+\delta\). This is between the zero-offset scalar-star lower height and its original strip height. The actual moved-core height is in the same allowed interval. The cap stays on its original profile.

Consequently [the independent-height two-outlier component inequality](finite-beta-two-cap-component-potential.md) applies to the cap, the possible fused satellite, and the possible moved core. Its independent-height formulation is needed here: the fused height is \(h_0+\delta\), not the physical tip height \(h_0+\delta/2\). If there is no fusion, one may insert an unchanged strip vertex before applying the same inequality. The other unchanged strip satellites contribute zero to the potential difference. Uniformly on every term of (19),

$$
\Delta_{\mathrm{term}}
\le-\frac34\,\mathfrak c_{\mathrm{profile}}(\theta_0)
+O(\delta+C^{-1}).
\tag{24}
$$

Here \(\Delta_{\mathrm{term}}\) includes the change of the moved core relative to its original interactions. Since \(\theta_0/\gamma\in[29/10,3]\), let

$$
c_*=\min_{29/10\le T\le3}
\mathfrak c_{\mathrm{profile}}(\gamma T)>0.
\tag{25}
$$

The finite-rank spectator comparison from the two-outlier argument applies to this fixed number of exceptional points. Original short-arc satellites obey the strip pole clearance. The new fused point has no pole with unchanged core spectators by the phase/radial check above. Its selected cap pole is already replaced by \(\rho_t\); its interaction with a possibly resonant moved core is regular by the cancellation following (19). The unfused cap/core factors remain on the physical pole-free cycle. Truncated logarithms therefore give an \(O_m(\log N)\) spectator-grid error, and all remaining finitely many factors and the full prefactor (9) have polynomial bounds. The regulator error is \(O(K\delta|\log\delta|)=o(1)\).

It follows, for every fixed \(m\) and \(0<g<3c_*/4\), that the projected integral over these complete star fibers obeys

$$
\boxed{
\left|
\int_{I_N}
\frac{(a+i)\chi_c\,d\theta_0}{2\pi i}
\int_{\prod_j\Gamma_j}
\mathcal H\prod_j\frac{dz_j}{2\pi i z_j}
\right|
\le N^{A_m}e^{-gK}|F(1)|^{m+1}
}
\tag{26}
$$

for sufficiently large \(N\). The exponent \(A_m\) may depend on fixed \(m\). Applying the triangle inequality is legitimate only after the exact collapse (19); it is then applied to its no-fusion and single-fusion terms. Formula (26) does not bound the integral of the absolute value on the original paired star.

For a general contact parameter with polynomial growth, the same proof keeps a polynomial in \(N\) and \(C+1\) in front of the exponential. Neither small angular volume alone nor the fixed-rank power in (22) supplies the exponential bound. It comes from the potential of the surviving configurations after their exact signed reduction.

## Scope

The mechanism depends on simple scalar poles sharing one unchanged cap anchor and on complete independent transverse fibers whose only enclosed satellite divisors are those scalar poles. It survives one moved frozen core because its motion and projected Jacobian are independent of the free satellite offsets in this star.

The result does not evaluate an arbitrary fixed-sign chamber, a truncated satellite fiber, a component with several cap roots, a component using double regular poles, or a macroscopic number of satellites. It does not provide a signed decomposition of the entire many-outlier complement into star fibers. Those cases require their own contour organization and pole analysis. Within the stated local star, however, the exact identity (19) proves that the many-point positive potential seen before transverse integration does not survive as a simultaneous multiple-fusion signed contribution.
