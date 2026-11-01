# Large-spin thermal continuation

## Result

There is a constructive way to overcome the \(2^J\) causal-integration cost for an exact fixed-twist family. If its thermal coefficients are Mellin moments of a suitably bounded measure supported on \([1,\infty)\), the even-spin sum has an explicit rational-kernel representation holomorphic throughout \(\operatorname{Re}u>0\). Its apparent radius \(1/2\) then reflects imaginary-axis singularities, rather than an obstruction at the retarded bounce \(u=(1+i)/2\).

The theorem below is proved for that specified coefficient class. The four-dimensional scalar thermal inversion formula naturally produces this Mellin structure when a fixed-twist residue can be extracted with adequate bounds. Its contour derivation also applies to the Euclidean current trace under the same angular analyticity and growth hypotheses. Thus a new spinning inversion kernel is unnecessary for this channel. The planar local-trace hypotheses, controlled residues, and convergence of the complete family sum remain unproved for the target finite-coupling response.

## Inversion input

The thermal inversion formula uses scalar external operators and a polynomial-growth assumption in its Lorentzian angular variable. Its physical even-spin interpolation can be chosen by replacing the signature factor \(1+(-1)^J\) by \(2\). In \(d=4\), its kernel simplifies to

\[
F_J(w)=\frac{w^{J+2}}{1-w^2},\qquad K_J=\frac1{4\pi}.
\]

At fixed \(h=(\Delta-J)/2\), the formula therefore becomes

\[
\mathcal A(h,J)=\frac1{2\pi}
\int_0^1\frac{d\bar z}{\bar z}\,\bar z^{\Delta_\phi-h}
\int_1^{1/\bar z}\frac{dv}{v}\,
v^{\Delta_\phi-h-J}\left(1-\frac{\bar z}{v}\right)
\operatorname{Disc}g(v,\bar z),
\tag{1}
\]

above the low-spin arc threshold. The source's large-spin analysis leaves contributions from \(v>2\) undetermined, schematically of order \(2^{-J}\). Its leading identity-induced coefficients need not be exponentially suppressed: for a scalar of dimension three in four dimensions, \(a_{[\phi\phi]_{0,J}}\sim J^2\). These are scalar statements, not current thermal data. See equations (3.16)–(3.17), (6.11), and (6.21), and Sections 3.4–3.5 of [The Conformal Bootstrap at Finite Temperature, arXiv:1802.10266v2](https://arxiv.org/html/1802.10266v2).

The simplification (1) follows directly by substituting \(\nu=1\) into the hypergeometric kernel: \({}_2F_1(J+2,1;J+2;w^2)=(1-w^2)^{-1}\). At fixed \(h\), all complex-spin dependence inside the integral is \(v^{-J}\). Since \(v\) is positive, its modulus is independent of \(\operatorname{Im}J\). An absolutely controlled integral supplies a canonical interpolation with bounded vertical growth. Analyticity in spin alone would not provide this bound.

If the discontinuity has a controlled small-\(\bar z\) expansion

\[
\operatorname{Disc}g(v,\bar z)=\sum_p D_p(v)\bar z^p,
\]

then the residue at the fixed pole \(h=\sigma/2\) yields coefficients of the form

\[
a_J=\int_1^\infty f_\sigma(v)v^{-J}\,dv,
\tag{2}
\]

where, in the conventions of (1),

\[
f_\sigma(v)=\frac1\pi v^{\Delta_\phi-\sigma/2-1}
\left[D_{\sigma/2-\Delta_\phi}(v)
-v^{-1}D_{\sigma/2-\Delta_\phi-1}(v)\right].
\tag{3}
\]

The factor two from converting a residue in \(h\) to a residue in \(\Delta\) is included. Equations (2)–(3) are conditional on justified residue extraction and continuation of the upper integration limit in (1). Logarithmic small-\(\bar z\) terms and moving anomalous-dimension poles need additional treatment. Endpoint distributions at \(v=1\) may also replace the ordinary density in (3).

## Fixed-twist theorem

Fix a real effective twist \(\sigma>4\) and an even integer \(J_*\geq0\). Let \(\mu\) be a complex Borel measure on \([1,\infty)\) satisfying

\[
M_*:=\int_1^\infty v^{-J_*}\,d|\mu|(v)<\infty,
\qquad
a_J=\int_1^\infty v^{-J}\,d\mu(v)
\quad(J\geq J_*,\ J\text{ even}).
\tag{4}
\]

Within this fixed-twist family only finitely many omitted spins remain, and they can be added separately. Across the complete spectrum those spin values can contain infinitely many dimensions, whose sum requires a separate bound. Define, for small positive \(u\),

