# Conditional signed moment of the local Ward defect

## Result

At zero spatial momentum, the local supersymmetry defect is the observable signed difference

\[
d(\omega)=\rho_{J_1}(\omega)-\omega s_{\chi_1}(\omega),
\tag{1}
\]

where \(s_{\chi_1}\) is the anticommutator spectral density of one specified spinor component of the flavor-current predecessor. With the component and CPT pairing stated below, \(d=w\), the spectral distribution of the local Ward functional. Its vacuum contribution cancels exactly.

If the complete local-defect Euclidean OPE has the protected leading coefficient and a smaller remainder, subtracted dispersion proves a filtered signed moment with value \(-\epsilon/18\) for \(d\), or \(-\epsilon/9\) for the doubled defect \(\rho_{\mathcal E}=2d\). Removing the filter requires additional real-frequency or contour control. The Euclidean coefficient by itself does not prove the ordinary moment.

The relation of a transverse-current response minus a momentum-contracted fermion response to a local supersymmetry variation already appears in [Caron-Huot, arXiv:0808.0155, section 5, equation (23)](https://arxiv.org/html/0808.0155#S5). That work also separates Euclidean OPE reasoning from nonperturbative Minkowski control. The present refinement is the explicit \(\mathcal N=4\) local double variation, component normalization, long-multiplet selection, and conditional first moment, not the general idea of the supersymmetric difference.

## Observable and sign convention

Use the unnormalized current and predecessor of [the protected spinor calculation](spinor-current-stress.md):

\[
\chi_T=\sqrt2\sum_iq_i\phi_i^\dagger\psi_i,
\qquad q_i=(1/2,-1/2,0),
\qquad C_J=\frac{3(N^2-1)}{8\pi^4}.
\]

Let \(\rho_{J_1}\) be the Fourier transform of the current commutator and \(s_{\chi_1}\) that of \(\{\chi_1(t),\chi_1^\dagger(0)\}\), using \(e^{i\omega t}\). The fermionic density is for one diagonal spinor component, not a trace over both components.

The transverse choice has \(K=J_1+iJ_2\) and \(h=2(H\pm P_3)\). At zero external spatial momentum, the momentum transfer in its Ward multiplier is zero. Spatial isotropy, absence of a parity-odd transverse response, and the appropriate CPT/conjugate-component pairing then give

\[
2\rho_{J_1}(\omega)
=2\omega s_{\chi_1}(\omega)+2w(\omega).
\tag{2}
\]

Here \(s_{\chi_1}\) is even and \(w\) odd in \(\omega\); if necessary these mean the corresponding conjugate-spinor averages. No directed nonzero-momentum even/odd identity is being assumed. Equation (2) proves (1) with \(d=w\), using only ordinary two-point spectra and the local functional in [local Ward remainder](local-ward-remainder.md).

The vacuum normalization supplies an independent check:

\[
s_{\chi_1,\mathrm{vac}}(\omega)
=\frac{\pi^3C_J}{6}|\omega|,
\qquad
\rho_{J_1,\mathrm{vac}}(\omega)
=\frac{\pi^3C_J}{6}\omega^2
\quad(\omega>0).
\tag{3}
\]

Thus \(d_{\mathrm{vac}}=0\). Neither term in (1) is separately integrable with first-moment weight at high frequency; the signed combination must be kept.

For comparison with retarded notation, let

\[
R_W(z)=-i\int_0^\infty dt\,e^{izt}\,
\mathcal L_q\!\left(\{\chi_1(t),\chi_1^\dagger(0)\}\right),
\qquad \operatorname{Im}z>0.
\]

Define the doubled analytic defect by

\[
\boxed{
\mathcal E(z)=-2R_W(z),\qquad
\rho_{\mathcal E}(\omega)=2\operatorname{Im}\mathcal E(\omega+i0)
=2w(\omega)=2d(\omega).}
\tag{4}
\]

These definitions use the local causal distribution, not a KMS property of an inserted state \(W\rho_\beta\). Where subtracted dispersion is valid,

\[
\mathcal E(z)=\text{contact}
+\int_{\mathbb R}\frac{d\omega}{2\pi}
\frac{\rho_{\mathcal E}(\omega)}{\omega-z}.
\tag{5}
\]

The protected coefficient found independently from the current and predecessor OPEs is

\[
\mathcal E(i\Omega)\big|_{\rm protected}
=-\frac{\epsilon}{9\Omega^2}.
\tag{6}
\]

Equivalently, its large-complex-frequency analytic term is \(+\epsilon/(9z^2)\). This sign reversal between \(z^2\) and \(\Omega^2\) is essential for the moment convention below.

## Filtered theorem

Put \(e(s)=\mathcal E(i\sqrt s)\), \(s>0\). Assume a subtracted retarded dispersion relation with the usual current contact polynomial of degree at most one in \(s\), and sufficient spectral growth control to evaluate the combination below. Oddness gives

\[
e(s)=P_1(s)+\int_0^\infty\frac{d\omega}{\pi}
\frac{\omega\rho_{\mathcal E}(\omega)}{\omega^2+s},
\tag{7}
\]

with the integral understood with its subtractions. Assume further that the complete nonlocal Euclidean remainder obeys

\[
e(s)=P_1(s)+\frac{M}{s}+o(s^{-1}),
\qquad M=-\frac\epsilon9.
\tag{8}
\]

Form

\[
\mathcal M_s[e]
=\frac{3s}{2}\left[e(s)-\frac85e(4s)+\frac35e(9s)\right].
\]

The constant and linear contacts cancel. Combining the three denominators yields

\[
\boxed{
\mathcal M_s[e]
=\int_0^\infty\frac{d\omega}{\pi}\,
\omega\rho_{\mathcal E}(\omega)w_s(\omega),
\qquad
w_s(\omega)=\frac{36s^3}
{(\omega^2+s)(\omega^2+4s)(\omega^2+9s)}.}
\tag{9}
\]

The filter is positive, at most one, and converges pointwise to one as \(s\to\infty\). Its \(\omega^{-6}\) ultraviolet decay makes (9) convergent under the usual current spectral degree, with infrared integrability treated separately. The density being filtered is signed, so positivity of \(w_s\) supplies no positivity inequality.

Substituting (8) proves

\[
\boxed{
\lim_{s\to\infty}\int_0^\infty\frac{d\omega}{\pi}\,
\omega\rho_{\mathcal E}(\omega)w_s(\omega)
=-\frac\epsilon9,}
\]

\[
\boxed{
\lim_{s\to\infty}\int_0^\infty\frac{d\omega}{\pi}\,
\omega\bigl[\rho_{J_1}(\omega)-\omega s_{\chi_1}(\omega)\bigr]
w_s(\omega)
=-\frac\epsilon{18}.}
\tag{10}
\]

No differentiated OPE remainder is needed. One may take \(\sqrt s=2\pi nT\), so the three Euclidean values occur at \(n,2n,3n\). This is a statement about their analytic resolvents; it does not reinterpret a fermionic response at bosonic Matsubara frequency as a physical fermionic compact-frequency mode.

## Ordinary moment

A sufficient additional hypothesis is weighted absolute integrability of the exact signed spectral difference:

\[
\int_0^\infty d\omega\,\omega
\left|\rho_{\mathcal E}(\omega)\right|<\infty.
\tag{11}
\]

For a signed spectral measure, (11) means its weighted total variation. Dominated convergence in (9) then removes the filter and proves

\[
\boxed{
\int_0^\infty\frac{d\omega}{\pi}\,
\omega\rho_{\mathcal E}(\omega)=-\frac\epsilon9,
\qquad
\int_0^\infty\frac{d\omega}{\pi}\,
\omega d(\omega)=-\frac\epsilon{18}.}
\tag{12}
\]

For example, a genuine real-frequency bound

\[
|\rho_{\mathcal E}(\omega)|\leq C\omega^{-\Delta_*},
\qquad \omega\geq\omega_0,
\qquad \Delta_*>2,
\tag{13}
\]

suffices in the ultraviolet. The same statement applies to a remainder after an explicitly integrable spectral reference is separated. Low-frequency behavior and any discrete spectral contribution must still be controlled. The light-cone or zero-frequency distribution associated with the isolated protected \(z^{-2}\) OPE term must not be substituted for the exact infrared spectrum.

The all-multiplet low-dimension test in [local Ward remainder](local-ward-remainder.md) leaves only a dimension-three conserved vector as a source of a nonzero separated \(1/P^2\) term. In interacting simple N=4 SYM these are the SU(4) R-currents already included in (6). The test applies to short, semishort, and multiple-trace realizations as well; extra free-theory currents at exactly zero coupling are an exception.

The same note's long-sector shift makes the first allowed contribution scale as \(|P|^{-\Delta}\), rather than \(|P|^{2-\Delta}\), with \(\Delta>2\) for each long superprimary at an interacting point. This explains the candidate threshold in (13). It does not prove (13): an infinite multiplet sum, its coefficients, its real-axis remainder, and any uniform spectral gap still require control. Even a complete Euclidean asymptotic expansion does not by itself exclude oscillatory real-axis terms invisible to that expansion.

## Separate contour condition

A contour derivation requires control beyond the positive imaginary axis. Remove the local polynomial and write

\[
\mathcal E_{\rm nc}(z)=-\frac{M}{z^2}+\mathcal E_{\rm rem}(z),
\qquad M=-\frac\epsilon9.
\]

Assume analyticity in the upper half-plane, the appropriate boundary dispersion, and control of any real-axis singular contribution. A sufficient large-arc hypothesis is

\[
\boxed{
\int_{\substack{|z|=R\\\operatorname{Im}z\geq0}}
|z\mathcal E_{\rm rem}(z)|\,|dz|\longrightarrow0.}
\tag{14}
\]

For instance, a uniform \(O(R^{-2-\delta})\) bound with \(\delta>0\) over the entire upper semicircle implies (14). A sectorial estimate bounded away from the real axis does not control its endpoint regions and is not a substitute.

On the counterclockwise upper arc, the leading term gives

\[
\int_{\rm arc}z\mathcal E_{\rm nc}(z)\,dz
\longrightarrow-i\pi M.
\]

Closing the contour and taking the imaginary part of the real-axis integral then gives the signed moment \(M\), with any boundary distributions retained consistently. A weak arc condition can yield convergence of a signed cutoff moment without proving absolute convergence. Neither version bounds its total variation. Conditions (14) or a uniform complex estimate must not be inferred merely from (8); conversely, the dispersion-plus-dominated-convergence proof of (12) does not require a separate uniform large-semicircle OPE.

## Scope

All coefficients above use unnormalized fields. Dividing by \(C_J\) gives moments \(-\epsilon/(9C_J)\) and \(-\epsilon/(18C_J)\). The statements apply at a fixed theory parameter only once their analytic and remainder assumptions hold. Uniformity in \(N\), in the thermodynamic prescription, or in the strong-coupling tail is an additional requirement and is not supplied by the numerical moment value.

This signed cancellation is not a positive residue bound, a bound on \(\int\omega|d|\), or an off-strip continuation theorem. The unconditional algebra fixes the spectral difference and its protected coefficient; the filtered and ordinary moment conclusions have the distinct hypotheses stated above.
