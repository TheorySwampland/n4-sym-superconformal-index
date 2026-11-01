# Causal integration and the high spin convergence cost

Microcausality restricts the positive-time zero-momentum retarded integral to a compact spatial ball. This removes the large-distance tail but does not transfer the local Euclidean OPE radius unchanged. In four dimensions, a single angular harmonic acquires an integration weight that can grow almost as \(2^\Delta\) at high spin. A local radial convergence radius of \(\beta\) therefore does not by itself imply the integrated radius greater than \(\beta/\sqrt2\) used in [the sufficient continuation criterion](retarded-continuation.md).

The calculation below gives a weighted convergence condition that would justify the causal integration for an explicitly identified sector. It does not determine the current's exact finite-coupling coefficients. A failure of this sufficient radius condition is not negative evidence for the bounce-neighborhood proposition: sectorial or resummed continuation can pass around singularities that limit a power-series disk.

## Harmonic integration weight

Set \(\beta=1\), \(d=4\), and external scaling dimension three. Consider one scalar angular harmonic of a Euclidean OPE,

\[
a_{\Delta,J}\,
(\tau^2+r^2)^{\Delta/2-3}
C_J^{(1)}\!\left(\frac{\tau}{\sqrt{\tau^2+r^2}}\right),
\qquad J\in2\mathbb Z_{\geq0}.
\tag{1}
\]

Here \(J\) labels the degree of this harmonic. It need not equal an exchanged spin when (1) arises after projecting a current tensor structure. The relation \(C_J^{(1)}=U_J\) identifies the Gegenbauer polynomial with the Chebyshev polynomial of the second kind.

Continue to \(\tau=it+0^+\) and take the commutator discontinuity. For \(0<r<t\), the factor multiplying \(a_{\Delta,J}\) in the positive-time retarded function is

\[
2\sin\!\left[\pi\left(\frac{\Delta}{2}-3\right)\right]
(t^2-r^2)^{\Delta/2-3}
U_J\!\left(\frac{t}{\sqrt{t^2-r^2}}\right).
\tag{2}
\]

After \(r=ts\), its spatial integral is

\[
t^{\Delta-3}\,W_{\Delta,J},
\qquad
W_{\Delta,J}=2\sin\!\left[\pi\left(\frac{\Delta}{2}-3\right)\right]I_{\Delta,J},
\tag{3}
\]

where

\[
I_{\Delta,J}
=4\pi\int_0^1ds\,s^2(1-s^2)^{\Delta/2-3}
U_J\!\left((1-s^2)^{-1/2}\right).
\tag{4}
\]

This integral converges ordinarily when the effective twist satisfies

\[
\Delta-J>4.
\tag{5}
\]

The power near \(s=1\) is \((1-s)^{(\Delta-J)/2-3}\). At or below this threshold the expression requires distributional extension; a real integral of the displayed interior function is not the complete commutator.

The weight has a simple gamma-function form:

\[
\boxed{
I_{\Delta,J}
=\pi\,2^{\Delta-3}(J+1)
\frac{
\Gamma\!\left(\frac{\Delta+J-2}{2}\right)
\Gamma\!\left(\frac{\Delta-J-4}{2}\right)}
{\Gamma(\Delta-2)}.}
\tag{6}
\]

To derive it, set \(s=\tanh\eta\) and use

\[
U_J(\cosh\eta)=\frac{\sinh((J+1)\eta)}{\sinh\eta}.
\]

Then

\[
\begin{aligned}
I_{\Delta,J}
&=4\pi\int_0^\infty d\eta\,
\frac{\sinh\eta\,\sinh((J+1)\eta)}{\cosh^{\Delta-2}\eta}\\
&=2\pi\int_0^\infty d\eta\,
\frac{\cosh((J+2)\eta)-\cosh(J\eta)}
{\cosh^{\Delta-2}\eta}.
\end{aligned}
\tag{7}
\]

For \(b>|a|\),

\[
\int_0^\infty d\eta\,
\frac{\cosh(a\eta)}{\cosh^b\eta}
=\frac{2^{b-2}}{\Gamma(b)}
\Gamma\!\left(\frac{b+a}{2}\right)
\Gamma\!\left(\frac{b-a}{2}\right).
\]

Applying this twice and using \(\Gamma(x+1)=x\Gamma(x)\) gives (6). For \(J=0\), duplication reduces it to

\[
I_{\Delta,0}
=\pi^{3/2}
\frac{\Gamma(\Delta/2-2)}{\Gamma(\Delta/2-1/2)}.
\tag{8}
\]

