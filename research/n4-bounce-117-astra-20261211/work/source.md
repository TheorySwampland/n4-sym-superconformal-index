# A local real-time source for the exact point

## Main construction

Use ordinary local conformal Ward identities, positive KMS correlation matrices of smooth smeared bosonic fields, and the conformal primary OPE of the specified cubic. These additional physical inputs are spelled out below. The starting [vacuum phase estimate](dispersion.md) is independent of the thermal state. A complementary [current calculation][ward] uses Euclidean Ward fluxes with spatial differences, or diagonal Gibbs fluctuations. Here the estimate of the one-point functional uses **only nonzero energy transfers** of local Lorentzian test fields. Its source has a uniform vacuum fluctuation bound at the same real-time smearing, including after an energy weight.

Take a vacuum orthonormal basis of Hermitian primary components $\Phi_a$ that can contribute to the homogeneous thermal OPE. Use even-spin temporal components with Wick signs in the Wilson coefficients and unit time-axis vacuum two-point coefficient. Suppress the rank. Let $E_a>0$ be the dimension, $f_a$ the Wilson coefficient in the *unit separation* cubic OPE, and $b_a$ the flat thermal mean in units $\beta=1$. Equal dimensions may be rotated together. Thus
$$
 a_{E,N}=\sum_{E_a=E} f_a b_a,\qquad
 4^E\sum_{E_a=E}|f_a|^2\le q_{E,N}.
 \tag{1}
$$
The inequality is projection of the normalized antipodal radial pair onto the indicated primary components. Translation descendants do not have thermal means. On the time line the orthonormalization means the Lorentzian vacuum kernels are $\delta_{ab}(0^++it)^{-2E_a}$. The real-time test below can also be constructed by first choosing one real coefficient direction at each exact energy.

Fix $r_b/2<R<R'<1/2$. For each $E$ put
$$
 f_{E,R}^{\rm time}(t)=
 \frac{\Gamma(E+1)}{R\sqrt\pi\,\Gamma(E+1/2)}
 (1-t^2/R^2)_+^{E-1/2}.
 \tag{2}
