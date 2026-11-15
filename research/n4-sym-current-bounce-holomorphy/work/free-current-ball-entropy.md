# Continuum ball entropy for the free current

The local relative-entropy input left open in [current source entropy](current-source-entropy.md) can be supplied for the standard free adjoint vacuum and thermal quasifree states. For the specified R-current, restriction from the charged free-field algebra gives

\[
\boxed{
S\!\left(\omega_\beta|_{\mathfrak A_J(O_a)}
\,\middle\Vert\,
\omega_0|_{\mathfrak A_J(O_a)}\right)
\leq d_A\,\mathfrak D(aT),\qquad d_A=N^2-1,}
\tag{1}
\]

where \(O_a\) is the causal development of the spatial ball \(B_a\), and \(\mathfrak D(x)\) is an explicit finite function defined below. The estimate has no ultraviolet cutoff, no mass regulator, and no rank-dependent constant. It controls the entropy difference without assuming that thermal local entropy exceeds vacuum local entropy.

Together with the [free-current exponential norm](free-current-exponential-norm.md), this proves a rank-uniform bound for the thermal expectation of every fixed smoothly smeared free-current commutator. The free thermal state here is the standard infinite-volume quasifree realization restricted to the color-singlet current algebra. No equality with a finite-volume singlet-projected Gibbs state is asserted. The result is a free-point calibration, outside the proposition's finite strong-coupling tail, and does not supply the transported winding source.

## One real scalar

Write \(\Phi,\Pi\) for canonical real massless scalar Cauchy data. The difference between thermal and vacuum symmetrized covariance is the covariance of a real classical Gaussian displacement, with Fourier symbols

\[
\mathbb E(\Phi\Phi)=\frac{n_B(|p|)}{|p|},\qquad
\mathbb E(\Pi\Pi)=|p|n_B(|p|),\qquad
\mathbb E(\Phi\Pi)=0,
\quad n_B(r)=(e^{\beta r}-1)^{-1}.
\tag{2}
\]

The covariance in (2) is smooth locally. Its infrared behavior is integrable in three spatial dimensions: \(n_B(r)/r\sim T/r^2\), while the momentum measure is \(r^2dr\). Every differentiated covariance has exponential ultraviolet decay. Consequently these Gaussian fields have smooth representatives on every compact set, with finite local Sobolev moments of every order.

Choose a smooth compactly supported cutoff equal to one on a neighborhood of \(\overline B_a\), and multiply both random Cauchy data by it. Almost every resulting datum defines a global Fock coherent state. The cutoff does not alter its restriction to the Cauchy-data algebra of \(B_a\). Averaging the coherent Weyl characteristic functions adds exactly (2) to the vacuum covariance. Thus the resulting local mixture is precisely the thermal restriction; the cutoff is only a device for constructing its coherent-state decomposition.

For a coherent mean datum \((\Phi,\Pi)\), the exact scalar ball formula is

\[
S_{B_a}(\omega_{\Phi,\Pi}\Vert\omega_0)
=\pi\int_{B_a}\frac{a^2-r^2}{a}
\frac{\Pi^2+|\nabla\Phi|^2}{2}\,d^3x
+\frac\pi a\int_{B_a}\Phi^2\,d^3x.
\tag{3}
\]

