# Janus cost and marginal coupling transport

The exact $\mathcal N=4$ conformal-manifold metric and supersymmetric Janus partition function give a controlled cost along the coupling trajectory of problem 117. Their rank dependence is compatible with an eventual near-one Rényi argument. They do not, by themselves, transport the local thermal-versus-vacuum bound in [free-local-renyi-upper.md](free-local-renyi-upper.md) to interacting SYM. This note derives the exact cost, tests its ultraviolet interpretation, and identifies the missing thermal comparison.

## Exact protected metric and interface ratio

At fixed rank, write

\[
d_G=N^2-1=4c_N,
\qquad \tau=\frac{\theta}{2\pi}+iy,
\qquad y=\frac{4\pi}{g_{\rm YM}^2}
=\frac{4\pi N}{\lambda}.
\tag{1}
\]

For the conformal mass choice on $S^4$, localization reduces $\mathcal N=4$ SYM to a Gaussian matrix integral. Rescaling its Cartan variables gives the exact coupling dependence

\[
Z_{S^4}(\tau,\bar\tau)=C_N\,y^{-d_G/2}
\tag{2}
\]

up to the familiar holomorphic/antiholomorphic local-counterterm factors. The Gaussian reduction is the $\mathcal N=4$ specialization of [Pestun, arXiv:0712.2824](https://arxiv.org/abs/0712.2824); [Gerchkovitz, Gomis and Komargodski, arXiv:1405.7271, Eqs. (5.16)–(5.17)](https://arxiv.org/abs/1405.7271) identify $K=12\log Z_{S^4}$ and discuss the conformal mass choice and Kähler ambiguity. In these conventions,

\[
K(\tau,\bar\tau)=-6d_G\log y+\text{Kähler transformation},
\qquad
g_{\tau\bar\tau}=\partial_\tau\partial_{\bar\tau}K
=\frac{3d_G}{2y^2}=\frac{6c_N}{y^2}.
\tag{3}
\]

Along $\theta=0$, using the line-element convention $ds^2=g_{\tau\bar\tau}d\tau d\bar\tau$,

\[
ds^2=6c_N(d\log\lambda)^2,
\qquad
L(\lambda_-,\lambda_+)=\sqrt{6c_N}
\left|\log\frac{\lambda_+}{\lambda_-}\right|.
\tag{4}
\]

A different conventional normalization of the Zamolodchikov metric only rescales these constants. The logarithmic coupling dependence and central-charge factor are exact. The strictly free point $\lambda_-=0$ lies at infinite distance; a finite-length transport theorem would have to start at a positive coupling and separately control the approach from zero.

For an explicit conversion, Baggio–Niarchos–Papadodimas use a marginal operator four times the one in the present convention, and hence $G_{\tau\bar\tau}=96c_N/y^2=16g_{\tau\bar\tau}$; their section 2.3, footnote 7 in [arXiv:1409.4212](https://arxiv.org/html/1409.4212#S2.SS3) states this normalization change. That is the convention used in [marginal-metric-obstruction.md](marginal-metric-obstruction.md).

Supersymmetric Janus localization analytically continues $Z_{S^4}(\tau,\bar\tau)$ to $Z^{\mathcal I}_{\rm SUSY}(\tau_+,\bar\tau_-)$. At $\theta_\pm=0$, (2) therefore gives the Kähler-invariant normalized ratio

\[
\begin{aligned}
\mathfrak F_J
&:=\frac{|Z^{\mathcal I}_{\rm SUSY}(\tau_+,\bar\tau_-)|}
{[Z_{S^4}(\tau_+,\bar\tau_+)Z_{S^4}(\tau_-,\bar\tau_-)]^{1/2}}\\
&=\left(\frac{2\sqrt{y_+y_-}}{y_++y_-}\right)^{d_G/2}
=\operatorname{sech}^{\,2c_N}
\left(\frac12\log\frac{\lambda_+}{\lambda_-}\right).
\end{aligned}
\tag{5}
\]

Its logarithmic cost is

\[
\mathcal C_J:=-\log\mathfrak F_J
=2c_N\log\cosh\left(\frac12\log\frac{\lambda_+}{\lambda_-}\right)
=\frac{\mathcal D}{24},
\tag{6}
\]

where $\mathcal D$ is Calabi's diastasis for (3). The Janus analytic continuation and the diastasis relation are derived in [Goto, Nagano, Nishioka and Okuda, arXiv:2005.10833, section 4.4](https://arxiv.org/html/2005.10833v2#S4.SS4). Their identification of the physical conformal-interface entropy with the supersymmetric expression uses an explicit additional assumption: their Eq. (1.6) identifies the conformal-interface sphere partition function with the absolute value of the supersymmetric sphere partition function. The exact localization ratio (5) does not require treating that physical-entropy identification as proved.

For nearby couplings, putting $u=\log(\lambda_+/\lambda_-)$ gives

\[
\mathcal C_J=\frac{c_N}{4}u^2+O(c_Nu^4)=\frac{L^2}{24}+O(u^4).
\tag{7}
\]

For fixed $\lambda_->0$ and $\lambda_+=\sqrt N$,

\[
\boxed{
\mathcal C_J=\frac{c_N}{2}\log N+O(c_N).
}
\tag{8}
\]

This is not too large for the desired entropy-to-moment strategy. If an appropriate local divergence were bounded by $O(c_N\log N)$, choosing the Hölder conjugate $p\asymp c_N$ would leave only a power of $N$ in $\exp(D/p)$. Alternatively, increasing $p$ by a fixed power of $c_N$ could absorb any fixed logarithmic factor. The failure of the Janus route is thus not simply that (5) is exponentially small.

## What the interface ratio does not compare

The quantity needed for the midpoint route is

\[
F_q(s)=\widetilde D_q\bigl(
\rho^{B_R}_{\beta,s}\Vert\sigma^{B_R}_{0,s}\bigr),
\qquad s=\log\lambda,
\tag{9}
\]

where both states are restrictions of the same ordinary interacting theory at coupling $s$. Equation (5) instead compares supersymmetric Euclidean sphere path integrals with different couplings on the two sides of an interface. The half-BPS interface uses a coupling multiplet with additional background/auxiliary-field terms. The physical thermal state in problem 117 has ordinary antiperiodic fermions, and no supersymmetric background that preserves the localization charge is part of its definition.

Three precise distinctions prevent (5) from proving an upper bound on (9).

* Even if $\mathfrak F_J$ were identified with an ordinary root fidelity $F(\rho,\sigma)=\operatorname{Tr}\sqrt{\sqrt\sigma\rho\sqrt\sigma}$ for an appropriate state pair, it would give $\widetilde D_{1/2}=-2\log F$. Monotonicity in Rényi order gives a **lower** bound on $\widetilde D_q$ for $q>1$, not an upper bound.
* A Euclidean interface insertion is an amplitude map between Hilbert spaces. It is not automatically a trace-preserving quantum channel that simultaneously transports the vacuum and the ordinary Gibbs state. Normalizing a map $J\rho J^\dagger$ introduces a state-dependent denominator. A vacuum partition-function ratio does not control that denominator in a thermal state, or the map's weighted $L^q$ norm.
* The protected metric fixes a vacuum two-point function of marginal operators. Thermal transport involves their matrix elements between occupied excited states and the local relative modular operator. These are not the protected two-point data entering (3).

In particular, no operator-norm estimate for the complete Janus interface follows from its vacuum amplitude. The normalized sphere quantity is one matrix element in a folded Euclidean construction, not a supremum over states.

## Ultraviolet fidelity test

The relation to physical fidelity can be tested without holography. Let $s$ be a real exactly marginal coordinate and let $\mathcal M_s$ be the corresponding dimension-four Hermitian marginal operator, with separated-point vacuum two-point function

\[
\langle\mathcal M_s(x)\mathcal M_s(0)\rangle_0
=\frac{C_s}{|x|^8},\qquad C_s>0.
\tag{10}
\]

In a fixed regulated identification of the Hilbert spaces, the Euclidean vacuum-overlap susceptibility for a change $s\to s+ds$ is

\[
G_{ss}(\epsilon)=\frac12
\int_\epsilon^\infty d\tau
\int_{-\infty}^{-\epsilon}d\tau'
\int d^3x\,d^3y\,
\langle\mathcal M_s(\tau,\mathbf x)
\mathcal M_s(\tau',\mathbf y)\rangle_0.
\tag{11}
\]

This is the field-theory formula in [Miyaji et al., arXiv:1507.07555, Eq. (7)](https://arxiv.org/html/1507.07555). Its regulator inserts a Euclidean collar of width $2\epsilon$; it is not the supersymmetric renormalization scheme for (5). In a large spatial volume $V_3$, direct integration gives

\[
\int_{\mathbb R^3}\frac{d^3r}{(r^2+t^2)^4}
=\frac{\pi^2}{8t^5},
\qquad
\int_\epsilon^\infty du\int_\epsilon^\infty dv\,(u+v)^{-5}
=\frac1{96\epsilon^3}.
\tag{12}
\]

Hence

\[
\boxed{
G_{ss}(\epsilon)=
\frac{\pi^2 C_s V_3}{1536\epsilon^3}
\quad\text{at leading ultraviolet order}.
}
\tag{13}
\]

The normalized overlap behaves as $1-G_{ss}(\epsilon)(ds)^2+O((ds)^3)$. For the coordinate $s=\log\lambda$, the exact metric implies $C_s$ is a fixed convention-dependent multiple of $c_N$. Supersymmetry protects this coefficient; it does not remove the $V_3/\epsilon^3$ cost of the ordinary sharp coupling change. The finite normalized Janus ratio cannot be substituted for the cutoff-uniform fidelity or weighted norm of that change without explaining the subtraction and the change of interface action. [Bak and Trivella, arXiv:1707.05366](https://arxiv.org/abs/1707.05366) explicitly distinguish the regularization and renormalization of information metrics and interface free energies.

This calculation concerns cross-coupling overlap, not the same-coupling thermal-versus-vacuum divergence (9). It therefore does not establish a divergence of (9). Its role is to rule out identifying the protected finite interface cost with a regulator-independent transport norm by notation alone.

## Cancellation in a thermal comparison

There is a useful refinement of the ultraviolet test. At the same coupling, the identity term in the marginal-operator OPE is state-independent:

\[
\mathcal M_s(x)\mathcal M_s(0)
=\frac{C_s}{|x|^8}\mathbf1
+\sum_A C_{ssA}(x)\mathcal O_A(0).
\tag{14}
\]

Subtracting the thermal and vacuum two-point functions cancels precisely the term fixed by the Zamolodchikov metric. The remaining terms contain thermal one-point functions and nontrivial OPE data. In an R-symmetry-preserving state only R-singlet contributions survive; this is not a protection theorem for their coefficients or one-point functions.

For the particular half-space susceptibility kernel in (11), an exchanged operator of dimension $\Delta_A$ contributes near coincidence like

\[
\int_0 d\varrho\,\varrho^{\Delta_A-4},
\tag{15}
\]

because $d^3r\,du\,dv$ has five-dimensional scaling; equivalently, combining $u,v$ into $t=u+v$ gives the measure $t\,dt\,d^3r$ near the interface. Thus the identity term gives $\epsilon^{-3}$, an operator with $\Delta_A=3$ can give a logarithm, and dimensions above three are integrable in this test. The stress tensor has dimension four and is integrable here. Potential low-dimensional scalar terms must be examined with their actual OPE coefficients; no particular unprotected singlet contribution is asserted here.

The protected metric is therefore not a bound on the ultraviolet-subtracted thermal response: its contribution has canceled. Finiteness and rank dependence of the remainder require additional thermal OPE information. The susceptibility difference itself is not positive and does not become an information-theoretic divergence after subtracting its vacuum part.

## Exact derivative of the desired quantity

A finite regulator makes the required missing input concrete. Put $\gamma=(q-1)/q$ and

\[
X_s=\sigma_s^{-\gamma/2}\rho_s\sigma_s^{-\gamma/2},
\qquad F_q(s)=\frac1{q-1}\log\operatorname{Tr}X_s^q.
\]

Differentiation gives

\[
\frac{dF_q}{ds}
=\frac{q}{q-1}
\frac{\operatorname{Tr}(X_s^{q-1}\dot X_s)}
{\operatorname{Tr}X_s^q}.
\tag{16}
\]

For a full Gibbs density matrix, before restriction to the ball,

\[
\dot\rho_s=-\beta\int_0^1
\rho_s^{1-u}
\left(\dot H_s-\langle\dot H_s\rangle_{\rho_s}\right)
\rho_s^u\,du.
\tag{17}
\]

Restriction is applied after this derivative. The reference factors in $\dot X_s$ also contribute. For $\alpha=\gamma/2\in(0,1)$ their exact Fréchet derivative is

\[
\frac d{ds}\sigma_s^{-\alpha}
=-\frac{\sin\pi\alpha}{\pi}
\int_0^\infty t^{-\alpha}
(\sigma_s+t)^{-1}\dot\sigma_s
(\sigma_s+t)^{-1}\,dt.
\tag{18}
\]

Equations (16)–(18) exhibit marginal insertions in an escort-weighted thermal state and insertions coupled to local vacuum resolvents. The exact sphere metric fixes neither trace in (16). A proof based on marginal transport would need an estimate on these quantities that is uniform in regulator and rank, in a nonzero interval of orders $q>1$. One sufficient form would be

\[
\left|\frac{dF_{q_N}}{d\log\lambda}\right|
\leq A c_N^b
\tag{19}
\]

along a specified positive-coupling segment, together with a controlled starting value and existence of the derivative. Integration over a segment of length $O(\log N)$ would give $F_{q_N}=O(c_N^b\log N)$, useful in an appropriately chosen near-one Hölder estimate. Equation (19) is a missing interacting estimate, not a consequence of (3) or (6). The more specific escort-score formulation is developed in [marginal-renyi-transport.md](marginal-renyi-transport.md).

## Result

The protected quantities supply an exact coupling geometry and a finite-rank Janus ratio with favorable logarithmic coupling cost. They do not identify a channel or weighted operator inequality for the ordinary thermal/vacuum local pair. The sharp physical coupling-change fidelity has a protected but divergent ultraviolet cost; subtracting its state-independent term leaves unprotected thermal data. The strictly free starting point is also at infinite metric distance. This route isolates a precise transport theorem to seek, but does not presently extend the free-field Rényi bound to the SYM sequence in problem 117.
