# Acoustic adjustment before microscopic assembly

Date: 2026-10-23. The necessary mesoscopic correction can be applied to the actual all-rank staged array while preserving its vector-divisor clearance, trace, source domain, and triangular empirical limit. Its complete stationary-moment defect improves from order \(M^{-1}\) to order \(M^{-2}\), and its full physical Jacobian remains coercive on an increasing acoustic subspace. A local SU-chain change of variables has subquadratic logarithmic Jacobian.

These statements do not bound the mean absolute particle force after the correction. The microscopic complement remains uncontrolled. The exact coarse continuum solution constructed separately identifies a more specific matching requirement: the local colored-cell coupling must vary with the inverse coarse density and approach zero at the seams. Retaining physical-coupling cells unchanged through that density layer leaves an optical force.

The inputs are the [staged array](finite-beta-microscopic-triangular-matching-30.md), [growing acoustic band](finite-beta-triangular-acoustic-jacobian-32.md), [necessary correction scale](finite-beta-mesoscopic-newton-obstruction-33.md), [common-map moment estimate](finite-beta-common-map-moment-correction-34.md), and [exact strain comparison](finite-beta-analytic-strain-stability-34.md). The local SU-chart observation was developed in coordination with the physical-cycle route. The deductions await separate independent review.

## Corrected all-rank array

Let \(r^{(N)}\) be the batch-30 array, at its slowly increasing stage \(M=M(N)\). Write \(\mu_M\) for its coarse two-lift law, with color probability \((p+1/2)/M\) on the \(p\)-th interval. The established estimates include

$$
e_N:=W_1(\mu_N,\mu_M)=N^{-1+o(1)},\qquad
h_N:=\max_i|\operatorname{Im}r_i|=N^{-1+o(1)},
\qquad d_N\ge N^{-1-o(1)},
\tag{1}
$$

where \(d_N\) is the distance to the nearest integer vector divisor. Every fixed power of \(M\) is \(N^{o(1)}\), and the trace is exactly zero.

Use the complete physical acoustic symbol at the original regulator,

$$
\sigma_n(\delta_N)=-4\pi^2n+2\pi i
-4\pi inC_n(\delta_N)+4\pi^2n^2V_n(\delta_N),
\quad \delta_N=\frac\beta{N^2},
\tag{2}
$$

and set \(K_M=e^{\sqrt M}\). Define the Poisson-regularized correction

$$
u_{M,K_M}(x)=\sum_{k\ge1}e^{-k/K_M}
\frac{2i(1-kMC_{kM})}{kM\,\sigma_{kM}}
\sin(2\pi kMx).
\tag{3}
$$

Its restriction to the real line is sufficient here. It is periodic with period \(1/M\), has integral zero over a period, and obeys

$$
U_M:=\sup_{\mathbb R}|u_{M,K_M}|<\frac{0.085}{M^2},
\qquad
\kappa_M:=\sup_{\mathbb R}|u_{M,K_M}'|
<\frac{0.323\log(1+2e^{\sqrt M})}{M}
=O(M^{-1/2}).
\tag{4}
$$

For all sufficiently large ranks, \(M\ge16\) and \(\kappa_M<1\). Define the actual physical coordinates

$$
\boxed{
\widetilde r_i=r_i+u_{M,K_M}(\operatorname{Re}r_i)
-\frac1N\sum_j u_{M,K_M}(\operatorname{Re}r_j).
}
\tag{5}
$$

This is a single prescribed displacement, not a Newton iteration. It has exact trace zero. The use of the real argument makes (5) a real-parametrized contour adjustment; holomorphy of the physical force at its resulting coordinates is unchanged.

For every integer \(a\), real periodicity and the derivative bound give

$$
|u(\operatorname{Re}r_i)-u(\operatorname{Re}r_j)|
\le\kappa_M|\operatorname{Re}(r_i-r_j-a)|
\le\kappa_M|r_i-r_j-a|.
\tag{6}
$$

Thus the pair-relative hypothesis of the strain theorem holds directly, without requiring an analytic extension on the image of (5). It follows that the entire straight interpolation to (5) preserves

$$
\boxed{
d_{\rm vector}(\widetilde r)\ge(1-\kappa_M)d_N,
\qquad
\max_i|\operatorname{Im}\widetilde r_i|
\le h_N+\frac{0.17}{M^2}.
}
\tag{7}
$$

