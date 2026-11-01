# Paired coupling transport of local Rényi divergence

This note gives an exact finite-regulator derivative for $\widetilde D_q(\rho_g\Vert\sigma_g)$ when both states vary with an exactly marginal coupling. A second formulation through escort states avoids an artificial $1/(q-1)$ loss near order one. Common unitary dressing cancels exactly, provided it acts on the same local algebra. The remaining quantity is a mixed local modular response, not the Zamolodchikov metric alone.

## A fixed local algebra

Let $\rho_g$ and $\sigma_g$ be differentiable faithful density operators on one fixed regulated local algebra, normalized to trace one. The intended application has $\rho_g$ the thermal restriction and $\sigma_g$ the vacuum restriction to a fixed ball. An identification of the algebras at different couplings is part of this setup. The formulas below are invariant under a common coupling-dependent unitary change of that identification.

Fix $q>1$ and put

\[
\gamma=\frac{q-1}{q},\qquad r=\frac\gamma2,
\qquad X_q=\sigma_g^{-r}\rho_g\sigma_g^{-r},
\qquad Z_q=\operatorname{Tr}X_q^q.
\tag{1}
\]

Then

\[
\widetilde D_q(\rho_g\Vert\sigma_g)=\frac1{q-1}\log Z_q.
\]

For a Hermitian tangent $B$, the Fréchet derivative of the inverse power is

\[
\mathcal L_{\sigma,r}(B)
=\mathrm D(\sigma^{-r})[B]
=-\frac{\sin(\pi r)}\pi
\int_0^\infty t^{-r}(\sigma+t)^{-1}B(\sigma+t)^{-1}\,dt.
\tag{2}
\]

The identity follows by differentiating the resolvent representation of $x^{-r}$; here $0<r<1/2$, so the integral converges for faithful finite matrices. Therefore

\[
\dot X_q
=\sigma^{-r}\dot\rho\sigma^{-r}
+\mathcal L_{\sigma,r}(\dot\sigma)\rho\sigma^{-r}
+\sigma^{-r}\rho\mathcal L_{\sigma,r}(\dot\sigma),
\tag{3}
\]

and tracial differentiation gives the exact paired derivative

\[
\boxed{
\frac{d}{dg}\widetilde D_q(\rho_g\Vert\sigma_g)
=\frac1\gamma\frac{\operatorname{Tr}(X_q^{q-1}\dot X_q)}{Z_q}.
}
\tag{4}
\]

