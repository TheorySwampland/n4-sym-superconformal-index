# Retarded criterion for the common bounce neighborhood

The proposition in [the problem statement](../input/116-planar-n4-current-bounce-holomorphy.md) follows from a common domain of holomorphy for the exact planar zero-momentum retarded germ. A sufficient condition is convergence of its dimension-ordered thermal OPE at one real time beyond \(1/\sqrt{2}\), with a margin independent of coupling. Neither the supplied fixed-momentum analysis nor the finite-central-charge local-scalar theorem proves that condition for the specified current. The SYM proposition therefore remains undecided by this route.

The criterion and proof below are a derivation for this research unit. They are conditional on the explicitly stated real-time boundary and OPE hypotheses, and remain subject to later independent review.

## Retarded germ and boundary identity

Set \(\beta=1\), retain the problem's normalization, and write \(C_\lambda(z)\) for the planar two-sided Wightman response. Define the positive-time retarded germ by

\[
R_\lambda(u)=-i\int_{\mathbb R^3}d^3x\,
\langle[j_1(u,\mathbf x),j_1(0,\mathbf0)]\rangle_{\lambda},
\qquad u>0.
\]

Here the expression denotes the boundary distribution obtained after the problem's thermodynamic, spatial-integral, and planar limits; it does not interchange those limits. The usual retarded distribution is \(\theta(u)R_\lambda(u)\). Any holomorphic continuation in this note continues the positive-time germ with the step function omitted.

An additional boundary hypothesis is necessary: the two strip-edge boundary distributions exist in the region under consideration, obey KMS, and satisfy

\[
C_\lambda(x+i/2-i0)-C_\lambda(x-i/2+i0)
=iR_\lambda(x),\qquad x>0.
\tag{1}
\]

The first boundary value is the spatial integral of \(\langle j_1(x)j_1(0)\rangle\); the second is that of \(\langle j_1(0)j_1(x)\rangle\). Thus (1) fixes the sign without a Fourier convention ambiguity. The boundary values must have the usual distributional, locally polynomial growth needed for analytic gluing. Holomorphy on the open strip alone, as an abstract assumption about a function, does not include this boundary regularity.

These conventions agree with the definitions and commutator discontinuity in [OPE = QNM, section 2](../input/arxiv-2607.24909v1/source/draft.tex), source lines 272–301, equations labelled `GRdisc`, `discdef`, and `GRGE`. The application here is to the exact planar current, whereas the paper's displayed general derivation starts with a scalar.

## Common domain criterion

Suppose there are \(\lambda_0<\infty\) and \(R>1/\sqrt2\) such that, for each finite \(\lambda\geq\lambda_0\), the positive-time germ satisfying (1) has a holomorphic continuation to

\[
D_R=\{u\in\mathbb C:\operatorname{Re}u>0,\ |u|<R\}.
\tag{2}
\]

Choose

\[
0<\epsilon\leq\frac18,
\qquad \frac1{\sqrt2}+\epsilon<R.
\tag{3}
\]

Then \(C_\lambda\) extends holomorphically to the problem's \(\Omega_\epsilon\), for every finite \(\lambda\geq\lambda_0\). No bound uniform in \(\lambda\) is required on \(R_\lambda\) or on the resulting extension.

To prove this, first set \(F_\lambda=C_\lambda\) on \(S\). On the part of the attached tube with \(\operatorname{Im}z>1/2\), set

\[
F_\lambda(z)=C_\lambda(z-i)+iR_\lambda(z-i/2).
\tag{4}
\]

Both terms are holomorphic there. Indeed,

\[
\frac12<\operatorname{Im}z<1+\epsilon<\frac32
\quad\Longrightarrow\quad z-i\in S.
\]

For \(u=z-i/2\), the tube geometry gives

\[
\operatorname{Re}u>\frac12-\epsilon>0,
\qquad |u|<\frac1{\sqrt2}+\epsilon<R.
\tag{5}
\]

