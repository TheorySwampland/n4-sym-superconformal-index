# A position-space vertex norm for bounded backgrounds

The real-momentum free-matter vertex has a Hilbert-valued position kernel with total variation bounded exponentially in valence. The proof uses the exact Gaussian and its charged-energy positivity; it does not take a number of momentum derivatives growing with dimension. Constant target-space fields are therefore legitimate inputs of this vertex norm. This removes their delta-function obstruction in the earlier Fourier–Sobolev module, while leaving global quadratic metric profiles, covariant patching, and propagation separate.

The kernel also smooths bounded measurable inputs to an entire output field in flat target space. The corresponding imaginary-position bound is independent of valence apart from the exponential vertex constant. This is a vertex statement, not a continuation theorem for the thermal boundary correlator.

## Finite Gaussian identity

First keep finitely many oscillator modes. Let \(p\in\mathbb R^d\) be independent target momenta after imposing momentum conservation, and let \(z\in\mathbb C^m\) be Bargmann oscillator variables with normalized measure \(\pi^{-m}e^{-|z|^2}d^{2m}z\). Consider the Fock-valued multiplier

\[
V(p;z)=e^{-p^TAp/2}
\exp\left(\tfrac12z^TNz+p^TB^Tz\right),
\quad A=A^T>0,\quad N=N^T.
\tag{1}
\]

Put \(C=A^{-1/2}B^T\). For \(z=(\xi_1+i\xi_2)/\sqrt2\), with \(\xi\in\mathbb R^{2m}\), define real matrices \(S,T\) by

\[
Cz=(S\xi+iT\xi)/\sqrt2,
\qquad
\operatorname{Re}(z^TNz)=\tfrac12\xi^T\mathcal R(N)\xi.
\]

Assume

\[
H:=I-\mathcal R(N)-S^TS>0.
\tag{2}
\]

This is precisely the Schur complement of the joint real target/oscillator Gaussian. The ordinary inverse Fourier transform of (1) is

\[
K(x;z)=\frac{e^{-|y|^2/2}}{(2\pi)^{d/2}\sqrt{\det A}}
\exp\left(\tfrac12z^TMz+i y^TCz\right),
\quad y=A^{-1/2}x,
\quad M=N+C^TC.
\tag{3}
\]

Since \(\mathcal R(C^TC)=S^TS-T^TT\),

\[
Q:=I-\mathcal R(M)=H+T^TT>0.
\tag{4}
\]

Exact Bargmann integration gives

\[
\|K(x)\|
=\frac{\det(Q)^{-1/4}}{(2\pi)^{d/2}\sqrt{\det A}}
\exp\left[-\tfrac12y^TFy\right],
\]

\[
F=I-TQ^{-1}T^T=(I+TH^{-1}T^T)^{-1}>0.
\tag{5}
\]

The matrix determinant lemma gives \(\det F=\det H/\det Q\). Integrating (5) therefore proves the exact identity

\[
\boxed{
\int_{\mathbb R^d}\|K(x)\|\,dx
=\det(Q)^{1/4}\det(H)^{-1/2}.}
\tag{6}
\]

No determinant of \(A\), and no dimension-dependent Fourier constant, survives. The realification of a complex symmetric matrix has eigenvalues \(\pm s_j(M)\). Thus \(Q>0\) implies \(s_j(M)<1\) and

\[
\det Q=\prod_j(1-s_j(M)^2)\leq1.
\tag{7}
\]

In particular, any lower bound \(H\geq I-D^2>0\) yields

\[
\boxed{\int\|K(x)\|dx\leq\det(I-D^2)^{-1/2}.}
\tag{8}
\]

This is stronger than estimating the Fourier transform coefficient by coefficient. Large eigenvalues of the target covariance do not worsen its total variation.

## Application to the closed free-matter vertex

