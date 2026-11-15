# Boundary diagram resummation obstruction

The direct boundary perturbation route does not currently determine the finite-coupling current proposition. A concrete calculation explains why: an actual planar thermal graph recursion has an isolated secular subseries with a natural boundary, while completing the corresponding rooted graph class replaces that boundary by isolated elliptic poles. Neither singularity structure is established for the full thermal correlator. The completion can even put a pole inside the physical Euclidean interval, where the exact correlator must be regular.

This supplies a boundary-specific obstruction to inferring exact continuation from termwise analyticity or a selected resummation. It is distinct from the strong-coupling spectral ambiguity example: the coefficients here come from thermal planar diagrams, and the complete rooted-tree projection has an explicitly summed nonlinear recursion. It is not a counterexample to the SYM proposition.

## Source input and observable

[Festuccia–Liu, hep-th/0611098v2, Section 4, equations (4.8)–(4.18)](https://arxiv.org/pdf/hep-th/0611098v2) studies thermal matrix quantum mechanics, including the type of mode expansion obtained from SYM on a sphere. Its elementary example uses a fundamental matrix propagator with frequency \(\omega_0>0\). Set

\[
n=\frac1{e^{\beta\omega_0}-1},
\qquad
\alpha=\frac{3n(1+n)}{(2\omega_0)^4}>0.
\tag{1}
\]

Write \(g\) for that model's interaction parameter; it need not equal the dimensionless SYM 't Hooft coupling. The free Euclidean propagator has the analytic germ

\[
g_E(\tau)=\frac{(1+n)e^{-\omega_0\tau}+ne^{\omega_0\tau}}{2\omega_0},
\qquad 0<\tau<\beta.
\tag{2}
\]

The source constructs planar diagrams with highest secular term

\[
\Gamma_i(\tau)
=F_i g^{d_i}\tau^{d_i}g_E(\tau)
+\text{terms with lower powers of }\tau,
\qquad d_i=3^i-1,
\tag{3}
\]

and exact recursion

\[
F_1=\frac\alpha2,
\qquad
F_{i+1}
=\frac{\alpha F_i^3}{d_{i+1}(d_{i+1}-1)}.
\tag{4}
\]

The three internal sunset lines are replaced recursively; the displayed family uses three identical descendants. Equation (4.14) gives the corresponding highest-power convolution rule for arbitrary powers. Figure 2 and remark 2 also allow three unequal descendants. The source's remark 7 explicitly leaves possible cancellations in the complete N=4 theory open.

The following deductions retain that projection and those observable restrictions. In particular, the factor \(g_E\) is an elementary matrix propagator, not the spatially integrated R-current, and the lower secular powers are not bounded remainders at fixed nonzero coupling.

## Exact radius of the sparse family

Induction in (4) gives

\[
F_i=\alpha^{d_i/2}\Lambda_i,
\qquad
\Lambda_i=
\prod_{j=1}^{i}
\big[(3^j-1)(3^j-2)\big]^{-3^{i-j}}.
\tag{5}
\]

Indeed \(d_{i+1}/2=1+3d_i/2\); the newest denominator supplies the factor with \(j=i+1\). Consequently

\[
\lim_{i\to\infty}\frac{\log\Lambda_i}{d_i}
=-\kappa,
\qquad
\kappa=
\sum_{j=1}^{\infty}3^{-j}
\log\big[(3^j-1)(3^j-2)\big].
\tag{6}
\]

This sum converges absolutely, since its summand is \(O(j3^{-j})\). Numerically,

\[
\kappa=1.100780912336443\ldots,
\qquad e^\kappa=3.006512930500129\ldots.
\tag{7}
\]

These are the values of the exact recursion. The source's rough estimate \(\Lambda_i\approx e^{-3d_i/2}\) is not used.

In the dimensionless variable \(x=g\sqrt\alpha\,\tau\), define the isolated highest-secular series

\[
L(x)=\sum_{i\geq1}\Lambda_i x^{3^i-1}.
\tag{8}
\]

The root test gives radius \(r_L=e^\kappa\). Its successive nonzero exponents have ratio tending to three, so the Hadamard gap theorem makes the entire circle \(|x|=r_L\) a natural boundary. Every summand, including its factor (2), is entire in \(\tau\). Thus entire coefficients from actual thermal planar graphs do not prevent off-axis singular boundary points after their selected sum.

This is a theorem about (8), not about the exact sum of the full graphs \(\Gamma_i\). Projecting to the highest power at each order and analytically continuing the infinite sum are distinct operations.

## Completion of the rooted graph class

There is a useful exact completion within the same projection. Take a rooted planar sunset-insertion tree, with bare external legs and three ordered internal slots. In each slot put either a bare propagator or another member of the class. Retain only the resonant highest secular term at each vertex. This definition fixes the graph class and its multiplicities; it does not add all planar graphs.

Let \(A(x)=\sum_{m\geq0}a_mx^m\), with \(a_0=1\) for a bare line. The source's convolution rule says that child degrees \(p,q,r\) produce degree \(m=p+q+r+2\), with coefficient divided by \(m(m-1)\). Summing the three ordered slots gives

\[
a_1=0,
\qquad
(m+2)(m+1)a_{m+2}
=\sum_{p+q+r=m}a_pa_qa_r.
\tag{9}
\]

The degree rule can also be checked directly. The resonant part of \(g_E^3\) is \(3n(1+n)g_E/(4\omega_0^2)\). The two outer propagators invert \((\partial_\tau^2-\omega_0^2)^2\). On \(e^{\pm\omega_0\tau}p(\tau)\), its leading polynomial action is \(4\omega_0^2p''\), so the inverse raises degree \(n\) to \(n+2\) with factor \([4\omega_0^2(n+2)(n+1)]^{-1}\). Their product is exactly \(\alpha/[(n+2)(n+1)]\). At frequency \(3\omega_0\), the operator instead has a nonzero constant symbol and does not raise degree. Periodic homogeneous corrections have degree at most one and cannot change the highest term.

Every finite coefficient is a finite sum over rooted ordered trees. The balanced trees in (8) occur among them. Formally and analytically near the origin, (9) is precisely

\[
A''=A^3,
\qquad A(0)=1,
\qquad A'(0)=0.
\tag{10}
\]

For example,

\[
A(x)=1+\frac{x^2}{2}+\frac{x^4}{8}
+\frac{3x^6}{80}+\frac{7x^8}{640}+\cdots.
\tag{11}
\]

Multiplying (10) by \(A'\) and fixing the integration constant gives

\[
(A')^2=\frac{A^4-1}{2}.
\tag{12}
\]

Equivalently, with \(k=1/\sqrt2\),

\[
\boxed{A(x)=\frac1{\operatorname{cn}(x,k)}.}
\tag{13}
\]

To verify (13), put \(c=\operatorname{cn}(x,k)\). The Jacobi identity \((c')^2=(1-c^4)/2\) gives (12) for \(A=1/c\), with the required initial data. This also proves uniqueness near the origin.

The completed projection is meromorphic. Its first positive real pole is

\[
K=\sqrt2\int_1^\infty\frac{dy}{\sqrt{y^4-1}}
=\frac{\Gamma(1/4)^2}{4\sqrt\pi}
=1.854074677301372\ldots,
\tag{14}
\]

and \(A(x)\sim\sqrt2/(K-x)\). The integral follows directly from (12); the beta integral evaluates it. The full pole lattice is \((2m+1)K+2niK\), for integers \(m,n\). Since \(K<e^\kappa<\sqrt5K\), none lies on the sparse family's natural-boundary circle. Thus completing the graph class permits continuation through that entire circle. It does not produce an entire function: it produces isolated poles, with a smaller initial Taylor radius.

This explicitly demonstrates that singularities of a positively weighted graph subseries are not protected under adding further positively weighted graphs. Positivity of Taylor coefficients governs convergence on the initial disk; it does not prevent cancellation of a natural boundary after analytic continuation of the added sectors.

## Physical-strip diagnostic

The completed highest-secular expression is

\[
g_E(\tau)A(g\sqrt\alpha\,\tau).
\tag{15}
\]

For positive \(g\), it has a real Euclidean pole at

\[
\tau_* = \frac{K}{g\sqrt\alpha}.
\tag{16}
\]

The factor \(g_E(\tau_*)\) is positive and cannot cancel it. If \(g\sqrt\alpha\,\beta>K\), the pole lies strictly inside \(0<\tau<\beta\). The stipulated thermal analyticity of an exact two-point function excludes such a pole. Therefore, whenever the exact thermal model exists with its ordinary KMS strip, the omitted pieces necessarily invalidate (15) as an exact correlator in this regime. This conclusion does not require estimating how they do so.

The isolated quartic monomial used to exhibit these graphs is not by itself a stable matrix potential; no exact Gibbs state for that isolated monomial is asserted here. The preceding necessity statement concerns a stable completion satisfying the stated thermal analyticity. The highest-secular projection does not itself preserve Euclidean periodicity or the full KMS relation. Its poles are accordingly evidence about the limitation of a resummation, not evidence against the physical input. Neither their location nor the sparse natural boundary can be identified with the selected SYM bounce.

## Consequence for the finite-coupling task

Boundary thermal diagrams offer an independent route only if one controls their complete sum, including thermal resonance and momentum sectors. Knowing that each graph has a continuation does not control its graph-order radius there. Selecting a nonlinear family and solving it exactly does not remove this problem: equations (8) and (13) exhibit two different singularity structures at successive stages of an explicit planar graph completion, and (16) forces further corrections in a regime where exact strip analyticity is required.

No current-specific all-diagram cancellation identity, complex-time summability estimate, or closed exact planar Schwinger–Dyson equation was obtained. This route therefore reaches a concrete limitation rather than an answer to the binary proposition. Its useful next input would have to control the complete resonant sector with the current insertion and the actual thermal state; another isolated diagram family cannot decide the strong-coupling quantifiers.

The numerical constants and the first coefficients in (11) were checked with `uv run python` using the exact recursion and gamma function. The algebraic completion above is a new deduction from the stated projected graph rule, not a claim made by the source for the full theory. No separately commissioned review has been performed.