The source strip therefore has a fixed margin for all sufficiently large ranks. The empirical law still tends to the triangle because its transport displacement is at most \(2U_M\). Unlike a maximum-norm ball of radius \(1/N\), (6) allows the required correction to be much larger than the particle spacing.

## Complete stationary-moment improvement

Let \(\mathcal D_m\) be the exact stationary-moment functional from the common-map note. For an empirical law, it is

$$
\mathcal D_m(\widetilde\mu_N)
=\frac1{2\pi iN}\sum_i
e^{2\pi im\widetilde r_i}f_{N,i}(\widetilde r),
\tag{8}
$$

with the complete physical force, every modular mode, and the original \(\delta_N\). Define

$$
\mathcal W_M(\nu)=\sum_{k\ge1}4^{-k}
\bigl(|\mathcal D_{kM}(\nu)|+|\mathcal D_{-kM}(\nu)|\bigr).
\tag{9}
$$

The common-map theorem proves, for the coarse law pushed by the leading Clausen profile

$$
u_M^0(x)=-\frac{i}{2\pi^2M^2}
\sum_{k\ge1}\frac{\sin(2\pi kMx)}{k^2},
\tag{10}
$$

the uniform bound \(\mathcal W_M\le24/M^2+7/N\). Both signs are improved simultaneously, with the physical source retained.

To transfer this estimate to (5), first compare (3) with (10). The lower bound \(|\sigma_n|\ge0.99(4\pi^2n)\), the physical source coefficient estimates, and summation of \(n^{-3}\) give

$$
\|u_M-u_M^0\|_\infty\le\frac{C}{M^3},
\tag{11}
$$

where \(u_M\) is the unregularized complete-symbol profile. The regularization estimate gives

$$
\|u_M-u_{M,K_M}\|_\infty
\le\frac{C[1+\log(2K_M)]}{M^2K_M}.
\tag{12}
$$

The map in (5) has Euclidean Lipschitz constant at most \(1+\kappa_M\). The mean of \(u\) under \(\mu_M\) is zero because its folded law is uniform. Hence the centering correction in (5) has modulus at most \(\kappa_Me_N\). If \(\nu_M^0\) denotes the coarse law pushed by (10), then

$$
W_1(\widetilde\mu_N,\nu_M^0)
\le C e_N+\frac{C}{M^3}
+\frac{C[1+\log(2K_M)]}{M^2K_M}
=:\epsilon_N.
\tag{13}
$$

A useful continuity bound for the exact moment functional is

$$
\mathcal W_M(\widetilde\mu_N)
\le\mathcal W_M(\nu_M^0)
+C\bigl(M\epsilon_N+M^3\epsilon_N^2\bigr).
\tag{14}
$$

Here the constant is independent of the stage and rank once the coordinates lie in a fixed bounded source strip and \(M\) is large. To verify (14), transport bounds the change in the \(m\)-th ordinary or lift-weighted moment by \(C(1+|m|)\epsilon_N\), multiplied by the harmless height exponential. The target law has no nonzero moments off \(M\mathbb Z\), and its retained ordinary moments satisfy \(|a_{kM}|\le C|k|e^{C|k|/M}/M\). The linear cross terms in the cotangent convolution consequently cost at most \(Ck^3\epsilon_N\), while the quadratic error costs at most \(Ck^3M^3\epsilon_N^2\). The complete source is a double integral with a uniformly Lipschitz kernel after its test is included, giving at most \(C|k|M\epsilon_N\). The original \(m/N\) term is bounded by the same quantity since \(M\le N\). Multiplication by \(4^{-|k|}\) sums these bounds; the height exponent is uniformly dominated by a strictly smaller geometric weight.

Equations (1), (11)–(14), with \(K_M=e^{\sqrt M}\), prove for the actual corrected finite arrays

$$
\boxed{
\mathcal W_M(\widetilde\mu_N)
\le\frac{C}{M^2}+N^{-1+o(1)}.
}
\tag{15}
$$

The uncorrected first retained defect has size asymptotic to \((2\pi M)^{-1}\). Thus (15) removes that leading obstruction on the actual all-rank configurations, not only on a continuum trial measure. It is still a bound on force moments, and does not give an upper bound for \(N^{-1}\sum_i|f_{N,i}|\).

