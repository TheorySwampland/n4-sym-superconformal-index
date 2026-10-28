# Original cyclic cap normalization and incidence limit

Date: 2026-10-28. Status: evaluated original moving-orbit simple-cap conversion and complete cap-basis bounds; the original cubical-current assignment remains unresolved. The entry and the cyclic pressure, current, incidence and regulated-current notes were read. Two specialists developed the cap and chain components. No numerical study, unchanged-spectrum recheck, or independent review was performed.

## Result

The original rank-\(3m\) simple caps obtained by deleting a denominator in either moving cyclic orbit now have an exact zero-mode and conormal conversion. In the explicit ordering convention below,

\[
\boxed{
\operatorname{Res}^{\rm ordered}_{\mathcal C}\mathcal K_{N,j}
=(-1)^{j-b}\frac{\mathcal A_m}{C_W}\nu_b,
\qquad j\text{ in moving orbit }b\in\{1,2\}.}
\tag{1}
\]

The two factors \(1/m\), one from the original anchored cofactor and one from the effective tangent coordinate, cancel. The full original SU Cartan and Weyl normalization remains inside \(\mathcal A_m\).

Each cap descends to a punctured elliptic curve. Its six puncture residues and an explicitly chosen pair of handle periods satisfy

\[
\boxed{
\max_{\gamma\text{ in the specified cap generator set}}
\left|\int_\gamma
\operatorname{Res}^{\rm ordered}_{\mathcal C}\mathcal K_{N,j}\right|
\le C|\mathcal A_m|m^K e^{\beta m}
=\exp[O(m\log m)].}
\tag{2}
\]

This is an evaluated bound for actual original simple-cap forms, not merely for the previously specified rational cyclic density. It includes the exponentially close neck pair and the physical doubled-zero and doubled-pole boundaries.

It does **not** identify the cap chains selected by the original cubical current. Moreover, deleting a denominator in the anchor orbit gives differential rank \(N-3\), so those individual faces are excess-current terms and are not covered by (1). No full original component pressure or four-charge coefficient estimate follows yet.

The full local derivation is in [cyclic-cap-conversion.md](../tmp/cyclic-cap-conversion.md). A separate [chain-transport helper](../tmp/cyclic-incidence-chain-limit.md) proves that a proposed shortcut from a primitive torus through a finite normal-ray map can require an additional regular seam, even for a proper degree-two map with no base locus. This identifies a concrete missing step in that route; it is not a counterexample for the physical cube.

## Physical convention

Keep the exact parameters of [cyclic-bethe-pressure.md](cyclic-bethe-pressure.md):

\[
N=3m,\qquad \beta=\frac\pi{\sqrt{15}},\qquad
p=q=e^{-\beta-i\pi/5},\qquad
\delta=\frac\beta{N^2},
\]
\[
a=e^{-4\pi i/5-\delta/2},\qquad
t=a^2,\qquad v=p/a,\qquad tv^2=p^2,
\]
\[
P=p^m,\qquad A=a^m,\qquad T=A^2,\qquad V=P/A.
\tag{3}
\]

The complete original gamma kernel, Bethe multipliers and their period identities are those in [cyclic-bethe-current.md](cyclic-bethe-current.md). No mode or source specialization beyond the stated \(p=q\) family is introduced here.

Label particles by \(i=am+j\), with orbit label \(a=0,1,2\) and \(0\le j<m\), and fix label zero as the gauge anchor. In original quotient logarithms,

\[
w_i=\log(z_i/z_0),\qquad
\Omega_N=\bigwedge_{i=1}^{N-1}\frac{dw_i}{2\pi i},
\qquad F_i=1-A_i.
\]

The wedge and all denominator labels are ordered increasingly. Put

\[
\mathcal H_N=\frac{\mathcal I_1^{N-1}}{N!}\mathcal W_N,
\qquad
\mathcal K_{N,j}
=-\frac{\mathcal H_N\Omega_N}{\prod_{i\ne0,j}F_i}.
\tag{4}
\]

The minus sign is the one in the full period-transport identity. The extra factors multiplying (4) in a telescoped collective shift restrict to one on the component, so they introduce no derivative term in a regular simple complete-intersection residue.

