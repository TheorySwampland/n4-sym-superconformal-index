# Affine marginal pressure and filtered response

For the actual protected marginal density of $\mathcal N=4$ SYM, the global affine-source pressure has a divergent positive curvature. Its leading ultraviolet term follows from the identity OPE and is present at fixed sphere radius, before any thermodynamic limit. Energy compensation does not cancel it. Consequently a regulator-independent quadratic bound on that global pressure cannot supply the conditional pressure hypothesis of [unequal-gradient-moment.md](unequal-gradient-moment.md).

This result does not establish divergence of the conditional pressure. An exact finite-algebra inequality instead bounds the thermal pairing using the BKM norm of the filtered residual and a higher Petz moment. A separate physical Coulomb-multiplet calculation explains why the affine source must also be distinguished from a nonlinear change of the SYM coupling. Its regulator and sphere qualifications are retained explicitly.

## Global ultraviolet coefficient

Use the conformal marginal representative already fixed in [small-ball-marginal-response.md](small-ball-marginal-response.md):

\[
\langle M_s(x)M_s(0)\rangle_0
=\frac{C_M}{|x|^8},\qquad
C_M=\frac{12c_N}{\pi^4},\qquad
c_N=\frac{N^2-1}{4}.
\tag{1}
\]

The separated coefficient is protected at finite rank. The primary source for protection is [Baggio, Niarchos, and Papadodimas, section 3.6](https://arxiv.org/html/1409.4212#S3.SS6); the conversion to the physical $s=\log\lambda$ density, including its distinction from the canonical action density, is recorded in the linked normalization note and [Giombi and Tseytlin, section 4](https://arxiv.org/html/2007.08512v4#S4).

Let $V(w)=\int w(x)M_s(0,x)\,d^3x$, with smooth real spatial smearing on a finite sphere, or compact smearing in a flat coordinate chart. At noncoincident Euclidean time, the identity OPE gives

\[
G_w(\tau)
:=\langle V(w,\tau)V(w,0)\rangle_{\beta,c}
=\frac{\pi^2C_M}{8\tau^5}\|w\|_2^2
+o(\tau^{-5}),\qquad \tau\downarrow0.
\tag{2}
\]

Indeed, the leading singularity is local and

\[
\int_{\mathbb R^3}\frac{d^3y}{(\tau^2+|y|^2)^4}
=\frac{\pi^2}{8\tau^5}.
\tag{3}
\]

Spatial derivatives of $w$, curvature, nonidentity OPE terms, and mean subtraction are lower order. Equation (2) uses the universal short-distance identity coefficient; it does not assume that a finite-temperature two-point function is protected. For Hermitian $V(w)$, the finite-regulator spectral representation makes $G_w(\tau)\geq0$ for $0<\tau<\beta$ after the zero-frequency mean is removed.

At a common finite regulator let $\mathsf R=e^{-\beta H}/Z$, let $V^c=V-\operatorname{Tr}\mathsf RV$, and define

\[
\Psi_{\mathsf R}(t;V^c)
=\log\operatorname{Tr}\exp(\log\mathsf R+tV^c).
\tag{4}
\]

Its second derivative is the positive BKM covariance,

\[
\Psi_{\mathsf R}''(0;V^c)
=\operatorname{Tr}V^c\Omega_{\mathsf R}(V^c)
=\frac1\beta\int_0^\beta G_w(\tau)\,d\tau.
\tag{5}
\]

With a symmetric Euclidean endpoint exclusion $\delta$, equations (2) and KMS reflection give the explicit divergent part

\[
\boxed{
\frac1\beta\int_\delta^{\beta-\delta}G_w(\tau)\,d\tau
=\frac{\pi^2C_M}{16\beta}\|w\|_2^2\delta^{-4}
+o(\delta^{-4})
=\frac{3c_N}{4\pi^2\beta}\|w\|_2^2\delta^{-4}
+o(\delta^{-4}).
}
\tag{6}
\]

The coefficient is specific to this endpoint prescription; the positivity and divergent curvature are not. At any regulator reproducing the separated correlator, the integral on a fixed $[\delta,\beta-\delta]$ is a positive lower contribution to (5). Taking the regulator away and then $\delta\downarrow0$ proves that the positive BKM form is infinite. This argument needs no identification between an energy cutoff and $\delta^{-1}$.

Thus there cannot be constants $a,t_0>0$, uniform in the ultraviolet regulator, such that

\[
\Psi_{\mathsf R}(\pm t;V^c)\leq\frac a2c_Nt^2
\quad(0\leq t\leq t_0).
\tag{7}
\]

A bound of this form would bound the second derivative at zero uniformly, contradicting (6). This conclusion rules out a quadratic pressure strip. Infinite curvature alone does not prove that the pressure is infinite for every nonzero $t$.

For a uniform source on $S^3$, $\|w\|_2^2=\operatorname{Vol}(S^3)$, but the obstruction already occurs for nonzero compact $w$. It is an ultraviolet issue in addition to the spectator-volume problem.

For the uniform compensated source $V_\perp^c=V^c-\alpha_EH^c$ of [isentropic-marginal-transport.md](isentropic-marginal-transport.md), the ultraviolet term is unchanged. In an energy basis, $H$ has no nonzero-energy-transition matrix elements, while those matrix elements produce (2). On the finite sphere $\operatorname{Var}_\beta H$ and the renormalized covariance $\operatorname{Cov}_\beta(V,H)=-\partial_\beta\langle V\rangle_\beta$ are finite at fixed temperature. Subtracting $\alpha_EH$ removes the conserved diagonal response but cannot cancel (6).

The positive pressure in (4) is different from a renormalized physical coupling free energy. Along a nonlinear Hamiltonian family $H(s)$,

\[
\partial_s^2\log Z(s)
=\beta^2\operatorname{Tr}V^c\Omega_{\mathsf R}(V^c)
-\beta\langle H''(s)\rangle_\beta,
\qquad V=H'(s).
\tag{8}
\]

The second term, and its source counterterm prescription, belongs to the nonlinear family. It is absent from (4). Contact subtraction that makes (8) finite does not make the positive quadratic form (5) finite.

## Local pressure versus the actual filtered tangent

For a faithful local state $\rho$, set $K=-\log\rho$ and

\[
m(u)=\frac{u/2}{\sinh(u/2)},\qquad
F=m(\operatorname{ad}_K)E,
\qquad
\dot\rho_{\rm res}=-\beta\Omega_\rho(F).
\tag{9}
\]

Here $E=\mathcal E_B(V^c)$ is the midpoint source of [conditional-midpoint-response.md](conditional-midpoint-response.md). The actual residual has

\[
I_{\rm res,BKM}
=\beta^2\operatorname{Tr}F\Omega_\rho(F).
\tag{10}
\]

By contrast, the conditional pressure curvature is $\operatorname{Tr}E\Omega_\rho(E)$. In a $\rho$ eigenbasis, if $u=\log(p_i/p_j)$, the corresponding entrywise ratio is

\[
\frac{\text{pressure coefficient for }E}
{\text{coefficient in }I_{\rm res,BKM}/\beta^2}
=m(u)^{-2}
=\left(\frac{2\sinh(u/2)}u\right)^2
\sim\frac{e^{|u|}}{u^2}.
\tag{11}
\]

There is therefore an exponential modular-frequency cost in inferring unfiltered pressure curvature from the filtered tangent. Equation (6) supplies an actual SYM instance of this distinction for the global source: the separated midpoint residual is ultraviolet finite for compact smearing, whereas the unfiltered global pressure curvature is infinite. It does not establish that $\mathcal E_B(V^c)$ has divergent local curvature. Conditional coarse-graining may remove part of the global spectral singularity, and proving what it removes requires an estimate of that map.

## Exact pairing using the filtered BKM norm

There is a finite-algebra alternative that keeps the source in (10). For any density matrix $\tau$, put $d=\tau-\rho$ and center $E,F$ in $\rho$. Then

\[
\boxed{
|\operatorname{Tr}dE|^2
\leq\chi_P^2(\tau\Vert\rho)
\operatorname{Tr}F\Omega_\rho(F),
\qquad
\chi_P^2(\tau\Vert\rho)=\operatorname{Tr}\tau^2\rho^{-1}-1.
}
\tag{12}
\]

To prove this, diagonalize $\rho$ and write $z_{ij}=\tfrac12\log(p_i/p_j)$,

\[
H_{ij}=\frac{2p_ip_j}{p_i+p_j},\qquad
L_{ij}=\sqrt{p_ip_j}\frac{\sinh z_{ij}}{z_{ij}}.
\tag{13}
\]

Since $d=d^*$,

\[
\chi_P^2(\tau\Vert\rho)
=\sum_{ij}\frac{|d_{ij}|^2}{H_{ij}}.
\]

Weighted Cauchy–Schwarz gives

\[
|\operatorname{Tr}dE|^2
\leq\chi_P^2(\tau\Vert\rho)\sum_{ij}H_{ij}|E_{ij}|^2.
\]

But $F_{ij}=z_{ij}E_{ij}/\sinh z_{ij}$, so

\[
\sum_{ij}H_{ij}|E_{ij}|^2
=\sum_{ij}L_{ij}\frac{\tanh z_{ij}}{z_{ij}}|F_{ij}|^2
\leq\operatorname{Tr}F\Omega_\rho(F).
\tag{14}
\]

This proves (12), including the continuous diagonal limits.

For the actual thermal-side escort $\tau_q$, use $X=\sigma^{-\gamma/2}\rho\sigma^{-\gamma/2}$, $\gamma=(q-1)/q$, $Z_q=\operatorname{Tr}X^q$, and $M_p=\operatorname{Tr}\rho^p\sigma^{1-p}$. The exact identity and the weighted trace estimate from [unequal-gradient-moment.md](unequal-gradient-moment.md) give

\[
\chi_P^2(\tau_q\Vert\rho)
=\frac{\operatorname{Tr}X^{2q-1}\sigma^{-\gamma}}{Z_q^2}-1
\leq\frac{M_{2q-1}}{Z_q^2}-1.
\tag{15}
\]

Combining (12), (15), and the exact midpoint derivative yields, for every $q>1$,

\[
\boxed{
|\mathcal J_q^{\rm mid}|
\leq\frac q{q-1}
\sqrt{\frac{M_{2q-1}}{Z_q^2}-1}
\sqrt{I_{\rm res,BKM}}.
}
\tag{16}
\]

This requires the physical filtered BKM tangent rather than the unfiltered pressure or midpoint source norm. It still exponentiates an $O(c_N)$ logarithmic moment bound, so it does not replace the linear-rank entropy-pressure conclusion without an additional estimate.

Simply moving the inverse filter to a new escort does not generally preserve positivity. Equality $\operatorname{Tr}(\tau-\rho)E=\operatorname{Tr}(\widehat\tau-\rho)F$ for every Hermitian $E$ forces $\widehat\tau=m^{-1}(\operatorname{ad}_{\log\rho})\tau$. Its Schur kernel has, on an unequal-eigenvalue pair, determinant $1-m(u)^{-2}<0$. Thus this inverse map is positive on every state only when $\rho$ is scalar. This is an exact algebraic obstruction to that particular positive-escort repair, not an assertion about the dynamics of SYM.

## Physical Coulomb-multiplet diagnostic

In unrescaled bosonic fields with canonical fermions, the flat canonical Hamiltonian has the schematic exact coupling placement

\[
H(s)=g^2K+g^{-2}U+H_F,
\qquad V_{\rm can}=\partial_sH=g^2K-g^{-2}U,
\qquad s=\log g^2.
\tag{17}
\]

The Gauss constraint is coupling independent in these variables. This is a canonical representative; equation-of-motion and time-derivative connection terms must be tracked before identifying it with the conformal density in (1).

For an affine deformation by $V_{\rm can}-\alpha H$, put $c=1+\eta\alpha$. Then

\[
H-\eta(V_{\rm can}-\alpha H)
=(c-\eta)g^2K+(c+\eta)g^{-2}U+cH_F.
\tag{18}
\]

Along a commuting scalar background with root separation $v$, a physical off-diagonal massive multiplet has a vector with three polarizations and five scalars, together with eight fermionic on-shell degrees of freedom per charge. The Goldstone has been removed by the Gauss constraint. This standard Coulomb-branch count is given explicitly in [Albonico, Geyer, and Mason, section 4](https://arxiv.org/abs/2301.11227). For one unordered root pair and one real spatial mode, there are sixteen real bosonic oscillators and sixteen fermionic occupation modes. At leading large $|v|$, their zero-point mismatch is

\[
\boxed{
\Delta E_{0,\eta}(k,v)
=8\left[\sqrt{c^2-\eta^2}-c\right]\sqrt{k^2+v^2}
=-4\eta^2\sqrt{k^2+v^2}+O(\eta^3)
}
\tag{19}
\]

for $c>|\eta|$. The bosonic frequency is multiplied by $\sqrt{(c-\eta)(c+\eta)}$, while the fermionic frequency is multiplied by $c$. The filled negative-energy fermion modes are neutral under the remaining Cartan Gauss charge; gauge projection does not remove this mismatch. The coefficient persists for the energy-compensated source.

At a fixed finite collection of massless spatial modes with matched multiplets and no additional Cartan stabilizing potential, Gaussian fast-mode wave packets and Cartan packets escaping to $|v|\to\infty$ have the negative linear energy (19). Quartic fast-mode expectation and slow-packet kinetic errors are lower order in $|v|$. Under those regulator hypotheses the affine Hamiltonian is unbounded below. This statement is conditional on the regulator: a zero-mode calculation alone is not a theorem about a renormalized full four-dimensional Hamiltonian, and scalar mass counterterms can change the conclusion.

On $S^3$ of radius $\mathcal R$, the scalar conformal mass gives a positive Cartan term proportional to $\operatorname{Vol}(S^3)v^2/(g^2\mathcal R^2)$. The flat-direction argument therefore does not prove unboundedness at fixed sphere radius. The curvature lifting is part of the actual SYM theory; see [Hollowood, Kumar, Naqvi, and Wild, section 2](https://inspirehep.net/files/b40d3d80f69e1b8d72891c06be93dbe9). A sphere-to-flat argument using (19) would additionally need a matched physical mode density proportional to spatial volume and control of counterterms. No such regulator theorem is claimed here.

The diagnostic does establish the source-completion distinction directly. The nonlinear coupling change $g^2\mapsto e^{-\eta}g^2$ gives bosonic coefficients with product one, preserving the leading boson-fermion cancellation. Its affine tangent has product $1-\eta^2$ and lacks that second-order completion. Therefore the known physical SYM equation of state cannot be inserted as the generating function (4).

The established continuum obstruction is (6)–(7), and the exact local replacement is (16). The actual conditional pressure, its finite-rank continuum behavior, and the remaining paired boundary contribution are still unresolved.
