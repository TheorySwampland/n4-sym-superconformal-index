# An assigned basic cell and its compensating cap

Date: 2026-10-28. Fourteenth analytic batch. Status: an explicit finite-cover contour construction assigns coefficient $+1$ to the raw basic residue in genuine product cells cut from the original period filling. Their complete twist transport is zero. The retained cap therefore equals the negative of one ordered basic contribution and has the same positive quadratic pressure. The complete exterior and the cap-free global Bethe incidence remain unresolved. New derivations await independent review.

The [entry](../ENTRY.md) and [fourteenth coordination](fourteenth-coordination.md) were read in full. This is a new contour construction, not another application audit or a wheel calculation. Its only spectral input is the already proved uniform basic Fourier estimate. All physical descendants, extra target sectors, common-zero components, proper faces, and refinement seams remain in an exact complement.

## Physical input and the contribution being selected

Use the full repeated-flavor, equal-nome supporting family, including the common real phase perturbation selected in [the complete standard theorem](../work/soft-regulator-pressure.md). Its radii and balance are

\[
|p|=|q|=\frac14e^{-\delta_N/2},\qquad
|x|=e^{-\delta_N},\qquad |u|=|v|=\frac14,
\qquad xu^2=p^2,
\]
\[
\delta_N=\frac{2\log4}{2Q_N-1},\qquad
Q_N\asymp\log^2N\text{ prime},\qquad Q_N\nmid N.
\tag{1}
\]

Every sufficiently large integer rank is allowed. The same construction also works at the unperturbed rational supporting phase. Put $d=N-1$, fix $z_N=1$, and retain the complete physical pair product $\mathcal W$ and Cartan factor $\mathcal I_1$. Thus

\[
I_N=c_N\int_{\mathbb T^d}\mathcal W(\mathbf z)\,d\mu_z,
\qquad c_N=\frac{\mathcal I_1^d}{N!},
\qquad d\mu_z=\prod_i\frac{dz_i}{2\pi iz_i}.
\tag{2}
\]

Let $A_i$ be the exact quotient Bethe multipliers, with $T_i\mathcal W=A_i\mathcal W$, and choose one ordered basic configuration

\[
z_i^{\mathrm b}=p^{i/N},\qquad 1\le i<N.
\tag{3}
\]

Write $D_N$ for its quotient logarithmic Jacobian. The actual residue with the original prefactor, for this one ordered quotient label, is

\[
\boxed{
b_N:=c_N\frac{\mathcal W(\mathbf z^{\mathrm b})}{\det(-D_N)}
=\frac{\mathcal B_N}{(N-1)!}.}
\tag{4}
\]

The last equality is the pinned quotient-to-$SU(N)$ conversion, including the exact center and Weyl normalization. The known basic theorem gives

\[
\lim_{N\to\infty}\frac1{N^2}\log|b_N|=P_0,
\qquad P_0>0.0270078920178706.
\tag{5}
\]

The factorial in (4) has subquadratic logarithm. The construction below selects one ordered label; it does not multiply its assigned coefficient by all $(N-1)!$ permutations.

## An integer cover adapted to the actual basic Jacobian

Let $L_N$ be the full $N$-particle logarithmic Jacobian at (3), before fixing the common coordinate. It is complex symmetric and circulant, and $L_N\mathbf1=0$. Symmetry follows from $R(z^{-1})=R(z)^{-1}$, whose logarithmic derivative is even; circulancy follows from the basic grid and ellipticity. A real orthonormal sine/cosine matrix $T_N\in\mathbb R^{N\times d}$ therefore diagonalizes it on the mean-zero subspace:

\[
T_N^{\mathsf T}T_N=I,
\quad T_N^{\mathsf T}\mathbf1=0,
\quad T_N^{\mathsf T}L_NT_N=\Lambda_N
=\operatorname{diag}(\lambda_1,\ldots,\lambda_d).
\tag{6}
\]

The paired sine and cosine modes have the same complex eigenvalue. For even $N$, include the real alternating mode. The established basic Fourier estimate, uniform on a fixed physical phase box containing (1), supplies fixed constants $0<c<C$ such that

