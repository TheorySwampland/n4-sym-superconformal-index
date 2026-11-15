# Winding average and the anomalous current source

Integrating the finite angle before estimating the thermal source gives a sharper continuation criterion. In an actual thermally enhanced \(\mathcal N=4\) double-trace block of twist six or eight, this average selects the anomalous-dimension matrix and removes the analytic resonant term. The resulting source has a controlled rank limit on the outer integral, even though an estimate on individual eigenoperators would lose the cancellation.

The first useful examples occur at dimension eight: the spin-two and scalar double-current/double-stress blocks give explicit \(u^5\) coefficients proportional to their mixing matrix elements. These are not the complete dimension-eight sector; higher-trace resonances must still be retained.

The complete winding-averaged source remains unbounded by the available inputs. A separate current-algebra calculation shows why transferring the bounded radial average to a thermal positive norm cannot be assumed to cost only an order-one factor in rank.

## Average before the source norm

Set \(\beta=1\); the time \(u\) and thermal OPE coefficients use the dimensionless convention of the unit.

Use the complete, all-spin projected trace source \(\mathcal B_N(p,z)=p\partial_zA_0(p,z)\) defined in [current arc continuation](current-arc-continuation.md), after the explicit identity and protected stress subtraction. Define

\[
\boxed{
\mathcal C_N(q,z)
=\frac12\int_{-\pi}^{\pi}
\mathcal B_N(qe^{i\theta},z)\,d\theta.}
\tag{1}
\]

The integral follows the prescribed logarithmic-cover arc, with its lower and upper half-turn endpoints. The source is not reset to the principal sheet as \(\theta\) changes. The exact reconstructed remainder is

\[
\boxed{
R_N^{\rm rem}(u)
=-\frac{4\pi u}{3}\int_0^1
\mathcal C_N(4u^2t(1-t),2iut)\,dt.}
\tag{2}
\]

For a source term proportional to \(p^a\), where \(a=(\tau-4)/2\), the average applies the entire function

\[
\phi(a)=\frac{\sin\pi a}{a},\qquad\phi(0)=\pi.
\tag{3}
\]

Thus the twist-four boundary term is preserved, while every pure even-twist term with \(\tau=6,8,\ldots\) has zero multiplier. Logarithmic and mixing corrections need not vanish.

The sufficient finite-\(N\) bound can therefore be imposed on (1) rather than on the absolute value of its integrand. On one common retarded domain, suppose the transported \(\mathcal C_{N,\lambda}\) are holomorphic in \(u\) along the substitution in (2), and for every compact \(K\) there is a rank-independent majorant

\[
\sup_{u\in K}
|\mathcal C_{N,\lambda}(4u^2t(1-t),2iut)|
\leq h_{K,\lambda}(t),
\qquad h_{K,\lambda}\in L^1(0,1).
\tag{4}
\]

Together with the original-germ identification and the separately retained finite blocks, this gives exactly the normal-family/KMS transfer to the prescribed integrated planar limit used in the arc theorem. No local planar trace limit is needed. The constant and endpoint exponents can depend on finite coupling. This is a weaker source hypothesis than a rank-uniform bound on \(\int|\mathcal B_N|d\theta\).

If the original arc encounters a singularity during transport, (1) requires its justified continuation or contour deformation with the prescribed branch. Merely assigning a formal angular average does not establish that holomorphic function. The improvement in (4) concerns the norm after a legitimate average, not permission to omit singular support.

## A fixed resonant block

Consider an exact finite-dimensional physical mixing block at fixed even spin \(J\), whose limiting twist is

\[
\tau_0=4+2m,\qquad m=1,2,\ldots.
\]

Write, in a common orthonormal conformal-primary basis,

\[
\mathsf\tau_N=\tau_0\mathbf1+N^{-2}\Gamma_N,
\qquad \Gamma_N\longrightarrow\Gamma,
\]

\[
B_N=N^2b_{-2}+b_0+O(N^{-2}),
\qquad f_N=f_0+N^{-2}f_2+O(N^{-4}).
\tag{5}
\]

Here \(f_N\) is the traced vacuum current-pair source and \(B_N\) the ordinary thermal one-point functional. The block source is

\[
\mathcal B_{N,\rm block}(p,z)
=(J+1)z^Jp^m B_Np^{M_N}f_N,
\qquad M_N=\Gamma_N/(2N^2).
\tag{6}
\]

The exact average, before any eigenvalue expansion, is

\[
\boxed{
\mathcal C_{N,\rm block}(q,z)
=(J+1)z^Jq^m
B_Nq^{M_N}\phi(m\mathbf1+M_N)f_N.}
\tag{7}
\]

