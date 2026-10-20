# Global radial completion

Date: 2026-10-20. The actual closed-mean current admits an explicit radial prism before any angular subdivision. Every vertex of this prism is a pole-free product of original or target auxiliary circles. Its terminal outer face vanishes after the complete \(P_D\) sum; independently, its full closed-mean period vanishes by common-scale invariance. The remaining terms are actual annular difference currents with specified orientations and a complete root/auxiliary pole inventory. Thus their inverse-node and endpoint-cut currents are fixed by an explicit transport, rather than assigned after a broad contour has been chosen.

The target auxiliary kernel has a bound \(\exp[O(D^2(1+\log(1/\beta)))]\), without \(D^2\log N\). This is not a bound for the whole completed current: its annular corrections retain initial boundaries, and their dense equal-level kernel and completed polar strata still require a signed estimate. The construction supplies the actual class and the outer-face cancellation needed before such an estimate.

The starting closed current and source are those of [closed mean current](double-scalar-closed-mean-current.md). The explicit original radial guards are [mixed mean projector](double-scalar-sparse-mixed-projector.md). The finite signed fiber of [finite completed mean fiber](double-scalar-finite-completed-fiber.md) and the cut convention of [mixed branch reassembly](double-scalar-mixed-branch-reassembly.md) are used as inputs, without repeating their proofs.

## Actual initial current

Put \(n=N-D\), retain the original real compact section
\[
\xi\in T_0^{(n)}
=\{\xi\in[-L,L]^n:\ \sum_i\xi_i=0\},
\qquad \nu_i=e^{2\pi i\xi_i},
\tag{1}
\]
and write the original physical roots as \(z\nu\). Let
\[
\delta_s=\log|s|,\quad s=t,u,\qquad
\delta_\Sigma=\delta_t+\delta_u,\qquad H=h_0\beta.
\]
The mean boundary is the full closed annular boundary
\[
\partial\mathcal Z=C_{e^H}-C_1.
\tag{2}
\]
For one labeled product component of the expanded terminal \(P_D\) current, the auxiliary circles are
\[
C_a=C_{e^{H+c_a}},\qquad
c_a\in\left\{-\frac{\delta_{\min}}2,\,
4\delta_\Sigma(j+1):0\le j\le D\right\}.
\tag{3}
\]
The original coefficient of this product component, the auxiliary \(1/D!\), all scalar diagonal factors, the abelian divisor, and the original-root Weyl factor are retained.

At fixed \(\xi\), use the full form
\[
\begin{aligned}
\Omega_\xi(z,X)
={}&
\prod_{a<b}Q(x_a/x_b)
\prod_{a,i}Q(x_a/(z\nu_i))\\
&\times F_N(z\nu,X)\,
d\mu(z)\prod_a d\mu(x_a),
\end{aligned}
\tag{4}
\]
where \(F_N=e^{R_N}B_N\) is the original physical source and filter. The remaining root-only kernel and real measure in (1) stay outside (4). In particular
\[
F_N(\lambda Z)=F_N(Z)
\tag{5}
\]
holds on the same original ratio annulus.

The closed-mean representation pairs (4) with \(\partial\mathcal Z\times\prod_a C_a\), summed with the complete original \(P_D\) coefficients. Nothing in the construction below changes the real offsets, their trace, or their hard compact chart.

## Explicit target and prism

Set
\[
h_a=\frac H4+\frac{aH}{4(D+1)},\qquad
\Delta=\frac{H}{4(D+1)},\qquad 1\le a\le D.
\tag{6}
\]
Assume
\[
\max_a|c_a|+\max_s\delta_s\le H/16,
\qquad \max_s\delta_s\le\Delta/8.
\tag{7}
\]
These hold for sufficiently large \(N\) in the intended range \(\delta_s\asymp N^{-2}\), \(D\le\kappa N\), at fixed small \(\beta\).

For \(z=e^{h+i\theta}\), define the target auxiliary circle
\[
T_a(z)=C_{e^{h+h_a}}=z\,C_{e^{h_a}}.
\tag{8}
\]
The equality is one of oriented circles; the target does not depend on which original level \(c_a\) occupied that label.

The \(a\)-th radial prism keeps the auxiliary angle \(\alpha_a\) fixed and uses
\[
x_a(\tau)
=\exp\!\left((1-\tau)(H+c_a)+\tau(h+h_a)+i\alpha_a\right),
\qquad 0\le\tau\le1.
\tag{9}
\]
Use this same formula on every face and every \(P_D\) component. Different labels may be transported in a fixed order, or regarded as coordinates of the same cubical prism. Intersections with polar divisors are excised coherently, with the orientation induced by (9).

