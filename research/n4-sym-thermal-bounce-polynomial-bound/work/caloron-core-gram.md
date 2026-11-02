# Caloron core Gram factor

## Result

At fixed ADHM size $\rho$ and thermal period $\beta$, the remaining core zero-mode Jacobian ratio is

\[
\boxed{
J_{\rm core}(y)=J_{B,\rm core}(y)J_{F,\rm core}(y)
=\left(1+\frac y2\right)^{-4},
\qquad y=\left(\frac{\pi\rho}{\beta}\right)^2.
}
\tag{1}
\]

The bosonic ratio is exactly one. The fermionic factor comes from the eight superconformal-type core coordinates in the four antiperiodic Weyl species; the eight supersymmetry-type coordinates have unchanged Gram matrix. Both statements refer to the ADHM coordinates already used in the quartic and scalar profiles, so no additional coordinate transformation is hidden in (1).

At the complex paired divisor $y=(c-1)/2$,

\[
J_{\rm core}=\frac{256}{(c+3)^4}.
\tag{2}
\]

In particular this is analytic and nonzero at $c=i\sinh(\pi/2)$. The ratio has no rank or coupling dependence. This determines a finite-dimensional common measure factor; it does not evaluate the continued nonzero-mode determinant or the complete caloron integral.

## Bosonic core

