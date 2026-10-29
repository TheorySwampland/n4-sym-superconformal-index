# Soft spectrum at the perturbed torsion centre

Date: 2026-10-28. Thirteenth analytic batch. Status: a new parameter-family extension and quantitative persistence estimate, awaiting independent review. The hard-spectrum theorem from the twelfth batch is an input, not re-reviewed here. No numerical scan was used.

The minimal-cover spectrum theorem applies unchanged at the legal rational centre $\alpha_* =\alpha_0+1/Q$. Its hypotheses depend on the flavour torsion order and its surviving $Q$-primary component, not on the old horizontal numerator. A much smaller common real perturbation then preserves the entire hard spectrum. This supplies the exact input used by the separate [simultaneous regulator-selection theorem](soft-regulator-selection.md).

## Rational centre

Keep the original base torus and regulator

\[
L=\log4,\qquad \log^2N\le Q\le2\log^2N,
\qquad Q>53\text{ prime},\quad Q\nmid N,
\]
\[
\delta=\frac{2L}{2Q-1},\qquad
\tau=-\frac5{24}+\frac{iQ\delta}{2\pi},\qquad
\alpha_0=-\frac{17}{36}+\frac{i\delta}{4\pi}.
\]

The new centre is exactly

\[
\boxed{
\alpha_* =\alpha_0+\frac1Q
=\frac{-68Q+159}{144Q}+\frac{\tau}{2Q},
\qquad T=144Q.}
\tag{1}
\]

Its order on the original torus is exactly $T$. Indeed the integer $-68Q+159$ is odd and nonzero modulo three, and it is coprime to $Q$ for $Q>53$. Hence it is coprime to $144Q$. The $Q$-primary part of (1) remains nonzero after quotienting by every subgroup $H$ of order $N$, because $Q\nmid N$.

The quotient image therefore has an order $d$ with

\[
Q\mid d\mid T,\qquad T/d\le144.
\tag{2}
\]

The actual base nome, every quotient lattice, its reduced height $Y_H$, and all character grids remain unchanged by this horizontal flavour shift.

## Exact hard theorem at this centre

The [compact and transition proof](compact-bethe-symbol.md) uses the following flavour inputs only:

* $T\alpha\in\mathbb Z+\tau\mathbb Z$, which places the character phases in $\mu_T$.
* The quotient order $d$ divides $T$ and is at least five.
* The actual multiplier has the balanced four-term Kronecker combination, with pole residue $-(y-1)^3(y+1)/y^2$.

All three statements hold at (1). The exact phase-sector covariance, minimal cover of degree $d$, total zero degree at most $T$, and pole-residue lower anchor therefore hold with the same constants. No old numerical value of the reduced flavour coordinate is used in those steps.

Consequently every reduced quotient height has an intrinsic inversion-invariant set $S_H$ with $|S_H|\le T$, outside which

\[
\boxed{
|\Lambda_{H,\chi}(\alpha_*)|
\ge c\sqrt{NY_H}\,
\exp[-C\{T^2Y_H+T\log(NTY_H+e)\}].}
\tag{3}
\]

Every constant is independent of $N,Q,H$. These are the actual eigenvalues with the original multiplicative derivative normalization, and every character is retained.

Set

\[
Y_* =576Q\log(N+e),\qquad
E_N=C\{T^2Y_*+T\log(NTY_*+e)\}.
\tag{4}
\]

For every transition label $Y_H\le Y_*$, (3) has the common exponent $E_N=O(Q^3\log N)=O(\log^7N)$ and at most $T$ exceptions.

## Common analytic persistence radius

As a function of the physical flavour, every nontrivial eigenvalue has possible simple poles in $[2]^{-1}H\subset E_\tau[2N]$. The centre (1) is not one of those poles, and elementary torsion clearance on the fixed original torus gives

\[
\operatorname{dist}(\alpha_*,[2]^{-1}H)\ge c/(NT).
\tag{5}
\]

On a disk of a sufficiently small fixed fraction of this radius, the exact four-term theta derivative yields

\[
|\Lambda_{H,\chi}|\le CN^2T,\qquad
|\partial_\alpha\Lambda_{H,\chi}|\le CN^3T^2.
\tag{6}
\]

The factor $N$ counts the full group sum. A single theta logarithmic derivative costs the inverse pole distance; its flavour derivative costs the inverse distance squared. These deliberately coarse polynomial bounds suffice.

Choose

\[
\boxed{r_N=cN^{-4}T^{-2}e^{-2E_N}.}
\tag{7}
\]

For $c$ small enough, $|\alpha-\alpha_*|\le12r_N$ lies within (5), and

\[
12r_N\sup|\partial_\alpha\Lambda_{H,\chi}|
\le\tfrac12c_1\sqrt N\,e^{-E_N}.
\]

Thus every transition hard mode has

\[
\boxed{
|\Lambda_{H,\chi}(\alpha)|
\ge\tfrac12|\Lambda_{H,\chi}(\alpha_*)|
\quad\text{for }\chi\notin S_H\cup\{1\},
\quad |\alpha-\alpha_*|\le12r_N.}
\tag{8}
\]

This is one radius for all transition labels and all of their actual hard characters. The set $S_H$ is fixed at the torsion centre; the final shifted point need not have a small torsion order. The complete hard inverse cost throughout the disk is $O(NE_N)$.

## Retained soft cost and completed standard scope

The [selection companion](soft-regulator-selection.md) proves a uniform flavour pole anchor for every retained eigenvalue, a zero degree at most $4N$, and the lower bound

\[
\operatorname{dist}(\alpha,Z_{H,\chi})\ge\eta
\quad\Longrightarrow\quad
\log|\Lambda_{H,\chi}(\alpha)|\ge-CN\log[(N+e)/\eta].
\tag{9}
\]

Across at most $N(1+\log N)$ standard labels and at most $T$ retained modes per transition label, the total zero degree is at most $4N^2T(1+\log N)$. A common real point in $[r_N/2,r_N]$ can therefore avoid their disks of radius $r_N/\operatorname{poly}(N,T)$ while retaining (8). For each transition label, multiplying only its at most $T$ soft factors gives the quantitative cost

\[
\boxed{
-\log|\mathscr D_H(\alpha_*+t_N)|
\le CNT\{E_N+\log(NT+e)\}
=O(NQ^4\log N)=O(N\log^9N).}
\tag{10}
\]

The separate deep-cusp determinant anchor can be preserved on the same interval by an anchored analytic estimate on a disk proportional to $r_N$. Its cost is $O((A_N+N\log N)\log N)$; the logarithm of $r_N^{-1}$ is scaled out of that estimate. With the proved centre anchor $A_N=O(N^2/Q+N\log(NQ))$, this is subquadratic. The complete simultaneous choice and the full physical numerator transport are assembled in [the regulator theorem](../work/soft-regulator-pressure.md).

Equations (1)–(8) are the compatibility statement needed by that theorem. Equation (10) is the resulting actual soft-product bound, using the anchored zero selection (9). Nothing here asserts a bound at the old unshifted rational point, or at every point of the small interval.

The selected phase controls the complete isolated standard determinant. It does not identify the original-cycle incidence or estimate a continuous coupled residue component. Those remain separate from both the determinant selection and the nonlinear obstructions in [the coupled-soft note](../work/coupled-soft-pressure.md).
