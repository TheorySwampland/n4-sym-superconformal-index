# Weighted broad functional

Date: 2026-10-22. The one-sided Hall–Littlewood identity gives a joint angular \(L^1\) estimate for a mixed product of broad circles. It requires a holomorphic neighborhood of the actual ordered-torus homotopy, rather than a full common polyannulus. All interblock factors and the coupled physical source remain in that angular norm. A supplied signed-core far-slot action can therefore be retained without replacing it by a global source supremum.

The correct order is partial Hall–Littlewood expansion on the genuinely external broad variables, followed by the actual signed-core operation before taking the angular norm. Every variable which will be absorbed into the core must be excluded from that expansion. An explicit rank-two calculation shows why restoring the full central kernel afterward is not a holomorphic refactorization. This note supplies a conditional operator interface; it does not prove the missing physical core estimate on every broad angular configuration. The deduction awaits independent review.

The Hall–Littlewood alphabets below are actual whole-circle products. Relative far or interface currents obtained after a later population collapse are not automatically such alphabets. Their angular restrictions cannot be carried unchanged through the radial deformation; a separate exact one-sided current identity with all seams would be required.

The scalar functional is [signed two-scalar functional](double-scalar-functional.md), the earlier common-annulus bound is [annular signed block](double-scalar-annular-signed-block.md), the actual whole-family current is [central defect resummation](double-scalar-central-defect-resummation.md), and the retained core is [physical core with a marked subset](double-scalar-mixed-mark-physical-core.md).

## One-sided functional on an actual homotopy

Put

$$
\alpha=t^{-1},\qquad \gamma=u^{-1},\qquad
r=|\alpha|<1,\qquad s=|\gamma|<1.
\tag{1}
$$

For a symmetric source \(G\), the interior scalar functional has the exact expansion

$$
J_n(G;\alpha,\gamma)
=
\sum_{\ell(\lambda)\le n}
\frac{\gamma^{|\lambda|}}
{(\alpha;\alpha)_{n-\ell(\lambda)}}
D_\lambda(G),
\tag{2}
$$

where

$$
D_\lambda(G)=
\operatorname{CT}\!\left[G(z)\mathscr H_\lambda(z;\alpha)\right],
\qquad
\mathscr H_\lambda(z;\alpha)=
\frac{P_\lambda(z;\alpha)}{z^\lambda}
\prod_{i<j}\frac{1-z_j/z_i}{1-\alpha z_j/z_i}.
\tag{3}
$$

The exact physical source stays inside \(D_\lambda\). The coefficient majorant is

$$
|\mathscr H_\lambda|_{\mathrm{coeff}}
\preceq
2^{n(n-1)/2}
\prod_{i<j}\frac{1+z_j/z_i}{(1-z_j/z_i)^2},
\tag{4}
$$

uniformly in the partition and in \(|\alpha|<1\).

Fix \(0<\tau\le1\), and define decreasing radial multipliers

$$
\varrho_i=
\exp\!\left[\frac{\tau(n+1-2i)}{2n}\right],
\qquad
\frac{\varrho_j}{\varrho_i}
=e^{-\tau(j-i)/n}\quad(i<j).
\tag{5}
$$

It is enough that \(G\) be holomorphic on a neighborhood of the actual torus homotopy

$$
\mathscr H_{n,\tau}
=
\left\{
z_i=\varrho_i^{\,v}e^{i\theta_i}:
0\le v\le1,\quad \theta\in\mathbb T^n
\right\}.
\tag{6}
$$

A full polyannulus around every intermediate point is not required. The source must, however, have one common holomorphic continuation along this complete homotopy. Its retained physical cross factors may not have a pole there.

The denominators in (3) stay clear along (6), since
\(|\alpha z_j/z_i|<1\). Cauchy deformation therefore gives the exact formula

$$
D_\lambda(G)
=
\int_{\mathbb T^n}
G(\varrho e^{i\theta})
\mathscr H_\lambda(\varrho e^{i\theta};\alpha)
\frac{d^n\theta}{(2\pi)^n}.
\tag{7}
$$

