# Mixed external wall

Date: 2026-10-20. The complete first-layer mixed external interaction has three light factors after the external node-vector quotient is canceled: the residual factor at the product content $tu$, and two outgoing scalar factors at $t^{-1}$ and $u^{-1}$. Their exact normal ordering places the physical external line between the first wall and the other two. Consequently, translating positive and negative marks in opposite normal directions does not by itself construct a fixed-width source: the translation crosses genuine external scalar currents. This identifies an additional physical interface beyond the same-oriented Cauchy graph theorem. The deduction awaits independent review.

The conventions and exact vector quotient are from [double-scalar-mixed-node.md](double-scalar-mixed-node.md). The core pinch at the product wall requires its continued signed core; its explicit local square-capture formula is in [double-scalar-mixed-square-capture.md](double-scalar-mixed-square-capture.md). The pointwise algebra below does not by itself assign a residue to that continued functional.

## Full first-layer list

Set
$$
s=\sqrt{\sigma\tau},\qquad b=\sqrt{\sigma/\tau},\qquad
\omega=\frac i2(b+b^{-1}),\qquad
\lambda_t=\frac{i\Delta_t}s,\qquad
\lambda_u=\frac{i\Delta_u}s.
\tag{1}
$$

Take one positive external representative $X^+$ near $1/3$ and one negative representative $X^-$ near $-1/3$, measured from the same real core mean. Retain the difference
$$
D=X^+-X^-
$$
near $2/3$ before choosing each chiral's integer branch. Put
$$
d=\frac{iD}s=a^+-a^-,
\qquad
y=d-\lambda_t-\lambda_u,
\qquad
\kappa_t=2\lambda_t+\lambda_u-\frac is,
\qquad
\kappa_u=\lambda_t+2\lambda_u-\frac is.
\tag{2}
$$

All three forward chiral arguments $\Delta_v+D$ are near one. Removing precisely that integer period gives
$$
\begin{aligned}
\frac{i(\Delta_t+D-1)}s&=y+\kappa_t,\\
\frac{i(\Delta_u+D-1)}s&=y+\kappa_u,\\
\frac{i(\Delta_3+D-1)}s&=y+2\omega,
\end{aligned}
\tag{3}
$$
where $\Delta_3=1+\sigma+\tau-\Delta_t-\Delta_u$. On a fixed phase neighborhood, all three reverse arguments $\Delta_v-D$ remain in heavy sectors near $-1/3$ modulo one. Their modular polynomials and analytic remainders, the vector residual, and the regular source must be retained in the common amplitude.

Thus the complete retained first-layer light product for this mixed pair, before the node-vector division, is
$$
\Psi_b(y+\kappa_t)\Psi_b(y+\kappa_u)\Psi_b(y+2\omega).
\tag{4}
$$
In particular, keeping only the last factor does not describe the complete physical mixed external interaction.

The external vector quotient from the two Cauchy–Vandermonde identities is exactly $v_b(d)/v_b(y)$, where
$$
v_b(z)=4\sinh(\pi bz)\sinh(\pi z/b).
$$
The difference equation gives
$$
\frac{\Psi_b(y+2\omega)}{v_b(y)}
=e^{-\pi(b+b^{-1})y}\Psi_b(y).
\tag{5}
$$
Combining (4)–(5), the complete first-layer mixed multiplier after that division is
$$
\boxed{
v_b(d)e^{-\pi(b+b^{-1})y}
\Psi_b(y)\Psi_b(y+\kappa_t)\Psi_b(y+\kappa_u).
}
\tag{6}
$$

Equation (6) is multiplied by both raw Cauchy determinants and by every remaining physical factor. The elementary half-monomials of mixed-node (7), the original quadratic source, and the exact real core trace are unchanged. For $p$ positive and $q$ negative roots, the product of (6) over the $pq$ mixed pairs is the corresponding identity; it is not permission to estimate those $pq$ factors separately.

## Divisor dictionary

The three first-layer poles in (6) have the following exact physical meanings.

| Scaled divisor | Additive external difference | Multiplicative ratio |
| --- | --- | --- |
| $y=0$ | $D=\Delta_t+\Delta_u$ | $e^{2\pi iD}=tu$ |
| $y=-\kappa_t$ | $D=1-\Delta_t$ | $e^{2\pi iD}=t^{-1}$ |
| $y=-\kappa_u$ | $D=1-\Delta_u$ | $e^{2\pi iD}=u^{-1}$ |

The last two rows are ordinary physical pair poles. At generic scalars, the rational scalar kernel has a nonzero simple residue at $z=t^{-1}$ or $z=u^{-1}$; the rest of the integrand is regular and nonzero for generic remaining coordinates and holomorphic source. They therefore cannot be omitted from an external contour translation.

