# Original Bethe incidence and an evaluated compensating cap

Date: 2026-10-28. Fourteenth analytic batch. Status: an explicit global standard-plus-complement current, an assigned basic-cell cap with evaluated positive pressure, and a pole-free compensated trace bridge. The full signed complementary current remains unresolved. New derivations await independent review.

The original index now has a geometrically constructed decomposition with the complete standard residue sum appearing with unit coefficients in a specified Leray-level representative. Every nonstandard or excess component, annular side, deleted corner, proper face, and transport seam is explicit in its complement. The underlying oriented-component coefficient norm is $\exp(O(N\log N))$; its amplitude is not bounded by that count.

A separate finite-cover construction evaluates an actual original basic-cell transport. Its raw endpoint has value $b_N=\mathcal B_N/(N-1)!$, while its complete assigned cap is exactly $-b_N$. Both have the positive basic rate $P_0$. This does not cancel the full original basic contribution: every other label and the complete exterior remain.

Finally, a dual theta section gives a scalar ordinary-fiber trace without introducing new poles. Its entire physical period is exponentially close to the original index, with all standard branches genuinely confined. Centered averaging of that complete period recovers the original index and each standard amplitude exactly.

## One global original-cycle decomposition

The [global-chain construction](../tmp/global-bethe-incidence-chain.md) retains the original primitive one-period filling. Since the supporting nome has $p^{24}>0$, its circles lift to real-algebraic ovals on a fixed degree-twenty-four cover. Only the single original band is used; there is no sum over all cover sheets.

A pole-free initial displacement of size
\[
\eta_N=\frac{-\log|p|}{100Q_NN}
\]
places every standard representative strictly inside the filling. Let $B=\prod_{i=1}^{d}B_i$, $d=N-1$, and choose fixed-format boundary functions $g_i<0$ inside each band and $g_i=0$ on both boundary ovals. Retain the full cleared form
\[
\Psi_{\boldsymbol\kappa}
=\frac{\mathcal P}{F_1\cdots F_d}\,d\mu,\qquad
F_i=C_i-\kappa_iB_i^{\rm BA},\qquad
\mathcal P=\mathcal W\prod_iC_i.
\]
The physical-pole clearing, including intersections, is unchanged.

For generic positive levels $\varepsilon_i$, put $q_i=\|F_i\|^2$ and define the actual chain
\[
\boxed{
\mathcal H=
\{(z,t)\in B\times[0,1]:
g_i\le0,\ q_i-\varepsilon_i^2\ge0,\
(1-t)g_i+t(q_i-\varepsilon_i^2)=0\ \forall i\}.}
\tag{1}
\]
It avoids every $F_i=0$. Its boundary consists of the truncated original corner $K$, the full Leray level $T=\{q_i=\varepsilon_i^2\}$, and the entire side current $S$. Retain also the deleted corner $D=C-K$. Stokes' theorem gives the exact current identity
\[
\boxed{\int_C\Psi=\int_T\Psi+\int_S\Psi+\int_D\Psi.}
\tag{2}
\]
No side sheet or regular seam is omitted.

The same ordered coorientation at both ends gives every simple local component of $T$ the canonical coefficient $+1$. This applies to the specified level chain, not to an expansion obtained after discarding its sides. A small common complex twist polydisk keeps every standard branch inside its own complete level component. Holomorphic mean value then gives exactly
\[
\int_{\mathbb D_r^d}
\left(\prod_i\kappa_i\right)R_\sigma(\boldsymbol\kappa)\,d\nu_r
=R_\sigma(\mathbf1)
\]
for each standard labeling, with all quotient, Weyl, center, and $SU(N)$ factors restored.

Consequently
\[
\boxed{I_N=\sum_H\mathcal B_H+\mathfrak R_N.}
\tag{3}
\]
Here $\mathfrak R_N$ is the explicit averaged sum of the nonstandard/excess part of $T$, the full $S$ and $D$, every original proper-face current, and the initial transport interfaces. Its complete formula is equation (23) of the helper. It is constructed from actual chains, not defined only by subtracting a desired residue.

The chain uses $O(N)$ real curve coordinates, polynomially many conditions of polynomial degree, and coefficients already equal to $\pm1$. A uniform semialgebraic component bound therefore gives $\exp(O(N\log N))$ oriented pieces. This is not a simplicial mass or an amplitude estimate. Conservative auxiliary scales $r_N=e^{-N^3}$ and $\varepsilon_i\asymp e^{-N^4}$ make the standard extraction concrete but can make absolute current bounds superquadratic.