Evaluating (4) on the ordered radii gives

$$
\boxed{
\sup_{\theta,\lambda}
|\mathscr H_\lambda(\varrho e^{i\theta};\alpha)|
\le C_n(\tau),
}
\tag{8}
$$

where

$$
C_n(\tau)=
2^{n(n-1)/2}
\prod_{k=1}^{n-1}
\left[
\frac{1+e^{-\tau k/n}}{(1-e^{-\tau k/n})^2}
\right]^{n-k}.
\tag{9}
$$

Thus, for a Banach-valued source,

$$
\|D_\lambda(G)\|
\le C_n(\tau)
\int_{\mathbb T^n}\|G(\varrho e^{i\theta})\|
\frac{d^n\theta}{(2\pi)^n}.
\tag{10}
$$

The angular integral is independent of \(\lambda\). Summing the absolute coefficients in (2) costs at most

$$
Z_n(r,s)=
\sum_{j=0}^{n}
\frac{s^j}{(s;s)_j(r;r)_{n-j}}.
\tag{11}
$$

Consequently,

$$
\boxed{
\|J_n(G;\alpha,\gamma)\|
\le Z_n(r,s)C_n(\tau)
\int_{\mathbb T^n}\|G(\varrho e^{i\theta})\|
\frac{d^n\theta}{(2\pi)^n}.
}
\tag{12}
$$

This is an angular \(L^1\) norm of the full coupled source on specified radial contours. It is not a bound by the source's maximum over all angles.

If \(G\) is not symmetric, symmetrize it before (2). The right side of (12) can then be replaced by the average of the angular \(L^1\) norms over all permutations of the radial multipliers. The average has weights \(1/n!\); it introduces no extra factorial. The averaging is an exact consequence of the symmetric original kernel, not a replacement of the physical source.

## Several broad blocks in one angular norm

Let the occupied broad-circle groups have sizes \(n_1,\ldots,n_J\), radii \(R_1,\ldots,R_J\), and total rank

$$
L=\sum_{j=1}^{J}n_j.
\tag{13}
$$

Use the full scalar kernel \(K_{n_j}\) inside each group and put every cross-group interaction in \(G(Z)\). Define

$$
\mathfrak B_{\mathbf n}[G]
=
\frac{c(t,u)^L}{\prod_j n_j!}
\int_{\prod_j(R_j\mathbb T)^{n_j}}
\left(\prod_jK_{n_j}(Z_j)\right)G(Z)\,d\mu(Z).
\tag{14}
$$

Choose \(\tau_j>0\), set

$$
\varrho_{j,i}
=
\exp\!\left[
\frac{\tau_j(n_j+1-2i)}{2n_j}
\right],
\qquad
Z_{j,i}^{*}(\theta)=R_j\varrho_{j,i}e^{i\theta_{j,i}},
\tag{15}
$$

and require one common holomorphic neighborhood of the actual joint homotopy

$$
Z_{j,i}(v,\theta)
=R_j\varrho_{j,i}^{\,v}e^{i\theta_{j,i}},
\qquad 0\le v\le1.
\tag{16}
$$

All physical interblock and core-cross factors included in the source must stay holomorphic on this homotopy. This is the actual collar condition; the functional theorem does not infer it from the ordering of the initial radii alone.

The identities \(Q_{t,u}=Q_{\alpha,\gamma}\) and
\(c(\alpha,\gamma)=-c(t,u)\) give the common sign \((-1)^L\). Expanding all blocks first and deforming their one-sided constant terms jointly yields a single terminal angular integral. The resulting bound is

$$
\boxed{
\|\mathfrak B_{\mathbf n}[G]\|
\le
\left[\prod_{j=1}^{J}Z_{n_j}(r,s)C_{n_j}(\tau_j)\right]
\int_{\mathbb T^L}\|G(Z^*(\theta))\|
\frac{d^L\theta}{(2\pi)^L}.
}
\tag{17}
$$