This is [Longo–Morsella, Corollaries 5.5–5.6](https://arxiv.org/html/2012.00565), specialized to three spatial dimensions. Their one-particle norm is \(\frac12(\langle\Phi,|\nabla|\Phi\rangle+\langle\Pi,|\nabla|^{-1}\Pi\rangle)\), so \(\Phi\) in (3) is the canonical coherent mean, with no \(\sqrt2\) rescaling. The last term in (3) must be retained.

The elementary thermal integrals give

\[
\mathbb E\Phi^2=\frac{T^2}{12},\qquad
\mathbb E\frac{\Pi^2+|\nabla\Phi|^2}{2}
=\frac{\pi^2T^4}{30}.
\tag{4}
\]

Convexity of relative entropy in its first state, applied to the coherent mixture, now gives

\[
\boxed{
S_{\mathrm s}(B_a;\beta\Vert0)
\leq D_{\mathrm s}(x)
:=\frac{4\pi^4}{225}x^4+\frac{\pi^2}{9}x^2,
\qquad x=aT.}
\tag{5}
\]

All quantities averaged in (3) have finite expectation by (4). This proves a one-color continuum upper bound directly, rather than inferring it from an entropy difference of two separately divergent density matrices. The \(x^2\) contribution is a nonoptimal but legitimate cost of the coherent mixture.

## Weyl covariance and smoothing estimate

For one complex two-component Weyl field, use the equal-time CAR space \(\mathcal H_a=L^2(B_a,\mathbb C^2)\), with \(P_a\) restriction to the ball and \(h=-i\boldsymbol\sigma\cdot\nabla\) on the full space. With the negative-energy sea convention, the local vacuum and thermal covariances are

\[
C_0=P_a\mathbf1_{h<0}P_a,\qquad
C_\beta=P_a(1+e^{\beta h})^{-1}P_a,
\qquad D=C_\beta-C_0.
\tag{6}
\]

The full-space kernel of their difference has Fourier multiplier

\[
\widehat K_\beta(p)
=n_F(|p|)\,\boldsymbol\sigma\cdot\widehat p,
\qquad n_F(r)=(e^{\beta r}+1)^{-1}.
\tag{7}
\]

Although \(\widehat p\) has no limit at the origin, its norm is one and the radial measure makes every required Fourier integral infrared integrable. For a multi-index \(\alpha\), \(m=|\alpha|\),

\[
\|\partial^\alpha K_\beta\|_\infty
\leq c_m\beta^{-m-3},\qquad
c_m=\frac{\Gamma(m+3)(1-2^{-m-2})\zeta(m+3)}{2\pi^2}.
\tag{8}
\]

In particular, the local kernel is smooth on \(\overline B_a\times\overline B_a\). A direct bound on its Schatten quasi-norm is useful because trace class alone is not the entropy estimate used below.

Rescale the ball to \(B_1\). Fix once and for all \(Q=(-2,2)^3\) and \(\chi\in C_c^\infty(Q)\), with \(\chi=1\) near \(\overline B_1\). Set

\[
L_\alpha(x)=\sum_{\gamma\leq\alpha}
\binom\alpha\gamma
\|\partial^{\alpha-\gamma}\chi\|_\infty
c_{|\gamma|}x^{|\gamma|+3},
\]

\[
\Lambda_k(x)^2
=2|Q|\,|B_1|
\sum_{|\alpha|\leq k}
\frac{k!}{(k-|\alpha|)!\,\alpha!}\,L_\alpha(x)^2.
\tag{9}
\]

The extended output kernel \(\chi(\xi)a^3K_\beta(a(\xi-\eta))\), \(\eta\in B_1\), defines a map to \(H^k(\mathbb T_Q,\mathbb C^2)\) of norm at most \(\Lambda_k(x)\). Factor the original ball operator through this map, the periodic Sobolev embedding, and restriction back to the ball. Its singular values therefore satisfy

\[
\boxed{
\|D\|_{\mathfrak S_p}^{p}
\leq\mathcal T_{p,k}(x)
:=2\Lambda_k(x)^p
\sum_{n\in\mathbb Z^3}
\left(1+\frac{\pi^2|n|^2}{4}\right)^{-kp/2},
\qquad kp>3.}
\tag{10}
\]

The factor two counts the spinor multiplicity. For example, \(p=1/2,k=8\) gives a finite explicit function of \(x\). The cutoff in (9) is a fixed extension used to estimate the kernel, not a physical ultraviolet cutoff; it does not change \(D\).

## Entropy-difference estimate

Let \(s(t)=-t\log t-(1-t)\log(1-t)\). For any two positive contractions \(A,B\) with \(D=A-B\in\mathfrak S_p\), \(0<p<1\), one has

\[
\boxed{
\|s(A)-s(B)\|_1
\leq C_p\|D\|_{\mathfrak S_p}^p,
\qquad C_p=2\left(5+\frac1{e(1-p)}\right).}
\tag{11}
\]

Here is a direct proof sufficient for this application. Put \(\eta(t)=-t\log t\). For a positive rank-one increment \(C=A+\delta P\), with \(0\leq A,C\leq2\) and \(0<\delta\leq1\), the resolvent formula gives

\[
\eta(C)-\eta(A)
=\int_0^\infty
\left[t\big((A+t)^{-1}-(C+t)^{-1}\big)
-\frac{\delta P}{1+t}\right]dt.
\tag{12}
\]

On \(0<t<1\), the first term is positive rank one and its trace is at most \(\min(1,\delta/t)\). Its integral is \(\delta[1+\log(1/\delta)]\), while the subtraction costs at most \(\delta\). For \(t\geq1\), write the integrand divided by \(\delta\) as

\[
\big(tR_A-1\big)P R_C
+P\left(R_C-\frac1{t+1}\right),
\qquad R_A=(A+t)^{-1}.
\]

The two trace norms are bounded by \(2/t^2\) and \(1/t^2\), respectively: the second uses \(\|1-C\|\leq1\). Consequently

\[
\|\eta(C)-\eta(A)\|_1
\leq\delta\,[5+\log(1/\delta)].
\tag{13}
\]

For general \(A,B\), telescope their positive and negative difference parts to the common upper operator \(A+D_-=B+D_+\leq2\). The total rank-one increments are exactly the singular values of \(D\). Apply the same argument to \(1-A,1-B\), and use

\[
\delta\log(1/\delta)
\leq\frac{\delta^p}{e(1-p)},\qquad0<\delta\leq1.
\]

The telescoping series converges in trace norm, proving (11). In particular, (11) never assigns finite values to \(\operatorname{Tr}s(A)\) and \(\operatorname{Tr}s(B)\) separately.

## Weyl modular term and continuum limit

The vacuum one-particle ball modular operator, in the covariance convention (6), is

\[
k_a=\log\frac{1-C_0}{C_0}
=\pi\{w,h\},\qquad
w(r)=\frac{a^2-r^2}{2a}.
\tag{14}
\]

This is the local Cauchy-data form of the Weyl modular flow; see [La Piana–Morsella, Theorem 3.4](https://arxiv.org/html/2405.07888). The anticommutator includes the spin term obtained by differentiating \(w\).

The operator \(D\) maps into smooth functions on the closed ball, and those functions belong to the domain of \(k_a\). To see the boundary point, approximate a smooth function by cutoffs that vanish in a layer of width \(\delta\). The factor \(w=O(\operatorname{dist}(r,\partial B_a))\) compensates the cutoff derivative, while the layer has vanishing volume. Both the function and its image under \(k_a\) converge in \(L^2\). The kernel of \(k_aD\) is again smooth, hence trace class by the same extension argument used for (10).

The diagonal trace of this kernel gives

\[
\operatorname{Tr}(k_aD)
=2\pi\int_{B_a}w(r)\,\epsilon_{\mathrm W}\,d^3x
=\frac{7\pi^4}{225}x^4,
\qquad \epsilon_{\mathrm W}=\frac{7\pi^2T^4}{120}.
\tag{15}
\]

Indeed, \(\operatorname{tr}_{\mathbb C^2}(h\widehat K_\beta)=2|p|n_F(|p|)\) gives the displayed energy density. The zero-order spin term has zero diagonal contribution because \(K_\beta(0)=0\).

For completeness, regularize the covariances rather than their spatial kernels:

\[
C_{0,\varepsilon}=(1-2\varepsilon)C_0+\varepsilon,
\qquad C_{\beta,\varepsilon}=(1-2\varepsilon)C_\beta+\varepsilon,
\qquad D_\varepsilon=(1-2\varepsilon)D.
\]

For fixed \(0<\varepsilon<1/2\), the CAR relative entropy formula is

\[
S_\varepsilon
=\operatorname{Tr}(k_\varepsilon D_\varepsilon)
-\operatorname{Tr}\big[s(C_{\beta,\varepsilon})
-s(C_{0,\varepsilon})\big],
\quad
k_\varepsilon=\log\frac{1-C_{0,\varepsilon}}{C_{0,\varepsilon}}.
\tag{16}
\]

This infinite-dimensional formula follows from finite-mode compression. The spectra are uniformly separated from zero and one at fixed \(\varepsilon\); a resolvent contour for \(s\) gives trace-norm convergence of the entropy differences, while bounded functional calculus and trace-norm convergence of the compressed \(D_\varepsilon\) give convergence of the modular trace. The finite-mode CAR formula and monotone compression limit are described in [Lewin–Sabin, equation (1) and Theorem 2](https://arxiv.org/html/1309.4046). The limit agrees with relative entropy of the quasifree states, since finite-mode CAR algebras exhaust the CAR algebra.

In terms of \(k_a\),

\[
k_\varepsilon=g_\varepsilon(k_a),\qquad
g_\varepsilon(t)=2\operatorname{artanh}
\big[(1-2\varepsilon)\tanh(t/2)\big].
\]

The quotient \(g_\varepsilon(t)/t\) is bounded in absolute value by one and converges to one. Since \(k_aD\) is trace class, this proves

\[
\operatorname{Tr}(k_\varepsilon D_\varepsilon)
\longrightarrow\operatorname{Tr}(k_aD).
\]

Equation (11) bounds the second term in (16) uniformly in \(\varepsilon\). Lower semicontinuity of relative entropy under the covariance limit then gives

\[
\boxed{
S_{\mathrm W}(B_a;\beta\Vert0)
\leq D_{\mathrm W}(x)
:=\frac{7\pi^4}{225}x^4
+C_p\mathcal T_{p,k}(x),\qquad0<p<1,\quad kp>3.}
\tag{17}
\]

The regularized quasifree states can be treated on the CAR C*-algebra throughout; their normality in the vacuum representation is not assumed. The monotone-compression and lower-semicontinuity statements apply there. This removes a possible circular appeal to an already finite continuum entropy.

For the unregularized thermal state, local normality follows separately from the smoothing estimate: \(D\in\mathfrak S_1\) implies that both \(\sqrt{C_\beta}-\sqrt{C_0}\) and \(\sqrt{1-C_\beta}-\sqrt{1-C_0}\) are Hilbert–Schmidt by the square-root trace inequality. The quasifree CAR equivalence criterion therefore puts the two local states in the same normal folium; see [Araki, On Quasifree States of CAR and Bogoliubov Automorphisms](https://ems.press/journals/prims/articles/2511). Thus (17) is also the relative-entropy bound on the vacuum local von Neumann algebra.

## Restriction to the actual current

For \(T=\operatorname{diag}(1/2,-1/2,0,0)\), the selected free R-current involves two charged complex scalars and two charged Weyl flavors. Thus four canonical real scalars and two complex Weyl fields per adjoint color suffice as an ambient field algebra. Neutral fields and the free vector do not appear in this current.

The standard free vacuum and zero-chemical-potential quasifree thermal state are product states across these species and across the \(d_A\) colors. Relative entropy is additive in that ambient product algebra; even fermionic product states give the corresponding graded-product statement. Restricting to the algebra generated by the color-singlet current can only decrease relative entropy. Therefore (1) holds with

\[
\boxed{
\begin{aligned}
\mathfrak D(x)
&=4D_{\mathrm s}(x)+2D_{\mathrm W}(x)\\
&=\frac{2\pi^4}{15}x^4+\frac{4\pi^2}{9}x^2
+2C_p\mathcal T_{p,k}(x).
\end{aligned}}
\tag{18}
\]

One may fix \(p=1/2,k=8\) once and for all. The resulting function is explicit and finite for each finite \(x\), with no optimization claimed.

The product factorization is used before restriction. It is not a tensor factorization of the gauge-invariant local algebra, and it is not a statement about an independently imposed finite-volume Gauss-singlet projection. This is precisely the free-adjoint quasifree current realization used in the companion exponential-norm calculation.

## Completed free-source entropy balance

Take real smooth compact spacetime smearings of the normalized current supported in \(O_a\), and define

\[
Y_N=-i[j_1(f),j_1(g)]
-\omega_0\big(-i[j_1(f),j_1(g)]\big)\mathbf1.
\tag{19}
\]

The free quadratic-Fock construction supplies a self-adjoint realization and a finite continuum constant \(C_y\). The bounded current exponentials are local, and the strong group-commutator product on their common analytic core puts the spectral unitaries of (19) in the same local algebra. Equivalently, the entropy argument below may be performed in the ambient charged-field local algebra, whose entropy already obeys the right-hand side of (1). The vacuum exponential bound is

\[
\log\omega_0(e^{sY_N})
\leq\frac{4C_y^2s^2}{d_A(1-2C_y|s|/d_A)},
\qquad |s|<\frac{d_A}{2C_y}.
\tag{20}
\]

There is a direct continuum entropy argument that needs no reduced density matrix or limiting Golden–Thompson step. Restrict both local states to the abelian von Neumann algebra of spectral projections of \(Y_N\). Relative entropy decreases under this restriction. The classical entropy variational inequality then gives

\[
s\,\omega_\beta(Y_N)
\leq S(\omega_\beta|_{\mathfrak A_J(O_a)}
\Vert\omega_0|_{\mathfrak A_J(O_a)})
+\log\omega_0(e^{sY_N}).
\tag{21}
\]

The finiteness of \(\omega_\beta(|Y_N|)\) also follows here: the two vacuum exponential moments bound the exponential moment of \(|Y_N|\), and the same classical inequality applied to bounded truncations of \(|Y_N|\), followed by monotone convergence, proves integrability. One can then apply (21) with either sign.

Using (1) and (20), and optimizing at a source of order \(d_A\), gives the completed estimate

\[
\boxed{
|\omega_\beta(Y_N)|
\leq4C_y\sqrt{\mathfrak D(aT)}
+2C_y\mathfrak D(aT).}
\tag{22}
\]

This is a continuum rank-uniform bound for the actual full smeared free-current commutator. The one-color relative entropy is now proved finite, so its role in (22) is no longer an unverified independent-color assumption.

## Remaining finite-coupling input

The proof of (1) uses scalar coherent displacement, quasifree CAR covariance, and independent free colors. Those structures have not been established for the interacting theory. At fixed finite coupling, a replacement must control local relative entropy by \(d_A\) with a coupling-dependent continuum constant. The ball energy alone still does not control the negative part of the local entropy difference.

Independently, the finite-coupling source requires an all-order vacuum connected-current estimate on a source window of order \(d_A\), beyond fixed-order genus scaling. Finally, the complete prescribed winding average must be represented by an integrable family of sources for which those bounds survive branch transport. Fixed real spacetime smearing in (19) does not provide that representation or a uniform point-insertion limit.

The proposition remains undecided. This note closes the free local-entropy instance and its entropy–exponential-norm balance; it does not infer any strong-tail continuation theorem from that calibration. The new estimates have not received a separately commissioned independent review.
