# First corrected current equation in the inner scaling

The strictly derived Maxwell/five-form equations of Waeber–Schäfer admit an exact first-order triangularization. The combination \(B=A+(2\gamma/3)C\) obeys a closed equation and has the same boundary source and response as the physical current field. This derives, at zero spatial momentum, the single equation that the source obtained by a separately qualified prescription. Its leading inner perturbation is proportional to \(\gamma\omega^4\), with monodromy logarithmic coefficients \(\pm65/2\). A rational differential transformation further reduces the complete first-order inner connection problem to a Bessel equation with shifted index, giving an explicit nonzero inner Stokes multiplier. The subsequent [exact global monodromy calculation](current-monodromy-variation.md) establishes the boundary spectral correction at this order; uniform control of the exact SYM remainder and the full string completion remain open.

[The fixed-mass KK source calculation](current-kk-source.md) subsequently identifies the homogeneous \(C\) operator with the adjoint vector mass \(M^2L^2=24\), proves a polynomial bound for the known source on the complex frequency line, and gives a controlled two-field model completion of these first-order data. No exact higher-order SYM completion is inferred.

## Strict coupled equation

Start from [1804.01912v3, equations labelled `finaleq1` and `finaleq2`](../input/arxiv-1804.01912v3/source/paperv3.tex), derived by varying the corrected Maxwell/five-form system. The single equation labelled `eq:eomfinal` will be recovered below from this strict system, rather than assumed on the strength of its separately qualified derivation in the source.

Set spatial momentum to zero and write

\[
u=\frac{r_h^2}{r^2},\qquad
f=u^2-1,\qquad
w=\frac{\omega}{2r_h},\qquad
L=\partial_u^2+\frac{2u}{f}\partial_u+\frac{w^2}{uf^2}.
\]

Let \(A=A_0+\gamma A_1+O(\gamma^2)\), with \(LA_0=0\), and let \(C\) be the order-\(\gamma\) four-form correction as normalized in the source. Equation `finaleq1` gives

\[
\begin{aligned}
0={}&LA_1
+\frac{5u(520-1061u^2+435u^4)w^2}{16f^2}A_0\\
&-\frac{u(3900-23846u^2+675u^4)}{24}A_0'
-\frac4{u^2f}C.
\end{aligned}
\tag{1}
\]

Subtracting it from `finaleq2` eliminates \(A_1\) and yields

\[
\boxed{
\left(L+\frac6{u^2f}\right)C
=-\frac{354u^3w^2}{f}A_0
-\frac{u^3(3214-5055u^2)}6A_0'.
}
\tag{2}
\]

The source imposes infalling horizon behavior and the boundary condition \(C=O(u^3)\) at \(u=0\), excluding its \(u^{-2}\) branch.

## Exact boundary-preserving reduction

Write the two equations as

\[
LA_1=S_A+\frac4{u^2f}C,
\qquad
LC=S_C-\frac6{u^2f}C.
\]

The coupling cancels identically in

\[
B_1=A_1+\frac23C,
\qquad
LB_1=S_A+\frac23S_C.
\]

For \(B=A_0+\gamma B_1\), direct combination of the source polynomials gives

\[
\boxed{
\begin{aligned}
0={}&B''+\left[\frac{2u}{f}
-\frac{5\gamma u}{72}(2340-19450u^2+8493u^4)\right]B'\\
&+\left[\frac{w^2}{uf^2}
+\frac{\gamma u w^2}{16f^2}(2600-9081u^2+5951u^4)\right]B
+O(\gamma^2).
\end{aligned}}
\tag{3}
\]

This is an algebraic consequence of (1)–(2) throughout the radial domain. No estimate on the homogeneous \(C\) solution is needed to obtain it.

The source's holographic prescription is \(\Pi_\perp=-(N^2T^2/8)\lim_{u\to0}A'/A\), equation `eq:Pi`. Since

\[
B-A=\frac{2\gamma}{3}C=O(\gamma u^3),
\qquad B'-A'=O(\gamma u^2),
\]

