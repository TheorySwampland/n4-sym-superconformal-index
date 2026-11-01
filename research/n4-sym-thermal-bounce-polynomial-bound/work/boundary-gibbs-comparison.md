# Boundary comparison before the thermal limit

A bounded finite-range quantum spin system admits a local Gibbs comparison whose cost depends on the boundary of a fixed collar region, rather than the volume of the exterior heat bath. The sufficient input is a uniform imaginary-time bound for the interaction crossing that boundary. A direct nested-commutator estimate proves the input at high temperature with explicit constants. In one spatial dimension, an Araki expansional estimate supplies an all-temperature extension for finite-range bounded interactions.

The resulting comparison is an operator-order inequality. It therefore controls every sandwiched Rényi order, and the spectator partition function cancels before the thermodynamic limit. The conditions and constants are regulator dependent; this is not a continuum SYM theorem. The derivation and its use here remain subject to independent review.

## The boundary expansional criterion

Let $\Lambda$ be a finite set of spin sites, each with a finite-dimensional local Hilbert space. Fix a collar region $C\subset\Lambda$ containing the inner probe region $A\subset C$. Decompose the Hamiltonian into

\[
H_\Lambda=H_0+V_\partial,
\qquad
H_0=H_C\otimes1+1\otimes H_{\Lambda\setminus C}.
\tag{1}
\]

The crossing interaction $V_\partial$ contains exactly the terms meeting both $C$ and its complement. Arbitrary interactions internal to either side remain in $H_0$. At inverse temperature $\beta>0$, put

\[
\rho_\Lambda=\frac{e^{-\beta H_\Lambda}}{Z_\Lambda},
\qquad
\tau_0=\frac{e^{-\beta H_0}}{Z_0}
=\tau_C\otimes\tau_{\Lambda\setminus C},
\qquad Z_0=Z_C Z_{\Lambda\setminus C}.
\tag{2}
\]

Define the imaginary-time boundary budget

\[
\mathcal K_\beta(C,\Lambda)
=\int_0^{\beta/2}
\|e^{sH_0}V_\partial e^{-sH_0}\|\,ds,
\qquad
\mathcal B_\beta(C,\Lambda)
=\beta\|V_\partial\|+2\mathcal K_\beta(C,\Lambda).
\tag{3}
\]

Every quantity is finite at a finite spin regulator. The substantive assumption for the thermal limit is that (3) has an upper bound depending only on the fixed collar region and the interaction parameters, uniformly in the exterior volume. Under that assumption,

\[
\boxed{
e^{-\mathcal B_\beta}\tau_0
\leq\rho_\Lambda\leq
e^{\mathcal B_\beta}\tau_0.
}
\tag{4}
\]

Here and below operator inequalities concern positive density matrices. No operator monotonicity of the exponential is used.

To prove (4), form the ordered boundary expansional

\[
F(s)=e^{sH_0}e^{-s(H_0+V_\partial)}.
\tag{5}
\]

Its differential equation and inverse equation are

\[
F'(s)=-V(s)F(s),\qquad
(F^{-1})'(s)=F(s)^{-1}V(s),
\qquad V(s)=e^{sH_0}V_\partial e^{-sH_0}.
\tag{6}
\]

Gronwall therefore gives

\[
\|F(\beta/2)\|\leq e^{\mathcal K_\beta},
\qquad
\|F(\beta/2)^{-1}\|\leq e^{\mathcal K_\beta}.
\tag{7}
\]

The exact normalized relative-density factor is

\[
\boxed{
\tau_0^{-1/2}\rho_\Lambda\tau_0^{-1/2}
=\frac{Z_0}{Z_\Lambda}
F(\beta/2)F(\beta/2)^*.
}
\tag{8}
\]

The partition ratio costs only the boundary interaction:

\[
\left|\log\frac{Z_\Lambda}{Z_0}\right|
\leq\beta\|V_\partial\|.
\tag{9}
\]

Indeed, differentiating $\log\operatorname{Tr}e^{-\beta(H_0+uV_\partial)}$ gives $-\beta\langle V_\partial\rangle_u$, by the Duhamel formula and trace cyclicity. Integrating its absolute value proves (9). Bounds (7) imply $e^{-2\mathcal K_\beta}1\leq FF^*\leq e^{2\mathcal K_\beta}1$; together with (8)–(9) this proves (4).

This criterion has a useful commuting benchmark. If $[H_0,V_\partial]=0$, then $\mathcal K_\beta=\beta\|V_\partial\|/2$ and

\[
\mathcal B_\beta\leq2\beta\|V_\partial\|
\tag{10}
\]

at every temperature. The noncommutative problem is precisely the imaginary-time growth in (3).

## Spectator cancellation and Rényi control

Take the partial trace of (4) over $\Lambda\setminus C$. Since the spectator factor in (2) is a normalized state, it cancels exactly:

\[
\boxed{
e^{-\mathcal B_\beta}\tau_C
\leq\rho_{\Lambda,C}\leq
e^{\mathcal B_\beta}\tau_C.
}
\tag{11}
\]

Restricting further to $A\subset C$ gives the same inequality with reference $\tau_{C,A}=\operatorname{Tr}_{C\setminus A}\tau_C$. Thus

