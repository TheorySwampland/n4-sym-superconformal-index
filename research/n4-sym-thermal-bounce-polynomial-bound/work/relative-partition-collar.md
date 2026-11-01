# A normalized relative partition operator for a collar

The exterior partition function can be canceled exactly before estimating a reduced Gibbs state. The remaining object is a positive relative partition operator on the retained region, obtained by a state-preserving conditional expectation. This cancellation is compatible with noncommuting Hamiltonians, but it does not control the resulting operator's rare-event weights. A three-spin example below makes the distinction explicit: the partition ratio tends to one and the local states converge in trace norm and ordinary relative entropy, while every fixed above-one Rényi divergence diverges.

A stronger, useful input is operator-likelihood mixing across a collar. It controls every remote conditioning operation in all finite Rényi orders, uniformly in its probability and exterior volume. The known noncommuting spin-chain realization is recorded in [finite-q-gibbs-collar.md](finite-q-gibbs-collar.md). Such conditioning must still be distinguished from changing a noncommuting exterior Hamiltonian, whose Gibbs perturbation generally spreads through imaginary time.

## Exact exterior cancellation

Begin with a finite tensor-product regulator $\mathcal H_D\otimes\mathcal H_C$, where $D$ is the retained region, including any collar, and $C$ is its exterior. Let

\[
H_0=H_D+H_C,\qquad H=H_0+V,\qquad
\sigma_D=\frac{e^{-\beta H_D}}{Z_D},\quad
\sigma_C=\frac{e^{-\beta H_C}}{Z_C},\quad
\rho=\frac{e^{-\beta H}}Z.
\tag{1}
\]

No commutation of $V$ with $H_0$ is assumed. Define

\[
X=e^{\beta H_0/2}e^{-\beta H}e^{\beta H_0/2}\geq0,
\qquad
\mathcal E_C(X)=\operatorname{Tr}_C
\left[(I\otimes\sigma_C^{1/2})X(I\otimes\sigma_C^{1/2})\right].
\tag{2}
\]

The map $\mathcal E_C$ is normal, unital and completely positive; after identifying its image with $B(\mathcal H_D)\otimes I$, it is the $\sigma_D\otimes\sigma_C$-preserving conditional expectation. Direct multiplication gives

\[
\boxed{
Q_D:=\mathcal E_C(X)
=\frac1{Z_C}e^{\beta H_D/2}
\left(\operatorname{Tr}_C e^{-\beta H}\right)e^{\beta H_D/2},
\qquad
z:=\sigma_D(Q_D)=\frac{Z}{Z_DZ_C}.
}
\tag{3}
\]

Thus the actual Gibbs marginal satisfies

\[
\boxed{
\rho_D=\frac{\sigma_D^{1/2}Q_D\sigma_D^{1/2}}z.
}
\tag{4}
\]

Every independent spectator cancels exactly in (3): appending $H_S$ replaces $X$ by $X\otimes I_S$, and neither $Q_D$ nor $z$ changes. The remaining scalar $z$ is a relative partition ratio for the interaction across the cut; setting it to one would be incorrect.

For $q>1$ and $\gamma=(q-1)/q$, use the symmetric weighted observable norm

\[
\|Y\|_{q,\sigma_D}^{\rm obs}
=\|\sigma_D^{1/(2q)}Y\sigma_D^{1/(2q)}\|_q.
\]

Equation (4) gives the exact finite-order identity

\[
\boxed{
e^{\gamma\widetilde D_q(\rho_D\Vert\sigma_D)}
=\frac{\|Q_D\|_{q,\sigma_D}^{\rm obs}}{\sigma_D(Q_D)}.
}
\tag{5}
\]

The conditional expectation contracts the compatible weighted $L^q$ norm:

\[
\|Q_D\|_{q,\sigma_D}^{\rm obs}
\leq\|X\|_{q,\sigma_D\otimes\sigma_C}^{\rm obs}.
\tag{6}
\]

