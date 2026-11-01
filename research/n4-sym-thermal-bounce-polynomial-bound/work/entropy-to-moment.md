# Rényi control of the midpoint moment

The exact midpoint filter in [separated-midpoint.md](separated-midpoint.md) writes the desired observable as a positive thermal expectation, $G_\beta(\beta/2)=\operatorname{Tr}(\rho A)$ with $A=O_{f_\beta}^{\dagger}O_{f_\beta}$. A relative entropy of order slightly greater than one, together with sufficiently controlled high moments in a reference state, would give a polynomial bound. This note proves that criterion, identifies its additional hypotheses, and gives a canonical anharmonic Gibbs example in which every such Rényi divergence against a Gaussian reference is infinite although ordinary relative entropy is finite. The example does not establish this behavior for SYM.

The later [conformal moment and localization theorem](conformal-moment-localization.md) derives the required vacuum moments from an all-state energy coefficient and handles the exact filter's noncompact time support by a compact Gevrey partition. The remaining local Rényi estimate is examined in [local-modular-renyi.md](local-modular-renyi.md). Neither required SYM bound is established.

## Weighted Hölder estimate

Work first with density operators on a regulated Hilbert space. Let $\sigma$ be faithful, let $\rho$ be a state, and let $A\geq0$. For $q>1$ put

\[
p=\frac{q}{q-1},\qquad
\widetilde D_q(\rho\Vert\sigma)
=\frac{1}{q-1}\log\operatorname{Tr}
\left(\sigma^{-1/(2p)}\rho\sigma^{-1/(2p)}\right)^q.
\tag{1}
\]