\[
\boxed{
D_{\max}(\rho_{\Lambda,A}\Vert\tau_{C,A})\leq\mathcal B_\beta,
\qquad
D_{\max}(\tau_{C,A}\Vert\rho_{\Lambda,A})\leq\mathcal B_\beta.
}
\tag{12}
\]

Every sandwiched order $1<q<\infty$ is bounded by the same constant, by order monotonicity or directly from (11). This is stronger than an ordinary trace-norm comparison; no division by a smallest eigenvalue of a local reference density is introduced.

The cancellation in (11) occurs at each finite $\Lambda$. If (3) is uniform in $\Lambda$, any thermodynamic limit of the Gibbs states satisfies the same local inequality. Since the algebra of the fixed finite spin region $A$ is finite dimensional, local weak convergence suffices to pass the order inequality to the limit. A uniqueness assertion for the infinite-volume Gibbs state is not needed: every limit obtained from volumes and boundary conditions satisfying the same uniform interaction hypotheses obeys this comparison. The chosen finite-collar reference $\tau_{C,A}$ remains fixed during this limit.

For any additional faithful local reference $\omega_A$ and $q>1$, writing $\gamma=(q-1)/q$, (11) also gives

\[
\boxed{
\widetilde D_q(\rho_{\Lambda,A}\Vert\omega_A)
\leq\widetilde D_q(\tau_{C,A}\Vert\omega_A)
+\frac{\mathcal B_\beta}{\gamma}.
}
\tag{13}
\]

This follows by sandwiching the positive order inequality with $\omega_A^{-\gamma/2}$ and using monotonicity of the positive Schatten $q$ norm. It preserves the Rényi order. Consequently a controlled comparison of the finite-collar Gibbs state with a preparation, as in [thermal-reference-transfer.md](thermal-reference-transfer.md), can be performed after removing the spectator volume. The present theorem does not itself construct a globally energy-analytic preparation of $\tau_{C,A}$.

## Explicit high-temperature condition

Assume the Hamiltonians are sums of bounded terms $h_X$, with at most $k\geq2$ sites in each support, and

\[
J=\sup_{x\in\Lambda}\sum_{X\ni x}\|h_X\|<\infty,
\qquad
B_\partial=\sum_{X:\,X\cap C\ne\varnothing,
\ X\cap(\Lambda\setminus C)\ne\varnothing}\|h_X\|.
\tag{14}
\]

Use a uniform upper bound on $J$ for the family of volumes. Deleting the crossing terms to obtain $H_0$ cannot increase this interaction norm. For an operator $v_X$ supported on at most $k$ sites,

\[
\|\operatorname{ad}_{H_0}^{n}(v_X)\|
\leq(2J)^n\|v_X\|
\prod_{j=0}^{n-1}\bigl(|X|+j(k-1)\bigr).
\tag{15}
\]

At each nested commutator only terms whose support meets the accumulated support contribute. Their summed norm is at most $J$ times the number of accumulated sites, each commutator costs a factor two, and each new interaction adds at most $k-1$ sites. This proves (15) by induction and does not count the dimension of the Hilbert space.

Summing the commutator series gives, for $2J(k-1)s<1$,

\[
\boxed{
\|e^{sH_0}v_Xe^{-sH_0}\|
\leq\|v_X\|
\bigl(1-2J(k-1)s\bigr)^{-|X|/(k-1)}.
}
\tag{16}
\]

This is the binomial series with rising factorial $\prod_j(|X|+j(k-1))$. Applying it term by term to $V_\partial$ and integrating in (3) proves the sufficient high-temperature condition and boundary cost

\[
\boxed{
\beta J(k-1)<1,
\qquad
\mathcal B_\beta(C,\Lambda)
\leq B_\partial
\left[
\beta+\frac1J
\left((1-\beta J(k-1))^{-1/(k-1)}-1\right)
\right].
}
\tag{17}
\]

The limit at $J=0$ is understood by continuity. The coefficient is $2\beta+O(\beta^2J)$ at high temperature. For two-site interactions it becomes

\[
\mathcal B_\beta
\leq B_\partial\left(\beta+\frac{\beta}{1-\beta J}\right),
\qquad\beta J<1.
\tag{18}
\]

If the interaction range is at most $r_0$ in lattice distance, every crossing term meets the inner boundary layer

\[
\partial_{r_0}^{\mathrm{in}}C
=\{x\in C:\operatorname{dist}(x,\Lambda\setminus C)\leq r_0\}.
\]

Hence $B_\partial\leq J|\partial_{r_0}^{\mathrm{in}}C|$. At a fixed margin $\beta J(k-1)\leq\kappa_0<1$, equations (12) and (17) cost only a constant per boundary-layer site. The exterior volume is absent. The cost need not decrease when the probe is moved deeper into a fixed collar: this theorem supplies a finite boundary budget, rather than exponential local indistinguishability.

## One-dimensional all-temperature version

For a bounded spin chain, a primary Araki-type result controls the ordered factor itself at every fixed $\beta$. Define interaction tails

