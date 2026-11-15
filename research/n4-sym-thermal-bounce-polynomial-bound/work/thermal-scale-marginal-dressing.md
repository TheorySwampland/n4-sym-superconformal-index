# Thermal-scale dressing of the interacting marginal response

The common spectral dressing in [marginal-gibbs-response.md](marginal-gibbs-response.md) can be replaced by an explicit connection localized on the thermal time scale, without dividing by a finite-volume spectral gap. Its residual Gibbs derivative is a single Euclidean-midpoint insertion. Its vacuum residual has exponential high-energy damping and a finite norm fixed by the protected marginal two-point function of the actual interacting SYM theory.

The construction also identifies an explicit causal boundary term when the comparison is restricted to a ball. It does not prove that this boundary term, the local inverse-modular map, or the escort response has a regulator-uniform polynomial bound. The common generator itself has an ultraviolet-divergent vacuum norm in the continuum. Thus its cancellation must be used at the regulated local-algebra level; no continuum unitary equivalence of different-coupling theories is asserted.

The exact identities and the protected residual estimate below are new progress beyond the previously unspecified global adiabatic connection. They remain subject to separate review.

## A gap-independent connection

At a finite-volume, finite-cutoff Hamiltonian realization, fix a coupling coordinate $s$, write

\[
H=H(s),\qquad V=\partial_sH,
\qquad \varrho=Z^{-1}e^{-\beta H},
\qquad V^c=V-\operatorname{Tr}(\varrho V),
\tag{1}
\]

and assume a unique vacuum for the vacuum formula below. Set its energy to zero. Define the even residual filter

\[
m_\beta(\omega)=\frac{\beta\omega/2}{\sinh(\beta\omega/2)},
\quad m_\beta(0)=1,
\qquad \chi_\beta(\omega)=1-m_\beta(\omega).
\tag{2}
\]

The Hermitian connection is

\[
\boxed{
(\mathcal A_\beta)_{mn}
=-i\frac{\chi_\beta(E_m-E_n)}{E_m-E_n}V_{mn},
}
\tag{3}
\]

with zero value at zero energy transfer. This continuous prescription handles degenerate blocks without choosing their eigenvectors. Near zero, $\chi_\beta(\omega)=\beta^2\omega^2/24+O(\omega^4)$, so (3) has no small-denominator singularity.

For $V(t)=e^{itH}Ve^{-itH}$ the equivalent real-time formula is

\[
\boxed{
\mathcal A_\beta=\int_{\mathbb R}k_\beta(t)V(t)\,dt,
\qquad
k_\beta(t)=-\frac{\operatorname{sgn}t}{e^{2\pi|t|/\beta}+1}.
}
\tag{4}
\]

Indeed, with Fourier convention $\widehat k(\omega)=\int k(t)e^{i\omega t}dt$,

\[
k_\beta(t)=\tfrac12[\tanh(\pi t/\beta)-\operatorname{sgn}t],
\qquad
\widehat k_\beta(\omega)
=-\frac i\omega+\frac{i\beta}{2\sinh(\beta\omega/2)},
\tag{5}
\]

where the two distributional terms combine into the ordinary continuous multiplier in (3). The kernel is integrable and has the exact tail budget

\[
\|k_\beta\|_1=\frac{\beta\log2}{\pi},
\qquad
\int_{|t|>a}|k_\beta(t)|dt
=\frac\beta\pi\log(1+e^{-2\pi a/\beta})
\leq\frac\beta\pi e^{-2\pi a/\beta}.
\tag{6}
\]