Write \(L_{ij}=\partial_{\log z_j}\log A_i\) for the full symmetric logarithmic Jacobian, \(B_N\) for its anchored matrix, and \(B_{\rm eff}\) for the anchored \(2\times2\) effective Jacobian. On the regular cyclic curve, \(B_{\rm eff}\) has rank one. In the same Fourier convention on input and output,

\[
L_0=mL_{\rm eff},\qquad
\Delta_{\perp,m}=\prod_{r=1}^{m-1}\det L_r.
\tag{5}
\]

These are the completed full-source blocks already established in the spectrum and pressure notes.

## Anchored cofactor and conormal conversion

For labels \(j,k\) in moving orbits \(b,c\in\{1,2\}\), respectively,

\[
\boxed{
\operatorname{cof}(B_N)_{j,k}
=\frac{\Delta_{\perp,m}}m
\operatorname{cof}(B_{\rm eff})_{b,c}.}
\tag{6}
\]

One can read the signed cofactor as the coefficient of \(st\) in
\(\det(L+s e_0e_0^{\mathsf T}+t e_je_k^{\mathsf T})\). Projection onto the three normalized constant-orbit vectors contributes \(m^{-1/2}\) for each endpoint of either rank-one update. The zero block is \(mL_{\rm eff}\), and its one retained entry contributes \(m\). The total factor is \(1/m\), with the other blocks contributing exactly \(\Delta_{\perp,m}\). Schur-complement corrections cannot contribute at order \(st\), because the unperturbed three-dimensional zero block has rank one. This proves (6) without an undetermined Fourier phase.

On the component, the effective coordinates \(U_a=\log(Z_a/Z_0)\) satisfy

\[
dw_i=dU_a/m\quad(i\text{ in moving orbit }a),
\qquad dw_i=0\quad(i\text{ in orbit }0).
\tag{7}
\]

Choose a moving coordinate that is a local tangent parameter. Changing the original variables to the ordered \(N-2\) conormal functions \(F_i\), \(i\ne0,j\), followed by that tangent coordinate, uses (6). Equation (7) then cancels its \(1/m\). Comparing the two wedge orders with the effective rank-three calculation yields precisely \((-1)^{j-b}\).

The effective cap forms are

\[
\nu_1=-C_W\mathfrak n(\xi)v_Av_B\frac{d\log\xi}{2\pi i},
\qquad
\nu_2=-C_W\mathfrak n(\xi)v_Bv_C\frac{d\log\xi}{2\pi i},
\tag{8}
\]

with \(\mathfrak n(\xi)=(\xi+1)^2/\xi\). The existing signed normal quotient is

\[
\frac{\mathcal H_N}{\Delta_{\perp,m}}
=\mathcal A_m\mathfrak n(\xi),
\qquad
\log|\mathcal A_m|=O(m\log m).
\tag{9}
\]

Equations (6)–(9) prove (1), including all physical scalar factors. The normal orientation may instead be transported coherently under cyclic gauge relabeling, absorbing the displayed bookkeeping sign. An actual original chain must retain its corresponding orientation coefficient. The formula does not justify adding \(m\) cap contributions with a common positive incidence; without that identification, the valid bound sums their \(m\) magnitudes.

## Physical and ramification caps

At a simple ramification point of the effective map, write

\[
R(z_c e^w)=\xi_c+\frac12R_c''w^2+O(w^3).
\]

When the cap pair is the merging pair, its residue in the ordered-fiber coordinate, with the original normalization, is

\[
(-1)^{j-b}\mathcal A_m\frac{(\xi_c+1)^2}{R_c''}.
\tag{10}
\]

The other cap products are regular there. This follows from the two inverse velocities \(\pm\xi_c/(R_c''w)+O(1)\) and the actual differential \(d\log\xi=(R_c''/\xi_c)w\,dw+O(w^2)dw\).

At the physical doubled-zero fiber,

