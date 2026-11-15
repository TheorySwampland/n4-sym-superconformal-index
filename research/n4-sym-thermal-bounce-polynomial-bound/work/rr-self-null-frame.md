# RR frame in a self-null background

In the specified canonical $G_0$-image frame, the complete local contribution from transforming the center-of-mass and spin-transport operator in either self-null metric is

\[
\boxed{\delta U_{R,\mathrm{frame}}^{\sigma}
=\frac{62}{9}\mu^2,\qquad \sigma=\pm1.}
\tag{1}
\]

This includes the directional polarization, the fixed-energy normal derivative and the scalar RR Gram factor. It does not include the intrinsic current-current or tidal operator, the four-point interaction or the projected first-order state shift. It is not a scalar mass.

The normal extension matters for a self-null background. Equation (1) uses exactly the radial image extension and canonical factor specified in [projected-state-shift.md](projected-state-shift.md) and [konishi-gram-conjugation.md](konishi-gram-conjugation.md). Unlike the mixed rest result, it is not invariant under arbitrary on-shell-identical off-shell extensions.

## Null differential symbol

Let $I=1,\ldots,8$ and

\[
n^{\sigma}_M=\frac{\delta_{M0}+\sigma\delta_{M9}}{\sqrt2},\qquad
h^{\sigma}_{MN}=-\mu^2X_I X_I n^{\sigma}_M n^{\sigma}_N.
\tag{2}
\]

This is the TT representative $h^{\sigma}=-\mu^2X_\perp^2(dx^{\sigma})^2$. Its Hessian is

\[
H^{\sigma}_{PQMN}=-2\mu^2\Pi^{\perp}_{PQ}n^{\sigma}_M n^{\sigma}_N.
\tag{3}
\]

The raw operator is the same one used for the mixed calculation,

\[
U_{\rm CM+spin}=A^{PQ}\partial_P\partial_Q+B^Q\partial_Q,
\quad A^{PQ}=\tfrac12H^{PQ}{}_{MN}p^Mp^N,
\quad B^Q=-H_P{}^Q{}_{MN}p^N J^{PM}_{\rm tot}.
\tag{4}
\]

At $p_*=(m,\mathbf0)$ its only principal entries are

\[
A^{II}=-\frac{\mu^2m^2}{2},
\qquad
B^I=\mu^2m\left(-J^{0I}_{\rm tot}+\sigma J^{I9}_{\rm tot}\right).
\tag{5}
\]

There is no normal derivative coefficient at this point, but that does not make an on-shell Hessian equal to the fixed-energy Hessian. The nonzero spatial trace of $A$ retains the shell-curvature term below.

## Fixed-energy canonical Hessian

The [directional-frame result](rr-directional-frame.md) gives the on-shell overlaps with the canonical dual held at rest,

\[
h_I=m^2\langle\widetilde R,\partial_I^2R\rangle_{\rm shell},
\qquad
h_I=\begin{cases}20/81,&I=1,\ldots,4,\\97/81,&I=5,\ldots,8.\end{cases}
\tag{6}
\]

Their transverse sum is $\sum_{I=1}^8h_I=52/9$. The two sides of the inverse-picture pairing have different radial weights even after canonical normalization. The analytic raw scalar polarization contributes one factor $E/m$. The $B\otimes B$ component of the ket receives two more factors from the two $G_0B\to-cB\slashed p$ terms. The raw ket component therefore scales as $(E/m)^3$. The canonical factor $s=m^2/E^2$ leaves

\[
R^{\rm can}_{BB}(E)\propto E/m,
\qquad
\widetilde R^{\rm can}_{BB}(E)\propto m/E.
\tag{7}
\]

Their pairing is constant when both are varied, but only the ket is differentiated by the right-acting operator (4). Thus

\[
\langle\widetilde R,\partial_ER^{\rm can}\rangle_{p_*}=\frac1m.
\tag{8}
\]

The chain rule for $E(\mathbf p)=\sqrt{m^2+\mathbf p^2}$ now gives

\[
\boxed{
\langle\widetilde R,\partial_I^2R^{\rm can}\rangle_{E\ \rm fixed}
=\frac{h_I-1}{m^2}.}
\tag{9}
\]