There is no iteration of source suprema, and no factorization of the interblock source. This retains correlations between all broad-circle angles.

The standard estimates remain

$$
Z_{n_j}(r,s)\le\Lambda^{n_j},
\qquad
\Lambda=\frac{1-rs}{(1-r)(1-s)},
\tag{18}
$$

and

$$
\log C_{n_j}(\tau_j)
\le Cn_j^2+n_j(n_j-1)\log\frac1{\tau_j}.
\tag{19}
$$

If an actual collar permits \(\tau_j\asymp\beta n_j/L\), the same weighted-width summation as in the annular signed-block theorem gives

$$
\prod_jZ_{n_j}(r,s)C_{n_j}(\tau_j)
\le
\Lambda^L
\exp\!\left[CL^2\left(1+\log\frac1\beta\right)\right].
\tag{20}
$$

This is only a linear-rank regulator cost. Establishing that allocation for the physical \(q/R\) circles is a geometric input to (17), not a consequence of the estimate.

## Signed core before the norm

Split the physical variables into an actual retained core \(W\), external broad variables \(Z\), and remaining far parameters \(X\). Before any Hall–Littlewood expansion, factor the full raw scalar kernel as

$$
K_{\mathrm{full}}
=
K_{\mathrm{core}}(W)
\left(\prod_jK_{n_j}(Z_j)\right)
K_{\mathrm{cross}}(W,Z;X).
\tag{21}
$$

The cross factor includes every pair not already assigned to the two displayed internal factors. Each vector zero is therefore assigned exactly once.

Let \(\mathcal C_{r,h}\) be the actual signed core operation with \(r\) originally marked roots and \(h\) unmarked absorbed auxiliary slots. It keeps its original \(1/(r!h!)\), coarea, marked Fourier phase, rank-one Gaussian trace square, actual contour measures and all surviving boundary curtains. Define the broad source

$$
\boxed{
\mathcal G(Z;X)
=
\mathcal C_{r,h}\!\left[
K_{\mathrm{cross}}(W,Z;X)F_N(W,X,Z)
\right].
}
\tag{22}
$$

The central factor \(K_{\mathrm{core}}\), or its exact physical light-core representation, belongs to \(\mathcal C_{r,h}\). It has not been consumed by Hall–Littlewood algebra.

At finite regulator, assume the actual core paths and the joint broad homotopy satisfy the required common pole clearance and justify the linear interchange. Then the exact partial Hall–Littlewood expansion is

$$
\begin{aligned}
\mathfrak B_{\mathbf n}[\mathcal G]
={}&(-1)^L
\sum_{\boldsymbol\lambda}
\left[
\prod_j
\frac{\gamma^{|\lambda_j|}}
{(\alpha;\alpha)_{n_j-\ell(\lambda_j)}}
\right]\\
&\times
\int_{\mathbb T^L}
\left[
\prod_j\mathscr H_{\lambda_j}
(\varrho_j e^{i\theta_j};\alpha)
\right]
\mathcal C_{r,h}\!\left[
K_{\mathrm{cross}}(W,Z^*;X)
F_N(W,X,Z^*)
\right]\frac{d^L\theta}{(2\pi)^L}.
\end{aligned}
\tag{23}
$$

The one-sided factors are independent of the core variables. The signed core is evaluated inside this exact angular representation before any norm is taken. Hence (17) gives

$$
\boxed{
\|\mathfrak B_{\mathbf n}[\mathcal G]\|
\le
\left[\prod_j Z_{n_j}C_{n_j}\right]
\int_{\mathbb T^L}
\left\|
\mathcal C_{r,h}\!\left[
K_{\mathrm{cross}}(W,Z^*;X)F_N(W,X,Z^*)
\right]
\right\|
\frac{d^L\theta}{(2\pi)^L}.
}
\tag{24}
$$

