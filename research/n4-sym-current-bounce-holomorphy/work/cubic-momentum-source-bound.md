# Cubic momentum and source bound

The flat cubic estimate in [the oscillator calculation](stubbed-cubic-vertex-bound.md) extends to an analytic Sobolev convolution bound, including every output level. There is no loss of the Fourier analytic radius. A second, more restricted result needs no stub: two fixed massless NSNS or RR inputs give an exponentially weighted NSNS output source with positive Euclidean momentum damping at \(q=1\). This removes the inverse-stub transformation from that particular source estimate.

These are flat free-worldsheet statements. They do not identify the thermal IIB source, sum arbitrary background multiplicity, control a massive RR output, or supply a derivative norm at the black-brane horizon. The proposition remains undecided.

The subsequent [Ramond output theorem](ramond-output-source.md) addresses the missing mixed NSNS–RR output in a specified restricted flat string-field formulation. It leaves the thermal background, horizon, and physical source comparison separate.

## Convention

Use the cyclic Möbius coordinates of [Erler–Konopka–Sachs, section 3.1](https://arxiv.org/html/1704.01210#S3.SS1), with stub parameter \(q\), and the fixed-picture NSNS prescription described in [Cho–Collier–Yin, section 2.1](https://arxiv.org/html/1811.00032#S2.SS1). The coordinate and ghost formulas needed below are displayed in the preceding local note. The free-boson normalization is

\[
X^\mu(z)X^\nu(w)\sim-\frac{\alpha'}2\delta^{\mu\nu}\log(z-w).
\]

All three momenta are incoming, \(p_0+p_1+p_\infty=0\). They may be complex Euclidean vectors. Write

\[
S_X=\sum_i|\operatorname{Re}p_i|^2,
\qquad S_Y=\sum_i|\operatorname{Im}p_i|^2,
\qquad S=S_X+S_Y.
\]

The positive auxiliary oscillator norm counts oscillator grade \(N\geq0\). It is a norm on absolute coefficients, not the indefinite BRST inner product. Finite external primary weights, the string coupling, and finite ghost zero-mode normalizations are kept in constants. Factors involving momentum are stated explicitly. Dimensionless momenta are \(\sqrt{\alpha'}p_i\).

## Full stubbed tensor

The zero-mode factor of the closed three-string vertex is

\[
Z_0(p)=\exp\left[-\frac{\alpha'}2\log\frac3{2q}
\sum_i p_i^2\right].
\tag{1}
\]

This follows directly from the local derivatives \(2q/3\) at the three punctures, using the inverse global coordinate at infinity, and the weight \(\alpha'p_i^2/4\) in each chirality. The global three-point separations supply no additional factor in the \(0,1,\infty\) convention.

The linear oscillator source can also be summed exactly. At a given leg \(i\), the coefficient of oscillator grade \(m\), apart from a phase, is

\[
b_{i,m}=\sqrt{\frac{\alpha'}2}\frac{(q/3)^m}{\sqrt m}
\begin{cases}
p_j-p_k,&m\text{ odd},\\
p_i,&m\text{ even},
\end{cases}
\tag{2}
\]

where \(i,j,k\) are cyclic. For example, the two relevant logarithms at the puncture \(0\) are \(\log(1-q\xi/3)\) and \(\log(1+q\xi/3)\); momentum conservation gives (2). The identity

\[
\sum_{\rm cyclic}|p_j-p_k|^2=3\sum_i|p_i|^2
\]

holds also for complex momenta with the Hermitian norm. With \(z=(e^tq/3)^2<1\), the complete three-leg source in one chirality therefore obeys the exact identity

\[
\boxed{\|b_t\|^2=\frac{\alpha'}2 S L(z),
\qquad L(z)=\log(1+z)-2\log(1-z).}
\tag{3}
\]

Let \(N_t\) be the weighted bosonic Neumann matrix. The previous contour bound gives

\[
\|N_t\|\leq r_B(t)
=2C_B\left[-\log\left(1-\frac{e^{2t}}{R^2}\right)\right],
\qquad C_B=\frac{64}{1521},\quad R=2,
\tag{4}
\]

at \(q=1/8\). For a squeezed vector with linear source, Gaussian integration gives

\[
\left\|e^{\frac12a^\dagger N_ta^\dagger+b_ta^\dagger}|0\rangle\right\|
\leq\det(1-N_t^\dagger N_t)^{-1/4}
\exp\frac{\|b_t\|^2}{2(1-r_B(t))}.
\tag{5}
\]

For completeness, diagonalize the symmetric matrix by a unitary Takagi map. Each scalar mode has a Gaussian integral whose linear exponent is at most \(|b|^2/[2(1-|n|)]\). Multiplication over modes yields (5), first at finite cutoff and then by the established Hilbert–Schmidt convergence. There is no extra target-polarization factor multiplying (3); its vector norm already sums all coordinates.

Combining both chiralities and (1) gives

\[
\|e^{t\sum_iN_i}V_{\rm matter}(p)\|
\leq K_{\rm matter}(t)
\exp[-c_R(t)\alpha'S_X+c_I(t)\alpha'S_Y],
\tag{6}
\]

\[
c_R(t)=\frac12\left(\log\frac3{2q}-\frac{L(z)}{1-r_B(t)}\right),
\qquad
c_I(t)=\frac12\left(\log\frac3{2q}+\frac{L(z)}{1-r_B(t)}\right).
\]

At \(t_0=\log(6/5)\),

\[
r_B(t_0)=0.0375573630089,
\quad c_R(t_0)=1.23855535718,
\quad c_I(t_0)=1.24635129260.
\tag{7}
\]

The ghost Gaussian at this weight has a strict contraction margin, including the PCO position disk already recorded in the oscillator calculation. The finite PCO insertions require weight slack: choose \(0<t<t_0\), normal order the finite insertions, and apply the creation-operator estimate there with slack \(t_0-t\). Their momentum dependence is a polynomial in \(\sqrt{\alpha'}p_i\) of fixed degree. Thus, for some finite degree \(d\),

\[
\|e^{t\sum_iN_i}V(p)\|
\leq K_t(1+\sqrt{\alpha'S})^d
e^{-c_R(t_0)\alpha'S_X+c_I(t_0)\alpha'S_Y}.
\tag{8}
\]

The same bound includes the finite permutation average of PCO prescriptions. Absorb the polynomial by

\[
(1+\sqrt u)^d\leq C_{d,\delta}e^{\delta u},
\qquad \delta=c_R(t_0)/2.
\]

The resulting full NSNS tensor bound is

\[
\boxed{
\|e^{t\sum_iN_i}V(p)\|
\leq\widetilde K_t
e^{-a\alpha'S_X+b\alpha'S_Y},
\quad a=0.619277678594,
\quad b=1.865628971194.
}
\tag{9}
\]

The constants are independent of momenta and of \(\alpha'>0\) after the fixed external normalization factors are separated. In particular, (9) is stronger than compact-momentum uniformity. Its strong-coupling dependence does not come from treating unbounded momenta as a compact set.

## Analytic Sobolev convolution

Here is a precise spacetime consequence of (9). Use unitary Fourier transforms on \(\mathbb R^d\), and let \(s>d/2\), \(r\geq0\). For a component field \(f\), set

\[
\|f\|_{s,r}
=\|\langle p\rangle^s e^{r|p|}\widehat f(p)\|_{L^2(dp)}.
\]

The length used in \(\langle p\rangle=(1+|p|^2)^{1/2}\) is fixed independently of \(\alpha'\). Choose an oscillator weight \(0\leq\omega<t\), and define

\[
\|\Phi\|_{\mathcal Y_{s,r,\omega}}
=\sum_Ae^{\omega N_A}\|\phi_A\|_{s,r}.
\tag{10}
\]

The index \(A\) includes all allowed polarizations and oscillator states. The full auxiliary state partition sum

\[
Z(\eta)=\sum_Ae^{-2\eta N_A}<\infty,
\qquad \eta=t-\omega>0,
\tag{11}
\]

is the explicit product in the preceding note, including matter, native superghosts, \(bc\) ghosts, and the finite zero-mode sector. Level matching and the GSO restriction reduce this sum.

Define the flat bilinear product by

\[
\widehat{\mathcal B(\Phi,\Psi)}_A(p)
=(2\pi)^{-d/2}\sum_{B,C}\int
V_{ABC}(-p,k,p-k)\widehat\phi_B(k)
\widehat\psi_C(p-k)\,dk.
\tag{12}
\]

Dualizing the cubic functional uses the normalized NSNS oscillator BPZ phases and finite ghost zero-mode maps; their fixed norms are included in \(\widetilde K_t\). The estimate is on the constrained auxiliary coefficient space. A BRST cohomology projection with an unproved norm is not added to (12).

Then

\[
\boxed{
\|\mathcal B(\Phi,\Psi)\|_{\mathcal Y_{s,r,\omega}}
\leq C_{d,s}Z(t-\omega)^{1/2}\widetilde K_t
\|\Phi\|_{\mathcal Y_{s,r,\omega}}
\|\Psi\|_{\mathcal Y_{s,r,\omega}}.
}
\tag{13}
\]

One possible explicit choice is

\[
C_{d,s}=2^{s+1}(2\pi)^{-d/2}
\|\langle p\rangle^{-s}\|_{L^2(dp)}<\infty.
\]

To prove it, let \(\mathcal H_t\) be the oscillator Hilbert space with norm \(\|e^{tN}v\|_2\). Contracting the weighted tensor against the two inputs and dropping its nonnegative real-momentum damping gives the pointwise bound

\[
\|\widehat{\mathcal B}(p)\|_{\mathcal H_t}
\leq(2\pi)^{-d/2}\widetilde K_t
\int f(k)g(p-k)\,dk,
\]

where \(f(k)=\|e^{-tN}\widehat\Phi(k)\|_2\) and similarly for \(g\). The inequalities

\[
e^{r|k+q|}\leq e^{r|k|}e^{r|q|},
\qquad
\langle k+q\rangle^s\leq2^s(\langle k\rangle^s+\langle q\rangle^s)
\]

and Young's inequality give the analytic Sobolev product bound. The required \(L^1\) norm is bounded by the displayed \(L^2\) integral because \(s>d/2\). Minkowski's inequality bounds each input envelope norm by (10). Finally, Cauchy–Schwarz over output components gives

\[
\sum_Ae^{\omega N_A}\|\mathcal B_A\|_{s,r}
\leq Z(t-\omega)^{1/2}
\left(\sum_Ae^{2tN_A}\|\mathcal B_A\|_{s,r}^2\right)^{1/2}.
\]

This proves (13), including the exchange of the momentum integral and the full output sum. Dense finite-state, Schwartz inputs extend by continuity. No momentum-conservation delta function has been treated as a Hilbert-space tensor.

The bound has no loss of \(r\), and its constant is uniform as \(\alpha'\to0\) in the stated normalization. Retaining \(e^{-a\alpha'|p|^2}\) also gives any finite number \(m\geq0\) of output derivatives, with factor at most

\[
\sup_p\langle p\rangle^m e^{-a\alpha'|p|^2}
\leq C_{a,m}(1+\alpha'^{-m/2}).
\tag{14}
\]

Similarly the output radius can be increased from \(r\) to \(r+\delta r\), at cost \(\exp[(\delta r)^2/(4a\alpha')]\). Such a fixed-radius gain is not a coupling-uniform estimate. The same-radius algebra property (13) has no such cost.

## Complex momentum slice

Take fixed imaginary shifts \(\eta_1,\eta_2\in\mathbb R^d\) for the two input momenta and \(\eta=\eta_1+\eta_2\) for the output. Equation (9) gives the same theorem for the integral with momentum arguments

\[
(-p-i\eta,\ k+i\eta_1,\ p-k+i\eta_2),
\]

multiplied by

\[
\boxed{\exp\{b\alpha'(|\eta|^2+|\eta_1|^2+|\eta_2|^2)\}.}
\tag{15}
\]

The input norms are taken on their corresponding slices, with real integration variables \(p,k\). This bounds an integral already defined on those slices. Identifying it with a contour deformation requires analytic input functions and decay permitting that deformation. A complex shift of Fourier momentum and a Fourier analytic radius are different notions; they have not been identified here.

If \(\alpha'=hL^2\) and the imaginary shifts have size at most \(AL^{-1}\log(1/h)\), (15) is \(e^{O(h\log^2(1/h))}\). This is the precise flat-space meaning of the logarithmic-window factor in the pause handoff.

## Unstubbed source with two fixed inputs

A stronger source-specific statement is possible without using an inverse stub map. Set \(q=1\), keep the two input oscillator states fixed and massless, and allow only the NSNS output to range over its full Fock space. The fixed polarizations can be any finite linear combination of standard NSNS or RR massless vertex states. Their spacetime profiles and momenta need not be constant.

Put

\[
P=p_0+p_1=-p_\infty,\qquad D=p_0-p_1,
\qquad z=(e^tq/3)^2,
\]

\[
\ell=\log\frac3{2q},\qquad u=-\log(1-z^2),\qquad
v=\log\frac{1+z}{1-z}.
\]

The inverse output coordinate sends the two fixed punctures to \(\xi=\mp3/q\). In each chirality the bosonic output is coherent, with

\[
b_m=\sqrt{\frac{\alpha'}2}
\frac{p_0(-q/3)^m+p_1(q/3)^m}{\sqrt m}.
\tag{16}
\]

Its same-leg squeezing vanishes because the local map is Möbius. Summing even and odd modes, and then both chiralities, gives the exact free-\(X\) output norm

\[
\|e^{tN}V_X\|
=|Z_0|\exp\left[\frac{\alpha'}4
(u|P|^2+v|D|^2)\right],
\quad
Z_0=e^{-\alpha'\ell(3P^2+D^2)/4}.
\tag{17}
\]

Writing \(P=P_X+iP_Y\) and \(D=D_X+iD_Y\), the exponent is exactly

\[
\frac{\alpha'}4\left[
-(3\ell-u)|P_X|^2-(\ell-v)|D_X|^2
+(3\ell+u)|P_Y|^2+(\ell+v)|D_Y|^2
\right].
\tag{18}
\]

At \(q=1\), choose \(t_*=\tfrac12\log(6/5)\), so \(z=2/15\). Since \(S_X=(3|P_X|^2+|D_X|^2)/2\), and similarly for \(S_Y\), this yields

\[
\|e^{t_*N}V_X\|
\leq e^{-0.0686005607567\,\alpha'S_X
+0.3368645473514\,\alpha'S_Y}.
\tag{19}
\]

The matter damping itself survives up to \(t<\tfrac12\log(9/5)\), obtained from \(v<\ell\). The actual choice \(t_*\) also meets the ghost restriction.

For fixed NSNS inputs, the single-output native superghost matrix at \(t_*\) has squared operator norm

\[
\frac{301+\sqrt{86761}}{663}=0.8982687820574<1.
\tag{20}
\]

The radius-\(1/100\) complex PCO disk bounds that squared norm by \(0.96580313117<1\). This number in the pause handoff is a **squared** norm; the norm itself is its square root. The contraction conclusion is unchanged. The finite-rank coefficient calculation is retained in [the kernel script](cubic-superghost-kernel.py); it is not a numerical level truncation.

For two fixed RR inputs the output is still NSNS, the pictures are \((-1/2,-1/2,-1)\), and there is no PCO. The single-output superghost Hilbert–Schmidt bound is \(\sqrt{10}/6<1\). The compact matter spin-field coherent norm is finite at \(t_*\) by the formula in the preceding note. The \(bc\) sector and fixed input matter excitations contribute finite Gaussian or polynomial factors. These conclusions require no estimate of a general Ramond output norm.

Choose an output tensor weight \(0<t<t_*\), leaving slack for the finite insertions. Absorb their finite polynomial in dimensionless momenta with half of the real damping in (19). The complete source vector then obeys

\[
\boxed{
\|e^{tN}J(p_0,p_1)\|_2
\leq K^{\rm src}_t
e^{-a_{\rm src}\alpha'S_X+b_{\rm src}\alpha'S_Y},
\quad
a_{\rm src}=0.0343002803784,
\quad b_{\rm src}=0.371164827730.
}
\tag{21}
\]

For RR inputs the fixed polarizations here are field-strength polarizations. Expressing them through potentials can add a finite momentum polynomial; (21) still holds after allowing its degree in the constant, provided that conversion is a fixed local polynomial. A background-dependent inverse map is not included.

The proof of (13) now applies with finite-dimensional input polarization spaces and the source constants (21). In particular, for any \(0\leq\omega<t<t_*\),

\[
\|J(f,g)\|_{\mathcal Y_{s,r,\omega}}
\leq C_{d,s}Z(t-\omega)^{1/2}K^{\rm src}_t
\|f\|_{H^s_r}\|g\|_{H^s_r},
\tag{22}
\]

with finite polarization sums included in the input norms. The complex-slice version uses (15) with \(b_{\rm src}\). An output inverse-mass factor bounded by one improves both estimates. Thus the massive-level sum and the spacetime convolution are simultaneously controlled for this restricted source, without inverting a stub transformation.

## Remaining physical comparison

The new theorem closes the flat convolution step and gives a source estimate in coordinates with \(q=1\). It does not make a fixed-input cubic estimate into an arbitrary-background estimate. The unrestricted tensor estimate (13) uses \(q=1/8\); transforming a complete theory to that vertex choice also changes the higher vertex, kinetic, and physical source data. The \(q=1\) result (22) avoids that issue only for its specified two-input source. NSNS–RR cross terms have massive RR output and remain outside it.

There is also a concrete horizon obstruction to direct use of the analytic Sobolev norm. A current mode continued to complex Matsubara index \(n\) has Euclidean near-tip behavior \(\rho^n\), and a first-derivative source can behave as \(\rho^{n-1}\). For \(1/2<\operatorname{Re}n<1\), this need not lie in a fixed positive-radius analytic space, or even the integer derivative domain required by a naive local estimate. Small boundary frequency does not bound proper local momentum at the tip. The flat complex-slice estimate does not repair this behavior; a radial regularity or cutoff/resolvent argument is required. The [horizon source cutoff calculation](horizon-source-cutoff.md) supplies such an estimate for a specified scalar quadratic form, with its physical IIB comparison still separate.

Finally, the auxiliary component estimate must be related to the actual constrained IIB current source with its metric/RR mixing, fixed boundary normalization, finite five-form background, and induced local terms. Neither the source norm nor the amplitude theorem proves that comparison. The useful next input is now specifically a curved source/operator estimate, rather than a missing Hagedorn or Fourier-convolution sum in the cubic calculation.

## Reproduction

The constants (7), (9), (19), and (21) are obtained by substitution into their displayed elementary formulas. They were evaluated with `uv run --no-project python` using the standard `math` library. The prior rational superghost script supplies (20) and its PCO-disk estimate. The new arguments use exact coherent sums, Hilbert–Schmidt Gaussian bounds, and Young/Cauchy–Schwarz inequalities; no oscillator cutoff is used to infer convergence.
