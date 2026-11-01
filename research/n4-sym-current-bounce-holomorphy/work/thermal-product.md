# Thermal product assumption and the bounce

Meromorphy, absence of frequency-plane zeros, an entire reciprocal of exponential type, positivity, the protected leading ultraviolet tail, and locally uniform convergence to the classical response on the physical strip do not by themselves decide the bounce-neighborhood proposition. The explicit constructions below satisfy all these conditions and give opposite continuation outcomes. They are mathematical spectral families, not proposed exact SYM responses. Their purpose is to identify the additional dynamical information needed by a thermal-product approach.

## Source assumption

[A thermal product formula, section 2.2](../input/arxiv-2304.12339v2/source/submission.tex) derives its product representation from three properties of classical holographic correlators: frequency-plane meromorphy, absence of zeros, and an entire reciprocal of order one. The relevant equations are labelled `asymptoticg12` and `eq:ansatzprod`; the argument uses Hadamard factorization and evenness to remove the possible linear exponential prefactor. Order one is weaker than finite exponential type, while the examples below satisfy the stronger finite-type condition.

The paper's discussion explicitly names extension to general chaotic large-N systems the thermal product hypothesis. Its finite-coupling examples are SYK-type models and selected higher-derivative bulk models. It does not establish these assumptions for the exact finite-coupling planar N=4 current. The discussion of finite-energy singularity sum rules restricts their expected finite-string-length applicability to a bounded frequency range, and the final discussion identifies large imaginary frequencies at finite coupling as requiring further input.

Even accepting the product hypothesis does not fix the large-index distribution of QNMs. In section 5, equation `spacingangle` constrains angle and spacing only after introducing an asymptotic-line ansatz; the generalization `betamultilinlines` also depends on the assumed asymptotic distribution. That extra information cannot be inferred from a finite set of poles.

## Reference product

Use the Fourier convention and normalization established in [the classical benchmark](classical-benchmark.md):

\[
C(z)=\int_{\mathbb R}\frac{d\nu}{2\pi}e^{-i\nu z}f(\nu),
\qquad A=\frac{\pi^3}{12}.
\]

Define

\[
f_\infty(\nu)=\frac{A\nu^2}{\cosh(\nu/2)-\cos(\nu/2)},
\qquad
B(\nu)=\frac{A\nu^2}{\cosh(\nu/2)-1},
\]

with removable values at the origin. The elementary product factors

\[
P_n(\nu)=\left(1+\frac{\nu^2}{16\pi^2n^2}\right)^2,
\qquad
Q_n(\nu)=1+\frac{\nu^4}{64\pi^4n^4}
\]

satisfy

\[
B(\nu)^{-1}=\frac1{8A}\prod_{n=1}^{\infty}P_n(\nu),
\qquad
f_\infty(\nu)^{-1}=\frac1{4A}\prod_{n=1}^{\infty}Q_n(\nu).
\]

These identities follow from the product for \(\sinh\), or by factoring the respective denominators. The first product has double zeros at \(\nu=\pm4\pi in\). The second has simple zeros at \(\nu=2\pi n(\pm1\pm i)\).

The two positive even spectral functions have the same leading tail,

\[
B(\nu)\sim f_\infty(\nu)\sim2A\nu^2e^{-|\nu|/2}.
\]

The response of \(B\) has the normally convergent representation

\[
C_B(z)=\frac{2A}{\pi}\sum_{n=1}^{\infty}n
\left[\frac1{(n/2+iz)^3}+\frac1{(n/2-iz)^3}\right].
\]

The summand is \(O(n^{-2})\) on compact sets away from its poles. Thus \(C_B\) is meromorphic with poles only at \(z=\pm in/2\), and is holomorphic on the right half-plane \(H=\{\operatorname{Re}z>0\}\).

## Family with a common continuation domain

For an integer \(M\geq1\), put

\[
K_M=(M+1)^3,
\qquad I_M=\{K_M+1,\ldots,K_M+M\},
\qquad s_M=\sqrt2\,2^{1/(4M)},
\]

and

\[
P_{n,s_M}(\nu)=\left(1+\frac{\nu^2}{16\pi^2s_M^2n^2}\right)^2.
\]

Define the reciprocal spectral response by

\[
E_M(\nu)=\frac1{f_M(\nu)}
=2B(\nu)^{-1}
\prod_{n=1}^{M}\frac{Q_n(\nu)}{P_n(\nu)}
\prod_{n\in I_M}\frac{P_{n,s_M}(\nu)}{P_n(\nu)}.
\]

Every denominator factor cancels a factor of the entire product \(B^{-1}\); the two cancellation sets are disjoint. Consequently \(E_M\) is entire, even, and of exponential type \(1/2\). The response \(f_M\) is meromorphic and has no zeros anywhere. It is positive on the real axis. Its poles consist of a finite set of classical diagonal quartets, infinitely many remaining imaginary double poles, and finitely many displaced imaginary double poles. Double imaginary poles are permitted in the source's meromorphy convention.