\[
cN\le|\lambda_j|\le CN.
\tag{7}
\]

This is the existing basic estimate from [supporting-standard.md](supporting-standard.md), equations (11)–(14), with its phase-uniform interface in the complete standard theorem. No new standard determinant estimate is needed here.

Let the row of $T_N$ corresponding to the fixed particle be $t_N$. Define a real quotient congruence matrix by

\[
(V_N)_{i\alpha}=(T_N)_{i\alpha}-(t_N)_\alpha,
\qquad 1\le i<N.
\tag{8}
\]

Because $L_N\mathbf1=0$,

\[
V_N^{\mathsf T}D_NV_N=\Lambda_N.
\]

Moreover $V_N^{\mathsf T}V_N=I+N t_N^{\mathsf T}t_N$, so

\[
\sigma_{\min}(V_N)=1,
\qquad \|V_N\|_2=\sqrt N,
\qquad |(V_N)_{i\alpha}|\le2\sqrt{2/N},
\qquad \|D_N\|_2\le CN.
\tag{9}
\]

Now take an explicitly integer matrix

\[
t_N^{\mathrm{sc}}=N^4,
\qquad
\boxed{M_N=\operatorname{round}(t_N^{\mathrm{sc}}V_N),}
\qquad m_N=|\det M_N|.
\tag{10}
\]

Rounding means nearest integer, with a fixed tie rule. This is an explicit algebraic construction from the real Fourier basis, not a numerical search. With $E_N=M_N-t_N^{\mathrm{sc}}V_N$, one has $\|E_N\|_2\le N/2$. Thus $M_N$ is invertible and

\[
\log m_N=O(N\log N),\qquad
\max_{ij}|(M_N)_{ij}|=O(N^{7/2}),\qquad
\max_i\sum_j|(M_N)_{ij}|=O(N^{9/2}).
\tag{11}
\]

Its transformed Jacobian is

\[
\mathscr D_N=M_N^{\mathsf T}D_NM_N
=(t_N^{\mathrm{sc}})^2\Lambda_N+\mathscr E_N.
\]

The row-sum error obeys

\[
\max_i\sum_j|\mathscr E_{N,ij}|
\le C\bigl(t_N^{\mathrm{sc}}N^3+N^{7/2}\bigr).
\tag{12}
\]

Indeed expand the congruence into its two linear-error terms and quadratic-error term, use (9), and bound the row $\ell^1$ norm by $\sqrt N$ times the operator norm. Comparing (12) with $(t_N^{\mathrm{sc}})^2|\lambda_i|\ge cN^9$ proves, for every sufficiently large $N$,

\[
\boxed{
|\mathscr D_{N,ii}|-\sum_{j\ne i}|\mathscr D_{N,ij}|
\ge c_1N^9>0.}
\tag{13}
\]

This strict diagonal dominance is the actual local contour admissibility that was missing in the original quotient coordinates.

## The original torus is retained by the finite cover

Use the monomial map

\[
z_i=\prod_{j=1}^d w_j^{(M_N)_{ij}},\qquad 1\le i\le d.
\tag{14}
\]

On the unitary gauge torus it is a finite covering and pushes normalized Haar measure to normalized Haar measure. Equivalently, its real-torus covering degree and its logarithmic differential determinant cancel in the change-of-variables formula. Hence

\[
I_N=c_N\int_{\mathbb T^d}\mathcal W(\mathbf w^{M_N})\,d\mu_w.
\tag{15}
\]

This is the same original $SU(N)$ integral, with the same prefactor. No finite-cover multiplicity is appended to (15).

The shift $w_j\mapsto pw_j$ has exact multiplier

\[
Q_j(\mathbf w)=\prod_{i=1}^d
A_i(\mathbf w^{M_N})^{(M_N)_{ij}}.
\tag{16}
\]

Every $Q_j$ is invariant under all the new period shifts. Thus the complete period-and-face identity holds in these variables:

\[
I_N=c_N\sum_{S\subseteq[d]}
\kappa_S(1-\boldsymbol\kappa)_{S^c}
\int_{\mathcal C_S^M}
\frac{\mathcal W(\mathbf w^{M_N})}
{\prod_j(1-\kappa_jQ_j)}\,d\mu_w.
\tag{17}
\]

