# Saturated instanton dilaton charge

## Result and convention

Zero-mode saturation does not by itself produce the pure classical dilaton charge $-S_0$. There are two concrete distinctions:

* The leading fixed-modulus one-instanton measure carries $g^8$ after the nonexact fermion modes have been saturated. A coupling-independent top monomial in the sixteen exact modes consequently has logarithmic derivative $S_0+4$, rather than $S_0$.
* An actual normalized stress-multiplet correlator has explicit coupling factors and marginal contact terms. A separated-point prescription removes those contact terms, but its remaining derivative depends on the chosen saturator. Even the protected four-primary coefficient, whose leading semiclassical charge is $-S_0$, acquires a nonzero Bessel correction at its known modular completion.

These facts sharpen the missing hypothesis in [dinstanton-domain.md](dinstanton-domain.md). They neither determine the exact thermal fixed-size functional nor invalidate the classical D-instanton disk charge.

Use

\[
\Phi=\log g^2+\text{constant},\qquad
\tau_2=\frac{4\pi}{g^2},\qquad
S_0=2\pi\tau_2=\frac{8\pi^2}{g^2},\qquad
\partial_\Phi=-\tau_2\partial_{\tau_2}
\tag{1}
\]

at fixed rank and theta angle. Thus $\partial_\Phi e^{-S_0}=S_0e^{-S_0}$. The physical Euclidean coupling operator has the convention $\mathcal O_\Phi=\partial_\Phi\mathcal L_E$.

## Fixed-modulus semiclassical measure