The far imaginary poles compensate the ultraviolet normalization exactly. On the positive real axis,

\[
\frac{Q_n(\nu)}{P_n(\nu)}\longrightarrow4,
\qquad
\frac{P_{n,s_M}(\nu)}{P_n(\nu)}\longrightarrow s_M^{-4},
\qquad
2\,4^M s_M^{-4M}=1.
\]

Therefore

\[
f_M(\nu)\sim2A\nu^2e^{-\nu/2}
\quad (\nu\to+\infty),
\qquad f_M(0)=4A.
\]

Both the protected leading ultraviolet coefficient and the zero-frequency value match the classical response. Subleading inverse-frequency terms need not match it.

### Continuation proof

The ratio \(f_M/B\) is rational. Choose polynomials \(U_M,V_M\) with

\[
V_M(\nu)f_M(\nu)=U_M(\nu)B(\nu).
\]

All frequency moments of both densities are exponentially integrable on compact subsets of the physical strip. Fourier transformation thus gives the constant-coefficient linear ODE

\[
V_M(i\partial_z)C_M(z)=U_M(i\partial_z)C_B(z)
\quad\text{on }S.
\]

Its leading differential coefficient is a nonzero constant, and its forcing is holomorphic throughout \(H\). A solution germ in \(S\cap H\) therefore extends uniquely to all of the simply connected half-plane \(H\): writing the ODE as a first-order system gives a matrix exponential and a path integral of a holomorphic forcing term. This extension agrees with \(C_M\) on the connected overlap \(S\cap H\), so the two functions glue to a holomorphic function on \(S\cup H\).

Every prescribed \(\Omega_\epsilon\), \(0<\epsilon\leq1/8\), is contained in \(S\cup H\). Thus every finite \(M\) has the same permitted continuation domain. The argument uses an exact differential equation; it does not assume that pole locations alone justify contour closure or control the residues.

### Physical strip limit

The products give \(E_M\to f_\infty^{-1}\) locally uniformly in the frequency plane. The low-index product converges to the displayed classical product, while the far compensation product tends to one because \(\sum_{n\in I_M}n^{-2}=O(M/K_M^2)\). A real-axis domination bound is needed to pass this limit through the Fourier transform.

For \(\nu\geq0\), write

\[
L_M(\nu)=\prod_{n=1}^{M}\frac{P_n(\nu)}{Q_n(\nu)},
\qquad
T_M(\nu)=\prod_{n\in I_M}\frac{P_n(\nu)}{P_{n,s_M}(\nu)},
\qquad f_M=\frac B2 L_MT_M.
\]

For \(y=\nu^2/(16\pi^2n^2)\), each factor of \(L_M\) is \((1+y)^2/(1+4y^2)\). It is at most one for \(y\geq2/3\), and at least one for \(0\leq y\leq2/3\). As \(n\) increases, the factors thus first decrease and then increase the partial product. Its infinite product is

\[
L_\infty(\nu)=\frac{2f_\infty(\nu)}{B(\nu)}
=\frac{2(\cosh(\nu/2)-1)}{\cosh(\nu/2)-\cos(\nu/2)}\leq2.
\]

It follows that \(L_M(\nu)\leq2\) for every \(M\) and real \(\nu\).

For the far product, two elementary estimates give

\[
\log T_M(\nu)
\leq\frac{M\nu^2}{8\pi^2K_M^2},
\qquad
\log T_M(\nu)\leq4M\log s_M=M\log4+\log2.
\]

Use the first bound for \(0\leq\nu\leq K_M\), and the second for \(\nu\geq K_M\). Then

\[
0<f_M(\nu)\leq B(\nu)e^{\delta_M|\nu|},
\qquad
\delta_M=\frac{M\log4+\log2}{K_M}\longrightarrow0.
\]

For any \(h<1/2\), sufficiently large \(M\) obey \(\delta_M<(1/2-h)/2\). The resulting integrable majorant also accommodates any fixed power of \(|\nu|\). Dominated convergence establishes

\[
C_M\longrightarrow C_\infty
\quad\text{locally uniformly on }S,
\]

including locally uniform convergence of every derivative. Hence a common bounce-free continuation domain coexists with the classical singular limit, even under all the frequency-plane product assumptions.

### Quantitative limit

The convergence has a rate sufficient to make the difference invisible to every algebraic order of a coupling expansion. For \(0\leq\nu\leq\sqrt M\), all factors of the omitted low-product tail satisfy \(y_n=\nu^2/(16\pi^2n^2)<2/3\), and