\[
H_\sigma(u)=\sum_{\substack{J\geq J_*\\J\text{ even}}}
a_J W_{J+\sigma,J}u^{J+\sigma-3},
\tag{5}
\]

with the exact harmonic weight from [causal integration](causal-integration.md):

\[
W_{J+\sigma,J}
=2(-1)^{J/2}\sin\pi\left(\frac\sigma2-3\right)
\pi 2^{J+\sigma-3}(J+1)
\frac{\Gamma(J+\sigma/2-1)\Gamma(\sigma/2-2)}
{\Gamma(J+\sigma-2)}.
\tag{6}
\]

Then (5) has a holomorphic continuation to the full right half-plane. Put

\[
a=\frac\sigma2-1>1,\qquad
K_\sigma=\frac{\pi2^{\sigma-1}}{\sigma-4}
\sin\pi\left(\frac\sigma2-3\right)
\]

and

\[
S_{J_*}(X)=
(-1)^{J_*/2}X^{J_*}
\frac{(J_*+1)+(J_*-1)X^2}{(1+X^2)^2}.
\tag{7}
\]

The continuation is

\[
\boxed{
H_\sigma(u)=K_\sigma u^{\sigma-3}
\int_1^\infty d\mu(v)
\int_0^1 dx\,x^{a-1}(1-x)^{a-1}
S_{J_*}\left(\frac{2ux}{v}\right),
\quad\operatorname{Re}u>0.}
\tag{8}
\]

The power of \(u\) uses the logarithm real on the positive axis.

### Proof

The beta integral gives

\[
\frac{\Gamma(J+a)}{\Gamma(J+2a)}
=\frac1{\Gamma(a)}\int_0^1x^{J+a-1}(1-x)^{a-1}\,dx.
\]

For \(|X|<1\), direct differentiation of a geometric series gives

\[
\sum_{\substack{J\geq J_*\\J\text{ even}}}
(J+1)(-1)^{J/2}X^J=S_{J_*}(X).
\]

Substitute these identities and (4) into (5). For \(|u|<1/2\), the resulting absolute geometric bound and \(M_*<\infty\) justify both interchanges. The constant reduces using \(\Gamma(a-1)/\Gamma(a)=1/(a-1)\), yielding (8).

For any compact \(K\subset\{\operatorname{Re}u>0\}\), the denominator \(1+4u^2x^2/v^2\) is bounded away from zero uniformly in \(u\in K\), \(x\in[0,1]\), and \(v\geq1\). Indeed, \(x/v\in[0,1]\), and a zero would require purely imaginary \(u\). Consequently,

\[
\left|S_{J_*}(2ux/v)\right|
\leq C_{K,J_*}x^{J_*}v^{-J_*}.
\]

The right side is integrable against the beta weight and \(d|\mu|\). The same compact domination applies to local holomorphic derivatives, or equivalently Morera's theorem applies after exchanging contour and parameter integrals. This proves holomorphy and agreement with the original germ.

The possible singular locations of the kernel are \(u=\pm iv/(2x)\), hence on the imaginary axis with modulus at least \(1/2\). This identifies why the original spin series can have radius \(1/2\) while the function remains regular throughout the right half-plane.

### Low-spin and endpoint condition

If a density grows at most as \(|f_\sigma(v)|\leq C v^b\) at infinity and is locally integrable, choosing an even \(J_*>b+1\) makes (4) hold. The discarded finite sum is holomorphic for \(\operatorname{Re}u>0\). No large-spin arc assumption is needed for those omitted coefficients: their actual finite values can be supplied separately.

The measure theorem by itself gives bounded \(a_J\) at large positive \(J\); polynomially growing coefficients require an extension. It extends directly to

\[
a_J=\int_1^\infty v^{-J}\,d\mu(v)
+\sum_{k=0}^{m}c_k(J)_k,
\tag{9}
\]

where \((J)_k\) is the rising factorial. Represent the polynomial term by the endpoint distribution \(c_k\delta^{(k)}(v-1)\): acting on \(v^{-J}\) gives exactly \(c_k(J)_k\). Add to (8) the same finite endpoint derivatives of its \(v\)-dependent kernel. On compact subsets of the right half-plane those derivatives are bounded, and only increase the order of the imaginary-axis kernel poles. Equality with the series follows by differentiating a uniformly convergent geometric series for \(|u|<1/2\). This proves the extension for every polynomial sequence, rather than merely asserting a formal regularization.

Arbitrary finite-part endpoint distributions are not covered by (9). Identifying such a regulated representation with a physical family requires its own justification. At \(\sigma\leq4\), the causal block has lightcone endpoint terms and is outside the theorem.

For even \(\sigma>4\), the nonlogarithmic scalar interior weight (6) vanishes. This is consistent with (8), whose constant vanishes. One must not remove this sine factor before estimating a planar double-trace tower. Logarithmic blocks involve derivatives in \(\sigma\) and need locally uniform parameter control before differentiating (8).