The one-instanton measure of [Dorey, Hollowood, Khoze, Mattis and Vandoren, hep-th/9901128v3, equations (5.2)–(5.3)](https://arxiv.org/pdf/hep-th/9901128v3), after integrating the lifted spectator modes and gauge orientations, is

\[
d\mu_{\rm red}^{(1)}
=C_Ng^8e^{-S_0+i\vartheta}
\frac{d^4a\,d\rho}{\rho^5}\,d^{16}\zeta,
\tag{2}
\]

where $C_N$ is coupling independent. Its exact finite-rank value in the present coordinate convention is recorded in equation (4) of [caloron-residue-weight.md](caloron-residue-weight.md). Equation (2) is exact in the rank dependence at leading semiclassical order; this does not mean that its coupling dependence includes every fluctuation order.

Choose a top polynomial $P_0(\zeta)$ with $\int d^{16}\zeta\,P_0=1$, independent of $g$, and keep $a,\rho$ fixed. Its nonzero vacuum density is

\[
Z_{P_0}^{(1)}(a,\rho;g)
=C_N\rho^{-5}g^8e^{-S_0+i\vartheta},
\qquad
\partial_\Phi\log Z_{P_0}^{(1)}=S_0+4.
\tag{3}
\]

The additive four is already present before the bosonic moduli are integrated. It is the surviving core Jacobian power, not an extensive spectator-rank correction. The spectator quartic and its Grassmann integral have already combined into (2).

For comparison, a stress-tensor-multiplet operator in the standard vacuum normalization contains an explicit $g^{-2}$. The sixteen-dilatino profile in the same source, equations (1.23)–(1.24) and (6.6), exhibits this factor directly. If $n$ such operator profiles saturate the exact modes without extra coupling factors, their leading nonzero density has the form

\[
Z_n^{(1)}=C_{n,N}(a,\rho;\{x_i,Y_i\})
g^{8-2n}e^{-S_0+i\vartheta},
\qquad
\partial_\Phi\log Z_n^{(1)}=S_0+4-n.
\tag{4}
\]

This includes the familiar four-primary, eight-descendant and sixteen-dilatino minimal saturators. The same power persists after integration when the coupling-independent moduli integral exists. Marked external positions and polarizations in $C_{n,N}$ are part of these actual observables; they must not be silently discarded when trying to define a scalar insertion at an AdS-moduli point.

## Rescaling does not fix a normalized Ward identity

The normalization issue is independent of perturbation theory. For a specified regulated constrained functional, let

\[
Z_P(\Phi)=\int d\mu_\Phi\,P_\Phi\,e^{-S_\Phi},
\qquad
M_\Phi=\partial_\Phi S_\Phi-\partial_\Phi\log d\mu_\Phi.
\]

Here $M_\Phi$ includes the response of the constrained measure and any contact prescription used to define it. Direct differentiation gives

\[
\boxed{
\frac{\int d\mu_\Phi\,P_\Phi M_\Phi e^{-S_\Phi}}{Z_P}
=\frac{\int d\mu_\Phi\,(\partial_\Phi P_\Phi)e^{-S_\Phi}}{Z_P}
-\partial_\Phi\log Z_P.
}
\tag{5}
\]

If $P\mapsto a(\Phi)P$, both terms on the right gain $\partial_\Phi\log a$ and cancel. Every normalized expectation is unchanged. For example, replacing $P_0$ by $g^{-8}P_0$ makes the density in (3) proportional to $e^{-S_0}$, but its explicit-insertion derivative is now $-4$. Equation (5) still yields $-S_0-4$ for the effective integrated response of this reduced semiclassical density.

Thus a scalar rescaling that enforces $\partial_\Phi\log Z=S_0$ cannot simultaneously prove the contact-free Ward identity postulated in the earlier conditional argument. It merely moves the known term between normalization and explicit insertion. Identifying $M_\Phi$ with the integral of a particular local marginal primary requires a separate specification of the constraints, zero-mode Jacobian, and coincident contacts.

## Actual marginal contact prescription

For standard stress-multiplet correlators, this bookkeeping has a concrete primary-source realization. [Green and Wen, arXiv:2009.01211v2, section 3.2, equations (3.9)–(3.17)](https://arxiv.org/html/2009.01211v2#S3.SS2) give the explicit operator derivative and the marginal contact coefficients. Every operator contributes $\partial_\Phi\mathcal O_j=-\mathcal O_j$ in their unrescaled field convention. The contacts obey

\[
\sum_j a_j=-n-w,\qquad
\sum_j\bar a_j=-n+w,
\tag{6}
\]

for total modular weight $(w,-w)$. Their covariant derivatives satisfy

\[
\mathcal D_w+\bar{\mathcal D}_{-w}
=\tau_2\partial_{\tau_2}=-\partial_\Phi.
\tag{7}
\]

This combination is the real marginal variation and has no residual modular-weight connection. Let $G_n$ denote a nonzero component of the correlator, and normalize each integrated marginal insertion by $G_n$. With all coincident contacts included, the Ward identity is

\[
Q_{\rm full}=-n-\partial_\Phi\log G_n.
\tag{8}
\]

With the separated-point integration prescription used in that source, the contact sum in (6) is removed, giving

\[
Q_{\rm sep}=-\partial_\Phi\log G_n,
\qquad Q_{\rm full}-Q_{\rm sep}=-n.
\tag{9}
\]

Equations (8)–(9) use the real marginal normalization inherited from (1); equivalently it is half the sum of the source's chiral and antichiral marginal insertions. Combining them with the coupling powers in (4) gives the algebraic semiclassical values

\[
Q_{\rm full}^{(1)}=-S_0-4,
\qquad
Q_{\rm sep}^{(1)}=-S_0+n-4.
\tag{10}
\]

In particular, $n=4$ has zero additive shift in the separated prescription, whereas $n=16$ has shift $+12$. These order-one terms are subleading to the classical $S_0$ term in a weak-coupling expansion. A calculation retaining only the classical marginal profile does not calculate them; the Ward relation assigns them using the density prefactor and the prescribed contacts. Higher fluctuation coefficients can add further corrections to (10).

The source identities concern genuine correlators after their collective coordinates have been integrated. Equation (4) fixes the same leading coupling power pointwise in a chosen ADHM chart, but the exact integrated Ward relation does not establish an exact pointwise Ward relation in $\rho$. A moduli total derivative can have zero integrated contribution and a nonzero fixed-size density. The coordinate top polynomial $P_0$ is also not itself an identified local stress-multiplet operator.

## A protected coefficient beyond the classical charge

The special $n=4$ cancellation in (10) is not an exact pure-fugacity theorem even for the known leading large-rank protected coefficient. In the four-primary Mellin amplitude, the $R^4$ term is proportional to the nonholomorphic Eisenstein series $E(3/2,\tau)$; its positive charge-one Fourier coefficient has the coupling dependence

\[
Z_{R^4,1}(\tau_2)
=\text{constant}\times\sqrt{\tau_2}\,K_1(2\pi\tau_2).
\tag{11}
\]

This is the specific large-rank vacuum coefficient in [Green and Wen, equations (4.8) and (C.15)](https://arxiv.org/html/2009.01211v2#S4.SS1), not the full finite-rank correlator. Its overall Fourier normalization cancels from the following ratio. The separated real-dilaton response of that coefficient is exactly

\[
\boxed{
Q_{R^4,1}
=\tau_2\partial_{\tau_2}\log Z_{R^4,1}
=-\frac12-S_0\frac{K_0(S_0)}{K_1(S_0)}.
}
\tag{12}
\]

The last equality follows from $K_1'(x)=-K_0(x)-K_1(x)/x$. A useful strict all-positive-action bound can be derived without estimating the two Bessel functions separately. Integrating the elementary integral for $K_1$ by parts and setting $u=x(t-1)$ gives

\[
K_1(x)=\sqrt{\frac2x}e^{-x}I(x),
\qquad
I(x)=\int_0^\infty e^{-u}u^{1/2}
\sqrt{1+\frac{u}{2x}}\,du.
\tag{13}
\]

The probability measure proportional to the integrand in $I$ is positive. Therefore

\[
Q_{R^4,1}
=-x-\frac12\mathbb E_x\left[\frac{u}{2x+u}\right],
\qquad x=S_0,
\]

and hence

\[
\boxed{-S_0-\frac12<Q_{R^4,1}<-S_0\qquad(S_0>0).}
\tag{14}
\]

Expansion of the same Laplace integral at large $x$ gives

\[
Q_{R^4,1}=-S_0-\frac{3}{8S_0}+O(S_0^{-2}).
\tag{15}
\]

Thus the deviation from the classical charge is nonzero throughout this known modular coefficient. Along the formal sequence $S_0=8\pi^2\sqrt N$, its absolute size is $O(N^{-1/2})$ and its relative size compared with $S_0$ is $O(N^{-1})$. This elementary estimate concerns the stated coefficient alone and requires no exchange of its asymptotic expansion with a thermal continuation.

## Consequence for the thermal route

The missing all-coupling fixed-size Ward statement cannot be obtained by declaring a vacuum saturator normalized. Its definition must fix both the coupling connection and the local marginal contact prescription. The leading reduced measure already distinguishes these choices, and the protected modular example shows that a pure exponential can acquire a bounded but nonzero logarithmic-derivative correction.

The additive shifts and the correction in (14) are not an order-$N$ thermal potential and do not restore the weak Gaussian rank exponent at strong coupling. They also do not control the other singlet projections, the thermal saturation functional, or the exact remainder. The next useful statement is a Ward identity for the same constrained thermal insertion, including its measure/contact terms, with a quantitative bound on its nonclassical response. Known integrated vacuum modular relations are concrete input to that problem, but not its fixed-size solution.
