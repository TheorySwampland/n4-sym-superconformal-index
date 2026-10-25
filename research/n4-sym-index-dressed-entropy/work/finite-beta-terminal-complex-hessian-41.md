# Endpoint response and the complex fluctuation Hessian

Date: 2026-10-25. Batch 41. The endpoint-linear inverse, the nonzero endpoint response, and the existing terminal contour geometry together prove that the exact terminal **even complex log-energy Hessian is boundedly invertible**. This is compatible with the certified negative direction of its real part. The proof identifies analytic kernel vectors across the moving endpoint and contour coordinates; it does not identify the norms of the two operator spaces.

The new [scalar response certificate](finite-beta-terminal-response-41.json) gives \(|g'(b)|>1.05175786\) at the exact terminal endpoint. The argument below converts that fact into an infinite-dimensional Hessian conclusion without another Hessian matrix calculation. It also identifies the source susceptibility and the outer Gaussian Schur coefficient. Neither is the real soft-vector Schur coefficient needed in the collective-core shear theorem.

The [odd Ward companion](finite-beta-terminal-odd-ward-41.md) supplies a separate primitive argument for the odd sector and a scalar certificate for the holomorphic trace constraint. Together, the two notes prove invertibility of the full unconstrained Hessian and nondegeneracy of the fixed-trace conditional Hessian and its two-source Gaussian border.

## Object and convention

Fix the terminal endpoint and source of the [endpoint-linear continuation](finite-beta-linear-endpoint-continuation-39.md), at fixed fugacities and first Gaussian head:

\[
b=0.7444828430811031-0.7302720623697617i,
\qquad
d\mu_b(bx)=\frac{\sqrt{1-x^2}}\pi A_b(x)\,dx,
\quad
A_b=\sum_{j\ge0}a_j(b)U_{2j},\quad a_0=2.
\tag{1}
\]

The complete conditional pair factor is denoted by \(\mathcal P\), with

\[
\log\mathcal P(d)=2\log d+\log G(d),
\qquad
\mathcal K(d)=\partial_d\log\mathcal P(d)=\frac2d+\mathcal K_{\rm reg}(d).
\tag{2}
\]

All noncoincidence factors and all physical higher modes remain in \(G\). Additive logarithmic constants disappear on zero-mass variations. The [terminal contour transfer](finite-beta-terminal-contour-transfer-40.md) supplies an odd injective positive-mass map \(\chi\), the exact Euler--Lagrange identity, and the regular kernel

\[
K_\chi(x,y)=2\log\frac{\chi(x)-\chi(y)}{x-y}
+\log G(\chi(x)-\chi(y)).
\tag{3}
\]

This kernel is holomorphic on a neighborhood of \(E_{1.005}^2\). Write its double Chebyshev expansion as \(K_\chi=\sum_{k,l\ge0}K_{kl}T_kT_l\). For a complex zero-mass variation, use

\[
y_k=\frac{2\nu[T_k]}{\sqrt{k}},\qquad
H=I-D,\qquad D_{kl}=\frac{\sqrt{kl}}4K_{kl},\quad k,l\ge1.
\tag{4}
\]

The complex bilinear energy is

\[
-\iint\log\mathcal P(\chi(x)-\chi(y))\,d\nu(x)d\nu(y)=y^THy.
\tag{5}
\]

Transpose, rather than conjugate transpose, is used in this holomorphic quadratic form. The Hilbert space is the complexification of the real logarithmic-energy completion, identified with \(\ell^2\) by (4). Kernel analyticity makes \(D\) trace class. Simultaneous parity of the kernel gives invariant even and odd subspaces. The theorem below concerns the even subspace \(\mathscr H_{\rm e}=\{y:y_{2j+1}=0\}\).

## Moving endpoint tangent

Let \(u\) be an endpoint variation and let \(\dot A\) be an even analytic density-factor variation with \(\dot a_0=0\). Differentiation against an analytic physical test function \(f\) gives

\[
\nu[f]=\frac1\pi\int_{-1}^1\sqrt{1-x^2}
\left[f(bx)\dot A(x)+u x f'(bx)A(x)\right]dx.
\tag{6}
\]

Integrating the second term by parts is legitimate because the equilibrium density vanishes at both endpoints. There is no endpoint atom. At fixed physical position \(\theta=bx\), the same variation is

\[
d\nu(bx)=\frac{B(x)}{\pi\sqrt{1-x^2}}\,dx,
\quad
B=(1-x^2)\dot A+\frac ub R_A,
\tag{7}
\]

\[
R_A=(2x^2-1)A-x(1-x^2)\partial_xA.
\tag{8}
\]

In particular,

\[
B(1)=B(-1)=\frac ub A(1).
\tag{9}
\]

Moving a regular soft endpoint produces an integrable inverse-square-root term. Relative to a semicircle density this generally has an inverse-linear edge singularity. It is a legitimate finite-log-energy tangent, but is not a bounded relative-density perturbation on the fixed support.

Conversely, every even analytic inverse-square-root density (7) of mass zero has a unique endpoint-density decomposition, because the existing regular-edge certificate gives \(A(1)\ne0\):

\[
\boxed{\qquad
u=\frac{bB(1)}{A(1)},\qquad
\dot A=\frac{B-uR_A/b}{1-x^2}.
\qquad}
\tag{10}
\]

Evenness makes the numerator vanish at both endpoints, so the quotient is holomorphic. The dilation term in (6) has zero total mass, hence zero mass of \(\nu\) gives \(\dot a_0=0\). The square-root and inverse-square-root descriptions therefore have exactly the required extra scalar endpoint coordinate.

## Force Jacobian and endpoint derivative

Let \(\mathcal F(b,a,g)\) be the normalized even force equation, multiplied by \(b/2\), in the weighted odd-Chebyshev output space. Its fixed-endpoint source-density derivative

\[
T(\dot g,\dot a)=\mathcal F_g\dot g+\mathcal F_a\dot a
\tag{11}
\]

is boundedly invertible: it is the already certified \(L(b)\) after the invertible input scaling \(z_0=-b^2\dot g\), \(z_j=\rho^{2j}\dot a_j\), \(\rho=1.08\). The exact family obeys

\[
\mathcal F_b+\mathcal F_a a'(b)+\mathcal F_g g'(b)=0.
\tag{12}
\]

Consequently its fixed-source Jacobian factors exactly as

\[
J(u,\dot a)=\mathcal F_bu+\mathcal F_a\dot a
=T\bigl(-g'(b)u,\ \dot a-a'(b)u\bigr).
\tag{13}
\]

Thus \(J\) is invertible if and only if \(g'(b)\ne0\). If \(g'(b)=0\), its kernel is precisely the span of \((1,a'(b))\). Equivalently, the kernel of the full force derivative in \((b,a,g)\) is always the one-dimensional tangent \((1,a'(b),g'(b))\).

The measure form of this linearization is

\[
\operatorname{PV}\int\mathcal K(\theta-\zeta)\,d\nu(\zeta)
=2\dot g\sin\theta.
\tag{14}
\]

Indeed, differentiate the exact force equation at fixed physical \(\theta\), using (6). The target-motion term in the normalized coordinate vanishes because the original force residual and its tangential derivative vanish identically along the cut. The derivative of the prefactor \(b/2\) also multiplies a zero residual. The endpoint terms are precisely those already included in (7).

Equation (13) is an analytic coefficient-space assertion. Identifying it with the Hilbert-space Hessian requires the following regularity argument; invertibility of \(L\) alone does not make that identification.

## Kernel regularity and contour transfer

**Lemma.** Every vector in \(\ker H_{\rm e}\) corresponds, after deformation from the terminal mass contour to the straight cut, to an even zero-mass density (7) whose numerator is holomorphic on \(E_{1.13}\). Conversely, every even fixed-source kernel vector of \(J\) gives a vector in \(\ker H_{\rm e}\). These maps are inverse.

**Analyticity on the mass contour.** For some \(r>1\), the analyticity in (3) gives

\[
|(Dy)_k|\le C\sqrt{k}\,r^{-k}\|y\|_2.
\tag{15}
\]

If \(Hy=0\), then \(y=Dy\). Its measure is therefore an actual analytic inverse-square-root differential,

\[
d\nu(x)=\frac{B_\chi(x)}{\pi\sqrt{1-x^2}}\,dx,
\qquad
B_\chi(x)=\sum_{k\ge1}\sqrt{k}\,y_kT_k(x),
\tag{16}
\]

holomorphic on every smaller ellipse. Its mass is zero and it is even. The nonconstant Chebyshev coefficients of its complete logarithmic potential are \(-2(Hy)_k/\sqrt{k}\). Hence \(Hy=0\) says that this potential is constant, and its differentiated complete force is zero.

**Continuation through the homotopy region.** Normalize angular position by \(z=\theta/b\), and let \(\gamma=\chi([-1,1])/b\). Use the convex open set

\[
U=\operatorname{int}E_{1.12}\cap\{z:|\operatorname{Im}z|<0.066\}.
\tag{17}
\]

The existing homotopy certificate places every normalized homotopy arc inside \(E_{1.11}\) and gives imaginary part less than \(0.065706218115\). All arcs therefore lie inside \(U\). Moreover,

\[
U-U\subset 2\operatorname{int}E_{1.12}\cap\{|\operatorname{Im}z|<0.132\},
\tag{18}
\]

which is the divisor-free regular-log domain in the contour-transfer theorem. Thus \(\mathcal K_{\rm reg}(b(z-w))\) is holomorphic on \(U^2\).

Push (16) to \(\gamma\). Its numerator relative to \(dz/\sqrt{1-z^2}\) is initially holomorphic near that arc: the holomorphic change of coordinate has nonzero derivative and the same simple endpoints. Define

\[
C_\gamma(z)=\int_\gamma\frac{d\nu(w)}{z-w},
\qquad
E_\gamma(z)=-\frac b2\int_\gamma
\mathcal K_{\rm reg}(b(z-w))\,d\nu(w).
\tag{19}
\]

The second function is holomorphic throughout \(U\). The homogeneous force equation gives

\[
C_{\gamma,+}+C_{\gamma,-}=2E_\gamma.
\tag{20}
\]

Let \(s_\gamma(z)^2=z^2-1\), with its cut along \(\gamma\) and its usual normalization outside the arc. Then

\[
B(z)=s_\gamma(z)\bigl(C_\gamma(z)-E_\gamma(z)\bigr)
\tag{21}
\]

has matching boundary values across the arc, by (20). Its endpoint singularities are removable: \(C_\gamma=O((z\mp1)^{-1/2})\), whereas \(s_\gamma=O((z\mp1)^{1/2})\). The Plemelj jump identifies (21) with the inverse-square-root density numerator on the arc. Therefore \(B\) extends holomorphically to all of \(U\).

This extension permits deformation of \(B(z)dz/(\pi\sqrt{1-z^2})\) along the certified homotopy to \([-1,1]\). Endpoint connector integrals are \(O(\sqrt\varepsilon)\), and the mixed-time divisor guard prevents residues from the compact force. Mass and parity are preserved. Equation (21), or equivalently its average boundary identity, transfers the ordinary Cauchy principal value. The deformed measure consequently still solves the homogeneous complete force equation.

**Recovery of the endpoint coefficient space.** Once the integration contour is straight, the existing endpoint-tube geometry makes

\[
E_0(z)=-\frac b2\int_{-1}^1
\mathcal K_{\rm reg}(b(z-w))\,
\frac{B(w)}{\pi\sqrt{1-w^2}}\,dw
\tag{22}
\]

holomorphic on a neighborhood of \(E_{1.13}\). This is the same separated shifted-Cauchy and complete smooth-kernel domain used for the output bounds of \(L(b)\). Applying (21) with the straight Cauchy transform and straight square root extends \(B\) to \(E_{1.13}\). In particular, (10) belongs to the weighted radius-\(1.08\) coefficient space. The apparent mismatch between the initial Hessian ellipse \(E_{1.005}\) and the endpoint coefficient weight is thus resolved by an actual analytic bootstrap.

The equilibrium factor \(A\) has the same stronger regularity. Its principal Chebyshev force is an entire source minus the complete compact force, holomorphic on \(E_{1.13}\); this extends \(A\) to every strictly smaller ellipse. The same argument applies to a linearized source-density solution. Hence the differentiated factor in (8) and the quotient in (10) cause no loss at the smaller weight \(\rho=1.08\).

For the converse, start with \((u,\dot a)\in\ker J\). Formula (7) defines an analytic inverse-square-root measure near the straight cut, and (14) gives its homogeneous force equation. The straight-cut argument (22) extends its numerator to \(E_{1.13}\), so it can be transported through the same homotopy to the mass contour. Its complete potential is constant there; hence its logarithmic-energy coordinates satisfy \(Hy=0\). Formula (10) and contour deformation give the inverse identification. This proves the lemma.

No bounded similarity between the complete analytic Banach space and the complete logarithmic-energy Hilbert space has been asserted. Only kernel vectors are moved between them, after their required analytic regularity has been proved.

## Exact terminal consequence

**Theorem.** Under the terminal regular-edge, endpoint-inverse, and mixed-homotopy hypotheses above,

\[
\boxed{\quad
\ker H_{\rm e}=\{0\}\ \Longleftrightarrow\ g'(b)\ne0.
\quad}
\tag{23}
\]

If \(g'(b)=0\), the kernel is exactly one-dimensional and is represented by the endpoint-family tangent \(d\mu_b/db\). Its endpoint numerator is \(A(1)/b\ne0\), so this tangent is nonzero. If \(g'(b)\ne0\), the Fredholm operator \(H_{\rm e}=I-D_{\rm e}\), of index zero, is boundedly invertible.

The lemma and (13) prove the kernel assertion. Trace class of \(D_{\rm e}\) supplies the final Fredholm implication. In particular, the [new strict response bound](finite-beta-terminal-response-41.json)

\[
|g'(b)|>1.05175786
\tag{24}
\]

proves bounded invertibility of the exact terminal even complex Hessian. Therefore \(\det H_{\rm e}\ne0\). The [negative real witness](finite-beta-terminal-hessian-witness-40.md) remains valid: the real part of this invertible complex operator has a negative even direction.

The proof gives no numerical bound for \(\|H_{\rm e}^{-1}\|\). The [fixed-source coefficient bound](finite-beta-terminal-response-border-41.json) \(\|J^{-1}\|<18.504222436\) uses different input and output norms and cannot be relabeled as an \(\ell^2\) Hessian bound. Also, the endpoint family contains only even measures, so the theorem in this note alone gives no odd-sector conclusion. The [odd Ward argument](finite-beta-terminal-odd-ward-41.md) separately proves the odd inverse and the fixed-trace bilinear inverse. Even variations automatically preserve the linearized trace constraint because \(\chi\) is odd.

All strict hypotheses and bounded invertibility persist on some smaller holomorphic neighborhood of the terminal equilibrium, including a sufficiently small neighborhood of the original regulator. This is qualitative and supplies no numerical neighborhood radius or rank threshold.

## Susceptibility and the outer Gaussian Schur coefficient

Expand the source observable as

\[
f(x)=\cos\chi(x)=\sum_{k\ge0}f_kT_k(x),
\qquad
\ell_k=\frac{\sqrt{k}}2f_k.
\tag{25}
\]

Then \(\nu[f]=\ell^Ty\), and \(\ell\) is an even, generally complex vector. The conditional pressure functional has measure-dependent part

\[
\mathscr S_g(\mu)=2g\mu[\cos\theta]
+\frac12\iint\log\mathcal P(\theta-\zeta)\,d\mu(\theta)d\mu(\zeta).
\tag{26}
\]

The variation of its stationary equation gives

\[
H_{\rm e}y_g=2\ell,
\qquad
\boxed{\quad
\frac{d\mu_1}{dg}=\frac{\mu_1'(b)}{g'(b)}
=2\ell^TH_{\rm e}^{-1}\ell.
\quad}
\tag{27}
\]

Here \(\mu_1'(b)\) includes the moving endpoint. Concretely,

\[
\mu_1'(b)=\frac1\pi\int_{-1}^1\sqrt{1-x^2}
\left[\partial_bA_b(x)\cos(bx)-xA_b(x)\sin(bx)\right]dx.
\tag{28}
\]

The factor two in (27) follows from the one-body source \(2g\cos\theta\). It is also obtained by differentiating the constant-potential equation: its nonconstant coefficients give \(-2Hy/\sqrt{k}+2\dot g f_k=0\).

For the formal stationary pressure \(p(g)=\mathscr S_g(\mu_g)\), the envelope identity is \(p'(g)=2\mu_1(g)\). The outer exponent is

\[
\Phi(g)=p(g)-\frac{g^2}{c_1},
\qquad
\Phi'(g)=-\frac2{c_1}R(g),\quad R=g-c_1\mu_1.
\tag{29}
\]

Thus the negative exponent Hessian after elimination of the even conditional fluctuations is

\[
\boxed{\quad
S_{\rm out}=-\Phi''(g)
=\frac2{c_1}-2\frac{\mu_1'(b)}{g'(b)}
=\frac2{c_1}\frac{R'(b)}{g'(b)}.
\quad}
\tag{30}
\]

The same expression is the Schur complement of the joint quadratic energy matrix

\[
\begin{pmatrix}
H_{\rm e}&-2\ell\\
-2\ell^T&2/c_1
\end{pmatrix}.
\tag{31}
\]

After normalizing the scalar Gaussian coordinate, its Fredholm determinant is \(\det H_{\rm e}\,[1-c_1\mu_{1,g}]\). Given (24), nonvanishing \(R'(b)\) is therefore precisely the nondegeneracy condition for this even bordered quadratic form. The [border certificate](finite-beta-terminal-response-border-41.json) supplies

\[
|R'(b)|>1.169770668,
\qquad
\operatorname{Re}S_{\rm out}>0.5753045663.
\tag{32}
\]

These are curvature statements at the terminal conditional equilibrium. Its already certified residual \(|R|>0.08488715727\) remains nonzero, so this point is not an outer stationary point.

## Distinction from the conditional soft-vector shear

The conditional shear theorem uses a real unit soft vector \(v\), the complementary compression \(C\), and

\[
\sigma=a-h^TC^{-1}h
=\frac1{v^TH_{\rm e}^{-1}v},
\tag{33}
\]

where the reciprocal identity requires the complementary inverse. Its sufficient real-gap conditions are \(\operatorname{Re}C\ge\kappa I\) and \(\operatorname{Re}\sigma\ge\kappa_0>0\).

Equation (27) probes the generally complex observable vector \(\ell\), not the real soft vector \(v\). Neither \(\mu_{1,g}\) nor \(S_{\rm out}\) determines (33). Even invertibility of \(H_{\rm e}\) does not establish invertibility or accretivity of a chosen compression \(C\), and supplies no sign for \(\operatorname{Re}\sigma\). The theorem closes the even complex-zero-mode question at the terminal point; the [odd Ward companion](finite-beta-terminal-odd-ward-41.md) closes the odd and trace-constrained nondegeneracy questions. The general [finite-head descending-core theorem](finite-beta-finite-head-descending-core-41.md) then constructs the local conditional cycle without this particular rank-one real-gap certificate. Outer stationarity and the physical full-cycle contribution remain unresolved.