Consequently the canonical principal-symbol contribution is

\[
-\frac{\mu^2}{2}\sum_{I=1}^8(h_I-1)=\frac{10}{9}\mu^2.
\tag{10}
\]

This also separates the previously computed scalar Gram correction. Before multiplying by $s$, the normal degree is three and the principal term is

\[
-\frac{\mu^2}{2}\sum_I(h_I-3)=\frac{82}{9}\mu^2.
\]

The derivative of $s$ adds $-8\mu^2$, recovering (10). The scalar Gram term is already included in (10); adding it again would double count it.

## Rotation-boost overlap

The current convention fixed in the directional note gives

\[
\partial_I|R\rangle_{p_*}=-\frac1mJ^{0I}_{\rm tot}|R\rangle.
\tag{11}
\]

The spin-transport contribution from (5) is therefore

\[
\mu^2\sum_{I=1}^8\left[h_I-\sigma t_I\right],
\qquad
 t_I=\langle\widetilde R,J^{I9}_{\rm tot}J^{0I}_{\rm tot}R\rangle.
\tag{12}
\]

Each $t_I$ vanishes. The rest RR scalar and its canonical dual are invariant under connected $SO(4)\times SO(5)$ rotations. Choose a sphere direction $b\ne I,9$ and rotate by $\pi$ in the $(9,b)$ plane. This leaves $J^{0I}$ fixed and reverses $J^{I9}$. Invariance of the pairing makes $t_I=-t_I$. There is always such a $b$ among the five sphere directions.

This argument retains the total Lorentz currents and applies before dropping vector or spin terms. An explicit gamma calculation additionally evaluates every complete overlap in (12), with no intermediate physical projector inserted between the currents, and finds zero. Thus

\[
\boxed{\langle\widetilde R,B^I\partial_I R\rangle
=\frac{52}{9}\mu^2.}
\tag{13}
\]

The two null signs give the same result. The physical reflection's first jets vanish at rest and its nonzero second jets are off-diagonal between AdS and sphere directions. Neither changes the diagonal contraction (10) or (13).

Adding (10) and (13) proves (1). For the Freund–Rubin split $\mu^2=k/2$, the result is $31k/9$ for each null representative on the RR component. This numerical conversion does not identify the combined response with a physical mass.

## Dependence on the radial extension

Let $\chi=q-m^2$ with $q=-p^2$. For two frame extensions differing by $\chi v(p)$, the exact shell defect is

\[
U(\chi v)|_{\chi=0}
=(-2\operatorname{tr}_{\eta}A-2B\cdot p)v-4(Ap)^P\partial_Pv.
\tag{14}
\]

For (5), $Ap=0$, $B\cdot p=0$ and $\operatorname{tr}_{\eta}A=-4\mu^2m^2$ at rest. Therefore

\[
\boxed{U(\chi v)|_{p_*}=8\mu^2m^2v(p_*).}
\tag{15}
\]

This explicitly distinguishes the present result from the extension-independent local mixed coefficient. The extension in (7) is fixed by the prior image-frame prescription, not chosen to obtain a particular value. A different radial extension has to transform the other quadratic terms and field equation consistently; its local number cannot be substituted into the present dictionary alone.

Equation (1) also uses the quadratic-action canonical frame. A subsequent similarity transformation of the projected scalar equation changes its multiplication term and scalar pairing. Such a change is separate from the two-sided canonical Gram transformation used here.

## Reproduction and remaining task

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-self-null-frame.py`. The new calculation verifies all eight rotation-boost overlaps, then combines the previously established $h_I$ inputs with the specified radial degrees. It gives raw principal $82/9$, scalar Gram $-8$, canonical principal $10/9$, spin transport $52/9$ and total $62/9$, in units of $\mu^2$. It does not rerun the mixed-frame verification.

The self-null normal and directional frame contribution is now explicit in the prescribed extension. The full background operator, intrinsic entries, reduced four-point terms and scalar-wavefunction identification still have to be combined in one field and coordinate scheme. The local number above supplies one missing dictionary entry; it does not determine the quadratic Konishi mass or the thermal bounce bound.
