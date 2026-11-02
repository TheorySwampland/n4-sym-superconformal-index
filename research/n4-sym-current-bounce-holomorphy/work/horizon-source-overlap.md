# Massive absorption from a source reaching the horizon

A source that reaches a regular horizon need not inherit the exponential mass suppression of a source at a fixed exterior radius. The near-horizon Rindler problem gives an explicit result: a smooth mixing potential of the form \(Fv\), acting on a unit-flux ingoing light wave, produces a massive-channel flux \(|v|^2/M^4\) at leading large mass. The gamma-function suppression of the massive mode cancels against its horizon spectral normalization. The companion [black-brane comparison](radial-string-mass-barrier.md) now transfers this result to the actual scalar radial operator at fixed energy.

This is a positive contribution to a specified massive-channel cut of a Schur self-energy. It is not the complete change of the boundary-current absorption. Forward conversion and the elastic-channel correction must still be combined, as in [the inclusive flux calculation](radial-string-inclusive.md). The calculation identifies the mass weight needed to sum horizon-reaching sources; it does not infer a finite-coupling bounce singularity or its removal.

## Exact Rindler resolvent

Let \(\kappa=2\pi T\) be the surface gravity and \(\rho\) the proper distance from the horizon. To leading order in a smooth nonextremal geometry,

\[
ds^2=-\kappa^2\rho^2dt^2+d\rho^2+ds_\perp^2,
\qquad F=\kappa^2\rho^2.
\]

Introduce an optical coordinate \(x=\kappa^{-1}\log(\kappa\rho)\), so \(d\rho/dx=\kappa\rho\), and set \(\eta=E/\kappa>0\). The homogeneous massive radial operator in this local model is

\[
H_M=-\partial_x^2+M^2\kappa^2\rho^2.
\tag{1}
\]

Its horizon is at \(x=-\infty\). Define \(G_M^R(E)=(H_M-(E+i0)^2)^{-1}\), with an ingoing horizon solution and a decaying solution at large \(\rho\). The two solutions are \(I_{-i\eta}(M\rho)\) and \(K_{i\eta}(M\rho)\). Their optical-coordinate Wronskian is \(-\kappa\), so

