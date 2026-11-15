# External matter source on the capped sphere

The weighted external boson and NS fermion modes admit genuine annular \(L^2\) source maps in the original grafted puncture coordinates. Their direct-sum operator norms are bounded independently of valence, their Hilbert–Schmidt squares are \(O_L(n)\), and they retain a fixed positive oscillator-level margin. For bosons, an explicit compact annular flux gives a scalar-gap-free whitening and harmonic derivative shift. For fermions, the same source estimate holds before any inverse; a fixed high/low split consequently retains the low sources without dividing by small spin eigenvalues.

These maps supply the external source budgets required by the diffuse matter Gaussian estimates. They do not themselves prove a positive Bargmann bound for the resulting operator-valued nilpotent Gaussian, identify its finite ultraviolet prescription, or treat Ramond spin-field insertions.

## Fixed annulus and mode

Use the smooth capped sphere \((\overline X,\widehat g)\) from [the cap construction](string-gram-cap-bound.md). Its area is \(O_L(n)\), its geometry is uniformly bounded, and each puncture retains its original grafted coordinate \(\xi_i\). On a reserved band its metric is rotational,

\[
\widehat g=\rho_L(r)(dr^2+r^2d\theta^2),
\qquad \xi=re^{i\theta}.
\tag{1}
\]

Fix radii

\[
1<R_0<R_1<R_2,
\tag{2}
\]

within the intrinsic coordinate extension supplied by the collar. The corresponding annuli on different punctures are disjoint. Choose the same radial cutoff \(\kappa(r)\), equal to one for \(r\leq R_0\), zero for \(r\geq R_1\), and smooth between them. The intrinsic diffuse gravitino profiles are supported outside a fixed larger puncture band, so the support of \(\kappa\), including its transition annulus, is disjoint from those profiles. Any fixed extra stub is incorporated into the original coordinates once, rather than added during this argument.

At one puncture use the normalized boson polar potential and NS spinor polar section

\[
h_m(\xi)=\frac{\xi^{-m}}{\sqrt m},
\quad m=1,2,\ldots,
\qquad
s_r(\xi)=\xi^{-r-1/2}(d\xi)^{1/2},
\quad r=\tfrac12,\tfrac32,\ldots.
\tag{3}
\]