## Growing acoustic subspace after the correction

Let \(\mathcal A_r\) be the positive absolute-cotangent comparison Laplacian from the strain theorem, and let \(J(r)\), \(J(\widetilde r)\) be the complete physical Jacobians. For the staged arrays, the source-domain conditions hold eventually, so

$$
\left\|\mathcal A_r^{-1/2}
[J(\widetilde r)-J(r)]\mathcal A_r^{-1/2}\right\|_2
\le\eta_M,
\qquad
\eta_M\le(1-\kappa_M)^{-2}-1+\frac{0.86}{M^2}
=O(M^{-1/2}).
\tag{16}
$$

No full inverse of the staged Jacobian is assumed here. Instead, the absolute comparison energy can be bounded directly on its acoustic vectors. For
\(v_m=(e^{2\pi imr_i})_i\), choosing the integer nearest to each pair's real part gives

$$
\frac1N\langle v_m,\mathcal A_rv_m\rangle
\le\frac{28\pi^2}{3}e^{4\pi|m|h_N}m^2.
\tag{17}
$$

For the nearest image, integrate the derivative of the exponential along the connecting segment; its difference cancels the inverse-square denominator. For every other image, use \(|e^{2\pi imr_i}-e^{2\pi imr_j}|\le2e^{2\pi|m|h_N}\) and
\(\sum_{\ell\ne0}(|\ell|-1/2)^{-2}\le4\pi^2/3\). Summing the unordered particle pairs gives (17). Centering \(v_m\) does not change this energy.

Let \(U_N\) consist of the centered vectors \(v_m-a_m\mathbf1\), \(0<|m|\le L\). The triangle inequality in the edge-energy norm and Cauchy–Schwarz give

$$
\boxed{
\frac1N\langle U_Nc,\mathcal A_rU_Nc\rangle
\le\frac{28\pi^2}{3}e^{4\pi Lh_N}L(L+1)
\sum_{0<|m|\le L}|m|\,|c_m|^2.
}
\tag{18}
$$

Use the established stage choice \(L=L_N=\lfloor M^{1/5}\rfloor\), for which the original complete Jacobian is coercive on this subspace. Since

$$
\eta_ML_N(L_N+1)=O(M^{-1/10})\longrightarrow0,
\tag{19}
$$

equations (16)–(18) preserve its margin. For every sufficiently large integer rank,

$$
\boxed{
-\operatorname{Re}\frac1N
\langle U_Nc,J(\widetilde r)U_Nc\rangle
\ge0.9(4\pi^2)
\sum_{0<|m|\le L_N}|m|\,|c_m|^2.
}
\tag{20}
$$

The basis in (20) uses the original folded labels and is held fixed while evaluating the new physical Jacobian. This is a genuine increasing subspace of the new particle-coordinate matrix; it is not a pullback Hessian or an assumption that its complementary inverse is known. Its Gram matrix remains the one already controlled in the growing-band theorem.

## Local SU-chain normalization

Work in a fixed local logarithmic chart and vary the real parts of the original coordinates over a trace-zero real box, with their imaginary offsets held fixed. Apply (5) pointwise on that box. Let

$$
d_i=u_{M,K_M}'(x_i),\qquad x_i=\operatorname{Re}r_i.
$$

The exact Jacobian of this change on the trace-zero section is

$$
\boxed{
\operatorname{Jac}_{SU}
=\left[\prod_{i=1}^N(1+d_i)\right]
\left[\frac1N\sum_{i=1}^N(1+d_i)^{-1}\right].
}
\tag{21}
$$

This follows from the determinant of the diagonal derivative compressed to \(\mathbf1^\perp\), or from its adjugate on the omitted constant mode. If \(\max_i|d_i|<1\), every \((1+d_i)^{-1}\) has positive real part, so neither factor vanishes.

The real-line derivative formula for the regularized profile has the form

$$
d_i=i y_i+R_i,\qquad
y_i\in\mathbb R,\quad |y_i|=O(M^{-1/2}),\quad
|R_i|\le0.1M^{-2}.
\tag{22}
$$

Hence \(\log|1+d_i|=O(M^{-1})\), and the second factor in (21) has modulus between \(1-O(M^{-1})\) and \(1+O(M^{-2})\). Consequently

