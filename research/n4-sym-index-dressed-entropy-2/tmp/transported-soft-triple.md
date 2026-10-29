# A confined transported soft triple

Date: 2026-10-28. Thirteenth analytic batch. Status: an exact bound for a specified complete two-equation target fiber, including its continuous-limit caps. The physical order-three factor and parity are supplied by [the coupled parity calculation](coupled-order-three-parity.md). The theorem requires that these are the only actual soft modes of the local full system. No original global incidence coefficient is assigned.

The target is moved along a specified symmetry-compatible line. Every root in the complete fiber remains inside a fixed chart, and its entire residue group has a bound independent of a small standard eigenvalue. This is different from averaging targets whose roots can leave a fixed spatial cell.

## Exact two-equation model

After eliminating all hard equations, suppose the actual remaining logarithmic equations factor as
\[
G_1=C\,L_1,\qquad G_2=C\,L_2,
\tag{1}
\]
with $(L_1,L_2)$ a local biholomorphism. Use $x=L_1$, $y=L_2$ as coordinates, and include its Jacobian and the complete hard residue density in a holomorphic numerator $H(x,y)$. The local residue form at the equal logarithmic target is
\[
\frac{H(x,y)\,dx\,dy}
{(C(x,y)x-\eta)(C(x,y)y-\eta)}.
\tag{2}
\]
All normalization constants are held fixed in $H$.

Assume the exact involution
\[
(x,y)\longmapsto(-y,-x)
\tag{3}
\]
leaves both $C$ and $H$ invariant. Then
\[
c(t)=C(t,t),\qquad h(t)=H(t,t)
\tag{4}
\]
are even holomorphic functions. Write
\[
c(t)=\lambda+b t^2+R_4(t),\qquad b\ne0.
\tag{5}
\]

Let $r>0$ be a circle contained in the actual hard-elimination chart, and put $\beta=|b|$. Assume
\[
|\lambda|\le\frac{\beta r^2}{8},\qquad
\sup_{|t|=r}|R_4(t)|\le\frac{\beta r^2}{8},
\qquad
|\eta|\le\frac{\beta r^3}{4}.
\tag{6}
\]
The full bidisk must also lie in the coordinate and source chart. No zero of the complete physical numerator or denominator is discarded in obtaining (2).

## All three target roots stay in the chart

For $\eta\ne0$, an ordinary solution of (2)'s equations has $C\ne0$, so subtracting the two equations gives $x=y=t$. The entire target fiber in the chart is therefore
\[
P_\eta(t):=t c(t)-\eta=0.
\tag{7}
\]

On $|t|=r$, equations (5)–(6) give
\[
|c(t)|\ge\frac34\beta r^2,\qquad
|P_\eta(t)|\ge\frac12\beta r^3.
\tag{8}
\]
Rouché's theorem against $bt^3$ shows that $P_\eta$ has exactly three zeros in the disk, counted with multiplicity. None crosses the displayed boundary anywhere in the target range (6).

