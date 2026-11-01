# Transverse screening difference

## Result

A second finite difference of the transverse Euclidean current response at three spatial momenta is positive, ultraviolet finite, and insensitive to the usual current contact terms. It bounds the positive transfer norm of the current after integrating along its polarization direction.

This gives a new sufficient observable for the local-transfer problem. It does not bound that observable by the zero-momentum physical-strip response in the research question. The missing dynamical estimate is now a positive, contact-free three-momentum bound, rather than an unrenormalized susceptibility or a generic scalar-amplitude estimate.

## Transverse screening representation

Use the vacuum-normalized current of the question, put \(\beta=1\), and choose spatial polarization \(j_1\). Write

\[
F_n(q^2)=G^E_{11}(\omega_n,\mathbf k),
\qquad \omega_n=2\pi n,
\qquad k_1=0,\quad |\mathbf k|^2=q^2.
\tag{1}
\]

The three-dimensional spatial rotation symmetry makes this the transverse scalar response. Quantizing in the \(x_2\) direction, \(j_1\) is tangential to the reflection plane. Pairing the compact momentum mode \(n\) with its adjoint mode \(-n\) gives a positive transfer spectral measure. Spatial rotation invariance then gives the three-dimensional Källén–Lehmann representation

\[
F_n(z)=P_n(z)+\int_{[0,\infty)}d\mu_n(x)
\left[
\frac1{x+z}-\frac1{x+z_*}
+\frac{z-z_*}{(x+z_*)^2}
\right],
\qquad d\mu_n\geq0,
\tag{2}
\]

with a fixed subtraction point \(z_*>0\) and an affine polynomial \(P_n\). The mass variable is \(x=M^2\). A transverse vector spectral numerator can be absorbed into the nonnegative measure. Equation (2) is a spatial spectral representation at each Matsubara frequency, not a single invariant-mass measure determining the full thermal correlator.