Equation (6) is a simplification, in this dimension and at \(k=0\), of the finite Gegenbauer sum in [OPE = QNM, appendix on the Fourier transform of thermal blocks](../input/arxiv-2607.24909v1/source/draft.tex), source lines 2086–2129, equation label **IDeltaJell**. The derivation above establishes it directly in the ordinarily integrable range (5).

As a numerical check on this simplification, 40-digit quadrature of (4) at \((\Delta,J)=(5.5,0),(8.5,2),(16.25,8)\) agreed with (6) to relative error below \(1.4\times10^{-33}\). This check concerns the integration identity, not any SYM OPE data.

## Large spin cost

If \(\Delta\to\infty\) with \(J/\Delta\to\rho\in[0,1)\), Stirling's formula gives

\[
\lim\frac{\log I_{\Delta,J}}{\Delta}
=\Phi(\rho),\qquad
\Phi(\rho)=
\frac{(1+\rho)\log(1+\rho)+(1-\rho)\log(1-\rho)}2.
\tag{9}
\]

The omitted factors are subexponential when the effective twist stays in the range (5). The function increases from \(\Phi(0)=0\) to \(\Phi(1)=\log2\). At fixed \(J\), integration only introduces a power-law cost. At spin comparable to dimension it introduces an exponential cost.

The limit \(\rho\to1\) can be seen without taking a joint Stirling limit. Keep a fixed noninteger effective twist \(\sigma>4\), and set \(\Delta=J+\sigma\). Then

\[
I_{J+\sigma,J}
\sim
\pi\,2^{\sigma-3}\Gamma\!\left(\frac{\sigma-4}{2}\right)
\,2^J J^{(4-\sigma)/2}.
\tag{10}
\]

For even \(J\), the absolute value of the sine factor in (3) is the nonzero constant

\[
\left|\sin\pi\left(\frac{\sigma}{2}-3\right)\right|
\]

provided \(\sigma\) is chosen away from the even-integer zeros. Thus the exponential amplification survives in the retarded weight. Choosing, for example, \(\sigma=11/2\) avoids both endpoint divergences and sine zeros.

By comparison, a local Euclidean radial OPE at zero spatial separation weights the same harmonic by \(U_J(1)=J+1\). On every real Euclidean angle, \(|U_J(\cos\theta)|\leq J+1\). Local radial absolute convergence with this polynomial spin weight cannot absorb the near-\(2^\Delta\) factor in (10).

For an illustration at the level of angular series, take even \(J\), \(\Delta=J+11/2\), and \(a_{\Delta,J}=(J+1)^{-2}\). After removing the common radial factor \((\tau^2+r^2)^{-3}\), the local Euclidean series converges absolutely on every closed ball of radius below one, uniformly in real Euclidean angle. The integrated retarded generalized-power series has radius \(1/2\), because its coefficient magnitudes have exponential rate \(2^J\). The alternating sine factor places its dominant series obstruction along imaginary directions. This formal series is not claimed to be a CFT correlator.

The disk loss does not settle continuation in the right half-plane. In particular, singularities on the imaginary axis can limit a Taylor disk without approaching the corridor through \(u=(1+i)/2\). The sufficient disk criterion is intentionally stronger than the actual research proposition.

## Weighted sufficient condition

Let an explicitly separated harmonic sector satisfy \(\Delta-J\geq4+\delta\), with a fixed \(\delta>0\). Its commutator blocks are integrable. A sufficient absolute summability condition for integrating their sum at every \(0<t<r_0\) is

\[
\sum_{\Delta,J}
|a_{\Delta,J}|\,
\left|2\sin\pi\left(\frac{\Delta}{2}-3\right)\right|
I_{\Delta,J}\,r_0^\Delta<\infty.
\tag{11}
\]

The positivity of \(U_J(x)\) for \(x\geq1\) makes the summand in (11) the integrated absolute size of the interior block, up to the common factor \(t^{-3}\). Tonelli's theorem then justifies the sum-integral interchange for this sector. Identifying it with the full retarded response still requires that the local continued OPE equals the response and that every lightcone-supported distributional sector has been included separately.

A simpler, stronger condition follows from

\[
U_J(\cosh\eta)\leq(J+1)e^{J\eta}
\]

and \(s=\tanh\eta\):

\[
\begin{aligned}
I_{\Delta,J}
&\leq4\pi(J+1)
\int_0^1ds\,s^2(1-s^2)^{(\Delta-J)/2-3}(1+s)^J\\
&\leq(J+1)2^J I_{\Delta-J,0}\\
&\leq K_\delta(J+1)2^J,
\qquad K_\delta=I_{4+\delta,0}<\infty.
\end{aligned}
\tag{12}
\]