At a simple target root, the full two-equation Jacobian is
\[
\det\frac{\partial(G_1,G_2)}{\partial(x,y)}
=C(C+xC_x+yC_y)
=c(t)\,[c(t)+tc'(t)]
=c(t)P_\eta'(t).
\tag{9}
\]
Thus the complete ordinary fiber residue group is
\[
\mathscr R(\eta)=\sum_{P_\eta(t)=0}
\frac{h(t)}{c(t)P_\eta'(t)}.
\tag{10}
\]
This is the sum over all three target roots, not only the continuation of the standard root at the origin.

The residue transformation replacing the second equation by its difference from the first has determinant one. Since $C\ne0$ on the ordinary target fiber, its normal residue reduces exactly to (10). Degenerate target values are treated by the common contour formula below; separate root residues are not assigned there.

## Complete cancellation and quantitative bound

At the target roots, $c(t)=\eta/t$. Hence for generic nonzero targets,
\[
\mathscr R(\eta)
=\frac1\eta\oint_{|t|=r}
\frac{t h(t)}{t c(t)-\eta}\frac{dt}{2\pi i}.
\tag{11}
\]
The exact identity
\[
\frac{t}{\eta[tc(t)-\eta]}
=\frac1{\eta c(t)}
+\frac1{c(t)[tc(t)-\eta]}
\]
is useful because $h/c$ is an even meromorphic function. Its integral on the centered circle is zero: paired poles have opposite residues, and an even Laurent expansion has no $t^{-1}$ term at the origin. Therefore
\[
\boxed{
\mathscr R(\eta)=
\oint_{|t|=r}
\frac{h(t)}{c(t)[t c(t)-\eta]}\frac{dt}{2\pi i}.}
\tag{12}
\]

The boundary gaps (8) hold uniformly, including at $\eta=0$. The right side of (12) is consequently holomorphic in the whole target disk (6) and satisfies
\[
\boxed{
|\mathscr R(\eta)|
\le\frac{8}{3}\,
\frac{\sup_{|t|=r}|h(t)|}{\beta^2r^4}.}
\tag{13}
\]
The bound is independent of $\lambda^{-1}$ and of the target discriminant. It remains valid at all three-root collisions.

Equation (12) is a fixed-boundary representative of the complete target group. It provides the common continuation of that whole group to physical target zero. There is no escape of an omitted nearby root through the chosen circle, and no missing target-boundary cap.

At $\eta=0$, its explicit completed value is
\[
\boxed{\mathscr R(0)=
\oint_{|t|=r}\frac{h(t)}{t\,c(t)^2}\frac{dt}{2\pi i}.}
\tag{14}
\]
When $\lambda\ne0$ is small, the pole at $t=0$ is the ordinary standard-root term. The two nearby zeros of $c$ supply the two selected continuous-component cap terms. They must remain together in (14).

For example, with $c(t)=\lambda+bt^2$ and constant numerator $h_0$, the standard term is $h_0/\lambda^2$ and each of the two cap residues is $-h_0/(2\lambda^2)$. The complete value is exactly zero. For a general even numerator the value need not vanish, but (13) bounds its entire finite completion. If $c(t)=bt^2$ exactly, (14) is $h_4/b^2$ at the nodal point; higher coefficients of a general $c$ contribute through the same complete contour in (14).

## Physical order-three interface

The companion [parity calculation](coupled-order-three-parity.md) establishes (1), (3), and the nonzero quadratic coefficient for the exact rank-three map obtained from an order-three character quotient. The same map is an exact coset-symmetric slice of the rank-$N$ physical Bethe equations.

For a statement about the full local rank-$N$ residue, assume that the order-three pair is the only actual soft pair; every other equation must be eliminated with its complete hard determinant and source density. Other retained soft modes cannot be set to zero without their own current.

The physical involution is holonomy inversion followed by the standard-grid permutation. Period carries must be retained: in the actual one-period lift, the full gamma numerator obeys
\[
\mathcal Z(Ss)=\mathcal Z(s)e^{-L(G(s))},\qquad
L(G)=\sum_i\ell_iG_i,\qquad L(G(Ss))=-L(G(s)),
\]
where the integers $\ell_i$ are the period carries. Therefore the exact canonical numerator
\[
\mathcal Z_{\rm can}=\mathcal Z\,e^{-L(G)/2}
\]
is invariant. Hard elimination and the $L$-coordinate Jacobian preserve that invariance. This canonical full-source density is the $H$ to which (3) applies. On the full logarithmic target fiber, the original numerator is restored by the common known factor $e^{L(\eta)/2}$, which is bounded on the specified target disk and tends to one at physical target zero. Thus the actual packet is $e^{L(\eta)/2}\mathscr R(\eta)$, with the corresponding explicit factor in (13).

The logarithmic Bethe equations are used throughout, so conversion from $1-\exp(G-\eta)$ changes a local residue only by its fixed sign modulo the target ideal. A further integer period lift likewise changes every complete fiber residue by the same constant $\exp(\sum_i k_i\eta_i)$. No off-shell ellipticity of the gamma numerator is assumed, and this local density comparison does not assign a global original-cycle incidence.

The companion gives polynomial lower bounds for the nonzero quadratic coefficient and polynomial coefficient bounds in the character torsion order. Combined with the actual hard-elimination radius, one may choose $r=e^{-\operatorname{polylog}N}$ inside that chart. The hard prefactor has logarithmic cost $o(N^2)$. Therefore, whenever the complete full-source standard numerator has upper pressure zero,
\[
\boxed{\limsup_NN^{-2}\log(1+|\mathscr R_N|)=0}
\tag{15}
\]
for the specified complete local triple, uniformly along its confined symmetric target path. The factors $\beta^{-2}r^{-4}$ in (13) have only subquadratic logarithmic cost.

If $|\lambda|$ is larger than the threshold in (6), the two soft inverse factors already have subquadratic cost at that same chart scale. The genuinely small-eigenvalue regime is handled by the complete group (12), which includes its continuous caps.

## Incidence and scope

The theorem provides a concrete transported local group and its complete bound. It does not show that the original gauge current assigns that group coefficient one, or that a global continuous component is exhausted by the two local cap points. If an induced coefficient or several assigned copies are present, their actual coefficient norm must be included.

The target direction is specified: both logarithmic soft targets are equal. Other directions can select different localizations of the continuous component and require their own boundary control. The original period-and-face identity permits a chosen common target path, but every exterior and proper-face term must be transported along that same path.

Neither qualitative isolation, numerator control, nor an area-averaged fixed-cell estimate alone gives (13). The exact common factor, parity, and target-boundary gaps are the additional inputs that make this complete local cancellation quantitative. No full supporting-index or original four-charge entropy rate is inferred.