The second inequality follows because the upper part of the segment, after translation by \(-i/2\), is \(\{1/2+iv:0\leq v\leq1/2\}\); its maximum modulus is \(1/\sqrt2\). The top semicircle adds less than \(\epsilon\). The rest of the attached tube below \(\operatorname{Im}z=1/2\) already lies in \(S\).

At \(z=x+i/2\), the upper boundary of (4) equals

\[
C_\lambda(x-i/2+i0)+iR_\lambda(x),
\]

which is the lower boundary of \(C_\lambda(z)\) by (1). The distributional edge-of-the-wedge theorem in one complex variable glues the two holomorphic functions across the interval. Equivalently, after taking enough local primitives to make the boundary values continuous, Morera gluing applies, and differentiation recovers the desired holomorphic function. This proves existence; the identity theorem gives uniqueness on \(\Omega_\epsilon\).

The Wightman bounce \(z_b=1/2+i\) maps to

\[
u_b=z_b-i/2=\frac{1+i}{2}.
\tag{6}
\]

Consequently, on any continuation where (4) holds, a genuine singularity of \(R_\lambda\) at \(u_b\) cannot be canceled by its other term: \(C_\lambda(z_b-i)=C_\lambda(1/2)\) is evaluated strictly inside the physical strip. The same observation applies to nearby singularities approaching \(u_b\). This provides a way to transfer an exact retarded obstruction to the stated Wightman proposition.

## OPE sufficient condition

The current has \(\Delta_j=3\) in \(d=4\). Spatial integration therefore suggests the fixed-momentum scaling form

\[
H_\lambda(u):=u^3R_\lambda(u)
=b_{0,\lambda}+\sum_{\Delta>0}b_{\Delta,\lambda}u^\Delta.
\tag{7}
\]

For this sufficient condition, assume the following about the **exact planar integrated retarded germ**:

* The exponents in (7) are real and nonnegative, with locally finite support, and the sum is ordered by increasing exponent after grouping equal exponents.
* The series agrees with the actual positive-time retarded distribution throughout \(0<u<r_0\), and the strip-edge boundary values satisfy (1) there. Since the convergent series produces an analytic function on this interval, this identifies the required germ.
* At the same real \(r_0>1/\sqrt2\) for every sufficiently large finite coupling, the dimension-ordered series converges. Its partial-sum bound may depend arbitrarily on coupling.

This form does not automatically cover expansions with powers of \(\log u\). If those are present, corresponding convergence and derivative estimates must be supplied; deleting them would change the hypothesis.

Define

\[
A_\lambda(L)=\sum_{0<\Delta\leq L}b_{\Delta,\lambda}r_0^\Delta,
\qquad M_\lambda=\sup_L|A_\lambda(L)|<\infty.
\tag{8}
\]

On \(D_{r_0}\), choose the logarithm with \(-\pi/2<\arg u<\pi/2\), and put

\[
w=\log(r_0/u),\qquad
\alpha=\operatorname{Re}w=\log(r_0/|u|)>0.
\]

Abel summation gives

\[
\sum_{0<\Delta\leq L}b_{\Delta,\lambda}u^\Delta
=A_\lambda(L)e^{-wL}
+w\int_0^L A_\lambda(x)e^{-wx}\,dx.
\tag{9}
\]

Taking \(L\to\infty\) yields the holomorphic function

\[
H_\lambda(u)-b_{0,\lambda}
=w\int_0^\infty A_\lambda(x)e^{-wx}\,dx,
\qquad
|H_\lambda(u)-b_{0,\lambda}|
\leq M_\lambda\frac{|w|}{\alpha}.
\tag{10}
\]

The integral converges normally on compact subsets of \(D_{r_0}\). More explicitly, the remainder after the cutoff \(L\) obeys

\[
\left|H_\lambda(u)-b_{0,\lambda}
-\sum_{0<\Delta\leq L}b_{\Delta,\lambda}u^\Delta\right|
\leq M_\lambda e^{-\alpha L}
\left(1+\frac{|w|}{\alpha}\right).
\tag{11}
\]

