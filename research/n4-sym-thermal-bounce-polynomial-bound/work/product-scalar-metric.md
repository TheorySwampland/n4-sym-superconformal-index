# Product-gauge scalar metric compression

**Correction:** the NSNS physical entries below are unchanged, but the RR metric subtotal omitted the [same-chirality connection mode](same-chirality-connection.md). Its canonical/equation RR diagonals become $3602k/567$ and $1496k/567$, respectively. Each bright metric expectation increases by $8k/9$, and the prior complete-source response JSON must be supplemented by the new RR source. The new NSNS descendant output has zero physical projection but must be retained in BRST reconstruction.

The product-invariant TT metric has a nonzero tidal trace. Retaining it gives the explicit NSNS scalar background entries

\[
\boxed{\langle44|U_h|44\rangle=\frac{76}{63}k,
\qquad \langle84|U_h|84\rangle=-\frac87k.}
\tag{1}
\]

These are raw metric contributions in the specified field and coordinate frame. The old mixed-background zero tidal trace cannot be reused after passing to the full product representative.

## Hessian and frame term

Use $h^{\rm TT}(J_{\rm prod})$ from [rr-product-gauge.md](rr-product-gauge.md), with $J_{\rm prod}=\operatorname{diag}(-1,1_4,-1_5)$. At rest,

\[
H_{ii00}=-\frac{k}{35}(j_i+29),\qquad
\sum_{i=1}^9H_{ii00}=-\frac{52}{7}k,
\qquad j_i=(1_4,-1_5).
\tag{2}
\]

The canonical NSNS radial ket is energy-independent in the established continuation. Its fixed-energy boost Hessian therefore equals its shell Hessian, with $g_{44}=4/9$, $g_{84}=2/3$. The complete CM/spin frame coefficient is

\[
g_\rho k\left(4\cdot\frac47+5\cdot\frac25\right)
=\frac{30}{7}g_\rho k.
\tag{3}
\]

Thus the two frame terms are $40k/21$ and $20k/7$. The normal symbol $A^{00}$ does not add a term here because the rest-energy second derivative vanishes. The physical reflection and TT ordering are retained in obtaining (3).

## Current and tidal term

The intrinsic spatial-current expectation is $-4k$ in both NSNS scalars. This follows directly from the full product current operator: the six AdS spatial pairs contribute $+6k$, the ten sphere pairs contribute $-10k$, and cross-chiral boosts have zero NSNS rest overlap.

The $44$ ket has one mode-one bosonic oscillator on each chiral side. Its normalized marginal gives

