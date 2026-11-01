# Static stress susceptibility and a finite time-filtered alternative

The bare affine source for a sharply timed, spatially smeared energy density does **not** satisfy the cutoff-uniform real susceptibility hypothesis in [real-source-moment.md](real-source-moment.md). Its vacuum susceptibility has a positive logarithmic ultraviolet divergence fixed by the protected stress-tensor two-point function. An exact cylinder decomposition proves this statement in the same finite-volume order used to define the thermal state. Positive vacuum-to-excited-state terms then force divergence of the regulated Gibbs susceptibility at every fixed sphere radius and rank.

A time filter removes this particular divergence. There is an exact KMS filter which converts its Duhamel norm into the separated Euclidean midpoint correlator. That identity supplies a finite susceptibility at zero source, but does not yet give the uniform source-interval or higher-moment estimate needed by the bounce argument.

## Stress normalization

Use the physical stress tensor and the Weyl central charge $c$. In four dimensions its vacuum normalization is

\[
\langle T_{\mu\nu}(x)T_{\rho\sigma}(0)\rangle
=\frac{C_T}{|x|^8}\mathcal I_{\mu\nu,\rho\sigma}(x),
\qquad C_T=\frac{40c}{\pi^4}.
\tag{1}
\]

For the specified SYM sequence, $c=c_N=(N^2-1)/4$ is exact. [Chen–Karlsson–Zhiboedov, arXiv:2404.15056v1, Appendix A](https://arxiv.org/html/2404.15056v1#A1) supplies the position-space tensor and its Wightman Fourier transform. Their convention has $c_T=160c$ and $\Omega_4=2\pi^2$.

With signature $(-,+,+,+)$, $q=(E,\mathbf k)$, and Fourier convention

\[
\mathcal W_{\mu\nu,\rho\sigma}(E,\mathbf k)
=\int dt\,d^3x\,e^{iEt-i\mathbf k\cdot\mathbf x}
\langle T_{\mu\nu}(t,\mathbf x)T_{\rho\sigma}(0)\rangle,
\]

the transverse-traceless projector has
$\Pi_{00,00}=2|\mathbf k|^4/[3(E^2-|\mathbf k|^2)^2]$.
The source's spectral coefficient is $\rho_T=1/(640\pi)$, giving

\[
\boxed{
\mathcal W_{00,00}(E,\mathbf k)
=\frac{c}{6\pi}|\mathbf k|^4\,
\mathbf1_{E>|\mathbf k|}.
}
\tag{2}
\]

The cancellation of the large-energy factors is a consequence of stress conservation, not a claim that $T_{00}$ has scalar dimension two.

## Flat vacuum diagnostic

For real smooth compact $f$, let $E_f=\int d^3x\,f(\mathbf x)T_{00}(0,\mathbf x)$, initially with a spectral cutoff. Its positive vacuum spectral measure satisfies

\[
\frac{d\mu_f}{dE}
=\frac{c}{12\pi^2}
\int_{|\mathbf k|<E}\frac{d^3k}{(2\pi)^3}
|\mathbf k|^4|\widehat f(\mathbf k)|^2.
\tag{3}
\]

In particular, a sharp-time point of the smeared field need not be an operator on the vacuum domain before the cutoff is taken. Its inverse-energy-weighted quadratic form is unambiguous at finite cutoff:

\[
\begin{aligned}
\mathcal S_f(\Lambda)
&=2\int_0^\Lambda\frac{d\mu_f(E)}E\\
&=\frac{c}{6\pi^2}
\int_{|\mathbf k|<\Lambda}\frac{d^3k}{(2\pi)^3}
|\mathbf k|^4|\widehat f(\mathbf k)|^2
\log\frac{\Lambda}{|\mathbf k|}.
\end{aligned}
\tag{4}
\]

For a fixed reference length $\ell$, Parseval gives

\[
\boxed{
\mathcal S_f(\Lambda)
=\frac{c}{6\pi^2}\|\nabla^2f\|_2^2
\log(\Lambda\ell)+O_{f,\ell,c}(1).
}
\tag{5}
\]

The constant depends on the reference length but the logarithmic coefficient does not. In ordinary finite-dimensional perturbation theory, $-\mathcal S_f$ is the second derivative of the ground-state energy of $H-tE_f$. Equation (5) is the positive spectral divergence underlying the corresponding nonlinear source counterterm.

## Exact cylinder spectrum

The same phenomenon can be proved at fixed finite volume, so a vanishing vacuum probability in the flat limit is not an escape. Work first on the unit cylinder. Let $u=\mathbf n\cdot\mathbf m$, $s=\cosh\tau$, and $q=e^{-\tau}$ for $\tau>0$. Radial mapping of the connected tensor correlator in (1) gives

\[
\mathcal C(\tau,u)
=\frac{C_T}{16}
\left[\frac{(1-su)^2}{(s-u)^6}
-\frac1{4(s-u)^4}\right].
\tag{6}
\]

For example, the inversion-tensor contraction is
$n^\mu I_{\mu\nu}m^\nu=(1-su)/(s-u)$.
The anomalous cylinder vacuum energy contributes only disconnected identity terms and is removed by centering.

The Gegenbauer generating function $\sum_{l\geq0}q^lC_l^1(u)=(1-2qu+q^2)^{-1}$ gives the exact identity

\[
\frac{\mathcal C(\tau,u)}{C_T}
=\sum_{l\geq2}
\frac{(l-1)l(l+1)(l+2)(l+3)}{480}
\frac{q^{l+2}}{1-q^2}\,C_l^1(u).
\tag{7}
\]

One direct proof applies
$(\mathcal D-1)\mathcal D(\mathcal D+1)(\mathcal D+2)(\mathcal D+3)$,
$\mathcal D=q\partial_q$, to the generating function and multiplies by $q^2/[480(1-q^2)]$. The resulting rational function is (6). The [short symbolic script](static-stress-source.py) evaluates this identity exactly.

Let $Y_{la}$ be orthonormal scalar harmonics with unit-sphere volume measure, put $\lambda_l=l(l+2)$, and write $f=\sum f_{la}Y_{la}$. Funk–Hecke convolution of $C_l^1$ has eigenvalue $2\pi^2/(l+1)$. Restoring the sphere radius $R$ therefore gives

\[
\boxed{
\langle E_f(\tau)E_f(0)\rangle_{\rm vac,c}
=\frac{c}{6\pi^2R^2}
\sum_{l\geq2,a}\lambda_l(\lambda_l-3)|f_{la}|^2
\frac{e^{-(l+2)\tau/R}}{1-e^{-2\tau/R}}.
}
\tag{8}
\]

This is a positive discrete spectral decomposition, with energies
$E_{ln}=(l+2+2n)/R$, $n\geq0$, and weight
$c\lambda_l(\lambda_l-3)|f_{la}|^2/(6\pi^2R^2)$ at each radial level. Degeneracies have already been summed. Only the vacuum stress conformal family enters, so no interacting heavy-state data are being assumed.

Define the nonnegative spatial quadratic form

\[
\begin{aligned}
\mathcal Q_R[f]
&=\frac1R\sum_{l\geq2,a}\lambda_l(\lambda_l-3)|f_{la}|^2\\
&=\int_{S_R^3}\left[(\nabla_R^2f)^2
-\frac3{R^2}|\nabla_Rf|^2\right]dV.
\end{aligned}
\tag{9}
\]

The $l=0,1$ terms vanish. They correspond to the Hamiltonian and conformal charges which annihilate the centered vacuum. Every nonzero smooth function supported in a proper spatial patch has $\mathcal Q_R[f]>0$: a linear combination of $l=0,1$ harmonics cannot vanish on an open set unless it vanishes identically.

Summing the inverse energies in (8) gives

\[
\boxed{
\mathcal S_{f,R}(\Lambda)
=\frac{c}{6\pi^2}\mathcal Q_R[f]\log(\Lambda R)
+O_{f,R,c}(1).
}
\tag{10}
\]

For each $l$ the harmonic sum is
$\frac12[\psi(n_{\max}+1+(l+2)/2)-\psi((l+2)/2)]$,
where $n_{\max}=\lfloor(\Lambda R-l-2)/2\rfloor$. Smoothness of $f$ makes the remaining angular sum converge, including its logarithmic weight. Thus (10) follows without a real-frequency thermal asymptotic assumption.

## Positive Gibbs lower bound

Subtract the sphere vacuum energy from $H$ and assume its canonical trace $Z_\beta=\operatorname{Tr}e^{-\beta H}$ is finite. At spectral cutoff $P_\Lambda=\mathbf1_{[0,\Lambda]}(H)$, define $X_\Lambda=P_\Lambda E_fP_\Lambda$ on the finite-dimensional cutoff space and

\[
W_\Lambda(t)
=\log\frac{\operatorname{Tr}_{P_\Lambda}
e^{-\beta H_\Lambda+t\beta X_\Lambda}}
{Z_{\beta,\Lambda}}.
\tag{11}
\]

The exact Kubo–Mori spectral sum is nonnegative term by term. Keeping only pairs consisting of the vacuum and one excited state gives

\[
W_\Lambda''(0)
\geq\frac{2\beta}{Z_{\beta,\Lambda}}
\sum_{0<E_j\leq\Lambda}
\frac{1-e^{-\beta E_j}}{E_j}
|\langle j|E_f|0\rangle|^2.
\tag{12}
\]

The Boltzmann-weighted subtraction converges by (8), while $Z_{\beta,\Lambda}\leq Z_\beta$. Equations (10)–(12) prove

\[
\boxed{
\liminf_{\Lambda\to\infty}
\frac{W_\Lambda''(0)}{\log(\Lambda R)}
\geq\frac{\beta c}{6\pi^2 Z_\beta}\mathcal Q_R[f]>0
}
\tag{13}
\]

for every nonzero compact local weight. Centering $X_\Lambda$ in the Gibbs state leaves its second derivative unchanged. Thus no bound
$W_\Lambda(t)-tW_\Lambda'(0)\leq Ac\,t^2$
on a fixed interval can have $A$ independent of this cutoff. This is already an obstruction at each fixed rank and finite sphere radius, before the prescribed flat limit. No estimate of the rank dependence of $Z_\beta$ is needed for it.

Equation (13) is a lower bound, not an assertion that the displayed vacuum coefficient is the full thermal logarithmic coefficient. The infinite-volume thermal identity contribution is expected to reproduce the flat coefficient, but that additional ultraviolet statement is unnecessary here.

A source-dependent vacuum-energy or gravitational counterterm can remove the logarithm. It is nonlinear in $t$; subtracting a constant from $E_f$ cannot do so. Such a nonlinear subtraction does not inherit the positive BMV measure of the original affine family. This result excludes the unrenormalized sharply timed local-energy source as the desired cutoff-uniform route, not every renormalized source construction or every stress-based bound.

## An exact midpoint filter

There is a useful positive-norm alternative at zero source. For any Hermitian $A$, define a real time filter by

\[
\widehat g_\beta(\omega)
=\left[\frac{\beta\omega}{2\sinh(\beta\omega/2)}\right]^{1/2},
\qquad \widehat g_\beta(0)=1,
\qquad A_g=\int dt\,g_\beta(t)A(t).
\tag{14}
\]

The multiplier is real and even and decays exponentially at high frequency. At a finite regulator, use the KMS spectral measure of $A$ and

\[
\frac{1-e^{-\beta\omega}}{\beta\omega}
|\widehat g_\beta(\omega)|^2=e^{-\beta\omega/2}.
\]

This proves the exact identity

\[
\boxed{
\int_0^1du\,
\operatorname{Tr}\rho_\beta^{1-u}A_g^c\rho_\beta^uA_g^c
=\langle A(\beta/2)A(0)\rangle_{\beta,c}.
}
\tag{15}
\]

The superscript $c$ denotes subtraction of the thermal mean. The mean itself is preserved because the filter equals one at zero energy transfer. Applied to $A=E_f$, (15) converts the zero-source curvature of the affine filtered family into $\beta^2$ times a separated, spatially smeared stress correlator. The vacuum susceptibility computed from (8) is finite after multiplication by $|\widehat g_\beta(E)|^2$.

This filter is different from the $\cosh(\beta\omega/2)^{-1/2}$ filter for an ordinary squared norm in [separated-midpoint.md](separated-midpoint.md). The factor in (14) is chosen for a Duhamel norm. Both retain their exact thermal spectral weight rather than subtracting an infinite positive contact term.

Equation (15) does not imply a bound on $W''(t)$ throughout a source interval. Away from $t=0$, the tilted Hamiltonian no longer generates the time evolution used in (14). The resulting affine operator is also not the sharply local Euclidean source needed by a direct spatial chessboard argument. Its self-adjoint domain, exponential integrability, localization, and continuum source family need separate control. The result is a concrete ultraviolet-finite starting response and a precise exclusion of the naive static-source criterion, not a bound on the continued cubic correlator.
