# Detector positivity and the cubic energy bound

Energy-flow positivity gives a useful all-state operator inequality, but it does not currently bound the interacting local cubic coefficient needed in [separated-midpoint.md](separated-midpoint.md). The obstruction is more specific than the distinction between vacuum and thermal correlators: the cubic has the wrong R quantum numbers for a positive linear detector, and replacing a local scalar by scalar flow creates an inverse-energy singularity. The free scalar-flow example below is not a counterexample to an energy bound for the local cubic.

## The available all-state inequality

Let $\mathcal E(\mathbf n)$ denote the outgoing energy-flow operator in a four-dimensional CFT. Averaged null energy positivity and the total-energy sum rule give

\[
\mathcal E(g):=\int_{S^2}g(\mathbf n)\mathcal E(\mathbf n)\,d\Omega
\geq0,
\qquad
\int_{S^2}\mathcal E(\mathbf n)\,d\Omega=H
\]

for a nonnegative smooth angular smearing $g$. These are operator or quadratic-form statements on the finite-energy domain, rather than properties limited to one source state. The detector construction and sum rule are part of [Hofman–Maldacena, arXiv:0803.1467, §2](https://arxiv.org/abs/0803.1467); the ANEC formulation is reviewed in [Córdova–Maldacena–Turiaci, arXiv:1710.03199, §2](https://arxiv.org/html/1710.03199#S2).

Because $\|g\|_\infty-g\geq0$, the same positivity immediately gives

\[
\boxed{
0\leq\mathcal E(g)\leq\|g\|_\infty H,
\qquad
\|P_E\mathcal E(g)P_E\|\leq\|g\|_\infty E,
}
\tag{1}
\]

where $P_E=\mathbf1_{[0,E]}(H)$. Thus angularly smeared energy flow has an all-state bound with no rank coefficient. The statement does not give a pointwise angular bound: energy correlators may be distributions, and removing angular smearing is a separate operation.

## The cubic cannot be a positive linear detector

The chosen Hermitian cubic is

\[
O_3=\nu_N\bigl(\operatorname{tr}Z^3+\operatorname{tr}(Z^\dagger)^3\bigr).
\]

The R rotation $Z\mapsto e^{i\pi/3}Z$ acts by $UO_3U^\dagger=-O_3$. Any linear light-ray transform $L$ that acts only on spacetime variables preserves this relation:

\[
UL[O_3]U^\dagger=-L[O_3].
\tag{2}
\]

If the Hermitian transform were positive, its unitary conjugate would also be positive. Equation (2) would imply both $L[O_3]\geq0$ and $-L[O_3]\geq0$, hence $L[O_3]=0$. This is an exact symmetry argument; it does not depend on perturbation theory, rank, or coupling. A nonzero linear detector constructed from this polarization cannot inherit ANEC positivity.

The known supersymmetric relations between scalar and energy flow involve the dimension-two stress-tensor multiplet. They do not identify the dimension-three $[0,3,0]$ primary with the stress tensor. In particular, the construction in [Belitsky et al., arXiv:1309.1424, §§2 and 5.1](https://arxiv.org/html/1309.1424#S5.SS1) uses the $\mathbf{20'}$ scalar, the R current, and the stress tensor in one multiplet.

## Scalar flow has an explicit soft obstruction

Even the dimension-two BPS scalar detector lacks the energy bound (1). In its free-field representation, an angularly integrated scalar detector with polarization matrix $S$ acts on a scalar of energy $\omega$ and flavor eigenvector $i$ by

\[
\mathcal S_{\rm all}(S)|\omega,i\rangle
=\frac{S_i}{2\omega}|\omega,i\rangle.
\tag{3}
\]

Here $S$ is real, symmetric, and traceless. Equation (3), the inverse-energy factor, and the detector cross-talk from zero-energy exchange are explicit in [Belitsky et al., arXiv:1309.1424, Eqs. (2.30)–(2.38)](https://arxiv.org/html/1309.1424#S2.SS2.SSS3). A nonzero traceless $S$ has both positive and negative eigenvalues, so this protected scalar flow is not positive.

Choose a positive eigenvalue $S_i$ and $m$ free scalar quanta of that flavor, each with energy $E/m$. Their total energy is $E$, whereas

\[
\boxed{
\mathcal S_{\rm all}(S)=\frac{S_i m^2}{2E}.
}
\tag{4}
\]

The formula can be implemented with normalizable packets: put each packet in an energy interval below $E/m$, away from zero, and use the resulting lower bound $\mathcal S_{\rm all}\geq S_i m^2/(2E)$. At every finite $m$ the state and detector expectation are finite. Taking $m\to\infty$ gives unbounded detector expectation on the fixed-energy subspace. Even occupation can be organized into color-contracted scalar pairs, so restricting to free color singlets does not remove the effect.

This is a failure of a proposed scalar-flow replacement. It does not imply that $\|P_EO_3P_E\|$ diverges. A local field and an asymptotic scalar detector carry different momentum kernels: the local cubic's known free estimate uses those kernels and energy-weighted annihilation bounds. The inverse-energy detector weight discards precisely that distinction.

## Interference and a possible composite route

The conformal-collider interference inequality of [Córdova–Maldacena–Turiaci, Eq. (1.1)](https://arxiv.org/html/1710.03199#S1) bounds a weighted sum of $|C_{TT\mathcal O}|^2$ by stress-tensor data. Both stress tensors are R singlets, so

\[
C_{TTO_3}=0
\tag{5}
\]

by the exact R-symmetry selection rule. That particular polynomial bound on OPE coefficients is therefore vacuous for this cubic.

One can instead insert $O_3$ into a source state and use energy-detector Cauchy–Schwarz. However, for general source vectors the resulting inequality contains

\[
|\langle\psi|\mathcal E(g)O_3|\phi\rangle|^2
\leq
\langle\psi|\mathcal E(g)|\psi\rangle
\langle O_3\phi|\mathcal E(g)|O_3\phi\rangle.
\tag{6}
\]

The second factor requires control of the composite source state $O_3|\phi\rangle$. Equation (1) only changes it into an energy-weighted norm of that same state. It does not supply the missing norm uniformly over $|\phi\rangle$. Vacuum normalization controls this source only when the initial state is the vacuum, and does not remove the issue for arbitrary incoming states.

A positive quadratic construction, for example from $O_3^\dagger O_3$ or a norm of a transformed cubic, avoids the sign argument (2). It remains a possible route if its spectral weight or comparison with $H$ can be proved independently. Positivity alone gives a lower bound, while the needed upper bound requires new dynamical information about the composite source. No such comparison uniform in the continuum and along $\lambda_N=\sqrt N$ has been obtained here.

The useful result is therefore (1), accompanied by an exact representation-theoretic obstruction and the quantitative soft example (4). Detector positivity has not closed the interacting all-state cubic estimate.