The product divisor is different. In the original pointwise mixed pair, $\Psi_b(y+2\omega)$ has a simple zero there. The two raw Cauchy determinants each vanish at their coincident node pair when the core variables avoid those nodes. The apparently singular multiplier $\Psi_b(y)$ in (6) is therefore canceled pointwise by the determinant zeros. This pointwise cancellation does not settle the continued core integral: its opposite-side poles can pinch the core cycle and create captured core strata. The local calculation in mixed-square-capture.md gives a double capture at the two intermediate roots, with composite divisors $tu,t^2,u^2$ retained together and an inherited signed core of rank two less. Thus pointwise cancellation cannot justify deforming the integrated external source through $y=0$ without its capture current.

At equal electric phases,
$$
\kappa_t=\kappa_u=\frac{i(3\Delta_t-1)}s.
\tag{7}
$$
On the diagonal physical family used in the compact boundary calculation, the zero-regulator tangential displacement of the two outgoing walls from $y=0$ is
$$
\frac{1-3\operatorname{Re}\Delta_t}{|s|},
$$
which is of order one in scaled coordinates. This is the return displacement, not a regulator-scale separation. A wide light-selection interval can contain both that site and the product site even as the radial regulators vanish.

## Exact normal ordering

Write
$$
s=i|s|e^{i\theta},\qquad
\ell_\theta(z)=\operatorname{Im}(e^{i\theta}z),\qquad
\epsilon_v=\frac{\delta_v}{2\pi|s|}>0,
\quad \delta_v=\log|v|,
\tag{8}
$$
and keep the external representatives real. Then
$$
\ell_\theta(\lambda_v)=-\epsilon_v,\qquad
\ell_\theta(d)=0.
$$
Consequently,
$$
\begin{aligned}
\ell_\theta(y)&=\epsilon_t+\epsilon_u,\\
\ell_\theta(\kappa_t)&=-(2\epsilon_t+\epsilon_u),\\
\ell_\theta(\kappa_u)&=-(\epsilon_t+2\epsilon_u).
\end{aligned}
\tag{9}
$$

The first poles of the three factors in (6) therefore lie at normals
$$
0,\qquad 2\epsilon_t+\epsilon_u,\qquad
\epsilon_t+2\epsilon_u,
\tag{10}
$$
whereas the physical external line has normal $\epsilon_t+\epsilon_u$. Its normal gaps to the two genuine outgoing walls are only $\epsilon_t$ and $\epsilon_u$. Nonzero nome layers retain their fixed normal margins on the smaller-than-nome tube.

The same orientation issue is visible in the core factors. On the real core line, positive marks give $\lambda_v+x-a^+$ and negative marks give $\lambda_v+a^--x$. Their first core poles lie respectively above and below that line. Moving $a^+$ upward and $a^-$ downward would improve both core pole gaps while increasing the normal of $y$.

If the mixed external tangential domain contains the sites $-\kappa_t$ or $-\kappa_u$, any sufficiently large straight version of that opposite-mark translation crosses the corresponding outgoing external wall in (10). The resulting residue is an external root merger, retained with its full source. A uniform normal translation in the other direction encounters the product site and requires the continued-core capture analysis just discussed. The algebraic vector cancellation does not supply either current identity.

These statements concern exact wall locations and an indicated homotopy, not every possible multidimensional deformation. A different contour construction could use tangential detours, grouped residues, or a closed sector-chain identity. It must specify those operations and their boundary contributions.

## Consequence

The cancellation of within-orientation external Vandermondes is exact. In the mixed sector the third chiral reduces the first double mixed-node divisor to the residual factor in (6), but it leaves the two physical outgoing walls and the possible product-wall core capture. The mixed source therefore cannot be declared holomorphic on a fixed temperature-scale tube merely from the external vector identity.

This is not a contradiction of the free-auxiliary fixed-gap theorem: [double-scalar-fixed-gap-core.md](double-scalar-fixed-gap-core.md) translates all free auxiliaries by one common radius and retains their complete mutual scalar kernel separately. It explicitly leaves captured strata unresolved. Nor does this argument invalidate the same-oriented graph estimate, whose common prescription and holomorphic amplitude are hypotheses. The present calculation identifies why those hypotheses require additional physical work in the mixed sector.

The original core mean and trace remain the real ones throughout (1)–(10). No complex external coordinate has been inserted into their Fourier constraint. A captured-core formula must still retain its own fixed-FI phases and may only use a real affine trace after the prescribed boundary limit or a separately justified contour reconstruction.
