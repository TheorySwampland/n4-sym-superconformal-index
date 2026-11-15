# The finite prescription of the Schur trace

The regulator dependence of the relative diffuse Gaussian can be isolated and bounded. For a fixed Schur operator \(B\) of order minus two on a surface, every term \(\operatorname{Tr}B^m\), \(m\ge2\), is an ordinary convergent trace. Only its linear trace needs a finite prescription.

The actual chiral matter and ghost principal symbols have zero angular residue **pointwise**. Their heat finite traces consequently agree exactly under changes between conformal Laplace-type weights. A fixed local point-splitting prescription can retain a finite angular term, but its exterior-operator norm is \(O_L(n)\). The resulting multiplicative correction, and its inverse, have odd coefficient norm at most \(A_L^n\).

This comparison keeps the normalized covariance, the smooth antighost constraint, and every finite zero-mode factor fixed. It does not replace a change of covariance or a change of integration cycle by a local counterterm.

## The operator being compared

Use the same capped matter Schur operators as in [the diffuse matter estimate](string-diffuse-gaussian.md), with the mixed contact already combined with its seagull according to [the nonchiral calculation](string-nonchiral-matter-schur.md). Use the actual constrained ghost Schur operator of [the diffuse ghost calculation](string-diffuse-ghost.md). Their relative logarithms have the form

\[
\log Z_{\rm rel}
=\sum_\nu c_\nu
\left[
\tau_\nu(B_\nu)
+\sum_{m=2}^{\infty}
\frac{(-1)^{m+1}}m\operatorname{Tr}_{\rm ws}B_\nu^m
\right],
\tag{1}
\]

with a fixed number of Gaussian determinant/Pfaffian powers \(c_\nu\). All coefficients lie in the finite odd exterior algebra, represented by creation operators. The trace in (1) is over worldsheet modes and the fixed physical field multiplicities; it is not a trace over the \(2^R\)-dimensional exterior algebra.

At fixed odd scaling, the preceding notes give

\[
\|B_\nu\|\le C_L\epsilon^2,\qquad
\|B_\nu\|_{2,c}^2+\|B_\nu\|_{2,r}^2\le C_Ln\epsilon^4,
\qquad R=O(n).
\tag{2}
\]

The order-minus-two principal symbols, in an oriented orthonormal conformal frame, are finite combinations of

\[
b_{-2}(x,\xi)
=|\xi|^{-2}
\sum_{m\in\{2,4\}}a_m(x)e^{im\theta}
\tag{3}
\]

for one chirality, and the conjugate angular modes for the other. The fixed phase and numerical conventions do not matter below. In the matter case the coefficients are the two local bilinears obtained from \(M_\chi[E,M_\chi]\). In the ghost case they arise from the corresponding odd commutator in its Schur operator. Each has the estimate

\[
\|a_m(x)\|_{\rm op}
\le C_L\epsilon^2,\qquad
\operatorname{supp}a_m\subset\mathrm{core},
\qquad
\operatorname{Area}(\mathrm{core})\le C_Ln.
\tag{4}
\]

The bound uses

\[
\left\|\sum_\alpha\eta^\alpha f_\alpha(x)\right\|_{\rm op}
=\left(\sum_\alpha|f_\alpha(x)|^2\right)^{1/2}
\]

and its fixed-order derivative version. It does not sum separate coefficient supremum norms. Smooth projector corrections do not change (3); their ordinary finite-rank or smoothing traces remain part of the same \(B_\nu\).

In particular the operator-valued residue density vanishes:

\[
\boxed{
\operatorname{res}_x(B)
=\frac1{(2\pi)^2}\int_{|\xi|=1}b_{-2}(x,\xi)\,dS_\xi
=0.}
\tag{5}
\]

No cancellation between matter and ghost central charges is needed for (5).

## Heat-weight comparison

For an invertible positive elliptic weight \(Q\) of order \(q>0\), define

\[
\operatorname{tr}^{Q}(B)
=\operatorname{FP}_{s=0}\operatorname{Tr}_{\rm ws}(BQ^{-s}).
\tag{6}
\]

The weighted-trace defect is

\[
\boxed{
\operatorname{tr}^{Q_1}(B)-\operatorname{tr}^{Q_2}(B)
=-\operatorname{res}\left[
B\left(\frac{\log Q_1}{q_1}
-\frac{\log Q_2}{q_2}\right)
\right].}
\tag{7}
\]