the boundary source, the \(u\log u\) term, and the \(u^1\) response coefficient are unchanged. Thus the same current correlator is obtained from \(B\) at this order. The equality holds first at generic frequency and then by meromorphic continuation, including the pole data. Both \(A\) and \(C\) have the same incoming horizon exponent, so their linear combination preserves incoming regularity; its overall normalization is irrelevant to the boundary ratio.

### Fixed temperature comparison

Let \(\widehat w=\omega/(2\pi T)\). The source gives \(w=\widehat w(1+265\gamma/16)+O(\gamma^2)\). Remove the first derivative in (3) by \(B=\Sigma\Psi\), where

\[
\Sigma(u)=\frac1{\sqrt{1-u^2}}
\left[1+\frac{5\gamma}{288}
(2831u^6-9725u^4+2340u^2)\right].
\]

One obtains

\[
\begin{aligned}
0=\Psi''+\Bigg\{&\frac{u+\widehat w^2}{uf^2}
+\frac\gamma{144uf}\big[
297255u^7-698575u^5+326850u^3-11700u\\
&\hspace{32mm}
+\widehat w^2(53559u^4-28170u^2-4770)
\big]\Bigg\}\Psi+O(\gamma^2).
\end{aligned}
\tag{4}
\]

This agrees term by term with the source's `eq:eomfinal` at zero spatial momentum, using \(f=u^2-1\). Also \(\Sigma(0)=1\) and \(\Sigma'(0)=0\), so this last transformation preserves the boundary source and response. The equality of equilibrium current observables reported for the two equations follows from a boundary-preserving field combination at first order. No equivalence of their off-equilibrium matching conditions or finite-\(\gamma\) resummations is asserted.

## Joint frequency and inner-radius limit

Take \(u=w^{2/3}v\) in a fixed complex-frequency sector with a chosen branch. The classical operator scales as

\[
L=w^{-4/3}
\left[\partial_v^2+\frac2v\partial_v+\frac1{v^5}
+O(w^{-4/3})\right].
\]

The correction in the closed equation (3) has the leading term

\[
w^{8/3}\left[
\frac{5951}{16}vB_0
-\frac{14155}{24}v^5\partial_vB_0
\right].
\tag{5}
\]

The source in (2) also scales as \(w^{8/3}\), giving \(C=w^4\widehat C\) for the normalized local particular solution. Although its explicit feedback in the original \(A_1\) equation is subleading in that scaling, its contribution to the boundary-equivalent field \(B_1=A_1+2C/3\) is of leading order. The closed equation avoids any need to estimate that solution separately. Its leading inner form is

\[
B''+\frac2uB'+\frac{w^2}{u^5}B
+\gamma\left[
\frac{5951}{16}w^2uB
-\frac{14155}{24}u^5B'
\right]=0.
\tag{6}
\]

Corrections suppressed by \(u^{-2}=O(w^{-4/3})\) are omitted in (6). Its nonzero coefficients come directly from the strict corrected system, rather than a curvature-only estimate.

## Canonical inner equation

Introduce the leading tortoise coordinate and the frequency-scaled coordinate

\[
x=-\frac2{3u^{3/2}},\qquad z=wx.
\]

Equation (6) becomes

\[
B_{xx}+\left(\frac1{3x}+\gamma\frac{56620}{729x^5}\right)B_x
+\left(w^2+\gamma\frac{5951w^2}{81x^4}\right)B=0.
\tag{7}
\]

The first derivative is removed, to the order in question, by

\[
B=x^{-1/6}\exp\!\left(\frac{14155\gamma}{1458x^4}\right)\psi.
\]