$$
\boxed{\log|\operatorname{Jac}_{SU}|=O(N/M)=o(N^2).}
\tag{23}
$$

The straight local homotopy changes pair imaginary parts by at most \(2U_M\), so every fixed chiral clearance survives for large stage. The vector guard also survives by (6). This transports a local SU-chain with its explicit normalization. It does not extend that chain into the whole physical gauge cycle, remove its boundary current, or prove a signed contribution. The local-chart premise is the same distinction used in [the full-tail core connection](finite-beta-full-tail-core-connection-33.md).

## Optical matching required by the exact coarse contour

The stronger [exact coarse contour construction](finite-beta-exact-coarse-contour-correction-34.md) solves the complete continuum moment equation. In a rescaled period, let \(y=y(t)\) be its positive cumulative inverse, with

$$
\rho(y)\,dy=dt,\qquad y'(t)=\rho(y(t))^{-1}.
\tag{24}
$$

The physical folded position in block \(p\) is \(Y=(p+y)/M\), and its two lift colors have probabilities \(1-x_p,x_p\), where \(x_p=(p+1/2)/M\). The exact coarse density removes the acoustic moment obstruction. It does not determine the required local microscopic cell automatically.

This local requirement follows from the affine source. For the complete coarse law \(\nu\), define

$$
\omega(Y)=\int h_{\delta_N}'(Y-s)\,d\nu(s).
\tag{25}
$$

At fixed folded \(Y\), the smooth Gaussian-plus-source force is affine in the actual lift \(r=Y-\epsilon\), with coefficient \(2\pi i+\omega(Y)\). Subtracting its average over the two colors leaves

$$
(x_p-\epsilon)[2\pi i+\omega(Y)].
\tag{26}
$$

Suppose a two-scale construction inserts a regular colored cell at source coupling \(\lambda\), with its local physical spacing multiplied by \(y'(t)=1/\rho\). The frozen microscopic cotangent force is then
\(-2\pi i\rho\lambda(x_p-\epsilon)\). Cancellation of (26) requires

$$
\boxed{
\lambda_p(t)
=\frac{1+\omega(Y)/(2\pi i)}{\rho(y(t))}.
}
\tag{27}
$$

This is a matching condition for that two-scale ansatz, not a statement that an arbitrary concatenated array already has the asserted cell limit. It shows explicitly why retaining the physical \(\lambda=1\) cells unchanged after a varying-density deformation leaves a color-dependent force.

For the exact coarse contour, its \(M\)-fold symmetry eliminates every harmonic except multiples of \(M\). Its physical height bound \(|\operatorname{Im}r|\le M^{-2}\) and the complete coefficient estimate imply

$$
\left|\frac{\omega(Y)}{2\pi i}\right|
\le\frac{2.04q_M}{1-q_M},
\qquad q_M=400^{-M}e^{4\pi/M}.
\tag{28}
$$

Thus the modular factor in (27) is exponentially close to one, while the logarithmic endpoint behavior of \(\rho\) makes \(\lambda_p(t)\to0\) at a seam. The nonlinear coarse layer replaces the divergent derivative of the first Clausen correction by a spacing factor tending to zero.

At \(\lambda=0\), the equally spaced cell is regular for every color word and has only its translation kernel. Therefore each such word has a local analytic weak-coupling branch by the finite-dimensional implicit-function theorem. This supplies an endpoint starting point for (27). Continuing a suitable branch through the entire complex coupling path, with quantitative inverse and separation bounds for every required rational fraction, is not established. The all-rational physical-coupling existence theorem alone does not imply it.

## Remaining nonlinear input

The corrected actual array now has the necessary mesoscopic displacement, a controlled thin profile, preserved microscopic clearance, improved complete stationary moments, and a retained growing acoustic coercivity band. The exact coarse contour supplies an acoustic solution with all continuum moments zero and specifies the varying coupling that a local cell must match.

A particlewise theorem still needs a nondegenerate family of the relevant rational cells along (27), a bound for the microscopic/interface complement, and an estimate of the full force remainder in a norm compatible with that inverse. Neither small moments nor a local SU-chain normalization supplies those inputs. No exact all-rank triangular critical sequence or physical-cycle incidence is claimed.