It is first an identity of ordinary small-twist integrals and then a common continued current identity. Every proper face is present. Besides $A_i=1$, the equations $Q_j=1$ permit other finite character targets for the $A_i$; those extra sectors remain in the complement.

The large skew cell has physical descendants. They are retained explicitly. Put

\[
K_N=2+2\max_{i,j}\sum_k|(M_N)_{ik}-(M_N)_{jk}|,
\qquad (M_N)_{Nk}:=0.
\tag{18}
\]

Then $K_N=O(N^{9/2})$ bounds all pair radial exponents in the new cell. A finite common physical denominator is, for example,

\[
E_N^{\mathrm{phys}}(\mathbf z)=
\prod_{i<j}\prod_{h=0}^{K_N+1}
\prod_{b\in\{x,u\}}
\left[(1-bp^h z_i/z_j)(1-bp^h z_j/z_i)\right]^{m_b(h+1)},
\quad m_x=1,\ m_u=2.
\tag{19}
\]

It cancels every physical gamma pole in the finite skew band; the vector pair has no pole. Write each $Q_j=B_j^M/C_j^M$ using unreduced products of the old theta numerators and denominators, with negative integer powers put into the opposite product. Then

\[
\frac{\mathcal W(\mathbf w^{M_N})}
{\prod_j(1-\kappa_jQ_j)}
=\frac{P_M(\mathbf w)}
{E_N^{\mathrm{phys}}(\mathbf w^{M_N})
\prod_j(C_j^M-\kappa_jB_j^M)},
\]
\[
P_M=\mathcal W(\mathbf w^{M_N})
E_N^{\mathrm{phys}}(\mathbf w^{M_N})\prod_j C_j^M.
\tag{20}
\]

The numerator is holomorphic on the cell. Formula (20) leaves the physical denominator visible; it does not impose the disproved integer-product pole hypothesis. Its unreduced factors retain every contact intersection and wheel. Nothing in the local construction requires estimating or deleting them.

## All lifts and an explicit pole-free seam displacement

On the complex elliptic torus, (14) has degree $m_N^2$. Consequently (3) has exactly $m_N^2$ lifts in a new period cell. In additive coordinates $w_j=e^{2\pi i\omega_j}$, they have

\[
\omega=M_N^{-1}(b\tau+k+\ell\tau),
\qquad b_i=i/N,\quad k,\ell\in\mathbb Z^d.
\tag{21}
\]

Modulo periods, their real lattice coefficients belong to $m_N^{-1}\mathbb Z$ and their $\tau$-coefficients belong to $(Nm_N)^{-1}\mathbb Z$.

Move the base $w$-torus slightly before introducing auxiliary denominators:

\[
\boxed{\mathcal A^M_N=(p^{\sigma_N}\mathbb T)^d,
\qquad \sigma_N=\frac1{2Nm_N}.}
\tag{22}
\]

The image in the original $z$ variables has pair radial displacement at most $2\sigma_N\|M_N\|_\infty$, which is much smaller than $1/(4Q_N)$. At (1), the scalar radial fraction is $1/Q_N$, and the repeated-flavor fraction is $1-1/(2Q_N)$. Thus this entire physical gauge homotopy crosses no physical pole. It preserves (15) exactly. Every integer-period translated corner remains separated for the same reason.

Now the new annular fillings have $\tau$-coordinate between $\sigma_N$ and $1+\sigma_N$. Every lift in (21) is at least $1/(2Nm_N)$ from both radial seams. Choose a common local radius in logarithmic coordinates satisfying

\[
\boxed{
r_N=\min\left\{\frac{c_2}{Nm_N},\ Q_N^{-3}N^{-20}\right\},}
\tag{23}
\]

where $c_2>0$ is a sufficiently small fixed geometric constant. For each lift $\widehat{\mathbf w}_\nu$, let

\[
D_\nu=\prod_{j=1}^d
\{\,|\log(w_j/\widehat w_{\nu,j})|<r_N\,\}.
\tag{24}
\]