\[
\boxed{
G_M^R(E;x,x')=
\frac1\kappa I_{-i\eta}(M\rho_<)K_{i\eta}(M\rho_>).
}
\tag{2}
\]

For positive real argument, \(K_{i\eta}\) is real. The [Bessel connection formula](https://dlmf.nist.gov/10.27#E4) gives

\[
I_{-i\eta}(y)-I_{i\eta}(y)
=\frac{2i\sinh\pi\eta}{\pi}K_{i\eta}(y),
\]

and hence the exact positive spectral kernel

\[
\boxed{
\operatorname{Im}G_M^R(E;x,x')
=\frac{\sinh\pi\eta}{\pi\kappa}
K_{i\eta}(M\rho)K_{i\eta}(M\rho').
}
\tag{3}
\]

At a fixed \(\rho>0\), its diagonal is exponentially small as \(M\to\infty\). Equation (3), however, must be integrated against the actual source before drawing a conclusion about an exchange.

## A regular horizon-reaching mixing

Normalize the incoming light wave to unit optical flux,

\[
\psi_0(x)=\frac{e^{-iEx}}{\sqrt E}
=\frac{(\kappa\rho)^{-i\eta}}{\sqrt E}.
\]

Consider a local channel mixing

\[
W_{M0}(E,\rho)=-F(\rho)v(E)q\,a(\rho^2),
\qquad a(0)=1,
\tag{4}
\]

where \(a\) is smooth near zero and has compact support in a fixed small proper-distance interval. The factor \(F\) is the regular redshift factor of a bounded local mass mixing in the optical equation. The coupling \(v(E)q\) can depend on the channel; the following estimate does not assume that it is uniformly bounded over a string tower.

To first order in this mixing, the massive source is

\[
j_M(x)=Fv(E)q\,a(\rho^2)\psi_0(x).
\]

The outgoing massive flux into the horizon equals

\[
\mathcal P_M^{(2)}
=\operatorname{Im}\langle j_M,G_M^R(E)j_M\rangle_{L^2(dx)}
=\frac{\sinh\pi\eta}{\pi\kappa}
\left|\int dx\,K_{i\eta}(M\rho)j_M(x)\right|^2.
\tag{5}
\]

The sign and normalization follow by multiplying \((H_M-E^2)\psi=j_M\) by \(\psi^*\), integrating by parts, and retaining the ingoing boundary flux. Equation (5) uses \(\operatorname{Im}G\); a spectral-density convention with \(2\operatorname{Im}G\) has the corresponding extra factor two.

After \(y=M\rho\), the overlap is

\[
\int dx\,K_{i\eta}(M\rho)j_M(x)
=\frac{v q\kappa}{\sqrt E}\,
\kappa^{-i\eta}M^{-2+i\eta}
\int_0^\infty y^{1-i\eta}K_{i\eta}(y)
a(y^2/M^2)\,dy.
\tag{6}
\]

For fixed \(\eta>0\), or \(\eta\) in a compact positive interval, exponential decay of \(K_{i\eta}(y)\) and the local Taylor expansion of \(a\) give a full inverse-even-mass expansion. Its first term uses the [Bessel Mellin integral](https://dlmf.nist.gov/10.43#E19):

\[
\int_0^\infty y^{1-i\eta}K_{i\eta}(y)dy
=2^{-i\eta}\Gamma(1-i\eta).
\tag{7}
\]

Since

\[
|\Gamma(1-i\eta)|^2=\frac{\pi\eta}{\sinh\pi\eta},
\]

all thermal-frequency factors cancel in (5), giving

\[
\boxed{
\mathcal P_M^{(2)}
=\frac{|v(E)q|^2}{M^4}[1+O_\eta(M^{-2})].
}
\tag{8}
\]

If \(a=1\) for the entire Rindler model, the Mellin expression is exact as a convergent spectral overlap. The compact source used above instead supplies a genuine square-integrable source and the stated asymptotic. Its far-support part is exponentially small in mass; its horizon neighborhood supplies the polynomial leading term. Bounds uniform for unbounded \(E/\kappa\) require a separate large-order Bessel estimate and are not claimed by (8).

## Source zeros and mass weights

More generally, suppose the first nonzero source-profile coefficient is

\[
a(\rho^2)=a_k\rho^{2k}+O(\rho^{2k+2}),
\qquad k\geq0.
\]

The Mellin integral becomes

\[
\int_0^\infty y^{1+2k-i\eta}K_{i\eta}(y)dy
=2^{2k-i\eta}\Gamma(k+1)\Gamma(k+1-i\eta).
\]

Consequently

\[
\boxed{
\mathcal P_M^{(2)}
\sim\frac{|vqa_k|^2}{M^{4+4k}}
16^k(k!)^2\prod_{j=1}^k(j^2+\eta^2).
}
\tag{9}
\]

Any finite-order zero only improves the inverse-mass power. It does not yield an exponential bound over an arbitrarily heavy tower. Exponential barrier suppression is recovered for a source supported a positive proper distance away from the horizon. A source flat to all orders at the horizon can have a different, profile-dependent intermediate scale; finite-order smoothness alone does not fix it.

In the actual black brane, the Rindler expressions receive metric, source, and lower-order potential corrections. The natural scaling region for the fixed-frequency large-mass overlap is \(\rho=O(M^{-1})\). The [uniform horizon-layer comparison](radial-string-mass-barrier.md#uniform-comparison-for-a-horizon-reaching-source) proves that (8) transfers to the exact scalar diagonal operator and the classical unit-flux current, with relative error \(O((ML)^{-2})\). It uses the exact measure \(dx=dD/\sqrt F\), the canonical field map, and an envelope bound rather than a pointwise division by oscillating Bessel functions. The common global \(O(M^{-1})\) normalization cancels against the exact horizon Wronskian. The same argument applies to each fixed source-zero order in (9). Uniformity is restricted to compact positive \(E/\kappa\), a fixed smooth source profile, and that scalar channel; no growing-frequency or growing-spin theorem is inferred.

## The explicit quartic creator tower

The previously derived tidal interaction has a formal local optical mixing of the form (4), with

\[
v(E)=2E^2c_h,
\qquad c_h=\frac{\alpha'^2}{L^2r_h^2},
\qquad
M_m^2=\frac{4m}{\alpha'}.
\tag{10}
\]

For this specified vertex, summing the degeneracy at level \(m\) already gives the weights

\[
\sum_\alpha|q_{m\alpha}|^2
=\rho_m
=20\frac{2H_{m-1}^2-H_{m-1}^{(2)}}{m^2}.
\]

The required mass-weighted sum is finite:

\[
\boxed{
\sum_{m\geq2,\alpha}\frac{|q_{m\alpha}|^2}{M_m^4}
=\frac{\alpha'^2}{16}\,\mathcal C_4,
\qquad
\mathcal C_4=20[4\zeta(4,1,1)+\zeta(4,2)]
=3.16885590\ldots.
}
\tag{11}
\]

Here \(\zeta(a,b,\ldots)=\sum_{n_1>n_2>\cdots\geq1}n_1^{-a}n_2^{-b}\cdots\). The identity follows directly from \(H_{m-1}^2=2H_{m-1}(1,1)+H_{m-1}^{(2)}\). The convergent positive sum, rather than its decimal evaluation, is the estimate. Its tail beyond \(m_0\) is \(O(\log^2m_0/m_0^3)\).

Equation (11) controls the mass weight of this already summed four-oscillator vertex. Inserting an independent Hagedorn multiplicity would count states again and would give the wrong bound. Conversely, the fact that this one finite oscillator-degree vertex has a convergent sum does not establish the bound for the full string-field source, which includes arbitrary oscillator degree and background multiplicity.

For the exact local model with the full uncut Mellin overlap, the tower contribution is \(4E^4c_h^2(\alpha'^2/16)\mathcal C_4\). In the geometric application, the large-mass formula must first be made uniform over the chosen levels; low levels outside that regime cannot be assigned the same value merely by summing (8). Moreover, the isolated tidal term need not dominate the other GS/bosonic vertices outside its established high-energy window. No complete current correction is extracted from this expression.

## Meaning for the invariant current comparison

For a massive block and a local mixing operator, the second-order eliminated kernel has the form

\[
\Sigma^R(E)=W_{0M}G_M^R(E)W_{M0},
\qquad
\operatorname{Im}\Sigma^R=W_{0M}(\operatorname{Im}G_M^R)W_{M0}.
\tag{12}
\]

The latter is positive for a Hermitian mixing. It is the object estimated by (5). A positive massive-channel cut does not equal the complete change in the boundary spectral density: the massless solution, the real effective operator, boundary normalization, and all mixed terms change as well. The exact forward-unitary cancellation in the earlier flux note remains possible.

The result also distinguishes two different spectral statements. The optical Hamiltonian has no mass gap because its mass potential vanishes at the horizon; its absorptive kernel at a fixed exterior point can nevertheless be exponentially small. A source reaching the horizon tests that gapless region and has only polynomial mass suppression. In the Euclidean proper-volume energy norm, a useful \(M^2\|\phi\|^2\) coercive term can still survive. There is no contradiction: the source weights and Hilbert spaces differ.

Thus the exact IIB comparison needs the mass-weighted norm of the full horizon-reaching vertex, or a controlled mechanism excluding that part of the source. A fixed-radius tunneling estimate alone cannot replace it. The explicit quartic creator supplies one convergent weighted sector, while the complete invariant vertex and current response remain unresolved.
