# Hagedorn counting and the complete thermal family bound

Strong-coupling Hagedorn counting has the favorable exponential scale needed by [the complete-family criterion](complete-inversion.md), but it does not by itself bound the thermal inversion measures. A quantitative Cauchy–Schwarz estimate isolates two additional inputs: a weighted norm of thermal one-point matrix elements, and a bound transferring spin coefficients to the total variation of their signed inversion measure.

The counting issue can be resolved more favorably than a single-trace-only argument suggests: the ideal planar multi-trace spectrum has the same Hagedorn convergence threshold. The unresolved issue is the weight assigned to those states by the plasma and the current OPE. No affirmative continuation theorem follows from the presently available Hagedorn data.

## Quantitative spectral input

Use the dimensionless Hamiltonian \(D\) on a unit-radius \(S^3\), and write \(s_H(\lambda)=1/T_H(\lambda)\). The strong-coupling result is

\[
T_H(\lambda)
=\frac{\lambda^{1/4}}{2\sqrt2\pi}
+\frac1{2\pi}+O(\lambda^{-1/4}),
\]

or equivalently

\[
\boxed{
s_H(\lambda)
=2\sqrt2\pi\lambda^{-1/4}
-4\pi\lambda^{-1/2}
+O(\lambda^{-3/4}).}
\tag{1}
\]

