# Finite-order comparison across a Gibbs collar

Noncommuting one-dimensional spin chains provide an actual model in which a local Gibbs marginal can be compared with a finite-collar preparation at every finite Rényi order, uniformly in the exterior volume. The elementary conversion below retains an explicit inverse smallest-eigenvalue cost. A stronger published operator-likelihood estimate avoids that cost for correlations and remote filtering within one Gibbs state, but does not by itself identify a marginal with the Gibbs state of a truncated Hamiltonian.

These statements concern finite-dimensional spins at fixed lattice parameters. The last section exhibits the ultraviolet loss when their sufficient estimates are applied to a continuum scaling. No analogous estimate for interacting four-dimensional SYM is obtained.

## An actual noncommuting chain

Consider a finite-range, translation-invariant interaction on a spin chain, with local dimension $d<\infty$, fixed interaction strength and inverse temperature $\beta<\infty$. For three adjacent intervals $A,B,C$, define

\[
\rho_A=\operatorname{Tr}_{BC}\rho^{ABC},\qquad
\tau_A=\operatorname{Tr}_{B}\rho^{AB},\qquad
\rho^X=\frac{e^{-\beta H_X}}{Z_X}.
\tag{1}
\]

The superscript denotes the Gibbs state of the Hamiltonian truncated to that interval. It is distinct from a subscript denoting a marginal of a larger Gibbs state.

Two primary results will be used. First, local indistinguishability gives constants $c_0,\alpha_0>0$ such that

\[
\|\rho_A-\tau_A\|_1\leq\delta_{|B|},\qquad
\delta_\ell=c_0e^{-\alpha_0\ell}.
\tag{2}
\]

Second, at inverse temperature $\beta/2$, the cut expansional and its inverse satisfy

\[
E_{A,B}=e^{-\beta H_{AB}/2}e^{\beta(H_A+H_B)/2},
\qquad
\|E_{A,B}\|,\ \|E_{A,B}^{-1}\|\leq G.
\tag{3}
\]

