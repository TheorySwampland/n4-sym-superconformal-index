# Konishi projection of the first massive graviton amplitude

This calculation completes the leading flat-string Konishi polarization in the five-point calculation of [first-massive-source.md](first-massive-source.md), for a new polarization choice with all four gravitons in an AdS$_5$ tangent subspace. Both NS–NS components, their relative normalization, and the AdS/S$^5$ right-moving reflection are included. The Ramond–Ramond component vanishes in this flat amplitude with four NS–NS gravitons. The result is an explicit all-$\alpha'$ polarized amplitude on the specified analytic kinematic slice, not the complete thermal one-point function on the flux background.

## Primary polarization

[Bargheer–Minahan–Pereira, arXiv:1311.7461v2, §2 and Appendices B.2–B.3](https://arxiv.org/html/1311.7461v2) identifies the normalized first massive primary vertex as

\[
V_K=-\frac1{16}U_R
\left(V_{1,T}+V_{2,T}+\frac{V_{3,T}}{\sqrt2}\right).
\tag{1}
\]

The subscript $T$ denotes the auxiliary ten-dimensional scalar used in that construction. The squared norms of the three displayed summands are respectively $44$, $84$, and $128$, with total $256$. In unit-normalized scalar states the magnitudes of their coefficients are therefore $\sqrt{11}/8$, $\sqrt{21}/8$, and $1/\sqrt2$. The overall minus sign follows the source's convention for the primary.

The operator $U_R$ is essential. It rotates the right-moving polarization by $\pi$ in two planes spanning the four AdS directions transverse to the massive momentum. On vector indices it acts as minus one on those four directions and plus one on the S$^5$ directions. Thus the physical primary is a scalar under the relevant AdS/S$^5$ subgroup, not simply the $SO(9)$ singlet previously computed. For zero S$^5$ momentum and currents supported in AdS$_5$, $U_R$ acts with sign plus on the symmetric two-index NS–NS component and sign minus on the three-form NS–NS component.

For reference, the auxiliary NS–NS polarizations are

\[
\epsilon_T=\Pi_{\mathrm{ST}},\qquad
\alpha_T=\frac16\Pi_{\Lambda^3},
\]

where the projector traces are $44$ and $84$. The extra factor in $\alpha_T$ compensates the fermionic vertex normalization; omitting it gives an incorrect interference between the two NS–NS amplitudes.

## Relative normalization

The [Guillen et al. recursion](https://arxiv.org/html/2104.03314v2#S3) uses a convenient field convention, rather than the normalized vertex convention of (1). It must be calibrated before the components are added. Let

\[
P=\phi_{mn}f_{1\,p}^{m}f_2^{pn},
\qquad Q=e_{RST}k_1^R\epsilon_2^S\epsilon_1^T.
\]

Its two-gluon currents are $\mathcal A_\Phi=2\sqrt{\alpha'}P$ and $\mathcal A_E=-2iQ$. The code retains the explicit $i$ in both analytic chiral copies; it does not replace the second copy by a numerical complex conjugate.

Appendix C.3 of Bargheer–Minahan–Pereira gives the corresponding normalized vertex contractions. The symmetric-tensor kinematic factor is $X=(\alpha'/2)P$. The ratios of its closed-string vertex amplitude to the raw Guillen scalar amplitudes are, apart from the common external-state and string-coupling factors,

\[
\frac{V_1}{\mathcal M_{44}^{\rm raw}}=-\frac{\alpha'}{16},
\qquad
\frac{V_2}{\mathcal M_{84}^{\rm raw}}=\frac{3\alpha'}4.
\tag{2}
\]

Thus the relative three-form conversion is **minus twelve** in this raw convention. Comparing also the massless cubic amplitude gives the equivalent massless-calibrated convention

\[
44_{\rm canonical}=\frac12\,44_{\rm raw},
\qquad84_{\rm canonical}=-6\,84_{\rm raw}.
\]

After the extra AdS reflection sign in (1), the complete NS–NS primary combination is consequently

\[
\boxed{\mathcal M_K
=-\frac1{32}\left(\sqrt{44}\,\mathcal M_{44}^{\rm raw}
+12\sqrt{84}\,\mathcal M_{84}^{\rm raw}\right).}
\tag{3}
\]

A common overall $n$-point string-coupling and amplitude-convention factor remains stripped. Equation (3) fixes the relative normalization and interference, which cannot be changed by that common factor. Changing the phase convention for the three-form current changes its conversion factor as well and leaves (3) physically unchanged.

There is a simple physical cubic anchor. At $\alpha'=4$, take real rest-frame momenta $k_1=(1/2,1/2,0,0,0)$, $k_2=(1/2,-1/2,0,0,0)$, $k_3=(-1,0,0,0,0)$ and two unit gravitons $(E\otimes F+F\otimes E)/\sqrt2$ transverse to these momenta. The raw contractions are

\[
\sqrt{44}\,\mathcal M_{44}^{\rm raw}=2,
\qquad \sqrt{84}\,\mathcal M_{84}^{\rm raw}=\frac16.
\]

Equation (3) gives $-1/8$ in the massless-calibrated stripped convention. Restoring the common cubic convention factor of the normalized worldsheet vertices gives

\[
\langle V_Khh\rangle=\frac{g_c^3}{16}.
\tag{4}
\]

This is nonzero and identifies an actual on-shell Konishi/two-graviton coupling. The opposite relative sign would spuriously cancel it. In the same frame the linearized contraction is $W^{(1)}(h_1)\cdot W^{(1)}(h_2)=1/4$, so matching to a $\Phi_KW^2$ representative is possible once the common bulk-action normalization is fixed. Equation (4) is not a value for a higher-curvature thermal coefficient.

## Four AdS gravitons

Use $\alpha'=4$ and the same invariant slice as before,

\[
s_{12}=s_{13}=s_{23}=s_{24}=s_{34}=t,
\qquad s_{14}=-1-5t.
\]

The four massless momenta have Gram rank four. The previous choice of two independent vectors transverse to all of them required six dimensions, so it was not an all-AdS$_5$ graviton configuration. Here choose just one common transverse unit vector $E$, and put

\[
v_1=v_4=k_2-k_3,\qquad v_2=k_1-k_3,\qquad v_3=k_1-k_2.
\]

These obey $k_i\cdot v_i=0$, $v_i^2=-t$, and $E\cdot v_i=0$. The polarizations

\[
h_i=\frac{E\otimes v_i+v_i\otimes E}{\sqrt{-2t}}
\tag{5}
\]

are transverse, traceless, and unit normalized. All momenta and polarization indices fit in the five-dimensional AdS tangent space. The slice uses complex momenta; it is not a real all-soft scattering limit.

The symmetric-tensor and three-form Berends–Giele currents can now be contracted with their complete transverse projectors. Summing the sixteen chiral assignments of (5), applying the relative conversion (2), and applying $U_R$ gives

\[
\boxed{\mathcal M_K(t)=B_{K,+}(t)G_+(t)+B_{K,-}(t)G_-(t),}
\tag{6}
\]

\[
B_{K,+}(t)=
\frac{17415t^6+28116t^5+1893t^4-12842t^3-5821t^2-1002t-63}
{144t^4(1+3t)^2},
\]

\[
B_{K,-}(t)=\frac{747t^4+658t^3+198t^2+24t+1}{16t^4}.
\]

The two exact Gamma-function kernels $G_\pm$ are those in [first-massive-source.md](first-massive-source.md), equations (5) and (7a). Thus (6) retains their full $\alpha'$ dependence in the independent invariants, not just the first string correction.

For example, the coefficient multiplying $\zeta(3)$ in the expansion around $t=0$ is

\[
[\mathcal M_K(t)]_{\zeta(3)}=
\frac{t(291600t^6+454464t^5+239997t^4+39432t^3-3284t^2-1668t-137)}
{30(1+3t)^2},
\tag{7}
\]

beginning with $-137t/30$. The rational field-theory term begins with $-29/(120t^2)$. These powers reflect the exchange contributions and the chosen on-shell corner; they are not derivative orders of an isolated local vertex.

For $0<t<1/5$, the bounds already proved for $G_\pm$ give the explicit estimate

\[
|\mathcal M_K(t)|\leq
|B_{K,+}(t)|\frac{3t^2}{5}
\exp\!\left[\frac{54\zeta(3)t^3}{1-9t^2}\right]
+B_{K,-}(t)\frac{t^2}{3}
\exp\!\left[\frac{250\zeta(3)t^3}{1-25t^2}\right].
\tag{8}
\]

In particular, $t^2\mathcal M_K(t)$ is bounded on every interval $0<t\leq t_*<1/5$. This is a concrete bound for this first-level on-shell component, not for the thermal continuation in problem 117.

## A resolved exchange pole

The exact answer also separates a real string-exchange datum from a local-source interpretation. At $t=1/5$, the eliminated invariant is $s_{14}=-2$, a second-massive-level exchange channel in these units. Only $G_-$ has a pole there. With $\gamma(x)=\Gamma(x)/\Gamma(1-x)$,

\[
\operatorname*{Res}_{t=1/5}G_-(t)
=-\frac2{28125}\frac{\gamma(1/5)}{\gamma(3/5)^2},
\qquad B_{K,-}(1/5)=\frac{3153}{4}.
\]

Therefore

\[
\boxed{\operatorname*{Res}_{t=1/5}\mathcal M_K(t)
=-\frac{1051}{18750}\frac{\gamma(1/5)}{\gamma(3/5)^2}.}
\tag{9}
\]

This is a definite factorization contraction involving the first massive external primary, two gravitons, and the complete intermediate second-level states. A local $\Phi_K(W^2)^2$ contact coefficient alone has no such pole. Assigning the full function (6) to that coefficient would mix contact data with exchange data.

Since $s_{14}+2=-5(t-1/5)$ on the slice, the residue in the invariant $s_{14}$ is minus five times (9), namely $[1051/3750]\gamma(1/5)/\gamma(3/5)^2$ in the same stripped convention.

## Ramond–Ramond component and background flux

The vanishing of the remaining flat contribution is direct in the Guillen construction. If every massless chiral external state is a gluon, then every single-particle gluino wavefunction is zero. Its recursion preserves $\chi_P=0$, and the massive vector-spinor current

\[
\psi_P\ \propto\ \sum_{P=QR}f_Q^{mp}\gamma_p\chi_R
\]

vanishes. Thus one massive R–R vertex and any number of NS–NS graviton vertices gives zero in this genus-zero flat amplitude. Equivalently, each RNS chiral sector would contain an odd number of Ramond insertions. This conclusion is exact for the stated external sectors and is not a large-mass approximation.

It does not remove the R–R component from the thermal AdS$_5\times S^5$ problem. The background has a nonzero self-dual five-form. A background R–R insertion supplies a second Ramond state, after which the preceding selection rule no longer forces zero. Flux-assisted source terms and NS–NS/R–R mixing in the quadratic massive-field operator must then be considered. For example, a process with the massive R–R component, a five-form state, and two gravitons is not excluded by Ramond parity. Its value and the appropriate background limit have not been computed here.

The follow-up [constant-flux calculation](konishi-flux-mixing.md) supplies a definite part of this process. It computes the zero-momentum five-form mixing, proves a closed first-level scalar block, and gives the nonzero massive-exchange contraction with two AdS gravitons. Its irreducible four-point contact and the complete thermal source remain separate.

The AdS-primary polarization (1) already identifies the correct leading flat-limit supermultiplet combination, but it is not a substitute for calculating those flux-dependent interactions. No bound on their contribution to the resummed thermal response follows from the flat vanishing statement.

## Consequence for source matching

There is now actual Konishi on-shell data to feed into the invariant source matching described in [first-massive-source.md](first-massive-source.md). The cubic amplitude fixes a nonzero quadratic-curvature source representative. The five-point amplitude constrains a higher-multiplicity interaction class, including its exchange poles, and the field-redefinition-invariant radial functional specifies which source combination is relevant on the classical background.

It is still incorrect to read off a number called $\alpha_2$ from (7). One must match the full tensor amplitude in a complete covariant basis, subtract the massless and massive exchanges in that basis, and include derivative, five-form, kinetic-operator, and background corrections. A single polarization slice does not distinguish every invariant. The exact normalizable response, or a complete resonant packet, is invariant under that matching; a chosen local coefficient is not.

The calculation is tree-level flat-string data with the leading AdS Konishi polarization. It supplies neither a uniform curvature expansion through the black-brane singular region nor a finite-rank remainder. It therefore advances the thermal-source calculation without proving the desired polynomial bounce bound.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/konishi-component.py`. The script implements both NS–NS recursions, the complete transverse symmetric-tensor and three-form projectors, the right-moving reflection, and the calibrated primary combination. It records the channel coefficients in (6), the rational and cubic-zeta terms, and the physical cubic anchor. Four exact Ward tensor/form checks passed. The script also outputs the auxiliary twisted-scalar counterpart so that it cannot be confused with the physical primary.