No absolute value is taken inside the original signed core. There is no inverse core determinant, no replacement by a smaller-rank reference, and no restoration of a zero after it has been used elsewhere.

The scalar normalizations also remain exact: the \(c(t,u)^L\) in (14) is the broad part of the original scalar factor; its complement stays in the inherited core/external normalization. The positive primitive is still the original primitive rooted at the original seed. Absorbing unmarked central slots does not add those slots to its provider pool.

## Choosing the retained population first

An exact mixed-measure expansion can choose the central population before applying (23). For a completed central path \(\Sigma\), a broad circle \(\Gamma\), and a symmetric \(s\)-slot density, one has

$$
\boxed{
\frac1{s!}
\int_{(\Gamma+\eta\Sigma)^s}K_sF
=
\sum_{h=0}^{s}
\frac{\eta^h}{h!(s-h)!}
\int_{\Sigma^h\times\Gamma^{s-h}}K_sF.
}
\tag{25}
$$

Every term retains the same coupled density. The \(h\) selected variables enter the core together with all their pair factors before partial Hall–Littlewood is applied to the remaining \(s-h\) broad variables. They remain unmarked in the original trace.

Equation (25) is a coefficient identity for actual measures. It does not assert that a given broad circle equals a central path plus another circle. Such a replacement requires its own contour identity with all cut and tube currents. Likewise, a population chosen by a hard angular indicator cannot be silently inserted into (25) as a holomorphic measure.

In particular, it is invalid to apply (17) to a group and then decide, according to its terminal angles, to absorb some of those same variables into the central core. Their internal scalar kernel has already been used in that Hall–Littlewood operation.

## Far-slot weight retained in the angular integral

Suppose the actual core output on the terminal radial contours has a supplied bound of the form

$$
\frac{\|\mathcal G(Z^*(\theta);X)\|}{|\mathcal M_N|}
\le
A_D\,W(\theta;X)
\exp\!\left[-\frac{\gamma N}{\beta^2}Q(\theta;X)\right],
\qquad Q(\theta;X)\ge m.
\tag{26}
$$

Here \(m\) is a guaranteed far count, for example from the complete positive primitive, and \(W\) is an integrable nonnegative majorant for the remaining actual source allowance. Then (17) preserves the action as

$$
\boxed{
\begin{aligned}
\frac{\|\mathfrak B_{\mathbf n}[\mathcal G]\|}{|\mathcal M_N|}
\le{}&
A_D
\left[\prod_jZ_{n_j}C_{n_j}\right]
e^{-\gamma Nm/\beta^2}\\
&\times
\int_{\mathbb T^L}
W(\theta;X)
e^{-\gamma N(Q(\theta;X)-m)/\beta^2}
\frac{d^L\theta}{(2\pi)^L}.
\end{aligned}
}
\tag{27}
$$

The measurable count \(Q\) in this estimate is a weight in the final norm. It is not inserted into the source and therefore needs no holomorphic continuation. An actual analytic angular weight already present in the current can also remain inside \(G\), with its exact values on \(Z^*\).

In particular, this norm weight is not a contour-localization identity. It does not turn a relative far arc into a circle, transport a hard angular indicator without its curtains, or identify the deformed restrictions of an interface current. Equation (27) applies to the whole-circle alphabet of (14), or to a separately established identical one-sided current representation which explicitly retains every seam.

This is the improvement over a global angular supremum: any genuine angular gain in the complete core output is retained inside the integral. It does not manufacture (26). In particular, the mixed-mark core theorem must actually apply to the retained population and external variables at those terminal configurations. A later angle-dependent absorption of Hall–Littlewood-consumed variables is not a way to establish that hypothesis.

## Exact refactorization obstruction

The need for the order above is already visible at rank two. Put \(r_0=z_2/z_1\) and take the empty Hall–Littlewood partition. Its one-sided factor is

$$
\mathscr H_0(r_0;\alpha)
=\frac{1-r_0}{1-\alpha r_0}.
\tag{28}
$$