For \(m\geq1\), the matrix function factors as

\[
\phi(m\mathbf1+M)=M\,h_m(M),
\]

\[
h_m(M)=(-1)^m
\frac{\sin\pi M}{M}(m\mathbf1+M)^{-1},
\qquad h_m(0)=\frac{\pi(-1)^m}{m}\mathbf1.
\tag{8}
\]

The apparent quotient in (8) is entire at zero. Consequently (7) can be estimated in terms of the finite interaction source \(B_N\Gamma_N/(2N^2)\), rather than treating the large thermal functional separately from the small spectral displacement. Its limit is

\[
\boxed{
\mathcal C_{N,\rm block}(q,z)
\longrightarrow
\frac{\pi(-1)^m}{2m}
(J+1)z^Jq^m\,b_{-2}\Gamma f_0.}
\tag{9}
\]

The coefficient \(b_{-2}f_2\), and every other bounded analytic term at exact limiting twist \(\tau_0\), is annihilated by \(\phi(m)=0\). The anomalous-dimension contribution survives because \(\phi'(m)=\pi(-1)^m/m\). This is the direct finite-angle origin of the dimension-derivative causal block.

## Uniform outer-endpoint estimate in this block

On \(q=4u^2t(1-t)\), with \(u\) in a compact subset of the right half-plane, \(\log q\) has bounded imaginary part and real part differing from \(\log[t(1-t)]\) by a bounded constant. If \(\Gamma_N\), \(B_N/N^2\), and \(f_N\) are bounded in the fixed block, then for any fixed \(0<\eta<1\) and large enough \(N\),

\[
\|q^{M_N}\|\leq C_K[t(1-t)]^{-\eta}.
\tag{10}
\]

Using the exact factorization (8),

\[
\boxed{
|\mathcal C_{N,\rm block}(q,z)|
\leq C_{K,J,m}
\|B_N/N^2\|\,\|\Gamma_N\|\,\|f_N\|
t^J[t(1-t)]^{m-\eta}.}
\tag{11}
\]

This is an integrable bound independent of rank. Expanding \(q^{M_N}-1\) gives an additional \(N^{-2}(1+|\log[t(1-t)]|)\) factor, so (9) also holds in the outer \(L^1\) norm, uniformly on \(u\)-compacts, when the displayed local genus expansions hold. No sign or simultaneous diagonalization of \(\Gamma_N\) is needed.

For the actual leading Fock basis, \(f_0\) lies in a double-current direction and \(b_{-2}\) lies in products of constituents with nonzero thermal means. Since \(\langle J\rangle=0\),

\[
b_{-2}f_0=0.
\tag{12}
\]

This is basis independent. Therefore a physical \(N^2\) divergence of the complete unaveraged block has not been established and should not be advertised: its leading analytic term already cancels in the full block. What averaging accomplishes is sharper and explicit. It projects directly onto \(b_{-2}\Gamma f_0\), removes bounded analytic matching terms, and gives the interaction-weighted estimate (11) without estimating individual mixed eigenoperators.

## Actual dimension-eight double-trace block

The current trace's leading generalized-free Taylor coefficient at order two has dimension eight and can contain STF spin two and spin zero, as shown in [current twist gap](current-twist-gap.md). These are genuine double-current primary directions after translation descendants are removed. At the same dimensions and spins, the protected double-stress products provide thermally enhanced directions.

For a normalized stress tensor with

\[
\langle\widehat T_{\mu\nu}\rangle
=b_T\left(u_\mu u_\nu-\frac14\delta_{\mu\nu}\right),
\qquad b_T=O(N),
\]

leading factorization gives, before the fixed operator normalization,

\[
\left\langle
[\widehat T_{\mu\alpha}\widehat T_\nu{}^\alpha]_{\rm STF}
\right\rangle
=\frac{b_T^2}{2}
\left(u_\mu u_\nu-\frac14\delta_{\mu\nu}\right)+O(1),
\tag{13}
\]

and \(\langle\widehat T_{\mu\nu}\widehat T^{\mu\nu}\rangle=3b_T^2/4+O(1)\). Thus both blocks in (5) are actual \(\mathcal N=4\) thermal source sectors, not arbitrarily chosen coefficient sequences.

Let

\[
M_2=b_{-2,2}\Gamma_2f_{0,2},
\qquad
M_0=b_{-2,0}\Gamma_0f_{0,0}.
\]

For \((\Delta,J)=(8,2)\), one has \(m=1\). Equations (2) and (9), or the exact derivative of the causal weight, give

\[
\boxed{R_{8,2}^{\rm mix}(u)=-\frac{8\pi^2}{5}M_2u^5.}
\tag{14}
\]

For \((\Delta,J)=(8,0)\), one has \(m=2\), and

\[
\boxed{R_{8,0}^{\rm mix}(u)=-\frac{8\pi^2}{45}M_0u^5.}
\tag{15}
\]

These constants follow from \(W'_{8,2}=-24\pi^2/5\), \(W'_{8,0}=-8\pi^2/15\), and the current trace factor \(1/3\). No claim that either mixing matrix element is nonzero at every finite coupling is needed for the controlled limit.

Together with the finite spin-four twist-four product, these double-trace blocks give

\[
\boxed{
R_{\Delta=8}^{\rm double\ trace}(u)
=-\pi^2u^5
\left[\frac{64}{3}T_{8,4}
+\frac85M_2+\frac8{45}M_0\right].}
\tag{16}
\]

Equation (16) is not the complete dimension-eight protected sector. For example, a degenerate higher-trace operator containing two \(\mathcal O_2\) factors and a stress tensor can have a partially factorized mean and trace-number-changing mixing. Those sectors need their own joint scaling calculation. Accordingly the known classical \(u^5\) coefficient cannot determine \(T_{8,4}\), \(M_2\), or \(M_0\) separately, nor even their aggregate without excluding the additional resonances.

## Why the average is not a positive thermal covariance

For real \(a\), \(\phi(a)\) is bounded but changes sign. Its boundedness is an operator statement in the radial spectral Hilbert space, where the dilatation and angular generators define \(a\). It does not make (1) a positive covariance in the physical thermal current GNS space. The angular Cauchy projection has the same metric distinction.

A source-specific obstruction to an order-one change of metric can be derived using only actual large-\(N\) currents. Let \(A_N,B_N\) be fixed smooth Hermitian smearings of the normalized current, and define

\[
X_N=-i[A_N,B_N],\qquad
Y_N=X_N-\omega_0(X_N)\mathbf1.
\]

Vacuum large-\(N\) Wick factorization cancels all disconnected terms in the variance:

\[
\omega_0(Y_N^2)
=-G_c(ABAB)+G_c(ABBA)+G_c(BAAB)-G_c(BABA)
=O(N^{-2}).
\tag{17}
\]

For example, writing \(c=\omega_0(AB)\), the disconnected part of \(\omega_0(X^2)\) is \(2|c|^2-c^2-\bar c^2=\omega_0(X)^2\). If the thermal commutator changes by \(d_{N,\lambda}=\omega_\beta(X_N)-\omega_0(X_N)\to d_\lambda\neq0\), positivity alone gives

\[
\omega_\beta(Y_N^2)\geq|d_{N,\lambda}|^2.
\tag{18}
\]

Any positive domination \(\omega_\beta(P)\leq K_{N,\lambda}\omega_0(P)\) on even this current-pair source algebra must consequently have \(K_{N,\lambda}\gtrsim N^2\); a linear Hilbert norm comparison costs at least order \(N\). No thermal four-point factorization is used in this lower bound. Smooth smearing makes the current moments finite, and a domination statement for bounded local operators extends to these positive affiliated quadratic forms by spectral truncation when the relevant domains are included.

The actual protected thermal \(JJT\) response supplies a non-vacuum commutator witness when its local planar OPE identification is justified. Subtracting the stress block removes that particular witness, so (17)–(18) alone are not a lower bound for the final protected-subtracted remainder. They do show why an order-one radial-to-thermal comparison cannot be presumed merely by restricting to physical currents. The small vacuum norm of an interaction source can compensate the necessary rank growth, as the matrix calculation (7)–(11) keeps explicitly.

## Scope of the improvement

The new controlled quantity is the winding-averaged interaction source, rather than every value on the arc. The dimension-eight double-trace calculation establishes its endpoint and planar limit in an actual set of thermally enhanced current sectors. The complete free-current Ward calculation in [free current Ward source](free-current-ward-source.md) separately shows that protected subtraction and the angular average do not annihilate the whole supersymmetry defect.

A full result still needs (4), or an equivalent normal-family bound, after assembling every physical block and its transported branch. The present fixed-block estimates do not justify the unbounded spin, dimension, or trace-number sum. They narrow which source norm must be proved and retain a physical cancellation that a termwise absolute estimate loses. The holomorphy proposition remains undecided; these results have not received a separately commissioned independent review.
