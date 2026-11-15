# Stubbed cubic string vertex bound

Published three-string local coordinates give an explicit weighted oscillator bound for a flat Type-II NSNS cubic surface vertex. The matter Gaussian, the native superghost Gaussian, and the finite picture-changing insertions can all be bounded. The estimate includes every oscillator occupation and massive level, and yields the weighted column sum needed in [the nonlinear massive-field theorem](nonlinear-massive-response.md). A second calculation bounds two fixed massless RR inputs with an arbitrary NSNS output, without a general Ramond zero-mode estimate.

These are oscillator bounds at fixed momentum data, uniform on compact sets of those data. The subsequent [momentum and source theorem](cubic-momentum-source-bound.md) completes the flat analytic Sobolev convolution estimate and gives an unstubbed bound for two fixed inputs into NSNS output. A resummed finite RR background and the physical source map on the black brane remain separate. In particular these results are not an exterior IIB interaction bound inferred from a flat-space mass gap.

## Actual cubic local coordinates

Use the cyclic Möbius coordinate maps of [Erler–Konopka–Sachs, 1704.01210, section 3.1, Eqs. (3.38)–(3.42)](https://arxiv.org/html/1704.01210#S3.SS1):

\[
f_0(\xi)=\frac{2q\xi}{3+q\xi},
\qquad f_1(\xi)=\frac{3-q\xi}{3+q\xi},
\qquad f_\infty(\xi)=\frac{q\xi+3}{2q\xi},
\qquad q=e^{-\ell}.
\tag{1}
\]

Here \(\ell\) is the stub length. These are concrete surface data from a closed-string-field vertex, not a model oscillator matrix. The same bosonic surface data can be used in the NSNS Type-II construction of [1403.0940, section 5](https://arxiv.org/html/1403.0940#S5), which adds the required left- and right-moving picture-changing operators.

For example, the off-diagonal free-boson bidifferential is

\[
\frac{f_0'(\xi)f_1'(\eta)}{[f_0(\xi)-f_1(\eta)]^2}
=-\frac{4q^2}{[3-q\xi-q\eta-q^2\xi\eta]^2}.
\tag{2}
\]

The other pairs have the same bound by permutation covariance. The same-leg regular part vanishes because each map is Möbius. If \(|\xi|,|\eta|\leq R\) and \(s_0=qR<1\), the denominator has magnitude at least \((1-s_0)(3+s_0)\).

In normalized oscillator variables \(a_m=\alpha_m/\sqrt m\), the standard Neumann contour formula, e.g. [hep-th/0211010, Eq. (4.5)](https://arxiv.org/pdf/hep-th/0211010), and Cauchy's estimate give

\[
\boxed{
|N^{ab}_{mn}|\leq C_B\frac{R^{-m-n}}{\sqrt{mn}},
\qquad
C_B=\frac{4s_0^2}{(1-s_0)^2(3+s_0)^2},
\quad m,n\geq1.
}
\tag{3}
\]

The NS-fermion kernel \(\sqrt{f_a'f_b'}/(f_a-f_b)\) similarly gives

\[
\boxed{
|W^{ab}_{rs}|\leq C_F R^{-r-s},
\qquad
C_F=\frac{2s_0}{(1-s_0)(3+s_0)},
\quad r,s\in\mathbb N+\frac12.
}
\tag{4}
\]

Again the same-leg regular blocks vanish. These estimates are uniform over the oscillator indices and are derived from the actual coordinate kernels.

## Infinite oscillator norm

Define

\[
L_R=-\log(1-R^{-2}),
\qquad F_R=\frac{R^{-1}}{1-R^{-2}}.
\]

For the full three-leg matrix of one bosonic coordinate, the block operator and Hilbert–Schmidt norms obey

\[
\|N\|\leq q_B:=2C_BL_R,
\qquad
\|N\|_{\rm HS}^2\leq H_B:=6C_B^2L_R^2.
\tag{5}
\]

The factor six counts the ordered off-diagonal string pairs. The fermion matrix obeys

\[
\|W\|_{\rm HS}^2\leq H_F:=6C_F^2F_R^2.
\]

When \(q_B<1\), the bosonic Gaussian is a Hilbert-space vector. Takagi factorization, first at finite oscillator cutoff and then by Hilbert–Schmidt convergence, gives

\[
\left\|\exp\!\left(\frac12a^\dagger Na^\dagger\right)|0\rangle\right\|
=\det(1-N^\dagger N)^{-1/4}
\leq\exp\!\left[\frac{H_B}{4(1-q_B^2)}\right].
\tag{6}
\]

The fermionic Gaussian satisfies

\[
\left\|\exp\!\left(\frac12b^\dagger Wb^\dagger\right)|0\rangle\right\|
=\det(1+W^\dagger W)^{1/4}
\leq e^{H_F/4}.
\tag{7}
\]

The auxiliary oscillator norm treats target-space polarizations with a positive coefficient norm; it is not a claim of positivity of a covariant BRST inner product.

For the explicit choice \(q=1/8\), \(R=2\), one has \(s_0=1/4\),

\[
C_B=\frac{64}{1521},\qquad C_F=\frac8{39},
\]

\[
q_B<0.024210,
\qquad H_B<0.000880,
\qquad H_F<0.112207.
\]

Ten bosonic coordinates and ten NS fermions in each chirality therefore give

\[
\boxed{
\|V_{\rm matter}\|
\leq\exp\left[
20\frac{H_B}{4(1-q_B^2)}+20\frac{H_F}{4}
\right]<1.76021.
}
\tag{8}
\]

This is a bound on the whole oscillator tensor. It has no oscillator-level cutoff. It excludes the zero-mode momentum factor, ghosts, PCOs, and the overall string coupling.

## Weighted level sum and cubic column bound

Let \(N_a\) denote the nonnegative oscillator grade of a normalized one-string matter state. Write \(v_{abc}\) for the coefficients of the three-string matter tensor, and define

\[
K_t=\left\|e^{t(N_1+N_2+N_3)}V_{\rm matter}\right\|.
\]

The preceding determinant bound applies with \(R_t=Re^{-t}\) replacing \(R\) in \(L_R,F_R\), while keeping the constants \(C_B,C_F\) obtained from the original contour. In particular \(K_t<\infty\) whenever \(R_t>1\) and \(2C_BL_{R_t}<1\).

Choose level weights \(w_a=e^{aN_a}\), \(a\geq0\), and a positive slack \(\eta\) for which \(t=a+\eta\) is admissible. Cauchy–Schwarz in the output state gives

\[
\boxed{
\sup_{b,c}\frac{\sum_a w_a|v_{abc}|}{w_bw_c}
\leq Z(\eta)^{1/2}K_{a+\eta},
}
\tag{9}
\]

where

\[
Z(\eta)=\sum_a e^{-2\eta N_a}
=\prod_{m\geq1}(1-e^{-2\eta m})^{-g_B}
\prod_{r\in\mathbb N+1/2}(1+e^{-2\eta r})^{g_F}.
\tag{10}
\]

For the unconstrained closed NSNS matter Fock space, \(g_B=g_F=20\). Level matching and GSO restrictions only reduce the counted space. Integral bounds on the logarithms of the partition products give

\[
\log Z(\eta)\leq\frac{\pi^2(2g_B+g_F)}{24\eta}<\infty.
\tag{11}
\]

Thus the estimate includes the complete level degeneracy, including its Hagedorn growth. No further multiplicity factor should be appended to (9). On a massive sector, an additional output factor \(\mu_a^{-2}\leq1\) only improves this column bound. Equation (9) is the precise type of absolute multilinear majorant used in the nonlinear tower criterion; its present scope is the flat free-matter oscillator vertex.

## Native NS superghost Gaussian

Use external picture \((-1,-1)\) on every NSNS leg and separated left/right PCOs. A compatible CFT prescription is [Cho–Collier–Yin, 1811.00032, Eqs. (2.8)–(2.10)](https://arxiv.org/html/1811.00032#S2.SS1). The cyclic points \(y=e^{\pm i\pi/3}\), with the required permutation average, stay away from the local coordinate disks. This presentation keeps every external leg in the same NS picture; it does not compare norms of different-picture Fock vacua.

For one chirality the \(e^\varphi(y)=\delta(\beta(y))\) part of the PCO, together with three picture-minus-one punctures, gives the native \(\beta\gamma\) kernel

\[
G_y(z,w)=-\frac{P(w)(z-y)}{(z-w)P(z)(w-y)},
\qquad P(z)=z(z-1).
\tag{12}
\]

It follows from the explicit bosonization \(\beta=e^{-\varphi}\partial\xi\), \(\gamma=e^\varphi\eta\) in [1811.00032, Eq. (2.3)](https://arxiv.org/html/1811.00032#S2.SS1). Bosonization is used to calculate this kernel, not to identify an indefinite ghost norm with a positive boson norm.

Pull back (12) with weights \((3/2,-1/2)\), strip the picture-vacuum factor by multiplying by \(\xi/\eta\), and subtract \(-1/(\xi-\eta)\) on the same leg. The regular kernels obey

\[
|K_{ij}(\xi,\eta)|\leq qB(s_0),
\]

\[
B(s)=\max\left\{
\frac{2(9+s^2)(3+\sqrt3s)}{(9-s^2)(3-\sqrt3s)(3-2s-s^2)},
\frac{\sqrt3(s^2+9)+6s}{(9-s^2)(3-\sqrt3s)}
\right\}.
\tag{13}
\]

For example, writing \(u=q\xi,v=q\eta\), representative kernels are

\[
\frac{K_{00}}q
=\frac{uv(y-2)+3y(u+v)+9(y-2)}
{(u^2-9)[v(y-2)+3y]},
\]

\[
\frac{K_{01}}q
=\frac{2i(v^2-9)[u(y-2)+3y]}
{(u^2-9)(uv+u+v-3)[v(y+1)+3y-3]}.
\]

The other blocks follow by puncture permutations and spin-lift phases. Consequently the positive-half-integer oscillator coefficients satisfy

\[
|W_{ir,jt}|\leq s_0B(s_0)R^{-r-t}.
\]

With a level weight \(\tau\), let \(\rho=e^\tau/R\). The full three-leg \(\beta\gamma\) block satisfies

\[
\boxed{\|D_\tau W D_\tau\|_{\rm HS}
\leq\frac{3s_0B(s_0)\rho}{1-\rho^2}.}
\tag{14}
\]

The two native commuting ghost oscillator families use a symmetric Gaussian matrix \(\left(\begin{smallmatrix}0&W\\W^T&0\end{smallmatrix}\right)\). Its operator norm is \(\|W\|\); its Hilbert–Schmidt norm is \(\sqrt2\|W\|_{\rm HS}\). Only the former must be below one.

At \(q=1/8\), \(R=2\), \(\tau_0=\log(6/5)\), the right-hand side of (14) is

\[
0.782350863834929<1.
\tag{15}
\]

The estimate also holds on a genuine complex PCO neighborhood. For \(|y-e^{\pm i\pi/3}|\leq d=1/20\), put \(a=\sqrt3+2d\) and replace the two entries in (13) by

\[
\frac{2(9+s^2)[3(1+d)+sa]}
{(9-s^2)[3(1-d)-sa](3-2s-s^2)},
\qquad
\frac{a(s^2+9)+6(1+d)s}
{(9-s^2)[3(1-d)-sa]}.
\]

The resulting uniform bound is \(0.882386925611225<1\). Therefore the Gaussian remains in the same weighted Fock space throughout that disk, with a strictly positive contraction margin.

## Ghost and picture-changing completion

The \(bc\) kernel is equally explicit. With reference \(c_1\) vacua at the punctures, its global kernel is \(P(w)/[(z-w)P(z)]\). After the corresponding local pullback and picture-factor stripping, representative regular kernels are

\[
K^{bc}_{01}=\frac{2q(9-v^2)}{(9-u^2)(3-u-v-uv)},
\qquad
K^{bc}_{00}=\frac{q(u+v)}{9-u^2}.
\tag{16}
\]

Their analytic radius gives exponential bounds on the nonzero-mode CAR coefficients. The fermionic Gaussian needs Hilbert–Schmidt convergence, with no bosonic contraction restriction. The finite \(b_0,c_0\) sector and the vacuum Jacobians contribute finite matrices and known primary-coordinate factors; they do not add an oscillator-level sum.

In the convention of [1811.00032, Eq. (2.2)](https://arxiv.org/html/1811.00032#S2.SS1),

\[
X=-\frac12e^\varphi G^{\rm m}+c\partial\xi
-\frac14e^{2\varphi}\partial\eta\,b
-\frac14\partial(e^{2\varphi}\eta b).
\]

The identities \(D=\delta(\beta)=e^\varphi\), \(E=\delta'(\beta)=e^{2\varphi}\eta\), and \(j=\partial\varphi=:\!\beta\gamma\!:\), with consistent cocycles, give

\[
\partial\xi=:\!\partial\beta D\!:,
\qquad
e^{2\varphi}\partial\eta=\partial E-2:\!jE\!:.
\]

The delta identities are written explicitly in [Catenacci–Grassi–Noja, 1807.09563, section 2](https://arxiv.org/abs/1807.09563). Thus the full PCO is a finite sum of local Wick insertions and derivatives in the constraint value or its position, multiplying the same Gaussian. Shifting \(\delta(\beta(y))\) to \(\delta(\beta(y)-t)\) changes only the finite-source linear/quadratic exponent; differentiation at \(t=0\) gives \(E\).

Position differentiation is particularly transparent:

\[
\partial_y^kG_y(z,w)
=-k!\frac{P(w)}{P(z)(w-y)^{k+1}},\qquad k\geq1.
\tag{17}
\]

Each derivative is a rank-one kernel. Its local coefficient vectors have finite weighted \(\ell^2\) norms by the same separated-contour bound. Cauchy's estimate on the explicit PCO disk bounds a \(k\)-th position derivative by \(k!20^k\) times the uniform Gaussian norm. Thus the PCO is not hiding an additional infinite-degree ghost interaction.

For clarity, a general finite-insertion estimate makes the level control explicit. After normal ordering against a Gaussian, let \(P_d\) be a fixed-degree polynomial of smeared creation operators, with coefficient projective norm \(C_d(t)\) after weight \(t\). For \(0<t<t+\epsilon\leq\tau_0\),

\[
\|e^{tN}P_dV\|
\leq C_d(t)\,
\sup_{x\geq0}(2x+d)^{d/2}e^{-\epsilon x}\,
\|e^{(t+\epsilon)N}V\|.
\tag{18}
\]

The factor two uses the smallest NS oscillator grade \(1/2\). Fermionic insertions have bounded creation operators and can only improve this estimate. All coefficient vectors in the displayed PCO are obtained from the rational kernels above and the free matter kernels, so their norms are finite explicit contour sums; no unknown high-level coupling is introduced in \(C_d(t)\). Finite vacuum factors, the string coupling, and external polarization normalizations remain separate from this oscillator bound.

For example take \(t=\tau_0/2\), leaving the same amount of weight slack in (18). The full flat NSNS cubic oscillator tensor then has finite \(K_t\). Equation (9) applies to it as well. An auxiliary full-NSNS state-counting majorant is

\[
\begin{aligned}
Z_{\rm NSNS}(\eta)=D_0
&\prod_{m\geq1}(1-e^{-2\eta m})^{-20}
(1+e^{-2\eta m})^{4}\\
&\times\prod_{r\in\mathbb N+1/2}(1+e^{-2\eta r})^{20}
(1-e^{-2\eta r})^{-4},
\end{aligned}
\tag{19}
\]

where \(D_0\) counts the finite ghost zero-mode choices. Every factor is finite for \(\eta>0\). Ghost-number, level-matching, and GSO restrictions reduce the counted coefficient space. This proves a finite weighted cubic column majorant for this flat NSNS vertex, including ghosts and PCOs. The numerical bound (8) is only its matter factor; no numerical value for the entire normalized string coupling is asserted.

## Two fixed RR inputs and an NSNS output

There is a direct RR extension relevant to the current polarization. Keep the two massless RR input states fixed, and sum only over the NSNS output. Per chirality the pictures are \((-1/2,-1/2,-1)\), so no PCO is needed by [1811.00032, section 2.1](https://arxiv.org/html/1811.00032#S2.SS1). A general Ramond oscillator or zero-mode norm is therefore unnecessary for this restricted map.

The native superghost kernel now has \(H(z)=\sqrt{z(z-1)}\):

\[
G(z,w)=-\frac{H(w)}{(z-w)H(z)}.
\]

Pull both fields back to the output coordinate \(f_\infty\), strip the picture-vacuum factor, and subtract the local contraction. With \(u=q\xi,v=q\eta\) and \(A(u)=\sqrt{9-u^2}\), \(A(0)=3\), the exact regular kernel is

\[
\boxed{K_{RR}(\xi,\eta)
=-\frac{q(u+v)}{A(u)[A(u)+A(v)]}.}
\tag{20}
\]

For \(s_0=qR<3\), \(\operatorname{Re}A(u)\geq\sqrt{9-s_0^2}\), and hence

\[
|W_{rt}|\leq\frac{s_0^2}{9-s_0^2}R^{-r-t},
\quad
\|D_\tau W D_\tau\|_{\rm HS}
\leq\frac{s_0^2}{9-s_0^2}\frac{\rho}{1-\rho^2}.
\]

Here the output contour can be larger than the other coordinate disks: the fixed RR punctures themselves, rather than the boundaries of their local disks, are the singularities. Choose \(q=1/8\), \(R=8\), and \(\tau=\log4\). Then \(s_0=1\), \(\rho=1/2\), and the last bound is \(1/12\).

The normalized closed superghost output vector consequently has weighted Hilbert norm at most \(e^{1/143}\). Using the smaller coefficient weight \(2^N\), Cauchy–Schwarz over its four commuting half-integer oscillator families gives the explicit absolute sum

\[
\boxed{
\sum_I2^{N_I}|g_I|
\leq e^{1/143}
\prod_{n\geq0}(1-2^{-(2n+1)})^{-2}
\leq4e^{8/21+1/143}<5.896.
}
\tag{21}
\]

The standard pure-superghost vacuum prefactor is \((2q/3)^{5/2}\) for both chiralities. It should be combined with the \(bc\), spin-field, and primary-coordinate factors of the actual normalized external states, rather than mistaken for the full vertex normalization.

The fixed matter spin fields are also controlled directly. Pair ten real fermions into five complex fermions, and use their unitary compact-boson realization

\[
S_{\mathbf s}=e^{i\mathbf s\cdot\mathbf H},
\qquad s_I=\pm\tfrac12,
\qquad H_I(z)H_J(w)\sim-\delta_{IJ}\log(z-w).
\]

This is the positive matter fermion/boson correspondence, not the superghost bosonization used in (12). In the global output coordinate, the two fixed RR punctures are at \(\xi=\pm3/q\). For fixed spin weights \(\mathbf s_A,\mathbf s_B\), the output compact-boson oscillators are coherent, with coefficients up to phases

\[
b_m^I=\frac{s_A^I(-q/3)^m+s_B^I(q/3)^m}{\sqrt m}.
\tag{22}
\]

The NS ground charge \(-\mathbf s_A-\mathbf s_B\) has conformal weight at most \(5/2\). For \(r=e^\tau q/3<1\),

\[
\sum_{I,m}|e^{\tau m}b_m^I|^2
\leq-5\log(1-r^2),
\]

so the normalized spin-field output has bound

\[
\boxed{K_{\rm spin}(\tau)
\leq e^{5\tau/2}(1-r^2)^{-5/2}}
\tag{23}
\]

per chirality, apart from its finite ground coefficient. That coefficient is fixed by the spin-field three-point normalization, cocycles, and the local primary Jacobians. For arbitrary fixed RR polarizations, there are only finitely many spin components to sum. The bosonic coordinate output at fixed momentum is likewise coherent because the output map is Möbius; its coefficient vectors have the same separated-puncture exponential radius. The \(bc\) output is the single-leg version of (16), with only a finite zero-mode factor.

Combining (20)–(23), these matter and ghost factors give a finite exponentially weighted NSNS output Hilbert norm for two fixed RR inputs. Applying the full output partition product (19) with weight slack gives a finite weighted \(\ell^1\) output norm. This bounds the entire massive NSNS output sum, including its level degeneracy.

For a fixed physical current polarization that is a finite NSNS metric plus RR combination, its NSNS-output cubic source is a finite sum of the NSNS–NSNS and RR–RR terms just bounded. An odd number of Ramond inputs cannot produce an NSNS output in this sphere correlator. The NSNS–RR cross term instead belongs to a massive RR output sector, which is not included in this result. Nor does a pair of fixed RR vertices constitute a finite RR background resummation.

## Gauge-fixed propagation and target-space scope

The Type-II construction is BRST compatible, but its BPZ/symplectic form is not the positive auxiliary norm used above. The component bound concerns absolute oscillator coefficients. The passage from a cubic functional to its string product includes the finite ghost zero-mode maps and level-matching projector. These can be retained as finite constants in this norm.

For massive flat NSNS states in Siegel gauge, [Sen, 1508.05387, Eq. (4.8)](https://arxiv.org/html/1508.05387#S4.SS2) gives the propagator built from \(b_0^+/L_0^+\), with the accompanying constraints. In this sector \(\mathcal G=1\), and

\[
L_0^+=\frac{\alpha'}2p_E^2+N_L+N_R-1.
\tag{24}
\]

On a strictly massive Euclidean level sector this denominator is positive. Thus the finite zero-mode action and the diagonal inverse give the corresponding bounded homotopy, with inverse-mass suppression. The massless sector must be retained separately. General Ramond propagation requires its own restricted zero-mode space; it is not needed for the fixed-input, NSNS-output result above.

Several target-space qualifications remain essential. The oscillator tensor is estimated at fixed momentum, with momentum conservation factored out. Its zero-mode factor and coherent momentum dependence are finite on compact momentum sets, but a distributional momentum-conservation delta function is not a Hilbert-space tensor. A spacetime multilinear norm requires a separate convolution or derivative estimate. Euclidean stub damping also cannot be used unchanged on an arbitrary complex-momentum contour. On a logarithmic low-energy window, \(\alpha'|p|^2\) can be small for fixed local momenta at strong coupling, but a small boundary frequency alone does not bound proper local momenta near the horizon. Converting the flat estimate into the radial norm of the nonlinear theorem requires the actual field/source map and regularity estimates on those profiles.

The RR inputs here are fixed vacuum vertex operators, naturally expressed in field-strength polarizations. Their relation to a gauge-potential source, its zero-momentum limit, and the full Kaluza–Klein R-current profile must be retained. A finite NSNS/RR polarization sum does not establish that map in the black-brane background. Moreover, the background has finite five-form flux, while the calculation above uses a flat free worldsheet CFT. The background deformation and the induced kinetic mixing have not been summed or bounded.

The concrete advance is therefore a verified cubic oscillator majorant, including the complete flat NSNS ghost/PCO sector and the fixed RR–RR to NSNS output sector. What remains is a compatible spacetime analytic norm and a controlled transformation to the smooth IIB exterior, followed by the background-multiplicity estimate. Those are additional dynamical steps rather than an unresolved Hagedorn sum inside the cubic oscillator calculation.

## Reproduction

[cubic-superghost-kernel.py](cubic-superghost-kernel.py) derives the rational native NS kernels and the fixed-RR output kernel, and reproduces the bounds (15), its complex PCO-disk extension, and (21). It was run with `uv run research/n4-sym-current-bounce-holomorphy/work/cubic-superghost-kernel.py`. The matter determinant estimates are the explicit convergent sums (3)–(8). No finite-level truncation is used as evidence for convergence.