\[
R(Ae^w)=c_Aw^2+O(w^3),
\qquad
c_A=
\frac{\theta_P(A^3)\theta'_P(1)^2}
{\theta_P(A^{-1})\theta_P(A^2)^2},
\]

so the nonzero original cap residue is

\[
(-1)^{j-b}\frac{\mathcal A_m}{2c_A}.
\tag{11}
\]

Its reciprocal physical cap has the opposite residue with the reciprocal orientation. The inverse of \(c_A\) has at most polynomial size on all regulated residue classes of \(m\), including \(A\to1\). The complete theta estimates already established for the ordinary and neck ramification points give

\[
\sum_{\text{puncture}}
\left|\operatorname{Res}
\operatorname{Res}^{\rm ordered}_{\mathcal C}\mathcal K_{N,j}\right|
\le C|\mathcal A_m|m^K e^{\beta m/2}.
\tag{12}
\]

The norm zero at \(\xi=-1\) removes its apparent normal-product singularity. Equations (10)–(12) retain all six physical and ramification values; no pole-separation assumption excluding the neck pair is used. They describe the meromorphic continuation of this regular cap form, not every additional exceptional current that a resolution of the full base locus might attach.

## Elliptic cap periods

An individual cap is not generally a rational differential on the \(\xi\)-sphere. It does, however, descend farther than the ordered-fiber cover. If \(z\) is the complementary fiber point, \(\pi(z)=R(z)=\xi\), then
\(v_iv_j=v_k^2-\tfrac12\sum v^2\). Removing the fixed orientation sign in (1), the exact full original cap form is

\[
\boxed{
\vartheta_m
=-\pi^*\omega_m
-\mathcal A_m\frac{(R(z)+1)^2}{D_zR(z)}
\frac{d\log z}{2\pi i},
\qquad D_z=z\partial_z.}
\tag{13}
\]

It is meromorphic on the effective elliptic curve \(E_P=\mathbb C^*/P^{\mathbb Z}\). Over each simple ramification value, the two terms in (13) cancel at the ramified preimage. The sole cap pole is the unramified third preimage, with residue \(-\operatorname{Res}\omega_m\). This also holds at the doubled-zero and doubled-pole fibers. The ordered-fiber merging coordinate has local degree two over that complementary point, accounting for the doubled residue in (10)–(11).

Thus six puncture circles and two handle cycles generate the needed period data. Puncture residues alone are insufficient; the two handle periods are also bounded in the helper. The main estimates are as follows.

On a fixed central annulus \(|P|/r_0\le|z|\le r_0\), put \(w=P/z\). The complete theta products give

\[
\log R=c(A)\{z-w+O(r_0(|z|+|w|))\},
\]
\[
D_z\log R=c(A)\{z+w+O(r_0(|z|+|w|))\},
\qquad c(A)=-\frac{(A-1)^3(A+1)}{A^2}.
\tag{14}
\]

The error retains the factor \(c(A)\). At \(A\to1\), the exact balanced logarithm vanishes to third order in \(\log A\), so analytic division justifies this factor uniformly. Also \(|c(A)|\ge c m^{-3}\).

Choose the first handle as a fixed small circle. The long part of the second handle follows \(z=\sqrt P\,s\), \(s>0\), and is closed by a fixed path multiplied by \(P\). Along its neck segment, \(z\) and \(P/z\) have the same phase, so

\[
|D_zR|\ge c m^{-3}(|z|+|P/z|).
\]

The second term of (13) then costs at most \(C|\mathcal A_m|m^3|P|^{-1/2}\). The fixed closing paths are chosen in the finitely many parameter classes to avoid the complete limiting critical and physical divisors. The rational term \(\pi^*\omega_m\) retains the known residue norm and has neck clearance at least \(c m^{-K}|P|^{1/2}\). Its partial-fraction bound gives the conservative cost \(C|\mathcal A_m|m^K|P|^{-1}\). This proves (2) with the whole source retained.

For a specified projected cap current with coefficient sum \(W_m\) in this generator set,

\[
\left|\int\vartheta_m\right|
\le C W_m|\mathcal A_m|m^K e^{\beta m}.
\tag{15}
\]

Hence \(\log W_m=o(m^2)\) implies zero added-one quadratic rate for that specified original cap current. The original cubical current has not yet been shown to assign such a \(W_m\).

## Which original faces remain

If the deleted label \(j\) lies in the anchor orbit, the cofactor in (6) is zero. The selected \(N-2\) equations have differential rank exactly \(N-3\) at a generic regular component point. These are excess-current faces. Re-anchoring or changing coordinates cannot raise the rank of that same selected equation set. Replacing it by a different equation set would require a new current identity with its own boundary terms.

There is a collective relation: shifting every vertex of orbit zero, including the anchor and then regauging, equals the inverse of the two collective moving-orbit shifts. It controls that whole representative-change cocycle through the two moving cocycles. It does not assign or remove the separate original anchor-orbit faces.

A possible adapted period-lattice route also has a precise finite index. In \(\Lambda=\mathbb Z^{3m}/\mathbb Z\mathbf1\), the within-orbit differences \(e_{a,j}-e_{a,0}\), together with the two collective moving-orbit shifts, generate a sublattice of index \(m^3\). The quotient is \((\mathbb Z/m)^3\). That is a subquadratic combinatorial factor, but it is not yet a cubical-current transformation: the filling caps, torsion sectors and persistent base locus must still be retained. No cancellation of those terms is assumed here.

## Why the real cover has not yet supplied winding

The degree-ten real cover in [cyclic-bethe-incidence.md](cyclic-bethe-incidence.md) is valid: \(p^{10}>0\), so the original unit circle is a real oval on the cover, its finitely many translates are real-algebraic, and the pulled-back Bethe row divisors have degree \(O(N)\). It supplies a promising setting for direct incidence calculations.

It does not itself produce a selected component chain. A concrete test of the proposed normal-ray transport is

\[
X=\{z^2=(t\xi-1)(t\xi-2)\},\qquad
G:X\longrightarrow\mathbb C\times\mathbb C^*,\quad G=(t,\xi).
\tag{16}
\]

This is a smooth proper degree-two map with no base locus. The outer branch over \(|t|=3,|\xi|=1\) defines a globally primitive torus. Its fixed-\(\xi\) normal contraction pulls back an annulus as a four-holed sphere, with boundary relation

\[
\Gamma_++\Gamma_- -\gamma_+-\gamma_-=0.
\tag{17}
\]

The selected outer circle \(\Gamma_+\) alone cannot bound a chain whose other boundary lies only on the two inner normal-component loops. An additional regular seam or the other outer sheet is necessary. The [helper](../tmp/cyclic-incidence-chain-limit.md) proves this integral homology statement and the global primitivity of the input. Taking every finite-map sheet would change the original input. This example does not refute physical cubical seam cancellation; it shows why that cancellation still needs its own proof.

Generic orthant intersections can bound a global logarithmic pairing of the original torus. Without a localization/projector identity they do not give the winding of one cyclic component. Likewise, raw intersections of the actual multiannular fillings with normal divisors require a justified polar assignment: intermediate faces can contribute further residue chains. The persistent cleared Bethe base locus remains part of that assignment.

The checked primary topology results do not replace this construction. [Basu–Karisani's simplicial replacement theorem](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/efficient-simplicial-replacement-of-semialgebraic-sets/C32B4A3FA99FAF864D70274612ADA1C2) has bounds of the form \((sd)^{k^{O(\ell)}}\) for fixed homological degree \(\ell\), while general effective triangulation remains doubly exponential. Their [homology-functor theorem](https://arxiv.org/abs/2207.10497) also treats fixed homological degree with rational coefficients. Neither is the required integer coefficient bound for a current whose dimension grows with rank. Even a statement called singly exponential must have its exponent checked against the required \(\log W_m=o(m^2)\) threshold.

## Remaining physical current

The completed new result is the original moving-orbit simple-cap conversion (1), its complete puncture bounds, and its two-handle period bound (2). The main original excess current, the anchor-orbit faces, the differences of the three assigned cyclic chains, and their actual winding coefficients remain unbounded. The earlier raw cubical coefficient norm and ordinary-root count do not control these quantities.

All calculations are on the stated \(p=q\) family and ranks \(N=3m\). They do not resolve the independent spin-difference charge or provide a full four-charge phase contour. Consequently no original local-window or Gaussian entropy sector is removed by this note. A physical incidence and cap-gluing theorem, followed by the independent-charge transfer, is still required before the evaluated cap and rational-period bounds can become an original index estimate.