## Current projection

The [conserved-current tensor calculation](current-tensor.md) expresses the integrated coefficient in terms of two \(U_J\)-normalized thermal tensor coefficients \(A_J,C_J\). For \(\Delta=J+\sigma\), the coefficient multiplying \(W_{\Delta,J}\) is

\[
\frac43A_J+\frac23C_J
+\frac{6-\sigma}{3(J+\sigma-3)}(A_J+C_J).
\tag{10}
\]

If each sequence in (10) has a representation satisfying (4), or its polynomial extension (9), the denominator term can be treated by inserting

\[
\frac1{J+\sigma-3}=\int_0^1y^{J+\sigma-4}\,dy.
\]

The extra integral merely replaces \(X\) by \(yX\) and multiplies the measure by an integrable positive power of \(y\). It preserves the right-half-plane continuation and compact domination. Thus the conserved-current projection itself does not defeat the fixed-twist mechanism. There is, however, a simpler route that avoids inverting these two tensor coefficients separately.

### Trace reduction

Define the Euclidean trace

\[
g_{\mathrm{tr}}(\tau,\mathbf x)
=\delta^{\mu\nu}\langle j_\mu(\tau,\mathbf x)j_\nu(0)\rangle_\beta.
\]

In the homogeneous isotropic state, translational descendants have vanishing one-point functions. Contracting both external current indices leaves a scalar function of the separation and the thermal unit vector. The contribution of a rank-\(J\) symmetric traceless exchanged primary is therefore the unique scalar harmonic

\[
g_{\mathrm{tr}}(r,\eta)
=\sum_{\Delta,J}T_{\Delta,J}\,r^{\Delta-6}U_J(\eta).
\tag{T1}
\]

The trace coefficients need not be positive. In the parity-preserving state here, other tensor representations have no one-point tensor built from the thermal vector and metric. Identical-current exchange and spatial rotational invariance give even \(J\), \(g_{\mathrm{tr}}(z,\bar z)=g_{\mathrm{tr}}(-z,-\bar z)\), and symmetry under \(z\leftrightarrow\bar z\).

The Ward calculation in [current-tensor.md](current-tensor.md) gives, term by term,

\[
\frac{T_{\Delta,J}}3
=\frac{(3\Delta+J-6)A_{\Delta,J}+(\Delta+J)C_{\Delta,J}}
{3(\Delta-3)}.
\tag{T2}
\]

Thus the zero-momentum spatial-current retarded coefficient is \(T_{\Delta,J}W_{\Delta,J}/3\). The full-response interpretation follows independently: at nonzero positive time, the spatial integral of the same-generator density commutator is \(\langle[Q^T,j_0^T]\rangle=0\), while isotropy equates the three spatial components. The temporal Wick-rotation sign in the trace is then irrelevant, and

\[
R_{11}(u,\mathbf k=0)=\frac13R_{\mathrm{tr}}(u,\mathbf k=0),
\qquad u>0,
\tag{T3}
\]

apart from contact terms at \(u=0\). The normalized vacuum trace is \(2r^{-6}\), which reproduces the previously derived current vacuum coefficient through (T3).

### Inversion of the trace

The adaptation is a derivation here, not a claimed spinning-correlator theorem in the cited scalar paper. Its Euclidean inversion is simply angular Gegenbauer orthogonality followed by a radial Mellin transform. Applying these operations to (T1) extracts \(T_{\Delta,J}\) with \(\Delta_\phi=3\). No external-scalar Casimir equation or scalar-primary transformation law enters that step.

The angular contour deformation then uses only the two reflection symmetries above, holomorphy away from its specified real cuts, and a polynomial bound at large and small \(w\). If those hold for \(g_{\mathrm{tr}}\), the same kernel (1) is valid with \(g\) replaced by \(g_{\mathrm{tr}}\), and residues give \(T_{\Delta,J}\). The fixed-twist theorem applies to these coefficients directly, followed by division by three. Low-spin arcs must still be retained.

The auxiliary quantization used to motivate angular analyticity introduces no intrinsic obstruction from the trace's lack of positivity. Wick rotation of a spatial coordinate expresses the trace as a finite signed sum of two-point matrix elements of Hermitian current components, with fixed Wick-rotation phases. Each component obeys the same Cauchy–Schwarz estimate; the triangle inequality bounds their trace. A subsequent [causal screening argument](thermal-angular.md) establishes the needed spectral support on the finite-\(N\) current sector and gives a displaced-contour angular inversion at sufficiently high spin. The unresolved issue for this research target is transferring the local bounds through the planar limit, together with the subsequent residue and family sums.