Every mixed vertex
\[
\prod_{a\in S}C_a\prod_{a\notin S}T_a(z)
\tag{10}
\]
is pole-free for the full form on both complete mean circles in (2):

* On the top mean circle, a target relative height \(h_a\) lies at least \(cH\) above every original relative level \(c_b\).
* On the bottom mean circle, a target absolute height \(h_a\) lies at least \(cH\) below every original absolute level \(H+c_b\).
* Two target heights differ by \(\Delta|a-b|\), which exceeds the scalar radial shift by (7).
* Original-original pairs retain their original equal-level or separated-level guards.
* Target root-auxiliary ratios have height \(h_a\ge H/4\), uniformly separated from both \(\pm\delta_s\).

These statements give actual clear boundary cycles. They do not say that the interior of the prism avoids poles; its crossed poles are retained below.

The radial spread of every physical ratio during (9) is \(O(H)\), independently of \(D\). Choosing \(h_0\) within the spare original source-annulus constant therefore supplies the required source neighborhood for the entire prism and its grouped excisions.

## Outer-face cancellation

There are two exact ways to see that the terminal face is absent from the global answer.

First, on the terminal circles write \(X=zE\), with
\[
E_a\in C_{e^{h_a}}.
\]
All kernel ratios and the full source in (4) are independent of \(z\). In the logarithmic volume form, every additional \(d\mu(z)\) coming from \(d\mu(x_a)=d\mu(z)+d\mu(E_a)\) vanishes against the existing mean differential. Thus
\[
\int_{\partial\mathcal Z\times\prod_aT_a(z)}\Omega_\xi=0,
\tag{11}
\]
since the two mean circles have equal logarithmic period.

Second, the cancellation holds algebraically after the complete \(P_D\) sum. Expand \(P_D(C_{R_j}-C_b)\) into labeled product components, and use the same label-target \(T_a(z)\) for every original circle type. Every expanded monomial then has the identical terminal product \(\prod_aT_a(z)\), while its total signed coefficient is
\[
P_D(0,\ldots,0)=0,\qquad D>0.
\tag{12}
\]
This retains the original normalized coefficient sum; it introduces no new external factorial. A common finite angular subdivision does not spoil (12), provided it is applied identically to every original circle type and its transported target.

Equation (12) is a cancellation of an explicitly supplied outer face. It is not a termwise invocation of the unanchored auxiliary theorem on an angularly restricted source.

## Exact annular correction

At each mean boundary point put
\[
R_a(z)=C_a-T_a(z).
\tag{13}
\]
This is a literal closed annular boundary difference with its actual orientation. The algebraic identity
\[
\prod_aC_a
=
\sum_{S\subset\{1,\ldots,D\}}
\left(\prod_{a\in S}R_a(z)\right)
\left(\prod_{a\notin S}T_a(z)\right)
\tag{14}
\]
is valid against the complete coupled form because every vertex in its expansion is one of the clear products (10).

Combining (11) or (12) with (14) gives the exact global-current representation
\[
\boxed{
\int_{\partial\mathcal Z\times\prod_aC_a}\Omega_\xi
=
\sum_{\varnothing\ne S\subset\{1,\ldots,D\}}
\int_{\partial\mathcal Z
\times\prod_{a\in S}R_a(z)
\times\prod_{a\notin S}T_a(z)}
\Omega_\xi.
}
\tag{15}
\]
It is then summed with precisely the original \(P_D\) coefficients and integrated over the unchanged real section (1).

Each \(R_a\) can be evaluated by the one-variable residue theorem while all other coordinates remain on their specified boundary factors. Keeping that residue sum grouped before treating the next variable gives the full ordered capture current. Every later residue acts on the complete preceding captured configuration, including the original source and all pair factors. There are at most \(D\) auxiliary eliminations, but neither unanchored capture histories nor mixed composite histories are discarded on that basis.

At a collision, define the grouped residue by its annular boundary difference (13). Separate formulas with inverse node differences are not the definition. This prescription retains higher intersections and their jets.

The subset count is \(2^D-1\). If the residue families are subsequently resolved generically, the first step has at most \(4(n+D)\) labeled root/auxiliary candidate families. After captures, every surviving pole still descends from an original physical pair factor, so there are at most \(4N^2\) candidate incidences at one step. Higher pole order changes the residue jet, not this location count. At most \(D\) ordered eliminations therefore give an \(\exp[O(D\log(N+D))]\) allowance for generic capture histories. This counts histories, not expanded jet terms, and is not a norm for their grouped periods.

