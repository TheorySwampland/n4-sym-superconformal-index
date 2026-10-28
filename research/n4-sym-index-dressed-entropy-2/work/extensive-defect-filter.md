# An entire filter on the complete defect current

Date: 2026-10-28. Eleventh analytic batch. Status: evaluated complete filtered current on both quarter-root arcs, with an exact unfiltered complement. The filter is distinct from the all-mode filters used by the gauge-period route. No full-index pressure bound follows.

The entire insertion

\[
\Phi_0(z)=\exp[-64P_1(z)P_{-1}(z)]
\tag{1}
\]

has zero added-one upper pressure in the complete original index on both quarter-root arcs, uniformly over all transverse phases at \(t\le1/4\) and every bounded original radial Gaussian mask. It can also be carried through the actual contact hierarchy: on every old and new center contour it costs only \(e^{o(N^2)}\). Exact subtraction consequently bounds the **entire filtered extensive-defect current**, including its deformed bulk and every contact endpoint, by the raw cap \(4/243\). The same original Gaussian annulus is included.

This is an analytic insertion, not the hard gauge-moment mask from the earlier remainder. The residual insertion \(1-\Phi_0\) remains inside the exact signed current.

## Complete physical domain

Use

\[
x=r e^{i(\sigma\pi/2+\eta)},\qquad
r=e^{-\delta},\qquad
\sigma\in\{1,-1\},\qquad |\eta|\le\delta/4,
\]
\[
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p,
\]
\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{2}
\]

Eventually take \(\delta=\delta_N=1/\log(N+e)\). All estimates below hold for \(0<\delta\le1/100\). The physical envelopes are

\[
|h_m|\le\frac{4t^m+2t^{2m}}{(1-t^m)^2}\le8t^m,
\qquad
|h_m|\le\frac{6t^m}{(1-t^m)^2}.
\tag{3}
\]

The complete original singlet subtraction is retained:

\[
e^{-\sum_m f_m/m}=(1-x)e^{-G},
\qquad G=\sum_m g_m/m,
\qquad |(1-x)e^{-G}|\le2e^{16/3}.
\tag{4}
\]

Inserting (1) changes only the quadratic \(P_1P_{-1}\) coefficient. It does not change (4).

## A directional bound for every physical mode

Put

\[
\kappa(z)=\frac{|z|+\operatorname{Re}z}{2}
=(\operatorname{Re}\sqrt z)^2.
\tag{5}
\]

The elementary inequality \(\kappa(z+w)\le\kappa(z)+|w|\) will be used without changing the physical source. For \(m\ge2\), the following uniform bound holds:

\[
\boxed{\kappa(f_m)\le
1-\frac{1-r^m}{16}.}
\tag{6}
\]

To prove it, set \(s=m\delta\). If \(m\) is odd, the exact root factor is \(\pm i\), so

\[
\kappa(x^m)
\le\frac{e^{-s}}2(1+s/4)\le\frac12.
\]

For odd \(m\ge3\), (3) gives \(|g_m|\le16t^m\le1/4\), hence \(\kappa(f_m)\le3/4\).

If \(m\equiv2\pmod4\), the root factor is \(-1\). Thus

\[
\kappa(x^m)
=\frac{e^{-s}}2(1-\cos(m\eta))
\le\frac{s e^{-s}}8<\frac1{16}.
\]

Also \(|h_m|\le32/75\), with the maximum of the second envelope in (3) attained at \(m=2,t=1/4\). Consequently

\[
\kappa(f_m)<\frac1{16}+\frac{64}{75}
<\frac{15}{16}.
\]

Finally, for \(4\mid m\),

\[
|1-x^m|
\le(1-r^m)+r^m m|\eta|
\le\frac54(1-r^m),
\]

where \(s e^{-s}\le1-e^{-s}\) was used. Since \(|h_m|\le8t^m\le1/32\),

\[
\kappa(f_m)\le r^m+\frac5{128}(1-r^m)
=1-\frac{123}{128}(1-r^m).
\]

These three bounds imply (6), for every transverse phase. No real-resonant-source assumption is used.

The same proof gives a slightly more useful bound for the original scalar-plus-regular Gaussian realization. Define