This is the sandwiched Rényi divergence of [Müller-Lennert et al., arXiv:1306.3142](https://arxiv.org/abs/1306.3142). Define

\[
X=\sigma^{-1/(2p)}\rho\sigma^{-1/(2p)},
\qquad Y=\sigma^{1/(2p)}A\sigma^{1/(2p)}.
\]

Cyclicity and Schatten Hölder give

\[
\boxed{
\operatorname{Tr}(\rho A)
\leq e^{\widetilde D_q(\rho\Vert\sigma)/p}
\left\|\sigma^{1/(2p)}A\sigma^{1/(2p)}\right\|_p.
}
\tag{2}
\]

There is a useful upper bound on the second factor. The Araki–Lieb–Thirring inequality for $p\geq1$ implies

\[
\operatorname{Tr}
\left(\sigma^{1/(2p)}A\sigma^{1/(2p)}\right)^p
\leq \operatorname{Tr}(\sigma A^p).
\]

Consequently,

\[
\boxed{
\operatorname{Tr}(\rho A)
\leq e^{\widetilde D_q(\rho\Vert\sigma)/p}
\left[\operatorname{Tr}(\sigma A^p)\right]^{1/p}.
}
\tag{3}
\]

Thus ordinary positive reference moments are sufficient; noncommutativity does not reverse the inequality in (3). The weighted norm formulation and a von Neumann algebra extension of the Araki–Lieb–Thirring inequality are treated in [Berta, Scholz and Tomamichel, arXiv:1608.05317](https://arxiv.org/abs/1608.05317). For unbounded $A$, apply (2)–(3) first to bounded spectral truncations of $A$ and use monotone convergence when the displayed reference moment is finite. On a continuum local algebra, the appropriate noncommutative $L^p$ formulation replaces density matrices; this extension does not itself prove finite values or regulator-independent bounds.

## Polynomial criterion

Let $c_N\geq1$ be a polynomial rank scale, for example $c_N\asymp N^2$. Suppose that for

\[
q_N=1+c_N^{-\kappa},\qquad p_N=1+c_N^\kappa
\]

one can find a reference state $\sigma_N$ such that

\[
\widetilde D_{q_N}(\rho_N\Vert\sigma_N)\leq A_0c_N^\kappa,
\qquad
\left[\operatorname{Tr}(\sigma_N A_N^{p_N})\right]^{1/p_N}
\leq B_0c_N^a p_N^b.
\tag{4}
\]

Here $A_0,B_0>0$ and $a,b,\kappa\geq0$ are independent of the ultraviolet regulator and spatial volume in the limits under consideration. Then (3) gives

\[
\boxed{
\operatorname{Tr}(\rho_N A_N)
\leq 2^b B_0e^{A_0}c_N^{a+\kappa b}.
}
\tag{5}
\]

The choice of Rényi order is essential. A fixed $q>1$ and a divergence of order $c_N$ would instead leave an exponential prefactor. Pointwise convergence $\widetilde D_q\to D$ as $q\downarrow1$ does not establish (4) uniformly in rank, cutoff, or volume. Ordinary relative entropy controls the endpoint value, while (4) asks for a quantitative interval to its right.

## Gaussian cubic benchmark

For a commuting centered Gaussian field and a real cubic Wick polynomial $P$ with $\mathbb E P^2=1$, Gaussian hypercontractivity gives

\[
\|P\|_{L^{2p}}\leq(2p-1)^{3/2},
\qquad
\left[\mathbb E(P^2)^p\right]^{1/p}\leq(2p-1)^3.
\tag{6}
\]

The estimate is independent of the number of Gaussian coordinates. It is the third-chaos consequence of the Gaussian hypercontractivity theorem in [Nelson, *The free Markoff field*](https://doi.org/10.1016/0022-1236(73)90025-6). A less sharp integer-moment bound follows directly from Wick pairing: writing $P$ with a symmetric tensor $T$ gives $6\|T\|_{\rm HS}^2=1$; each pairing between the $2p$ Wick vertices has absolute contraction at most $\|T\|_{\rm HS}^{2p}$ by repeated Cauchy–Schwarz, and there are at most $(6p-1)!!$ pairings. Hence $[\mathbb EP^{2p}]^{1/p}\leq36p^3$.

In this comparison model, a near-one Rényi budget of order $c_N$ would therefore give a bound of order $c_N^3$, or $N^6$ for $c_N\asymp N^2$. This benchmark demonstrates the strength needed from the reference moment; it does not identify the actual filtered quantum cubic with a commuting Gaussian random variable.

Noncommutative Gaussian hypercontractivity is a separate subject. For example, [Sun, Xu and Zhang, arXiv:2602.16329, Theorem 1.1](https://arxiv.org/html/2602.16329#S1) establishes weighted $L^2$ to $L^p$ hypercontractivity for a family of oscillator quantum Ornstein–Uhlenbeck semigroups, with temperature-dependent constants. That result alone does not establish the high moments in (4) for a continuum time-smeared point composite. One must identify the operator, the reference state, the relevant weighted product estimate, and constants uniform over the modes. In particular, a bound on the weighted norm of $O_f$ does not automatically equal a bound on the weighted norm of $O_f^\dagger O_f$.

## Missing SYM input

Four requirements prevent (5) from becoming an available SYM theorem.

* A global pure vacuum reference is unsuitable: a positive-temperature state has support outside the vacuum ray, so the relative Rényi divergence is infinite. One would need a faithful local vacuum restriction, a suitable thermal reference, or a different faithful comparison state.
* The exact kernel $f_\beta(t)$ is nonzero for arbitrarily large real times. Therefore $O_{f_\beta}$ is not a strictly local observable in one bounded double cone. Restricting it to a bounded region introduces a separate uniform estimate on the discarded time tail. Exponential decay of the scalar kernel does not alone bound an unbounded field in an unknown state.
* Vacuum two-point normalization does not bound the required reference moments at $p_N$ growing with rank. Generic four-point functions of the weight-three half-BPS operator already have quantum corrections; see [Arutyunov et al., hep-th/0305060](https://arxiv.org/abs/hep-th/0305060). Protected two-point data and fixed-point-number large-$N$ factorization do not supply (4).
* Choosing a free Gaussian reference introduces a dynamical comparison between distinct interacting and free states. Polynomial energy or pressure estimates do not prove a finite Rényi divergence of order greater than one, even at a finite number of bosonic degrees of freedom, as the following exact example shows.

No estimate satisfying both parts of (4), with the stated locality and regulator uniformity for the prescribed SYM sequence $\lambda_N=\sqrt N$, has been obtained here. The criterion is a precise sufficient condition, not a closure of the midpoint argument.

## Canonical anharmonic obstruction

There is an exact one-dimensional example in which ordinary relative entropy is finite but every Rényi divergence to a Gaussian thermal reference with order greater than one is infinite. Let

\[
H_0=-\partial_x^2+x^2,
\qquad
H_*=(-\partial_x+x^3)(\partial_x+x^3)
=-\partial_x^2+x^6-3x^2.
\tag{7}
\]

The operator $H_*$ is nonnegative and confining. Its normalized ground state is

\[
\psi_*(x)=C e^{-x^4/4},\qquad H_*\psi_*=0.
\]

For arbitrary $\beta,\gamma>0$, define the faithful Gibbs states

\[
\rho_* = Z_*^{-1}e^{-\beta H_*},
\qquad
\sigma_0=Z_0^{-1}e^{-\gamma H_0}.
\tag{8}
\]

First, $\psi_*\notin\operatorname{Dom}e^{sH_0}$ for every $s>0$. If it belonged to this domain, write $\psi_*=e^{-sH_0}\chi$ with $\chi\in L^2$. Cauchy–Schwarz in the harmonic-oscillator eigenbasis and the diagonal Mehler kernel imply

\[
|\psi_*(x)|\leq C_s\|\chi\|_2
e^{-\frac12\tanh(2s)x^2}.
\]

Because Fourier transformation commutes with $H_0$, the same bound holds for $|\widehat\psi_*(\xi)|$. But $\psi_*(x)$ is bounded by $C_a e^{-a x^2}$ for every $a>0$. Choosing $a$ sufficiently large contradicts Hardy's uncertainty principle, which forbids nonzero functions with Gaussian position and Fourier bounds whose exponents have product greater than $1/4$ in the unitary Fourier convention. The Mehler argument and Hardy theorem are explicitly given in [Vemuri, arXiv:0801.2234, Theorem 1.1 and section 3](https://arxiv.org/html/0801.2234).

Now fix $q>1$ and $p=q/(q-1)$. Since $\rho_*\geq Z_*^{-1}|\psi_*\rangle\langle\psi_*|$, a harmonic-oscillator spectral cutoff $P_L$ gives

\[
P_L\sigma_0^{-1/(2p)}\rho_*\sigma_0^{-1/(2p)}P_L
\geq Z_*^{-1}|v_L\rangle\langle v_L|,
\qquad
v_L=\sigma_0^{-1/(2p)}P_L\psi_*.
\tag{9}
\]

The Schatten $q$ norm of the right-hand side is $Z_*^{-1}\|v_L\|_2^2$. It tends to infinity because $\sigma_0^{-1/(2p)}$ is a scalar multiple of $e^{\gamma H_0/(2p)}$ and $\psi_*$ is outside its domain. Thus the sandwiched operator cannot be in Schatten class $q$, and

\[
\boxed{\widetilde D_q(\rho_*\Vert\sigma_0)=\infty
\quad\text{for every }q>1.}
\tag{10}
\]

In contrast,

\[
D(\rho_*\Vert\sigma_0)
=\gamma\langle H_0\rangle_{\rho_*}
-\beta\langle H_*\rangle_{\rho_*}
+\log Z_0-\log Z_*
<\infty.
\tag{11}
\]

Indeed, the confining polynomial Hamiltonian has finite thermal energy, and the quadratic-form comparison $H_0\leq C(H_*+C)$ makes $\langle H_0\rangle_{\rho_*}$ finite as well. This is a canonical Gibbs example with a fixed Hamiltonian, rather than a mixture whose high-energy weight has been chosen by hand. It establishes that a free Gaussian reference can be too restrictive for a quantum anharmonic thermal state at every order $q>1$. It does not establish an infinite Rényi divergence for the gauge–Yukawa SYM state or for a suitably chosen interacting local reference.