Real-time thermal filters are also used in [Hastings, *Quantum Belief Propagation*, arXiv:0706.4094](https://arxiv.org/abs/0706.4094). The particular common unitary connection and paired identities (2)–(12) here are derived directly; no lattice locality theorem is imported as a continuum SYM estimate.

## Exact midpoint Gibbs tangent

Let $\nabla_\beta=\partial_s+i[\mathcal A_\beta,\,\cdot\,]$. Duhamel differentiation in an energy basis gives

\[
(\partial_s\varrho)_{mn}
=\frac{p_m-p_n}{E_m-E_n}V_{mn},\qquad m\ne n,
\]

with the centered diagonal derivative $-\beta p_nV^c_{nn}$. Since

\[
p_m-p_n=-2\sqrt{p_mp_n}\sinh\frac{\beta(E_m-E_n)}2,
\]

the residual filter cancels the hyperbolic sine exactly:

\[
\boxed{
\nabla_\beta\varrho=-\beta\varrho^{1/2}V^c\varrho^{1/2}.
}
\tag{7}
\]

This includes every degenerate and diagonal block. The right side has trace zero. No inverse physical gap occurs.

The logarithmic score of this covariant tangent is also explicit. With $\Omega_\varrho$ the Kubo–Mori map,

\[
\boxed{
\ell_{\beta,\mathrm{res}}
=\Omega_\varrho^{-1}(\nabla_\beta\varrho)
=-\beta\,m_\beta(\operatorname{ad}_H)V^c.
}
\tag{8}
\]

The residual score is itself an exponentially filtered real-time insertion, since

\[
m_\beta(\omega)=
\int_{\mathbb R}\frac\pi{2\beta}
\operatorname{sech}^2\left(\frac{\pi t}{\beta}\right)
 e^{i\omega t}\,dt.
\tag{9}
\]

The kernel in (9) is a positive probability density.

Equation (8) yields a useful positive estimate before any partial trace. The logarithmic mean is $L(p_m,p_n)=\sqrt{p_mp_n}/m_\beta(E_m-E_n)$, so

\[
\begin{aligned}
I_{\mathrm{BKM}}(\varrho;\nabla_\beta\varrho)
&=\beta^2\sum_{m,n}\sqrt{p_mp_n}\,
 m_\beta(E_m-E_n)|V^c_{mn}|^2\\
&\leq\boxed{
\beta^2\langle V^c(\beta/2)V^c(0)\rangle_\beta.
}
\end{aligned}
\tag{10}
\]

Here $0<m_\beta\leq1$. Thus the separate canonical ultraviolet susceptibility is replaced by a separated midpoint covariance. For a compact spatial marginal source, the latter is an ordinary finite-separation QFT quantity at each fixed theory. This bound supplies no uniform rank estimate on that thermal covariance. For the spatially uniform coupling perturbation it is extensive before local conditioning, so the flat-volume problem is also not removed solely by (10).

The BKM norm of the partial trace of the residual in (7) is no larger than its global BKM norm. This statement concerns that residual tangent; the full locally covariant tangent also includes the boundary term derived below.

## Exact vacuum residual

Choose the vacuum phase with $\langle0|\partial_s0\rangle=0$ and write $Q=1-|0\rangle\langle0|$. Ordinary perturbation theory gives $|\partial_s0\rangle=-H^{-1}QV|0\rangle$. With the same connection (3),

\[
\boxed{
|r_\beta\rangle:=(\partial_s+i\mathcal A_\beta)|0\rangle
=-\frac\beta2\operatorname{csch}\left(\frac{\beta H}{2}\right)QV|0\rangle.
}
\tag{11}
\]

The multiplier behaves as $H^{-1}$ at low energy and decays exponentially at high energy. Its low-energy domain must therefore still be checked for the specified local marginal insertion; the protected four-dimensional calculation below performs that check without assuming a gap.

The corresponding density tangent is

\[
\nabla_\beta(|0\rangle\langle0|)
=|r_\beta\rangle\langle0|+|0\rangle\langle r_\beta|.
\tag{12}
\]

A finite vacuum vector norm in (11) does not automatically control the BKM norm of its restriction or any inverse local vacuum density power. The local modular mapping remains additional information.

## Protected SYM bound for the residual vector

Take the conformal marginal representative $M_s$ with

\[
\partial_sS=\int M_s,
\qquad
\langle M_s(x)M_s(0)\rangle_{\rm vac}
=\frac{C_{M_s}}{|x|^8},
\]

and a real smooth compact spatial source $w$,

\[
V(w)=\int d^3x\,w(x)M_s(0,x).
\tag{13}
\]

The primary representative and the connection/contact prescription must be fixed. Replacing it by an unrenormalized canonical density can add derivative and equation-of-motion contacts; the separated protected coefficient does not certify those replacements. For the uniform conformal deformation, these are the same operator-identification qualifications as in [marginal-gibbs-response.md](marginal-gibbs-response.md).

The elementary spectral identity

\[
\frac{\beta^2}{4}\operatorname{csch}^2\frac{\beta E}{2}
=\beta^2\sum_{n\geq1}n e^{-n\beta E}
\tag{14}
\]

and reflection positivity give

\[
\|r_\beta(w)\|^2
=\beta^2\sum_{n\geq1}n\,
\langle V(w;n\beta)V(w;0)\rangle_{\rm vac}.
\tag{15}
\]

For each positive Euclidean separation $a$, the exact vacuum kernel and Young's convolution inequality imply

\[
\begin{aligned}
\langle V(w;a)V(w;0)\rangle_{\rm vac}
&=C_{M_s}\int d^3x\,d^3y\,
\frac{w(x)w(y)}{(a^2+|x-y|^2)^4}\\
&\leq\frac{\pi^2C_{M_s}}{8a^5}\|w\|_2^2.
\end{aligned}
\tag{16}
\]

The kernel has $L^1$ norm $\pi^2/(8a^5)$. Summing (15) therefore proves

\[
\boxed{
\|r_\beta(w)\|^2
\leq\frac{\pi^2\zeta(4)}{8\beta^3}C_{M_s}\|w\|_2^2
=\frac{\pi^6C_{M_s}}{720\beta^3}\|w\|_2^2.
}
\tag{17}
\]

This also proves the low-energy domain of (11) for the specified local source. No infrared spectral gap, spatial spectator volume, or ultraviolet cutoff appears. For an approximately constant source over a large region, the right side has the natural local volume scaling.

For $s=\log\lambda$ at fixed rank, the physical dilaton marginal representative has the exact protected normalization

\[
C_{M_s}=\frac{3(N^2-1)}{\pi^4}=\frac{12c_N}{\pi^4}.
\tag{18}
\]

The normalization conversion, including its primary sources and equation-of-motion qualification, is recorded in [small-ball-marginal-response.md](small-ball-marginal-response.md). The separated planar normalization is given in [Giombi and Tseytlin, arXiv:2007.08512v4, section 4](https://arxiv.org/pdf/2007.08512v4); the exact no-quantum-correction metric and $c=\dim G/4$ are stated in [Baggio, Niarchos and Papadodimas, arXiv:1409.4212, section 3.6](https://arxiv.org/html/1409.4212#S3.SS6).

Consequently the actual SYM residual has the all-coupling estimate

\[
\boxed{
\|r_\beta(w)\|^2
\leq\frac{\pi^2(N^2-1)}{240\beta^3}\|w\|_2^2
=\frac{\pi^2c_N}{60\beta^3}\|w\|_2^2.
}
\tag{19}
\]

In particular, the damped vacuum leg is polynomial in rank along the specified $\lambda_N=\sqrt N$ sequence. This is a vacuum tangent-vector estimate, not the requested thermal two-point bound or a local Rényi transport estimate.

## Causal decomposition at a ball

Let $B_R$ be a time-zero ball and consider a uniform marginal density $M_s(t,x)$ in (4). Relativistic locality separates the spacetime insertion region into

\[
\mathcal I_R=\{(t,x):|x|+|t|<R\},
\]

\[
\mathcal O_R=\{(t,x):|x|-|t|>R\},
\qquad
\mathcal C_R=\{(t,x):\bigl||x|-R\bigr|\leq|t|\}.
\tag{20}
\]

The first lies in the ball's causal diamond, the second is spacelike to the ball, and the third is its causal boundary region. With a common regulator and compatible smooth partition, write

\[
\mathcal A_\beta=\mathcal A_{\beta,\mathrm{in}}
+\mathcal A_{\beta,\mathrm{out}}
+\mathcal A_{\beta,\partial}.
\tag{21}
\]

The interior generator acts on the local ball algebra. The exterior generator commutes with it. Thus the interior common commutator cancels exactly in every paired sandwiched Rényi derivative, and the exterior commutator has zero restriction in both states. A finite-range lattice regulator can instead use its causal estimate and retain its leakage error; no exact relativistic locality of an arbitrary regulator is presumed.

For the sharp geometric partition, the shell at $u=|t|$ has volume

\[
\frac{4\pi}3[(R+u)^3-(R-u)_+^3]
\leq8\pi R^2u+\frac{8\pi}3u^3.
\tag{22}
\]

The time moments are

\[
\int_{\mathbb R}|t|\,|k_\beta(t)|dt=\frac{\beta^2}{24},
\qquad
\int_{\mathbb R}|t|^3|k_\beta(t)|dt=\frac{7\beta^4}{960}.
\]

Hence the exact geometric envelope is

\[
\boxed{
\int_{\mathcal C_R}|k_\beta(t)|\,dt\,d^3x
\leq\frac{\pi R^2\beta^2}{3}+\frac{7\pi\beta^4}{360}.
}
\tag{23}
\]

This is an area-times-thermal-width budget plus a thermal-volume term, with no sphere-to-flat spectator volume. Smoothing the partition enlarges the shell by a prescribed collar and changes the explicit geometric constant accordingly. Equation (23) bounds the source geometry, not an unbounded field's weighted operator norm.

## The remaining local paired tangent

At a regulated tensor-factor restriction, write $\rho_B=\operatorname{Tr}_{B^c}\varrho$ and $\sigma_B=\operatorname{Tr}_{B^c}|0\rangle\langle0|$, and use the actual local connection $\mathcal A_{\beta,\mathrm{in}}$. Equations (7), (12), and (21) give

\[
\boxed{
\begin{aligned}
\nabla_{B}\rho_B
={}&-\beta\operatorname{Tr}_{B^c}
 [\varrho^{1/2}V^c\varrho^{1/2}]
-i\operatorname{Tr}_{B^c}[\mathcal A_{\beta,\partial},\varrho],\\
\nabla_{B}\sigma_B
={}&\operatorname{Tr}_{B^c}
 [|r_\beta\rangle\langle0|+|0\rangle\langle r_\beta|]
-i\operatorname{Tr}_{B^c}[\mathcal A_{\beta,\partial},|0\rangle\langle0|].
\end{aligned}
}
\tag{24}
\]

Insert these two tangents together into the exact paired modular response of [marginal-renyi-transport.md](marginal-renyi-transport.md). For every escort order, the interior common dressing is absent by local unitary covariance. The remaining dependence is explicit: a conditional midpoint thermal insertion, the damped vacuum vector, and the same causal boundary source in the two states.

For a uniform coupling deformation the first line still contains $V=\int_{\mathbb R^3}M_s$. Testing it against a local observable gives the connected midpoint integral

\[
-\beta\int d^3x\,
\langle M_s(\beta/2,x)A(0)\rangle_{\beta,c}.
\tag{25}
\]

The response relevant to Rényi transport tests this insertion against a relative modular quantity or an escort variation, rather than a bounded ordinary local field. A static screening mass alone does not bound that weighted integral or its residue. Equations (24)–(25) therefore specify the remaining thermally weighted data without silently truncating the global marginal source to the ball.

## Ultraviolet and scope

The common generator has $\chi_\beta(E)/E\sim1/E$ at high energy. Its vacuum norm for a spatially smeared dimension-four marginal insertion therefore has the same ultraviolet degree as the undamped adiabatic tangent in [marginal-metric-obstruction.md](marginal-metric-obstruction.md). This is why (3) is initially a regulated connection. The finite residual (19) does not establish a finite continuum unitary generated by (4), nor does the geometric integral (23) control its boundary commutator in local modular norm.

The progress is specific and quantitative. The finite-regulator paired response has an explicit thermal-scale, small-gap-safe dressing; the residual Gibbs tangent is exactly a midpoint sandwich; and the actual SYM vacuum residual has the protected polynomial bound (19). The remaining interacting transfer must control the local conditional midpoint insertion and causal boundary term, preserve their paired cancellation through the continuum limit, and bound their escort-weighted response. No rank-polynomial estimate of those remaining terms is claimed here.