There is also an order-of-limits gap specific to this problem. The physical inputs assume existence and local uniformity of the spatially integrated planar correlator on the physical strip. They do not separately assume a locally controlled planar trace before spatial integration, nor bounds on that trace in the auxiliary angular continuation domain. Using trace inversion therefore requires establishing that local planar object and its angular bounds, or a controlled finite-\(N\) inversion whose limit supplies the same data. This requirement replaces the earlier proposed need for a separate spinning inversion kernel.

## Exponentially small remainder

The split at \(v=2\) in (4) gives a precise version of the out-of-OPE estimate. For even \(J\geq J_*\),

\[
|a_J^{>}|
=\left|\int_2^\infty v^{-J}d\mu(v)\right|
\leq 2^{-(J-J_*)}\int_2^\infty v^{-J_*}d|\mu|(v).
\tag{11}
\]

Multiplying by the integration weight \(I_{J+\sigma,J}\sim\mathrm{const}\,2^J J^{(4-\sigma)/2}\) cancels this exponential suppression. The remainder series therefore converges absolutely for \(|u|<1\). Its kernel singularities in (8) begin at \(|u|=1\) on the imaginary axis. The finite-interval piece \(1\leq v<2\) is exactly resummed by (8), so neither part requires extrapolating an inverse-spin asymptotic series.

More generally, a rigorously controlled coefficient error \(|\delta a_J|\leq C(J+1)^p2^{-J}\) suffices for the same fixed-family disk. A statement that an error is merely exponentially small, without its rate, is insufficient: an error of rate \(e^{-\kappa J}\) gives only the root-test radius \(e^\kappa/2\).

For an infinite set of twists, a possible sufficient majorant is a common polynomial exponent \(p\), a gap \(\sigma\geq4+\delta\), and bounds \(|\delta a_{\sigma,J}|\leq A_\sigma(J+1)^p2^{-J}\) with \(\sum_\sigma A_\sigma r^\sigma<\infty\). The estimate in the causal-integration note then proves normal convergence on smaller disks \(|u|<r<1\). No such complete current-family bound is presently established here.

## Cusp-growth test

For a trajectory \(\Delta=J+\sigma(J)\), with \(\sigma(J)=A_\lambda\log J+O_\lambda(1)\) at fixed finite \(\lambda\), the gamma formula in the causal-integration note gives

\[
\log I_{J+\sigma(J),J}
=J\log2-\frac{A_\lambda}{2}(\log J)^2
+\frac{A_\lambda}{2}\log J\log\log J
+O_\lambda(\log J).
\tag{12}
\]

Here \(A_\lambda>0\). This follows by using \(\Gamma(J+a)/\Gamma(J+b)=J^{a-b}[1+O((\log J)^2/J)]\) and then Stirling's formula for \(\Gamma(\sigma/2-2)\). Logarithmic large-spin anomalous dimensions in the single-trace gauge-theory sector are discussed in [Alday–Maldacena, Comments on operators with large spin](https://arxiv.org/abs/0708.0672). Equation (12) is our consequence for the causal weight, not a statement about a thermal one-point coefficient.

## Numerical check

A 50-digit \(\texttt{mpmath}\) calculation compared (8) against 151 terms of (5), with \(\sigma=11/2\), \(u=0.2+0.1i\), and \(\mu=\delta_1-0.4\delta_{2.3}\). For \(J_*=0\) and \(J_*=4\), relative errors were below \(8.4\times10^{-51}\). The kernel integral also evaluated finitely at \(u=(1+i)/2\), outside the original series disk. This checks the constants and low-spin subtraction formula; the argument above establishes holomorphy and no SYM coefficients were used.

The cusp term suppresses the weight faster than any inverse power but slower than an exponential in \(J\). At every fixed finite \(\lambda\), its exponential rate remains \(2^J\). It therefore does not by itself improve the absolute-convergence radius beyond \(1/2\). Reaching \(r_0>1/\sqrt2\) through an absolute estimate would need coefficient suppression \(e^{-\kappa J}\) with \(\kappa>\log(2r_0)\), or a resummation mechanism. The fixed-twist theorem does not cover this moving-twist case.

## Remaining dynamic step

The result sharpens the research target. It is no longer necessary to demand exponentially small coefficients for every high-spin family. An exact Mellin representation, including the remainder beyond its inverse-spin expansion, can move the apparent disk obstruction entirely to the imaginary axis.

Applying this to the proposition still requires a controlled planar local trace with the angular analyticity and growth needed for inversion, control of moving trajectories and lightcone distributions, and locally uniform convergence when all families are assembled. Finite \(\lambda\) by itself supplies none of those estimates. The initial assumptions for the integrated physical-strip response do not include these local or angular bounds. These are concrete dynamical inputs to pursue, not a refutation of the requested common continuation.
