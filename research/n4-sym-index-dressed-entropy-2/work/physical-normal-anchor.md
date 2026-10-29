# Physical flavour polar anchor

Date: 2026-10-28. Seventeenth analytic batch from baseline cd8c1d4. Status: a new quantitative lower estimate for actual physical cross-normal and quartic detuning functions, with an explicit common refined flavour phase. **The complete genus-two normal-anchor hypothesis is not removed.** Its transfer to the full smoothing family and the complete mixed current remains unproved. New derivations await independent review.

The entry, specified input, report completion requirement, and sixteenth continuation were read. This path was checked absent before writing. No parameter scan, finite-rank calibration, or unchanged-proof review was run.

## Admission and result

The desired complete estimate is still

\[
\boxed{|C_Z/C_F|\le |\mathcal Z_H|e^{o(N^2)}}
\tag{1}
\]

for the actual full genus-two family, with a quantitative absolute adjugate anchor sufficient for the completed first normal jet. At a balanced node, this requires control of the entire normal product in

\[
|F_u(b_*)|^{-1}
\left|\frac{\mathcal Z_N(b_*)}{\mathcal Z_H}\right|,
\]

including every retained transverse character. A lower bound on one self-cubic coefficient is insufficient.

The new admitted intermediate inequality is

\[
\boxed{
\min_{f\in\{\Delta_{ab},\Omega_{b\mid a},\Omega_{a\mid b},
\Psi_{b\mid a},\Psi_{a\mid b}\}}
\log|f(\alpha_*+t'_N)|
\ge-CN\{E_N+\log(N+e)\}
=-o(N^2).}
\tag{2}
\]

It holds simultaneously for every polynomially numerous collection of the actual pairs satisfying the explicit polar condition below, at one common refined irrational phase \(t'_N\). Products of a polylogarithmic number of these factors still have subquadratic inverse logarithm. The selected phase is new; no bound in (2) is asserted at the previous \(t_N\).

The mechanism supplying (2) is an actual leading pole coefficient bounded below by a power of \(N\), together with degree \(O(N)\) on the original physical flavour torus. Thus this result uses more than generic nonvanishing or a coefficient-height upper bound. The exact finite-group criterion below identifies when this pole exists. It also identifies the cases to which this particular lower-bound proof does not apply.

## Actual physical function

Use the normalization and complete character expansion of the [physical cross-coupling calculation](../tmp/genus-two-cross-coupling-estimate.md):

\[
\lambda_c=2\pi i\omega\Lambda_c,\qquad
B(a,b)=D_{ab}-D_a-D_b.
\]

The physical kernel before the quotient rescaling is

\[
K_\alpha(h)=
E_1(h+2\alpha)-E_1(h-2\alpha)
+2E_1(h-\alpha)-2E_1(h+\alpha).
\tag{3}
\]

The quantities \(\lambda_c,D_c,\nu_c\) are its complete character sums, with respectively zero, one, and two further root derivatives and the original powers of \(\omega\). The physical source and every original root remain unchanged.

Fix the actual hard mask by the centre set \(J_H\). Its complement remains quantitatively hard throughout the allowed phase disk by the joint hard theorem. Put \(\epsilon_a=1\) when \(a^2\) is eliminated and zero otherwise, and similarly for \(\epsilon_b,\epsilon_+,\epsilon_-\), with the last two referring to \(ab,a/b\). Only nontrivial divided channels occur. Then

\[
\gamma_a=
\frac12(4\nu_a-\nu_{a^2})
+\frac{\epsilon_a}{2}
\frac{B(a,a)^2}{\lambda_{a^2}},
\tag{4}
\]

\[
g_{ab}=
2\nu_a+2\nu_b-\nu_{ab}-\nu_{a/b}
+\epsilon_+\frac{B(a,b)^2}{\lambda_{ab}}
+\epsilon_-\frac{B(a,b^{-1})^2}{\lambda_{a/b}},
\tag{5}
\]

\[
\Delta_{ab}=\gamma_a\gamma_b-g_{ab}^2.
\tag{6}
\]

These are finite jets of the actual hard-reduced physical map. A zero mask retains that channel and its forcing in the joint equation; it does not delete the channel. In particular, when a retained self or mixed channel participates, the displayed four-variable action does not describe the entire retained map.

The unconditional upper bound inherited from the cross-coupling calculation is \(e^{CP}\), with \(P=C\{Y+\log(NT+e)\}\). That upper bound alone was not admitted as a lower-anchor mechanism. The next calculation supplies an additional nonzero coefficient.

## Exact polar scope

Let \(a,b\) have order greater than two and be distinct inverse pairs. An admissible pole is specified by

\[
h\in H,\qquad p\in E_\tau,\qquad 2p=h,\qquad p\notin H,
\]

\[
\boxed{
a^2(h)\ne1,\quad b^2(h)\ne1,\quad
(ab)(h)\ne1,\quad(a/b)(h)\ne1.}
\tag{7}
\]

Both mixed exchange channels must be hard for the estimate below: \(\epsilon_+=\epsilon_-=1\). The self masks may be either zero or one. The latter allowance does not remove their retained equations.

There is an exact symbolic test for (7). Write the dual group additively just in this paragraph, and put

\[
K=\langle a,b\rangle,\qquad
S=\langle a+b,a-b\rangle,
\]

\[
\boxed{
\mathfrak p(a,b)
=1-\sum_{c\in(2a,2b,a+b,a-b)}
\frac1{\operatorname{ord}c}
+\frac1{|2K|}+\frac2{|S|}.}
\tag{8}
\]

Repeated characters retain their multiplicity in the sum; the trivial character has order one. The number of \(h\in H\) satisfying the four character inequalities in (7) is exactly \(N\mathfrak p(a,b)\).

To prove (8), intersect the four character kernels. The subgroup generated by \(2a,2b\) is \(2K\). Each of the other five pairs generates \(S\), and all four triple intersections and the quadruple intersection have annihilator \(S\). Inclusion-exclusion therefore gives the displayed expression without an enumeration of ranks or samples.

If \(H\) does not contain the full two-torsion \(E_\tau[2]\), every such \(h\) has a half lift outside \(H\): its four half lifts form a torsor for \(E_\tau[2]\), so they cannot all lie in \(H\). If \(H\) contains full two-torsion, an outside half lift exists precisely when \(h\notin2H\). Restricting the four characters to \(2H\) is the same as doubling them on \(H\), and \(|2H|=N/4\). Consequently the exact count of admissible \(h\) is

\[
\boxed{
\mathcal N_{ab}=
\begin{cases}
N\mathfrak p(a,b),&E_\tau[2]\not\subset H,\\[2mm]
N\{\mathfrak p(a,b)-\tfrac14\mathfrak p(2a,2b)\},
&E_\tau[2]\subset H.
\end{cases}}
\tag{9}
\]

The half-lift condition creates no additional zero-count obstruction. Indeed, each condition \(c(h)^2\ne1\) implies \(c(h)\ne1\), so pointwise inclusion of the admissible sets gives

\[
\mathfrak p(2a,2b)\le\mathfrak p(a,b),\qquad
\boxed{\tfrac34N\mathfrak p(a,b)\le\mathcal N_{ab}
\le N\mathfrak p(a,b).}
\tag{9a}
\]

Thus the exact admission alternative is \(\mathfrak p(a,b)>0\). A zero count supplies no polar anchor of this form; it does not imply that \(\Delta_{ab}\) or the physical normal factor vanishes.

There is also a short complete classification of the zero count. Put \(u=a+b\), \(v=a-b\), \(S=\langle u,v\rangle\). Under the initial restrictions on \(a,b\), the equality \(\mathfrak p(a,b)=0\) holds precisely in the following cases:

* \(S\cong C_2^2\).
* \(S\cong C_3^2\).
* \(S\cong C_4\times C_2\), with \(u,v\) of order four and \(u+v,u-v\) of order two.

For a direct proof, the restriction \(H\to\operatorname{Hom}(S,U(1))\) is onto. Fix \(x=u(h)\ne1\). The possible \(y=v(h)\) form a roots-of-unity coset of size \(m=|S|/\operatorname{ord}u\), because \(u,v\) generate \(S\). Failure of the four channel inequalities says this entire coset lies in \(\{1,x,x^{-1}\}\). If \(m\ge4\), this is impossible. If \(m=1\), the group \(S\) is cyclic and a generator avoids every nontrivial channel kernel. If \(m=3\), the coset equals \(\{1,x,x^{-1}\}=\mu_3\), forcing \(S=C_3^2\). If \(m=2\), the coset has the form \(\{y,-y\}\); containment forces \(x=-1\) with \(\{y,-y\}=\{1,-1\}\), or \(x=\pm i\) with \(\{y,-y\}=\{i,-i\}\). These give exactly the first and third cases. Their converses follow from the same character values.

In all three exceptional cases, both original characters have order at most six: \(u+v=2a\) and \(u-v=2b\). Consequently every pair with \(\max(\operatorname{ord}a,\operatorname{ord}b)>6\) has an admissible physical pole. This includes arbitrary macroscopic character order; the exceptional patterns are exact small-order character subgroups, even when the ambient rank grows.

Two useful sufficient classes follow immediately.

* If \(H\) is cyclic, choose a generator \(h\). Every nontrivial channel character is then nontrivial at \(h\), and a cyclic subgroup cannot contain full two-torsion. This works through all integer ranks for every pair under discussion.
* If the four channel characters have order at least six, their kernels occupy at most \(2N/3\) points. Hence \(\mathfrak p(a,b)\ge1/3\), and (9a) gives at least \(N/4\) admissible \(h\) for arbitrary rank-two \(H\).

The zero-count alternative is substantial. For independent characters on \((\mathbb Z/3)^2\), the four kernels are the four lines and cover the group. For independent primitive characters on \((\mathbb Z/4)^2\), avoiding the first two kernels forces the two values to be \(i\) or \(-i\); then a mixed character equals one. These are exact finite-group boundaries of this polar proof, not numerical examples substituted for the physical current. Formula (9) also handles low-order products when the original two character orders are large.

## Quantitative Laurent coefficient

Fix an admissible pole and put

\[
s=\frac{\alpha-p}{\omega},\qquad
m_c=c(h),\qquad
\ell_c=1-\frac{m_c+m_c^{-1}}2
=1-\operatorname{Re}m_c.
\tag{10}
\]

Only the \(2\alpha\) terms of (3) are singular at \(p\), because \(p\notin H\). The completed character trace, with its actual period multiplier \(m_c\), gives

\[
\boxed{
\lambda_c=\frac{\ell_c}{s}+O(1),\qquad
D_c=-\frac{m_c-m_c^{-1}}{4s^2}+O(1),\qquad
\nu_c=\frac{\ell_c}{2s^3}+O(1).}
\tag{11}
\]

Condition (7) makes every displayed divided eigenvalue have a nonzero leading residue. No assertion about the order of a degenerate exchange zero is needed.

For \(z=a(h)\), \(w=b(h)\), define

\[
C(z,w)=zw-(zw)^{-1}-z+z^{-1}-w+w^{-1}
=\frac{(z-1)(w-1)(zw-1)}{zw}.
\]

Direct character algebra gives

\[
\frac{C(z,w)^2}{16\ell(zw)}
=-\frac12\ell(z)\ell(w),\qquad
4\ell(z)-\ell(z^2)=2\ell(z)^2.
\tag{12}
\]

In (5), the direct cubic term has coefficient \(\ell_a\ell_b\) at \(s^{-3}\), and each hard mixed exchange contributes \(-\ell_a\ell_b/2\). Hence the two mixed channels cancel that leading pole. In (4), the direct self coefficient is \(\ell_a^2/2\), and a hard second harmonic contributes \(-\ell_a^2/4\). Therefore

\[
\boxed{
g_{ab}=O(s^{-2}),\qquad
\gamma_a=
\frac{(2-\epsilon_a)\ell_a^2}{4s^3}
+O(s^{-2}),}
\tag{13}
\]

with the analogous expression for \(b\), and

\[
\boxed{
\Delta_{ab}=
\frac{(2-\epsilon_a)(2-\epsilon_b)
\ell_a^2\ell_b^2}{16s^6}
+O(s^{-5}).}
\tag{14}
\]

Thus the mixed cancellation strengthens the determinant anchor rather than making it vanish.

Clear exactly the divided eigenvalues:

\[
Q_{ab}=
\lambda_{a^2}^{\epsilon_a}\lambda_{b^2}^{\epsilon_b}
\lambda_{ab}^{2}\lambda_{a/b}^{2},\qquad
k=\epsilon_a+\epsilon_b+4\le6,
\]

\[
F_{ab}=Q_{ab}\Delta_{ab}.
\tag{15}
\]

Its pole order at \(p\) is exactly \(6+k\). The leading coefficient in the \(s\) coordinate is

\[
c_s=
\frac{(2-\epsilon_a)(2-\epsilon_b)}{16}
\ell_a^2\ell_b^2
\ell_{a^2}^{\epsilon_a}\ell_{b^2}^{\epsilon_b}
\ell_{ab}^{2}\ell_{a/b}^{2}.
\tag{16}
\]

Every nontrivial character value is a root of unity of order at most \(N\), so every nonzero \(\ell_c\ge cN^{-2}\). The actual physical-coordinate coefficient consequently satisfies

\[
|c_s|\ge cN^{-8-2k},\qquad
|c_\alpha|=|\omega|^{6+k}|c_s|.
\]

The original quotient covolume gives
\(|\omega|\asymp(NY)^{-1/2}\ge c/N\). It follows that

\[
\boxed{|c_\alpha|\ge cN^{-14-3k}\ge cN^{-32}.}
\tag{17}
\]

This is a leading actual polar coefficient with a quantitative lower bound.

## Both quartic detunings

Define the actual branch-specific finite-jet functions

\[
\Omega_{b\mid a}=\gamma_a\lambda_b-g_{ab}\lambda_a,
\qquad
\Psi_{b\mid a}=
\gamma_a\partial_\alpha\lambda_b
-g_{ab}\partial_\alpha\lambda_a.
\tag{18}
\]

The other orientation interchanges \(a,b\). The displayed \(\Psi\) is a derivative combination, not the full derivative of \(\Omega\).

By (11) and (13),

\[
\Omega_{b\mid a}
=\frac{(2-\epsilon_a)\ell_a^2\ell_b}{4s^4}
+O(s^{-3}),
\]

\[
\Psi_{b\mid a}
=-\frac{(2-\epsilon_a)\ell_a^2\ell_b}
{4\omega s^5}+O(s^{-4}).
\tag{19}
\]

Clear only

\[
Q_a=\lambda_{a^2}^{\epsilon_a}\lambda_{ab}\lambda_{a/b},
\qquad k_a=\epsilon_a+2\le3.
\]

The leading physical-coordinate coefficients of
\(F_{\Omega,a}=Q_a\Omega_{b\mid a}\) and
\(F_{\Psi,a}=Q_a\Psi_{b\mid a}\) obey

\[
c_{\Omega,a}
=\frac{2-\epsilon_a}{4}\omega^{k_a+4}
\ell_a^2\ell_b
\ell_{a^2}^{\epsilon_a}\ell_{ab}\ell_{a/b},
\qquad c_{\Psi,a}=-c_{\Omega,a},
\]

\[
\boxed{|c_{\Omega,a}|=|c_{\Psi,a}|
\ge cN^{-10-3k_a}\ge cN^{-19}.}
\tag{20}
\]

The additional flavour derivative and the conversion of its additional pole order to the physical coordinate cancel their powers of \(\omega\). Both orientations have the same lower bound. This is stronger than inferring that at least one complementary detuning is nonzero from \(\Delta_{ab}\).

## Degree on the physical flavour torus

The additive quasiperiods in (3) cancel under both original flavour periods. Every further root derivative is periodic. Hence the functions above are meromorphic on the original \(E_\tau\), without an \(N\)-fold character cover.

Their common possible physical pole set is

\[
P_H=[2]^{-1}H,\qquad |P_H|=4N.
\tag{21}
\]

The pole orders of \(\lambda,D,\nu\) there are at most one, two, and three. After clearing (15), each monomial has pole order at most \(k+6\); every zero of a divided eigenvalue has been cleared. Similarly, the pole orders of \(F_{\Omega,a}\) and \(F_{\Psi,a}\) are at most \(k_a+4\) and \(k_a+5\). Therefore

\[
\boxed{
\deg_\infty F_{ab}\le48N,\qquad
\deg_\infty F_{\Omega,a}\le28N,\qquad
\deg_\infty F_{\Psi,a}\le32N.}
\tag{22}
\]

Repeated channel characters retain their actual denominator multiplicities. Character coincidences or pole cancellations can only lower these upper bounds. The combined zero degree of the five cleared functions associated with one admitted unordered pair is at most \(168N\).

## Common refined phase

Keep the [existing regulator](../tmp/soft-regulator-selection.md),

\[
\alpha_*=\alpha_0+1/Q,\quad
T=144Q=O(\log^2N),\quad
E_N=O(\log^7N),
\]

\[
r_N=cN^{-4}T^{-2}e^{-2E_N},\qquad
I_N=[r_N/2,r_N].
\tag{23}
\]

All previously proved hard and soft upper estimates hold throughout the permitted phase disk. The old soft-zero and deep-Cartan exclusions remove real length less than \(r_N/32\); retain them all.

The normalization needed for a lower bound follows directly from the pole coefficient. If a cleared elliptic function \(F\) has degree \(D\le48N\) and an actual leading pole coefficient \(|c_p|\ge e^{-A_N}\), write its original-torus Green divisor formula as

\[
\log|F(\alpha)|
=b_F+\sum_zm_z\gamma_\tau(\alpha-z)
-\sum_qm_q\gamma_\tau(\alpha-q).
\]

The original \(\tau\) remains in a compact family, and
\(\log\operatorname{dist}(w,0)-C\le\gamma_\tau(w)\le C\).
Distinct points of \(P_H\) are separated by \(c/N\). Evaluating the pole-normalized formula at \(p\) gives

\[
b_F\ge-A_N-CD\log(N+e).
\]

Thus at distance at least \(\eta\) from every actual zero,

\[
\boxed{\log|F(\alpha)|
\ge-A_N-CN\log\frac{N+e}{\eta}.}
\tag{24}
\]

Equations (17) and (20) supply \(A_N=O(\log N)\). No unknown coefficient-height lower bound is hidden in (24).

Let \(M_N\le N^C\) count all admitted pairs across the standard labels, with their actual fixed hard masks. This includes all retained pairs or even all character pairs, since the number of standard labels is at most \(N(1+\log N)\). Around every zero of the five cleared functions, add a disk of radius

\[
\eta_N=\frac{r_N}{512(1+168NM_N)}.
\tag{25}
\]

The added real length is at most \(r_N/256\). The surviving part of \(I_N\) therefore contains a nonempty open interval. Choose the first member of a fixed enumeration of the dense irrational set \(\mathbb Q+\sqrt2\) in that open set. This defines one \(t'_N\) at every sufficiently large integer rank.

The old bounds remain because every old excluded set remains. Since \(T\alpha_*\) is an original period, torsion of \(\alpha_*+t'_N\) would force the real \(t'_N\) to be rational. The new phase is therefore nontorsion and preserves the required torsion exclusion.

Applying (24) and the old pole-free upper bound on every clearing product gives, simultaneously for all five functions,

\[
\log|f(\alpha_*+t'_N)|
\ge-CN\{E_N+\log(NM_NT+e)\}.
\tag{26}
\]

For polynomial \(M_N\), this is (2). A product involving \(O(T^C)\) such factors has inverse logarithm \(O(N\log^{7+2C}N)=o(N^2)\).

Only the common real phase has changed inside the already allowed interval. The values of \(Q,\delta,\tau\), the four physical radii, and the balance relation are unchanged. The limiting supporting point is unchanged. The hard spectrum is uniform on the disk; the retained soft upper thresholds remain small there; and the [selected scalar continuation](../tmp/selected-theta-continuation.md) reconstructs each retained family at the new phase with nonzero smoothing parameter. The [full source and basic-amplitude estimates](soft-regulator-pressure.md) apply to the same phase refinement. No unproved end-separation condition or geometric incidence is declared preserved merely by this analytic continuation.

## Full-normal transfer boundary

There are two separate remaining steps before (1).

First, the finite detuning is not the full transverse determinant. In a nonresonant two-pair sector, the quartic action has the actual coefficients

\[
\lambda_a I_a+\lambda_b I_b+
\tfrac12\gamma_a I_a^2+g_{ab}I_aI_b+
\tfrac12\gamma_b I_b^2.
\]

On the \(a\)-branch, its transverse \(b\)-pair coefficient is

\[
h_{b\mid a}
=\lambda_b-\frac{g_{ab}}{\gamma_a}\lambda_a
=\frac{\Omega_{b\mid a}}{\gamma_a}.
\tag{27}
\]

The corresponding normal product contains
\(\det D_{\rm hard}\,\Omega_{b\mid a}^{\,2}/\gamma_a\),
up to the controlled source and frame factors. Higher physical terms and every additional retained equation must still be included in the actual branch.

At a simultaneous critical point with
\(\lambda_a=A s^m+\cdots\) and
\(\lambda_b=B s^m+\cdots\), the relevant leading detuning is

\[
W_{b\mid a}=\gamma_a B-g_{ab}A.
\]

The elementary exact coefficient relation gives

\[
\max(|W_{b\mid a}|,|W_{a\mid b}|)
\ge
\frac{|\Delta_{ab}|\max(|A|,|B|)}
{2\max(|\gamma_a|,|\gamma_b|,|g_{ab}|)}.
\tag{28}
\]

Thus \(\Delta\) alone protects at least one leading complementary detuning, not both full normal factors. Equations (18)–(26) improve the finite-jet information in both orientations, but they still do not control the nonlinear physical remainder at the selected smoothing point. In particular, a lower scale \(e^{-CN E_N}\) need not dominate even a favorable remainder upper bound given by a fixed power of \(|\mu|\). No subtraction of that remainder is justified here.

Second, the actual smoothing parameter \(\rho_s(\alpha)\) is only established as a local solution of the infinite theta series
\(\Phi_s(\alpha,\rho_s(\alpha))=0\). The finite original-torus degree in (22) does not prove a controlled meromorphic degree for
\(C_F(\alpha,\rho_s(\alpha))\). Assigning that degree to the full normal function would be an additional unproved assertion.

One endpoint illustrates why this continuation issue cannot be ignored. At physical \(\alpha=0\), the genus-two argument \(V\) vanishes and the defining characteristic is odd, so
\(\Phi_s(0,\rho)\equiv0\) for every \(\rho\). The ordinary distinct-root physical pair multiplier becomes one, and the normalized Bethe map is at its physical target on that locus. This is a complete excess endpoint, not a nondegenerate full-normal anchor. Its complete mixed current must remain if this endpoint is used in a future continuation argument.

When (9) vanishes, when a mixed exchange remains soft, or when further character resonances occur, the corresponding full physical equations remain in the joint current. The present result neither divides an unproved eigenvalue nor assigns a separate packet to that sector.

## Current consequence

The new result is a quantitative nonzero polar coefficient, an exact finite-group admission alternative, and simultaneous physical-flavour lower bounds for the cross determinant and both quartic detunings. It is uniform through all integer ranks and includes arbitrary growing character order wherever (9) is positive.

It does not establish (1), a nonempty infinite-rank collection satisfying the complete ordinary packet hypotheses, separated ordinary ends, or a bound for the retained complete mixed current. The [ordinary completed packet theorem](../tmp/genus-two-level-estimate.md) therefore remains conditional on its quantitative full-normal and end hypotheses. No original coefficient ceiling, lower rate, or entropy comparison is changed by this estimate.
