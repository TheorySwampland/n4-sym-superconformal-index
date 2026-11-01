# Packet frame

## Scope

The exact common phase in [thermal-superward.md](thermal-superward.md) permits two useful results. A complete packet has no amplification of its modulus under the selected half-turn. Its finite component polynomial also admits a discrete-Fourier reconstruction with a rank-independent constant. A further elementary frame estimate would bound the branch difference from physical angular data if the contributing exponents had one uniformly small shift per even integer level.

The last spectrum condition is not established in SYM. A calculation with confluent frequency clusters shows why the bounded number of components inside one multiplet does not replace it: a growing number of distinct nearby multiplets can make the continuation constant exponential in that number. These statements give a precise criterion and a precise obstruction; they do not establish the polynomial proposition.

## Exact packet modulus and reconstruction

For one complete finite long multiplet, or an exactly degenerate isotypic block, write

$$
H_{\mathcal M}(z)=z^{d_{\mathcal M}}P_{\mathcal M}(z^2),
\qquad \deg P_{\mathcal M}\leq4.
$$

The exponent $d_{\mathcal M}=\Delta_{\mathcal M}+k_0$ has the parity relation described in the super-Ward note. The exact twist $\tau_{\mathcal M}$ gives

$$
H_{\mathcal M}(-z_b)=e^{-i\pi\tau_{\mathcal M}}
H_{\mathcal M}^{\gamma}(z_b).
$$

Since the twist is real in a unitary theory,

$$
\boxed{|H_{\mathcal M}^{\gamma}(z_b)|
=|H_{\mathcal M}(-z_b)|.}
$$

Here $-z_b=(1-i)/2$ is on the physical branch. The issue is therefore cancellation between packets with different twist phases, rather than growth of one packet's modulus.

There is also a uniform reconstruction of its component polynomial using physical angular values. Set

$$
\phi_j=\frac{\pi j}{5},\qquad
z_j=r_b e^{i\phi_j},\qquad j=-2,-1,0,1,2.
$$

All five points satisfy $0<\operatorname{Re}z_j<1$. Write

$$
P_{\mathcal M}(w)=\sum_{k=0}^4p_k w^k,
\qquad
c_k=p_k r_b^{d_{\mathcal M}+2k}.
$$

Then

$$
e^{-id_{\mathcal M}\phi_j}H_{\mathcal M}(z_j)
=\sum_{k=0}^4c_ke^{2\pi ijk/5}.
$$

Discrete Parseval gives

$$
\sum_{k=0}^4|c_k|^2
=\frac15\sum_{j=-2}^2|H_{\mathcal M}(z_j)|^2.
$$

Evaluation at $\arg z_b=3\pi/4$, followed by Cauchy–Schwarz over the five components, proves

$$
\boxed{|H_{\mathcal M}^{\gamma}(z_b)|
\leq\left(\sum_{j=-2}^2|H_{\mathcal M}(z_j)|^2\right)^{1/2}
\leq\sqrt5\max_j|H_{\mathcal M}(z_j)|.}
$$

There is no dependence on rank, dimension, or a near-degeneracy gap. Combining it with the common phase gives the same bound multiplied by

$$
q_{\mathcal M}=|1-e^{-i\pi\tau_{\mathcal M}}|
\leq\min\{2,\pi\operatorname{dist}(\tau_{\mathcal M},2\mathbb Z)\}.
$$

These are packetwise statements. The measured physical correlator is the sum of packets, and its values at the five points do not determine the five values of each packet separately. The discrete Fourier transform must not be applied to that sum as though $d_{\mathcal M}$ were common to all multiplets.

## A sufficient nonharmonic Fourier condition

The following result gives a concrete situation in which physical angular control would be enough. It is an elementary mathematical lemma, not an assertion about the SYM spectrum.

Fix $r_b<r_0<1$. Suppose, after exact equal-dimension grouping, the part under consideration has at most one contributing exponent at each even level,

$$
\delta_n=2n+\eta_n,\qquad n\geq0,
\qquad |\eta_n|\leq\eta<\frac{2\log2}{\pi}.
$$

Let $c_n=a_n r_0^{\delta_n}$ and define its physical angular function

$$
F(\phi)=\sum_n c_ne^{i\delta_n\phi},
\qquad -\frac\pi2<\phi<\frac\pi2,
$$

with normalized norm

$$
\|F\|_I^2=\frac1\pi\int_{-\pi/2}^{\pi/2}|F(\phi)|^2\,d\phi.
$$

First consider finite sums. Put $x=2\phi$. Parseval for the integer frequencies $e^{inx}$ and the expansion of $e^{i\eta_nx/2}$ imply

$$
\left\|\sum_nc_ne^{inx}
\left(e^{i\eta_nx/2}-1\right)\right\|_{L^2(-\pi,\pi)}
\leq\sum_{k\geq1}\frac{(\pi\eta/2)^k}{k!}\|c\|_{\ell^2}
=\left(e^{\pi\eta/2}-1\right)\|c\|_{\ell^2},
$$

