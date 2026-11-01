# The marginal metric and thermal Rényi transport

The exact Zamolodchikov metric of $\mathcal N=4$ SYM is useful vacuum data, but it is not already the regulator-uniform local score estimate required to transport the thermal-versus-vacuum Rényi bound away from the free theory. This note gives two concrete reasons within four-dimensional CFT: the ultraviolet behavior of the canonically identified vacuum tangent, and the infinite metric distance to the free cusp. It also identifies the distinct thermal and relative-state information needed by a Fisher-information argument.

These are limitations on a direct metric substitution. They do not prove that a suitably renormalized, paired local thermal–vacuum derivative diverges, and they do not disprove a polynomial midpoint bound.

## What the vacuum metric measures

Let $g$ be a real exactly marginal coordinate and let $M_g$ be its Hermitian dimension-four tangent operator, in a fixed normalization and conformal-perturbation prescription:

\[
\partial_g S=\int d^4x\,M_g(x),
\qquad
\langle M_g(x)M_g(0)\rangle_{\rm vac}
=\frac{G(g)}{|x|^8}.
\tag{1}
\]

The finite coefficient $G(g)$ is the Zamolodchikov metric component. It is a separated vacuum two-point coefficient. It does not include the spacetime integrations or modular weights appearing in state-space Fisher information.

In a canonical Hamiltonian identification at a finite regulator, put $V=\partial_gH$ and set the vacuum energy to zero. Standard perturbation theory gives the component of the vacuum tangent orthogonal to the vacuum,

\[
|\dot\Omega\rangle
=-\sum_{n\neq0}\frac{\langle n|V|\Omega\rangle}{E_n}|n\rangle.
\tag{2}
\]

A heat-regularized norm is

\[
\chi_\epsilon
=\sum_{n\neq0}\frac{|\langle n|V|\Omega\rangle|^2}{E_n^2}
 e^{-2\epsilon E_n}
=\int_{2\epsilon}^\infty(\tau-2\epsilon)
 \langle V(\tau)V(0)\rangle_{{\rm vac},c}\,d\tau.
\tag{3}
\]

