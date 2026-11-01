# Supersymmetry and canonical energy coercivity

This note gives an exact supersymmetric oscillator model in which the full Hamiltonian has zero vacuum energy while the expectation of a positive reference free Hamiltonian diverges with the ultraviolet cutoff. It rules out obtaining a cutoff-uniform comparison with that reference Hamiltonian from the identity $H=\{Q,Q^\dagger\}$ alone. It is not a counterexample to an independently proved two-sided energy bound for a local CFT operator.

## One supersymmetric mode block

Fix a positive reference frequency $k$, a mass $m$, and

\[
\omega=\sqrt{k^2+m^2}.
\tag{1}
\]

Take two real bosonic oscillators and two complex fermionic oscillators $f,g$. Define

\[
H_{m,B}=\frac12\sum_{j=1}^2(p_j^2+\omega^2q_j^2),
\]

\[
H_{m,F}=k(f^\dagger f+g^\dagger g-1)
+m(f^\dagger g^\dagger+gf).
\tag{2}
\]

In the even fermion subspace spanned by $|0\rangle$ and $f^\dagger g^\dagger|0\rangle$, $H_{m,F}$ is the matrix

\[
\begin{pmatrix}-k&m\\m&k\end{pmatrix},
\]

with eigenvalues $\pm\omega$. Its two odd states have energy zero. A canonical fermion Bogoliubov transformation therefore puts it in the form

\[
H_{m,F}=\omega(F^\dagger F+G^\dagger G-1).
\]

Writing the bosonic Hamiltonian in terms of its frequency-$\omega$ annihilation operators $b_j$ gives

\[
H_m=H_{m,B}+H_{m,F}
=\omega(N_{b_1}+N_{b_2}+N_F+N_G)\geq0.
\tag{3}
\]

The supercharge

\[
Q=\sqrt\omega\,(b_1^\dagger F+b_2^\dagger G)
\]

satisfies $Q^2=0$ and $\{Q,Q^\dagger\}=H_m$. Its normalized vacuum $|\Omega_m\rangle$ has exactly zero energy.

Use as reference the massless Hamiltonian in the same original canonical variables,

\[
H_0=\frac12\sum_{j=1}^2(p_j^2+k^2q_j^2)
+k(f^\dagger f+g^\dagger g-1)
=k(N_{b_1^{(0)}}+N_{b_2^{(0)}}+N_f+N_g)\geq0.
\tag{4}
\]

Both full Hamiltonians are normal ordered so that their own supersymmetric vacuum energy is zero. Their positive excitation counters refer to different vacua.

## Positive reference energy in the supersymmetric vacuum

For one real boson in the frequency-$\omega$ vacuum,

\[
\left\langle\frac12(p^2+k^2q^2)-\frac k2\right\rangle_{\Omega_m}
=\frac{(\omega-k)^2}{4\omega}.
\tag{5}
\]

The fermionic ground state has pair occupation probability

\[
\sin^2\theta=\frac12\left(1-\frac k\omega\right).
\]

Consequently its positive massless fermion excitation energy is

\[
\langle k(N_f+N_g)\rangle_{\Omega_m}
=k\left(1-\frac k\omega\right).
\tag{6}
\]

Adding the two bosons and the paired fermions gives the exact identity

\[
\boxed{
\langle H_0\rangle_{\Omega_m}
=\frac{(\omega-k)^2}{2\omega}
+k\left(1-\frac k\omega\right)
=\frac{m^2}{2\omega},
\qquad
\langle H_m\rangle_{\Omega_m}=0.
}
\tag{7}
\]

Every term in the first expression is nonnegative. The cancellation of the full vacuum energies does not cancel positive reference occupation energy.

At large $k$, the two-boson contribution is $m^4/(8k^3)+O(k^{-5})$, while the fermion contribution is $m^2/(2k)+O(k^{-3})$. The latter produces a quadratic ultraviolet divergence in three spatial dimensions.

## Cutoff consequence

Form the finite tensor product of these blocks for momentum labels with $0<k\leq\Lambda$, keeping any fixed infrared treatment. Take one block per momentum label of density $V/(2\pi)^3$. Its supersymmetric product vacuum satisfies

\[
\frac1V\langle H_{0,\Lambda}\rangle_{\Omega_{m,\Lambda}}
\sim\int_{|\mathbf k|\leq\Lambda}
\frac{d^3\mathbf k}{(2\pi)^3}\frac{m^2}{2\sqrt{\mathbf k^2+m^2}}
=\frac{m^2\Lambda^2}{8\pi^2}+O(m^4\log\Lambda),
\tag{8}
\]

while $H_{m,\Lambda}|\Omega_{m,\Lambda}\rangle=0$. Extra physical species multiply this expression; the specified mode counting fixes the displayed coefficient.

Therefore a quadratic-form inequality

\[
H_{m,\Lambda}\geq cH_{0,\Lambda}-C
\tag{9}
\]

with fixed $c>0$ would require $C\geq c\langle H_{0,\Lambda}\rangle_{\Omega_{m,\Lambda}}$. It cannot have a cutoff-uniform additive constant. The corresponding graph-norm comparison with positive powers of $1+H_0$ also fails uniformly; for instance, Jensen's inequality already detects the divergence on this zero-energy vector for powers at least $1/2$.

Subtracting the divergent expectation from $H_0$ changes the comparison operator to one whose lower bound tends to minus infinity. It does not preserve the positive free-energy estimate used to control free cubic fields.

## Relation to the SYM route

The continuum quadratic Coulomb-branch multiplets of $\mathcal N=4$ SYM contain the same structure: masses $m=g|\alpha\cdot\overline X|$, equal bosonic and fermionic frequencies, and cancellation of their vacuum energies. The lattice bosonic and Wilson-fermion frequencies are recorded in [cartan-fluctuation.md](cartan-fluctuation.md). At nonzero lattice spacing the Wilson frequencies differ, so the exact supersymmetric vacuum used above is not asserted to be a vacuum of that full lattice candidate.

The model isolates the failed implication: positivity of the full supersymmetric Hamiltonian does not separately control the reference canonical kinetic and occupation energy with constants uniform in the ultraviolet cutoff. A theorem for the conformal-origin SYM Hamiltonian would need a different estimate, a controlled renormalized comparison operator, or a direct bound on the interacting field. This note does not claim that the massive model has the protected CFT two-point function, nor that the desired all-state Sobolev bound for the dimension-three BPS field is false.