Use the disjoint puncture disks, intrinsic collar parameter \(q<1\), and positive oscillator weight \(t\) from [the all-valence matter theorem](string-background-valence.md), with \(u=qe^t<1\). The closed spacetime-boson tensor has the form (1), including both chiral zero-mode quadratic forms. The same real target momentum occurs in the two chiral factors; their sum makes \(A\) real symmetric. The target stub adds a strictly positive quadratic form.

The charged-energy proof in that theorem is the joint inequality

\[
I-\mathcal R(N_1)-S_1^TS_1\geq0
\tag{9}
\]

before oscillator damping. Adding the target stub can only improve this inequality. After damping, \(N=D_uN_1D_u\) and \(S=S_1D_u\), where \(D_u\) gives grade \(k\) the factor \(u^k\). Therefore

\[
H\geq I-D_u^2.
\tag{10}
\]

This uses the actual charged Gaussian; it is not an analytic continuation of a real-momentum upper bound. The contraction of the undamped Grunsky operator also gives \(S_1^TS_1\leq2I\). Real and imaginary parts differ by the orthogonal complex structure, so \(\|S\|,\|T\|\leq\sqrt2u\).

Define \(P(u)=\prod_{k\geq1}(1-u^{2k})^{-1}\), as in the preceding theorem. The closed ten-dimensional boson has \(20n\) complex oscillator copies per grade and twice as many real coordinates. Equation (8) gives

\[
\boxed{\|K_{X,n}\|_{L^1(\mathbb R^{10(n-1)};\mathcal F_t)}
\leq P(u)^{20n}.}
\tag{11}
\]

The fermion tensor is independent of target momentum. Its existing bound is \([P(u)\vartheta_0(u)]^{5n}\), including NS/R sectors and the fixed ground-weight convention. Hence the full free-matter kernel obeys

\[
\boxed{\|K_{{\rm matter},n}\|_{L^1;\mathcal F_t}
\leq[P(u)^{25}\vartheta_0(u)^5]^n.}
\tag{12}
\]

The conservative exponent in (12) is sufficient; no optimal constant is asserted.

The oscillator cutoff can be removed. At fixed valence, the damped squeeze is Hilbert–Schmidt, the coherent map has finite target rank, and \(I-D_u^2\) has a positive gap with trace-class deviation from the identity. The squeezed states and Fredholm determinants converge. Moreover (5) has \(F\geq\kappa_u^{-1}I\), where \(\kappa_u=(1+u^2)/(1-u^2)\), and its determinant prefactor is uniformly bounded by the products in (11). This gives a fixed integrable Gaussian majorant in the normalized variable \(y\). Dominated convergence proves actual Hilbert-valued \(L^1\) convergence, rather than only a formal cutoff bound.

## Bounded target fields

Let \(B_i(x)\) be bounded measurable target-space fields with values in the weighted input oscillator spaces. After identifying the output dual by the fixed pairing, the position vertex has the form

\[
\mathcal V_n(B_1,\ldots,B_{n-1})(x)
=\int K_n(x-y_1,\ldots,x-y_{n-1})
\mathbin{\lrcorner}\bigotimes_iB_i(y_i)\,d y_1\cdots d y_{n-1}.
\tag{13}
\]

Tensor contraction and (12) imply

\[
\boxed{\|\mathcal V_n(B_1,\ldots,B_{n-1})\|_{L^\infty;\mathcal F_t}
\leq C_{q,t}^n\prod_i\|B_i\|_{L^\infty;\mathcal F_t}.}
\tag{14}
\]

The estimate includes constant fields. Their Fourier delta functions are no longer excluded by the choice of target norm. The same observation applies to a constant RR matter polarization before the separate ghost/restricted-zero-mode factors are attached.

Finite matter supercurrent and seagull insertions can be handled by the already established extra-port construction. They are fixed oscillator states at additional zero-target-momentum punctures. Restricting the real momentum quadratic form to \(p_{\rm added}=0\) preserves (9)–(10), and contracting their finite norms costs a fixed factor per added port. Their number is \(O(n)\). Thus the same total-variation argument applies to the matter insertion factors of the finite local odd action. This does not supply an unproved global ghost measure or sewing cycle.