where the integral uses normalized measure. The triangle inequality therefore proves the lower frame bound

$$
\boxed{\|F\|_I\geq a_\eta\|c\|_{\ell^2},
\qquad a_\eta=2-e^{\pi\eta/2}>0.}
$$

The same inequality extends to the closure of the finite sums. Applying it to an OPE requires convergence in this angular $L^2$ space; dimension-ordered convergence on the real radius alone is not that hypothesis.

Set $\rho=r_b/r_0<1$ and $\theta=3\pi/4$. Since

$$
|1-e^{-i\pi\delta_n}|\leq\pi\eta,
\qquad
\sum_{n\geq0}\rho^{2\delta_n}
\leq\frac{\rho^{-2\eta}}{1-\rho^4},
$$

Cauchy–Schwarz gives

$$
\boxed{
\sum_n|1-e^{-i\pi\delta_n}|\,|a_n|r_b^{\delta_n}
\leq
\frac{\pi\eta\,\rho^{-\eta}}
{a_\eta\sqrt{1-\rho^4}}\,\|F\|_I.
}
$$

The same right side bounds the absolute branch difference of this subfamily. This is a usable uniform criterion: a rank-polynomial bound on the physical angular norm, a uniform shift bound strictly below $2\log2/\pi$, and the stated spectral sparsity would imply a polynomial continuation bound. A moving radius $r_0=r_be^{1/N}$ only introduces a factor of order $\sqrt N$ through $(1-\rho^4)^{-1/2}$.

The physical arc approaches the imaginary-time boundaries at its endpoints. A polynomial bound for its full $L^2$ norm is an additional requirement; the elementary pointwise physical-strip estimate by $G(\operatorname{Re}z)$ does not automatically provide an integrable bound there. If $F$ is only a selected OPE subfamily, its norm is not bounded by that of the completed correlator without another argument. One may instead study a shorter arc with a sparser frequency family, but the critical frequency density changes.

## Why nearby multiplet multiplicity matters

The preceding frame condition is much stronger than the finite component-degree statement. Even one multiplet per superprimary level can produce overlapping component levels, and many distinct multiplets can have nearby twists. Exactly degenerate copies should be combined, but nearby copies cannot be combined by an exact operator identity.

Two frequencies separated by $h$ already make coefficient recovery ill-conditioned. On the normalized physical interval,

$$
\|e^{i\delta\phi}-e^{i(\delta+h)\phi}\|_I^2
=2-2\frac{\sin(\pi h/2)}{\pi h/2}
=\frac{\pi^2h^2}{12}+O(h^4).
$$

Their coefficient vector has squared norm two. Thus no lower frame constant for individually resolved coefficients can stay positive as $h\to0$.

Common-phase transport can avoid this inverse-gap loss by retaining cancellation within a cluster. It does not, by itself, eliminate dependence on the number of nearby multiplets. To see the remaining issue, take $m$ frequencies $2n+jh$, $j=0,\ldots,m-1$, and the finite-difference combination

$$
F_h(\phi)=e^{2in\phi}(1-e^{ih\phi})^{m-1}.
$$

Every term may be regarded as a degree-zero packet, so the component-degree bound is satisfied. For fixed $m$, dividing by $h^{m-1}$ and taking $h\to0$ gives $e^{2in\phi}(-i\phi)^{m-1}$. The physical angular norm tends to

$$
\frac{(\pi/2)^{m-1}}{\sqrt{2m-1}},
$$

while the difference between the target angle $3\pi/4$ and the physical comparison angle $-\pi/4$ has magnitude

$$
\left|(3\pi/4)^{m-1}-(-\pi/4)^{m-1}\right|.
$$

Consequently any continuation constant valid for arbitrary such complete clusters is at least

$$
\boxed{\sqrt{2m-1}
\left|(3/2)^{m-1}-(-1/2)^{m-1}\right|.}
$$

This is the same-radius comparison. If physical data are taken at $r_0>r_b$, put $a=\log(r_b/r_0)<0$. The confluent target difference instead equals

$$
\rho^{2n}\left[(a+3\pi i/4)^{m-1}-(a-\pi i/4)^{m-1}\right].
$$

Dividing by the same physical norm gives the lower bound

$$
\rho^{2n}\sqrt{2m-1}
\left[
\left(\frac{\sqrt{a^2+9\pi^2/16}}{\pi/2}\right)^{m-1}
-\left(\frac{\sqrt{a^2+\pi^2/16}}{\pi/2}\right)^{m-1}
\right].
$$

