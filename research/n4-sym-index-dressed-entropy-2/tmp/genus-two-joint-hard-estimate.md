# Uniform hard radius for the joint genus-two packet

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. Status: a new dual-variable finite-jet estimate, an improved actual hard threshold, and a uniform joint hard graph for every previously retained genus-two node, awaiting independent review. The exploration entry, sixteenth coordination, and report completion requirement were read in full. The path was checked absent before writing. No parameter scan or unchanged certificate was run.

The purpose is to remove the moderate-radius gap in the [new constant-anchor estimate](genus-two-anchor-estimate.md), not to repeat the completed standard determinant pressure. The four-factor theta identity supplies a local second-jet anchor that was unavailable in the earlier Green-product bound. Together with the existing total zero-degree count, it shows that all but at most \(T=144Q\) actual character modes have normalized modulus at least \(\exp[-C\{Y+\log(NT+e)\}]\). The much smaller genus-two smoothing parameters constructed in the preceding batch therefore lie inside one uniformly controlled joint hard graph.

Every remaining soft equation is retained. This bounds the full hard density on that graph; it does not estimate the joint soft residue or supply a complete proper target boundary around the full elliptic families.

## Torsion centre and actual samples

Keep the current selected regulator

\[
\widetilde\alpha_N=\alpha_*+t_N,\qquad
\alpha_* =\alpha_0+1/Q,\qquad
T\alpha_*=(-68Q+159)+72\tau,
\quad T=144Q,
\tag{1}
\]

with the unchanged common selection bound

\[
|t_N|\le e^{-2E_N}/(CN^4T^2),\qquad E_N=O(\log^7N).
\tag{2}
\]

Write \(L_H=\omega(\mathbb Z+\sigma\mathbb Z)\), \(Y=\operatorname{Im}\sigma\), and normalize the actual eigenvalue by

\[
\lambda_\chi=2\pi i\omega\Lambda_\chi.
\]

At the torsion centre keep the raw quotient coordinate and choose its reduced representative by

\[
\beta_*^{\rm raw}:=\alpha_*/\omega
=\beta_*+a_0+b_0\sigma,\qquad
\beta_*=(A+B\sigma)/T,
\qquad |A|,|B|\le T/2,
\]

where \(a_0,b_0\) are integers. The unreduced character phase is retained below. Since the nonzero \(Q\)-primary part survives quotienting by \(H\),

\[
\operatorname{dist}(\beta_*,\Lambda)\ge c/T,\qquad
\operatorname{dist}(2\beta_*,\Lambda)\ge c/T,
\qquad \Lambda=\mathbb Z+\sigma\mathbb Z.
\tag{3}
\]

The exact dual construction in [the hard-spectrum input](../work/compact-bethe-spectrum.md) supplies actual character points \(\eta_\chi\), after the translated-sector identification, separated by

\[
s_N\ge c\sqrt{Y/N}.
\tag{4}
\]

Their distances from the trivial point on the quotient obey the same lower bound. The completed symbol is meromorphic on finitely many translated minimal covers; the sum of their zero degrees is at most \(T\). These are inherited algebraic and lattice statements. Their earlier divisor-normalization estimate is not used below.

## Four local factors

For a local quotient representative \(\eta\), the exact completed phase is

\[
r(\eta)=\xi e^{p\eta},\qquad
p=2\pi iB/T,\qquad |\xi|=1,\qquad |p|\le\pi.
\tag{5}
\]

Changing the representative changes only the actual unit sector phase. At an actual character sample the exact effective phase in the reduced physical eigenvalue formula is

\[
r_\chi
=e^{\kappa_\chi\beta_*^{\rm raw}}e^{-2\pi i b_0\eta_\chi}
=\xi_\chi e^{2\pi iB\eta_\chi/T},\qquad
\xi_\chi=
\exp\!\left[\frac{2\pi i}{T}
\{(A+Ta_0)u_\chi+(B+Tb_0)v_\chi\}\right]\in\mu_T.
\tag{5a}
\]

The first equality includes the theta quasiperiod from the flavour reduction. Character triviality on the original lattice makes \(\xi_\chi\) a \(T\)th root of unity. Thus (5) uses the full physical winding phase.

Use the [exact quartic factorization](second-order-theta-unfolding.md):

\[
\lambda_\xi(\eta)=
\frac{2\pi}{r(\eta)^2\theta_1(2\beta_*)\theta_1(\eta)}
\prod_{s=1}^4L_s(\eta),
\tag{6}
\]
\[
L_s(\eta)=A_s(\eta)-\epsilon_s r(\eta)B_s(\eta),
\quad
A_s=\theta_s(\beta_*-\eta/2),\quad
B_s=\theta_s(\beta_*+\eta/2),
\]
\[
\epsilon_1=-1,\qquad \epsilon_2=\epsilon_3=\epsilon_4=1.
\tag{7}
\]

