# Mixed-flux kernel with an external massive RR scalar

The first-massive RR component has an explicitly calculated mixed-flux four-point kernel. In the same reduced-trace convention as [the NSNS scalar block](mixed-nsns-scalar-block.md), its angular average is

\[
\boxed{\overline{\mathcal K}_{RR}^{+,-}(r)
=m^2\left[\frac{64}{9}(1+r^{-4})+32r^{-2}\right].}
\tag{1}
\]

The full rational kernel is given below. Its two massive-channel logarithmic residues are both $32m^2$; its RR-background collision residue is zero. After the power and logarithmic divergences are subtracted with the stated round three-disc prescription, the finite part is exactly zero. This completes the external-RR diagonal **four-point component**, not the background insertion or the complete physical second-order mass operator.

## Unraised vertex and current reduction

Place the massive bra, first RR background, second RR background, and massive ket at positions

\[
(z_1,z_2,z_3,z_4)=(\infty,1,z,0).
\tag{2}
\]

All four RR vertices have picture $(-1/2,-1/2)$. Their total picture is already $(-2,-2)$, so no picture change is applied to either zero-momentum background.

The first-massive chiral factor in [Bargheer–Minahan–Pereira, equation (2.27) and Appendix A](https://arxiv.org/html/1311.7461v2#S2) is

\[
U_M^A(p)=i\partial X_M S^A
-\frac{\alpha'}{16}\psi_M(\slashed p\slashed\psi S)^A.
\tag{3}
\]

Its physical vector-spinor polarization is transverse to $p$ and gamma-traceless. Define $J^{MN}=: \psi^M\psi^N :$. The Ramond mode identity

\[
\Gamma_NJ_{-1}^{MN}S
=4\sqrt2\,\psi_{-1}^M S+2\Gamma^M\partial S
\tag{4}
\]

follows from $\psi_0^M=\Gamma^M/\sqrt2$ and
$J_{-1}^{MN}S=(\psi_{-1}^M\Gamma^N-\psi_{-1}^N\Gamma^M)S/\sqrt2$.
It reproduces both the excited-spin-field coefficient and derivative term in BMP's point-splitting formula. For the coefficient $t_M\slashed p$ in (3), the last term vanishes because

\[
t_M\slashed p\Gamma^M
=-t_M\Gamma^M\slashed p+2t_Mp^M=0.
\]

Thus the nested spin product in (3) is replaced exactly, after physical projection, by the affine-current descendant with coefficient $\slashed p\Gamma_N$. The index on this last gamma matrix is **lowered**. In particular, its timelike term carries the Lorentz metric sign.

At massive rest, both vector indices are spatial and both background momenta vanish. Mixed $\partial X$/current terms therefore vanish. The derivative pair contributes $\alpha'\delta_{MN}/2$ times the four-spin kernel. The remaining term is a two-current-descendant correlator.

## Four-spin kernel and Ward contact

With $T_{AB,CD}=(\Gamma^\mu C)_{AB}(\Gamma_\mu C)_{CD}$, the genus-zero four-spin correlator of [Härtl–Schlotterer, equation (6.1)](https://arxiv.org/html/1011.1249#S6), including the four superghost factors and using (2), is

\[
K_{ABCD}(z)=\frac{T_{AB,CD}}{2z}
-\frac{T_{AD,CB}}{2(1-z)}.
\tag{5}
\]

The labels in (2) matter: the $z\to0$ channel pairs indices $C,D$, while $z\to1$ pairs $B,C$. The Clifford phase is fixed by the chosen $SS\to\psi$ OPE.

Let $t_i^{MN}=-\Gamma^{MN}/2$ act on the $i$th spin-field index in the component convention. Write the current algebra as

\[
J^a(x)J^b(y)\sim\frac{\kappa^{ab}}{(x-y)^2}
+\frac{f^{ab}{}_cJ^c(y)}{x-y},
\qquad [t^a,t^b]=-f^{ab}{}_ct^c,
\]

\[
\kappa^{MN,PQ}=\eta^{MQ}\eta^{NP}-\eta^{MP}\eta^{NQ}.
\]

For descendants at infinity and zero define

\[
\mathsf A^a=t_2^a+zt_3^a,
\qquad \mathsf B^b=-t_2^b-z^{-1}t_3^b.
\]

The exact two-descendant Ward operator is

\[
\boxed{\mathcal W^{ab}
=\mathsf A^a\mathsf B^b+\kappa^{ab}+f^{ab}{}_ct_4^c.}
\tag{6}
\]

The last two terms are essential. They arise when the bra current is commuted past the ket descendant. The isolated descendant at infinity also needs its BPZ compensator proportional to $t_1^aS/z_1$; after contraction with the physical vector-spinor tensor this term vanishes by the same gamma-trace identity used above.

The complete chiral block is therefore the finite tensor expression

\[
\begin{aligned}
\mathcal U_{MN;ABCD}(z)
={}&\frac{\alpha'}2\delta_{MN}K_{ABCD}(z)\\
&+\frac{\alpha'^2}{256}
(\slashed p\Gamma_P)_A{}^E
(\slashed p'\Gamma_Q)_D{}^F
\mathcal W^{MP,NQ}K_{EBCF}(z),
\qquad p'=-p.
\end{aligned}
\tag{7}
\]

Both massive polarizations and both null-flux bispinors are contracted between this block and its right-moving counterpart. The contraction is an analytic bilinear; replacing it by a numerical complex conjugation of all spinor tensors changes the state.

Equations (5)–(7) imply that each chiral block lies in the finite rational basis

\[
f(z)=\left(1,z^{-1},z^{-2},(z-1)^{-1}\right).
\tag{8}
\]

The computation contracts the four coefficient tensors separately. It keeps the central and Lie-algebra terms in (6), the massive gamma-trace projector, and the right-moving AdS reflection throughout.

## External-state normalization and residue

The BMP massive RR scalar has unit ket $|R\rangle=V_3/16$. Write

\[
|B\rangle=\frac{\sqrt{44}|44\rangle+\sqrt{84}|84\rangle}{\sqrt{128}}.
\]

The two null backgrounds have bispinors

\[
t_\pm=\frac{\zeta_B}{2}C^\dagger i(\Gamma^0\pm\Gamma^9)\Gamma^{1234}.
\tag{9}
\]

The complete cubic maps, including all $44\otimes44$ and $84\otimes84$ NSNS polarizations, give

\[
\boxed{V_+|R\rangle=V_-|R\rangle=4\zeta_B|B\rangle.}
\tag{10}
\]

The difference-flux map vanishes identically on $|R\rangle$, not merely after a scalar projection. Per null insertion, the squared source norms in the two NSNS sectors are $11\zeta_B^2/2$ and $21\zeta_B^2/2$. The ordered mixed on-shell cubic product is consequently $16\zeta_B^2$. The independent calculation [rr-external-residue.py](rr-external-residue.py) retains the nonorthogonal symmetric-tensor Gram metric.

To compare the four-RR block to the NSNS block, the RR kinetic-picture conversion must be retained. As derived in [konishi-flux-normalization.md](konishi-flux-normalization.md), the CCY/BMP coefficient map is

\[
\Psi_{{\rm NS},C}=4\Psi_{{\rm NS},B},\qquad
\Psi_{{\rm R},C}=2\Psi_{{\rm R},B},\qquad
\mathcal G_C=\mathcal G_B/4.
\]

Relative to the common NSNS external-state normalization, each RR external leg thus carries a factor $1/2$; the two legs supply $1/4$. The background normalization is common to both amplitudes. The overall analytic-bra/source phase is chosen consistently with the NSNS amplitude. The literal incoming-polarization contraction before this conversion is $-4$ times the matrix below. The independently computed cubic product (10), divided by the stripped null-flux factor $\zeta_B^2/2$, then checks the logarithmic residue $32m^2$. No spectrum value or finite counterterm is used to set the normalization magnitude.

## Complete rational answer

In the common reduced convention,

\[
\boxed{
\mathcal K_{RR}^{+,-}(z,\bar z)
=m^2 f(z)^{\mathsf T}
\begin{pmatrix}
64/9&-22/9&2/81&0\\
-22/9&32&-22/9&0\\
2/81&-22/9&64/9&0\\
0&0&0&0
\end{pmatrix}
f(\bar z).}
\tag{11}
\]

In particular, the apparent collision terms at $z=1$ cancel exactly in the full physical contraction. Expanded explicitly, the answer is

\[
\begin{aligned}
\mathcal K_{RR}^{+,-}/m^2
={}&\frac{64}{9}(1+|z|^{-4})+32|z|^{-2}\\
&-\frac{22}{9}\left(z^{-1}+\bar z^{-1}
+z^{-1}\bar z^{-2}+z^{-2}\bar z^{-1}\right)
+\frac{2}{81}(z^{-2}+\bar z^{-2}).
\end{aligned}
\tag{12}
\]

Angular averaging gives (1). The nonlogarithmic powers are genuine off-level terms; the on-shell residue alone would not determine them.

## Round finite part

Use $d^2z=2\,d\operatorname{Re}z\,d\operatorname{Im}z$ and

\[
D_\varepsilon=\{|z|>\varepsilon,\ |z-1|>\varepsilon,
\ |z|<\varepsilon^{-1}\}.
\]

All angular terms in the second line of (12) integrate to zero on the concentric annulus. The deleted disk around one changes the integral by $O(\varepsilon^2)$ because the completed kernel is regular there. Therefore

\[
\int_{D_\varepsilon}\mathcal K_{RR}^{+,-}\,d^2z
=\frac{256\pi m^2}{9}\varepsilon^{-2}
+256\pi m^2\log(1/\varepsilon)+o(1),
\]

\[
\boxed{\operatorname{FP}_{\rm round}\mathcal K_{RR}^{+,-}=0.}
\tag{13}
\]

The residue is $32m^2$ at each massive channel and zero at the background collision. With independently rescaled local radii $\rho_0\varepsilon$ and $\rho_\infty\varepsilon$ and the corresponding power divergences subtracted, the finite part changes by

\[
-128\pi m^2\log(\rho_0\rho_\infty).
\tag{14}
\]

Thus zero in (13) is a finite component in a specified subtraction prescription. It does not remove the nonzero degenerate mixing, the mixed NSNS background, or the contact-coordinate dictionary of the complete SFT problem.

## Reproduction

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/mixed-rr-external.py`. It constructs the four chiral coefficient tensors and performs their closed physical-polarization contraction using Gaussian-integer arithmetic after a fixed power-of-two rescaling. The largest final contractions are checked to remain within the exact integer range. The result includes the timelike gamma-index sign, all current Ward contacts, the physical vector-spinor projector, and the external RR normalization conversion.

Run the separate residue script for the complete cubic source map (10). These calculations concern the stated first-level four-point component. The full flux-squared fluctuation equation still requires the background and degenerate-state terms discussed in the companion notes.