It has only a single equality zero. The full two-scalar pair kernel has a double equality zero. Their exact quotient is

$$
\boxed{
\frac{\mathscr H_0(r_0;\alpha)}{Q_{\alpha,\gamma}(r_0)}
=
\frac{
(1-\alpha/r_0)(1-\gamma r_0)(1-\gamma/r_0)}
{
(1-1/r_0)(1-\alpha\gamma r_0)(1-\alpha\gamma/r_0)
}.
}
\tag{29}
$$

Near \(r_0=1\), it has leading term

$$
\frac{(1-\alpha)(1-\gamma)^2}
{(1-\alpha\gamma)^2(r_0-1)}.
\tag{30}
$$

Thus a one-sided Hall–Littlewood term cannot be rewritten as the full central pair kernel times a holomorphic source near equality.

Symmetrization can restore the equality double zero, so (30) alone should not be interpreted as an obstruction to every possible regrouping. However, the symmetric empty-partition term has the stronger exact quotient

$$
\boxed{
\frac{\operatorname{Sym}\mathscr H_0(r_0;\alpha)}
{Q_{\alpha,\gamma}(r_0)}
=
\frac{1+\alpha}{2}
\frac{(1-\gamma r_0)(1-\gamma/r_0)}
{(1-\alpha\gamma r_0)(1-\alpha\gamma/r_0)}.
}
\tag{31}
$$

It has genuine pair poles at

$$
r_0=\alpha\gamma,\qquad r_0=(\alpha\gamma)^{-1}.
\tag{32}
$$

For the exterior regulator these radii approach one. They lie inside any fixed-width source annulus for sufficiently small regulator, and their numerators are generically nonzero. They are precisely reciprocals of the product-wheel zeros in the raw kernel.

Therefore even this symmetric single Hall–Littlewood term is not the old complete central kernel multiplied by a common annular holomorphic numerator. A smaller central phase box might avoid the new pair poles; the calculation does not assert that every such box is pinched. That alternative would still require a new source estimate uniform in the Hall–Littlewood partition on the actual core paths, rather than reusing the ordered-angular norm as a common-annulus bound. A theorem which includes the pair poles, or a complete resummation restoring the missing structure, would be another possible route. None follows from the existing functional estimate alone. Partial Hall–Littlewood on disjoint external variables, as in (21)–(24), avoids the issue.

## Whole-family resummation interface

In the actual central-defect formula, the whole correction has the form

$$
\frac{\rho_X^m}{m!}
\bigl[\mathsf A_c(p)-\mathsf A_c(b)\bigr]
\frac{R^\ell}{\ell!}.
\tag{33}
$$

Expanding only the Abel–Goncharov difference produces occupied common \(q\)-levels and the broad \(R\)-block, with their original normalized block factorials. These are the broad variables of (14). The complete positive primitive, the central moment difference and all original marks remain where the exact resummation places them.

Use identical broad ladders and the same joint source germ for the two members of every \(p/b\) pair. Then the broad operation acts on one source-valued family across the central slab, preserving the moment difference. A norm which separately discards that difference is not justified by (17).

The resummation's coefficient mass is only exponential in the total auxiliary degree. Combining that count with (20) is legitimate once the actual homotopy and the angular core norm in (24) are supplied. Neither the coefficient count nor broad radial ordering alone proves those source hypotheses.

After a central/far/interface and Abel collapse, an active rank proportional to the positive-provider and actual far count may be available. The remaining \(F_i\) currents can nevertheless be relative far or interface currents. The bound for their actual \(J_{\mathrm{active}}(F_i)\) is not proved here: their full same-source one-sided homotopy, including every angular seam, remains an additional requirement.

The established new input is the joint angular \(L^1\) Hall–Littlewood operator for actual whole-circle alphabets on their ordered-torus homotopy, together with a source-preserving core-first order and the exact obstruction to reversing that order. The remaining physical work is to provide the corresponding active current identity, core output and far-slot bound without changing the retained population, provider cloud, trace or source.
