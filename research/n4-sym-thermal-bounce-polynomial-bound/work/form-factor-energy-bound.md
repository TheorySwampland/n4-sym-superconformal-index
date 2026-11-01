# Form factors and an all-state energy bound

The protected cubic has explicit on-shell form factors, but their known infrared structure prevents a direct termwise bound on the energy-compressed operator. This note gives a constructive sufficient criterion in a Fock representation and shows exactly where the perturbative crossed kernels fail it: one soft gluon produces an energy-weighted integral proportional to the inverse infrared cutoff. A large-occupation state realizes the same loss at fixed total energy. This is an obstruction to that form-factor estimate, not a proof that the exact gauge-invariant SYM operator has an infinite energy-bound constant.

The target is the interacting replacement of the free estimate in [separated-midpoint.md](separated-midpoint.md). Let $P_E$ project onto total **Minkowski** energy at most $E$. A bound

\[
\|P_E O_N(0)P_E\|\leq B_NE^3,
\qquad B_N\leq C N^a,
\tag{1}
\]

would supply the missing rank constant in a two-sided polynomial energy bound, after the conversion already recorded there. The flat-space generator in (1) is not the conformal cylinder Hamiltonian. On a sphere the mode gap is of order $R^{-1}$ and the prescribed local flat limit removes it. A fixed sphere gap cannot be treated as a rank-independent infrared cutoff for (1).

## An energy-weighted kernel criterion

First suppose, as an additional representation hypothesis, that the operator has a normal-ordered bosonic Fock expansion

\[
O(0)=\sum_{r,s\geq0}\frac1{r!s!}
\int d\Pi(\mathbf p)^r d\Pi(\mathbf k)^s\,
F_{rs}(\mathbf p;\mathbf k)
a^\dagger(p_1)\cdots a^\dagger(p_r)
a(k_1)\cdots a(k_s),
\tag{2}
\]

with species and color sums included. Use the covariant one-particle measure and energy

\[
d\Pi(k)=\frac{d^3\mathbf k}{(2\pi)^3 2\omega_k},
\qquad \omega_k=|\mathbf k|,
\qquad H=d\Gamma(\omega).
\]

The kernels in (2) are matrix-element kernels for the point insertion, with its overall momentum-conservation delta function removed. No such expansion on the exact interacting CFT Hilbert space is assumed to have been established.

For each pair $(r,s)$ define

\[
C_{rs}(E)=
\left\|
\frac{F_{rs}(\mathbf p;\mathbf k)}
{\left(\prod_{i=1}^r\omega_{p_i}
\prod_{j=1}^s\omega_{k_j}\right)^{1/2}}
\right\|_{L^2(d\Pi^{r+s};\,\sum_i\omega_{p_i}\leq E,\,
\sum_j\omega_{k_j}\leq E)}.
\tag{3}
\]

Empty products equal one. For a normalized $\psi\in P_E\mathcal H$, the annihilation-tuple estimate is

\[
\int d\Pi(\mathbf k)^s\,
\prod_{j=1}^s\omega_{k_j}
\|a(k_1)\cdots a(k_s)\psi\|^2
\leq E^s.
\tag{4}
\]

Indeed, the integral is the normally ordered sum over ordered choices of $s$ distinct particles of the product of their energies. It is bounded by $H^s$, whose expansion also contains the repeated choices. The corresponding tuple vanishes when the sum of annihilated energies exceeds $E$.

To estimate a matrix element of one term in (2), apply (4) to its incoming state and to the outgoing bra. Cauchy–Schwarz in the joint momentum variables then gives

\[
\|P_E O_{rs}P_E\|
\leq\frac{E^{(r+s)/2}}{r!s!}C_{rs}(E).
\]

Consequently, provided (2) converges as a quadratic form and the displayed sum converges,

\[
\boxed{
\|P_E OP_E\|
\leq\sum_{r,s\geq0}
\frac{E^{(r+s)/2}}{r!s!}C_{rs}(E).
}
\tag{5}
\]

This specifies a sufficient quantity to estimate. A sum bounded by $C N^aE^3$ would prove (1). It requires all crossed kernels, their color and species sums, and uniform control of their multiplicity sum. A fixed-multiplicity form factor, or an inclusive vacuum spectral sum, is different data. Fermionic sectors admit analogous energy-weighted tuple estimates, but that observation does not establish the interacting representation hypothesis or the Gauss constraint.

## The free cubic passes the criterion

For the real, vacuum-normalized cubic, write

\[
O=T_{abc}:\phi_a\phi_b\phi_c:,
\qquad \|T\|_{\rm HS}=\frac{(2\pi)^3}{\sqrt6}.
\]

Only $r+s=3$ occurs in (2), and $F_{rs}=3!T$ for every creation–annihilation split. In the present convention,