The spatial-transfer interpretation of thermal momentum analyticity is discussed in [Hou–Li–Liu–Ren, Section 2.3](https://arxiv.org/abs/1003.5462). For \(n\neq0\), causality and KMS give the screening support bound

\[
\operatorname{supp}\mu_n\subset[\omega_n^2,\infty).
\tag{3}
\]

The screening-mass bound and its causal proof are stated in [Caron-Huot–Moore, Section II, footnote 1](https://arxiv.org/abs/2209.02641). Positivity of the transfer measure excludes spectral support below that bound, including a continuum hidden behind its first singularity. No analogous positive gap is inferred for \(n=0\).

For a dimension-three current, the usual local short-distance extension allows contact polynomials of degree at most one in \(z=q^2\) at fixed \(n\). The vacuum measure grows as \(d\mu_n(x)\sim\mathrm{const}\,x\,dx\) at large \(x\); the local current OPE does not give worse ultraviolet growth. Thus two subtractions suffice at each fixed \(N,\lambda,n\). This does not assert a bound uniform in \(N\) on the thermal remainder or on the onset of the ultraviolet asymptotic regime.

The discussion assumes the standard local extension with the current's short-distance scaling degree, rather than adding arbitrary higher-derivative external-source counterterms. The finite difference below can equivalently be defined by a separated-position smearing that kills the allowed contact jet.

## Positive finite difference

For \(Q>0\), define

\[
\boxed{B_n(Q)=F_n(0)-2F_n(Q^2)+F_n(2Q^2).}
\tag{4}
\]

The physical momentum magnitudes are \(0,Q,\sqrt2Q\), all transverse to the polarization. The affine contact polynomial and the subtraction terms in (2) cancel. Therefore

\[
\boxed{
B_n(Q)=\int d\mu_n(x)\,
\frac{2Q^4}{x(x+Q^2)(x+2Q^2)}\geq0.}
\tag{5}
\]

The identity follows by putting

\[
\frac1x-\frac2{x+Q^2}+\frac1{x+2Q^2}
\]

over a common denominator. Unlike vacuum subtraction, (5) preserves positivity. Its kernel is \(O(x^{-3})\) at infinity, so the dimension-three current ultraviolet measure makes it integrable. For \(n\neq0\), (3) also controls the lower endpoint. The static quantity \(B_0\) needs an independent infrared condition, such as \(\int_{(0,1]}x^{-1}d\mu_0(x)<\infty\), with any massless distribution treated separately.

For the normalized vacuum frequency-space benchmark, evaluated at \(a=\omega_n^2\),

\[
F_n^{\mathrm{vac}}(q^2)=\frac{\pi^2}{12}(a+q^2)\log(a+q^2)
\quad\text{modulo an affine polynomial},
\]

and hence

\[
B_n^{\mathrm{vac}}(Q)=\frac{\pi^2}{12}
\left[a\log a-2(a+Q^2)\log(a+Q^2)
+(a+2Q^2)\log(a+2Q^2)\right].
\tag{5a}
\]

This is positive by convexity of \(x\log x\). It behaves as \(\pi^2Q^4/(12a)\) at large \(a\), while \(B_0^{\mathrm{vac}}=\pi^2Q^2\log2/6\), using \(a\log a\to0\). Changing the logarithm's scale adds only a cancelled affine term. This calculation illustrates that cancelling contact polynomials does not cancel the finite spectral-threshold moment in (14).

## Partially integrated transfer norm

At transfer separation \(s>0\), integrate the original current covariance along \(x_1\), set \(x_3=0\), and retain the \(n\)-th compact-frequency component. Its positive transfer norm is

\[
\begin{aligned}
\mathcal Q_n(s)
&=\int\frac{dk_2\,dk_3}{(2\pi)^2}
e^{ik_2s}F_n(k_2^2+k_3^2)\\
&=\frac1{2\pi}\int d\mu_n(x)K_0(s\sqrt x).
\end{aligned}
\tag{6}
\]

Contact terms have support at \(s=x_3=0\) and do not contribute. One can derive the second line either from the two-dimensional scalar propagator or by first integrating \(k_2\), obtaining \(e^{-s\sqrt{x+k_3^2}}/(2\sqrt{x+k_3^2})\), and then integrating \(k_3\). All spectral weights in (6) are nonnegative.

Define the finite kernel comparison constant

\[
A(s,Q)=\sup_{M>0}
\frac{K_0(sM)M^2(M^2+Q^2)(M^2+2Q^2)}{4\pi Q^4}.
\tag{7}
\]

At \(M\downarrow0\), the expression is \(O(M^2|\log M|)\); at infinity, exponential Bessel decay dominates its polynomial factor. It is continuous between the endpoints. Hence \(A(s,Q)<\infty\), and positivity gives

\[
\boxed{\mathcal Q_n(s)\leq A(s,Q)B_n(Q).}
\tag{8}
\]

The constant is independent of \(N\), \(\lambda\), and \(n\). For a nonstatic mode one may improve it by restricting the supremum in (7) to \(M\geq|\omega_n|\).

### Explicit bound

The integral representation of \(K_0\), together with \(\cosh t\geq1+t^2/2\), gives

\[
K_0(y)\leq\sqrt{\frac\pi{2y}}e^{-y}.
\]

For \(p>1/2\), put

\[
c_p=\sqrt{\frac\pi2}
\left(p-\frac12\right)^{p-1/2}e^{-(p-1/2)}.
\]

Then \(\sup_{y>0}y^pK_0(y)\leq c_p\), and

\[
A(s,Q)\leq\frac1{4\pi}
\left[\frac{c_6}{Q^4s^6}
+\frac{3c_4}{Q^2s^4}+\frac{2c_2}{s^2}\right].
\tag{9}
\]

In particular, choosing \(Q=1/s\) gives the convenient rigorous bound

\[
A(s,1/s)<\frac{5.618}{s^2}.
\tag{10}
\]

This coarse numerical constant is obtained by evaluating the explicit right side of (9), not by assuming the location of the exact supremum. On any compact interval \(s\in[s_0,s_1]\subset(0,\infty)\), one fixed \(Q\) makes (9) uniform.

## Sum over compact frequency

Define the nonstatic positive quantities as monotone sums,

\[
\mathcal Q_{\mathrm{ns}}(s)=\sum_{n\neq0}\mathcal Q_n(s),
\qquad
\mathcal B_{\mathrm{ns}}(Q)=\sum_{n\neq0}B_n(Q).
\]

If the latter is finite, Tonelli's theorem and (8) give

\[
\boxed{
\mathcal Q_{\mathrm{ns}}(s)
\leq A(s,Q)\mathcal B_{\mathrm{ns}}(Q).}
\tag{11}
\]

Restoring \(\beta\) puts a factor \(1/\beta\) in both Matsubara sums. The same statement includes \(n=0\) whenever its infrared contribution is finite. A less restrictive sufficient condition uses the improved constants \(A_n(s,Q)\), with the supremum in (7) restricted according to (3), and requires only \(\sum_n A_n(s,Q)B_n(Q)<\infty\).

The leading vacuum term in the momentum-space ultraviolet expansion gives \(B_n(Q)\sim\pi^2Q^4/(12\omega_n^2)\) at large nonzero \(|n|\). Faster-decaying thermal terms are expected from the current OPE. This identifies the expected summable behavior but is not being used as a uniform remainder theorem. To use (11) for a planar normal-family argument, one must actually establish a bound such as \(\sup_N\mathcal B_{\mathrm{ns},N}(Q)<\infty\), or its weighted version.

When all static and infrared limits are justified, the full sum has an equal-time representation. Choosing the three momenta along \(x_2\),

\[
\mathcal B(Q)=\int d^3x\,
\left[1-2\cos(Qx_2)+\cos(\sqrt2Qx_2)\right]
G^E_{11}(0,\mathbf x).
\tag{12}
\]

The bracket equals \(Q^4x_2^4/12+O(x_2^6)\) near the origin. Multiplication by the current's \(O(|\mathbf x|^{-6})\) short-distance singularity is therefore integrable in three spatial dimensions. This explains the ultraviolet finiteness directly without assigning a finite value to the coincident susceptibility. The bracket changes sign away from the origin; positivity of (12) follows from (5), not from pointwise positivity of its position-space integrand. Large-distance convergence remains a separate issue.

As a normalization check, the zero-temperature current with \(C_J=1\) has, modulo contact terms,

\[
\int d^3x\,e^{-i\mathbf k\cdot\mathbf x}
G^{E,\mathrm{vac}}_{11}(0,\mathbf x)
=\frac{\pi^2}{18}|\mathbf k|^3,
\qquad k_1=0.
\]

Consequently its finite difference is

\[
\mathcal B_{\mathrm{vac}}(Q)
=\frac{\pi^2}{9}(\sqrt2-1)Q^3>0.
\tag{13}
\]

The thermal difference \(\mathcal B-\mathcal B_{\mathrm{vac}}\) is signed; no positive inequality for it is claimed.

## Relation to the current sum rule

All three momentum modes in (4) satisfy the transverse condition in [current-fsum.md](current-fsum.md). Their formal canonical double commutator has the same gradient/potential energy structure and no scalar-amplitude term. It is nevertheless incorrect to infer that their continuum first-moment combination vanishes. The exact normalized vacuum spectral function already gives a nonzero finite residual:

\[
\rho_{\mathrm{vac}}(\omega,k)
=\frac{\pi^3}{6}(\omega^2-k^2)\theta(\omega-|k|),
\qquad \omega>0.
\]

Its three-momentum combination is \(\pi^3/6\) times \(\omega^2\) on \(0<\omega<Q\), \(2Q^2-\omega^2\) on \(Q<\omega<\sqrt2Q\), and zero above \(\sqrt2Q\). Therefore

\[
\boxed{
\int_0^\infty\frac{d\omega}{\pi}\,\omega
\left[\rho_{\mathrm{vac}}(\omega,0)-2\rho_{\mathrm{vac}}(\omega,Q)
+\rho_{\mathrm{vac}}(\omega,\sqrt2Q)\right]
=\frac{\pi^2Q^4}{12}.}
\tag{14}
\]

The two intervals each contribute \(Q^4/4\) before multiplication by \(\pi^2/6\). The residual agrees with the leading large-\(|\omega_n|\) coefficient of \(B_n\) quoted above. A formal momentum-independent bare energy identity misses a surviving regulator or Schwinger-term contribution in this continuum combination.

A zero first moment for the vacuum-subtracted thermal combination would require its own OPE falloff and signed-integral convergence argument. It is not established here. More generally, the physical-frequency combination is signed, and the positivity in (5) concerns the spatial screening representation; it cannot be transferred to that frequency integrand. The three-momentum observable remains positive and ultraviolet finite, but a useful thermal energy estimate must retain (14) and all further regulator terms.

## Domain and observable limitation

The zero-momentum strip data in the research question do not determine \(F_n(Q^2)\) or \(F_n(2Q^2)\). Nothing above proves that \(\mathcal B\) is bounded by those data. The result instead isolates a finite, positive three-momentum observable whose uniform control would suffice for a partially integrated transfer norm.

Partial spatial integration also requires attention to the prescribed ball limit. Integrating over \(x_1\) first need not reproduce a three-dimensional ball integral when static power-law tails survive. The massless derivative-current example in [gaussian-local-comparison.md](gaussian-local-comparison.md) makes this precise. Nonstatic screening removes that particular large-distance problem, but identifying the reconstructed response with the target still requires the justified nonstatic projection and the retained static integration constants described in [nonstatic-current-projection.md](nonstatic-current-projection.md).

Finally, the partially integrated operator is nonlocal along \(x_1\). It has causal support in the remaining spacetime coordinates and retains spatial reflection positivity, but it must not automatically be treated as a local primary of a three-dimensional CFT. A thermal angular inversion for that partial integral would require its own short-distance expansion and convergence control. The established result is the screening-norm comparison (8)–(11), not the desired bounce-neighborhood continuation.

## Attempt at a uniform bound

The following calculations pursue the canonical route further. They do not establish a uniform bound for \(\mathcal B\) in SYM.

### A positive total-variation reduction

Put

\[
\Delta\rho_Q(\omega)
=\rho(\omega,0)-2\rho(\omega,Q)+\rho(\omega,\sqrt2Q),
\qquad
V_Q=\int_0^\infty\frac{d\omega}{\pi}\,
\omega|\Delta\rho_Q(\omega)|.
\tag{15}
\]

If \(V_Q<\infty\) and the contact-free frequency dispersion relation is implemented consistently, then

\[
0\leq B_n(Q)\leq\frac{V_Q}{\omega_n^2},\qquad n\neq0.
\]

Summing gives the sharper sufficient condition

\[
\boxed{\mathcal B_{\mathrm{ns}}(Q)
:=T\sum_{n\neq0}B_n(Q)\leq\frac{V_Q}{12T}.}
\tag{16}
\]

Equivalently, absolute convergence permits summing the dispersion kernels first:

\[
\mathcal B_{\mathrm{ns}}(Q)
=\int_0^\infty\frac{d\omega}{\pi}\,
\Delta\rho_Q(\omega)
\left[\frac12\coth\frac{\omega}{2T}-\frac T\omega\right].
\]

The bracket lies between zero and \(\omega/(12T)\). This follows from the partial-fraction expansion of \(\coth x\), which implies \(0\leq\coth x-x^{-1}\leq x/3\). Therefore a uniform bound on the single positive quantity \(V_Q\) would suffice in (11). The signed first moment (14), or its thermal analogue, does not bound this total variation.

### Physical frequency positivity fails

The distinction is present in ordinary current dynamics. In the collisionless soft limit of a free massless charged gas, linearized kinetic response gives the transverse Landau spectral density

\[
\rho_T^{\mathrm{hard}}(\omega,k)
=2\pi m_D^2\omega
\int\frac{d\Omega_{\mathbf v}}{4\pi}
v_1^2\delta(\omega-kv_2)
=\frac{\pi m_D^2}{2}\frac\omega k
\left(1-\frac{\omega^2}{k^2}\right)
\theta(k-\omega),
\tag{17}
\]

where \(m_D^2>0\) denotes the positive charge-weighted thermal momentum integral, and polarization 1 is transverse to momentum along 2. The angular integral directly gives the second equality. At \(\omega=Q/2\), the combination in (15) has hard contribution

\[
\Delta\rho_Q^{\mathrm{hard}}(Q/2)
=\frac{\pi m_D^2}{2}
\left[-\frac34+\frac{7}{16\sqrt2}\right]<0.
\tag{18}
\]

The zero-momentum timelike pair-creation contribution is subleading in the free-gas soft limit \(Q/T\to0\). Thus screening positivity of \(B_n\) does not imply a positive physical-frequency measure. This is a controlled weak-coupling diagnostic, not a counterexample at the large finite couplings in the research question.

There is also an algebraic reason that a direct positive canonical sum rule is unavailable. Eliminating the leading current vacuum divergences with a finite combination \(\sum_i c_iF_n(k_i^2)\) requires \(\sum_i c_i=\sum_i c_ik_i^2=0\). A nonzero such combination must have coefficients of both signs. Positivity of each individual physical-frequency density cannot, by itself, preserve positivity after that cancellation. Equation (18) shows that additional dynamics do not automatically restore it.

### Gauge-covariant transverse curl bound

For one charged scalar pair, use

\[
J_i^B=q\operatorname{Tr}(XD_iY-YD_iX).
\]

The curl has the exact local form

\[
\partial_jJ_i^B-\partial_iJ_j^B
=2q\operatorname{Tr}
\left(D_jX D_iY-D_iX D_jY
\mathbin{\pm}g[X,Y]F_{ji}\right),
\tag{19}
\]

where the curvature sign follows the convention for \([D_j,D_i]\) and is irrelevant to the bound. Take a momentum along \(j\), with \(k_i=0\), and assume boundary terms vanish. Frobenius Cauchy–Schwarz gives

\[
|k|\,|J_i^B(k)|\leq2|q|V_B^{(ij,XY)},
\tag{20}
\]

where the positive coordinate energy is

\[
V_B^{(ij,XY)}=\frac12\int d^3x\,
\left[|D_jX|^2+|D_iY|^2+|D_iX|^2+|D_jY|^2
+g^2|[X,Y]|^2+|F_{ji}|^2\right].
\]

This retains gauge curvature and avoids inverse scalar masses or scalar amplitudes. At a coordinate cutoff it is a multiplication-operator inequality, so squaring safely bounds \(J_i^B(k)^\dagger J_i^B(k)\) by \(4q^2(V_B^{(ij,XY)})^2/k^2\). It is not legitimate to replace this square by the full Hamiltonian square solely from a quadratic-form inequality \(V_B\leq H_B\): squaring is not operator monotone.

Even if an energy-moment comparison is supplied, this bound loses the required connected color and volume counting. An extensive energy has mean of order \(N^2\), so a crude second-moment estimate is of order \(N^4\); current normalization removes only \(N^2\). A shifted finite difference with three nonzero momenta can avoid the \(k=0\) denominator in (20), but cannot repair that loss.

The canonical route has therefore reached a specific unresolved estimate: control the finite total variation (15), or a genuinely connected transverse-current fluctuation, with order-\(N^2\) unnormalized scaling while retaining the continuum vacuum residual. Neither the positive screening representation nor the mass-free curl identity supplies that estimate on its own.