The four translations, size, and three internal $SU(2)$ orientations have the same metric as the ordinary charge-one instanton. This is also the explicit trivial-holonomy limit in [Kraan, hep-th/9811179, section 5, equations (105)–(108)](https://arxiv.org/pdf/hep-th/9811179). In the normalized Corrigan convention,

\[
g_{B,\rm core}
=da_\mu da_\mu+2\,d\rho^2
+2\rho^2ds^2_{S^3/\mathbb Z_2},
\qquad
ds^2_{S^3}=-\frac12\operatorname{tr}(U^\dagger dU)^2.
\tag{3}
\]

There is a direct horizontal-data check. Translations have $Y=\delta a'=da_\mu\mathbf1$ and $c=\delta w=0$. Size has $c=d\rho\mathbf1_2$, $Y=0$. Internal orientations have $c=\rho U\omega$, $\omega\in\mathfrak{su}(2)$, $Y=0$. The linearized ADHM constraint and the scalar background-gauge condition vanish for these data; the compensating ADHM gauge parameter is zero. Thus (3) includes the gauge projection rather than the norm of an unprojected global rotation.

With the bosonic inner product $2g_{\rm YM}^{-2}\int-\operatorname{tr}_N(\delta A_\mu\delta A_\mu)$, (3) is multiplied by $8\pi^2/g_{\rm YM}^2$. Its volume element is

\[
4\rho^3\left(\frac{8\pi^2}{g_{\rm YM}^2}\right)^4
d^4a\,d\rho\,d\operatorname{Vol}_{S^3/\mathbb Z_2},
\tag{4}
\]

before common Gaussian normalization conventions. There is no thermal factor in (4). Restricting the temporal center to one period changes its integration domain, not its local Gram determinant. Embedding the $2\times2$ core in $SU(N)$ adds no factor to the fundamental trace norm. The spectator block and its period-independent coset volume were treated separately in [caloron-gram.md](caloron-gram.md).

## Antiperiodic fermion core

Use the constrained chain data and spinor placement in [caloron-lifting.md](caloron-lifting.md) and [caloron-axis.md](caloron-axis.md). The diagonal core matrix is $\mathcal M'_{ii}=4s_i\xi$, and the superconformal-type data consist of an upper block of magnitude $4\rho s_i t$ together with

\[
\mathcal M'_{ij,t}
=-4\rho^2h_{ij}t,
\qquad
h_{ij}=\frac{s_i-s_j}{(i-j)\beta},
\qquad s_i=(-1)^i,
\qquad h_{ii}=0.
\tag{5}
\]

Signs related by raising the spinor index do not alter the Hermitian Gram form. The periodic Corrigan overlap, with the antiperiodic replica prescription, weights the upper ADHM block by two and the lower block by one. It follows either from the local overlap identity in [Dorey et al., hep-th/9901128, equation (2.63)](https://arxiv.org/pdf/hep-th/9901128) or from the explicit caloron overlap in [García Pérez–González-Arroyo–Sastre, 0905.0645, equations (7.3) and (7.6)](https://arxiv.org/pdf/0905.0645).

The $\xi$ block is diagonal in chain indices and its norm is unchanged. Its cross Gram matrix with $t$ vanishes: $\xi$ has no upper block, and the diagonal lower block is orthogonal in the trace to the off-diagonal matrix in (5). For each two-component $t$ spinor,

\[
\sum_jh_{ij}^2
=\frac4{\beta^2}
\sum_{\substack{n\ne0\\n\text{ odd}}}\frac1{n^2}
=\frac{\pi^2}{\beta^2}.
\tag{6}
\]

Hence, up to a common positive Corrigan normalization and the spinor identity, the per-cell blocks are

\[
G_{\xi\xi}\propto16,
\qquad
G_{tt}\propto32\rho^2+16\rho^4\frac{\pi^2}{\beta^2}
=32\rho^2\left(1+\frac y2\right),
\qquad G_{\xi t}=0.
\tag{7}
\]

The periodic thermal factor in this calculation is therefore fixed by the actual antiperiodic modes, rather than by assigning a Matsubara frequency to a zero-temperature mode. As an independent normalization check, the two quaternionic norm formulas (36)–(38) of [0807.2285](https://arxiv.org/pdf/0807.2285), specialized to trivial holonomy, have determinant $2\pi^2(1+\pi^2\rho^2/2)$ in period-one units, consistent with (7).

If $\vartheta$ is a Grassmann coefficient in a non-normalized mode of Gram factor $G$, its normalized coefficient is $\sqrt G\,\vartheta$ and its Berezin measure acquires $G^{-1/2}$. The two $t$ coordinates in one Weyl species therefore give $(1+y/2)^{-1}$; four species give

\[
J_{F,\rm core}(y)=\left(1+\frac y2\right)^{-4}.
\tag{8}
\]

The eight $\xi$ coordinates and all spectator coordinates introduce no further thermal ratio. This also shows why changing to an orthonormal thermal basis without its Berezin Jacobian would alter the apparent quartic saturation factor.

## Common measure factor and rank

Combining (1) with the nonzero-mode and orientation factors already derived in [caloron-determinant.md](caloron-determinant.md) gives the following known thermal multiplier of the zero-temperature coordinate measure and the displayed insertion polynomial:

\[
\boxed{
\frac{\exp\{4[B_a(y)-B_p(y)]\}}
{(1+2y)^4(1+y/2)^4}
\exp[-NF(y)],
\qquad F(y)=4y-2\log(1+2y).
}
\tag{9}
\]

Here $B_a(y),B_p(y)$ denote the same determinant functions as in that note, evaluated at size argument $\sqrt y$; this notation does not choose an additional analytic continuation of them. At the paired divisor the explicitly known rational factor is $256/[c^4(c+3)^4]$, which is finite and nonzero at the bounce value of $c$. Any singularity or branch of the remaining determinant functions is a separate question.

The core thermal ratio itself is independent of $N$ and $g_{\rm YM}$. For orientation on absolute powers, the eight bosonic core coordinates give $g_{\rm YM}^{-8}\rho^3$, while the sixteen fermionic core coefficients in the same kinetic normalization give $g_{\rm YM}^{16}\rho^{-8}$, up to constants. Their combined coordinate factor is therefore proportional to $g_{\rm YM}^8\rho^{-5}J_{\rm core}(y)$. Along $g_{\rm YM}^2=N^{-1/2}$ this particular core power is $N^{-2}$; the complete instanton measure has additional rank-dependent spectator, color-volume, and insertion factors. No conclusion about the whole large-rank coefficient follows from this isolated count.

The calculation completes the finite-dimensional core Jacobian thermal ratio. It leaves the measure's nonzero-mode analytic continuation, the full saturated numerator away from the special slice, the multidimensional contour, and the strong-coupling remainder outside its scope.