\[
\int_{\omega\leq E}\frac{d\Pi(k)}{\omega_k}
=\frac{E}{4\pi^2}.
\tag{6}
\]

Relaxing the separate total-energy restrictions in (3) to an individual restriction on each momentum therefore gives

\[
C_{rs}(E)\leq6\|T\|_{\rm HS}
\left(\frac{E}{4\pi^2}\right)^{3/2},
\qquad r+s=3.
\]

Since $\sum_{r+s=3}1/(r!s!)=8/6$, (5) yields

\[
\boxed{\|P_E O P_E\|\leq\frac8{\sqrt6}E^3.}
\tag{7}
\]

The species sum is already in $\|T\|_{\rm HS}$ and in the total Hamiltonian, so the coefficient is independent of rank. This is the flat-space version of the free benchmark. Arbitrarily many soft quanta do not automatically invalidate an energy bound: the free kernels satisfy precisely the weighted integrability condition needed to control them.

## What the protected form-factor results supply

[Penante, Spence, Travaglini and Wen, arXiv:1402.1300](https://arxiv.org/html/1402.1300), studies the half-BPS supermultiplets $\mathcal T_k$ containing $\operatorname{tr}\phi^k$, including tree and one-loop MHV form factors at arbitrary multiplicity. Its §6.1, Eq. (6.2), displays the universal infrared pole structure, and §6.2 treats $\mathcal T_3$ explicitly. The protected operator dimension does not remove these exclusive on-shell infrared divergences.

More recent results in [Basso, Dixon and Tumanov, arXiv:2410.22402](https://arxiv.org/abs/2410.22402) determine the planar three-point $\operatorname{tr}\phi^3$ form factor through six loops and an all-coupling expression in a particular Regge limit. They do not give the finite-rank, all-multiplicity energy-weighted sum (5).

The inclusive construction has a different scope. [Nandan, Sieg, Wilhelm and Yang, arXiv:1410.8485, §§1–2 and 5.1](https://arxiv.org/html/1410.8485) relates the sum over squared vacuum-to-final-state form factors to the imaginary part of the vacuum two-point function. It explicitly illustrates cancellation of real and virtual infrared divergences for a protected bilinear. Its discussion also distinguishes these inclusive observables from ill-defined exclusive massless Fock scattering states. For the normalized dimension-three cubic, the protected vacuum two-point function likewise fixes the inclusive spectral measure, proportional to $\theta(q^0)\theta(q^2)q^2$. This statement is an inference from its two-point normalization, not a new exclusive form-factor bound.

The vacuum sum controls $\|P_EO|0\rangle\|$. Equation (1) instead requires a supremum over incoming states. In addition, crossing reaches momentum transfers $q=p_{\rm out}-p_{\rm in}$, including spacelike values, whereas the positive vacuum spectral measure has future-timelike support. Analytic crossing is not an inequality transporting the latter positive norm to the former domain.

## A soft gluon defeats the termwise estimate

There is an explicit soft theorem for this operator family. [Bork and Onishchenko, arXiv:1506.07551, §3.1, Eqs. (3.59)–(3.60)](https://arxiv.org/html/1506.07551#S3.SS1) gives the leading factor for the $p=3$ half-BPS supermultiplet. For a positive-helicity gluon $s$ between hard legs $a,b$, its component form is

\[
F_{n+1}^{(0)}(\ldots,a,s^+,b,\ldots)
\sim g_{\rm YM}
\frac{\langle ab\rangle}{\langle as\rangle\langle sb\rangle}
F_n^{(0)}(\ldots,a,b,\ldots).
\tag{8}
\]

The paper uses a holomorphic soft limit; with physical real momenta $k_s=\omega(1,\mathbf n)$, both soft spinors scale as $\sqrt\omega$, so the leading factor in (8) scales as $\omega^{-1}$. Fix hard wavepackets for which the minimal scalar cubic form factor is nonzero, and restrict the soft direction to a compact angular patch away from every collinear direction and from zeros of the leading coefficient. The resulting soft kernel has

\[
f(\omega,\mathbf n)
=\frac{g_{\rm YM}c(\mathbf n)}{\omega}+O(1),
\qquad |c(\mathbf n)|\geq c_*>0.
\tag{9}
\]

The covariant measure is

\[
d\Pi(k)=\frac{\omega\,d\omega\,d\Omega}{2(2\pi)^3}.
\]

Even the unweighted exclusive norm has the soft logarithm

\[
\|f\|^2\gtrsim g_{\rm YM}^2
\int_{\varepsilon}^{\omega_0}\frac{d\omega}{\omega}.
\tag{10}
\]

Crossing the soft leg into an incoming annihilation kernel introduces the energy weight required in (3). In the one-particle Fock convention above,

\[
\|a(f)H^{-1/2}\|=\|f/\sqrt\omega\|,
\]

and the corresponding coefficient obeys

\[
\boxed{
\|f/\sqrt\omega\|^2
\gtrsim g_{\rm YM}^2
\int_{\varepsilon}^{\omega_0}\frac{d\omega}{\omega^2}
\asymp\frac{g_{\rm YM}^2}{\varepsilon}.
}
\tag{11}
\]

No collinear singularity is needed for this loss. Along the specified trajectory, $g_{\rm YM}^2=N^{-1/2}$, but that polynomial factor does not make the infrared limit uniform: at every fixed rank the right-hand side diverges as $\varepsilon\downarrow0$.

## A fixed-energy occupation witness

The inverse cutoff in (11) is not merely an artifact of a loose upper bound. Restrict $f$ to the band $\varepsilon\leq\omega\leq2\varepsilon$ and the fixed angular patch, and set

\[
h_\varepsilon=\frac{f_\varepsilon}{\|f_\varepsilon\|},
\qquad
n_\varepsilon=\left\lfloor\frac{E_{\rm soft}}{2\varepsilon}\right\rfloor.
\]

For small $\varepsilon$, (9) gives $\|f_\varepsilon\|^2\geq c g_{\rm YM}^2$, with $c>0$ independent of $\varepsilon$. The normalized occupation state with $n_\varepsilon$ bosons in $h_\varepsilon$ lies in the spectral subspace $H\leq E_{\rm soft}$ because each constituent energy is at most $2\varepsilon$. Yet

\[
\begin{aligned}
\|a(f_\varepsilon)|n_\varepsilon,h_\varepsilon\rangle\|^2
&=n_\varepsilon\|f_\varepsilon\|^2\\
&\gtrsim\frac{g_{\rm YM}^2E_{\rm soft}}{\varepsilon}.
\end{aligned}
\tag{12}
\]

In a formal crossed term with an additional fixed hard creation sector, reserve a positive energy allowance for those created particles and use the remaining allowance as $E_{\rm soft}$. The unaffected soft particles are spectators. Both input and output then remain below a fixed total-energy cutoff, while the soft factor has the amplification (12).

This witness is a statement about the bare partonic Fock kernel obtained by crossing the leading perturbative soft factor. It does not identify these occupation states with exact gauge-invariant interacting SYM states, and it does not commute the large-occupation limit with the perturbative series. Those distinctions are essential: higher soft interactions, dressing, and the relation between asymptotic and local Hilbert spaces are precisely what a repair would have to control.

## Why the exact midpoint filter does not remove this soft problem

The filter multiplies a matrix-element kernel by

\[
\widehat f_\beta\left(\sum_i\omega_{p_i}-\sum_j\omega_{k_j}\right)
=\operatorname{sech}^{1/2}\left[
\frac\beta2\left(\sum_i\omega_{p_i}-\sum_j\omega_{k_j}\right)\right].
\tag{13}
\]

It damps total energy transfer, not the occupation of spectator modes. In the soft limit of (9), the total transfer tends to the fixed hard-sector transfer, at which (13) is strictly positive. On the whole compressed region in (3), its magnitude is at least $\operatorname{sech}^{1/2}(\beta E/2)$. Therefore the exact midpoint filter cannot convert the divergent coefficient (11) into a finite one. It remains useful for ultraviolet energy transfer, as established in the separated-point note.

## What an interacting repair must add

The protected inclusive spectral sum includes the real–virtual cancellations that a sum of absolute perturbative kernel norms discards. At fixed perturbative order the virtual contribution is an interference term, with no positivity that would allow it to be omitted from an upper bound. Hence protection of the inclusive vacuum sum does not imply finiteness of the individual quantities in (3).

An infrared-finite asymptotic organization is conceivable. [Hannesdottir and Schwartz, arXiv:1906.03271](https://arxiv.org/abs/1906.03271) defines a hard scattering matrix using a soft-collinear asymptotic Hamiltonian and relates its matrix elements to dressed states and Wilson coefficients, including in conformal theories. Such a hard coefficient is not by itself the local operator in (1). To use this route one would need a controlled identification with the physical Hilbert space, control of energy under the dressing, finite energy-weighted crossed kernels after that identification, and a rank-polynomial sum over all multiplicities and color structures. No such estimates for the prescribed $\lambda_N=\sqrt N$ sequence have been obtained here.

The usable result is therefore the concrete criterion (5), together with a diagnosis of its failure for bare perturbative kernels. The free cubic satisfies it with an explicit rank-independent constant. The first interacting soft-gluon sector already violates its absolute integrability requirement, and the fixed-energy occupation construction explains the resulting loss. None of this decides whether a different, gauge-invariant construction can prove the exact all-state bound (1).
