# Matter-null completion of the NS connection source

**Subsequent ghost reconstruction:** [ns-brst-ghost-seed.md](ns-brst-ghost-seed.md) now gives the full free-$Q_B$ lifts. The relative-trace candidate (11) requires an additional $-c_1\beta_{-1/2}^2\gamma_{-1/2}$ term in the fixed CCY convention; the exact off-shell remainders are retained. [The metric Ward test](ns-mixed-ward-contact.md) computes the actual ghost contacts cancelling all twenty mixed and the relative-trace null tests. This does not reconstruct the entire interacting quadratic field.

The newly computed NS connection source admits explicit matter-null completions at the first massive shell. The required additional longitudinal and trace fields are fixed in a small finite ansatz; no physical transverse scalar or mass parameter is added. These are exact companion fields that would cancel the positive-supercurrent outputs of the isolated source.

This does **not** establish that the other quadratic interaction terms already provide those fields, nor that the full BRST reconstruction has been completed. Candidate ghost gauge parameters are identified below, with their remaining full $Q_B$ expansion stated explicitly.

## Source and shell convention

Use the notation of [ns-connection-descendant.md](ns-connection-descendant.md). Before its common vertex coefficient, the nonzero source is

\[
Y=C\psi_{-3/2}^0|p\rangle
+\sum_{a=1}^4\sum_{s=5}^9T_{as}
\psi_{-1/2}^0\psi_{-1/2}^a\psi_{-1/2}^s|p\rangle.
\tag{1}
\]

For a physical symmetric tensor $S$, $C=(k/5)\operatorname{tr}_A S$ and $T_{as}=(k/5)S_{as}$ in the product TT representative. Write

