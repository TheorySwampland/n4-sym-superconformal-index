# Covariant background and momentum-frame correction

**Correction:** the boxed raw differential operator below omits the [same-chirality connection mode](same-chirality-connection.md), equation (4). Add that mode term before using the operator as a complete metric insertion. The recorded CM/frame computations retain their component meaning; the inherited complete metric subtotals are superseded.

Keeping the center-of-mass terms gives an explicit differential background operator, rather than only the intrinsic scalar compression of the previous batch. Its canonical RR scalar-Gram conversion has now been calculated: the induced local term vanishes for the mixed background at rest, but each self-null background contributes $-8\mu^2$ on the RR component. The rotationless-boost calculation also gives zero for the local spatial-frame term on the two NSNS scalar states in the mixed background.

These results do not complete the covariant Konishi mass. Subsequent work computes the [self-null RR frame](rr-self-null-frame.md), the [equation-frame derivative match](rr-equation-frame.md), and an [AdS momentum slice](rr-ads-momentum-slice.md). Retaining the full Lorentz currents in the raw operator below also exposes an omitted intrinsic boost term: [rr-intrinsic-boost.md](rr-intrinsic-boost.md) corrects the old RR intrinsic entry and its mixed subtotal. The multiplication function, off-packet image and local scalar-action identification remain open. No term is fitted to $20/L^2$.

## Background operator before scalar compression

Use the TT representative and constant Hessian $H_{PQMN}=\partial_P\partial_Qh_{MN}$ from [the background insertion](konishi-background-insertion.md). Separate the center-of-mass coordinate $x$ from oscillators $Y$. Write $J_L,J_R$ for the full Lorentz-current zero modes, $J_{\rm tot}=J_L+J_R$, and

\[
\mathsf Q^{PQ}=P_1:Y^PY^Q:P_1.
\]

The same mode calculation that produced the intrinsic current term now retains the explicit $x$ dependence. With $x$ ordered to the left of momentum, it gives

\[
\boxed{
\begin{aligned}
\mathsf U_h={}&-h_{MN}(x)p^Mp^N
+i\,\partial_Ph_{MN}(x)p^N J_{\rm tot}^{PM}\\
&+H_{PQMN}J_L^{PM}J_R^{QN}
-\frac12H_{PQMN}p^Mp^N\mathsf Q^{PQ}.
\end{aligned}}
\tag{1}
\]