## An assigned basic cap has the basic pressure

The independent [basic-cell construction](../tmp/basic-cycle-localization.md) shows why the complement in (3) cannot be assumed small component by component.

At one ordered basic grid, the full logarithmic Jacobian is symmetric circulant. Its real sine/cosine basis gives a real quotient congruence $V_N$ with
\[
V_N^{\mathsf T}D_NV_N=\operatorname{diag}(\lambda_j),
\qquad cN\le|\lambda_j|\le CN.
\]
Use the explicit integer matrix
\[
\boxed{M_N=\operatorname{round}(N^4V_N),\qquad m_N=|\det M_N|.}
\tag{4}
\]
Its determinant has logarithm $O(N\log N)$, and the actual transformed Jacobian $M_N^{\mathsf T}D_NM_N$ is strictly diagonally dominant.

The monomial cover $z_i=\prod_jw_j^{M_{ij}}$ pushes normalized Haar measure to the original Haar measure. Thus the original index is unchanged, with its original prefactor. Its period multipliers are
\[
Q_j=\prod_iA_i^{M_{ij}},
\]
and the full period-and-proper-face identity remains exact. The polynomial-width skew band has physical descendants; the helper retains an explicit finite common denominator for all of them rather than applying the disproved monomial pole hypothesis.

There are $m_N^2$ elliptic lifts of the chosen ordered basic configuration. An explicit pole-free seam displacement puts them inside the covered annuli. Literal product-cell refinement assigns each selected cell coefficient $+1$. Matching-face diagonal dominance proves its raw endpoint value by iterated Cauchy integration. The $m_N^2$ lift count cancels the $(\det M_N)^2$ Jacobian factor, yielding
\[
\boxed{b_N=\mathcal B_N/(N-1)!.}
\tag{5}
\]
The chosen matrix is not asserted to diagonalize all Weyl labelings; those remain in the exterior.

At small auxiliary twist every selected cell has zero integral, because its complete physical source and denominators are holomorphic there. Its common continuation therefore has value zero. The local logarithmic target map is biholomorphic on a larger regular chart, so its target transport can be performed explicitly with every crossing tube and partial-face joining chain retained. If $\mathcal K_N$ is that whole cap,
\[
\boxed{\mathcal K_N=-b_N,\qquad
\lim_NN^{-2}\log|\mathcal K_N|=P_0>0.0270078920178706.}
\tag{6}
\]
This is an evaluated original-cover current, not an inserted Bethe-coordinate bubble.

The exact decomposition in this cover is
\[
\boxed{I_N=b_N+\mathcal K_N+\mathcal R_N^{\rm cover},
\qquad b_N+\mathcal K_N=0.}
\tag{7}
\]
Every other labeling, extra character target introduced by the cover, nonstandard or continuous piece, physical descendant, proper face, and seam remains in $\mathcal R_N^{\rm cover}$. Its signed rate is unknown. Equations (3) and (7) are different explicit representatives; their components are not silently identified.

## A pole-free dual-theta bridge

The [compensated-period calculation](../tmp/bethe-dual-theta-period.md) provides a scalar ordinary trace at a generic auxiliary target:
\[
S_{\boldsymbol\kappa}
=\prod_{i=1}^{d}\frac{\theta_p(z_i/\kappa_i)}{\theta_p(z_i)},
\qquad
\widetilde\Psi_{\boldsymbol\kappa}
=\frac{\mathcal W S_{\boldsymbol\kappa}}
{\prod_i(1-\kappa_iA_i)}\,d\mu.
\tag{8}
\]
At equal nomes,
\[
\frac1{\Gamma_e(z_i)\Gamma_e(z_i^{-1})}
=-z_i^{-1}\theta_p(z_i)^2.
\]
The original anchor-pair vector zero therefore cancels every apparent new denominator in (8), leaving one theta zero. After the original physical clearing, the modified numerator is holomorphic at all coordinate and physical intersections. There is no added theta-divisor current.

Since $T_iS=\kappa_iS$,
\[
\boxed{\prod_i(1-T_i)\widetilde\Psi_{\boldsymbol\kappa}
=\mathcal W S_{\boldsymbol\kappa}\,d\mu.}
\tag{9}
\]
The corresponding modified physical period $J_N(\boldsymbol\kappa)$ has a full-period representation without separate twist proper-face prefactors. On its ordinary target fiber $A_i=\kappa_i^{-1}$, the numerator and local residue are invariant under individual period lifts.