Since \(u=0\) is outside \(D_{r_0}\), multiplying by \(u^{-3}\) preserves holomorphy there. The common domain criterion applies with \(R=r_0\).

In particular, a proof of these hypotheses at

\[
r_0=\frac78
\]

would establish the entire allowed width \(\epsilon=1/8\), because

\[
\frac1{\sqrt2}+\frac18
\simeq0.832107<0.875=\frac78.
\tag{12}
\]

The Abel-summation mechanism is the one used for the local scalar thermal OPE in [Fate of Bouncing Singularities at Finite \(G_N\), section 2](../input/arxiv-2609.31309v1/source/main.tex), source lines 309–357, equations labelled `eq:abel-finite`, `eq:abel`, and `eq:abel-error`. Applying it to (7) is valid once the stated hypotheses hold. The source does not establish those hypotheses for the planar current.

## Spatial integration gap

The local-scalar theorem starts at zero spatial separation with a Euclidean series that converges for real separation \(0<r<\beta\). It does not directly control an integral over all spatial separations. The required tensor derivation is now supplied in [the conserved-current projection](current-tensor.md): the complete zero-momentum spatial-current retarded germ is one third of the retarded Euclidean trace. This gives a scalar harmonic expansion for inversion, conditional on its angular analyticity and growth assumptions. It does not provide the missing planar limit or sum-integral bounds.

Microcausality offers a useful change of observable: on the real positive-time axis the commutator vanishes for \(|\mathbf x|>u\), so the retarded spatial integral is restricted to the causal ball. This is the representation in [OPE = QNM](../input/arxiv-2607.24909v1/source/draft.tex), source lines 291–340. It still requires control of the lightcone boundary \(|\mathbf x|=u\), including distributional terms, in order to interchange the OPE sum, the discontinuity, and the spatial integral. The spin-dependent angular factors and their sum also have to be controlled. Convergence of the local Euclidean series at \(\mathbf x=0\) proves none of these interchanges.

[Causal integration and the high spin convergence cost](causal-integration.md) computes this issue explicitly: a dimension-three scalar harmonic has an integration weight with exponential rate approaching \(2^\Delta\) when angular degree approaches dimension. It gives an absolute weighted criterion for an ordinarily integrable sector and distinguishes the required current tensor projection and resonance terms. This prevents a direct inference from the local Euclidean radius \(\beta\) to the integrated radius greater than \(\beta/\sqrt2\). A disk-radius obstruction can lie on the imaginary axis, so failure of that sufficient criterion still leaves the requested corridor continuation possible.

The fixed-momentum paper derives coefficients \(b_{\widehat\Delta,k}\) from the local OPE and says that a finite convergence radius is generally expected; source line 340 does not give a coupling-independent lower bound on that radius. At \(k=0\), source line 342 notes that the transformation loses the spin information needed to invert the map. Its classical R-current example has retarded convergence radius \(1/\sqrt2\) in the present units, exactly at the radius that must be exceeded in the sufficient condition above; see source lines 701–727 and equation labels `Rcurrent-OPE1`, `Rcurrent-OPE2`.

Spatial integration can alter the singularity structure even in an exactly known example. The paper's two-dimensional example starts from a local meromorphic two-sided correlator, then explains how spatial poles cross the integration contour when time leaves the physical strip; see source lines 382–410. Thus local continuation cannot simply be integrated along the original real spatial contour after the continuation.

## Planar limit gap

For the local scalar, the finite-central-charge theorem bounds the continued OPE using

\[
M_{N,r_0}=\sup_L\left|
\sum_{0<\Delta\leq L}a_{\Delta,N}(r_0/\beta)^\Delta
\right|.
\tag{13}
\]

Convergence makes this finite for each fixed \(N\). Passing to a planar continuation by a normal-family argument would require suitable bounds uniform in \(N\) on compact subsets of the extended domain. The physical-input assumption in the problem supplies locally uniform convergence only on \(S\). It supplies no bound on (13).