Equations (2)–(4) can be evaluated by finite-matrix divided differences; a systematic treatment of these derivatives and the resulting Rényi information matrices is given in [Wilde, arXiv:2510.02218, Appendix B and sections 5–8](https://arxiv.org/html/2510.02218#A2). Equation (4) contains a reference-state derivative of the same status as the thermal derivative. Freezing $\sigma_g$ would compute a different quantity.

## Exact cancellation of common unitary dressing

Let $K_g$ be any Hermitian operator on the regulated local algebra, and define a covariant tangent

\[
\nabla_g A=\dot A+i[K_g,A].
\tag{5}
\]

Functional calculus is unitarily covariant, so

\[
\mathrm Df(A)[i[K_g,A]]=i[K_g,f(A)].
\]

Replacing $\dot\rho,\dot\sigma$ by $\nabla\rho,\nabla\sigma$ in (3) therefore replaces $\dot X_q$ by $\nabla X_q=\dot X_q+i[K_g,X_q]$. The commutator contributes zero to the trace in (4). Hence (4) is unchanged by this replacement.

If the entire coupling variation is a common unitary dressing,

\[
\dot\rho=-i[K_g,\rho],\qquad
\dot\sigma=-i[K_g,\sigma],
\]

both covariant tangents vanish and the divergence is constant. More generally, a justified common unitary component can be removed before estimating the residual response.

This statement does not identify the interacting thermal and vacuum states with free states by a local unitary. A global unitary carrying one vacuum vector into another need not preserve the chosen ball algebra. After restricting to a ball it need not induce a common channel, let alone a local unitary, on the two compared states. Exactly marginal deformation also changes nonprotected spectral and OPE data. A claimed common local dressing requires a separate construction.

One can write (3) entirely in terms of a residual paired tangent. Define

\[
A_{\sigma,r}=-\sigma^r\mathcal L_{\sigma,r}(\nabla\sigma).
\]

Then

\[
\nabla X_q
=\sigma^{-r}\bigl(\nabla\rho-A_{\sigma,r}\rho
-\rho A_{\sigma,r}^{\dagger}\bigr)\sigma^{-r}.
\tag{6}
\]

This is a useful exact weighted-$L^q$ expression. Its crude norm bound

\[
\left|\frac{d}{dg}\widetilde D_q\right|
\leq\frac1\gamma\frac{\|\nabla X_q\|_q}{\|X_q\|_q}
\tag{7}
\]

usually loses the trace cancellation responsible for a finite $q\downarrow1$ limit. In particular, $\operatorname{Tr}\nabla\rho=0$ does not make $\|\nabla\rho\|_1$ small. Equation (7) should not be used as evidence that a $1/\gamma$ loss is physically necessary.

## An escort average removes the artificial order loss

For every $u>1$ define

\[
X_u=\sigma_g^{-(u-1)/(2u)}\rho_g
\sigma_g^{-(u-1)/(2u)},
\qquad
\eta_{u,g}=\frac{X_u^u}{\operatorname{Tr}X_u^u},
\qquad \eta_{1,g}=\rho_g.
\tag{8}
\]

These are the sandwiched escort states, not ordinary thermal states at a changed temperature. Differentiating in $u$ at fixed $g$ gives

\[
\partial_u X_u=-\frac1{2u^2}
\bigl[(\log\sigma_g)X_u+X_u\log\sigma_g\bigr].
\]

With $F(u)=\log\operatorname{Tr}X_u^u$, one finds

\[
uF'(u)-F(u)=D(\eta_{u,g}\Vert\sigma_g).
\]

Since $F(1)=0$, integration proves

\[
\boxed{
\widetilde D_q(\rho_g\Vert\sigma_g)
=\frac q{q-1}\int_1^q
\frac{D(\eta_{u,g}\Vert\sigma_g)}{u^2}\,du.
}
\tag{9}
\]

The measure $\frac q{q-1}u^{-2}du$ has total mass one. Thus a uniform estimate of the coupling derivative of the escort relative entropies produces the same estimate for $\partial_g\widetilde D_q$, with no $1/(q-1)$ penalty.

The finite-matrix refined identity appears in [Bao, Moosa and Shehzad, *The holographic dual of Rényi relative entropy*](https://doi.org/10.1007/JHEP08(2019)099). [Kibe and Roy, arXiv:2608.21214v2, Theorem 2.1 and equations (2.42)–(2.46)](https://arxiv.org/html/2608.21214v2#S2.SS3) extends the integral representation to arbitrary von Neumann algebras. Its upper-order theorem assumes finiteness at the chosen endpoint. To prove finiteness by transport, one must first use the finite-regulator identity and establish a uniform bound; invoking the algebraic identity alone would be circular.

## The exact paired relative-entropy response

For faithful $\eta_g,\sigma_g$, let

\[
L=\log\eta-\log\sigma,
\qquad D=\operatorname{Tr}\eta L,
\]

and define the Kubo–Mori map

\[
\Omega_\eta(B)=\int_0^1\eta^sB\eta^{1-s}\,ds,
\qquad
\Omega_\eta^{-1}(A)
=\int_0^\infty(\eta+t)^{-1}A(\eta+t)^{-1}\,dt.
\tag{10}
\]

The covariant logarithmic scores are

\[
\ell_\eta=\Omega_\eta^{-1}(\nabla\eta),
\qquad
\ell_\sigma=\Omega_\sigma^{-1}(\nabla\sigma).
\tag{11}
\]

They are Hermitian and centered in their respective states. A direct derivative of $D(\eta\Vert\sigma)$ gives

\[
\begin{aligned}
\mathcal J(\eta,\sigma)
:=\frac d{dg}D(\eta_g\Vert\sigma_g)
&=\operatorname{Tr}\bigl[(\nabla\eta)(\log\eta-\log\sigma)\bigr]
-\operatorname{Tr}\eta\,\Omega_\sigma^{-1}(\nabla\sigma)\\
&=\langle\ell_\eta,L-DI\rangle_{\eta,\mathrm{BKM}}
-\operatorname{Tr}(\eta-\sigma)\ell_\sigma,
\end{aligned}
\tag{12}
\]

where

\[
\langle A,B\rangle_{\eta,\mathrm{BKM}}
=\int_0^1\operatorname{Tr}\eta^sA^\dagger\eta^{1-s}B\,ds.
\]

The common-commutator contribution cancels between the two terms in (12); consequently the whole expression is independent of the choice of $K_g$. The relevant BKM Fisher information is

\[
I_\eta=\langle\ell_\eta,\ell_\eta\rangle_{\eta,\mathrm{BKM}}
=\operatorname{Tr}(\nabla\eta)\Omega_\eta^{-1}(\nabla\eta).
\tag{13}
\]

This is the Hessian of ordinary relative entropy, with the logarithmic-mean kernel; it is not the symmetric-logarithmic-derivative Fisher information. The resolvent and spectral formulas are recorded in [Wilde, arXiv:2510.02218, equations (3.4)–(3.8)](https://arxiv.org/html/2510.02218#S3).

Cauchy–Schwarz gives one sufficient bound,

\[
\boxed{
|\mathcal J(\eta,\sigma)|
\leq\sqrt{I_\eta\,V_{\eta,\mathrm{BKM}}(L)}
+\sqrt{I_\sigma\,\chi^2_{\sigma,\mathrm{BKM}}(\eta)},
}
\tag{14}
\]

where

\[
V_{\eta,\mathrm{BKM}}(L)
=\langle L-DI,L-DI\rangle_{\eta,\mathrm{BKM}},
\qquad
\chi^2_{\sigma,\mathrm{BKM}}(\eta)
=\operatorname{Tr}(\eta-\sigma)
\Omega_\sigma^{-1}(\eta-\sigma).
\tag{15}
\]

Equation (14) makes the additional information explicit: a Fisher susceptibility alone does not control the relative-log variance or the weighted separation of the two states. Moreover, splitting (12) into two absolute bounds can discard a useful thermal-versus-vacuum ultraviolet cancellation. For the interacting application, a direct estimate on the combined expression (12) may be substantially better than (14).

## A coupling-transport criterion

Consider a coupling interval $[g_0,g_1]$, ranks $N$, and a family of faithful finite-regulator restrictions of the same local states. Suppose there is an order $q_0>1$ and the following regulator-independent bounds:

\[
\widetilde D_{q_0}(\rho_{N,g_0}\Vert\sigma_{N,g_0})\leq B_N,
\tag{16}
\]

\[
\mathcal J(\eta_{u,N,g},\sigma_{N,g})\leq M_N(g)
\quad\text{for }1\leq u\leq q_0,
\qquad
\int_{g_0}^{g_1}M_N(g)\,dg<\infty.
\tag{17}
\]

A one-sided estimate suffices for an upper bound; an absolute-value estimate is stronger. Differentiating (9), or integrating (12) first and then averaging, proves

\[
\boxed{
\widetilde D_q(\rho_{N,g_1}\Vert\sigma_{N,g_1})
\leq B_N+\int_{g_0}^{g_1}M_N(g)\,dg,
\qquad1<q\leq q_0.
}
\tag{18}
\]

The proof uses only that the escort measure in (9) is a probability measure and that $\widetilde D_q(g_0)\leq\widetilde D_{q_0}(g_0)$. No Gaussian structure along the coupling path is assumed.

A rigorous continuum version follows if these are estimates on restrictions to an increasing generating family of subalgebras of one common local von Neumann algebra, with normal limiting states: apply [Hiai and Mosonyi, arXiv:2110.07320, Theorem 3.1](https://arxiv.org/html/2110.07320#S3.SS1) to the uniform bound (18). Other regulator constructions require their own convergence or lower-semicontinuity argument. Merely declaring a lattice cutoff is not a proof of the needed continuum passage.

If $B_N+\int M_N=O(c_N^A)$ for a finite $A$, choose any $\kappa\geq A$ and $q_N=1+c_N^{-\kappa}\leq q_0$. Equation (18) then yields exactly the near-one Rényi budget of [entropy-to-moment.md](entropy-to-moment.md). A fixed interval above one is a convenient sufficient hypothesis; one may instead work on the smaller rank-dependent escort interval actually needed.

There is a coordinate-invariant version if a separate response estimate in terms of the conformal-manifold metric can be proved. Let $g^i(s)$ parametrize a path and suppose, uniformly over the required escort interval and regulator,

\[
\mathcal J_s(\eta_{u,N,s},\sigma_{N,s})
\leq A_N\sqrt{G_{i\bar j,N}(g(s))\dot g^i(s)\dot{\bar g}^{\bar j}(s)}.
\tag{19}
\]

Then (18) gives

\[
\boxed{\widetilde D_q(s_1)\leq B_N+A_N L_{\rm Zam}[g],}
\qquad
L_{\rm Zam}[g]=\int_{s_0}^{s_1}
\sqrt{G_{i\bar j,N}\dot g^i\dot{\bar g}^{\bar j}}\,ds.
\tag{20}
\]

Equation (19) is the additional dynamical estimate; it is not a consequence of defining the Zamolodchikov metric. A path beginning at an infinite-distance free cusp cannot be controlled by (20) with a nondecaying constant $A_N$ alone. One would need an integrable improvement of the response near that endpoint, or a finite-coupling anchor whose local Rényi bound is established separately.

## Meaning for marginal conformal perturbation

A first coupling derivative of a Gibbs state is a centered Duhamel insertion of the marginal Hamiltonian perturbation, while the vacuum tangent is generated by the corresponding vacuum preparation. After spatial restriction, neither score is simply the local marginal operator. In (12), these insertions are tested against the relative modular logarithm. At $u>1$, the state $\eta_{u,g}$ also contains inverse powers of the local vacuum density, and its response involves modularly transported insertions.

The Zamolodchikov coefficient fixes the separated vacuum two-point function of the dimension-four marginal operator. It does not specify these thermal, local, or escort mixed correlators. In the explicit four-dimensional calculation in [marginal-metric-obstruction.md](marginal-metric-obstruction.md), that same coefficient multiplies a vacuum fidelity susceptibility diverging as the inverse cube of the preparation cutoff. Thus separate unregulated score estimates do not become finite merely because the coefficient is protected.

The concrete interacting task is (17): establish a rank-polynomial, regulator-uniform upper bound on the combined local escort response (12), after any legitimate common dressing has been removed. A proof could use conformal perturbation theory with controlled contact terms, a local modular continuity estimate, or a direct estimate of the marginal insertions in the escort family. The Zamolodchikov metric and the ball vacuum modular generator do not by themselves provide that estimate.