This does not make the full form globally periodic. Its exact descent defect is
\[
(T_i-1)\widetilde\Psi_{\boldsymbol\kappa}
=-\frac{\mathcal W S_{\boldsymbol\kappa}}
{\prod_{j\ne i}(1-\kappa_jA_j)}\,d\mu,
\tag{10}
\]
and its original side, base, and transport currents remain.

For $|\kappa_i-1|\le e^{-8N^2}$, the entire physical-period difference has
\[
\boxed{\limsup_NN^{-2}\log|J_N(\boldsymbol\kappa)-I_N|
\le16\log(4/3)-8<-3.}
\tag{11}
\]
The proof retains the complete scalar Cauchy determinant and every regular source mode. Uniformly bounding $S-1$ near $z_i=1$ would fail. Instead, in each subset term subtract row $N$ from the selected Cauchy rows and divide by $1-z_i$. The resulting row bound costs $(1-|x|)^{-2}$, so all extra costs are only $O(N\log N+N\log\delta_N^{-1})$.

The completed standard determinant estimate gives actual target-chart radii $e^{-o(N^2)}$. Every standard branch therefore stays inside its chart on this much smaller twist disk, and
\[
\widetilde{\mathcal B}_H(\boldsymbol\kappa)
=\mathcal B_H(\mathbf1)
[1+O(e^{-8N^2+o(N^2)})]
\]
uniformly. A generic target there has a finite simple ordinary fiber. Thus the compensated nonstandard-plus-boundary remainder differs from the original standard complement by an error of rate below $-3$, with no extra pole attachment. Its signed rate is still unevaluated.

## Exact compensated average of the original complement

The denominators $F_i$ and primitive band in (1) are unchanged by the compensation. Its holomorphic numerator therefore uses exactly the same $\mathcal H,K,T,S,D$ chains, with every original crossing retained. Choose a centered twist polydisk inside both the standard charts and the disk of (11), and let $\langle\cdot\rangle$ denote normalized product area average. The physical period and every tracked standard branch are holomorphic, so
\[
\boxed{\langle J_N\rangle=I_N,\qquad
\langle\widetilde{\mathcal B}_H\rangle=\mathcal B_H.}
\tag{12}
\]
Writing $c_N=\mathcal I_1^d/N!$, the exact averaged original decomposition is
\[
\boxed{
I_N=\sum_H\mathcal B_H+\widetilde{\mathfrak R}_N,\qquad
\widetilde{\mathfrak R}_N
=c_N\left\langle
\int_{T_{\rm rem}}\widetilde\Psi
+\int_S\widetilde\Psi+\int_D\widetilde\Psi
\right\rangle.}
\tag{13}
\]
There is no error term in (13). The geometric component coefficient norm remains $\exp(O(N\log N))$; no amplitude bound follows.

The original proper faces are retained by a coherent conversion identity. Let $\mathcal P_N^{\rm face}$ be their complete weighted sum in (3), let $k=\prod_i\kappa_i$, and put $\Phi=\widetilde\Psi-k\Psi$. The full original and compensated period identities give
\[
J_N-I_N=c_N\int_C\Phi-\mathcal P_N^{\rm face}.
\]
The averaged standard part of $\Phi$ is zero by mean value. Keeping its entire remaining chain gives
\[
\boxed{
c_N\left\langle
\int_{T_{\rm rem}}\Phi+\int_S\Phi+\int_D\Phi
\right\rangle
=\left\langle\mathcal P_N^{\rm face}\right\rangle.}
\tag{14}
\]
Thus $\widetilde{\mathfrak R}_N=\mathfrak R_N$ as coherently averaged values. Equation (14) records the full proper-face contribution; it does not make that current zero or identify individual components. All nonstandard/excess, physical/base, side, deleted-corner, and transport currents remain. The pointwise bridge (11) and the exact averaged identity (13) have different uses and are not conflated.

## Current boundary

The complete standard sum retains its known pressure $P_0$ on the common physical regulator. Equations (3) and (13) supply actual unit-standard-part representatives and their full geometric complements, with exact conversion (14). Equation (6) proves that a required cap in another legitimate original representative can itself have rate $P_0$ and cancel an assigned basic amplitude exactly.

The unresolved issue is the coherent value of the entire complement, not the standard determinant, a missing local Jacobian normalization, or an assumed harmless cap. The global coefficient bound does not bound amplitudes, and the compensated scalar trace does not remove its descent defect. The construction remains on the equal-nome supporting family; no independent fourth-charge extraction or universal entropy conclusion follows.
