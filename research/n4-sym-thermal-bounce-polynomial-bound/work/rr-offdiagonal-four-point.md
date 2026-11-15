# Off-diagonal RR four-point component

For the normalized RR state $W$ identified by the background image, the complete tree-level four-RR kernel with one $W$ external leg and one $R$ external leg **vanishes identically in the full Freund–Rubin five-form background**. In a single mixed $F_+F_-$ ordering it is nonzero but has zero angular average, no logarithmic residue and zero round finite part.

This computes an actual off-diagonal quadratic interaction. It does not assume that the nonzero background source must cancel.

## External state and convention

The exact state from [rr-offpacket.md](rr-offpacket.md) has the useful chiral projector expression

\[
\boxed{\sqrt{70}|W\rangle
=(10E_A-8E_S+2E_0)|R\rangle
=2(C_A-C_S+2)|R\rangle.}
\tag{1}
\]

The Casimirs act on one chiral coefficient factor. The normalized weights in the three paired channels are $3/8$, $1/2$, $1/8$; these show directly that $\langle R,W\rangle=0$ and $\|W\|=1$. Equation (1) also supplies an integer Clifford numerator, avoiding a numerical construction of an orthogonal polarization.

Use the all-unraised setup and the exact four-spin/current Ward tensor of [mixed-rr-external.md](mixed-rr-external.md). The positions are $(\infty,1,z,0)$, with $W$ in the massive bra and $R$ in the massive ket. The two zero-momentum RR background vertices remain in picture $(-1/2,-1/2)$; no background picture change is performed. The canonical external-leg conversion and analytic incoming-bra sign are the same as in the diagonal calculation.

Write $f(z)=(1,z^{-1},z^{-2},(z-1)^{-1})$. The output below uses that existing common reduced convention, with the same background normalization. It removes the classical flux magnitude but retains the displayed $m^2$ and the external normalization $1/\sqrt{70}$.

## Exact mixed kernel

For the ordered mixed backgrounds $F_+,F_-$,

\[
\boxed{\mathcal K^{+,-}_{WR}(z,\bar z)
=\frac{m^2}{\sqrt{70}}f(z)^{\mathsf T}
\begin{pmatrix}
0&28/9&-14/81&0\\
28/9&0&28/9&0\\
-14/81&28/9&0&0\\
0&0&0&0
\end{pmatrix}f(\bar z).}
\tag{2}
\]

In particular, the background-collision denominator cancels in the complete contraction. Every remaining monomial carries nonzero angular charge:

\[
\frac{\sqrt{70}}{m^2}\mathcal K^{+,-}_{WR}
=\frac{28}{9}\left(z^{-1}+\bar z^{-1}
+z^{-1}\bar z^{-2}+z^{-2}\bar z^{-1}\right)
-\frac{14}{81}\left(z^{-2}+\bar z^{-2}\right).
\tag{3}
\]

Its integral over every concentric annulus is zero. The deleted round disk around $z=1$ contributes $O(\epsilon^2)$ because the completed kernel is regular there. Thus

\[
\boxed{\operatorname{FP}_{\rm round}\mathcal K^{+,-}_{WR}=0.}
\tag{4}
\]

The angular logarithmic residues at $0$, $1$ and $\infty$ all vanish. Changing the massive-channel logarithmic subtraction scales consequently cannot generate an off-diagonal finite term here.

## Full five-form kernel

Replacing each background polarization by the sum $F_0=F_++F_-$ gives

\[
\boxed{\mathcal K^{0,0}_{WR}(z,\bar z)=0}
\tag{5}
\]

as an identity of the full rational tensor contraction. This includes the two self-null and two mixed orderings with their actual relative signs. It is stronger than a zero finite part or a zero on-shell residue: every coefficient of the four-by-four rational basis matrix vanishes.

The vanishing massive-channel residue is consistent with the known first-order closure $V_0R\propto B$, $V_0B\propto R$ and $W\perp R$. That residue argument alone would not have established (2) or (5); the nonlogarithmic tensor coefficients were also calculated.

## Relation to the coupled source

The nonzero product-gauge metric matrix element $\langle W|U_h|R\rangle$ is therefore not cancelled by this modified four-point component. The tensor-level radial cubic powers also imply no $W$ source from the normal derivative of the original $B$–$R$ cubic, as derived in the enlarged-flux note. The enlarged first-order scalar block supplies a different resolution: the $W$ packet has a nonzero first-order energy separation from the bright $B$–$R$ branches, so a quadratic source in that channel changes their state before it can change their quadratic eigenvalue. The precise reduced-resolvent statement is recorded in [rr-coupled-resolvent.md](rr-coupled-resolvent.md).

This conclusion concerns the specified first massive level and fixed perturbative order. It supplies no bound on an all-order thermal response or its continued remainder.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/rr-offdiagonal-four-point.py`. The script constructs the exact chiral Ward tensor, inserts the integer numerator in (1) only in the new massive bra, and evaluates the mixed and full background contractions. It preserves the central and Lie-algebra Ward contacts, gamma-trace projection, physical reflection and canonical external conversion. Gaussian-integer contractions remain below the exact integer range of the numerical carrier; the output coefficients are rational. The command completed with exit code zero and gave (2) and (5).
