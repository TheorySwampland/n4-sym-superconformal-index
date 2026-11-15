# Physical pole norm and the off-shell current source

The flat-string pole sum supplies an exact positive norm of physical massive-state cubic amplitudes after a specified mass reduction. It is stronger than the scalar-kernel realization in [the digamma calculation](digamma-pole-tower.md): the sum includes the physical polarizations and their complete degeneracy. It also reveals a precise limitation. The unreduced physical residue has a divergent inverse-mass-squared sum, while the reduced residue has the desired finite \(h^3\zeta(3)\) norm. Passing between the two by a formal equation-of-motion field shift can require an unbounded transformation of the infinite tower.

Thus on-shell factorization identifies a useful invariant target for the [massive Schur criterion](massive-schur-interface.md), but does not establish its off-shell thermal source map. The results below concern tree-level flat type-II string theory and an explicitly stated source-model diagnostic. They do not give a verdict on the planar current bounce proposition.

## Physical forward residue

Use dimensionful Mandelstam invariants \(s+t+u=0\), put \(h=\alpha'/4\), and let

\[
\mathcal V(s,t,u)=\prod_{v=s,t,u}
\frac{\Gamma(1-hv)}{\Gamma(1+hv)}.
\tag{1}
\]

The four-dilaton amplitude in the normalization of [Häring–Zhiboedov, Appendix E.2, equation (E.29)](https://arxiv.org/abs/2202.08280) is

\[
\mathcal T(s,t)
=g\left(\frac{tu}{s}+\frac{su}{t}+\frac{st}{u}\right)
\mathcal V(s,t,u),\qquad g=8\pi G_N.
\tag{2}
\]

Their displayed units are \(\alpha'=4\); equation (1) restores the mass scale. This concrete scalar polarization avoids any unspecified sign of a stripped kinematic tensor. Define \(\mathcal T_{\rm SG}\) by replacing \(\mathcal V\) by one, subtract it before taking the forward limit, and set

\[
\mathcal A(s)=\lim_{t\to0}
[\mathcal T(s,t)-\mathcal T_{\rm SG}(s,t)].
\]

The kinematic numerator is

\[
K=s^2t^2+s^2u^2+t^2u^2,
\qquad K(s,0,-s)=s^4.
\]

The exact forward derivative already derived in [the amplitude note](string-amplitude-limit.md) gives

\[
\begin{aligned}
\mathcal A(s)
&=g h^3s^4\mathcal F(hs),\\
\mathcal F(x)
&=\sum_{\ell\geq1}\ell^{-2}
\left[\frac1{\ell-x}+\frac1{\ell+x}\right].
\end{aligned}
\tag{3}
\]

Equivalently, with \(a_\ell=M_\ell^2=\ell/h\),

\[
\boxed{
\mathcal A(s)
=g h^2s^4\sum_{\ell\geq1}\ell^{-2}
\left[\frac1{a_\ell-s}+\frac1{a_\ell+s}\right].}
\tag{4}
\]

The sign convention for a positive physical pole is \(r_\ell/(a_\ell-s)\), so the complex residue at \(s=a_\ell\) itself is \(-r_\ell\). Equation (4) gives

\[
\boxed{
r_\ell=g h^2a_\ell^4\ell^{-2}
=g\frac{\ell^2}{h^2}=g a_\ell^2.}
\tag{5}
\]

The supergravity subtraction is regular at each positive massive pole and changes none of these weights. Physical factorization in a positive-norm orthonormal basis \(\alpha\) of the level-\(\ell\) states therefore identifies

\[
r_\ell=\sum_\alpha|G_{\ell\alpha}|^2,
\tag{6}
\]

where \(G_{\ell\alpha}\) is the on-shell two-dilaton cubic amplitude in the corresponding propagator normalization. The sum includes all spins and degeneracies that couple to the chosen incoming pair. It is not the coupling to one selected scalar string state.

Equations (5)–(6) show why the scalar weights \(\ell^{-2}\) in (3) cannot simply be read as the squared physical cubic amplitude. The forward kinematic factor is evaluated at the pole and contributes \(a_\ell^4\).

## The finite invariant mass-weighted norm

Define the mass-reduced on-shell amplitude

\[
B_{\ell\alpha}=\frac{G_{\ell\alpha}}{a_\ell^2}
=\frac{G_{\ell\alpha}}{M_\ell^4}.
\tag{7}
\]

It obeys the exact identity

\[
\boxed{
\sum_{\ell,\alpha}\frac{|B_{\ell\alpha}|^2}{M_\ell^2}
=\sum_{\ell}\frac{r_\ell}{a_\ell^5}
=g h^3\zeta(3).}
\tag{8}
\]

In particular, this is an invariant physical-state sum, with no additional Hagedorn factor. Degeneracy has already been included in (6). The mass scale in this note is \(h=\alpha'/4\); comparison with a convention using \(h=\lambda^{-1/2}\) must retain the factor of four and the AdS radius.

There are two useful comparisons:

\[
\sum_{\ell,\alpha}\frac{|G_{\ell\alpha}|^2}{M_\ell^2}
=\frac gh\sum_{\ell\geq1}\ell=\infty,
\]

\[
\sum_{\ell,\alpha}
\frac{|G_{\ell\alpha}/M_\ell^2|^2}{M_\ell^2}
=g h\sum_{\ell\geq1}\ell^{-1}=\infty.
\tag{9}
\]

One inverse mass-squared factor on the cubic amplitude is still insufficient. Two such factors give the finite norm (8). These statements are about this physical two-particle source evaluated at its level-dependent on-shell kinematics; they are not a claim that every off-shell string-field cubic vertex diverges.

For real \(s\) below the first massive pole, (4) also yields

\[
\mathcal A(s)=2g\zeta(3)h^3s^4
+2g\zeta(5)h^5s^6+\cdots.
\tag{10}
\]

The coefficient of \(s^4\) is twice the positive moment (8), because the crossed channel contributes the same amount.

## Polarization and angular extension

The same argument gives a matrix statement whenever a finite family of physical bosonic two-particle inputs has the common type-II tree dressing (1). Write its forward kinematic matrix as

\[
K_{ab}(s,0,-s)=s^4Q_{ab},
\]

with the gravitational normalization included in \(Q\). The standard four-graviton factor is discussed, for example, in [Green–Vanhove, equation (1.2)](https://arxiv.org/abs/hep-th/9910056). The matrix argument needs the chosen component amplitudes to share that dressing; it does not assume that arbitrary off-shell polarizations do so.

Factorization at the positive pole gives a map \(G_\ell\) from the chosen input space to physical massive states and

\[
G_\ell^\dagger G_\ell=\frac{\ell^2}{h^2}Q.
\tag{11}
\]

In particular \(Q\geq0\). Setting \(B_\ell=a_\ell^{-2}G_\ell\),

\[
\boxed{
\sum_{\ell\geq1}a_\ell^{-1}B_\ell^\dagger B_\ell
=h^3\zeta(3)Q.}
\tag{12}
\]

This formula does not require \(Q\) to be the identity or strictly positive. Null directions are permitted. A thermal R-current application would still have to identify its metric/five-form polarization, compactification profile, and off-shell source with a bounded map into an appropriate input space; equation (12) does not perform that identification.

For the dilaton channel, one can also include an incoming angular wavepacket without estimating individual high-spin couplings. In ten-dimensional center-of-mass kinematics the incoming direction lies on \(S^8\). Use its rotation-invariant probability measure and define

\[
(T_\ell f)_\alpha
=\int_{S^8}G_{\ell\alpha}(\widehat k)
f(\widehat k)\,d\mu(\widehat k).
\tag{13}
\]

The energy at each level is the corresponding on-shell two-particle energy. Rotational invariance and (6) give

\[
\|T_\ell\|_{\rm HS}^2
=\int_{S^8}\sum_\alpha
|G_{\ell\alpha}(\widehat k)|^2d\mu
=g a_\ell^2.
\]

Consequently the direct-sum map

\[
\mathscr T f=(a_\ell^{-5/2}T_\ell f)_{\ell\geq1}
\]

is Hilbert–Schmidt and satisfies

\[
\boxed{\|\mathscr T\|_{\rm HS}^2=g h^3\zeta(3).}
\tag{14}
\]

Restricting to the Bose-symmetric angular subspace only improves this bound. This is a joint level-and-spin norm for on-shell angular data. It is not a bound after complex angular continuation, nor a bound on arbitrary radial derivatives of a thermal source.

## The necessary local subtraction

The entire forward amplitude has a convergent pole formula in terms of the unreduced physical weights, provided the local subtractions are kept inside each term:

\[
\boxed{
\mathcal A(s)=\sum_{\ell\geq1}r_\ell
\left[
\frac1{a_\ell-s}+\frac1{a_\ell+s}
-\frac2{a_\ell}-\frac{2s^2}{a_\ell^3}
\right].}
\tag{15}
\]

Indeed,

\[
\frac1{a-s}+\frac1{a+s}-\frac2a-\frac{2s^2}{a^3}
=\frac{s^4}{a^4}
\left[\frac1{a-s}+\frac1{a+s}\right].
\tag{16}
\]

With (5), equation (15) is exactly (4). On compact sets away from the poles, its summand is \(O_s(h^3\ell^{-3})\), so the sum is normally convergent. The two subtraction series diverge separately:

\[
\sum_\ell\frac{2r_\ell}{a_\ell}
=\frac{2g}{h}\sum_\ell\ell,
\qquad
\sum_\ell\frac{2r_\ell s^2}{a_\ell^3}
=2g h s^2\sum_\ell\ell^{-1}.
\tag{17}
\]

These divergences do not make the string amplitude divergent. They show that a positive physical exchange norm and its local completion cannot be separated by summing the unreduced exchange and local terms independently. The exact combined formula, or a specified regulator retaining the cancellations, is required.

## An unbounded equation-of-motion transformation

A concrete one-channel source model isolates the field-map issue. At each level take a scalar kinetic factor \(a_\ell-s\) and a source \(j_\ell=G_\ell X\), where \(X\) is one scalar input and \(\|G_\ell\|^2=r_\ell\). This is a deliberately chosen off-shell realization of one physical residue, not a claim about the actual covariant string-field action. Consider the source with two additional powers of the pair momentum,

\[
j'_{\ell}(s)=G_\ell\frac{s^2}{a_\ell^2}X.
\tag{18}
\]

It agrees with \(j_\ell\) at the physical pole \(s=a_\ell\), so it has the same on-shell cubic data. For every finite level the change is an equation-of-motion term:

\[
j'_{\ell}=j_\ell-(a_\ell-s)B_\ell^{\rm shift},
\qquad
B_\ell^{\rm shift}
=G_\ell\frac{a_\ell+s}{a_\ell^2}X.
\tag{19}
\]

For the action \(\tfrac12\phi_\ell(a_\ell-s)\phi_\ell-j_\ell\phi_\ell\), shifting \(\phi_\ell=\phi'_\ell+B_\ell^{\rm shift}\) produces (18) together with its induced local terms. Its stationary value is unchanged when those terms are retained. Equation (16) is the corresponding crossing-even exchange identity.

Yet for every fixed \(s\),

\[
\|B_\ell^{\rm shift}\|^2
=g\left|1+\frac{s}{a_\ell}\right|^2|X|^2
\longrightarrow g|X|^2.
\tag{20}
\]

The shift therefore fails even to map a nonzero input into the unweighted direct-sum heavy Hilbert space. Its mass form norm also diverges. Finite-level locality and equality of on-shell cubic amplitudes do not imply a bounded transformation of the infinite tower. A cutoff version is well defined, but the estimates needed for removing that cutoff are missing from this naive transformation.

This example does not exclude a different bounded physical string-field representative, nor show that the actual thermal source is the unreduced source in (18). It establishes a narrower obstruction: one cannot infer the required source-map norm from on-shell equality or from formal elimination of equation-of-motion terms alone. The finite invariant sum (8) and the divergent shift norm (20) can hold simultaneously.

## Consequence for the current comparison

The completed physical statement is (8), or its polarization/angular version (12)–(14). It supplies the exact mass-weighted on-shell quantity suggested by the scalar forward kernel. In an off-shell representative where the curvature/current bilinear couples through a bounded realization of these reduced maps, it would provide precisely the tower factor required by the Schur estimate: \(B_\ell\) has squared norm proportional to \(h^2\ell^{-2}\), and multiplication by the inverse mass-squared \(h/\ell\) sums to \(h^3\zeta(3)\).

Three further steps remain separate and essential:

* Identify a common off-shell curvature/current source map whose norm is controlled by the reduced physical amplitude, including the RR five-form and the compactification mode. The massive on-shell kinematics scale with \(M_\ell\); they are not a simultaneous soft background-field point.
* Establish a bounded realization of the induced local terms and physical boundary-current normalization. Equations (17) and (20) show why formal contact cancellation or a per-level field redefinition does not establish this bound.
* Control the source after arbitrarily many background insertions and its complex-frequency/radial norm. The flat four-point Gram identity is a fixed-multiplicity result; it supplies neither this resummation nor the curved heavy-operator coercivity estimate.

This sharpens the next calculation. One need not postulate an additional Hagedorn majorant for the physical residue already summed in (8). The unresolved ingredient is a bounded off-shell realization and thermal evaluation of that reduced source, with its contact and boundary companions. The existing scalar-pole calibration remains valid; the present result explains its invariant physical content and the precise extra map needed to use it for the actual current.
