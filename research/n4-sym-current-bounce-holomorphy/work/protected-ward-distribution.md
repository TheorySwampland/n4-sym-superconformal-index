# Protected Ward exchange as a distribution

## Result

The homogeneous R-current Wilson coefficient in the fermionic Ward defect has simple and double massless poles in momentum space. Its retarded discontinuity consists of lightcone delta distributions and their derivatives. These are nonlocal lightcone terms, not removable contact polynomials. Their imaginary-frequency resolvent and second spatial-momentum difference are nonzero.

This statement concerns the specified homogeneous OPE block. A local OPE does not by itself decompose the exact thermal plasma spectrum into an isolated massless pole plus a remainder. The [local double-variation formulation](local-ward-remainder.md) defines the defect through ordinary local correlators, so this protected block does not require an independent thermodynamic limit of a global supercharge insertion.

## Fourier transform of the tensor basis

Use Euclidean Fourier transform \(\widetilde f(p)=\int d^4x\,e^{-ip\cdot x}f(x)\). The two tensors of scaling degree two give

\[
\mathcal F\left[\frac{\sigma_E^\mu}{x^2}\right]
=\frac{4\pi^2\sigma_E^\mu}{p_E^2},
\tag{1}
\]

\[
\mathcal F\left[\frac{x^\mu(x\cdot\sigma_E)}{(x^2)^2}\right]
=\frac{2\pi^2\sigma_E^\mu}{p_E^2}
-\frac{4\pi^2p_E^\mu(p_E\cdot\sigma_E)}{(p_E^2)^2}.
\tag{2}
\]

For example, start with the analytically extended transform \(\mathcal F[(x^2)^{-2}]=-\pi^2\log p_E^2\), modulo a constant. Multiplication by \(x^\mu x^\nu\) acts as \(-\partial_{p_\mu}\partial_{p_\nu}\), which yields (2). Its constant ambiguity drops out. The tensor in (2) is locally integrable at the origin, so the original scaling-degree-two block has no required ultraviolet contact subtraction.

For explicit Wick conventions, take \(\sigma_E=(\mathbf1,i\boldsymbol\sigma)\), \(\sigma_M=(\mathbf1,\boldsymbol\sigma)\), continue \(p_E^0=-iz\), and remove the free-index factors \(\xi_0=1,\xi_i=i\). Put

\[
s_z=z^2-\mathbf k^2,
\qquad p^\mu=(z,\mathbf k),
\qquad\not p=z\mathbf1-\mathbf k\cdot\boldsymbol\sigma.
\]

With the retarded convention specified below, the corresponding homogeneous kernels are

\[
R_1^\mu(z,\mathbf k)=\frac{4\pi^2\sigma_M^\mu}{s_z},
\qquad
R_2^\mu(z,\mathbf k)=\frac{2\pi^2\sigma_M^\mu}{s_z}
-\frac{4\pi^2p^\mu\not p}{s_z^2}.
\tag{3}
\]

Writing the free-index Wick factors explicitly avoids treating the spatial numerator signs as those of the temporal component.

## Retarded and resolvent convention

Let

\[
F_W(t,\mathbf k)=\langle W\{\chi(t,\mathbf k),\chi^\dagger(0)\}\rangle,
\qquad
w(\omega,\mathbf k)=\int dt\,e^{i\omega t}F_W(t,\mathbf k).
\]

Define the conventional retarded anticommutator kernel and its analytic imaginary-frequency resolvent by

\[
\begin{aligned}
R_W(z,\mathbf k)
&=-i\int_0^\infty dt\,e^{izt}F_W(t,\mathbf k)
=\int\frac{d\omega}{2\pi}\frac{w(\omega,\mathbf k)}{z-\omega},\\
G_{W,E}(\Omega,\mathbf k)
&:=-R_W(i\Omega,\mathbf k)
=\int\frac{d\omega}{2\pi}\frac{w(\omega,\mathbf k)}{\omega-i\Omega}.
\end{aligned}
\tag{4}
\]

Subtractions are retained if the full correlator requires them. The finite homogeneous block below decays sufficiently for (4) without additional subtractions. For its real signed spectral distribution,

\[
w(\omega,\mathbf k)=-2\operatorname{Im}R_W(\omega+i0,\mathbf k).
\]

The notation \(G_{W,E}\) in (4) denotes an analytic resolvent. It is not automatically the compact Euclidean-time Fourier transform of a correlator with \(W\) inserted. Although \([\rho W,H]=0\), the functional weighted by \(\rho W\) need not satisfy the ordinary fermionic KMS relation when \([W,\chi]\neq0\).

For a bosonic paired Ward identity, the relevant term is

\[
\mathcal E_W(\Omega,k)
=2\int_0^\infty\frac{d\omega}{\pi}
\frac{\omega w_-(\omega,k)}{\omega^2+\Omega^2}
=2\,\frac{G_{W,E}(\Omega,k)+G_{W,E}(-\Omega,k)}2,
\tag{5}
\]

where \(w_-\) is the odd-frequency part. This fixes the factor of two relative to a single resolvent.

## Lightcone support

For \(k=|\mathbf k|>0\), set \(s=\omega^2-k^2\). The boundary-value identities are

\[
\operatorname{Im}s_{\omega+i0}^{-1}
=-\pi\operatorname{sgn}\omega\,\delta(s),
\qquad
\operatorname{Im}s_{\omega+i0}^{-2}
=\pi\operatorname{sgn}\omega\,\delta'(s).
\]

Thus (3) gives