\[
\Omega_n=\sup_x\sum_{X\ni x,\,\operatorname{diam}X\geq n}\|h_X\|,
\qquad
\exp\left[u\sum_{n\geq1}\Omega_n z^n\right]
=\sum_{j\geq0}\Omega_j^*(u)z^j,
\tag{19}
\]

and put

\[
G(t)=\exp\left[
\frac12\sum_{j\geq1}j e^{4\Omega_0tj}\Omega_j^*(4t)
\right].
\tag{20}
\]

[Pérez-García and Pérez-Hernández, *Locality Estimates for Complex Time Evolution in 1D*, Theorem 3.1 and Corollary 3.3](https://doi.org/10.1007/s00220-022-04573-w) prove that $G(t)$ bounds both $e^{-tH_{IJ}}e^{t(H_I+H_J)}$ and its inverse, uniformly in the lengths of adjacent intervals $I,J$. The estimate does not require translation invariance. For finite-range interactions, it is finite for every fixed $t>0$. The precise theorem, unequal-interval formulation, and correspondence of ordered factors are recorded in [araki-boundary-source.md](araki-boundary-source.md).

An interior collar interval has two cuts. Remove them sequentially; each factor obeys the same bound (20), because deleting interactions cannot increase $\Omega_n$. Taking adjoints and using the factorization between successive cut Hamiltonians gives

\[
\|e^{\beta H_0/2}e^{-\beta H_\Lambda/2}\|,
\quad
\|(e^{\beta H_0/2}e^{-\beta H_\Lambda/2})^{-1}\|
\leq G(\beta/2)^2.
\tag{21}
\]

Substitution directly into (8)–(9), without estimating the integral in (3), proves all conclusions (11)–(13) with

\[
\boxed{
\mathcal B_\beta^{\mathrm{1D}}
\leq\beta\|V_\partial\|+4\log G(\beta/2),
\qquad\beta>0.
}
\tag{22}
\]

A one-cut region has $2\log G$ in place of $4\log G$. A reference-normalization estimate using (8) alone also gives $8\log G$ for two cuts; either available bound may be used.

The constant can be evaluated without summing an infinite series. If the range is at most $R_0$, set $P(z)=\sum_{n=1}^{R_0}\Omega_nz^n$ and $z_t=e^{4\Omega_0t}$. Differentiating (19) yields

\[
\boxed{\log G(t)=2t z_tP'(z_t)e^{4tP(z_t)}.}
\tag{23}
\]

This deliberately loose bound can grow rapidly with temperature, interaction strength, and lattice range. Its useful feature is independence of the exterior interval length. The absence of the high-temperature restriction in one dimension does not make the bound uniform under a continuum or occupation-cutoff limit.

Quantum belief propagation supplies a different useful dressing, often localized through real-time filters. Its operator norm alone does not establish (4): for a congruence $\rho=\eta\tau\eta^*$, the domination constant involves $\|\tau^{-1/2}\eta\tau^{1/2}\|^2$, including the reference weights. [The source note](araki-boundary-source.md) distinguishes the published belief-propagation estimates from the reference-weighted expansional used in (8).

## Cutoff and continuum scope

The proof is exact for bounded finite-range spin Hamiltonians under the stated interaction norm. Local dimensions do not enter the commutator count separately, but finite dimension ensures the finite-volume Gibbs traces exist, and the term norms entering $J$ can grow with an occupation or representation cutoff. Mere stability or a finite thermodynamic free energy for an unbounded model does not imply the operator-norm condition (3).

Let $a$ be a spatial lattice spacing. Even the typical scale $J(a)=O(a^{-1})$ makes the sufficient high-temperature condition require $\beta=O(a)$; it therefore gives no fixed-physical-temperature continuum limit. If the local occupation cutoff is $L$ and $J(a,L)$ grows with $L$, the condition deteriorates further. At a fixed lattice range and regular boundary in $d$ spatial dimensions, the number of boundary-layer sites grows like $a^{-(d-1)}$ at fixed physical collar size. The explicit cost (17) retains these dependences. No cancellation of an exterior partition function cancels ultraviolet boundary costs automatically.

Rank dependence of $J$, $B_\partial$, and the local regulator dimension must also be retained. The theorem supplies no uniform estimate for these quantities along the prescribed $\lambda_N=\sqrt N$ SYM sequence.

The gauge-invariant Hilbert space of a regulated gauge theory also does not factor into the two tensor factors assumed in (1) without a treatment of Gauss-law constraints and boundary sectors. A regulator theorem for an enlarged tensor-product Hilbert space must control the physical-state restriction and sector weights before (11) can be applied to SYM. These are additional physical inputs, not consequences of the bounded-spin calculation.

The concrete interacting mechanism established here is therefore a boundary expansional with a volume-uniform norm, proved explicitly in a high-temperature bounded-spin regime. It removes the extensive spectator partition cost before taking a thermal limit and supplies a finite-order comparison of the strength required by [thermal-reference-transfer.md](thermal-reference-transfer.md). Extending that mechanism to the fixed-rank continuum SYM theory requires a cutoff-uniform imaginary-time boundary estimate, or a weaker weighted replacement with the same spectator cancellation.