Indeed, the potential in normal form is \(Q-P'/2-P^2/4\). The derivative correction contributes

\[
\left(\frac52-\frac16\right)
\frac{56620}{729x^6}
=\frac{396340}{2187x^6}.
\]

Consequently the boundary-equivalent leading inner equation is

\[
\boxed{
\psi_{zz}+\left[
1+\frac5{36z^2}
+\varepsilon\left(\frac{5951}{81z^4}
+\frac{396340}{2187z^6}\right)
\right]\psi=0,
\qquad \varepsilon=\gamma w^4.
}
\tag{8}
\]

Terms subleading in the joint scaling are not included in (8). The five-form has already been eliminated exactly at this perturbative order. The classical Bessel index is \(1/3\), in agreement with [the current string-scale calculation](current-string-scale.md).

## First variation of monodromy

The calculation here is performed on a fixed annulus \(0<r_0<|z|<r_1\). On such a region the ODE depends analytically on \(\varepsilon\), and the first variation of its monodromy is well defined. At nonzero \(\varepsilon\), the point \(z=0\) is irregular; no exact Frobenius exponent at that point is being assigned.

Write the classical solutions in Frobenius normalization as

\[
\psi_s^{(0)}=z^{a_s}\sum_{n=0}^{\infty}c_n^{(s)}z^{2n},
\qquad
a_s=\frac12+s\eta,
\quad \eta=\frac13,
\quad s=\pm1,
\]

with \(c_0=1\). Their recurrence is

\[
c_n=-\frac{c_{n-1}}{4n(n+s\eta)},
\qquad
c_1=-\frac1{4(1+s\eta)},
\qquad
c_2=\frac1{32(1+s\eta)(2+s\eta)}.
\]

Let \(\alpha=5951/81\), \(b=396340/2187\). The first correction solves

\[
L_0\psi_s^{(1)}
=-(\alpha z^{-4}+bz^{-6})\psi_s^{(0)},
\qquad
L_0=\partial_z^2+1+\frac5{36z^2}.
\]

Its negative-power part starts as \(z^{a_s-4}(d_0+d_1z^2+\cdots)\). Matching the first two powers gives

\[
d_0=-\frac b{8(2-s\eta)},
\qquad
d_1=\frac{-bc_1-\alpha-d_0}{4(1-s\eta)}.
\]

At the next order, the indicial coefficient vanishes because the correction has reached the original exponent \(a_s\). A logarithmic term \(L_s\psi_s^{(0)}\log z\) is required, with

\[
L_s=\frac{-bc_2-\alpha c_1-d_1}{2a_s-1}.
\tag{9}
\]

The exact values are

| Branch | \(a_s\) | \(c_1\) | \(c_2\) | \(d_0\) | \(d_1\) | Resonant numerator |
| --- | --- | --- | --- | --- | --- | --- |
| \(s=+1\) | \(5/6\) | \(-3/16\) | \(9/896\) | \(-19817/1458\) | \(-75517/7776\) | \(65/3\) |
| \(s=-1\) | \(1/6\) | \(-3/8\) | \(9/320\) | \(-14155/1458\) | \(3061/3888\) | \(65/3\) |

Dividing by \(2a_s-1=\pm2/3\) proves

\[
\boxed{L_+=\frac{65}2,\qquad L_-=-\frac{65}2.}
\tag{10}
\]

The unperturbed monodromy eigenvalues are distinct, \(\mu_s^{(0)}=e^{2\pi ia_s}\). The same-branch logarithmic terms therefore give their first variations:

\[
\mu_s(\varepsilon)
=e^{2\pi ia_s}\left[1+2\pi i\varepsilon L_s+O(\varepsilon^2)\right].
\]

For a counterclockwise circle,

\[
\boxed{
\operatorname{tr}M(\varepsilon)
=1+65\pi\sqrt3\,\varepsilon+O(\varepsilon^2),
\qquad \det M=1.
}
\tag{11}
\]

This is a nonzero first-order conjugacy invariant of the leading inner equation. A single-valued local field or coordinate redefinition cannot remove it. The argument does not use a divergent Born integral ending at the origin and does not replace the full connection problem by a guessed shift of a cosine factor.

If one keeps only the direct leading source in the original \(A_1\) equation, the analogous computation gives \(\alpha=725/27\), \(b=700/81\), and logarithmic coefficients \(\pm85/4\). That is an invariant of that isolated block, not of the boundary-equivalent closed equation. The leading contribution of \(2C/3\) changes it to (10). The latter is the appropriate local datum for the first-order current response.

## Rational reduction of the inner connection

The first-order inner Stokes data can be obtained without inferring them from the monodromy trace. Write

\[
Q(z)=1+\frac\kappa{z^2},\qquad \kappa=\frac5{36},
\qquad V(z)=\frac\alpha{z^4}+\frac b{z^6}.
\]

Consider the differential transformation

\[
\psi=\left(1-\frac\varepsilon2\mathcal D'(z)\right)\phi
+\varepsilon\mathcal D(z)\phi',
\qquad
\phi''+\left[Q(z)+\varepsilon\frac{\delta\kappa}{z^2}\right]\phi=0.
\tag{12}
\]

Substitution shows that it solves (8) through first order precisely when

\[
V-\frac{\delta\kappa}{z^2}
=\frac12\mathcal D'''+2Q\mathcal D'+Q'\mathcal D.
\]

The ansatz \(\mathcal D=d_1/z+d_3/z^3\) closes:

\[
\delta\kappa=2d_1,
\qquad
\alpha=-(3+4\kappa)d_1-6d_3,
\qquad
b=-(30+8\kappa)d_3.
\]

For the coefficients in (8), the exact solution is

\[
\boxed{
\mathcal D(z)=-\frac{65}{6z}-\frac{2831}{486z^3},
\qquad \delta\kappa=-\frac{65}{3}.
}
\tag{13}
\]

Thus \(\phi\) is a Bessel wave with index

\[
\eta_\varepsilon
=\sqrt{\frac14-\kappa-\varepsilon\delta\kappa}
=\frac13+\frac{65}{2}\varepsilon+O(\varepsilon^2).
\]

The differential operator in (12) tends to the identity at infinity and is single-valued on the punctured plane. It preserves the canonical leading amplitudes of both Jost waves. Since \(\mathcal D\) is odd and \(\mathcal D'\) is even, it also commutes with a half-turn: the sign from \(\mathcal D(-z)\) cancels the derivative's chain-rule sign.

Define canonically normalized Bessel waves

\[
g_+(z)=\sqrt{\frac{\pi z}{2}}
e^{i(\pi\eta_\varepsilon/2+\pi/4)}H^{(1)}_{\eta_\varepsilon}(z),
\qquad
g_-(z)=\sqrt{\frac{\pi z}{2}}
e^{-i(\pi\eta_\varepsilon/2+\pi/4)}H^{(2)}_{\eta_\varepsilon}(z),
\]

so \(g_\pm\sim e^{\pm iz}\) on their standard large-\(z\) sectors. The Hankel continuation identities give

\[
g_+(e^{i\pi}z)=g_-(z),
\qquad
g_-(e^{i\pi}z)=g_+(z)+S_\varepsilon g_-(z),
\]

\[
\boxed{
S_\varepsilon=2i\cos(\pi\eta_\varepsilon)
=i\left[1-\frac{65\pi\sqrt3}{2}\varepsilon\right]
+O(\varepsilon^2).
}
\tag{14}
\]

Applying (12) gives the same first-order connection for \(\psi\). Equation (14) is consequently the half-turn Stokes coefficient of the leading inner problem, with the stated orientation and Jost normalization. It is derived from the full differential transformation and continuation identities, not guessed from the monodromy eigenvalues. All statements remain first variations on paths avoiding \(z=0\); they do not assign an exact finite-\(\varepsilon\) regular singular point to (8).

## Exterior matching and the candidate bounce coefficient

The classical optical coordinate in the \(w\) normalization can be chosen as

\[
X(u)=\frac12\log\frac{1-\sqrt u}{1+\sqrt u}
-\arctan\sqrt u,
\qquad
\frac{dX}{du}=\frac1{\sqrt u(u^2-1)},
\qquad X(0)=0.
\]

Its nearest continued singular value is \(X_s=-(1+i)\pi/2\) when the horizon is passed on the corresponding sheet. Near it, \(X-X_s=-2/(3u^{3/2})+\cdots\), the coordinate used in (8). The reflected optical exponential is

\[
e^{-2iwX_s}=e^{-(1-i)\nu/2}
\]

at zeroth order in \(\gamma\). A local contour above this off-axis singularity takes the relative coordinate through a half-turn, the connection calculated in (14). This identifies the local candidate mechanism for the classical first-bounce sector.

The local calculation alone does not fix the boundary coefficient. A direct complex-WKB approach would require the outer ingoing solution on the selected sheet, boundary Bessel matching, and controlled errors in the exponentially small sector. On fixed outer paths away from the core, the first optical-length correction is of order \(\gamma w\), lower than \(\gamma w^4\). Subleading inner coefficients carry powers of \(w^{-4/3}\). These power counts motivated the following candidate; the [subsequent global calculation](current-monodromy-variation.md) proves it using an exact monodromy trace identity, which supplies the small exponential before ordinary-error endpoint matching is applied.

The resulting leading relative first-bounce factor is

\[
1-\frac{65\pi\sqrt3}{2}\gamma
\left(\frac{\nu}{2\pi}\right)^4
+o(\gamma\nu^4).
\tag{15}
\]

Multiplying the known classical two-sided bounce tail by this factor suggests the formal seventh-order term

\[
C_1(z)\supset
-\frac{975i\sqrt3}{8\pi}\frac1{(z-z_b)^7}.
\]

The global calculation proves the precise approach statement \(\delta^7 C_1(z_b-i\delta)\to-975\sqrt3/(8\pi)\), with \(C_1\) defined by Fourier integrating the formal order-\(\gamma\) response. It does not establish meromorphy of the remainder or a locally uniform asymptotic expansion of the exact SYM family. This is a singularity of the formal first coefficient, not a finite-coupling pole claim.

## Frequency normalization and controlled scope

The paper uses

\[
\gamma=\frac{\zeta(3)}{8\lambda^{3/2}},
\qquad
r_h=\pi T\left(1-\frac{265}{16}\gamma+O(\gamma^2)\right).
\]

Thus, with \(\nu=\beta\omega\),

\[
w=\frac{\nu}{2\pi}\,[1+O(\gamma)],
\qquad
\varepsilon=
\frac{\zeta(3)}{8\lambda^{3/2}}
\left(\frac{\nu}{2\pi}\right)^4+O(\gamma^2).
\]

Changing from fixed horizon radius to fixed temperature adds lower-order-in-frequency contributions and does not alter this leading \(\gamma\nu^4\) invariant. The small-\(\varepsilon\) regime reproduces the parametric window \(|\nu|\ll\lambda^{3/8}\).

The following further steps have not been established:

* A uniform spectral remainder that identifies the Fourier-integrated formal coefficient with an actual locally uniform strong-coupling coefficient on the physical strip.
* Control of the higher string corrections at fixed finite coupling after \(|\varepsilon|\) becomes order one.

Equations (11) and (14) are therefore not exact bounce-pole shifts, QNM shift formulas, or proofs of a surviving finite-coupling singularity. They are nonzero local perturbative data for an equation rigorously equivalent to the current boundary response at first order. The five-form reduction, inner Stokes problem, and first-order boundary spectral connection are now established. The exact-theory remainder and all-order string gaps remain.

## Conditional large-order implication

The frequency power suggests a possible large-order scale, but proving it requires additional hypotheses. Suppose that at order \(n\) in an iterated correction one could bound the full physical-strip remainder by a moment with growth \(|\nu|^{4n}\), with coefficient control uniform enough to integrate and with no unaccounted factorial behavior. A strip margin \(\delta>0\) would then give

\[
\int_0^\infty d\nu\,\nu^{4n+b}e^{-\delta\nu}
=\frac{\Gamma(4n+b+1)}{\delta^{4n+b+1}}.
\]

Writing \(h=\lambda^{-1/2}\), the corresponding powers are \(\gamma^n\propto h^{3n}\). A bound of this form would fit a Gevrey-\(4/3\) template in \(h\), with optimal-order scale \(n\asymp h^{-3/4}=\lambda^{3/8}\). With a matching remainder theorem it could support errors of order \(e^{-c\lambda^{3/8}}\).

Neither the iteration hypothesis nor its remainder theorem follows from a single \(\alpha'^3\) equation. Ordered perturbation integrals can introduce additional factorial factors, and the complete string action contains independent higher-order operators. The actual Gevrey order, a nonzero beyond-all-orders contribution, and its effect on holomorphy remain undetermined.

The separate [Gevrey growth obstruction](gevrey-growth-obstruction.md) states what a proven remainder estimate would imply for off-strip coupling growth. In particular, a Gevrey-\(4/3\) hypothesis would select the scale \(e^{c\lambda^{3/8}}\) in that theorem. The local calculation here does not establish its remainder hypothesis.