\[
\langle44|\mathsf Q^{ii}|44\rangle=\frac{2\alpha'}9.
\tag{4}
\]

Consequently the tidal term is

\[
-\frac{m^2}{2}\sum_i H_{ii00}\frac{2\alpha'}9
=\frac{208}{63}k,
\qquad m^2\alpha'=4.
\tag{5}
\]

The $84$ ket has no bosonic oscillator, so its corresponding term vanishes. Combining (3)–(5) gives (1). These terms preserve the oscillator distinction between $44$ and $84$, so their off-diagonal scalar entry is zero.

## Consistent frame table

The corrected intrinsic RR entry is $-170k/81$. Its canonical product-gauge frame term is $3784k/567$, including the radial derivative. In the equation frame the latter is $1678k/567$; the transformed pairing and cubic dictionary are retained in [rr-equation-frame.md](rr-equation-frame.md). The resulting accounting table is

| Component | Current | Tidal | Canonical frame | Canonical metric total | Equation-frame metric total |
| --- | --- | --- | --- | --- | --- |
| $44$ | $-4k$ | $208k/63$ | $40k/21$ | $76k/63$ | $76k/63$ |
| $84$ | $-4k$ | $0$ | $20k/7$ | $-8k/7$ | $-8k/7$ |
| $R$ | $-170k/81$ | $0$ | $3784k/567$ | $2594k/567$ | $488k/567$ |

For the original normalized NSNS directions,

\[
\langle B|U_h|B\rangle=-\frac{169}{504}k,
\quad \langle D|U_h|D\rangle=\frac{67}{168}k,
\quad \langle B|U_h|D\rangle=\frac{37\sqrt{231}}{504}k.
\tag{6}
\]

The bright metric expectation is therefore $19231k/9072$ in the canonical action frame or $2383k/9072$ in the equation frame. Their difference is $13k/7$, exactly half the RR change $26k/7$. These numbers must not be mixed with an interaction evaluated in an incompatible off-shell field frame.

## Complete NSNS source

The same calculation determines the entire invariant NSNS metric image of $B$. In the nine channels of [ns-invariant-basis.md](ns-invariant-basis.md), the multiplier vector relative to the usual weights $\sqrt{d_j/128}$ is

\[
\boxed{\frac{U_hB}{k}:\quad
\left(\frac{152}{7},-\frac{76}{5},\frac{114}{35},\frac{1672}{315},
\frac{66}{7},\frac{108}{35},\frac{108}{35},-\frac{114}{35},-\frac{48}{5}\right).}
\tag{7}
\]

These entries follow without guessing a scalar polarization. The intrinsic source is $2(C_A-C_S)$ on each chiral component. If $N_A$ counts its AdS tensor indices and $N_S$ its sphere indices, the frame source is $2[(4/7)N_A+(2/5)N_S]$. The $44$ tidal source is $(12/7)N_A+(8/5)N_S$, while the $84$ tidal source is zero. In the relative-trace $44$ channel, projection back to the full traceless representation gives $N_A=10/9$, $N_S=8/9$; using the integer index count of an unprojected block would be incorrect.

With the actual normalized $C$ supplied by the flux map, (7) gives

\[
\boxed{\langle C|U_h|B\rangle=\frac{2599}{36\sqrt{70}}k.}
\tag{8}
\]

This supplies the NSNS source into the same $(C,W)$ block as the known RR source. Let $a=2599/(36\sqrt{70})$ and $b=2888\sqrt{70}/2835$. Its complete metric source for $u_s$ is $k(aC+sbW)/\sqrt2$. The corresponding contribution to the state correction is

\[
\boxed{\delta u_s^{(C,W)}
=\frac{k}{3\sqrt2\,mf}
\left[s(2a+b)C+(a+2b)W\right].}
\tag{9}
\]

The other invariant components of the source are not discarded. The exact fifteen-dimensional reduced solve is saved in [product-metric-resolvent.json](product-metric-resolvent.json). For example, in the equation frame it has

\[
\|\delta u_s^{\rm metric}\|^2
=\frac{89159236229}{1209323520}\frac{k^2}{m^2f^2}.
\tag{10}
\]

The calculation subtracts the appropriate bright metric expectation, projects onto the full invariant complement, and inverts $2smf-K_1$ there. It verifies the projected equation and orthogonality exactly. Both canonical and equation-frame source coordinates are recorded, with their distinct accounting conventions. Equation (10) describes the stated raw metric source alone, not the completed physical state at this order.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/product-metric-resolvent.py` to derive (7) from the subgroup Casimirs/index counts and solve the full finite system. It uses the actual enlarged flux matrix, not a postulated gap model.

## Remaining quadratic input

The enlarged first-order gap and the explicit $W$ state correction are now established in [rr-coupled-resolvent.md](rr-coupled-resolvent.md). They remove the need for an off-packet cancellation before assigning a quadratic diagonal coefficient in the finite invariant block. They do not remove the other diagonal terms.

The full-flux diagonal RR four-point component is computed separately in [rr-full-diagonal-four-point.md](rr-full-diagonal-four-point.md); it has a nonzero round finite part and a nonzero background-collision logarithm. The full NSNS diagonal modified four-point matrix, the common massless-background subtraction dictionary, and the complete local scalar-action comparison still have to be combined. The earlier mixed-only finite zero is not that full-flux matrix. No external mass value has been used to fill these entries.