Their closures lie in the actual annular fillings. In a given coordinate, two projected disks are either identical or disjoint: the grid in (21) and the first bound in (23) ensure this. Split each annular two-chain into those coordinate disks and its exact exterior. Expanding the product of their boundary sums gives every selected $\partial D_\nu$ with coefficient $+1$. All unused mixed products and exterior pieces are retained as a single exact remainder. Thus

\[
\mathcal C_{[d]}^M
=\sum_{\nu=1}^{m_N^2}\partial D_\nu
+\mathcal C_{\mathrm{ext}}^M
\tag{25}
\]

is a literal original-filling refinement. The logarithm of the selected lift count is $O(N\log N)$. No bound on the norm of the full unselected refinement is inferred from this count.

## Admissibility of each physical endpoint cell

At every lift, the target Jacobian in logarithmic $w$ coordinates is exactly $\mathscr D_N$ from (12). The complete gamma numerator has the same value at every lift: period changes multiply it by integer powers of the $A_i$, which equal one at (3).

The standard flavor clearance is $c/(Q_NN)$ in the original elliptic coordinates. The polynomial size of $M_N$ and the second bound in (23) keep every $D_\nu$ inside a regular physical chart. Logarithmic derivative bounds from the complete theta products give, uniformly over lifts,

\[
1-Q_i(\widehat{\mathbf w}_\nu e^{\zeta})
=-\sum_j\mathscr D_{N,ij}\zeta_j
+O(Q_N^2N^{18}\|\zeta\|_\infty^2).
\tag{26}
\]

For example the second derivatives of $\log A_i$ cost at most $CQ_N^2N^3$ in original sup norm, the two $M_N$ coordinate factors and one target factor cost at most $CN^{27/2}$, and the exponential from $\log Q_i$ adds at most $CN^{18}$. Equation (23) makes the remainder negligible compared with $c_1N^9r_N$.

It follows from (13) that on every matching face,

\[
|\zeta_i|=r_N,\quad |\zeta_j|\le r_N\ (j\ne i),
\]
\[
\left|(1-Q_i)+\mathscr D_{N,ii}\zeta_i\right|
<|\mathscr D_{N,ii}\zeta_i|.
\tag{27}
\]

This gives an elementary iterated Cauchy proof of the cell incidence. On the first coordinate circle only the first denominator can have a pole in its interior; the other denominators stay nonzero because their own matching coordinates remain on their boundary circles. Rouché's theorem gives one first-coordinate root. Substitute that root and repeat. The same face inequalities apply because every already-solved coordinate remains inside its disk. There is exactly one complete root, and the successive Jacobian factors multiply to $\det(-\mathscr D_N)$.

Thus the positive product boundary, with its coefficient already fixed by (25), gives

\[
\boxed{
\int_{\partial D_\nu}
\frac{\mathcal W(\mathbf w^{M_N})}
{\prod_j(1-Q_j)}\,d\mu_w
=\frac{\mathcal W(\mathbf z^{\mathrm b})}
{\det(-\mathscr D_N)}.}
\tag{28}
\]

This is an assigned coefficient $+1$, not the declaration of a positive local orientation for an inserted Bethe-coordinate bubble. The product cell is an actual refinement component of the covered original annular current.

Since

\[
\det(-\mathscr D_N)=(\det M_N)^2\det(-D_N),
\]

the complete lift sum has its original single-label normalization:

\[
\boxed{
c_N\sum_{\nu=1}^{m_N^2}
\int_{\partial D_\nu}\Psi^M_{\mathbf1}
=c_N\frac{\mathcal W(\mathbf z^{\mathrm b})}{\det(-D_N)}
=b_N.}
\tag{29}
\]

The finite-cover multiplicity cancels exactly. All other ordered basic labels remain in $\mathcal C_{\mathrm{ext}}^M$; the chosen matrix is not asserted to diagonalize all their Jacobians simultaneously.

## Complete target transport forces a cap of the same pressure

Define the selected raw cell family

\[
J_{\mathrm b}^M(\boldsymbol\kappa)
=\sum_{\nu=1}^{m_N^2}
\int_{\partial D_\nu}\Psi^M_{\boldsymbol\kappa}.
\tag{30}
\]