$$
Use unit integral. Choose a real smooth time mollifier of unit integral supported inside $(-(R'-R),R'-R)$ and a real smooth spatial mollifier of unit integral in a small fixed ball. Take both nonnegative. Let $X_a$ be the real-time field $\Phi_a$ smeared by the convolution of (2) with the time mollifier and by the spatial mollifier. This is a compact spacetime test. Its thermal mean is exactly $b_a$ by homogeneity. The primary bound $E_a\ge2$ suffices here.

Let $z_b^E=r_b^E e^{3\pi i E/4}$ on the specified lift, $u=-z_b$ on the physical lift, and use either weight
$$
 W_E=z_b^E\qquad\text{or}\qquad W_E=z_b^E-u^E.
$$
For a finite cutoff $L$ define
$$
 Y_L(W)=\sum_{0<E_a\le L}\frac{W_{E_a} f_a}{E_a}\,X_a .
 \tag{3}
$$
Take real and imaginary coefficient parts $Y_{L,1},Y_{L,2}$ as separate Hermitian fields. No coefficient in (3) depends on a thermal mean. Write $\Omega$ for the vacuum and $P$ for the Minkowski vacuum Hamiltonian. For any fixed nonnegative integer $j$ the following bounds hold uniformly in $L,N$:
$$
 \boxed{\displaystyle
 \sum_{i=1}^2\|(1+P)^jY_{L,i}\Omega\|^2
 \le
 \begin{cases}
 C_j & (W_E=z_b^E),\\
 C_j/c_N & (W_E=z_b^E-u^E).
 \end{cases}}
 \tag{4}
$$
These are ordinary vacuum vector norms. The tails in $L$ satisfy the same bounds with an additional $O(e^{-c_R L})$ factor. If the time mollifier has compact Gevrey order $s>1$, $(1+P)^j$ can be replaced by $\exp(\epsilon_s P^{1/s})$ for sufficiently small fixed $\epsilon_s>0$. The vectors converge in these norms. We will never need to identify the corresponding infinite field product in the thermal representation.

## The sharp one-dimensional cost

For completeness the smearing in (2) is the unique minimizer in the real vacuum norm completion of unit-integral tests supported on the indicated time interval, before the two mollifications. For $E\ge2$ and $R=1$ the relevant positive form on real tests is the real part of
$$
 V_E(f,h)=\frac1{\Gamma(2E)}
 \int_0^\infty x^{2E-1}\overline{\widehat f(x)}\,\widehat h(x)\,dx ,
 \qquad \widehat h(x)=\int e^{-ixt}h(t)\,dt.
$$
This is the Laplace boundary value of the unit vacuum kernel. Put $f=f_{E,1}^{\rm time}$. Then
$$
 \Re V_E(f,h)=K_E\int h(t)\,dt,\qquad
 V_E(f,f)=K_E=\frac{\sqrt\pi\,\Gamma(E+1)}{\Gamma(E+1/2)}
 \le C(1+E)^{1/2}
 \tag{5}
$$
for real smooth tests compactly supported in $(-1,1)$. Scaling the interval to radius $R$ multiplies the cost by $R^{-2E}$.

Here is a derivation avoiding an assumption on fractional-order boundary conditions. The beta integral gives
$$
 \widehat f(x)=\Gamma(E+1)(2/x)^E J_E(x).
$$
Equivalently this follows by the power series, integrating each even monomial. For $\Re z>0$ set
$$
 I(z)=\int_0^\infty x^{E-1}J_E(x)e^{-zx}\,dx.
$$
The same series integrated first for real $z>1$, followed by analytic continuation, gives
$$
 -I'(z)=\frac{2^E\Gamma(E+1/2)}{\sqrt\pi}(1+z^2)^{-E-1/2}.
$$
Analyticity in the right half-plane follows already from the Fourier integral for $\widehat f$. The derivative continues through the open segment $z=it$, $|t|<1$, and is real there. Consequently $\Re I(it)$ is constant there. Integrating the displayed derivative from zero to infinity gives $I(0)=2^{E-1}\Gamma(E)$. Substitute the Fourier transform in the pairing, insert $e^{-\epsilon x}$ first, and use the uniform boundary limit on the support of $h$. The resulting constant is $2^{2E-1}\Gamma(E+1)\Gamma(E)/\Gamma(2E)=K_E$.

To check finiteness in the norm one can use $J_E(x)=O_E(x^{-1/2})$ at large real $x$. Directly, $\sqrt{x}J_E(x)$ satisfies the unit-frequency oscillator equation perturbed by $(E^2-1/4)x^{-2}$, and the oscillator energy stays bounded on $x\ge1$ by Grönwall. Thus the norm integral has an integrable $O_E(x^{-2})$ tail. Compressing $f$ to a slightly smaller interval and then smoothing gives unit-integral smooth tests converging to it in this norm, by continuity of dilations in weighted $L^2$ and dominated convergence. This proves the second equality in (5) and the minimizing assertion by orthogonality. The upper bound on $K_E$ follows from Stirling and continuity.

For the actual source, time convolution and spatial averaging are contractions on vacuum vectors, since translations are unitary and the smearing measures are probabilities. A fixed power of the vacuum energy is absorbed by the Fourier decay of the time mollifier, uniformly in $E$. For the Gevrey version integrate by parts $n$ times using the derivative bound $C^{n+1}(n!)^s$, then choose $n$ of order $|x|^{1/s}$ with sufficiently small coefficient. Orthogonality of the primary kernels at separate spacetime points and (1) bound the left side of (4) by
$$
 C_j\sum_{E>0}\frac{K_E}{E^2}
  (r_b/(2R))^{2E} q_{E,N}
  \left|W_E/z_b^E\right|^2 .
$$
The strict radius margin absorbs all fixed powers of $E$. Use [the vacuum estimate](vacuum.md) for the first weight and [the positive phase moment](dispersion.md) for the second. Leaving half the radius margin unused proves the stated exponential tail.

## A local dilatation

Take a smooth compact time average of the dilatation charge cut off in space,
$$
 K=\int d^4y\, h(y^0)\xi(\mathbf y)y^\nu T_{0\nu}(y),
 \qquad \int h=1 .
 \tag{6}
$$
Choose the real smooth spatial cutoff to equal one on the intersection of the causal hull of the test support in (3) with the time slices used in (6), with positive extra margin. Equivalently take it one on a ball containing all points on those slices causally related to that fixed support. A larger compact ball suffices independently of $L,N$. Use the sign convention $i[K,\Phi_a(x)]=(E_a+x^\mu\partial_\mu)\Phi_a(x)$ in the tested region, reversing the sign of $K$ if necessary.

The physical input is the local stress-tensor Ward action of dilatations on the indicated fields, with smooth smearing and local commutativity. The cutoff version follows since differences of complete large charge integrals commute with the interior tests, and the conserved traceless current gives the same action at each time. One can use the integrated distributional Ward identity directly. No global dilatation generator on the infinite-volume thermal Hilbert space is assumed. This is an ordinary spacetime transformation, with no thermal supersymmetry. The thermal expectation of the derivative of a primary field vanishes by translation invariance, so
$$
 \langle i[K,Y_L(W)]\rangle_\beta
  =\sum_{0<E\le L} W_E a_{E,N}.
 \tag{7}
$$
In the fixed-rank limit $L\to\infty$ this is exactly $H_N^\gamma(z_b)-1$ for the first weight and $\mathcal D_N$ for the second. In particular this construction does not introduce a separate physical midpoint assumption for the first choice. It keeps the cancellations between the physical and continued terms and groups all equal dimensions as in the question.

## A positive off-diagonal condition

For Hermitian spacetime tests $A,B$ assume their physical thermal two-point functions have finite positive matrix spectral measures under simultaneous real-time translation of one test,
$$
 \langle A(t)B\rangle_\beta=\int e^{-it\omega}d\mu_{AB}(\omega),\qquad
 d\mu_{AB}(-\omega)=e^{-\omega}d\mu_{BA}(\omega).
$$
These are the usual KMS positivity and balance for the **smeared** fields, at $\beta=1$. For example they hold as transition sums at a canonical regulator. Define
$$
 \mathcal R(A)=\int_{\omega>0}(1-e^{-\omega})d\mu_{AA}(\omega),
 \qquad \mathcal R(Y_L)=\mathcal R(Y_{L,1})+\mathcal R(Y_{L,2}).
$$
This quadratic form drops all strictly static noise. At a Gibbs regulator it contains $|\rho_i-\rho_j||A_{ij}|^2$ once per pair with different energies. The commutator has no atom at zero. Taking its imaginary part on the positive half-axis and using matrix-measure Cauchy–Schwarz gives
$$
 |\langle i[A,B]\rangle_\beta|
 \le2\sqrt{\mathcal R(A)\mathcal R(B)} .
$$
Consequently the following two inequalities hold:
$$
\begin{aligned}
 |H_N^\gamma(z_b)-1|^2
 &\le4\mathcal R(K)\liminf_{L\to\infty}\mathcal R(Y_L(z_b^E)),\\
 |\mathcal D_N|^2
 &\le4\mathcal R(K/\sqrt{c_N})\liminf_{L\to\infty}
           \mathcal R(\sqrt{c_N}\,Y_L(z_b^E-u^E)).
\end{aligned}
\tag{8}
$$
Take these as limits of inequalities at finite $L$, with the zero-stress case following directly from (7). A further reduction is possible by taking the infimum separately over all compact tests inside the same fixed region which add zero to (7). This includes arbitrary smeared total derivatives of local fields, by translation invariance. No inverse Hamiltonian gap appears.

For comparison the normalized stress source $K/\sqrt{c_N}$ has rank-independent vacuum fluctuation by the protected stress two-point normalization $C_T=40c_N/\pi^4$ and the fixed smooth compact test. See [the normalization of the stress tensor][stress]. Equation (4) has the corresponding vacuum scale in (8). A polynomial bound on the first right hand side of (8) would prove the whole proposition. It still requires **thermal** control of the nonzero transitions. Vacuum vector convergence, even with the energy weights in (4), does not prove a bound in this thermal seminorm.

[ward]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/82f6441f5b6ac8367e445781603a415f4cf77dce/research/n4-bounce-116-astra-20261211/work/ward.md
[stress]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/small-ball-marginal-response.md#physical-marginal-normalization