The constants are independent of the lengths of $A,B,C$, but depend on the interaction parameters, temperature and fixed local dimension. These statements are [Alhambra et al., arXiv:2402.18500, Proposition 2.1 and Theorem 2.9](https://arxiv.org/html/2402.18500#S2.SS4), building on the earlier one-dimensional results. They allow noncommuting interactions. The finite regions have the natural boundary obtained by truncating one fixed interaction; uniformity under arbitrary added boundary fields is not asserted.

Here is the additional conversion to weighted comparison. Equation (3) implies

\[
G^{-2}e^{-\beta(H_A+H_B)}
\leq e^{-\beta H_{AB}}
\leq G^2e^{-\beta(H_A+H_B)}.
\tag{4}
\]

Indeed, sandwiching the middle operator by $e^{\beta(H_A+H_B)/2}$ gives $E_{A,B}^*E_{A,B}$. Taking traces in (4) and normalizing gives

\[
G^{-4}\rho^A\otimes\rho^B
\leq\rho^{AB}
\leq G^4\rho^A\otimes\rho^B.
\tag{5}
\]

Consequently, with $n=|A|$ and $\operatorname{osc}(H_A)=\lambda_{\max}(H_A)-\lambda_{\min}(H_A)$,

\[
\tau_A\geq G^{-4}\rho^A
\geq G^{-4}d^{-n}e^{-\beta\operatorname{osc}(H_A)}I_A.
\tag{6}
\]

The spectral width in (6) is invariant under shifting the vacuum energy. Using $\|\rho_A-\tau_A\|_\infty\leq\delta_{|B|}$, define

\[
\eta_{A,B}
=G^4d^{|A|}e^{\beta\operatorname{osc}(H_A)}\delta_{|B|}.
\tag{7}
\]

Then

\[
\boxed{
(1-\eta_{A,B})\tau_A\leq\rho_A\leq(1+\eta_{A,B})\tau_A.
}
\tag{8}
\]

The lower inequality is useful when $\eta_{A,B}<1$; the upper one holds without this restriction. Since every sandwiched divergence is at most $D_{\max}$,

\[
\boxed{
\widetilde D_q(\rho_A\Vert\tau_A)
\leq\log(1+\eta_{A,B}),\qquad q>1.
}
\tag{9}
\]

For $\eta_{A,B}<1$, the reverse comparison is at most $-\log(1-\eta_{A,B})$. At fixed $A$ and fixed lattice parameters, the right sides vanish exponentially as the collar grows and are uniform in $C$. The conversion is not an inference from trace distance alone: equation (6) supplies the indispensable reference spectral bound. It extends to two collars by applying the one-sided estimate successively, with the corresponding constants retained.

## Strong likelihood mixing

A stronger correlation theorem is available for the same noncommuting one-dimensional models. Under exponential uniform clustering, [Bluhm, Capel and Pérez-Hernández, arXiv:2104.04419, Proposition 8.1](https://arxiv.org/html/2104.04419#S8) proves

\[
\left\|(\rho_A^{-1}\otimes\rho_C^{-1})\rho_{AC}-I\right\|
\leq K e^{-\alpha\ell},\qquad |B|\geq3\ell.
\tag{10}
\]

All states in (10) are marginals of one Gibbs state $\rho^{ABC}$. The constants are independent of $|A|$, $|C|$ and the total volume. Their Theorem 6.2 and the translation-invariant chain result supply the clustering hypothesis at every finite temperature. Taking adjoints gives the equivalent right-sided likelihood norm.

To convert (10) into order, put $\sigma=\rho_A\otimes\rho_C$ and $X=\rho_{AC}\sigma^{-1}-I$. The self-adjoint operator

\[
Y=\sigma^{-1/2}\rho_{AC}\sigma^{-1/2}-I
=\sigma^{-1/2}X\sigma^{1/2}
\]

has the same spectrum as $X$. Thus $\|Y\|=r(X)\leq\|X\|$. Writing $\varepsilon=Ke^{-\alpha\ell}$ gives

\[
\boxed{
(1-\varepsilon)\rho_A\otimes\rho_C
\leq\rho_{AC}
\leq(1+\varepsilon)\rho_A\otimes\rho_C.
}
\tag{11}
\]

For example, every nonzero positive exterior effect $F_C$ defines a normalized conditional state on $A$ by

\[
\rho_{A|F}
=\frac{\operatorname{Tr}_C[(I\otimes F_C^{1/2})\rho_{AC}(I\otimes F_C^{1/2})]}
{\operatorname{Tr}(\rho_CF_C)}.
\tag{12}
\]

Applying this positive map to (11) gives the same order bounds between $\rho_{A|F}$ and $\rho_A$, even if the denominator in (12) is very small. Hence $\widetilde D_q(\rho_{A|F}\Vert\rho_A)\leq\log(1+\varepsilon)$ for every $q>1$, with no dimension or exterior-volume factor. This is a useful relative-likelihood mechanism. Identifying a truncated interacting Gibbs state with such a remote positive filtering operation requires a separate factorization; (10) does not supply that identification.

The non-Hermitian conditional product $\rho_{AB}\rho_B^{-1}\rho_{BC}$ in approximate BS-Markov results must also be distinguished from a positive recovered state. Those factorization estimates do not authorize treating this product as a density matrix. The positive recovery construction in arXiv:2402.18500, section 4.1, is completely positive but generally not trace preserving, and its displayed recovery error is a trace-norm error. The likelihood estimate (10), rather than that recovery bound alone, supplies (11).

## Higher-dimensional hypothesis and ultraviolet limit

The current version of [Bluhm, Capel and Pérez-Hernández, arXiv:2401.10147, Theorem 4.1](https://arxiv.org/html/2401.10147#S4) assumes that **every marginal** has a compatible strong local effective interaction with uniform weighted norm $\Delta$. For weights $\lambda,\mu>0$ and $\beta<\lambda/(2\Delta)$ it proves

\[
\|\rho_{AC}(\rho_A^{-1}\otimes\rho_C^{-1})-I\|
\leq e^\kappa\kappa,
\qquad
\kappa=\frac{4\Delta\lambda\beta}{\lambda-2\Delta\beta}
\sum_{x\in A}e^{-\mu\operatorname{dist}(x,C)}.
\tag{13}
\]

This bound is independent of exterior volume at fixed $A$. The source's weak-effective-Hamiltonian alternative additionally uses clustering, and Theorem 6.5 retains a prefactor that can grow with $|C|$. The current introduction explicitly identifies the general noncommuting effective-Hamiltonian existence problem as open; an older summary claiming unconditional high-temperature strong mixing omits a material hypothesis.

There is also a concrete scale restriction. The weighted interaction norm contains

\[
\Delta\geq J_a e^{2\lambda+\mu}
\]

if even one nearest-neighbor term has norm $J_a$. Therefore the high-temperature condition in (13) requires

\[
\boxed{
\beta J_a<\tfrac12\lambda e^{-2\lambda-\mu}
\leq\frac{e^{-\mu}}{4e}.
}
\tag{14}
\]

This is a restriction on the theorem, not merely a large constant in its conclusion. Consider the noncommuting transverse-field Ising family with inverse-spacing coupling,

\[
H_a=-\frac{v}{2a}\sum_i(Z_iZ_{i+1}+X_i),
\tag{15}
\]

the noncommuting interaction scale is $J_a=v/(2a)$. At fixed physical $\beta,v$, (14) fails as $a\downarrow0$. The effective-interaction norm cannot be assumed to remove this divergence: it includes the original interaction when the retained region is the entire lattice.

The all-temperature one-dimensional theorem avoids condition (14), but the elementary finite-collar conversion (7) has its own ultraviolet cost. For an interval of $n$ spins, all-aligned and alternating $Z$ product vectors show

\[
\operatorname{osc}(H_{a,A})\geq\frac{v(n-1)}a,
\]

while the triangle inequality gives the same $n/a$ order from above. At fixed physical length $L=na$, the factor $\exp[\beta\operatorname{osc}(H_{a,A})]$ in (7) is therefore $\exp[\Theta(\beta vL/a^2)]$, in addition to $2^n$. The source also gives no uniform continuum control of $G,c_0,\alpha_0$ as $\beta J_a\to\infty$. This exposes a failure of this spectral conversion to furnish a regulator-uniform field-theory estimate. It is not a divergence theorem for the actual local thermal Rényi comparison.

The positive result is consequently precise: stable, noncommuting finite-spin models admit volume-independent finite-order collar comparison, and strong operator mixing controls arbitrary remote positive filtering. A continuum use must replace the disappearing local spectral gap or prove weighted likelihood locality directly, while preserving the prescribed Gibbs phase and handling any gauge-algebra constraints. Those additional steps remain open here.
