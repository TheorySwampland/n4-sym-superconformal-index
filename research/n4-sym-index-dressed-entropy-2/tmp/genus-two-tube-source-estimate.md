# Whole genus-two tube source norm

Date: 2026-10-28. Sixteenth analytic batch, starting from 5427491. Status: a new quantitative source norm on an explicit finite resolved tube around the entire selected-regulator genus-two family. The tube is not asserted to be a complete proper target preimage. The preceding source and end estimates are inputs; no parameter scan or unchanged proof or certificate was rerun. New derivations await independent review.

The long parameter annulus lies inside translated near-standard root boxes. Its length therefore creates neither a coefficient loss nor an increasing number of source charts. The remaining finite edge annulus has controlled root jets, and every contact or vector end has the complete resolved atlas already proved. Together they give a source norm relative to the actual standard source with exponent \(O(N(Y+\log(NT)))\), without any normal inverse.

## Statement and normalization

Keep one selected family, its standard label \(H\), and
\[
d=\operatorname{ord}\chi>2,\qquad M=N/d,\qquad
P_N=1+Y+\log(NT+e),
\]
\[
|\omega|\asymp(NY)^{-1/2},\qquad
Y\le576Q\log N,\qquad T=144Q\asymp\log^2N.
\tag{1}
\]

The family is
\[
Q(A,\rho;z)=\sum_{j\in\mathbb Z}
A^j\rho^{j(j-1)/2}e^{j\kappa z}\theta_1(z+j\eta;\sigma),
\qquad t=e^{-\kappa\eta}\rho,
\tag{2}
\]
with the actual selected-flavour bound
\[
0<|\rho|\le e^{-E_H/4+CP_N},\qquad
E_H=C_1\{T^2Y+T\log(NTY+e)\}.
\tag{3}
\]
In particular \(-\log|t|\) dominates every fixed multiple of \(P_N\).

Use the complete proper top form
\[
\omega_N=\frac{\mathcal I_1^{N-1}}{N!}\,
\mathcal W_N
\prod_{i\ne r}\frac{\theta_p(z_iA_i)}{\theta_p(z_i)}
\,d\mu.
\tag{4}
\]
Its source, omitted row, SU frame, Weyl/reference factors, and original-period carries are unchanged.

Let \(\mathcal Y_N\) be a fixed compact strip for all \(N\) physical row multipliers, for example
\[
\mathcal Y_N=\{|G_i|<c_* \text{ for all }i,\quad
G_i=\log A_i,\quad \sum_iG_i=0\},
\tag{5}
\]
on the physical logarithmic branch. Here \(c_*>0\) is universal and small. An independent \((N-1)\)-target polydisk of radii \(c_*/(4N)\) lies inside this strip. Its radius cost is only \(O(N\log N)\). Using all rows in (5) avoids allowing the omitted row to grow with \(N\).

There is a finite union \(\mathcal U_{H,\chi}\) of actual centered root-coordinate boxes and resolved end charts that contains the entire physical family and all finite-target opening directions at its ends. Its chart number and coordinate costs satisfy
\[
\log\#\mathcal U_{H,\chi}\le CNP_N.
\tag{6}
\]
Every normal direction is present in the ambient boxes; no equation is frozen. On any graph resolution above this tube,
\[
\boxed{
\|\omega_N\|_{L^2(\mathcal U_{H,\chi}\cap A^{-1}(\mathcal Y_N))}
\le|\mathcal Z_H|\,e^{CNP_N}.}
\tag{7}
\]
The norm is the intrinsic positive integral of
\(i^{(N-1)^2}\omega_N\wedge\overline{\omega_N}\).

Equation (7) assumes no \(C_F\), \(C_\psi\), or normal singular-value lower bound. It makes no containment claim for a proper target preimage and no exclusion of attached components.

## Whole-cylinder source box

Choose \(C_0\) sufficiently large and put
\[
\varepsilon=e^{-C_0P_N}.
\tag{8}
\]
On the long annulus
\[
|A|\le\varepsilon,\qquad |\rho/A|\le\varepsilon,
\tag{9}
\]
the exact series (2), after every actual root translation and its common theta gauge, is a perturbation of the standard section. The root estimate proved in the [complete-source record](genus-two-source-estimate.md), equation (10), gives
\[
\max_i|u_i(A)-u_{H,i}|
\le C|\omega|e^{CY}\varepsilon.
\tag{10}
\]