Radial damping can therefore compensate some growth of multiplicity with the level; a precise argument must track both $m$ and $n$. Unbounded $m$ cannot simply be ignored because a multiplet has at most five visible components. These calculations are statements about spectral reconstruction, not CFT counterexamples. They identify what a frame-based proof must improve: a bound on effective cluster multiplicity relative to its dimension, a restriction on cluster coefficients, or additional physical data resolving the confluent directions.

## What component positivity actually controls

At physical separation, a matrix of thermal two-point functions of Hermitian component operators has a positive spectral measure in the thermal Hamiltonian. Vacuum four-point crossing likewise gives positive Gram matrices of vacuum OPE coefficients. A radial thermal packet is instead a linear contraction of vacuum coefficients with thermal one-point coefficients. It is not either of those positive measures.

In the radial Hilbert-space formulation, let $u_{\mathcal M}$ and $\Psi_{\mathcal M}$ be the probe and thermal projections into complete isotypic multiplets. For any finite collection, the common phase gives the basis-independent inequality

$$
\sum_{\mathcal M}q_{\mathcal M}
|\langle\Psi_{\mathcal M},e^{i\theta D}u_{\mathcal M}\rangle|
\leq
\left(\sum_{\mathcal M}q_{\mathcal M}\|\Psi_{\mathcal M}\|^2\right)^{1/2}
\left(\sum_{\mathcal M}q_{\mathcal M}\|u_{\mathcal M}\|^2\right)^{1/2}.
$$

Alternatively, all phase suppression can be put in the vacuum factor:

$$
|\Delta H|\leq\|\Psi\|\,\|(1-e^{-i\pi D})u\|,
\qquad
\|(1-e^{-i\pi D})u\|^2
=\sum_\delta4\sin^2(\pi\delta/2)\|E_\delta u\|^2.
$$

Vacuum crossing or a vacuum double-discontinuity estimate can constrain the second factor. It leaves a thermal norm. Neither the physical component matrix nor the common phase turns that remaining norm into a vacuum Gram matrix. Infinite sums additionally need the regrouping justification discussed in the super-Ward note.

The actual first resonance illustrates the sign issue: the normalized species rows in [resonant-block.md](resonant-block.md) obey $\sum_iU_{2i}U_{3i}=0$ with nonzero entries of both signs. With a leading thermal stress direction, resolved thermal OPE weights are proportional to these signed products, even for the diagonal Hermitian probe correlator. Positivity of the completed correlator therefore cannot be imposed packet by packet.

## Exact trace identity limitation

Finite-rank trace identities do not enforce cancellations between distinct component dimensions. Null operator relations form a $D$-invariant subspace. If

$$
\sum_{k=0}^m c_k\mathcal O_{d+2k}=0,
$$

applying the spectral polynomial

$$
\prod_{j\ne k}\frac{D-d-2j}{2(k-j)}
$$

shows that $c_k\mathcal O_{d+2k}=0$ separately. Trace identities can remove copies within equal-dimension sectors; they cannot by themselves impose cancellation of $P_{\mathcal M}(-i/2)$ across different levels. A relation among their thermal values would need state-dependent input, such as a valid thermal Ward identity.

Nor do trace identities provide a finite degree cutoff. For example, the exact $SU(3)$ Cayley–Hamilton relation gives

$$
Z^3-\frac12(\operatorname{tr}Z^2)Z-\frac13(\operatorname{tr}Z^3)I=0,
\qquad
\operatorname{tr}Z^6=\frac14(\operatorname{tr}Z^2)^3+\frac13(\operatorname{tr}Z^3)^2.
$$

Primitive traces reduce to multitraces, whose powers remain. Neutral powers also remain nonzero: on $X^1=a\,\operatorname{diag}(1,-1,0,\ldots)$, the singlet polynomial $K=\sum_I\operatorname{tr}(X^I)^2$ has $K^m=(2a^2)^m$ for arbitrary $m$. This is an obstruction to a trace-algebra argument, not a determination of interacting long-multiplet OPE support.

## High-spin input and remaining condition

For a double-twist family with $\tau=6+2n+\gamma_{n,J,N}$, the exact phase satisfies $q\leq\min(2,\pi|\gamma_{n,J,N}|)$. The vacuum Lorentzian inversion formula constrains vacuum spectrum and OPE coefficients; it does not determine thermal one-point coefficients. [Caron-Huot, arXiv:1703.00278, §3.4](https://arxiv.org/html/1703.00278#S3.SS4) The thermal large-spin expansion also retains contributions beyond its algebraic spin expansion; their rank dependence is not bounded by the inversion formula. [Iliesiu et al., arXiv:1802.10266, §6.1](https://arxiv.org/html/1802.10266#S6.SS1)

Thus high-spin twist suppression can improve a family whose thermal amplitude and remainder are already controlled. It does not establish the frame sparsity, a bounded confluent multiplicity, or the thermal norm required above. The new usable result is the explicit physical-angular frame criterion and its exact failure mode under growing cluster multiplicity. Applying it to the complete SYM OPE remains open within this exploration.