## Pole inventory and orientation

The primitive poles crossed when transporting \(x_a\) are exactly
\[
x_a=s z\nu_i,\quad x_a=z\nu_i/s,\quad
x_a=sx_b,\quad x_a=x_b/s,
\qquad s=t,u.
\tag{16}
\]
Their radial membership is explicit. On the top mean circle the sweep is outward from relative height \(c_a\) to \(h_a\), and \(R_a\) is the negative positive-annulus boundary. On the bottom mean circle the sweep is inward from absolute height \(H+c_a\) to \(h_a\), and \(R_a\) is the positive positive-annulus boundary.

Consequently the logarithmic residue of a forward node has the usual \(R_s\), but its contribution to a top annular correction has the additional minus sign. Inverse-node residues already carry their own inverse-kernel sign. No common one-sided sign is imposed after collapsing the poles.

For original-root poles:

* On the top boundary, an inner level \(c_a=-\delta_{\min}/2\) crosses \(x_a=sz\nu_i\) for both colors, and crosses no inverse root node.
* A top outer level crosses no original-root node.
* No bottom sweep crosses an original-root node, because its terminal height remains greater than every \(\delta_s\).

This reproduces the original closed-mean selection of inner auxiliaries and forward root attachments.

For pair poles, let the other auxiliary \(x_b\) currently occupy either an original or target circle. Membership is the following strict radial test:
\[
\begin{array}{c|c|c}
&x_b\text{ original}&x_b\text{ target}\\ \hline
\text{top}&c_a<c_b\pm\delta_s<h_a&
c_a<h_b\pm\delta_s<h_a\\
\text{bottom}&h_a<H+c_b\pm\delta_s<H+c_a&
h_a<h_b\pm\delta_s<H+c_a .
\end{array}
\tag{17}
\]
The plus sign denotes \(x_a=sx_b\), the minus sign \(x_a=x_b/s\). The radial guards turn this into a simple order rule:

* At the top, a higher original level contributes both pair directions, a lower original level contributes neither, and an equal original level contributes only the forward direction. A lower target height contributes both directions; a higher target contributes neither.
* At the bottom, a lower original level contributes both pair directions, a higher original level contributes neither, and an equal original level contributes only the inverse direction. A higher target height contributes both directions; a lower target contributes neither.

Thus inverse-node currents are present in the actual prism. In particular the bottom equal-level term is inverse, while the corresponding top equal-level term is forward. These are fixed by (9) and (17), not by an assumed all-\(+1\) local branch. After prior captures, the same test is applied to the actual captured positions; the full grouped annular operation retains simultaneous contacts.

## Angular face and endpoint cut

The prism is defined before angular cuts and preserves every auxiliary angle and the mean angle. Subdivide those full circles afterward into any common finite angular cell structure. Every shared side face is then the restriction of the same map (9), with opposite induced orientations on the two adjacent cells.

Use the same polar excision on both restrictions. The corresponding Leray side pieces also agree with opposite orientations. Hence internal angular faces, including inverse-node cut pieces on those faces, cancel in the complete sum. This is a chain statement, not an estimate after absolute values. It does not apply to an arbitrary measurable multiplier whose angular boundary has not been supplied.

No original-root endpoint face is generated by (9): the real offsets \(\xi\) are fixed parameters throughout. Equivalently, on a face of (1), the \(n\) original-root logarithmic forms have rank at most \(n-1\), even on the auxiliary prism. Their wedge therefore vanishes. The original trace section remains exactly real.

If the finite completed fiber is inserted afterward, its cleared paths \(B_\sigma\) include both endpoint curtains. Their cut currents are inherited from (9), not independently prescribed. There is an explicit generic cut-index test. A central root pole associated with an auxiliary has logarithmic radial height
\[
\rho_a(\tau)+\epsilon\delta_s,\qquad
\rho_a(\tau)=(1-\tau)(H+c_a-h)+\tau h_a,
\qquad \epsilon\in\{-1,+1\},
\tag{18}
\]
where \(\epsilon=-1\) gives \(e_a/s\) and \(\epsilon=+1\) gives \(se_a\). Which of these lies in the central angular chart is fixed by the auxiliary phase.