\[
\begin{aligned}
w_1^\mu&=8\pi^3\operatorname{sgn}\omega\,
\sigma_M^\mu\delta(s),\\
w_2^\mu&=4\pi^3\operatorname{sgn}\omega\,
\sigma_M^\mu\delta(s)
+8\pi^3\operatorname{sgn}\omega\,
p^\mu\not p\,\delta'(s).
\end{aligned}
\tag{6}
\]

Here \(\delta'\) differentiates its scalar argument \(s\). The position-space graded discontinuity likewise lies on the lightcone, with \(\delta(x_M^2)\) and tensor multiples of \(\delta'(x_M^2)\). Local terms at coincidence must be kept separately if the full Ward identity generates them.

At \(k=0\), expressions such as \(\delta(\omega^2)\) are not a valid substitute for the limit. Take the boundary value of the retarded function first. In particular,

\[
\operatorname{Im}(\omega+i0)^{-2}=\pi\delta'(\omega).
\tag{7}
\]

The resulting zero-frequency derivative distributions are not contact terms in time: they encode the spatial integral of a lightcone contribution. Their half-line resolvents are defined by the full-line expression (4), or by the controlled \(k\downarrow0\) limit.

## Actual protected coefficient

For the protected current-exchange coefficient derived in [current-protected-exchange.md](current-protected-exchange.md), write the two directed spin choices as

\[
G_{W,E}^{\eta}(\Omega,k)
=\frac{\varepsilon}{18}
\frac{3k^2-\Omega^2+4\eta i\Omega k}{(\Omega^2+k^2)^2},
\qquad\eta=\pm1.
\tag{8}
\]

Here \(\varepsilon\) is the energy density in that coefficient convention and \(\chi\) is unnormalized. Equation (8) is used as input in this distribution calculation; its R-generator and spinor contractions belong to the separate coefficient derivation.

The matching retarded function is

\[
R_W^\eta(z,k)
=-\frac{\varepsilon}{18}
\frac{z^2+3k^2+4\eta zk}{(z^2-k^2)^2}.
\tag{9}
\]

For \(k>0\), its spectral boundary value is

\[
\boxed{
w^\eta(\omega,k)
=\frac{\varepsilon\pi}{9}\operatorname{sgn}\omega
\left[-\delta(s)+4k(k+\eta\omega)\delta'(s)\right].}
\tag{10}
\]

To obtain this form use \(s\delta'(s)=-\delta(s)\). At zero momentum,

\[
R_W(z,0)=-\frac{\varepsilon}{18z^2},
\qquad
w(\omega,0)=\frac{\varepsilon\pi}{9}\delta'(\omega),
\qquad
G_{W,E}(\Omega,0)=-\frac{\varepsilon}{18\Omega^2}.
\tag{11}
\]

The term proportional to \(\eta\omega\operatorname{sgn}\omega\) in (10) is even in frequency. It does not enter \(w_-\) or (5). Therefore the protected contribution to the paired bosonic Ward resolvent is twice

\[
\overline G_{W,E}(\Omega,k)
=\frac{\varepsilon(3k^2-\Omega^2)}{18(\Omega^2+k^2)^2}.
\tag{12}
\]

## Spatial difference

Set \(a=\Omega^2>0\), \(b=Q^2>0\), and define \(\Delta_Qf=f(0)-2f(b)+f(2b)\) for a function of \(z=k^2\). Direct algebra gives

\[
K_1:=\Delta_Q\frac1{a+z}
=\frac{2b^2}{a(a+b)(a+2b)},
\]

\[
K_2:=\Delta_Q\frac1{(a+z)^2}
=\frac{2b^2(3a^2+6ab+2b^2)}{a^2(a+b)^2(a+2b)^2}.
\tag{13}
\]

Since (12) equals \(\varepsilon[3/(a+z)-4a/(a+z)^2]/18\),

\[
\boxed{
\Delta_Q\overline G_{W,E}
=-\frac{\varepsilon b^2(9a^2+15ab+2b^2)}
{9a(a+b)^2(a+2b)^2}
\sim-\frac{\varepsilon Q^4}{\Omega^6}.}
\tag{14}
\]

The contribution to \(\Delta_Q\mathcal E_W\) is twice (14). Thus the protected term survives the contact-cancelled spatial difference. Its signed value is compatible with the Ward defect having no positivity property.

## Scope of the Wilson block

The full R-current Wilson coefficient can be continued as the homogeneous distributions above. This fixes its ultraviolet analytic contribution and the corresponding formal lightcone distribution. It does not prove that the exact finite-temperature Ward defect contains a separately identifiable massless excitation with weight (10). Multiplying an OPE coefficient by a position cutoff, or completing it outside its local domain, changes its finite-frequency spectral representation. In particular, vanishing of this block's discontinuity away from the lightcone is not a bound on the full Ward-defect continuum.

The coefficient can be read locally as \(\mathcal L_q(J_\mu)=-\tfrac12\langle\delta_{q^\dagger}\delta_qJ_\mu\rangle\), evaluated by the local FZ identity in terms of the ordinary stress expectation. This definition avoids a separate global-insertion limit. The historical shorthand \(\langle WJ_\mu\rangle\) agrees with it at a conserved-charge Gibbs regulator; identifying a thermodynamic limit of that global product still requires the trace, boundary, and curvature conditions in [thermal supersymmetry pairing](thermal-susy-pairing.md) and [the local Ward formulation](local-ward-remainder.md). No supersymmetric thermal vacuum, positive defect measure, or ordinary KMS identity for a \(\rho W\)-weighted functional has been assumed.