Thus a bound on

\[
\sum_{\Delta,J}|a_{\Delta,J}|(J+1)2^Jr_0^\Delta
\tag{13}
\]

would suffice for this sector. A local bound with only \((J+1)q^\Delta\), available for each \(q<1\), yields (13) for \(2r_0<q\) using \(J<\Delta\). This establishes only \(r_0<1/2\) by that elementary transfer argument. It does not reach \(1/\sqrt2\).

Sharper spin suppression could improve the conclusion. For a sector restricted to \(J/\Delta\leq\rho_*<1\), with no additional exponential coefficient cost and with a margin to absorb polynomial factors, the radius transfer suggested by (9) is \(r_0<e^{-\Phi(\rho_*)}\). This exceeds \(1/\sqrt2\) when

\[
\Phi(\rho_*)<\frac12\log2,
\qquad
\rho_*<0.7799442711\ldots.
\tag{14}
\]

The current problem supplies no such spin restriction or equivalent coefficient suppression. Equation (14) is a possible sufficient estimate for a controlled sector, not a statement about the exact SYM spectrum.

## Current tensor projection and resonance

The full conserved tensor projection has subsequently been derived in [current-tensor.md](current-tensor.md). It reduces the final zero-momentum coefficient to one third of the scalar harmonic weight times the Euclidean trace coefficient. The projected-harmonic discussion below explains the endpoint and resonance issues retained in that reduction.

The target is \(j_1j_1\), so the scalar harmonic coefficient in (1) must be obtained from the actual tensor OPE. Define the spatial angular average

\[
\overline G_{11}^{\,E}(\tau,r)
=\frac1{4\pi}\int d\Omega_{\mathbf n}\,
G_{11}^{E}(\tau,r\mathbf n).
\tag{15}
\]

If its exact tensor decomposition is reorganized as

\[
\overline G_{11}^{\,E}(\tau,r)
=\sum_{\Delta,\ell}\overline a_{\Delta,\ell}
(\tau^2+r^2)^{\Delta/2-3}
U_\ell\!\left(\frac{\tau}{\sqrt{\tau^2+r^2}}\right),
\tag{16}
\]

then the weights (3)–(6) apply to each projected coefficient \(\overline a_{\Delta,\ell}\). The index \(\ell\) is an effective angular degree. It must not silently be identified with the exchanged spin, and cancellations imposed by current conservation must be retained before drawing convergence conclusions.

The vacuum identity already illustrates this distinction. In the normalization fixed by the problem,

\[
\overline G_{11,\mathrm{vac}}^{\,E}(\tau,r)
=(\tau^2+r^2)^{-3}
\left[\frac12+\frac16U_2\!\left(
\frac{\tau}{\sqrt{\tau^2+r^2}}\right)\right].
\tag{17}
\]

The exchanged identity has spin zero, but the projected tensor structure contains angular degrees zero and two. Both lie outside the ordinary-integrability range (5). An analytic regulator in \(\Delta\), retaining the product of the sine and gamma factors, gives

\[
\lim_{\Delta\to0}W_{\Delta,0}
=\lim_{\Delta\to0}W_{\Delta,2}
=\frac{\pi^2}{2}.
\]

Equation (17) consequently gives the vacuum positive-time retarded coefficient \(\pi^2/(3t^3)\). This also follows by spatially integrating the Euclidean vacuum correlator first, obtaining \(\pi^2/(6\tau^3)\) for \(\tau>0\), and taking the appropriate commutator boundary values. The example checks the tensor projection and shows why the unregulated sine zero cannot be used to discard a contribution.

More generally, the following cases have to be distinguished.

* If \(\Delta-J>4\) and \(\Delta\) is an even integer, the individual nonlogarithmic scalar block in (1) has zero retarded weight: its sine vanishes while (6) is finite.
* If a sine zero coincides with a gamma pole, the product must be evaluated by a limiting or distributional calculation. The vacuum example above gives a nonzero result.
* A logarithmic term, or an anomalous-dimension limit that produces one, acts by a derivative in \(\Delta\). It can contribute even where the un-differentiated sine vanishes.
* A current tensor sum can cancel or modify the leading high-spin estimate. Equation (10) establishes a possible cost of harmonic integration, not its unavoidable survival in the physical current.

The precise constructive target is therefore a bound like (11) for the complete projected current sector, together with an explicit treatment of its endpoint and resonance terms. Such a bound would resolve the spatial interchange needed in the retarded criterion. Compact causal support alone does not provide it.