Take the entire centered root box
\[
\mathcal B_H=\left\{\sum_i x_i=0,\quad
\max_i|x_i|<r_H\right\},\qquad
r_H=\frac{c|\omega|}{N^3T^3}.
\tag{11}
\]
Increasing \(C_0\) puts all of (9) inside its half-sized box.

The vector spacing at the standard configuration is at least \(c|\omega|\), and every actual selected flavour pole is at distance at least \(c|\omega|/T\). The original full gamma logarithmic derivative bound therefore gives
\[
\sup_{\mathcal B_H}|\mathcal Z_N|
\le|\mathcal Z_H|e^C.
\tag{12}
\]
The complete proper theta factors on (5) cost at most \(e^{CNP_N}\); any vector anchor division is separated in this near-standard box. The constant SU/reference coordinate changes cost at most \(e^{CN\log N}\). Since the box radius is at most one, its positive volume does not introduce an inverse-radius factor. Hence
\[
\|\omega_N\|_{L^2(\mathcal B_H\cap A^{-1}(\mathcal Y_N))}
\le|\mathcal Z_H|e^{CNP_N}.
\tag{13}
\]

The full annulus (9) uses one such box, irrespective of its modulus. In particular no estimate proportional to \(d\log(1/|\rho|)\) is used. Its box contains the nearby standard point and may contain other physical branches; (13) remains a source bound on that larger box.

## Finite edge cover

The exact cyclic action \(A\mapsto tA\) is a common translation of all roots, with its full nonzero exponential section unit. Modulo this action, the complement of (9) has representatives in
\[
e^{-C_2P_N}\le|A|\le e^{C_2P_N}.
\tag{14}
\]
Indeed, if \(|A|<\varepsilon\) but \(|\rho/A|>\varepsilon\), divide \(A\) by \(t\). Its new modulus is bounded above by
\(\varepsilon^{-1}|\rho/t|\le e^{CP_N}\)
and bounded below in the same way. The other end already lies in (14).

The low-jet and shifted-Wronskian estimates in the source record are uniform on (14), not only at its singular fibers. They give scales
\[
\delta=e^{-C_3P_N},\qquad
r_{\rm reg}=c|\omega|\delta/N^3,
\tag{15}
\]
with the following consequence. Remove the local end disks of parameter radius \(e^{-C_4P_N}\) about every actual branch or contact value in (14), retaining multiplicities. On the remaining edge:
\[
\min_{\substack{i\ne j\\\text{vector/flavour class}}}
\operatorname{dist}(u_i-u_j,\text{physical divisor})
\ge c|\omega|\delta,
\tag{16}
\]
and the roots admit local analytic labels with
\[
\max_i|\partial_Au_i|\le|\omega|e^{C_5P_N}.
\tag{17}
\]

For (16), a small vector gap would, by the first-three-jet bound, put the parameter inside one of the degree-at-most-three ramification charts. A small shifted gap would, by the degree-two \(w_\beta,w_{2\beta}\) bounds, put it inside a contact chart. The local Weierstrass discriminants have at most two critical factors, with their remaining unit bounded by \(e^{\pm CP_N}\). Excluding their parameter disks gives the lower derivative used in (17). The character phase spacing is at least \(c/d\), and the parameter disks are smaller than \(|A|/(Cd)\); thus all lifts are separated at the chosen scale. No normal Bethe determinant enters this argument.

The contact weight from the source record is bounded below by \(e^{-CP_N}\) on this regular edge. In the coordinate \(u=(A/A_c)^d\), a point close to the divisor \(u=1\) is precisely a point close to one of the actual phase lifts \(A_c\zeta_d^j\). The excluded contact disks cover those points. Elsewhere the weight is one or at least the displayed lower bound.