\[
a^0=\alpha_0^0=\sqrt{\alpha'/2}\,m,
\qquad (a^0)^2=2,
\tag{2}
\]

using $m^2=4/\alpha'$. The formulas below keep $C$ and each $T_{as}$ arbitrary; the full insertion's common factor $-\sqrt2$ per chirality multiplies both the source and its proposed completion.

## Relative-trace component

The completed matter state is

\[
\boxed{
N_C=C\left[\psi_{-3/2}^0
-\frac1{a^0}\alpha_{-1}^0\psi_{-1/2}^0
-\frac1{3a^0}\sum_{i=1}^9\alpha_{-1}^i\psi_{-1/2}^i\right]|p\rangle.}
\tag{3}
\]

To derive its coefficients, start with $C\psi_{-3/2}^0+u\alpha_{-1}^0\psi_{-1/2}^0+v\sum_i\alpha_{-1}^i\psi_{-1/2}^i$. The positive-supercurrent constraints are

\[
G_{1/2}:\quad C+a^0u=0,
\qquad
G_{3/2}:\quad a^0C-u+9v=0.
\tag{4}
\]

At (2), these uniquely give $u=-C/a^0$ and $v=-C/(3a^0)$ in this ansatz. The spatial sum in (3) is the full $SO(9)$ trace and has zero overlap with the physical traceless $44$. The temporal tensor is also outside the physical transverse sector.

The matter Lorentz norm vanishes:

\[
\langle N_C,N_C\rangle
=|C|^2\left[-1+\frac1{(a^0)^2}
+\frac9{9(a^0)^2}\right]=0.
\tag{5}
\]

The temporal fermion in the first term has negative norm; the temporal boson-fermion pair has positive norm. Keeping both signs is necessary.

This state has the exact descendant expression

\[
\boxed{N_C=-\frac{C}{3a^0}
\left(G_{-3/2}+2G_{-1/2}L_{-1}\right)|p\rangle.}
\tag{6}
\]

Indeed, $L_{-1}|p\rangle=-a^0\alpha_{-1}^0|p\rangle$, and

\[
G_{-3/2}|p\rangle
=\left[-a^0\psi_{-3/2}^0
-\alpha_{-1}^0\psi_{-1/2}^0
+\sum_i\alpha_{-1}^i\psi_{-1/2}^i\right]|p\rangle.
\tag{7}
\]

Combining this with $G_{-1/2}\alpha_{-1}^0|p\rangle=\psi_{-3/2}^0|p\rangle-a^0\alpha_{-1}^0\psi_{-1/2}^0|p\rangle$ proves (6). The coefficient nine in (4) and the shell value (2) are essential to the null relation.

## Mixed component

For each AdS/sphere pair $(a,s)$, the completed state is

\[
\boxed{N_{as}=T_{as}\left[
\psi_{-1/2}^0\psi_{-1/2}^a\psi_{-1/2}^s
-\frac1{a^0}\left(\alpha_{-1}^a\psi_{-1/2}^s
-\alpha_{-1}^s\psi_{-1/2}^a\right)\right]|p\rangle.}
\tag{8}
\]

The $G_{1/2}$ output is proportional to $a^0T_{as}-2T_{as}/a^0$, which vanishes by (2); the $G_{3/2}$ output vanishes because the added tensor is antisymmetric and has zero trace. Its norm is

\[
\langle N_{as},N_{as}\rangle
=|T_{as}|^2\left[-1+\frac2{(a^0)^2}\right]=0.
\tag{9}
\]

The exact descendant identity is

\[
\boxed{N_{as}=-\frac{T_{as}}{a^0}
G_{-1/2}\left(\psi_{-1/2}^a\psi_{-1/2}^s|p\rangle\right).}
\tag{10}
\]

The added antisymmetric $\alpha\psi$ tensor has no overlap with a physical symmetric $44$, while its oscillator type differs from the physical $84$. Thus the completion still has zero physical transverse projection.

## What has been reconstructed

The states (3) and (8) satisfy both positive-supercurrent constraints, have zero Lorentz norm, and supply explicit matter companions to every nonzero component in (1). In the restricted no-physical-projection ansatz above, the needed coefficients are fixed by (4) and its mixed analogue. This is stronger than merely observing that the original source was longitudinal.

It is not yet a statement about the full quadratic SFT source. The metric connection term alone was not required to be BRST closed, because the metric, RR-squared and field-variation terms enter one inhomogeneous equation. To use these completions as the actual second-order state, one must show that their companion fields occur with the required coefficients in that equation, or produce them by an explicit allowed BRST field redefinition.

## Candidate ghost seed

Let $|-1;p\rangle$ denote the NS picture-minus-one ghost/momentum vacuum. In a convention where the matter part of the BRST-superghost commutator produces $G_r$, the natural chiral seeds have matter pieces

\[
\Lambda_C=-\frac{C}{3a^0}\,
c_1\left(\beta_{-3/2}+2\beta_{-1/2}L_{-1}\right)|-1;p\rangle,
\tag{11}
\]

\[
\Lambda_{as}=-\frac{T_{as}}{a^0}\,
c_1\beta_{-1/2}\psi_{-1/2}^a\psi_{-1/2}^s|-1;p\rangle.
\tag{12}
\]

Their levels, ghost numbers and pictures are those of chiral NS gauge parameters. The supercurrent term of $Q_B$ generates the descendants (6) and (10), up to the explicitly chosen BRST supercurrent normalization. The remaining $bc$ and $\beta\gamma$ terms generate additional ghost components. This note does not expand those terms or claim $Q_B\Lambda$ equals only $c_1e^{-\phi}N$.

For a closed NSNS field, the appropriate chiral seed is tensored with the other physical chiral factor and the corresponding right-moving seed is added. Fixing the relative ghost signs, the compatible CCY picture normalization and the full second-order BRST equation remains necessary. The subsequent [full ghost calculation](ns-brst-ghost-seed.md) expands these inputs, corrects (11) by the needed cubic superghost monomial, and fixes their off-shell images. The actual tested metric Ward contacts are also now known; the entire interacting quadratic field is still not reconstructed.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/ns-connection-null-completion.py`. It verifies the exact descendant identities, vanishing $G_{1/2}$ and $G_{3/2}$ outputs and zero Lorentz norm for the relative-trace completion and all twenty mixed completions. The script reuses only oscillator definitions from the earlier source calculation and does not rerun its completed $44/84$ source checks. The command exits with code zero.
