# A one-dimensional boundary expansional with uniform norm

A published Araki-type expansional estimate supplies the imaginary-time input needed for a boundary-cost Gibbs comparison in a bounded finite-range quantum spin chain. The bound is uniform in the lengths of the regions on both sides of the cut. It controls the reference-weighted operator, whereas an unweighted quantum-belief-propagation dressing does not by itself supply that control.

## The primary theorem

Consider finite-dimensional spins on $\mathbb Z$ with self-adjoint interaction $\Phi_X$. Define

\[
\Omega_n=\sup_x\sum_{X\ni x,\,\operatorname{diam}X\geq n}\|\Phi_X\|,
\qquad \Omega_0<\infty,
\]

and define $\Omega_k^*(x)$ by

\[
\exp\left[x\sum_{n\geq1}\Omega_n z^n\right]
=\sum_{k\geq0}\Omega_k^*(x)z^k.
\tag{1}
\]

For adjacent finite intervals $I,J$, put

\[
E_{I,J}(t)=e^{-tH_{IJ}}e^{t(H_I+H_J)}.
\]

[Pérez-García and Pérez-Hernández, *Locality Estimates for Complex Time Evolution in 1D*, Theorem 3.1 and Corollary 3.3, equation (31)](https://doi.org/10.1007/s00220-022-04573-w) give

\[
\boxed{
\|E_{I,J}(t)\|,\ \|E_{I,J}(t)^{-1}\|
\leq G(t):=
\exp\left[\frac12\sum_{k\geq1}
k e^{4\Omega_0tk}\Omega_k^*(4t)\right].
}
\tag{2}
\]

Their assumptions for this estimate do not require translation invariance. Finite range makes the sum finite for every fixed $t>0$. With merely exponential interaction tails, convergence instead requires a suitable relation between imaginary time and the decay exponent. Their model has bounded finite-dimensional spin algebras, not unbounded continuum fields.

## A directly evaluable constant

For finite range, let

\[
P(z)=\sum_{n=1}^{R}\Omega_nz^n,
\qquad z_t=e^{4\Omega_0t},
\]

where $\Omega_n=0$ for $n>R$. Differentiating the polynomial generating function (1) gives the exact identity

\[
\sum_{k\geq1}k z_t^k\Omega_k^*(4t)
=4t z_tP'(z_t)e^{4tP(z_t)}.
\]

Thus the displayed source constant can be evaluated as

\[
\boxed{\log G(t)=2t z_tP'(z_t)e^{4tP(z_t)}.}
\tag{3}
\]

This is a deliberately loose all-temperature estimate. Its absence of interval-length dependence is useful; its rapid growth with $t$, interaction strength, and range must not be suppressed. If only $\Omega_n\leq J$ and $R$ are known, substituting $P(z)\leq J\sum_{n=1}^Rz^n$ and $zP'(z)\leq J\sum_{n=1}^Rn z^n$ gives a fully numerical upper bound.

## The reference-weighted consequence

The following algebraic consequence is separate from the imported theorem. On a finite chain cut once, let

\[
H=H_0+V,\qquad H_0=H_I+H_J,
\qquad
\rho=\frac{e^{-\beta H}}Z,
\qquad
\tau=\frac{e^{-\beta H_0}}{Z_0}
=\tau_I\otimes\tau_J.
\tag{4}
\]

Taking the adjoint of the expansional at $t=\beta/2$ gives

\[
F=e^{\beta H_0/2}e^{-\beta H/2},
\qquad \|F\|,\|F^{-1}\|\leq G(\beta/2).
\]

The normalized relative density is exactly

\[
\tau^{-1/2}\rho\tau^{-1/2}
=\frac{Z_0}{Z}FF^*.
\tag{5}
\]

Since $G^{-2}I\leq FF^*\leq G^2I$, taking its expectation in $\tau$ first proves $G^{-2}\leq Z/Z_0\leq G^2$. Normalization therefore yields

\[
\boxed{G^{-4}\tau\leq\rho\leq G^4\tau.}
\tag{6}
\]

Alternatively the pressure identity

\[
\frac d{ds}\log\operatorname{Tr}e^{-\beta(H_0+sV)}
=-\beta\operatorname{Tr}(\rho_sV)
\]

gives $|\log(Z/Z_0)|\leq\beta\|V\|$, improving the available exponent in (6) to

\[
\mathcal B=\min\{4\log G(\beta/2),
\ \beta\|V\|+2\log G(\beta/2)\}.
\tag{7}
\]

For an interior collar interval with two exterior components, remove the two cuts sequentially. The two reference-weighted factors multiply, each with the same bound (2); deletion of other interaction terms can only reduce the $\Omega_n$. Hence $G$ is replaced by $G^2$, with no spectator-volume factor. More generally, $m$ cuts give $G^m$.

Partial trace preserves both sides of the operator order. For any probe algebra supported inside $I$, the spectator state $\tau_J$ disappears exactly, leaving

\[
e^{-\mathcal B}(\tau_I)|_A
\leq\rho|_A
\leq e^{\mathcal B}(\tau_I)|_A.
\tag{8}
\]

Consequently both directed max-relative entropies, and therefore all finite-order sandwiched Rényi divergences, are at most $\mathcal B$. This comparison survives any thermodynamic limit of the outer Gibbs states at fixed lattice parameters and fixed collar: (8) is uniform in the spectator size and passes to limits on every finite local algebra. It does not require replacing the ratio by two separately extensive partition-function bounds.

## Why the belief-propagation norm is a different input

[Capel, Moscolari, Teufel and Wessel, arXiv:2310.09182v3, Proposition 15 and the following discussion](https://arxiv.org/html/2310.09182v3#S4) construct a Gibbs congruence with a bounded dressing operator using a real-time filter; Proposition 18 controls its spatial approximation. Their normalized statement also tracks the partition factor. These results support local expectation and trace-norm estimates.

An identity $\rho=\eta\tau\eta^*$ and a bound on $\|\eta\|$ alone do not imply $\rho\leq\|\eta\|^2\tau$. The relative quantity is $\|\tau^{-1/2}\eta\tau^{1/2}\|$, which can be much larger. Even conjugation by a unitary can exchange the two eigenvalues of $\tau=\operatorname{diag}(1,\varepsilon)/(1+\varepsilon)$ and produce a domination constant $1/\varepsilon$, although the unitary norm is one. Thus (5), or another estimate retaining the reference weights, is essential. This is an algebraic limitation of that inference, not a counterexample to the published belief-propagation theorem.

## Cutoff scope

The theorem is uniform in chain length at fixed interaction. Its norm expression contains no explicit local matrix dimension, but the bounded interaction strengths and lattice range must remain controlled when a family of regulators is changed. Bosonic occupation cutoffs can make $\Omega_0$ diverge, and a continuum scaling can simultaneously increase the physical interaction rate and the number of boundary terms. The one-dimensional theorem therefore does not itself give a uniform ultraviolet or rank estimate for regulated SYM. In higher dimension, the available imaginary-time radius is generally finite; [boundary-gibbs-comparison.md](boundary-gibbs-comparison.md) gives an explicit sufficient high-temperature regime by a direct commutator estimate.

The Gibbs-order consequence (5)–(8) is a derivation recorded in this unit and remains subject to independent mathematical review.