\[
\alpha_m=\operatorname{Re}x^m+|g_m|-64\mathbf1_{\{m=1\}},
\qquad \beta_m=\max(\alpha_m,0).
\tag{7}
\]

Since \(\operatorname{Re}x^m\le\kappa(x^m)\), every higher mode obeys the same upper bounds just proved. For \(m=1\), \(\operatorname{Re}x+|g_1|\le1+16t\le5\). Therefore

\[
\boxed{
\beta_1=0,\qquad
\beta_m\le1-\frac{1-r^m}{16}\quad(m\ge2),\qquad
\beta_m\le r^m+16t^m\quad(m\ge2).
}
\tag{8}
\]

This form controls the original field realization even after a radial restriction. No replacement field is required.

## Complete filtered-index estimate

For nonnegative \(\beta_m<1\), the Haar strong Szegő inequality and positive Gaussian linearization give, at every rank,

\[
\boxed{
\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{\beta_m}{m}|P_m|^2\right]dU
\le\prod_{m\ge1}(1-\beta_m)^{-1}.
}
\tag{9}
\]

For completeness, the underlying linear bound is

\[
\int_{U(N)}
e^{2\operatorname{Re}\sum_m c_mP_m}\,dU
\le e^{\sum_m m|c_m|^2}.
\tag{10}
\]

It follows by expanding the holomorphic exponential in Schur functions, using their \(U(N)\) orthogonality, and enlarging the sum from partitions with at most \(N\) parts to all partitions in the Cauchy identity. Applying (10) first and then completing every positive Gaussian radius gives (9). At each strict \(\delta>0\), the physical geometric envelopes give the needed full-mode dominated convergence. This is a bound for the positive gauge integral; the original field mask will remain inside its own conditional expectation.

Equation (8) implies

\[
\log\prod_{m\ge1}(1-\beta_m)^{-1}
=O\!\left(\delta^{-1}\log(1/\delta)\right).
\tag{11}
\]

For example, split at \(M=\max(4,\lceil\log8/\delta\rceil)\). Below \(M\), (6) bounds every denominator below by a constant times \(\delta\). Above \(M\), the displayed geometric envelope is less than \(1/2\), and its sum is \(O(\delta^{-1})\). The constants are uniform over all phases in (2).

Let \(\chi\) be any bounded measurable function of the original Gaussian radii, \(|\chi|\le1\). On the original unitary gauge contour, exact integration of their angles, followed by the complete Rayleigh integral, gives

\[
\left|\mathbb E\!\left[
\chi\,e^{\sum_m\sqrt{h_m/m}
((1-x^m)Z_mP_m+\overline Z_mP_{-m})}
\right]\right|
\le e^{\sum_m|g_m||P_m|^2/m}.
\tag{11a}
\]

This is the same Bessel identity used for the complete contact source. In particular, the original mask may depend on all radii and on the physical phases; it is not replaced by an event in a new Gaussian representation.

The modulus of the scalar factor contributes \(\operatorname{Re}x^m\), while \(\Phi_0\) contributes \(-64|P_1|^2\). Their combined gauge exponent is bounded by \(\sum_m\beta_m|P_m|^2/m\). The filter is center-invariant, so the original \(SU(N)\) reduction to \(U(N)\) is unchanged. Equations (4), (9), (11), and (11a) prove

\[
\boxed{
|I_N[\chi;\Phi_0]|
\le2e^{16/3}
\exp[O(\delta^{-1}\log(1/\delta))].
}
\tag{12}
\]

Thus \(I_N[\chi;\Phi_0]\) has zero added-one upper pressure at the slow radius for every bounded original radial mask. The argument includes the entire conditionally integrated Gaussian source before the final gauge bound. This is an upper estimate; a nonzero asymptotic amplitude is not asserted.

## The original Gaussian annulus

Retain the original asymmetric physical Gaussian completion and its phase-dependent norm

\[
W_0=\sum_m\sqrt{|h_m|/m}\,|Z_m|,
\qquad
\chi_{\rm ann}=\mathbf1_{\{N/200<W_0<10N\}}.
\tag{13}
\]

On the original unitary contour,

\[
0<\Phi_0=e^{-64|P_1|^2}\le1.
\tag{14}
\]

Taking \(\chi=\chi_{\rm ann}\) in (12) directly proves