Spectral positivity does not turn (13) into a positive sum. Thermal OPE coefficients contain a vacuum OPE coefficient multiplied by a thermal one-point function and can have either sign. The usual KMS estimate controls the complete correlator, whereas (13) controls a dimension projection of its OPE. The source explicitly distinguishes these quantities: [Fate of Bouncing Singularities at Finite \(G_N\)](../input/arxiv-2609.31309v1/source/main.tex), source lines 193–216 and 349–362. It also explains that the classical limit can have a regular physical-sheet correlator while its dimension-ordered OPE fails beyond the bounce radius; source lines 224–239 and 412.

A simple mathematical example shows why a bound on the complete function cannot by itself bound its dimension-ordered partial sums. Fix \(a>0\) and a branch of \(\log r\), and let

\[
H_N(r)=1+N\bigl(r^a-r^{a+N^{-2}}\bigr).
\tag{14}
\]

On each compact subset of that punctured branch, \(H_N\to1\) locally uniformly, since

\[
N r^a\left(1-e^{N^{-2}\log r}\right)
=-\frac{r^a\log r}{N}+O(N^{-3}).
\]

Nevertheless, at any fixed \(r_0>0\), the dimension-ordered partial sum just after exponent \(a\), before exponent \(a+N^{-2}\), contains \(Nr_0^a\). It diverges with \(N\). On \(0<r<1\), the complete \(H_N\) is also positive. This is an illustration about signed generalized-power expansions; it is neither a CFT correlator nor a spectral-positive counterexample to the physical proposition.

The alternative Hilbert-space estimate in the finite-central-charge paper makes the same obstruction explicit. It writes the OPE as an overlap of an insertion state and a thermal exterior state, giving

\[
|H(\tau)-1|\leq\sqrt{(F-1)(X-1)},
\qquad
F=\|\Psi_{r_0}\|^2,
\quad X=\|u(r)\|^2.
\tag{15}
\]

The insertion norm \(X\) is a vacuum four-point function. The thermal norm is instead

\[
F=e^{\mathcal A}\frac{Z[\mathcal M_{r_0}]}{Z[M]^2},
\tag{16}
\]

a ratio on a manifold made by gluing two thermal exteriors. The source expects \(\log F\) to grow like the heat capacity, hence like \(N^2\) in holographic examples; this growth estimate is heuristic, while the dependence on the thermal norm is part of the bound. See source lines 246–259, equations labelled `eq:intro-bound` and `eq:intro-F`, and the discussion at lines 469 and 522. Vacuum normalization of \(j_1\) does not normalize this thermal exterior state. Thus (15) provides no established planar uniform bound. Even a local-current adaptation with an \(N\)-uniform estimate would still need the spatial-integration and boundary arguments above.

## Limitation of QNM reconstruction

The QNM representation in [OPE = QNM](../input/arxiv-2607.24909v1/source/draft.tex), source lines 358–372, assumes meromorphy with a complete pole sum. Its large-overtone discussion then assumes an asymptotic line of poles and obtains the associated wedge and bounce locations; see source lines 733–779. Those are conditional asymptotic tools, not a determination of the exact finite-coupling current spectrum.

[Analytic thermal bootstrap in momentum space](../input/arxiv-2607.24919v1/source/sections/Section_4.tex) likewise assumes a meromorphic retarded response in its first subsection, imposes asymptotic QNM data at source lines 307–335, and discusses unknown branch-cut discontinuities at lines 488–547. Its R-current application at lines 552 onward uses the classical digamma benchmark. It does not prove convergence of the exact finite-coupling OPE at \(r_0=7/8\), nor a common extension domain by another argument.

The most direct next target for this route is a bound on the exact integrated retarded OPE after summing the complete finite-coupling spectrum, or an exact retarded representation with controlled continuation through \(u_b=(1+i)/2\). Finite-order coefficients and low-lying QNMs do not supply that bound.