Fixed factors of \(i\), \(\alpha'\), and the kinetic normalization are inserted so that these are the polar contractions of the chosen normalized oscillator states; they change only constants below. The factor \(m^{-1/2}\) is essential for the normalized bosonic creation operator \(\alpha_{-m}/\sqrt m\). Fermionic creation modes have no corresponding square-root factor. The right sector uses the conjugate local sections.

The completed states retain the free scalar momentum or charge sector separately. Equation (3) concerns the nonzero oscillator modes only. In particular, a nonzero momentum insertion is not silently treated as a zero-mean annular oscillator source.

## Annular source estimate

Write \(\Delta_0=d^\dagger d\), with its constant mode removed only when an inverse is taken. Define the smooth annular parts

\[
J_{B,m}=\left.\Delta_0(\kappa h_m)\right|_{R_0<r<R_1},
\qquad
J_{F,r}=\left.\bar\partial(\kappa s_r)\right|_{R_0<r<R_1}.
\tag{4}
\]

The singular distribution at \(\xi=0\) is not included in (4). It is exactly the local oscillator source fixed by the OPE. On the annulus, \(h_m\) is harmonic and \(s_r\) is holomorphic, so derivatives hit the cutoff, or at most one derivative hits \(h_m\). For every fixed Sobolev order \(q\),

\[
\|J_{B,m}\|_{H^q}
\leq C_{L,q}(1+m)^{q+1/2}R_0^{-m},
\qquad
\|J_{F,r}\|_{H^q}
\leq C_{L,q}(1+r)^qR_0^{-r}.
\tag{5}
\]

The fixed factor \(R_0^{-1/2}\) in the spin section has been absorbed into the constant. The cap metric and bundle-frame factors on these annuli are fixed and bounded. Extension by zero introduces no boundary singularity because the cutoff derivatives vanish near both annular boundaries.

Let \(\mathscr H_B\) and \(\mathscr H_F\) be the direct sums of their oscillator coefficient spaces over punctures and the fixed number of target/chiral components. Insert the external weight \(e^{tm}\) or \(e^{tr}\) into (4), and denote the resulting maps by \(J_{B,t}\), \(J_{F,t}\). Fourier orthogonality on a rotational annulus and disjointness of the different puncture annuli imply

\[
\boxed{
\|J_{B,t}\|_{\mathscr H_B\to H^q}
+\|J_{F,t}\|_{\mathscr H_F\to H^q}\leq C_{L,q,t},
\qquad
\|J_{B,t}\|_{\rm HS}^2+\|J_{F,t}\|_{\rm HS}^2
\leq C_{L,q,t}n,}
\tag{6}
\]

whenever \(0<t<\log R_0\). For example, the bosonic square sum per puncture is bounded by a constant times \(\sum_{m\geq1}(1+m)^{2q+1}e^{-2m(\log R_0-t)}\). Fixed-order derivative inner products can mix only a bounded number of angular components; the same estimates follow by changing their fixed constants.

Choose \(\sigma>0\) with \(t+\sigma<\log R_0\), and set

\[
D_{B,\sigma}e_m=e^{-\sigma m}e_m,
\qquad
D_{F,\sigma}e_r=e^{-\sigma r}e_r.
\tag{7}
\]

Then the exact factorizations are

\[
\boxed{J_{B,t}=J_{B,t+\sigma}D_{B,\sigma},
\qquad J_{F,t}=J_{F,t+\sigma}D_{F,\sigma}.}
\tag{8}
\]

Both diagonal factors have norm strictly below one. Their squared traces are

\[
\operatorname{Tr}D_{B,\sigma}^2
=O\!\left(\frac n{e^{2\sigma}-1}\right),
\qquad
\operatorname{Tr}D_{F,\sigma}^2
=O\!\left(\frac{ne^{-\sigma}}{1-e^{-2\sigma}}\right),
\tag{9}
\]

where the fixed target and chirality multiplicities are included in \(O\). This is actual external smoothing from the reserved annuli, unlike a fictitious smoothing of the bulk field.

## Explicit scalar-gap-free flux

Every bosonic annular source has nonzero angular frequency. Write \(J_{B,m}(r,\theta)=j_m(r)e^{-im\theta}\). In (1) define the compactly supported one-form

\[
\mathcal A_m
=\frac{\rho_L(r)r^2}{im}J_{B,m}(r,\theta)\,d\theta.
\tag{10}
\]

For an angular one-form, \(d^\dagger(A_\theta d\theta)=-(\rho_Lr^2)^{-1}\partial_\theta A_\theta\). Hence

\[
\boxed{d^\dagger\mathcal A_m=J_{B,m},
\qquad \int_{\overline X}J_{B,m}\,dA=0.}
\tag{11}
\]

The conjugate chirality changes the sign in (10). The map \(\mathcal A_t\) obtained by taking the weighted direct sum has all the bounds (6) and the factorization (8), with a changed constant. In fact the explicit \(1/m\) improves its large-mode polynomial factor. No global scalar inverse has been used to construct it.

The scalar whitening and derivative-shift maps are now

\[
P_{B,t}=\Delta_0^{-1/2}J_{B,t}
=\Delta_0^{-1/2}d^\dagger\mathcal A_t,
\]

\[
H_{B,t}=d\Delta_0^{-1}J_{B,t}
=E_{\rm ex}\mathcal A_t,
\qquad E_{\rm ex}=d\Delta_0^{-1}d^\dagger.
\tag{12}
\]

Here \(\Delta_0^{-1/2}d^\dagger\) is a partial isometry and \(E_{\rm ex}\) is the orthogonal exact-form projection. Their norms are at most one even if the first positive scalar eigenvalue is arbitrarily small. Therefore

\[
\boxed{
\|P_{B,t}\|+\|H_{B,t}\|\leq C_{L,t},
\qquad
\|P_{B,t}\|_{\rm HS}^2+\|H_{B,t}\|_{\rm HS}^2
\leq C_{L,t}n,}
\tag{13}
\]

and both maps factor on the right by \(D_{B,\sigma}\) as in (8).

The potential \(u=\Delta_0^{-1}J_{B,t}a\) is harmonic on the diffuse-profile support. Its derivative there has the bounds (13). Fixed-order interior estimates for the harmonic one-form \(du\), with the reserved annular/core separation, also give collective \(H^q\) bounds on any smaller core region with the same valence dependence. No bound for \(u\) itself is asserted: the action uses its derivative, and controlling a scalar constant or a very low scalar potential by (13) would be incorrect.

## Exact exterior-source identity

The source replacement can be stated without translating a Gaussian integration variable by a singular polar section. Distributionally, for the scalar and spin kinetic operators \(F\),

\[
F(\kappa h)=j_{\rm punct}+J_{\rm ann}.
\tag{14}
\]

The distribution \(j_{\rm punct}\) is the appropriately normalized oscillator source at the marked point. Applying Green's identity against a source supported outside the cutoff disk shows that its mixed covariance with a core field equals that of \(-J_{\rm ann}\): the local polar term \(\kappa h\) vanishes on that core support. This proves the mixed-contraction identity directly. For scalar fields the additive constant in the Green function is annihilated by each nonzero oscillator source.

The external-external contractions differ by a known local free quadratic form. It is determined by applying (14) twice and using the chosen puncture OPE normal ordering. Different punctures have disjoint local cutoff supports, so this difference is block diagonal in the puncture label. In a fixed radial annulus it is computed entirely from the polar modes and cutoff; its weighted operator norm is \(O_L(1)\), and its Hilbert–Schmidt square is \(O_L(n)\). The polynomial mode factors are controlled by the same exponential margin as in (5). Chiral same-sign creation modes have vanishing local contraction by angular frequency; a left/right scalar contact, when present in a nonchiral bookkeeping, is retained in this local form.

Equivalently, let \(N_0\) denote the exact free bosonic external matrix already controlled by the sphere matter theorem, and let \(Q_{\rm ann}=J_{B,t}^{T}\Delta_0^{-1}J_{B,t}\), with the kinetic scale included. The transport factor is the exact quadratic difference \(N_0-Q_{\rm ann}\). Wick's theorem identifies the complete external functional with the annular-source functional times that factor. Once the scalar Gaussian is integrated, its body factor \(\exp(z^TQ_{\rm ann}z/2)\) combines with the transport factor to recover

\[
\boxed{\exp(z^TN_0z/2).}
\tag{15}
\]

These factors must be combined before estimating a positive Bargmann norm. Their equality does not require either separate factor to define a contracting bosonic squeeze. Equation (13) bounds \(Q_{\rm ann}\) without a scalar gap; the original sphere theorem bounds \(N_0\) with its strict stub margin.

For fermions, the same identity is made at a finite cutoff or directly as a Gaussian Wick identity and then continued to the annular \(L^2\) sources. Any fixed local normal-ordering factor is retained in the free external fermion block. No estimate involving an inverse low spin eigenvalue is needed to establish or use (14). Since the interaction profiles vanish throughout these cutoff disks, replacing the external functionals changes no local gravitino interaction: their contractions with every interaction field are exactly the transported ones. This extends the identity from free correlators to each coefficient of the finite odd polynomial.

## Spin spectral split without a low inverse

Let \(F_{\rm spin}\) be the actual capped skew spin kinetic operator in the convention of [the spin-minor theorem](string-spin-minor-bound.md). Split its singular values at one fixed \(\mu>0\), using projections \(\Pi_<,\Pi_>\). Fixed-time heat bounds give \(\operatorname{rank}\Pi_<\leq C_{L,\mu}n\). Define

\[
J_{F,<}=\Pi_<J_{F,t},\qquad
J_{F,>}=\Pi_>J_{F,t}.
\tag{16}
\]

Projection preserves the operator and Hilbert–Schmidt bounds in (6), and the right diagonal factor (8). The high Poisson response

\[
H_{F,>}=F_>^{-1}J_{F,>}
\tag{17}
\]

has operator norm \(O_{L,\mu}(1)\), Hilbert–Schmidt square \(O_{L,\mu}(n)\), and the same fixed level slack. The low source \(J_{F,<}\) is kept as an \(L^2\) source column in the unnormalized low Grassmann integral. It is never replaced by \(F_<^{-1}J_{F,<}\).

The high response (17) alone need not be holomorphic on the core: although \(J_{F,t}\) vanishes there, its high projection need not. In fact its equation contains the compensating low spectral projection. Keeping the low integration variables preserves the exact decomposition and avoids falsely assigning a homogeneous core equation to (17).

## Source budget for the diffuse Schur integral

Represent the external fermion variables by exterior creation operators \(c_j^\dagger\), and let \(J_F\) include the fixed left/right and target multiplicities. The associated source column is a map into the bulk spin Hilbert space tensored with the exterior Fock space. Its squared norm is bounded by its ordinary Hilbert–Schmidt budget:

\[
\left\|\sum_jJ_Fe_j\otimes c_j^\dagger\right\|
\leq\|J_F\|_{\rm HS}\leq C_L\sqrt n.
\tag{18}
\]

This holds also for an infinite external oscillator space, by taking the limit of the convergent Hilbert–Schmidt sum. Projection to the low block cannot increase it. The low exterior integral therefore falls within the unnormalized minor theorem without a spin gap.

Let \(M_\vartheta\) be multiplication by the diffusely supported odd gravitino, represented on its exterior algebra and rescaled once by \(\epsilon\). The collective pointwise profile bound gives \(\|M_\vartheta\|\leq C_L\epsilon\). The actual scalar source shift contributes the spin source \(M_\vartheta H_{B,t}z\), up to the fixed action coefficient. From (8), (13),

\[
\boxed{
\|M_\vartheta H_{B,t}z\|
\leq C_L\epsilon\|D_{B,\sigma}z\|.}
\tag{19}
\]

This is precisely the harmonic derivative coupling obtained by integrating the scalar first; [the nonchiral component calculation](string-nonchiral-matter-schur.md) gives \(h=\kappa^{-1}\Delta_0^{-1}J\) and the linear term \(-\kappa\int(\chi_L\psi_+\partial h+\chi_R\psi_-\bar\partial h)\), with the fixed action normalization \(\kappa\). Its mixed contact and seagull cancel in the connected Schur operator on the capped sphere, where there is no harmonic one-form block. Any separately specified momentum mean contributes an additional deterministic harmonic derivative source and is kept explicitly; it is not included in the zero-mean oscillator estimate (19).

After the high block is perturbed by an even nilpotent operator of norm \(O(\epsilon^2)\), its inverse remains bounded by \(2/\mu\) for a fixed sufficiently small \(\epsilon\). Low/high source transport and the Schur complement therefore preserve

\[
\boxed{
\|\mathcal J_{\rm low,eff}(z)\|
\leq C_{L,\mu}\sqrt n
+C_{L,\mu}\epsilon\|D_{B,\sigma}z\|.}
\tag{20}
\]

The same maps give a bosonic quadratic correction with the factorization

\[
R=D_{B,\sigma}^{T}\widetilde R D_{B,\sigma},
\qquad \|\widetilde R\|\leq C_{L,\mu}\epsilon^2,
\tag{21}
\]

whenever it is obtained by pairing the two sources in (19) through that bounded high inverse. Its cross term with (18) is bounded by \(C_{L,\mu}\epsilon\sqrt n\|D_{B,\sigma}z\|\). The purely external fermionic quadratic exponent has operator norm at most \(C_{L,\mu}n\), by the same source-column factorization. These are source-map consequences; the norm of the complete operator-valued bosonic Gaussian still requires its separate Bargmann argument.

The result supplies actual geometry, fixed level slack, and low-mode-safe source columns for [the external Gaussian bound](string-external-gaussian-bound.md). It does not derive a uniform spin gap, normalize by a vanishing Pfaffian, or remove the scalar momentum mean. The external Gaussian theorem combines these source maps with the high determinant and unnormalized low factor; its physical use still requires the same finite contact prescription.