\[
\boxed{
\limsup_NN^{-2}\log
(1+\sup_X|I_N[\chi_{\rm ann};\Phi_0]|)
\le0.
}
\tag{15}
\]

Every tail inside (13) is included in the same argument. No event from the positive Gaussian linearization used to prove the numerical Haar bound (9) is substituted for (13).

## Legal insertion on the actual contact contours

For a mixed string alphabet, write its individual particle coordinates as

\[
z_j=e^{-\delta\ell_j}e^{i\theta_j},
\qquad 0\le\ell_j\le H.
\]

Both the old and the new contact hierarchies have a fixed bounded \(H\); the conservative value \(H=23/4\) covers them. A common radial rescaling leaves \(P_1P_{-1}\) unchanged, so center the heights at \(H/2\). Put

\[
C=\sum_j\cosh(\delta(\ell_j-H/2))e^{i\theta_j},
\qquad
S=\sum_j\sinh(\delta(\ell_j-H/2))e^{i\theta_j}.
\]

Then \(P_1=C-S\), \(P_{-1}=\overline C+\overline S\), and therefore

\[
\operatorname{Re}(P_1P_{-1})
=|C|^2-|S|^2
\ge-N^2\sinh^2(H\delta/2).
\]

Consequently

\[
\boxed{
|\Phi_0|\le
\exp[64N^2\sinh^2(H\delta/2)]
=e^{O(\delta^2N^2)}.
}
\tag{16}
\]

The insertion is a symmetric holomorphic function of the nonzero gauge coordinates. The determinant jump identities therefore retain it by direct substitution at every contact. The same matching signs, intersection multiplicities, global \(SU(N)\) factor, and canonical rank remain. There is no additional filter pole or contour boundary. Unlike a hard unitary gauge selection, (1) is legal on all the actual string contours.

Equation (16) and the already completed source estimates imply that both near-quartet sums retain their cap \(4/243\) with \(\Phi_0\) inserted, for every bounded original radial mask. This includes the old near-quartet family \(\mathcal Q_N\) and the new family \(\mathcal U_N^\le\) from [extensive-defect-contact.md](extensive-defect-contact.md).

## The whole filtered extensive-defect sum

For an analytic insertion \(F\), the notation \(\mathcal D_N[\chi;F]\) means that \(F\) is inserted inside every assigned contact integral, evaluated on its full original-particle alphabet. It does not mean multiplication of an already integrated current by a scalar.

Write the exact new decomposition, with all insertions retained, as

\[
I_N[\chi;F]
=\mathcal Q_N[\chi;F]
+\mathcal U_N^\le[\chi;F]
+\mathcal D_N^{\rm new}[\chi;F].
\tag{17}
\]

Equation (12), the two near-quartet estimates, and (17) give, for every bounded original radial mask,

\[
\boxed{
\limsup_NN^{-2}\log
(1+\sup_X|\mathcal D_N^{\rm new}
[\chi;\Phi_0]|)
\le\frac4{243}.
}
\tag{18}
\]

The same conclusion holds for the old extensive-defect current before the additional contact move. In either case, this bounds its entire filtered signed sum. All defect counts in that remainder, all contact endpoints, and the deformed bulk are included. In particular, set \(\chi=\chi_{\rm ann}\) below.

The remaining identity is exactly

\[
\boxed{
\mathcal D_N^{\rm new}[\chi_{\rm ann};1]
=\mathcal D_N^{\rm new}[\chi_{\rm ann};\Phi_0]
+\mathcal D_N^{\rm new}[\chi_{\rm ann};1-\Phi_0].
}
\tag{19}
\]

There is no estimate for the last term below the gravitational allowance. The inserted filter does not identify this complement with the \(1-\Phi\) complement of any other route.

The phase-uniform cap in (18) permits the same original four-charge Cauchy and full Gaussian transfer as the near-quartet family: local gap \(2561/243000\), and complete Gaussian gap greater than \(1/250\) for localization strength at least \(256\), at the saved small-charge target. Every original charge tail and the phase-dependent original radial event are retained.

This compatibility result is supplementary to the newly evaluated extensive contact family. It neither evaluates the unfiltered extensive-defect pressure nor supplies an automatic intersection with a hard gauge mask, a row selection, or a different analytic filter.