Let \(b_\sigma\) be the logarithmic radial height of the cleared horizontal core segment. For an angular projection strictly inside that segment, its oriented crossing index is
\[
\boxed{
\mathbf 1_{\rho_a(0)+\epsilon\delta_s<b_\sigma<
\rho_a(1)+\epsilon\delta_s}
-
\mathbf 1_{\rho_a(1)+\epsilon\delta_s<b_\sigma<
\rho_a(0)+\epsilon\delta_s}.
}
\tag{19}
\]
At the two endpoint angles, the actual current is the joint incidence tube over the corresponding vertical endpoint segment. It is retained by the same punctured prism, including simultaneous or tangent contacts; it is not inferred from the strict-interior formula (19).

For example choose the cleared height so that its outward logarithmic height \(b_*>0\) obeys
\[
\max_a c_a+\max_s\delta_s<b_*<
\min_a h_a-\max_s\delta_s.
\tag{20}
\]
This is compatible with a fixed \(O(\beta)\) cleared height. On the top mean boundary every central node crosses the outward cleared horizontal once positively; on the bottom none does. For the inward horizontal at height \(-b_*\), neither boundary produces an interior horizontal crossing. In the Fourier-damping convention \(B_{\operatorname{sign}\lambda}\), these are respectively the negative- and positive-\(\lambda\) horizontal segments.

Thus the all-\(+1\) outward-stem branch from mixed-branch-reassembly occurs on an explicitly identified part of the actual global prism. Its endpoint incidence currents remain attached, and the opposite Fourier half-line has different horizontal indices. It is not legitimate to replace both by the same branch prescription.

## Target kernel bound

For two target auxiliaries,
\[
|\log|E_a/E_b||=\Delta|a-b|.
\]
By (7), all four denominator factors of \(Q(E_a/E_b)\) have modulus at least \(c\Delta|a-b|\), uniformly in their angular positions. Hence
\[
\sup_{\prod_a C_{e^{h_a}}}
\left|\prod_{a<b}Q(E_a/E_b)\right|
\le
C^{D^2}
\prod_{d=1}^{D-1}
\left(\frac{D}{Hd}\right)^{4(D-d)}.
\tag{21}
\]
The elementary sum
\[
\sum_{d=1}^{D-1}(D-d)\log(D/d)=O(D^2)
\]
then gives
\[
\boxed{
\sup |K_D(E)|
\le
\exp\!\left[CD^2\bigl(1+\log(1/\beta)\bigr)\right].
}
\tag{22}
\]
In particular no \(D^2\log D\) or \(D^2\log N\) survives this product estimate. Target-original cross pairs on a mixed vertex have \(cH\) radial clearance and contribute the same type of \(O(D^2\log(1/\beta))\) allowance. Original-original factors retain their initial guarded kernel; they have not been replaced by a bound with temperature-scale clearance.

The full source and filter are evaluated on their actual original-\(N\) configurations throughout. Equation (22) is only an auxiliary-kernel boundary bound. It makes no assertion about neutral auxiliary phases, heavy-slot coercivity, the signed core, or the norm of an initial annular boundary.

## Finite fiber interface and scope

Every term of (15) is a finite signed combination of clear vertices (10). On each such vertex, the actual fixed-real-FI identity from finite-completed-fiber can be inserted before any auxiliary residue is collapsed. It exposes \(q=2D\) original-root variables and keeps one signed rank-\(N-3D\) \(B_\sigma\)-core with its complete finite polynomial current. The source, filter, every raw Fourier phase, and all original normalizations remain exactly those of that identity.

At a cleared-path endpoint contact, its complete polynomial and the inherited polar tube are kept together. Applying a generic guarded-patch formula separately on opposite sides and then deleting the joining tube would change the actual current. No broad normal boundary is used here to justify an automatic termwise Fourier inversion.

The order of operations is therefore concrete:

1. Start with the actual complete closed mean and \(P_D\) current.
2. Apply the radial prism (9), its exact outer-face cancellation, and the annular identity (15).
3. If a local phase description is wanted, restrict this same prism to a common finite angular subdivision and retain its pole tubes before canceling shared faces.
4. Insert the full finite fiber on the resulting clear vertices, preserving the real FI line and the endpoint-retaining signed core.

This supplies the missing global transport data for these currents. It does not yet replace every initial annular face by a uniformly clear broad normal cycle. In particular an initial equal-level boundary separates opposite scalar nodes at regulator distance, while (17) assigns different inherited directions to their top and bottom corrections. Any further broad grouping must preserve those currents, their actual endpoint incidences, and their Fourier phases.

The remaining analytic problem is therefore localized to the complete initial-face and polar-stratum terms of a now specified global prism. The target face and auxiliary angular connectors are no longer unspecified. No uniform dense-current norm or final entropy conclusion follows from the target estimate (22) alone.