On a fixed-radius disk about a reduced actual sample, every \(L_s\) and its fixed-order derivatives have upper bounds \(e^{CY}\). The theta functions are entire, so this disk does not require clearance from their zeros.

Set

\[
\mathfrak p_H=Y+\log(NT+e).
\tag{8}
\]

All constants in this note are fixed independently of the label, character order, and rank.

## Uniform second-jet anchor

Fix an actual nontrivial sample \(\eta_0\), and put

\[
\delta_\eta=\min\{1,\operatorname{dist}(\eta_0,\Lambda)\},\qquad
\delta_2=\min\{1,\operatorname{dist}(2\beta_*,\Lambda)\}.
\]

Equations (3)–(4) give \(\delta_2\ge c/T\) and \(\delta_\eta\ge c'N^{-1/2}\). If \(L_s(\eta_0)\) is not already at least \(e^{-C\mathfrak p_H}\), the two theta terms in (7) are comparable. Their arguments differ by \(\eta_0\), and a half-characteristic theta function has one zero modulo \(\Lambda\). The elementary theta lower bound therefore gives

\[
|A_s(\eta_0)|,|B_s(\eta_0)|
\ge e^{-CY}\delta_\eta.
\tag{9}
\]

The constants in the exponent may increase when absorbing the bounded factor \(r^{\pm1}\).

On a small local disk where the two terms are nonzero, define

\[
F_s(\eta)=\log A_s(\eta)-\log B_s(\eta)-p\eta-\log(\epsilon_s\xi).
\]

Let \(E_s=\theta_s'/\theta_s\), and let \(e_s\) be the corresponding half-period shift. Direct differentiation gives

\[
F_s''(\eta)=\frac14\{E_s'(\beta_*-\eta/2)
-E_s'(\beta_*+\eta/2)\}
\]
\[
=\frac14\{\wp(\beta_*+\eta/2+e_s)
-\wp(\beta_*-\eta/2+e_s)\}.
\tag{10}
\]

The elliptic addition identity expresses this difference as a nonzero half-period factor times

\[
\frac{\theta_1'(0)^2\theta_1(2\beta_*)\theta_1(\eta)}
{\theta_s(\beta_*-\eta/2)^2\theta_s(\beta_*+\eta/2)^2}.
\tag{11}
\]

Its sign and bounded half-period factor are irrelevant to the estimate. Theta-product bounds, (3), and (4) imply

\[
|F_s''(\eta_0)|\ge e^{-CY}\delta_2\delta_\eta\ge e^{-C\mathfrak p_H}.
\tag{12}
\]

This lower bound does not assume a simple zero of \(L_s\), or any zero at all.

To transfer (12) to ordinary derivatives, put \(w=\epsilon_s rB_s/A_s=e^{-F_s}\). Then

\[
L_s=A_s(1-w),
\]
\[
L_s'=A_s'(1-w)+A_swF_s',
\]
\[
L_s''=A_s''(1-w)+2A_s'wF_s'
+A_sw\{F_s''-(F_s')^2\}.
\tag{13}
\]

When \(L_s\) is small, (9) and the derivative upper bounds make \(w\) uniformly close to one. If both \(L_s\) and \(L_s'\) were smaller than \(e^{-C\mathfrak p_H}\) with a sufficiently large fixed \(C\), the middle identity would force \(F_s'\) comparably small. The last identity and (12) would then force \(L_s''\) to be at least \(e^{-C\mathfrak p_H}\). Consequently

\[
\boxed{\max_{0\le j\le2}|L_s^{(j)}(\eta_0)|
\ge e^{-C\mathfrak p_H}.}
\tag{14}
\]

This is the new local analytic anchor. In particular, no degree-\(T\) product normalization or height of the minimal cover is charged in (14).

## Small value implies a nearby actual zero

The elementary local lemma needed here has fixed order two. Suppose \(f\) is holomorphic on a unit disk, \(\sup|f|\le M\), and

\[
\max(|f'(0)|,|f''(0)|)\ge a>0.
\]

Choose \(r\le ca/M\). If \( |f(0)|\le ca r^2\), then \(f\) has a zero in \(|z|<r\), after reducing the absolute \(c\). One proof uses the quadratic Taylor polynomial. If its linear coefficient dominates on the circle, ordinary Rouché applies. Otherwise its quadratic coefficient is bounded below; one root lies in \(|z|<r/10\), and one of the circles of radii \(r/2,r\) stays a fixed fraction of \(r\) from the other root. The quadratic lower bound there is \(ca r^2\), while the cubic remainder is \(O(Mr^3)\). This keeps the degree and constants fixed even at a double zero.

Apply the lemma to (14), using \(M=e^{CY}\) and \(a=e^{-C\mathfrak p_H}\). It gives fixed constants \(C_2,C_3\) such that

\[
|L_s(\eta_0)|<e^{-C_3\mathfrak p_H}
\quad\Longrightarrow\quad
\exists\eta_z:\ L_s(\eta_z)=0,\quad
|\eta_z-\eta_0|<e^{-C_2\mathfrak p_H}.
\tag{15}
\]

Choose \(C_2\) large enough that this last radius is less than \(s_N/10\) and \(\delta_\eta/10\). The zero disk then contains no quotient-period pole. A zero of \(L_s\) in that disk is an actual zero of the completed symbol (6).

By (6) and the theta upper bounds,

\[
\min_s|L_s(\eta_0)|\le e^{CY}|\lambda_\xi(\eta_0)|^{1/4}.
\]

Hence a sufficiently small normalized eigenvalue has a symbol zero in the disk (15). Distinct translated actual samples have disjoint such disks by (4). The inherited total symbol zero degree is at most \(T\), with all multiplicities retained. Therefore

\[
\boxed{
\left|\left\{\chi\ne1:
|\lambda_\chi(\alpha_*)|<e^{-C_4\mathfrak p_H}\right\}\right|
\le T.}
\tag{16}
\]

Zeros in different translated sectors are counted in their actual sectors. The argument uses the established sector identification and sample separation, rather than identifying unrelated phase samples on the quotient torus.

## Improved threshold at the unchanged selected phase

Define the enlarged retained set at the torsion centre by

\[
J_H=\{\chi\ne1:|\lambda_\chi(\alpha_*)|<e^{-C_4\mathfrak p_H}\}.
\tag{17}
\]

The existing physical-flavour derivative bound and (2) change every normalized eigenvalue by much less than \(e^{-C_4\mathfrak p_H}\). Thus, after changing fixed constants,

\[
\boxed{|J_H|\le T,\qquad
|\lambda_\chi(\widetilde\alpha_N)|\ge e^{-C\mathfrak p_H}
\quad(\chi\notin J_H\cup\{1\}).}
\tag{18}
\]

In the original normalization this is

\[
|\Lambda_\chi(\widetilde\alpha_N)|
\ge c\sqrt{NY}\,e^{-C\mathfrak p_H}.
\tag{19}
\]

The hard inverse logarithmic cost is \(O(N\mathfrak p_H)\). Its role here is the stronger local inverse radius, not an additional claim that the standard pressure problem was open.

The old intrinsic soft set used for constructing the selected genus-two families is contained in \(J_H\) for sufficiently large rank, because its threshold exponent

\[
E_H=C\{T^2Y+T\log(NTY+e)\}
\tag{20}
\]

dominates \(\mathfrak p_H\). At most \(T\) equations remain, even though the threshold has been substantially enlarged.

## One controlled joint graph for every old soft node

Use the quantitative root coordinates and derivative bounds from the [new node anchor](genus-two-anchor-estimate.md). The full standard map has analytic derivative bounds \(e^{C\mathfrak p_H}\) on a root neighborhood of radius \(e^{-C\mathfrak p_H}\). Equation (18) permits elimination of every direction outside \(J_H\) on a smaller radius

\[
\boxed{R_H=e^{-C_5\mathfrak p_H},}
\tag{21}
\]

with constants uniform over labels and character order. This is the actual hard implicit graph; no retained equation is divided out.

The selected two-sided scalar normalization gives, for every previously retained family,

\[
|\mu_{H,\chi}|\le e^{C\mathfrak p_H}|\lambda_\chi(\widetilde\alpha_N)|
\le e^{-E_H+C\mathfrak p_H}.
\tag{22}
\]

Thus \(\sqrt{|\mu_{H,\chi}|}\ll R_H\). Its balanced node and a fixed smaller node bidisk lie inside the same joint hard graph. This conclusion covers the regime formerly left by the moderate-radius alternative in the anchor note; that alternative used the weaker \(e^{-E_H}\) hard threshold.

The complete hard product remains an actual complement of the selected standard product. The retained eigenvalues have modulus below one in the original normalization for large rank, so their omission cannot increase the standard inverse-product bound. The relative determinant distortion, the full gamma variation, and all SU/logarithmic/frame units cost at most \(e^{CN\mathfrak p_H}\) after reducing the radius in (21). Consequently

\[
\boxed{\sup_{\text{joint hard graph}}
|\mathcal A_{H,J_H}|
\le |\mathcal Z_H|e^{o(N^2)},\qquad |J_H|\le T.}
\tag{23}
\]

For \(Y\le576Q\log N\) and \(Q\asymp\log^2N\), one has \(N\mathfrak p_H=O(N\log^3N)=o(N^2)\). The source neighborhood can be made small enough that its additional logarithmic variation is bounded, with only another fixed multiple of \(\mathfrak p_H\) in the radius.

The new result (23) is a quantitative input for a genuinely joint packet. It does not prove that the full genus-two families fit in this node graph, that a complete generic-target cluster is confined to a common boundary, or that the retained \(T\)-variable residue has subquadratic pressure. Every interacting soft character, larger-excess component, and outside face remains. The unresolved step has been reduced to that joint current rather than an unquantified hard radius.