For positive $X$, (6) follows immediately by applying sandwiched Rényi data processing to the normalized state $(\sigma_D\otimes\sigma_C)^{1/2}X(\sigma_D\otimes\sigma_C)^{1/2}/z$ and its product reference. The general continuum data-processing result is [Jenčová, arXiv:1609.08462v4, section 3.3](https://arxiv.org/html/1609.08462#S3.SS3). Further restriction from $D$ to an inner algebra $A$ is another channel and can only decrease the divergence relative to the corresponding actual restriction of $\sigma_D$.

Equations (3)–(6) separate normalization from the weighted estimate. A bound on $z$, an ordinary operator-norm cluster estimate for a few observables, or a trace-norm estimate on $\rho_D-\sigma_D$ does not control the numerator in (5). The boundary-expansional method supplies one sufficient stronger estimate; the connected weighted-response method supplies another. The present identity does not assume either one or replace them by a partition-function calculation.

## Remote conditioning from operator-likelihood mixing

Let $A$ and $C$ be separated by a collar $B$, and consider the actual marginal $\rho_{AC}$ of a faithful state. Suppose

\[
\left\|\rho_{AC}(\rho_A\otimes\rho_C)^{-1}-I\right\|_\infty
\leq\varepsilon<1.
\tag{7}
\]

Although the product in (7) need not be self-adjoint, it is similar to the positive operator

\[
Y=(\rho_A\otimes\rho_C)^{-1/2}\rho_{AC}
(\rho_A\otimes\rho_C)^{-1/2}.
\]

The spectrum of $Y-I$ equals that of the operator inside the norm in (7). Its self-adjointness therefore implies $\|Y-I\|\leq\varepsilon$. Equivalently,

\[
\boxed{
(1-\varepsilon)\rho_A\otimes\rho_C
\leq\rho_{AC}
\leq(1+\varepsilon)\rho_A\otimes\rho_C.
}
\tag{8}
\]

For any nonzero positive exterior effect $0\leq F_C\leq I$, define the conditional state

\[
\rho_A^{F}
=\frac{\operatorname{Tr}_C[(I\otimes F_C^{1/2})\rho_{AC}
(I\otimes F_C^{1/2})]}{\rho_C(F_C)}.
\tag{9}
\]

The denominator is **exactly** $\rho_C(F_C)$, since $\rho_C$ is the actual marginal; it need not be bounded away from zero. Applying the positive filtering map to (8) gives

\[
(1-\varepsilon)\rho_A\leq\rho_A^F
\leq(1+\varepsilon)\rho_A.
\tag{10}
\]

Hence, for every $1<q\leq\infty$,

\[
\boxed{
\widetilde D_q(\rho_A^F\Vert\rho_A)\leq\log(1+\varepsilon),
\qquad
\widetilde D_q(\rho_A\Vert\rho_A^F)\leq-\log(1-\varepsilon).
}
\tag{11}
\]

The same result holds for any exterior trace-decreasing completely positive operation whose output is discarded: its effect is $F_C$. Thus (7) controls even arbitrarily improbable remote conditioning, which trace distance or conditional mutual information alone does not guarantee.

This input is realized in an actual noncommuting model. [Bluhm, Capel and Pérez-Hernández, arXiv:2104.04419, Proposition 8.1](https://arxiv.org/abs/2104.04419) gives exponential operator-likelihood mixing for finite-range one-dimensional spin interactions under uniform exponential clustering. Their translation-invariant finite-range case has the needed clustering at every fixed temperature. The bound is uniform in the outer-region sizes; [finite-q-gibbs-collar.md](finite-q-gibbs-collar.md) states the exact hypotheses and constants' dependencies. For this class, (11) is therefore a volume-independent, finite-order conditional comparison with exponential collar decay.

The comparison in (11) uses two marginals related by an actual exterior operation. It does not say that the inner marginal of the full Gibbs state equals the inner marginal of a cut Gibbs Hamiltonian. If an exterior perturbation $W_C$ commutes with $H$, the Gibbs change is an exterior filter and this distinction disappears. For a noncommuting perturbation the exact filter $e^{-\beta(H+W_C)/2}e^{\beta H/2}$ generally has support beyond $C$. Applying (11) to it requires an additional quantitative localization theorem in the relevant relative norm. The cited fixed-interaction spin result also does not assert uniformity under arbitrary boundary fields whose strengths grow with the regulator.

## A three-spin ultraviolet obstruction

The following stable finite-range model shows why exterior cancellation and ordinary collar accuracy do not by themselves give a cutoff-uniform finite-$q$ theorem. It also isolates the missing vacuum dressing.

Use three qubits $A,B,C$ in a chain, with $B$ the retained collar and $C$ the exterior. Let $n=|1\rangle\langle1|$ and $\sigma^+=|1\rangle\langle0|$. Fix $Jg\ne0$, $\beta>0$, and let the on-site excitation energy $E$ tend to infinity. Take

\[
\begin{aligned}
H_0&=E(n_A+n_B+n_C)
+J(\sigma_A^+\sigma_B^-+\sigma_A^-\sigma_B^+),\\
V&=g(\sigma_B^+\sigma_C^++\sigma_B^-\sigma_C^-),
\qquad H=H_0+V.
\end{aligned}
\tag{12}
\]

Both interactions have fixed norm, $|J|$ and $|g|$, independent of $E$; the model is bounded below uniformly by $-|J|-|g|$. Compare the exact full Gibbs restriction $\rho_A$ to $\tau_A$, the restriction of the bare two-spin Gibbs state for $H_{AB}$. The latter has an exact vacuum $|00\rangle$ whenever $E>|J|$. Both one-spin states are diagonal, by parity symmetry.

The cut reference's excitation probability is exactly

\[
r_E=\tau_A(n_A)
=\frac{e^{-\beta E}\cosh(\beta J)+e^{-2\beta E}}
{1+2e^{-\beta E}\cosh(\beta J)+e^{-2\beta E}}
\sim\cosh(\beta J)e^{-\beta E}.
\tag{13}
\]

In the full even-parity sector, the ground-state block on $|000\rangle,|011\rangle,|101\rangle$ is

\[
M_E=\begin{pmatrix}
0&g&0\\
g&2E&J\\
0&J&2E
\end{pmatrix}.
\tag{14}
\]

The remaining even state has energy $2E$, and every odd-sector eigenvalue is at least $E-|J|-|g|$. Write the ground energy as $-\delta_E$. The eigenvalue equation and normalized eigenvector components $a_E,b_E,c_E$ give

\[
\delta_E[(2E+\delta_E)^2-J^2]=g^2(2E+\delta_E),
\qquad
b_E=-\frac{\delta_E}{g}a_E,
\qquad
c_E=\frac{J\delta_E}{g(2E+\delta_E)}a_E.
\tag{15}
\]

Thus $\delta_E=g^2/(2E)+O(E^{-3})$, $a_E=1+O(E^{-2})$, and the restored boundary produces an interior virtual excitation:

\[
p_E:=\rho_A(n_A)
=\frac{J^2g^2}{16E^4}\bigl(1+O(E^{-2})\bigr)
+O(e^{-\beta(E-|J|-|g|)}).
\tag{16}
\]

The normalized partition ratio is benign:

\[
\frac{Z(H)}{Z(H_{AB})Z(En_C)}
=1+\frac{\beta g^2}{2E}+O(E^{-2})\longrightarrow1.
\tag{17}
\]

Nevertheless the rare local likelihood ratio $p_E/r_E$ grows exponentially. Since both local states are diagonal, their sandwiched divergence is exactly classical:

\[
\widetilde D_q(\rho_A\Vert\tau_A)
=\frac1{q-1}\log\left[
p_E^q r_E^{1-q}+(1-p_E)^q(1-r_E)^{1-q}
\right].
\tag{18}
\]

For every fixed $q>1$,

\[
\boxed{
\widetilde D_q(\rho_A\Vert\tau_A)
=\beta E
+\frac q{q-1}\log\frac{J^2g^2}{16E^4}
-\log\cosh(\beta J)+o(1)
\longrightarrow\infty.
}
\tag{19}
\]

At the same time,

\[
\|\rho_A-\tau_A\|_1
\sim\frac{J^2g^2}{8E^4}\longrightarrow0,
\qquad
D_1(\rho_A\Vert\tau_A)
\sim\frac{\beta J^2g^2}{16E^3}\longrightarrow0.
\tag{20}
\]

The asymptotic follows directly from the ground-state block and the positive spectral gap to the other blocks. As a numerical normalization check, for $\beta=J=g=1$, $q=5/4$, and $E=160,320,640$, direct diagonalization of the eight-dimensional Gibbs matrix gives respectively $\widetilde D_q=44.199716$, $190.336819$, and $496.473903$, while (19) gives $44.199799$, $190.336856$, and $496.473912$.

The mechanism persists at zero temperature: for fixed $E>|J|$ with $gJ\ne0$, the cut ground restriction is pure, whereas the full ground restriction has $p_E>0$. Its divergence relative to that pure cut reference is infinite. The limit in (20) instead holds at fixed positive $\beta$ as $E\to\infty$; these are distinct orders of limits.

This model does not approximate four-dimensional SYM and does not establish failure at a fixed physical continuum collar width. It disproves a generic regulator-uniform inference based only on finite interaction range, a fixed number of collar sites, bounded boundary couplings, a harmless relative partition ratio, and small ordinary local error. The missing cancellation is the vacuum dressing induced across the cut. A vacuum-dressed collar reference may remove it; the free construction in [analytic-thermal-preparation.md](analytic-thermal-preparation.md) retains the actual vacuum covariance and cuts only the added thermal noise. The noncommuting harmonic example in [harmonic-collar-comparison.md](harmonic-collar-comparison.md) proves a cutoff-uniform finite-order bound for one central oscillator protected by a fixed physical collar, while leaving the full inner-region algebra unresolved.

## Gauge-sector normalization

In a gauge regulator, a spatial cut need not give the tensor product assumed in (1). A common algebraic decomposition has

\[
\mathcal H_{\rm phys}
=\bigoplus_\alpha\mathcal H_D^\alpha\otimes\mathcal H_C^\alpha,
\qquad
M_D=\bigoplus_\alpha B(\mathcal H_D^\alpha)\otimes I.
\tag{21}
\]

The label $\alpha$ records boundary superselection data; the decomposition and trace convention must be fixed for the chosen regulator. The obstruction to a naive gauge-theory tensor product and the role of the regional algebra's center are explained in [Casini, Huerta and Rosabal, arXiv:1312.1183](https://arxiv.org/html/1312.1183).

If the cut Hamiltonian preserves these sectors, (3) applies in every diagonal sector block, including when $H$ itself couples different sectors. Writing $z_\alpha=\sigma_D^\alpha(Q_D^\alpha)$, the full marginal sector probabilities are

\[
p_\alpha
=\frac{Z_D^\alpha Z_C^\alpha z_\alpha}
{\sum_\eta Z_D^\eta Z_C^\eta z_\eta}.
\tag{22}
\]

Thus the exterior sector weights $Z_C^\alpha$ generally survive the cancellation. The conditional expectation naturally compares to the cut reference with weights proportional to $Z_D^\alpha Z_C^\alpha$, rather than an arbitrarily prescribed local prior $w_\alpha$.

More generally, for block-diagonal states $\rho_D=\bigoplus_\alpha p_\alpha\rho_\alpha$ and $\tau_D=\bigoplus_\alpha w_\alpha\tau_\alpha$, direct evaluation gives

\[
\boxed{
e^{(q-1)\widetilde D_q(\rho_D\Vert\tau_D)}
=\sum_\alpha p_\alpha^q w_\alpha^{1-q}
e^{(q-1)\widetilde D_q(\rho_\alpha\Vert\tau_\alpha)}.
}
\tag{23}
\]

If every within-sector comparison is at most $B$, then the full comparison is at most $B+D_q^{\rm cl}(p\Vert w)$. This additional classical term cannot be discarded by treating Gauss-law sectors as independent spectators. The statement is an exact algebraic requirement, not a claim that a particular SYM sector distribution has an extensive cost. Passing to a split factor or choosing a different boundary algebra must retain the corresponding physical state and comparison maps.

The useful outcome is an exact local relative-partition formulation, a strong remote-conditioning consequence realized in noncommuting spin chains, and an explicit vacuum-dressing obstruction to weaker uniform arguments. A regulator-uniform weighted comparison for the prescribed interacting SYM state remains unproved. These derivations are new work in the unit and remain subject to independent mathematical review.