The leading coefficient is the flat type-II string value converted to AdS units; the constant correction to \(T_H\) has an analytic thermal-scalar derivation and agrees with the QSC calculation. These coefficients and conventions are given in [Ekhammar–Minahan–Thull, equations (1.1)–(1.2)](https://arxiv.org/html/2306.09883) and [Harmark, Section 1](https://arxiv.org/html/2402.06001). Higher coefficients are not needed here.

This Hagedorn temperature characterizes high-dimension vacuum single-trace states. At strong coupling it lies above the Hawking–Page transition; its string calculation uses thermal AdS, rather than the black-brane plasma whose one-point functions are required here. The distinction is made explicitly in [Ekhammar–Minahan–Thull, Section 2](https://arxiv.org/html/2306.09883). The QSC construction for the Hagedorn quantity is detailed in [Harmark–Wilhelm](https://arxiv.org/html/2109.09761).

The useful counting statement is an abscissa of convergence, rather than a pointwise density formula. If

\[
Z_{\mathrm{st}}(s)=\sum_{a\in\mathrm{single\ trace}}e^{-s\Delta_a}<\infty
\qquad(s>s_H),
\tag{2}
\]

then the number of states in \(n\leq\Delta<n+1\) obeys

\[
d_n^{\mathrm{st}}\leq e^{s(n+1)}Z_{\mathrm{st}}(s).
\tag{3}
\]

Thus every exponent strictly above \(s_H\) is an upper counting exponent. A restriction to R-singlets or one fixed spin can only reduce this count. At a common fixed spin \(J_*\), replacing dimension by twist \(\sigma=\Delta-J_*\) changes only a constant factor. This last observation does not count an unrestricted fixed-twist sector with arbitrarily large spin; application to exact high-spin families still requires the family representation and common cutoff assumed in the earlier criterion.

## Multi-trace counting preserves the threshold

Consider the ideal planar Fock spectrum formed from the positive-dimension single-trace species. Let \(\Delta_{\min}>0\) be their gap, with the identity excluded. The bosonic Fock partition function is an upper bound when fermionic species are present, and satisfies

\[
\log Z_{\mathrm{Fock}}(s)
\leq\sum_{k=1}^{\infty}\frac{Z_{\mathrm{st}}(ks)}{k}.
\tag{4}
\]

For \(s>s_H\),

\[
Z_{\mathrm{st}}(ks)
\leq e^{-(k-1)s\Delta_{\min}}Z_{\mathrm{st}}(s),
\]

so (4) is finite. The Fock spectrum contains the single-particle spectrum, hence it has the same convergence abscissa. Conformal descendants contribute only polynomial level degeneracies per multiplet and do not change this conclusion.

Therefore multi-trace multiplicity alone does not force a worse exponential counting rate. This concerns the ideal planar vacuum spectrum at fixed energy and trace number before summing it. It does not identify the physical plasma Gibbs state with a convergent string gas, and does not control the current's matrix elements on that spectrum.

## The sharp Cauchy–Schwarz requirement

Choose an orthonormal radial fusion basis, with tensor polarizations and vacuum two-point normalization included. Let \(f_a\) be the coefficient created by the current pair and let \(b_a\) be the thermal one-point functional evaluated on the corresponding state. On a dimension shell define

\[
U_n=\sum_{n\leq\Delta_a<n+1}|f_a|^2,
\qquad
B_n=\sum_{n\leq\Delta_a<n+1}|b_a|^2,
\qquad
A_n=\sum_{n\leq\Delta_a<n+1}|f_ab_a|.
\]

Then

\[
\boxed{A_n\leq\sqrt{U_nB_n}.}
\tag{5}
\]

The radial version is

\[
\sum_a|f_ab_a|r^{\Delta_a}
\leq
\left(\sum_a|f_a|^2r_1^{2\Delta_a}\right)^{1/2}
\left(\sum_a|b_a|^2r_2^{2\Delta_a}\right)^{1/2},
\qquad r_1r_2=r.
\tag{6}
\]

The first factor is a vacuum current four-point radial norm. Vacuum reflection positivity gives control of that norm in its convergence region; it does not control the second factor. The distinction between a state count and an OPE-weighted spectral sum is also emphasized in [Pappadopulo–Rychkov–Espin–Rattazzi, Sections 4.2–4.3](https://arxiv.org/html/1208.6449). For spinning insertions, one applies the same Hilbert-space inequality to physical component states with their positive polarization metric.

For a coefficient normalization in which \(\sum_a|f_a|^2r^{2\Delta_a}\) is finite for every \(r<1\), one has \(\limsup n^{-1}\log U_n\leq0\). Keeping a general rate \(\gamma_f\) makes explicit any normalization or uniformity loss. Suppose, in addition to a counting exponent \(s_H\), one had the independent estimate

\[
|b_a|\leq B(1+\Delta_a)^p e^{\kappa\Delta_a}.
\tag{7}
\]

Equations (3), (5), and (7) would give

\[
\limsup_{n\to\infty}\frac1n\log A_n
\leq\frac{\gamma_f}{2}+\frac{s_H}{2}+\kappa.
\tag{8}
\]

The counting contribution is halved by Cauchy–Schwarz. In the optimistic case \(\gamma_f\leq0\) and \(\kappa=0\), it would be \(s_H/2\), which tends to zero at strong coupling. It would beat the numerical threshold \(\tfrac12\log2\) once \(s_H<\log2\). For a common width \(\epsilon\), the corresponding conditional inequality is

\[
\frac{\gamma_f}{2}+\frac{s_H}{2}+\kappa
<-\log\left(\frac1{\sqrt2}+\epsilon\right).
\tag{9}
\]

These are product-coefficient estimates, not yet estimates for the inversion-measure variation. Their use for a coupling-independent tube requires a shared strict margin and bounds that survive the prescribed planar limit. Equation (1) only supplies the term \(s_H\), not \(\kappa\), \(B\), the required planar normalization, or the transfer to inversion measures.

More generally, inserting arbitrary positive weights \(w_a\) into (6) puts \(w_a\) in its vacuum factor and \(w_a^{-1}\) in its thermal factor. This can accommodate known powers of \(N\) at a fixed trace order. It does not remove the thermal factor; optimizing the weights requires the same \(b_a\) one is trying to bound.

## The missing operator matrix element

At finite sphere radius and a finite insertion regulator, let \(\Lambda_a\) denote the operator corresponding to the normalized radial state, including all radius and sewing factors. With \(s=\beta/R\),

\[
b_a=\sum_Ap_A\langle A|\Lambda_a|A\rangle,
\qquad
p_A=\frac{e^{-s\Delta_A}}{Z_N(s)}.
\tag{10}
\]

Jensen and Hilbert-space Cauchy–Schwarz give the exact shell bound

\[
\begin{aligned}
B_n
&\leq\sum_Ap_A\sum_{a\in[n,n+1)}
|\langle A|\Lambda_a|A\rangle|^2\\
&\leq\operatorname{Tr}\left[
\rho_{N,s}\sum_{a\in[n,n+1)}\Lambda_a^\dagger\Lambda_a
\right].
\end{aligned}
\tag{11}
\]

Equivalently, the damped radial thermal norm requires control of

\[
\mathcal B_{N,s}(q)
=\sum_a e^{-2q\Delta_a}|b_a|^2
\leq\operatorname{Tr}\left[
\rho_{N,s}\,\mathcal X_q\right],
\qquad
\mathcal X_q=\sum_a e^{-2q\Delta_a}\Lambda_a^\dagger\Lambda_a.
\tag{12}
\]

This is a positive, matrix-element-weighted thermal quantity. Hagedorn counting bounds \(\sum_a e^{-2q\Delta_a}\), with every weight equal to one. It supplies no upper bound on the diagonal heavy-state matrix elements in (11) or on \(\operatorname{Tr}(\rho\mathcal X_q)\). Even after granting a compatible regulated operator assignment, replacing \(\mathcal X_q\) by a multiple of the identity is an additional operator estimate.

The thermodynamic order makes this distinction essential. In the problem, \(s=\beta/R\to0\) at each fixed finite \(N\). A planar string-gas trace only converges for \(s>s_H(\lambda)\), so it cannot be substituted for \(Z_N(s)\) in that limit. The plasma trace samples dimensions of order \(N^2(RT)^4\), as explained in [the current OPE note](current-ope.md). Single-string spectral integrability does not give the matrix elements \(\langle A|\Lambda_a|A\rangle\) at those energies.

There is also a planar normalization issue even in low-dimension sectors. A vacuum-normalized single-trace operator can have \(b_a=O(N)\) while \(f_a=O(N^{-1})\). Products can remain finite although the unweighted thermal norm grows. Factorized multi-stress one-point functions have still higher powers of \(N\); near-degenerate mixing can compensate suppressed OPE coefficients. A bound that treats \(f_a\) and \(b_a\) separately must preserve these compensations uniformly in dimension and trace order. The stress-sector example in [radial monodromy](radial-monodromy.md) already prevents inferring an \(N\)-uniform full thermal radial norm from a small Hagedorn exponent.

## What nuclearity does and does not add

A simple phase-space consequence of a trace-class radial semigroup can be derived directly. On a vacuum Hilbert space with basis \(|a\rangle\), consider bounded operators \(A\) and the map

\[
\Theta_q(A)=e^{-qD}A|0\rangle
=\sum_a e^{-q\Delta_a}|a\rangle\langle a|A|0\rangle.
\tag{13}
\]

Since \(|\langle a|A|0\rangle|\leq\|A\|\), this expansion gives a nuclear norm at most \(\operatorname{Tr}e^{-qD}\), whenever that trace is finite. Hagedorn control therefore bounds a map from an operator-norm unit ball into damped vacuum states.

The desired estimate goes in a different direction: it controls the thermal functional on states produced by the state–operator correspondence. Equation (13) gives no bound on the inverse operator assignment or on (12). Local fields are unbounded, and a normalized state \(\Lambda_a|0\rangle\) does not bound \(\Lambda_a\) on heavy thermal states.

The precise relation between conformal characters, modular nuclearity, and distal split inclusions is developed by [Buchholz–D'Antoni–Longo](https://arxiv.org/html/math-ph/0603083), primarily for chiral conformal nets, with higher-dimensional discussion. Their character estimates do not supply the thermal-to-radial norm comparison for this four-dimensional deconfined planar state. The local order-two relative-density norm proposed in [radial monodromy](radial-monodromy.md) would be a different sufficient input; ordinary state counting and ordinary relative entropy do not bound it.

Thus nuclearity identifies a useful forward phase-space map, but does not close the missing thermal matrix-element estimate.

## A separate obstruction at the inversion measure

Even a bound on all thermal OPE coefficients does not automatically give the total variation in the fixed-twist theorem. For one exact family, write

\[
T_{J_*+2k+\sigma,J_*+2k}
=\int_1^\infty v^{-J_*-2k}\,d\mu_\sigma(v).
\]

Push \(v^{-J_*}d\mu_\sigma\) forward under \(x=v^{-2}\). The resulting finite signed measure \(d\nu_\sigma(x)\) on \([0,1]\) has moments

\[
m_k=\int_0^1x^k\,d\nu_\sigma(x),
\qquad
M_\sigma=\|\nu_\sigma\|_{\mathrm{TV}}.
\tag{14}
\]

By polynomial density in \(C([0,1])\),

\[
\boxed{
M_\sigma
=\sup_{\substack{p(x)=\sum_{k=0}^Kp_kx^k\\
\|p\|_{C([0,1])}\leq1}}
\left|\sum_{k=0}^Kp_km_k\right|.}
\tag{15}
\]

Pointwise bounds on the \(m_k\) do not give this polynomial-functional norm. An explicit example is

\[
\nu_A=A\left(\delta_{1/2+1/A}-\delta_{1/2}\right),
\qquad A\geq4.
\tag{16}
\]

It has \(\|\nu_A\|_{\mathrm{TV}}=2A\), but

\[
m_0=0,
\qquad
|m_k|\leq k\left(\frac34\right)^{k-1}
\quad(k\geq1),
\tag{17}
\]

uniformly in \(A\). The mean-value theorem proves (17). Taking \(A=e^{c\sigma}\), for any \(c>0\), yields arbitrarily fast measure-variation growth while every spin moment remains uniformly bounded. These are exact finite signed measures supported away from both endpoints, and can be pulled back to the required \(v\)-representation.

This is a functional-analysis example, not proposed CFT data. Its cancellations are benign enough to admit alternative distributional estimates; it does not imply a singularity. It proves only that coefficient bounds cannot be silently promoted to the particular absolute-measure norm used in the complete-family criterion.

For a positive or common-phase inversion measure, \(M_\sigma=|m_0|\), and this obstruction would disappear. Vacuum positivity of \(|f_a|^2\) does not imply that property for the signed thermal product or its inversion measure. A controlled measure representation, a bound of the form (15), or the full continued-discontinuity route is still required.

## Result for the proposed route

The Hagedorn exponent tends to zero and is compatible with a common continuation margin. Ideal multi-trace counting preserves that favorable exponent. Under an additional thermal matrix-element bound, Cauchy–Schwarz would reduce its contribution to half the counting rate, as in (8).

A separate [canonical current-vertex calculation](current-heavy-vertex.md) identifies a favorable product scale in a specific scalar probe model: the vacuum \(\varphi F^2\) vertex contributes \(2^{-\Delta}\), which combines with the classical \(\varphi W^2\) one-point scale to give \([\pi/(2\sqrt2)]^\Delta\). Its exponent is \(0.105009115\ldots\), before density and coupling growth. The inverse mixing sines, uncontrolled tower couplings, and string-scale thermal saddle prevent treating it as an exact tower bound.

Two quantitative estimates remain absent: the thermal shell norm in (11), with the planar and thermodynamic limits controlled, and the signed moment-functional norm in (15), with the required spin and family uniformity. Hagedorn integrability and vacuum OPE positivity supply neither. Establishing them would turn the favorable counting scale into a continuation theorem; the current analysis instead identifies exactly why bare state counting is insufficient.