This is the norm of $e^{-\epsilon H}|\dot\Omega\rangle$; pure-state SLD Fisher information would be $4\chi_\epsilon$. The heat regularization is also the one used in the path-integral fidelity calculation of [Miyaji et al., arXiv:1507.07555, equations (5)–(9)](https://arxiv.org/html/1507.07555). The information metric convention in that source differs by the usual factor of two from the tangent norm in (3).

For $V=\int d^3x\,M_g(0,\mathbf x)$ in flat space, the short-distance term per spatial volume is fixed exactly by (1):

\[
\frac1{{\cal V}_3}\langle V(\tau)V(0)\rangle_{{\rm vac},c}
=G(g)\int_{\mathbb R^3}\frac{d^3x}{(\tau^2+|\mathbf x|^2)^4}
=\frac{\pi^2G(g)}{8\tau^5}.
\tag{4}
\]

The same leading term holds on a finite three-sphere at short times, with curvature corrections of lower ultraviolet degree. Since

\[
\int_{2\epsilon}^\infty(\tau-2\epsilon)\tau^{-5}\,d\tau
=\frac1{12(2\epsilon)^3},
\]

one obtains

\[
\boxed{
\frac{\chi_\epsilon}{{\cal V}_3}
=\frac{\pi^2G(g)}{768\epsilon^3}
+\text{terms of lower ultraviolet degree}.
}
\tag{5}
\]

For a smooth spatial source profile $h$, the leading coefficient is instead proportional to $\int h(\mathbf x)^2d^3x$; the divergence is not merely an infinite-volume issue. The identity contribution to the marginal OPE produces this positive term.

Thus the protected finite coefficient $G(g)$ controls the coefficient of a divergent tangent norm. It does not give a finite vacuum Fisher bound after removing the field regulator. A coupling-dependent identification or common dressing can change the raw tangent (2). Consequently (5) is not an invariant claim that every identification of nearby local states has divergent Fisher information. Its precise implication is that a direct canonical conformal-perturbation estimate of separate state derivatives cannot replace the required paired local bound without first proving the cancellation or renormalization that removes (5).

## Thermal Fisher information uses different data

For a regulated canonical state $\rho_g=e^{-\beta H(g)}/Z_g$, define

\[
\Omega_{\rho}(A)=\int_0^1\rho^s A\rho^{1-s}\,ds,
\qquad
\delta V=V-\langle V\rangle_\rho.
\]

Duhamel differentiation gives

\[
\dot\rho=-\beta\Omega_\rho(\delta V).
\tag{6}
\]

The Bogoliubov–Kubo–Mori tangent norm is therefore

\[
\begin{aligned}
I_{\rm BKM}(\rho;\dot\rho)
&=\operatorname{Tr}\bigl[\dot\rho\,\Omega_\rho^{-1}(\dot\rho)\bigr]\\
&=\beta^2\int_0^1
 \operatorname{Tr}(\rho^s\delta V\rho^{1-s}\delta V)\,ds\\
&=\beta\int_0^\beta
 \langle\delta V(\tau)\delta V(0)\rangle_\rho\,d\tau.
\end{aligned}
\tag{7}
\]

In the energy basis, this becomes

\[
I_{\rm BKM}
=\beta^2\sum_{m,n}
 L(p_m,p_n)|\delta V_{mn}|^2,
\qquad
L(x,y)=\frac{x-y}{\log x-\log y},\quad L(x,x)=x.
\tag{8}
\]

The standard BKM formulas and thermal-state information matrices are given in [Wilde, arXiv:2510.02218, equations (3.5)–(3.8) and section 8](https://arxiv.org/html/2510.02218). Equations (6)–(8) follow directly from differentiation and fix the convention used here.

Equation (4) determines vacuum-to-excited-state spectral weights. Equation (8) samples the matrix elements of the marginal operator between arbitrary excited states. The latter are ordinary thermal data and are not fixed by the protected vacuum two-point function. In particular,

\[
I_{\rm BKM}
=\partial_g^2\log Z_g+\beta\langle\partial_g^2H\rangle_\rho
\tag{9}
\]

at the regulator level. The contact or second-derivative term in (9) must be retained. Replacing it by a second derivative of a renormalized pressure without checking the common renormalization prescription need not compute the positive tangent norm in (8).

Even the separate regulated thermal BKM norm can have an ultraviolet problem. At fixed finite volume and temperature, $p_0>0$. The positive $m=0,n\to\infty$ terms in (8) have weight

\[
\beta^2L(p_0,p_n)
=\beta\frac{p_0-p_n}{E_n}
\sim\frac{\beta p_0}{E_n}.
\tag{10}
\]

The spectral tail corresponding to (4) makes $\sum_n|V_{n0}|^2/E_n$ ultraviolet divergent. With heat damping of the marginal insertion it has degree $\epsilon^{-4}$. This observation concerns the separate, canonically identified BKM tangent. It is not a lower bound on the desired derivative of the paired local Rényi divergence.

The ordinary relative-entropy derivative already displays the extra relative-state factor. For two faithful regulated states $\rho_g,\sigma_g$,

\[
\partial_gD(\rho_g\Vert\sigma_g)
=\operatorname{Tr}\bigl[\dot\rho(\log\rho-\log\sigma)\bigr]
-\operatorname{Tr}\bigl[\rho\,\partial_g\log\sigma\bigr].
\tag{11}
\]

Put $L_\rho=\Omega_\rho^{-1}(\dot\rho)$ and $L_\sigma=\partial_g\log\sigma$. The first term can be bounded by a BKM Cauchy–Schwarz inequality only at the cost of the BKM variance of $\log\rho-\log\sigma$. Since $\operatorname{Tr}\sigma L_\sigma=0$, the second involves $\operatorname{Tr}(\rho-\sigma)L_\sigma$ and a relative $\chi^2$-type factor if bounded in the BKM metric of $\sigma$. Consequently two individual Fisher-information bounds are not by themselves a bound on (11). At order $q>1$, the derivative involves the corresponding Rényi escort and inverse reference-state powers, so a quantitative local weighted-norm estimate remains necessary.

## The exact SYM metric and the free cusp

For the $\mathcal N=4$-preserving conformal manifold,

\[
\tau=\frac{\theta_{\rm YM}}{2\pi}+\frac{4\pi i}{g_{\rm YM}^2},
\qquad
G_{\tau\bar\tau}=\frac{96c_N}{(\operatorname{Im}\tau)^2}
\tag{12}
\]

in the conventions of [Baggio, Niarchos and Papadodimas, arXiv:1409.4212, section 3.6, equation (3.27)](https://arxiv.org/html/1409.4212#S3.SS6). That metric is exact. Use the line-element convention $ds^2=G_{\tau\bar\tau}\,d\tau d\bar\tau$; changing the conventional real-coordinate factor changes only an overall constant below.

This source normalizes its marginal operator four times the operator in Gerchkovitz–Gomis–Komargodski, as stated explicitly in its section 2.3, footnote 7: its Kähler potential is $192\log Z_{S^4}$ instead of $12\log Z_{S^4}$. Consequently the metric here is sixteen times the $g_{\tau\bar\tau}=6c_N/y^2$ convention in [janus-coupling-transport.md](janus-coupling-transport.md), and the corresponding lengths differ by a factor of four. The rank and coupling scaling are identical.

Along $\theta=0$ at a fixed rank, $y=\operatorname{Im}\tau=4\pi N/\lambda$, so

\[
ds^2=96c_N\frac{d\lambda^2}{\lambda^2},
\qquad
\ell_N(\lambda_1,\lambda_2)
=\sqrt{96c_N}\left|\log\frac{\lambda_2}{\lambda_1}\right|.
\tag{13}
\]

The free point $\lambda_1=0$ is therefore at infinite Zamolodchikov distance from every positive coupling. A bound of the form $|\partial_g F|\leq C\sqrt{G(g)}$ with a constant that remains nonzero at the cusp cannot be integrated from the exact free benchmark to an interacting point to give a finite bound. The required improvement is a cusp-decaying relative score, or a separate controlled estimate at a positive starting coupling.

Starting at a fixed $\lambda_*>0$ instead gives, for the chosen endpoint $\lambda_N=\sqrt N$,

\[
\ell_N(\lambda_*,\sqrt N)
=\sqrt{96c_N}\left(\frac12\log N-\log\lambda_*\right)
=O(N\log N).
\tag{14}
\]

Equation (14) is polynomial up to a logarithm, so the metric length between positive couplings is not itself an obstruction to the existential polynomial target. The unsupplied positive-coupling starting estimate and the local weighted relative score are the substantive missing input. Choosing canonical fields so that a finite-cutoff Hamiltonian has an apparently smooth $g_{\rm YM}\to0$ limit does not eliminate this distinction: the canonical identification and the intrinsic conformal-manifold metric are different structures.

## What a common dressing may remove

Simultaneous conjugation by one local unitary leaves every sandwiched Rényi divergence invariant. Thus a common local connection in the two state derivatives can be subtracted exactly before estimating the remaining variation. This is the appropriate way to preserve a cancellation of shared vacuum dressing.

A global adiabatic unitary that aligns vacuum vectors does not automatically preserve the chosen ball algebra. If it maps the ball algebra to a different algebra, using it while retaining the original ball changes the comparison. If it transports the algebra as well, that change must be included in the derivative. This is a locality requirement, not an objection to unitary invariance.

Ordinary spherical vacuum Rényi entropies of SYM are also not protected solely by the fixed central charges: [Galante and Myers, arXiv:1305.7191](https://arxiv.org/abs/1305.7191) computes coupling-dependent corrections in the controlled holographic regime and compares them with free-field results. This is supporting evidence against treating the entire vacuum ball density matrix as a coupling-independent protected object. It is not used here as an exact finite-rank theorem or as a counterexample to local relative-entropy transport.

The useful conclusion is therefore precise: the metric (12) fixes vacuum two-point normalization and the geometry of the coupling path, while a successful thermal Rényi transfer must additionally control the paired local deformation after common dressing and ultraviolet cancellation. The desired estimate is not supplied by inserting the Zamolodchikov metric into a separate-state QFI or thermal-susceptibility bound.