For sufficiently small twists every denominator is a holomorphic unit on each entire cell, and $\mathcal W$ is regular there. Therefore

\[
\boxed{J_{\mathrm b}^M=0\quad\text{as an analytic germ at }\boldsymbol\kappa=0.}
\tag{31}
\]

Its complete transported current is consequently zero. The difference from the nonzero raw endpoint (29) is an actual target-crossing cap belonging to these assigned cells.

The transport can be kept in the same regular neighborhoods. On a sufficiently large fixed multiple of each small cell, $Q_j=1+O(N^9r_N)$ and the map $G_j=\log Q_j$ is biholomorphic, by the same derivative dominance estimate. First move every twist from zero to $\kappa^{\mathrm{out}}=1-\varepsilon_N$, with $\varepsilon_N$ larger than four times the supremum of $|Q_j-1|$ on the original small cells and still $O(N^9r_N)$. Every denominator remains a unit on those small cells. The enlarged regular chart is chosen afterwards with a sufficiently large fixed multiplier: its $G$-image contains the target polydisk of radius $2\varepsilon_N$, since the inverse row-sum bound is $O(N^{-9})$. Then use the local target coordinates

\[
\eta_j=-\log\kappa_j,\qquad
1-\kappa_jQ_j=1-e^{G_j-\eta_j}.
\tag{32}
\]

Move the targets in a fixed generic order to zero and retain every crossed normal tube and partial-face joining chain. In the $G$ chart these are ordinary Cauchy transports of coordinate divisors $G_j=\eta_j$, multiplied by the exact holomorphic unit $(G_j-\eta_j)/(1-e^{G_j-\eta_j})$. Pulling them back defines genuine local caps in the physical regular chart. If crossings coincide, their full iterated tube is retained. No physical contact or other Bethe root lies in these neighborhoods.

Let $\mathcal K_N$ be the complete cap value with the original normalization and the full-face weight continued to the endpoint. Equations (29)–(31) prove its exact signed value:

\[
\boxed{b_N+\mathcal K_N=0,
\qquad \mathcal K_N=-b_N.}
\tag{33}
\]

It follows through every sufficiently large integer rank that

\[
\boxed{
\lim_{N\to\infty}N^{-2}\log|\mathcal K_N|=P_0>0.0270078920178706.}
\tag{34}
\]

This is an evaluated exponential cancellation after the actual cell integrals, retaining the full source. The cap is not made small by the basic pole clearance or by the well-conditioned local normal map. Its value is also independent of the small local radii: shrinking a regular cell changes neither its endpoint residue nor its complete zero germ.

## Complete exterior and the remaining question

Substitute (25) into the full-face term of (17), leaving every other face unchanged. Let $\mathcal R_N$ denote the complete continued contribution of $\mathcal C_{\mathrm{ext}}^M$ together with all proper faces and all their own transport terms. Then the exact assigned decomposition is

\[
\boxed{I_N=b_N+\mathcal K_N+\mathcal R_N,
\qquad b_N+\mathcal K_N=0.}
\tag{35}
\]

The exterior retains every other basic labeling, ordinary nonbasic root, extra finite-character target introduced by the integer cover, continuous and common-zero component, physical scalar/flavor descendant, wheel current, and subdivision seam not belonging to the selected regular cells. The explicit physical denominator (19) ensures none was omitted by a pole-absorption shortcut. The initial displacement (22) was a pole-free deformation of the physical numerator; if individual auxiliary face currents are later compared with unshifted ones, their comparison caps must also remain.

The raw selected product-cell coefficient is therefore genuinely $+1$, but it comes with the nonzero cap (33). This does not establish a cap-free global coefficient for the basic root in a completed all-Bethe decomposition. It establishes a legal all-rank original-current realization in which one ordered basic amplitude has an exactly evaluated compensating current of the same rate.

No rate is assigned to the complete signed exterior $\mathcal R_N$, or to the full complement $\mathcal K_N+\mathcal R_N$ of the raw basic residue. Equation (35) does not prove a lower bound for $I_N$. The independent fourth-charge coefficient extraction is not performed on this equal-nome supporting specialization.