## Imaginary output position

For a real vector \(\zeta\in\mathbb R^d\), the same finite Gaussian calculation, now with \(v=A^{-1/2}\zeta\), gives

\[
\boxed{
\int\|K(x+i\zeta)\|dx
=\|K\|_{L^1}
\exp\left[\tfrac12v^T(I+SH^{-1}S^T)v\right]
\leq\|K\|_{L^1}
e^{\kappa_u\zeta^TA^{-1}\zeta/2}.}
\tag{15}
\]

One obtains the equality by completing the \(y\) square in the norm of (3). The identity \(H^{-1}=Q^{-1}+Q^{-1}T^TF^{-1}TQ^{-1}\) combines the terms involving \(v\). The upper bound follows from \(H\geq I-D_u^2\) and \(\|S\|^2\leq2u^2\).

Let \(s_L=-\log q>0\). With independent momenta \(p_1,\ldots,p_{n-1}\) and \(p_0=-\sum_i p_i\), the closed target stub gives

\[
A\geq\alpha's_L(I+\mathbf1\mathbf1^T)\otimes I_{10}.
\tag{16}
\]

An imaginary shift of the output position by \(\eta\in\mathbb R^{10}\) shifts every relative argument by that same vector. Thus \(\zeta=\mathbf1\otimes\eta\), and

\[
\zeta^TA^{-1}\zeta
\leq\frac{n-1}{n}\frac{|\eta|^2}{\alpha's_L}
\leq\frac{|\eta|^2}{\alpha's_L}.
\tag{17}
\]

Equations (14)–(17) prove entire flat-target output smoothing with the tube estimate

\[
\boxed{
\sup_x\|\mathcal V_n(B)(x+i\eta)\|_t
\leq C_{q,t}^n
e^{\kappa_u|\eta|^2/(2\alpha's_L)}
\prod_i\|B_i\|_{L^\infty;t}.}
\tag{18}
\]

The inputs need not be analytic. Compact imaginary-position sets have integrable Gaussian kernel majorants, giving holomorphy by differentiation or Morera under the integral. The vector \(\eta\) here is a target-position length, not the imaginary target momentum used in the earlier two-current frequency-window estimate.

A finite-oscillator check used one target variable with \(A=1.7\), \(N=0.15+0.10i\), and \(B=0.25-0.12i\). Fourier-transforming the oscillator coefficients through Hermite polynomials, summing through grade 64, and using 160-point Gaussian quadrature reproduced (6) and (15) at normalized imaginary shifts zero and \(0.3\), with relative errors below \(3\times10^{-16}\). Their values were \(1.03219689884358\) and \(1.08213205097220\). This checks the Fourier/Bargmann normalization; the uniform and infinite-level statements follow from the inequalities above.

## Remaining background issue

An unbounded quadratic metric profile is still outside \(L^\infty\). A bounded chart model such as \(h|x|^2e^{-|x|^2/R^2}\) has norm \(O(hR^2)\) and is admitted by (14), but replacing the actual background by that model is not a covariant patching theorem.

Nor does total variation bound the spatial range uniformly in valence. Formula (5) gives a covariance controlled above by \(\kappa_u A\); the eigenvalues of \(A\) can grow with the worldsheet geometry and the number of punctures. Constants can be integrated with no penalty even when a kernel spreads far in target space. Propagators, particularly massless ones, introduce additional nonlocality. The earlier complex-momentum frequency limitation and the need for an exact continued current germ have not disappeared.

The established advance is a dimension-independent Gaussian-kernel mechanism giving \(C^n\) bounded-field vertex norms and flat-target smoothing. It addresses the constant-background domain mismatch without claiming a complete curved RR solution or the requested bounce holomorphy.