This is [Cardona–Ducourtioux–Paycha, section 1, equation (6)](https://arxiv.org/pdf/math-ph/0207029). Apply it coefficientwise in the finite Grassmann algebra and then use the exterior-operator norm. There is no additional multiplicity \(2^R\).

Since \(B\) already has order minus two in dimension two, the residue in (7) contains only \(b_{-2}\) times the principal order-zero part of the normalized logarithm difference. Every symbol-composition derivative and lower term has order at most minus three.

For conformal Laplace-type weights,

\[
\sigma_2(Q_j)(x,\xi)=\rho_j(x)^{-2}|\xi|^2 I,
\]

that order-zero part is \(\log(\rho_2/\rho_1)I\), independent of angle. Equation (5) proves

\[
\boxed{\operatorname{tr}^{Q_1}(B)=\operatorname{tr}^{Q_2}(B).}
\tag{8}
\]

Pointwise residue vanishing is essential here; an integrated residue equal to zero would not suffice with a varying conformal factor. Connections, potentials, and smoothing modifications of the weight also leave (8) unchanged when its principal symbol is unchanged.

The Mellin relation between the heat constant term and the weighted zeta finite part has an Euler-constant correction proportional to \(\operatorname{res}(B)\). That correction vanishes by (5). Thus (8) applies to the heat finite traces used in the Schur bounds. The symbol finite-part and heat/zeta relation are made explicit in [Paycha–Scott, equations (0.9)–(0.14)](https://arxiv.org/pdf/math/0506211).

More generally, if two positive weights have uniformly comparable principal symbols and the principal normalized logarithm difference is bounded by \(C_L\), equation (7) and (4) give

\[
\|\operatorname{tr}^{Q_1}(B)-\operatorname{tr}^{Q_2}(B)\|_{\rm op}
\le C_Ln\epsilon^2.
\tag{9}
\]

The conformal case is stronger: its defect is exactly zero, even without bounding the size of the conformal scale in a chosen global coordinate.

## The angular finite part of a point split

Zero residue removes the logarithmic singularity of the diagonal kernel. It does not force the entire degree-zero angular kernel to vanish. With Fourier convention \((2\pi)^{-2}\int e^{iy\cdot\xi}b(\xi)d\xi\), a nonzero angular mode in (3) has homogeneous kernel

\[
|\xi|^{-2}e^{im\theta}
\longmapsto
\frac{i^{|m|}}{2\pi|m|}e^{im\phi},
\qquad \phi=\arg y,\quad m\ne0.
\tag{10}
\]

For example,

\[
\frac{\xi_1^2-\xi_2^2}{|\xi|^4}
\longmapsto
-\frac1{4\pi}\cos(2\phi)
\]

up to a continuous local remainder. A directional point split therefore need not have the same finite value as a circular average.

On a fixed inner coordinate disk, decompose the diagonal kernel as

\[
K_B(x,x+y)
=H_B(x,\arg y)+K_{\rm cont}(x,x)+o(1),
\tag{11}
\]

where

\[
H_B(x,\phi)
=\sum_{m\ne0}
\frac{i^{|m|}}{2\pi|m|}
a_m(x)e^{im\phi}.
\tag{12}
\]

The lower-order symbol contributes the continuous part. Its global ordinary trace, including the previously retained smoothing and projector terms, is common to the two prescriptions.

The conformal circular-average finite part, or the Hadamard finite part that subtracts the entire nonsmooth degree-zero angular term in (11), keeps \(K_{\rm cont}(x,x)\). Its symbol finite part agrees with the conformal heat finite part by (5)–(8) and the Paycha–Scott finite-part formula.

There is also a uniform comparison with a larger explicit class. At each \(x\), allow a prescribed finite angular measure \(\nu_x\), with

\[
\nu_x(S^1)=1,\qquad
\|\nu_x\|_{\rm TV}\le C_L.
\tag{13}
\]

A fixed directional split is included by a point mass; the circular average is included by normalized angular measure. The difference from the circular prescription is exactly the local term

\[
\Delta_\nu(B)
=\int_{\mathrm{core}}
\left(\int_{S^1}H_B(x,\phi)\,d\nu_x(\phi)\right)dV(x).
\tag{14}
\]

Equations (4), (12), and (13) prove

\[
\boxed{\|\Delta_\nu(B)\|_{\rm op}\le C_Ln\epsilon^2.}
\tag{15}
\]

Conformal chart changes do not introduce an unbounded scale into this estimate. The angular term has degree zero and there is no logarithmic mode. The linear part of a conformal coordinate change only rotates the angle; higher coordinate jets contribute \(o(1)\) to (11). The continuous transformed kernel remains common to both prescriptions.

One may also add a fixed finite local normal-ordering term built from a fixed number of bounded geometric jets and the quadratic gravitino jets, with coefficients fixed once for the CFT. Its operator norm is bounded pointwise by the same collective profile estimates, so its integral satisfies (15). This describes a controlled local prescription class; it excludes arbitrary valence-dependent coefficients or nonlocal finite redefinitions.

## What “native OPE prescription” specifies

For this comparison, the standard admissible native class is the following: use the fixed sphere OPE contractions and the actual smooth antighost constraints; extend coincident integrated Wick products by conformal Hadamard finite parts, or by a fixed angular point-splitting rule (13), with any explicitly chosen finite local normal-ordering terms restricted as above. The mixed matter delta contact and seagull are combined as in the nonchiral note before applying this trace prescription.

The conformal Hadamard member is fixed by subtracting the complete local singular expansion, including the nonsmooth angular finite term in (11). The weighted/symbol finite-part theorem cited above identifies this member with the conformal heat trace. The sphere OPE and component action identify the singular kernels; [D'Hoker–Phong's component and Wick construction](https://arxiv.org/html/hep-th/0110283) supplies those RNS kernels.

There is a genuine distinction between specifying the separated OPE kernels and specifying their distributional extension under a worldsheet integral. The former alone does not choose an arbitrary directional finite part or an added finite counterterm. If a preassigned punctured/BV functional uses a different extension, that extension must be named. Equations (14)–(15) apply once it is one of the fixed local prescriptions just described. No equality with an unspecified nonlocal prescription is asserted.

## Covariance, projector, and zero-mode preservation

The [local sphere identification](string-local-sphere-vertex.md#normalized-sphere-ghost-covariance) proves that the normalized native ghost covariance with the same puncture orders and smooth constraints is

\[
K_{\rm sph}=G(I-FQ^\dagger)=G_F.
\tag{16}
\]

That equality, rather than just equality of the leading pole, is needed before treating a remaining difference as a prescription change. The matter derivative covariances have the corresponding conformal identification, with the scalar constant removed and the mixed identity of the nonchiral note retained.

Thus one first identifies fields and density factors, keeps the same \(F,Q\), and performs the same auxiliary high/low split on both sides. Only then does (7) or (14) compare the linear Schur trace. The following operations are not part of that defect:

* Replacing \(G_F\) by a covariance with another antighost projector.
* Removing a low eigenspace from one trace but not the other; this changes it by the ordinary finite-rank term \(\operatorname{Tr}(BP_{\rm low})\).
* Replacing an unnormalized low-spin Pfaffian by a primed determinant or dividing by a small vacuum Pfaffian.
* Changing the native puncture coordinate germs or their boundary oscillator extraction.

The actual finite-rank and trace-class pieces are preserved identically. Their bounds were already obtained and are not assigned to a local anomaly.

The singular coefficients in (3) vanish outside the controlled core. Hence the prescription difference has no ultraviolet end contribution at a puncture. One can carry out the local comparison on the common core and extend the auxiliary weights through any fixed smooth cap; changing those extensions has zero defect there. Body cap/cusp determinant constants and any common convergent end traces remain the separately retained factors. Core support does not by itself identify two different global Green operators, which is why (16) is used first.

## Exponential bound for the finite correction

Let \(\tau_{\rm nat}\) be an admissible fixed native prescription and \(\tau_{\rm heat}\) the finite heat prescription of the Schur estimates. Their relative Gaussian factors obey

\[
Z_{\rm nat}(\eta)
=e^{\Delta(\eta)}Z_{\rm heat}(\eta),
\qquad
\Delta=\sum_\nu c_\nu
\bigl[\tau_{\rm nat}(B_\nu)-\tau_{\rm heat}(B_\nu)\bigr].
\tag{17}
\]

The higher trace powers, resolvents, and source contractions are unchanged. The finite correction has body zero and, in the frozen-even-metric linear gravitino family, odd degree two. For the fixed scaling used in the Gaussian estimate,

\[
\|\Delta(\epsilon\eta)\|_{\rm op}\le C_Ln\epsilon^2,
\qquad
\|e^{\pm\Delta(\epsilon\eta)}\|_{\rm op}\le e^{C_Ln\epsilon^2}.
\tag{18}
\]

Acting on the exterior vacuum and undoing the scaling gives

\[
\boxed{
\sum_I|[\eta_I]e^{\pm\Delta(\eta)}|
\le
2^{R/2}\max(1,\epsilon^{-1})^R
e^{C_Ln\epsilon^2}
\le A_L^n.}
\tag{19}
\]

Both directions of the comparison are controlled. Multiplying a previously bounded coefficient family by this scalar exterior polynomial preserves an exponential valence bound. It introduces no frequency-dependent external normalization and no new body scalar; \(\Delta(0)=0\).

For the canonical conformal Hadamard member and conformal Laplace-type heat weights, the corresponding linear-trace defect is zero. The more general estimate (19) is sufficient when a fixed finite point-splitting convention retains a nonzero local term. Neither statement relies on setting total central charge to zero.

The finite-prescription caveat is therefore quantitative for this explicit standard local class. The global BV cycle, the native rigging transport, and any separately specified Ramond sector remain their own identification tasks; the trace comparison does not replace them.