\[
0\leq\log\frac{L_\infty(\nu)}{L_M(\nu)}
\leq2\sum_{n>M}y_n
\leq\frac{\nu^2}{8\pi^2M}
\leq\frac1{8\pi^2}.
\]

Together with \(L_M\leq2\) and the bound on \(T_M\), this implies

\[
|f_M(\nu)-f_\infty(\nu)|\leq C B(\nu)\frac{\nu^2}{M}
\quad (0\leq\nu\leq\sqrt M)
\]

for an absolute constant \(C\). Indeed, use \(f_M-f_\infty=(B/2)[L_M(T_M-1)+(L_M-L_\infty)]\) and \(e^x-1\leq xe^x\). On \(\nu>\sqrt M\), the preceding global majorant gives an exponentially small integral against \(\nu^k e^{h\nu}\), for any fixed \(k\) and \(h<1/2\). Thus

\[
\sup_{|\operatorname{Im}z|\leq h}
|\partial_z^k(C_M-C_\infty)(z)|=O_{h,k}(M^{-1}).
\]

The supremum may include all real parts of \(z\), since the real-axis Fourier bound depends only on its imaginary part.

## Family with a displaced obstruction

For \(c>0\), define

\[
f^{\mathrm{disp}}_c(\nu)=\frac{A\nu^2}{\cosh(\nu/2)-\cos(c\nu)}.
\]

This response is positive and even on the real axis, meromorphic without zeros, and has an entire reciprocal of finite exponential type. Its leading ultraviolet tail is again \(2A\nu^2e^{-|\nu|/2}\). The numerator and denominator both vanish quadratically at the origin, so their ratio extends there to a nonzero value.

The same geometric expansion as in the classical benchmark yields third-order upper-half-plane time poles at

\[
z_{mn}(c)=(m-n)c+\frac{i(m+n+1)}2,
\qquad m,n\geq0.
\]

The first upper-right pole is \(c+i\), with nonzero principal coefficient \(2iA/\pi\). For any sequence \(c_M\to1/2\) with \(c_M\ne1/2\), these genuine poles approach \(z_b\), so no common \(\Omega_\epsilon\) works along the sequence. On the physical strip, \(f^{\mathrm{disp}}_c\leq B\) and pointwise convergence as \(c\to1/2\) give locally uniform convergence to \(C_\infty\).

## Consequence and remaining input

The two constructions have opposite continuation outcomes under the same product assumptions, leading ultraviolet tail, and classical physical-strip limit. They can also be assigned identical asymptotic expansions to all algebraic orders. For \(\lambda\geq1\), set

\[
M(\lambda)=\lceil e^\lambda\rceil,
\qquad c(\lambda)=\frac12-e^{-\lambda},
\qquad
C^+_\lambda=C_{M(\lambda)},
\qquad C^-_\lambda=C^{\mathrm{disp}}_{c(\lambda)}.
\]

The quantitative estimate proves \(C^+_\lambda-C_\infty=O_{h,k}(e^{-\lambda})\). The same estimate holds for \(C^-_\lambda-C_\infty\): differentiating its spectral density with respect to \(c\) gives a function uniformly bounded at \(\nu=0\) and bounded by a constant times \(\nu^3e^{-\nu}\) at large positive frequency, for \(1/2-e^{-1}\leq c\leq1/2\). The mean-value estimate can therefore be integrated with any fixed derivative weight and \(e^{h|\nu|}\), \(h<1/2\). This choice of displacement also makes the entire reciprocal have exactly the same exponential type \(1/2\) in both families.

Both families consequently have the same formal expansion \(C_\infty\) with every higher algebraic coefficient zero, including an expansion in \(\lambda^{-3/2}\). Yet the positive family extends through every permitted common tube, while the negative family has poles at \(1/2-e^{-\lambda}+i\). The positive family's parameter dependence is piecewise constant; coupling analyticity is not asserted. These spectra do not reproduce the actual SYM perturbative coefficients, and hence are not SYM counterexamples. The separate [spectral ambiguity construction](spectral-ambiguity.md) gives another all-orders ambiguity under a different set of axioms.

The decisive nonuniformity in the common-domain construction is explicit. At every finite \(M\), all sufficiently high poles lie on the imaginary frequency axis; at any fixed mode index, the poles become classical diagonal poles as \(M\to\infty\). The exponential indicator of \(E_M\) is \(|\cos\theta|/2\), while the classical reciprocal has indicator \(\max(|\cos\theta|,|\sin\theta|)/2\). Compact convergence does not preserve this information at infinite frequency.

A thermal-product proof for exact finite-coupling SYM must therefore provide dynamical control of the large-index pole distribution or equivalent sectorial growth and remainder information. Meromorphy and the no-zero property alone, even strengthened to finite exponential type, leave that input undetermined.
