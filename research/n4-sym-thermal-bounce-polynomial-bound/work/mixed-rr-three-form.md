# Mixed RR three-form component

The normalized reflected $84\otimes84$ NSNS scalar has an explicit mixed constant-RR four-point kernel. Unlike the [44 component](mixed-rr-four-point.md), it has off-level radial terms as well as the physical-level logarithm. The two off-level radial contributions have equal coefficients and opposite propagator denominators, so their signed analytic finite parts cancel. Round power/log subtraction gives zero, with an explicit dependence on unequal local subtraction scales.

## Normalized three-form vertex

Use the flux, momentum, and gamma conventions of [mixed-rr-four-point.md](mixed-rr-four-point.md), in particular

\[
K_\pm=-\frac m{\sqrt2}(1\pm\Gamma^{09})\Gamma^{1234},
\qquad m^2=\frac4{\alpha'}.
\]

An ordered spatial triple is $I=(i_1<i_2<i_3)\subset\{1,\ldots,9\}$. Write $\psi_I=\psi^{i_1}\psi^{i_2}\psi^{i_3}$, $\Gamma_I=\Gamma^{i_1}\Gamma^{i_2}\Gamma^{i_3}$, and $r_I=\prod_{i\in I}r_i$, where $r_i=-1$ for $i=1,\ldots,4$ and $r_i=1$ otherwise. The normalized reflected closed scalar is

\[
|84\rangle=\frac1{\sqrt{84}}\sum_{|I|=3}r_I|I\rangle_L|I\rangle_R.
\tag{1}
\]

This is the ordered-basis form of the BMP polarization $\alpha_T=\Pi_{\Lambda^3}/6$ and the right reflection; see [Bargheer–Minahan–Pereira, Appendix B.2–B.3](https://arxiv.org/html/1311.7461v2#A2.SS2). The factor $1/6$ in that tensor convention must not be inserted again in (1). Each ordered chiral three-fermion state has unit norm.

The bra reverses the order of its three fermions. Its minus sign occurs once on each chiral side, so the two signs cancel in the closed diagonal matrix element. There is no extra overall sign relative to the normalized $44$ diagonal state.

## Six-fermion correlator

Put the spin fields at one and $z$, and the two normal-ordered fermion triples at zero and infinity. If $t=|I\cap J|$ and $x=z/(1-z)$, a convenient spinor-index placement for the chiral correlator is

\[
\langle S_\alpha(1)S_\beta(z)\psi_I(0)\psi_J(\infty)\rangle
=z^{-3/2}(1-z)^{7/4}
\left[\frac{(1+2x)^t}{8}\Gamma_I\Gamma_J\right]_{\alpha\beta}.
\tag{2}
\]

Here the triple at infinity is written in the raw ordered convention; the two closed-string bra signs discussed above are understood. The seed is the [CCY two-fermion correlator, equation (3.14)](https://arxiv.org/html/1811.00032v4#S3.SS2). Moving the charge-conjugation matrix to the other spinor-index placement reverses the ordinary gamma order. For two triples this changes the polynomial by $(-1)^{3-t}$ on each chiral side, leaving the closed diagonal trace below unchanged. This convention freedom must not be used to infer the relative gamma order in the off-diagonal one-fermion/three-fermion calculation.

A direct derivation uses the Möbius coordinate $u=(w-1)/(w-z)$, which places the spin fields at zero and infinity and the fermion clusters at $1/z$ and one. The fermion zero modes act as $\Gamma_i/\sqrt2$. For each common index, the nonzero-mode contraction contributes $x$ in addition to the zero-mode contribution $1/2$. Every surviving cross-cluster Wick matching has the same sign after Clifford reduction, producing $(1+2x)^t/8$. The conformal Jacobians give the prefactor in (2).

The right-moving transpose reverses the gamma order. Thus the two polynomials in the closed trace are

\[
L_{IJ}(x)=\frac{(1+2x)^t}{8}\Gamma_I\Gamma_J,
\qquad
R_{IJ}(\bar x)=\frac{(1+2\bar x)^t}{8}\Gamma_J\Gamma_I.
\tag{3}
\]

Relative to the two-fermion correlator, the chiral prefactor is $(1-z)^2/z$. Including the same ghost and momentum factors as in the $44$ calculation gives the full reduced kernel

\[
\mathcal K_{84}^{+,-}(z)
=\frac{|1-z|^4}{|z|^4}\,
\frac1{84}\sum_{I,J}r_Ir_J
\operatorname{tr}_{16}\left[K_+L_{IJ}(x)K_-R_{IJ}(\bar x)\right].
\tag{4}
\]

The raised RR derivatives contract only with the massive momentum. The $84$ vertices contain no $\partial X$ factors, so there are no further bosonic derivative contractions in this diagonal component.

## Exact scalar contraction

Let $C_{IJ}=\Gamma_I\Gamma_J$. Its adjoint is $C_{IJ}^\dagger=\Gamma_J\Gamma_I$, and $C_{IJ}C_{IJ}^\dagger=1$. The mixed trace vanishes unless exactly one of $I,J$ contains direction nine. In that case $C_{IJ}$ reverses $\Gamma^{09}$, and conjugation by $A=\Gamma^{1234}$ contributes $r_Ir_J$. Consequently

\[
r_Ir_J\operatorname{tr}_{16}
\left[K_+C_{IJ}K_-C_{IJ}^\dagger\right]=16m^2.
\tag{5}
\]

There are

\[
N_t=2\binom82\binom2t\binom6{3-t},
\qquad (N_0,N_1,N_2)=(1120,1680,336)
\tag{6}
\]

such ordered pairs with intersection size $t$. The factors $1/84$ and $1/8^2$ in (4) therefore give

\[
\frac1{84}\sum_{I,J}r_Ir_J
\operatorname{tr}_{16}[K_+L_{IJ}K_-R_{IJ}]
=m^2\left[\frac{10}{3}+5|1+2x|^2+|1+2x|^4\right].
\]

Equivalently,

\[
\boxed{
\mathcal K_{84}^{+,-}(z)
=\frac{m^2}{|z|^4}
\left[\frac{10}{3}|1-z|^4
+5|1-z|^2|1+z|^2+|1+z|^4\right].}
\tag{7}
\]

The reverse flux ordering gives the same kernel. It is regular at $z=1$, with value $16m^2$ there. In particular, this component has no mixed massless RR-collision logarithm.

Two normalization checks involve new diagonal data. For the same-null pair, the coefficient of $|1+2x|^6$ in the reduced trace is $m^2/4$, giving the universal metric-collision coefficient $16m^2$ after restoring the prefactor. For the total Freund–Rubin gamma source $K_++K_-$, the physical-level radial residue is $84m^2$, with the expected unit-three-form normalization.

## Radial channel and subtraction

Writing $r=|z|$, the angular average of (7) is exactly

\[
\boxed{
\langle\mathcal K_{84}^{+,-}\rangle_\theta
=m^2\left[\frac{28}{3}(r^{-4}+1)
+\frac{52}{3}r^{-2}\right].}
\tag{8}
\]

Thus each massive external collision has a power term with coefficient $A=28m^2/3$ and a logarithmic term with coefficient $B=52m^2/3$. The angular projection around either zero or infinity contains only the relative chiral levels $L_0=\widetilde L_0=-1,0,+1$. The middle term is the physical on-shell intermediate block. The other two terms survive individually; there is no termwise decoupling of the off-level states.

Analytic radial integration on $0<r<1$ assigns $2\pi/L_0$ to a nonzero level in the measure $d^2z=2\,d\operatorname{Re}z\,d\operatorname{Im}z$. After removing the physical-level logarithm, the two off-level contributions are

\[
-2\pi A=-\frac{56\pi m^2}{3},\qquad
+2\pi A=+\frac{56\pi m^2}{3}.
\tag{9}
\]

Their signed sum is zero. This is a matrix-element cancellation between opposite resolvent denominators; replacing it by an absolute sum would lose the cancellation.

Use the same round domain as for the $44$ calculation,

\[
D_\varepsilon=\{|z|>\varepsilon,\ |z-1|>\varepsilon,\ |z|<\varepsilon^{-1}\}.
\]

The nonradial terms have zero annular average, and removing the disk at one changes the result only by $O(\varepsilon^2)$. Equation (8) gives

\[
\int_{D_\varepsilon}\mathcal K_{84}^{+,-}\,d^2z
=\frac{112\pi m^2}{3}\varepsilon^{-2}
+\frac{416\pi m^2}{3}\log(1/\varepsilon)+o(1).
\]

It follows that

\[
\boxed{\operatorname{FP}_{\rm round}\mathcal K_{84}^{+,-}=0.}
\tag{10}
\]

With independent round cutoffs $|z|>\rho_0\varepsilon$ and $|1/z|>\rho_\infty\varepsilon$, the power subtraction is $2\pi A(\rho_0^{-2}+\rho_\infty^{-2})\varepsilon^{-2}$. After this and the common logarithm are removed, the finite result is

\[
-4\pi B\log(\rho_0\rho_\infty)
=-\frac{208\pi m^2}{3}\log(\rho_0\rho_\infty).
\tag{11}
\]

There is no dependence on the local radius at one for this regular channel. The off-level cancellation (9) and the subtraction (10) are statements in the specified radial/round prescription. Matching a complete SFT vertex, background string field, and state dictionary still requires their common finite convention.

## Normalization and scope

Equation (7) uses unit $\Gamma^\pm A$ insertions and is per ordered flux pair. The BMP bispinors contribute $\zeta_B^2/2$ per pair. Alternatively, in the same-null CCY amplitude convention used in [mixed-rr-four-point.md](mixed-rr-four-point.md), the ordered amplitude is

\[
\mathcal A_{84}^{+,-}
=-\frac{\alpha'^2\mu_+\mu_-}{32\pi}
\int d^2z\,\mathcal K_{84}^{+,-}(z),
\qquad \mu_+=\mu_-=\frac f{4\sqrt2}.
\tag{12}
\]

The two mixed orderings add in the quadratic amplitude; the fluctuation equation multiplies the four-point amplitude by $1/2$. These factors are not absorbed into (7)–(11).

This completes the diagonal $84\leftrightarrow84$ constant mixed-RR correlator in the stated scheme. Combining it with the $44$ diagonal entry still requires the off-diagonal $44\leftrightarrow84$ entry and the external RR component, as well as the first-order degenerate-state term and the NSNS background insertion. A vanishing finite diagonal component does not establish a vanishing physical Konishi mass shift.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/mixed-rr-three-form.py`. The exact rational Clifford calculation sums all $84^2$ pairs, checks the reverse ordering and independent intersection count, derives the radial polynomial, and checks the new same-null and full-flux normalization residues.