The full on-curve source estimate therefore gives
\[
|\mathcal Z_N(A)|\le|\mathcal Z_H|e^{CNP_N}
\tag{18}
\]
throughout the regular edge. Add the complete centered ambient root box of radius \(r_{\rm reg}\) at each chosen point. By (16), the source is holomorphic there. Its logarithmic variation is bounded by
\[
CN^2r_{\rm reg}/(|\omega|\delta)\le C.
\tag{19}
\]
The proper theta factors on (5) and the original coordinate normalization again cost at most \(e^{CNP_N}\). Thus every such box has
\[
\|\omega_N\|_{L^2(\text{box}\cap A^{-1}(\mathcal Y_N))}
\le|\mathcal Z_H|e^{CNP_N}.
\tag{20}
\]

A parameter mesh of spacing \(e^{-C_6P_N}/N^3\) suffices by (17). The area and boundary length of (14) are at most \(e^{CP_N}\), so at most \(e^{CP_N}\) regular parameter charts are needed, after changing the constant. Each is an ordinary analytic root chart; all \(N-1\) transverse directions are retained in its root box. The construction does not use an inverse-function theorem for the Bethe map.

## Full end and finite lift

The [complete end-source estimate](genus-two-end-estimate.md), equation (20), controls the missing end pieces:
\[
\|\omega_N\|_{L^2(\text{all end charts}\cap A^{-1}(\mathcal Y_N))}
\le|\mathcal Z_H|e^{CNP_N}.
\tag{21}
\]
It includes every \(M\) independent opening, both simultaneous-contact profiles, all vector sheets, and the proper source theta factors. Its coordinates retain positive opening-radius powers. Shrinking an end box to match (15) therefore improves its positive source integral and creates no inverse-radius cost.

The primitive family cover is degree \(d^2\). Its two exact deck generators act by common translations, actual \(K\)-permutations, and original-period carries. Each translated near-standard box has exactly the same physical pair source anchor \(\mathcal Z_H\). The dynamically elliptic source in (4) handles its off-shell period carry. Reference changes and root permutations transform the whole form, rather than only its on-curve value.

For a positive norm upper bound one may retain all these lifts and overcount overlaps. There are at most \(d^2\le N^2\) deck lifts, \(N!\) ordered root permutations, polynomially many center/reference choices, and \(C^M\) local end chart choices. Their logarithmic cost is \(O(N\log N)\). This bound retains their original normalization; it does not identify distinct sheets before the proper current is grouped.

Combining (13), (20), and (21), then summing the positive integrals over the finite cover, proves (6)–(7). Any further holomorphic graph resolution preserves the intrinsic integral by change of variables on its regular locus. Exceptional analytic sets have measure zero; no inverse Jacobian is introduced.

## A finite union of presentations

If several selected theta presentations meet or describe the same family, take the union of their source tubes. Positive-integral subadditivity gives
\[
\|\omega_N\|_{L^2(\bigcup_\nu\mathcal U_\nu\cap A^{-1}(\mathcal Y_N))}
\le
e^{CNP_{\max}}
\left(\sum_\nu|\mathcal Z_{H_\nu}|^2\right)^{1/2}.
\tag{22}
\]
The selected construction has at most a polynomial number of presentations: there are at most \(N(1+\log N)\) standard labels, at most \(T\) retained soft characters per label, and four scalar characteristics. Coincident presentations can be counted more than once in this norm bound, at a logarithmic cost only.

The standard-source theorem is an input. Thus whenever its complete anchors have zero upper quadratic pressure, the union source norm in (22) also has zero upper quadratic pressure. This is a bound on an actual resolved source integral, not on a new comparison kernel or a selected residue.

## Proper-current boundary

The tube contains the whole stated genus-two family and all its finite-target end openings, but it need not contain a connected proper target preimage. A small or identically vanishing mixed normal coefficient can attach another zero-target component that leaves every tube confined to these known families. Enlarging the current to that component may require a new source region; (7) does not supply its bound automatically.

Accordingly, (7) may be inserted into the inverse-free proper-pushforward inequality only after a complete packet \(X_\Gamma\) has been shown to lie in this tube, or in a finite union covered by (22), over an actual target polydisk with admissible total radius cost. Neither that containment nor the target radii are proved here. The harmless all-row restriction (5) costs \(O(N\log N)\); it does not replace the potentially much smaller scale imposed by a mixed or excess component.

The new endpoint is the full regular-plus-end source norm, with finite deck/Weyl/reference/period cover costs and no normal inverse. The complete genus-two proper-current pressure remains dependent on the separate cluster-boundary estimate.