For example, $P:Y^P\partial X^M:P=-(\alpha'/2)J_B^{PM}$ and $\partial X^N_0=-i\alpha'p^N/2$. Their product supplies the bosonic part of the second term. The connection terms in the NSNS vertex add the fermionic currents, producing $J_{\rm tot}$. The principal term, spin transport, current-current term, and tidal quadrupole must therefore be transformed together. The TT identities remove additional divergence terms in this ordering.

Equation (1) is the projected raw vertex operator before differentiating momentum-dependent external polarizations. It fixes the operator on which the field-frame transformation must act. It must not be applied a second time to an amplitude whose endpoint polarizations and kinetic Gram have already been differentiated.

## Momentum-space form and its adjoint

Put $x^P=i\partial/\partial p_P$. The center-of-mass and spin-transport part of (1) becomes

\[
\mathsf U_{\rm CM}=A^{PQ}(p)\partial_P\partial_Q+B^Q(p)\partial_Q,
\]

\[
A^{PQ}=\frac12H^{PQ}{}_{MN}p^Mp^N,
\qquad B^Q=-H_P{}^Q{}_{MN}p^N J_{\rm tot}^{PM}.
\tag{2}
\]

TT transversality gives $\partial_PA^{PQ}=0$ and $\partial_QB^Q=0$. Thus the ordering inherited from (1) agrees with its divergence-form orbital expression, and no extra scalar adjoint term is silently discarded. The matrix adjoint is taken with the corresponding raw kinetic pairing before the canonical field conversion.

For the mixed metric, let $\mathsf J_{MN}=\operatorname{diag}(0,1_4,-1_4,0)$, $T=p\cdot\mathsf Jp$, $q=-p^2>0$, and $k=f^2/16$. Then

\[
A_{PQ}=\frac{k}{70}\left[
p^2\mathsf J_{PQ}+29T\eta_{PQ}
-5\bigl(p_P(\mathsf Jp)_Q+p_Q(\mathsf Jp)_P\bigr)
\right].
\tag{3}
\]

In particular,

\[
\eta^{PQ}A_{PQ}=4kT,
\qquad p^PA_{PQ}p^Q=-\frac{2k}{7}qT.
\tag{4}
\]

Equations (2)–(4) retain the full momentum dependence; they are not just their rest-frame values.

## Explicit canonical RR scalar conversion

The [Gram-conjugation derivation](konishi-gram-conjugation.md) boosts the analytic rest image family used in [projected-state-shift.md](projected-state-shift.md) at invariant energy $\sqrt q$. Its scalar kinetic Gram factor is $q^2/m^4$, so the corresponding scalar canonical factor is

\[
s(p)=\frac{m^2}{q}.
\tag{5}
\]

This section computes that scalar factor separately from the directional polarization bundle. The quadratic action transforms by $\mathsf U\mapsto s\mathsf U s$, not by a similarity transformation. For (2),

\[
s\mathsf U_{\rm CM}s
=s^2\left[A^{PQ}\partial_P\partial_Q
+\bigl(B^Q+2A^{PQ}\partial_P\log s\bigr)\partial_Q\right]+Z_s,
\tag{6}
\]

\[
\boxed{
Z_s=s^2\left[
\frac2q\eta_{PQ}A^{PQ}
+\frac8{q^2}p_Pp_QA^{PQ}
-\frac2qH_{PQMN}p^Qp^N J_{\rm tot}^{PM}
\right].}
\tag{7}
\]

Here $\partial_P\log s=2p_P/q$ and $s^{-1}\partial_P\partial_Qs=2\eta_{PQ}/q+8p_Pp_Q/q^2$. This includes the spin-transport contribution; conjugating only the principal symbol would omit it.

For the mixed TT tensor, (7) simplifies to the explicit multiplication operator

\[
\boxed{
Z_s^\times=s^2\left[
\frac{40k}{7}\frac{T}{q}
-\frac{8k}{5q}p_P(\mathsf Jp)_M J_{\rm tot}^{PM}
\right].}
\tag{8}
\]

At massive rest $p=(m,\mathbf0)$, both $T$ and $\mathsf Jp$ vanish, so

\[
\boxed{Z_s^\times\big|_{\rm rest}=0.}
\tag{9}
\]

This is a calculated zero for the scalar Gram-conjugation term, not an assumption that the whole background field dictionary is trivial.

The self-null pieces behave differently. For an isotropic null background of metric frequency $\mu$, at the flat rest reference,

\[
A^{IJ}=-\frac{\mu^2m^2}{2}\delta^{IJ},\qquad I,J=1,\ldots,8,
\]

and the spin term in (7) vanishes. Therefore

\[
\boxed{Z_s^{\rm null}\big|_{\rm rest}=-8\mu^2.}
\tag{10}
\]

For each null component in the Freund–Rubin split, $\mu^2=k/2$, so this is $-4k$ on the RR field. The two self-null pieces sum to $-8k$ on that component and $-4k$ after its one-half weight in a bright Konishi state. This is a field-frame conversion term, not an additional curvature interaction to be added again if that conversion was already included.

A geometric check is $\operatorname{tr}A=-R_{MN}p^Mp^N$. For these representatives $Ap=0$ at rest, so the orbital term is $-2R_{00}$. It vanishes for the mixed Ricci tensor but gives (10) for each null piece.

## Spatial polarization section

The [polarization-frame calculation](momentum-polarization-frame.md) uses the rotationless boost section on the on-shell massive hyperboloid,

\[
e_i^0(p)=\frac{p_i}{m},\qquad
e_i^j(p)=\delta_i{}^j+\frac{p_ip_j}{m(E+m)},
\qquad E=\sqrt{m^2+\mathbf p^2}.
\tag{11}
\]

The induced $SO(9)$ connection on a little-group representation is

\[
\mathcal A_a(p)=\frac{p_bJ^{ab}}{m(E+m)},
\qquad
\mathcal A_a(0)=0,\qquad
\partial_b\mathcal A_a(0)=\frac{J^{ab}}{2m^2}.
\tag{12}
\]

The right-moving AdS/sphere reflection also varies in this frame. At rest its nonzero second spatial jet has one AdS and one sphere index:

\[
\partial_a\partial_s\mathsf R
=\frac{E_{as}+E_{sa}}{m^2},
\qquad a\in\{1,2,3,4\},\quad s\in\{5,\ldots,9\}.
\tag{13}
\]

For the two NSNS scalar sections, the embedding-Hessian overlaps are isotropic with coefficients $g_{44}=4/9$ and $g_{84}=2/3$. Contracting their jets with the full CM and spin-transport terms in (1) gives zero local multiplication term for the mixed background. The relevant contractions are $\sum_iH_{ii00}=0$, the TT ordering identity $\sum_{ij}H_{ijij}+\sum_iH_{ii00}=0$, and the spin-transport trace proportional to $\sum_i\mathsf J_{ii}=0$. The reflection jet in (13) contracts $H_{as00}=0$.

Thus the calculated local spatial-frame term on $44$ and $84$ vanishes in this explicit section. This calculation retains the ordering and spin-transport terms; it is stronger than discarding them by setting momentum to rest at the start. It concerns the tangent directions of the mass shell. It does not determine the complete RR directional frame or all normal-to-shell derivatives.

## Remaining operator and result

The batch supplies the raw CM/spin differential operator (1), its explicit momentum coefficients (2)–(4), the full scalar RR conjugation term (8), the nonzero self-null finite term (10), and the mixed NSNS spatial-frame cancellation in the specified boost section. These are actual terms in the field dictionary; the self-null correction in particular could not have been inferred from the previous scalar compression.

The complete polarization-frame transformation still has to be applied to (1) with its canonical dual, including the RR vector-spinor section and the normal/tangential matching. The differential action on center-of-mass wavefunctions must then be identified with the covariant five-dimensional scalar kinetic operator before a physical mass constant is extracted. No remaining term has been assigned the value needed to reproduce a known dimension.

Consequently the mixed intrinsic subtotal $f^2/16$ from the previous batch remains a fixed-frame subtotal. Equations (9) and (12)–(13) remove two candidate local contributions but do not prove that every omitted covariant term vanishes. The full scheme-invariant quadratic Konishi coefficient and the thermal polynomial bound remain unresolved.

The frame jets and their contracted local entries are reproduced by `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/momentum-polarization-frame.py`. The scalar Gram conjugation is given algebraically in its companion note.
